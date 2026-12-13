"""Hauptmodell 1: Truppenuebungsplatz Lager Lechfeld, Oktober 1914 (Vogelperspektive, Kamera nicht naeher als ~60 m; Nahes nur in der Lupe).
Meter, x = Ost, y = Nord, Ursprung = Hauptlagerstrasse auf Hoehe des Wasserturms. Belegt (Postkarten 1902/1911/1914, quellen/recherche-lechfeld.md):
Lagerstrassen Nord–Sued mit Blick auf die Alpen, eingeschossige hell verputzte Baracken giebelstaendig in langen Reihen, runder Ziegel-Wasserturm
mit Wasserwerk und Schornstein, dreigeschossige Massivbauten, Bahnhof LAGER-LECHFELD, flache Heide. ANGENOMMEN: alle Abstaende, Lage von
Exerzierplatz, Schiessbahnen, Feldaltar, Gewehrausgabe."""
import math, numpy as np
import drei, innen as I, front, heimat, ort
from drei import Geo

FG = np.array(front.FELDGRAU); HAUT = np.array(I.SKIN)
STR = 0.0; BAHN = -330.0                                   # Hauptlagerstrasse, Bahn (x)
EX = (130.0, -190.0, 500.0, 190.0)                         # Exerzierplatz x0, y0, x1, y1
ALTAR = (218.0, 40.0); UNT = (462.0, -122.0); AUSG = (14.0, -95.0); FEUER = (548.0, -150.0); ZIEL_X = 850.0
MARSCH_Y = 206.0                                           # Heideweg nach Osten (Ausmarsch)

def mann(phase=None, col=FG, muetze=True, gepaeck=True, gewehr=True, sitz=False, liegt=False, hut=None, haar=(0.25, 0.20, 0.14)):
    """Einfache Menschenform fuer Exemplar-Mengen (Blick +x). phase = Gehzyklus 0..1 (None = steht)."""
    g = Geo(); col = np.asarray(col, float); hose = col * 0.84; a = 0.0 if phase is None else 0.50 * math.sin(2 * math.pi * phase)
    if liegt:
        g.box((-1.0, -0.19, 0.0), (-0.1, 0.19, 0.22), hose); g.box((-0.1, -0.21, 0.0), (0.5, 0.21, 0.26), col); g.sphere((0.62, 0, 0.2), 0.11, HAUT, 0.0, 6, 4); I.limb(g, (0.62, 0, 0.27), (0.62, 0, 0.33), 0.125, 0.12, (0.43, 0.45, 0.42), 8)
        I.limb(g, (0.35, 0.08, 0.2), (1.55, 0.02, 0.26), 0.022, 0.016, (0.26, 0.17, 0.10), 5); return g
    if sitz:
        g.box((-0.12, -0.19, 0.12), (0.12, 0.19, 0.72), col); g.box((0.0, -0.19, 0.0), (0.5, 0.19, 0.2), hose); g.sphere((0.02, 0, 0.87), 0.11, HAUT, 0.0, 6, 4)
        if muetze: I.limb(g, (0.02, 0, 0.93), (0.02, 0, 1.0), 0.125, 0.12, (0.43, 0.45, 0.42), 8)
        return g
    for sd, s_ in ((1, a), (-1, -a)):
        hip = (0.0, sd * 0.09, 0.90); fu = (math.sin(s_) * 0.86, sd * 0.09, 0.90 - math.cos(s_) * 0.86 + 0.04)
        I.limb(g, hip, fu, 0.085, 0.07, hose, 5); g.box((fu[0] - 0.08, fu[1] - 0.06, max(0.0, fu[2] - 0.06)), (fu[0] + 0.16, fu[1] + 0.06, max(0.0, fu[2] - 0.06) + 0.34), (0.10, 0.08, 0.07))
        sh = (0.0, sd * 0.235, 1.42); I.limb(g, sh, (math.sin(-s_ * 0.7) * 0.58, sd * 0.25, 1.42 - math.cos(s_ * 0.7) * 0.58), 0.055, 0.045, col, 5)
    g.box((-0.115, -0.19, 0.86), (0.115, 0.19, 1.47), col); g.box((0.1, -0.02, 0.95), (0.125, 0.02, 1.44), front.MESSING); g.sphere((0.02, 0, 1.60), 0.11, HAUT, 0.0, 6, 4)
    if muetze: I.limb(g, (0.02, 0, 1.655), (0.02, 0, 1.73), 0.128, 0.122, (0.43, 0.45, 0.42) if hut is None else hut, 8)
    else: g.sphere((0.0, 0, 1.635), 0.105, haar, 0.0, 6, 4)
    if gepaeck: g.box((-0.25, -0.16, 1.04), (-0.115, 0.16, 1.40), (0.36, 0.27, 0.17)); g.box((-0.27, -0.19, 1.40), (-0.10, 0.19, 1.48), (0.40, 0.41, 0.37))
    if gewehr: I.limb(g, (0.10, -0.22, 0.98), (-0.12, -0.20, 1.98), 0.022, 0.014, (0.26, 0.17, 0.10), 5)
    return g

def baracke(g, x, y, r, L=40.0, B=8.0):
    """Mannschaftsbaracke: First Ost–West, Giebel zu den Lagerstrassen; hell verputzt, flaches Satteldach, zwei Kamine, Fenster an den Laengsseiten."""
    a, b, h, f = L / 2, B / 2, 3.1, 4.5; w = np.array((0.90, 0.88, 0.82)) * r.uniform(0.94, 1.03); d = np.array((0.30, 0.30, 0.33)) * r.uniform(0.9, 1.1) if r.random() < 0.7 else np.array((0.46, 0.30, 0.24)) * r.uniform(0.9, 1.1)
    g.box((x - a, y - b, 0.0), (x + a, y + b, h), w); g.box((x - a - 0.05, y - b - 0.05, 0.0), (x + a + 0.05, y + b + 0.05, 0.5), w * 0.72)
    for sd in (1, -1):
        g.quads([[(x - a - 0.4, y + sd * (b + 0.5), h - 0.1), (x + a + 0.4, y + sd * (b + 0.5), h - 0.1), (x + a + 0.4, y, f), (x - a - 0.4, y, f)][::sd]], d)
        g.tris([[(x + sd * a, y - b, h), (x + sd * a, y + b, h), (x + sd * a, y, f)][::sd]], w * 0.9)
        for i in range(9): u = x - a + (i + 0.5) * L / 9; g.box((u - 0.55, y + sd * b - 0.03, 1.1), (u + 0.55, y + sd * b + 0.03, 2.3), (0.12, 0.14, 0.17) if i != 4 else (0.30, 0.22, 0.14))
        g.box((x + sd * a - 0.04, y - 0.6, 0.0), (x + sd * a + 0.04, y + 0.6, 2.2), (0.30, 0.22, 0.14))
    for u in (-a * 0.5, a * 0.5): g.box((x + u - 0.35, y - 0.35, f - 0.6), (x + u + 0.35, y + 0.35, f + 1.0), (0.55, 0.34, 0.27))

def baum(g, x, y, r, art="laub", gr=1.0):
    if art == "jung":
        I.limb(g, (x, y, 0), (x, y, 2.6), 0.05, 0.04, (0.28, 0.21, 0.14), 5); I.limb(g, (x + 0.25, y, 0), (x + 0.25, y, 1.6), 0.03, 0.03, (0.62, 0.52, 0.36), 4); g.sphere((x, y, 3.2), 0.9, np.array((0.50, 0.42, 0.18)) * r.uniform(0.85, 1.15), 0.0, 6, 4)
    elif art == "fichte":
        h = r.uniform(9, 14) * gr; I.limb(g, (x, y, 0), (x, y, h * 0.3), 0.22, 0.18, (0.25, 0.19, 0.13), 6); c = np.array((0.14, 0.22, 0.16)) * r.uniform(0.85, 1.15)
        for k in range(3): g.revolve([(h * 0.24 * (1 - k * 0.22), h * (0.2 + k * 0.22)), (0.0, h * (0.55 + k * 0.22))], 8, c * (1 + 0.08 * k), center=(x, y, 0))
    else:
        h = r.uniform(7, 11) * gr; I.limb(g, (x, y, 0), (x, y, h * 0.55), 0.26, 0.16, (0.27, 0.20, 0.14), 6); c = np.array(((0.52, 0.40, 0.16), (0.44, 0.43, 0.18), (0.56, 0.33, 0.14))[int(r.integers(3))]) * r.uniform(0.85, 1.12)
        for k in range(4): g.sphere((x + r.uniform(-1.2, 1.2) * gr, y + r.uniform(-1.2, 1.2) * gr, h * r.uniform(0.6, 0.9)), h * r.uniform(0.2, 0.3), c * r.uniform(0.9, 1.1), 0.0, 7, 5)

def wagen(g, x, y, ang, r, last="kisten", pferde=2):
    """Zweispaenniger Heereswagen (lokal: Deichsel nach +x)."""
    w = Geo(); w.box((-2.0, -0.85, 0.8), (1.6, 0.85, 0.95), (0.36, 0.38, 0.33)); w.box((-2.0, -0.85, 0.95), (1.6, -0.78, 1.45), (0.33, 0.36, 0.31)); w.box((-2.0, 0.78, 0.95), (1.6, 0.85, 1.45), (0.33, 0.36, 0.31))
    for sx_ in (-1.4, 1.0):
        for sy_ in (-0.98, 0.92): I.limb(w, (sx_, sy_, 0.6), (sx_, sy_ + 0.06, 0.6), 0.6, 0.6, (0.20, 0.15, 0.10), 14)
    if last == "kisten":
        for k in range(5): w.box((-1.9 + k * 0.7, -0.7, 0.95), (-1.3 + k * 0.7, 0.7, 1.35 + 0.3 * (k % 2)), np.array((0.50, 0.40, 0.24)) * r.uniform(0.9, 1.1))
    elif last == "plane": w.box((-1.95, -0.8, 0.95), (1.5, 0.8, 1.9), (0.62, 0.60, 0.50))
    I.limb(w, (1.6, 0, 0.85), (4.4, 0, 0.95), 0.04, 0.04, (0.30, 0.22, 0.14), 5)
    for k in range(pferde):
        sy_ = (k - (pferde - 1) / 2) * 0.9; c = np.array(((0.30, 0.20, 0.13), (0.22, 0.16, 0.12), (0.42, 0.30, 0.20))[int(r.integers(3))])
        w.box((2.2, sy_ - 0.24, 0.95), (3.9, sy_ + 0.24, 1.55), c); w.box((3.8, sy_ - 0.14, 1.4), (4.3, sy_ + 0.14, 2.0), c); w.box((4.2, sy_ - 0.11, 1.75), (4.75, sy_ + 0.11, 2.0), c * 0.9)
        for lx in (2.35, 3.75):
            for ly in (-0.16, 0.16): I.limb(w, (lx, sy_ + ly, 0.95), (lx, sy_ + ly, 0.0), 0.07, 0.055, c * 0.85, 5)
    I.add(g, w, I.tr(x, y, 0) @ I.rz(ang))

class Lechfeld:
    NP = 16
    def __init__(self, R, seed=14):
        self.R = R; r = self.r = np.random.default_rng(seed); g = Geo(); B = heimat.boden
        heide = (0.36, 0.34, 0.20); B(g, -3400, -3400, 3400, 3400, heide, 80.0, 0.0, r, 0.06, col2=(0.42, 0.37, 0.22), col3=(0.27, 0.30, 0.18))
        B(g, -700, -700, 1300, 700, heide, 4.0, 0.05, r, 0.07, col2=(0.44, 0.38, 0.22), col3=(0.29, 0.31, 0.18))
        B(g, -330, -330, 90, 330, (0.38, 0.39, 0.25), 3.0, 0.10, r, 0.05, col2=(0.42, 0.40, 0.28))                                  # Lagerboden (kurzes Gras, Kies)
        B(g, *EX[:2], *EX[2:], (0.45, 0.40, 0.29), 1.0, 0.10, r, 0.11, col2=(0.37, 0.37, 0.24), col3=(0.50, 0.45, 0.33))           # Exerzierplatz, zertreten
        kies = (0.62, 0.59, 0.52); nass = (0.38, 0.36, 0.33); self.wege = []
        def weg(x0, y0, x1, y1, b=6.0, c=kies):
            if abs(x1 - x0) < abs(y1 - y0): B(g, x0 - b / 2, min(y0, y1), x0 + b / 2, max(y0, y1), c, 2.0, 0.16, r, 0.05, col2=nass)
            else: B(g, min(x0, x1), y0 - b / 2, max(x0, x1), y0 + b / 2, c, 2.0, 0.16, r, 0.05, col2=nass)
            self.wege.append((x0, y0, x1, y1, b))
        weg(STR, -3400, STR, 3400, 9.0); weg(-108, -330, -108, 330, 8.0); weg(-232, -330, -232, 330, 7.0)                           # Haupt-, Mittlere, Untere Lagerstrasse
        for yy in (-322, -112, 112, 322): weg(-330, yy, 90, yy, 7.0)
        weg(STR, MARSCH_Y, 3400, MARSCH_Y, 7.0, (0.50, 0.45, 0.36)); weg(90, 0, EX[0], 0, 7.0); weg(EX[2], FEUER[1] - 0, 700, FEUER[1], 5.0, (0.50, 0.45, 0.36)); weg(STR, -322, -3400, -322, 6.0, (0.50, 0.45, 0.36))
        for i in range(300):                                                                                                   # Pfuetzen auf Wegen und Platz (hell: spiegeln den Himmel)
            if i < 160: x, y = STR + r.uniform(-3.5, 3.5), r.uniform(-700, 700)
            elif i < 250: x, y = r.uniform(0, 1500), MARSCH_Y + r.uniform(-2.8, 2.8)
            else: x, y = r.uniform(EX[0] + 5, EX[2] - 5), r.uniform(EX[1] + 5, EX[3] - 5)
            a = r.uniform(0.4, 1.5); b = a * r.uniform(0.35, 0.7); n = 10; an = r.uniform(0, 3.1); Pp = [(x + math.cos(t_) * a * math.cos(an) - math.sin(t_) * b * math.sin(an), y + math.cos(t_) * a * math.sin(an) + math.sin(t_) * b * math.cos(an), 0.22) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]
            g.tris([[(x, y, 0.22), Pp[k], Pp[(k + 1) % n]] for k in range(n)], (0.50, 0.55, 0.63))
        for i in range(9000):                                                                                                  # Platz: Grasinseln und Kiesflecken (flach), damit die Flaeche aus 80–150 m nicht leer wirkt
            x, y = r.uniform(EX[0] + 2, EX[2] - 2), r.uniform(EX[1] + 2, EX[3] - 2); a = r.uniform(0.25, 0.8); c = np.array(((0.38, 0.39, 0.24), (0.49, 0.45, 0.35), (0.38, 0.34, 0.25), (0.41, 0.40, 0.26))[int(r.integers(4))]) * r.uniform(0.94, 1.06); n = 6; an = r.uniform(0, 6.3)
            Pp = [(x + math.cos(t_ + an) * a * (0.6 + 0.4 * math.cos(2 * t_)), y + math.sin(t_ + an) * a * 0.7, 0.19) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]; g.tris([[(x, y, 0.19), Pp[k], Pp[(k + 1) % n]] for k in range(n)], c)
        for (x0, y0, w_, h_, ph) in ((EX[0] + 20, EX[1] + 14, 230.0, 60.0, 0), (EX[0] + 30, EX[3] - 60, 300.0, 44.0, 0), (EX[0] + 200, -60.0, 150.0, 90.0, 0), (EX[0] + 220, 70.0, 130.0, 60.0, 0)):                      # ausgetretene Marschbahnen der exerzierenden Zuege
            for (u0, v0, u1, v1) in ((x0 - 2, y0 - 2, x0 + w_ + 2, y0 + 2), (x0 - 2, y0 + h_ - 2, x0 + w_ + 2, y0 + h_ + 2), (x0 - 2, y0, x0 + 2, y0 + h_), (x0 + w_ - 2, y0, x0 + w_ + 2, y0 + h_)): B(g, u0, v0, u1, v1, (0.33, 0.29, 0.22), 2.0, 0.24, r, 0.08)
        # ---- Barackenlager: vier Saeulen westlich der Hauptstrasse, Giebel zu den Lagerstrassen
        self.baracken = []
        for cx in (-34.0, -78.0, -138.0, -184.0, -262.0, -300.0):
            for yy in np.arange(-300.0, 301.0, 15.0):
                if min(abs(yy - 112), abs(yy + 112)) < 9 or abs(yy) > 305: continue
                L = 38.0 if cx > -240 else 30.0
                if cx < -240 and abs(yy - 60) < 70: continue                                                                    # Platz fuer den Bahnhof
                baracke(g, cx, yy, r, L=L); self.baracken.append((cx, yy))
        # ---- Wasserturm (runder Ziegelturm, auskragender Kopf), Wasserwerk, Schornstein – Landmarke oestlich der Hauptstrasse
        tx, ty = 40.0, 0.0; zie = np.array((0.56, 0.33, 0.25)); self.turm = (tx, ty, 27.0)
        g.revolve([(4.2, 0.0), (3.7, 18.0), (3.9, 19.0), (5.4, 20.5), (5.4, 26.0), (5.0, 26.4), (0.0, 27.6)], 20, zie, center=(tx, ty, 0)); g.revolve([(5.45, 21.5), (5.45, 22.1)], 20, (0.78, 0.74, 0.66), center=(tx, ty, 0)); g.revolve([(3.95, 6.0), (3.95, 6.5)], 20, (0.78, 0.74, 0.66), center=(tx, ty, 0))
        heimat.bau(g, tx + 2, ty - 22, 22.0, 12.0, 6.0, 0.0, (0.78, 0.70, 0.58), (0.33, 0.22, 0.19), stock=1, achsen=3, r=r)
        g.revolve([(1.5, 0.0), (0.9, 30.0), (1.05, 30.6), (0.0, 30.6)], 12, zie * 0.92, center=(tx + 18, ty - 20, 0))
        for (bx, by, bw, bd, st) in ((62.0, -120.0, 16.0, 62.0, 3), (62.0, 140.0, 15.0, 44.0, 3), (58.0, 232.0, 14.0, 30.0, 2), (56.0, -232.0, 16.0, 34.0, 2), (-292.0, -150.0, 15.0, 46.0, 3)):   # Kaserne, Offiziersgebaeude, Platzkommando, „Steinernes Haus“, Lazarett
            heimat.bau(g, bx, by, bw, bd, 4.2 * st + 1.0, 0.0, tuple(np.array((0.84, 0.80, 0.70)) * r.uniform(0.94, 1.04)), (0.36, 0.24, 0.20), stock=st, achsen=max(4, int(bd / 4.5)), r=r)
        for i in range(8): g.box((30.0 + (i % 4) * 9, 60.0 + (i // 4) * 12, 0.0), (36.0 + (i % 4) * 9, 68.0 + (i // 4) * 12, 3.4), (0.40, 0.36, 0.30)); g.box((29.6 + (i % 4) * 9, 59.6 + (i // 4) * 12, 3.4), (36.4 + (i % 4) * 9, 68.4 + (i // 4) * 12, 3.7), (0.26, 0.26, 0.28))   # Schuppen (Geschuetzpark, Werkstaette)
        for k in range(7):                                                                                                     # Pferdestaelle und Wagenschuppen am Ostrand des Lagers (ANGENOMMEN)
            y0 = -300.0 + k * 34.0
            if abs(y0 + 12) < 60 or abs(y0 - 112) < 14 or abs(y0 + 112) < 14: continue
            g.box((96.0, y0, 0.0), (106.0, y0 + 26.0, 3.2), (0.52, 0.44, 0.34)); g.quads([[(95.4, y0 - 0.4, 3.1), (95.4, y0 + 26.4, 3.1), (101.0, y0 + 26.4, 4.6), (101.0, y0 - 0.4, 4.6)][::-1], [(106.6, y0 + 26.4, 3.1), (106.6, y0 - 0.4, 3.1), (101.0, y0 - 0.4, 4.6), (101.0, y0 + 26.4, 4.6)][::-1]], (0.28, 0.28, 0.30))
            for j in range(6): g.box((95.95, y0 + 2.0 + j * 4.0, 0.0), (96.0, y0 + 3.6 + j * 4.0, 2.3), (0.26, 0.19, 0.13))
        for (hx0, hy0, hx1, hy1) in ((24.0, -160.0, 90.0, -160.0), (24.0, -84.0, 90.0, -84.0), (24.0, 104.0, 90.0, 104.0), (24.0, 176.0, 90.0, 176.0), (24.0, 210.0, 90.0, 210.0), (24.0, 254.0, 90.0, 254.0)):               # Hecken um die Massivbauten
            g.box((hx0, hy0 - 0.6, 0.0), (hx1, hy1 + 0.6, 1.3), (0.22, 0.30, 0.18))
        for i in range(26):                                                                                                    # Fahrspuren in der Heide (dunkle, breite Karrenwege bis zum Horizont)
            y0 = r.uniform(-3000, 3000); x0 = r.uniform(-3000, 3000)
            if i % 2: B(g, 110.0 if abs(y0) < 520 else -3400, y0 - 1.6, 3400, y0 + 1.6, (0.30, 0.27, 0.19), 6.0, 0.08, r, 0.06) if abs(y0 - MARSCH_Y) > 14 and not (FEUER[1] - 20 < y0 < FEUER[1] + 76) and not (EX[1] - 6 < y0 < EX[3] + 6) else None
            elif x0 > 1300 or x0 < -700: B(g, x0 - 1.6, -3400, x0 + 1.6, 3400, (0.30, 0.27, 0.19), 6.0, 0.08, r, 0.06)
        # ---- Bahn und Bahnhof LAGER-LECHFELD
        for k, gx in enumerate((BAHN - 9, BAHN - 4.5, BAHN, BAHN + 4.5)):
            B(g, gx - 1.7, -3400 if k == 2 else -520, gx + 1.7, 3400 if k == 2 else 520, (0.34, 0.31, 0.29), 3.0, 0.14, r, 0.05)
            for sd in (-0.72, 0.72): g.box((gx + sd - 0.05, -3400 if k == 2 else -520, 0.14), (gx + sd + 0.05, 3400 if k == 2 else 520, 0.30), (0.20, 0.20, 0.22))
        heimat.bau(g, BAHN + 20, 60.0, 11.0, 26.0, 8.0, 0.0, (0.80, 0.68, 0.52), (0.36, 0.24, 0.20), stock=2, achsen=6, r=r); g.box((BAHN + 8, 30, 0.0), (BAHN + 14, 90, 0.5), (0.52, 0.50, 0.46)); g.box((BAHN + 12, 34, 3.6), (BAHN + 15, 86, 3.8), (0.30, 0.28, 0.27))
        heimat.schrift(g, "LAGER-LECHFELD", 1.3, (BAHN + 15.1, 60.0, 5.4), (0, 1, 0), (0, 0, 1), (0.12, 0.12, 0.14)); g.box((BAHN + 16, 104, 0.0), (BAHN + 26, 128, 4.2), (0.50, 0.40, 0.30)); g.box((BAHN + 15.5, 103.5, 4.2), (BAHN + 26.5, 128.5, 4.6), (0.27, 0.26, 0.27))
        self.zug_y0 = -140.0
        for k in range(16):                                                                                                    # abgestellte gedeckte Gueterwagen (fuer den 21.10.)
            y0 = self.zug_y0 + k * 9.6; g.box((BAHN + 3.2, y0, 0.9), (BAHN + 5.9, y0 + 8.6, 3.5), (0.42, 0.24, 0.18)); g.box((BAHN + 3.1, y0 - 0.1, 3.5), (BAHN + 6.0, y0 + 8.7, 3.75), (0.25, 0.25, 0.27)); g.box((BAHN + 5.88, y0 + 3.2, 1.0), (BAHN + 5.95, y0 + 5.4, 3.2), (0.33, 0.19, 0.14))
            for wy in (1.6, 7.0): I.limb(g, (BAHN + 3.3, y0 + wy, 0.75), (BAHN + 5.8, y0 + wy, 0.75), 0.45, 0.45, (0.15, 0.15, 0.16), 10)
        # ---- Baeume: Alleen (junge, gepfaehlte Baeumchen an der Hauptstrasse), Laubbaeume und Fichten im Lager, Kieferngruppen in der Heide
        for yy in np.arange(-690.0, 691.0, 14.0):
            for sd in (-1, 1): baum(g, STR + sd * 7.2, yy, r, "jung")
        for yy in np.arange(-296.0, 300.0, 22.0):
            for sx_ in (-103.0, -113.0): baum(g, sx_, yy + r.uniform(-2, 2), r, "laub", 0.9)
        for i in range(70):
            x, y = r.uniform(-320, 85), r.uniform(-320, 320)
            if any(abs(x - bx) < 22 and abs(y - by) < 6.5 for bx, by in self.baracken) or abs(x - STR) < 8 or abs(x + 108) < 8 or abs(x + 232) < 6 or x > 20 and abs(y) < 40: continue
            baum(g, x, y, r, "fichte" if r.random() < 0.45 else "laub")
        for i in range(150):
            cx, cy = r.uniform(-3000, 3000), r.uniform(-3000, 3000)
            if -420 < cx < 1000 and -420 < cy < 420: continue
            for k in range(int(r.integers(3, 14))):
                x, y = cx + r.normal(0, 22), cy + r.normal(0, 22)
                if abs(y - MARSCH_Y) < 8 or abs(x - STR) < 9: continue
                baum(g, x, y, r, "fichte" if r.random() < 0.6 else "laub")
        for i in range(2600):                                                                                                  # Heide: Bueschel und Wacholder
            x, y = r.uniform(-900, 1500), r.uniform(-900, 900)
            if -335 < x < 95 and -335 < y < 335 or EX[0] - 4 < x < EX[2] + 4 and EX[1] - 4 < y < EX[3] + 4 or abs(y - MARSCH_Y) < 5 or abs(x - STR) < 6 or FEUER[0] - 20 < x < ZIEL_X + 30 and abs(y - FEUER[1] - 30) < 60: continue
            g.sphere((x, y, 0.1), r.uniform(0.4, 1.1), np.array(((0.44, 0.38, 0.20), (0.30, 0.32, 0.18), (0.48, 0.34, 0.26))[int(r.integers(3))]) * r.uniform(0.8, 1.15), 0.0, 5, 3)
        # ---- Doerfer am Rand: Graben (Nord, Quartier), Klosterlechfeld (Sued, Wallfahrtskirche als Rundbau mit Kuppel – Aussehen angenommen)
        for (dx, dy, n) in ((-260.0, 1750.0, 46), (-120.0, -1500.0, 34), (2100.0, 600.0, 22)):
            for i in range(n):
                x, y = dx + r.normal(0, 110), dy + r.normal(0, 70)
                if abs(x - STR) < 12: continue
                ort.haus(g, x, y, 0.0, r.uniform(8, 11), r.uniform(12, 18), r.uniform(4.5, 6.5), r.uniform(0, 180), tuple(np.array((0.86, 0.82, 0.72)) * r.uniform(0.85, 1.05)), tuple(np.array((0.50, 0.27, 0.20)) * r.uniform(0.8, 1.1)), fenster=False)
            for k in range(30): baum(g, dx + r.normal(0, 130), dy + r.normal(0, 90), r, "laub")
        kx, ky = -60.0, -1500.0; g.revolve([(11.0, 0.0), (11.0, 13.0), (9.0, 17.0), (5.0, 20.0), (2.0, 21.0), (2.0, 24.0), (0.0, 27.0)], 16, (0.90, 0.87, 0.78), center=(kx, ky, 0)); g.revolve([(11.3, 13.0), (9.2, 17.2), (5.1, 20.2)], 16, (0.48, 0.28, 0.22), center=(kx, ky, 0.1))
        g.box((-290.0, 1740.0, 0.0), (-283.0, 1747.0, 26.0), (0.88, 0.85, 0.76)); g.revolve([(4.6, 26.0), (0.0, 37.0)], 4, (0.42, 0.24, 0.20), center=(-286.5, 1743.5, 0))
        # ---- Exerzierplatz: Fahnenmast, Latrinen-/Geraeteschuppen am Rand, Gewehrstaender
        I.limb(g, (EX[0] + 6, 8.0, 0), (EX[0] + 6, 8.0, 16.0), 0.14, 0.07, (0.88, 0.88, 0.85), 8)
        for k_ in range(6):
            for j_ in range(10): g.box((EX[0] + 6.1 + j_ * 0.45, 7.97, 12.6 + k_ * 0.5), (EX[0] + 6.55 + j_ * 0.45, 8.03, 13.1 + k_ * 0.5), (0.93, 0.94, 0.96) if (k_ + j_) % 2 else (0.32, 0.55, 0.85))
        # ---- Schiessbahnen (ANGENOMMEN): 8 Bahnen nach Osten, 300 m; Feuerlinie mit Pritschen, Seitenwaelle, Anzeigerdeckung, hoher Kugelfang
        fx, fy = FEUER; self.bahnen = [fy + 8.0 * k for k in range(8)]; erd = np.array((0.36, 0.33, 0.21))
        B(g, fx - 16, fy - 10, ZIEL_X + 4, fy + 66, (0.40, 0.40, 0.24), 3.0, 0.09, r, 0.05)
        for sd in (fy - 12.0, fy + 68.0): g.quads([[(fx + 20, sd - 4, 0.1), (ZIEL_X + 22, sd - 4, 0.1), (ZIEL_X + 22, sd, 4.0), (fx + 20, sd, 4.0)], [(ZIEL_X + 22, sd + 4, 0.1), (fx + 20, sd + 4, 0.1), (fx + 20, sd, 4.0), (ZIEL_X + 22, sd, 4.0)]], erd)
        g.quads([[(ZIEL_X + 10, fy - 16, 0.1), (ZIEL_X + 10, fy + 72, 0.1), (ZIEL_X + 22, fy + 72, 9.0), (ZIEL_X + 22, fy - 16, 9.0)][::-1], [(ZIEL_X + 34, fy + 72, 0.1), (ZIEL_X + 34, fy - 16, 0.1), (ZIEL_X + 22, fy - 16, 9.0), (ZIEL_X + 22, fy + 72, 9.0)][::-1]], erd); g.box((ZIEL_X + 16, fy - 16, 0.1), (ZIEL_X + 28, fy + 72, 5.0), erd)
        g.box((ZIEL_X - 6, fy - 8, 0.0), (ZIEL_X - 4.6, fy + 64, 2.2), (0.52, 0.50, 0.46)); g.quads([[(ZIEL_X - 12, fy - 8, 0.1), (ZIEL_X - 12, fy + 64, 0.1), (ZIEL_X - 6, fy + 64, 2.2), (ZIEL_X - 6, fy - 8, 2.2)][::-1]], erd)       # Anzeigerdeckung
        self.scheiben = []
        for by in self.bahnen:
            g.box((ZIEL_X - 3.0, by - 0.9, 2.3), (ZIEL_X - 2.9, by + 0.9, 4.1), (0.93, 0.91, 0.84)); self.scheiben.append((ZIEL_X - 3.0, by, 3.2))
            for rr, cc in ((0.7, (0.1, 0.1, 0.1)), (0.42, (0.93, 0.91, 0.84)), (0.2, (0.1, 0.1, 0.1))):
                Pp = [(ZIEL_X - 3.06 - 0.02 * (0.8 - rr), by + math.cos(t_) * rr, 3.2 + math.sin(t_) * rr) for t_ in np.linspace(0, 2 * math.pi, 14, endpoint=False)]; g.tris([[(ZIEL_X - 3.06 - 0.02 * (0.8 - rr), by, 3.2), Pp[(j + 1) % 14], Pp[j]] for j in range(14)], cc)
            g.box((fx - 0.4, by - 0.6, 0.1), (fx + 1.9, by + 0.6, 0.24), (0.46, 0.37, 0.24))
            for xx in (100, 200): g.box((fx + xx - 0.1, by - 3.9, 0.1), (fx + xx + 0.1, by - 3.5, 0.9), (0.9, 0.9, 0.86))
        g.box((fx - 14, fy + 20, 0.0), (fx - 8, fy + 34, 2.8), (0.42, 0.34, 0.24)); g.box((fx - 14.4, fy + 19.6, 2.8), (fx - 7.6, fy + 34.4, 3.1), (0.26, 0.26, 0.28))                                                         # Munitions-/Schreiberschuppen
        # ---- Feldaltar (ANGENOMMEN): Podest mit drei Stufen, Tisch mit weissem Tuch, hohes Kreuz, Kerzen, Birkenstaemmchen
        ax, ay = ALTAR; al = Geo()
        for k in range(3): al.box((-5.0 + k * 0.5, -2.0 + k * 0.5, 0.1), (5.0 - k * 0.5, 4.0 - k * 0.3, 0.3 + k * 0.22), (0.50, 0.42, 0.30))
        al.box((-1.7, 1.6, 0.74), (1.7, 2.9, 1.80), (0.95, 0.94, 0.90)); al.box((-0.12, 3.0, 0.74), (0.12, 3.24, 6.4), (0.30, 0.22, 0.14)); al.box((-1.3, 3.0, 5.0), (1.3, 3.24, 5.26), (0.30, 0.22, 0.14))
        for sd in (-1.2, 1.2): I.limb(al, (sd, 2.2, 1.80), (sd, 2.2, 2.4), 0.05, 0.04, (0.93, 0.9, 0.84), 6); al.sphere((sd, 2.2, 2.5), 0.09, (1.0, 0.76, 0.36), 1.6, 6, 4)
        for sd in (-6.5, 6.5):
            for yy in (0.0, 3.5): I.limb(al, (sd, yy, 0), (sd, yy, 5.5), 0.07, 0.05, (0.90, 0.89, 0.86), 6); al.sphere((sd, yy, 6.4), 1.4, (0.55, 0.46, 0.18), 0.0, 6, 4)                                   # Birkenstaemmchen als Schmuck
        I.limb(al, (-9.0, 1.0, 0), (-9.0, 1.0, 9.0), 0.08, 0.05, (0.88, 0.88, 0.85), 6)
        for k_ in range(5):
            for j_ in range(8): al.box((-8.9 + j_ * 0.4, 0.97, 6.6 + k_ * 0.45), (-8.5 + j_ * 0.4, 1.03, 7.05 + k_ * 0.45), (0.93, 0.94, 0.96) if (k_ + j_) % 2 else (0.32, 0.55, 0.85))
        pf = I.figur(h=1.78, coat=(0.08, 0.08, 0.09), legs=(0.07, 0.07, 0.08), skirt=1, long_hair=False, style="kurz", arms=((1.5, 0.6), (1.5, 0.6)), spread=0.45, hair=(0.5, 0.5, 0.5)); front.augen(pf, nah=True)
        st = Geo(); st.box((0.10, -0.07, 0.55), (0.125, 0.07, 1.42), (0.55, 0.16, 0.50)); I.add(pf, st); I.put(al, pf, 0.0, 0.4, 0.74, -math.pi / 2)
        for j in range(10): I.put(al, front.soldat(h=1.78, arms=((0.3, 1.4), (0.3, 1.4))), -12.0 - (j % 5) * 1.2, -3.0 - (j // 5) * 1.3, 0.0, -math.pi / 2)                                             # Offiziere
        for j in range(18): I.put(al, front.soldat(h=1.74, arms=((1.2, 1.5), (1.2, 1.5))), 11.0 + (j % 6) * 1.2, -3.0 - (j // 6) * 1.3, 0.0, -math.pi / 2)                                              # Regimentsmusik
        I.add(g, al, I.tr(ax, ay, 0) @ I.rz(math.pi)); self.pfarrer = (ax, ay - 0.4, 0.74)
        # ---- Unterricht (belegt ist nur DASS ueber den Feind gelehrt wurde): Tafelgestell, Offizier, sitzende Kompanie
        ux, uy = UNT; g.box((ux + 10.0, uy - 2.6, 1.0), (ux + 10.1, uy + 2.6, 3.4), (0.10, 0.12, 0.11)); g.box((ux + 10.05, uy - 2.75, 0.9), (ux + 10.16, uy + 2.75, 3.5), (0.40, 0.28, 0.16))
        for sd in (-2.4, 2.4): I.limb(g, (ux + 10.2, uy + sd, 0.0), (ux + 10.2, uy + sd, 3.4), 0.07, 0.07, (0.36, 0.26, 0.16), 6)
        heimat.schrift(g, "Der Feind", 0.95, (ux + 9.97, uy, 2.1), (0, -1, 0), (0, 0, 1), (0.95, 0.25, 0.20), 0.7, font="LiberationSerif-Bold.ttf"); self.tafel = (ux + 10.0, uy, 2.3)
        I.put(g, front.soldat(h=1.80, arms=((0.1, 0.2), (1.9, 0.3))), ux + 8.6, uy + 3.8, 0.0, math.pi * 0.75)
        # ---- Gewehrausgabe an der Hauptstrasse vor den Schuppen: Wagen mit Kisten, Tische, Kistenstapel
        gx, gy = AUSG; self.ausgabe = (gx, gy, 1.0)
        for k in range(3): wagen(g, gx + 2.0, gy - 26.0 + k * 22.0, math.pi / 2, r)
        for k in range(3):
            y0 = gy - 12.0 + k * 12.0; g.box((gx + 8.0, y0 - 2.2, 0.0), (gx + 9.0, y0 + 2.2, 0.85), (0.44, 0.34, 0.20))
            for j in range(6): g.box((gx + 10.0 + (j % 2) * 1.5, y0 - 2.0 + (j // 2) * 1.4, 0.0), (gx + 11.3 + (j % 2) * 1.5, y0 - 0.9 + (j // 2) * 1.4, 0.45 + 0.45 * (j % 3 == 0)), np.array((0.48, 0.38, 0.22)) * r.uniform(0.9, 1.1))
        def gewehr_geo():
            w = Geo(); w.box((-0.62, -0.025, -0.03), (0.0, 0.025, 0.05), (0.30, 0.19, 0.11)); w.box((-0.2, -0.02, 0.0), (0.62, 0.02, 0.045), (0.32, 0.21, 0.12)); w.box((0.05, -0.011, 0.045), (0.64, 0.011, 0.068), (0.10, 0.10, 0.11)); return w
        for k in range(3):
            y0 = gy - 12.0 + k * 12.0; fw = front.soldat(h=1.80, nah=(k == 1), arms=((1.25, 0.5), (1.25, 0.5))); I.put(g, fw, gx + 9.9, y0, 0.0, math.pi)
            we = front.soldat(h=1.72, wenzl=(k == 1), nah=(k == 1), arms=((1.2, 0.6), (1.2, 0.6))); I.put(g, we, gx + 7.1, y0, 0.0, 0.0); I.add(g, gewehr_geo(), I.tr(gx + 8.5, y0, 1.22) @ I.rz(math.pi / 2) @ I.rx(0.25))
            for j in range(4): I.add(g, gewehr_geo(), I.tr(gx + 8.5, y0 - 1.6 + j * 0.28, 0.9) @ I.rz(math.pi / 2 + 0.05 * j))
        self.wenzl = (gx + 7.1, gy, 0.0)
        wagen(g, EX[0] + 40, EX[3] - 14, 0.3, r, "plane"); wagen(g, EX[2] - 30, EX[1] + 18, 2.8, r, "plane"); wagen(g, 20.0, 250.0, math.pi / 2, r, "plane")
        fk = Geo(); fk.box((-1.2, -0.7, 0.7), (1.0, 0.7, 1.6), (0.30, 0.32, 0.30)); I.limb(fk, (-0.6, 0, 1.6), (-0.6, 0, 3.0), 0.13, 0.11, (0.16, 0.16, 0.17), 8)                                                             # Feldkuechen am Platzrand
        for sy_ in (-0.9, 0.84): I.limb(fk, (0.0, sy_, 0.6), (0.0, sy_ + 0.06, 0.6), 0.6, 0.6, (0.2, 0.15, 0.1), 12)
        self.kuechen = [(EX[0] + 14 + k * 9.0, EX[3] - 8.0, 3.0) for k in range(4)]
        for p in self.kuechen: I.put(g, fk, p[0], p[1], 0.0, 0.0)
        self.m_welt = R.mesh(g)
        # ---- Kulissen am Horizont (ohne Licht): Auwald am Lech, Alpenkette im Sueden
        k = Geo(); heimat.kamm(k, (0, 0), 2800.0, 0, 360, lambda az: 14.0 + 26.0 * float(front._rausch(np.array(az * 16.0), np.array(0.0), 23.0, 41)), (0.40, 0.44, 0.44), col_oben=(0.34, 0.39, 0.40), n=360)
        alp = lambda az: max(0.0, 1 - ((az - 180.0) / 80.0) ** 2) * (90.0 + 150.0 * float(front._rausch(np.array(az * 40.0), np.array(0.0), 130.0, 42)) + 60.0 * float(front._rausch(np.array(az * 40.0), np.array(7.0), 31.0, 43)) + 30.0 * float(front._rausch(np.array(az * 40.0), np.array(3.0), 9.0, 44)))
        ka = Geo(); heimat.kamm(ka, (0, 0), 3000.0, 95, 265, alp, (0.40, 0.47, 0.60), col_oben=(0.70, 0.76, 0.85), n=720); self.m_kul = R.mesh(k); self.m_alpen = R.mesh(ka); self.m_decke = R.mesh(heimat.wolken(7, 80, 0.30, 1.5))
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 8, 6); self.m_rauch = R.mesh(d); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.5), 3.0, 8, 6); self.m_blitz = R.mesh(fl)
        la = Geo(); la.sphere((0, 0, 0), 0.5, (1.0, 0.78, 0.40), 4.0, 8, 6); self.m_laterne = R.mesh(la)
        self._mengen()

    # ------------------------------------------------------------------------------------------------ Menschen
    def _mengen(self):
        R, r = self.R, self.r; NP = self.NP; self.sk = []                         # sk = Orte aller stehenden Figuren fuer den Schattenkoerper
        def rot(geo, ang): return heimat.gedreht(geo, ang)
        # Marschkolonnen: Kompanie = 4 breit x 60; Richtungen Ost (+x), West (-x), Sued (-y)
        self.m_gang = {}
        for nm, ang in (("o", 0.0), ("w", math.pi), ("s", -math.pi / 2), ("n", math.pi / 2)):
            self.m_gang[nm] = [R.mesh(rot(mann(k / NP), ang), instances=np.zeros((1500, 7), np.float32)) for k in range(NP)]
        self.kol = np.array([(-a * 1.3 + r.uniform(-0.06, 0.06), (b - 1.5) * 0.95 + r.uniform(-0.05, 0.05), r.uniform(0.95, 1.04)) for a in range(60) for b in range(4)])
        # Feldgottesdienst: offenes Viereck, drei Seiten, Blick zum Altar; je Seite 4 Kompanien nebeneinander, 10 Glieder tief
        ax, ay = ALTAR; S = {"n": [], "o": [], "w": []}; self.komp = []
        for b in range(72):
            for a in range(14): S["n"].append((ax - 39.0 + b * 1.1 + r.uniform(-0.07, 0.07), ay + 30.0 + a * 1.15 + r.uniform(-0.07, 0.07), b // 18))
        for b in range(50):
            for a in range(14):
                S["o"].append((ax - 44.0 - a * 1.15 + r.uniform(-0.07, 0.07), ay - 28.0 + b * 1.1 + r.uniform(-0.07, 0.07), 4 + b // 17)); S["w"].append((ax + 44.0 + a * 1.15 + r.uniform(-0.07, 0.07), ay - 28.0 + b * 1.1 + r.uniform(-0.07, 0.07), 7 + b // 17))
        self.viereck = {}
        for nm, ang in (("n", -math.pi / 2), ("o", 0.0), ("w", math.pi)):
            P = np.array(S[nm]); self.viereck[nm] = (R.mesh(rot(mann(None, muetze=False, gepaeck=False, gewehr=False), ang), instances=np.zeros((len(P), 7), np.float32)), P)
        # Unterricht: eine Kompanie sitzt im Halbrund vor der Tafel
        ux, uy = UNT; P = [(ux + 3.0 - a * 1.4 + r.uniform(-0.1, 0.1) - 0.008 * (b - 10.5) ** 2, uy - 13.0 + b * 1.25 + r.uniform(-0.1, 0.1)) for a in range(10) for b in range(22)]; gu = Geo()
        for (x_, y_) in P: I.put(gu, front.soldat(h=r.uniform(1.66, 1.8), sit=True, seat=0.14, legs_fwd=0.3, arms=((0.5, 1.2), (0.5, 1.2)), nod=r.uniform(-0.1, 0.1)), x_, y_, 0.0, r.uniform(-0.12, 0.12))
        self.m_unt = R.mesh(gu); self.sitzer = np.array(P)
        # Gewehrausgabe: drei Schlangen (in Zweierreihe) quer ueber die Hauptstrasse zu den Tischen; dahinter angetretene Zuege mit Gewehr
        gx, gy = AUSG; Q = []; W = []
        for k in range(3):
            y0 = gy - 12.0 + k * 12.0
            for i in range(2, 46): Q.append((gx + 6.6 - (i // 2) * 1.15, y0 - 0.5 + (i % 2) * 1.0))
            for i in range(48): W.append((gx + 16.0 + (i % 12) * 1.2, y0 - 3.0 + (i // 12) * 1.3))
        self.schlange = (R.mesh(mann(None, gepaeck=False, gewehr=False), instances=np.zeros((len(Q), 7), np.float32)), np.array(Q)); self.fertig = (R.mesh(rot(mann(None, gepaeck=False, gewehr=True), math.pi), instances=np.zeros((len(W), 7), np.float32)), np.array(W))
        # Schiessbahn: 8 liegende Schuetzen, je Bahn 6 Wartende dahinter; Aufsicht und Schreiber
        fx, fy = FEUER; self.schuetzen = [(fx + 0.6, by) for by in self.bahnen]; L = np.array(self.schuetzen); Wt = [(fx - 7.0 - a * 1.3, by - 0.6 + (a % 2) * 1.2) for by in self.bahnen for a in range(6)] + [(fx - 3.0, fy - 4.0), (fx - 3.0, fy + 28.0), (fx - 3.0, fy + 60.0), (fx - 9.5, fy + 18.0)]
        self.lieger = (R.mesh(mann(liegt=True), instances=np.zeros((len(L), 7), np.float32)), L); self.warter = (R.mesh(mann(None, gepaeck=False), instances=np.zeros((len(Wt), 7), np.float32)), np.array(Wt))
        # Exerzierende Zuege auf dem Platz (gehen im Viereck), Posten, Einzelne im Lager
        self.zuege = [(EX[0] + 20, EX[1] + 14, 230.0, 60.0, 0.0), (EX[0] + 30, EX[3] - 60, 300.0, 44.0, 0.37), (EX[0] + 200, -60.0, 150.0, 90.0, 0.62), (EX[0] + 220, 70.0, 130.0, 60.0, 0.2)]
        E = [(STR + sd * 6.0, yy) for yy in (-322, -112, 112, 322) for sd in (-1, 1)] + [(r.uniform(-320, 80), float(r.choice([-112, 112, -322, 322])) + r.uniform(-2.5, 2.5)) for _ in range(40)] + [(float(r.choice([-108, -232])) + r.uniform(-3, 3), r.uniform(-300, 300)) for _ in range(60)]
        self.einzel = (R.mesh(mann(None, gepaeck=False, gewehr=False), instances=np.zeros((len(E), 7), np.float32)), np.array(E))
        sk = [(p[0], p[1]) for p in S["n"] + S["o"] + S["w"]] + Q + W + Wt + E
        self.m_sk = R.mesh(heimat.schattenkoerper(sk[len(S['n']) + len(S['o']) + len(S['w']):], 1.7)); self.m_skm = R.mesh(heimat.schattenkoerper(sk, 1.7))

    def licht(self, nacht=0.0):
        """Grauer Oktober nach Regen: tiefe, blasse Sonne aus Suedwest bricht unter der Wolkendecke durch (lange weiche Schatten); nacht 0..1."""
        k = 1.0 - 0.80 * nacht
        self.R.env = dict(sunDir=(-0.70, -0.50, 0.33), sunCol=tuple(c * k for c in (1.55, 1.25, 0.92)), skyCol=tuple(c * (1 - 0.60 * nacht) for c in (0.44, 0.52, 0.68)), gndCol=tuple(c * k for c in (0.26, 0.26, 0.27)),
                          fogCol=tuple(c * (1.0 - 0.80 * nacht) for c in (0.70, 0.74, 0.80)), zenith=tuple(c * (1.0 - 0.78 * nacht) for c in (0.46, 0.53, 0.66)), stars=0.6 * nacht)
    def schatten(self, messe=False): self.R.sonne([self.m_welt, self.m_skm] if messe else [self.m_welt, self.m_sk, self.m_unt], center=(260.0, 0.0, 0.0), radius=760.0, soft=0.5)

    def kolonnen(self, t):
        """Alle marschierenden Verbaende zur Zeit t: Liste (Richtung, x, y der Spitze). Ausmarsch nach Osten ueber den Heideweg, Rueckkehr, Zug auf der Hauptstrasse."""
        v = 1.45; L = []
        for k in range(5): L.append(("o", 60.0 + k * 150.0 + v * t, MARSCH_Y - 1.6))
        for k in range(2): L.append(("w", 1500.0 + k * 170.0 - v * t, MARSCH_Y + 2.0))
        L.append(("s", STR - 2.0, 520.0 - v * t)); L.append(("n", STR + 2.2, -640.0 + v * t))
        return L

    def bild(self, cam, t=0.0, fog=0.00055, nacht=0.0, glut=None, dritte=0.0, rauch=True, messe=False, schuss=True):
        """glut = (Gruppe, Staerke): Hervorhebung (Bernstein) fuer 'ausgabe' | 'unterricht' | 'viereck'; dritte 0..1: jeder dritte Mann EINER Kompanie leuchtet."""
        R = self.R; I_ = R.instances; AMB = np.array((2.0, 1.4, 0.45))
        R.begin(cam, fog=fog); e = cam.eye; R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.55 * (1 - 0.9 * nacht), lit=0.0, depth_write=False)
        R.draw(self.m_alpen, lit=0.0, alpha=0.8 * (1 - 0.9 * nacht)); R.draw(self.m_kul, lit=0.0, alpha=1 - 0.85 * nacht); R.draw(self.m_welt)
        def exemplare(m, P, tint=None, z=0.0):
            n = len(P); T = np.ones((n, 3)) if tint is None else tint; R.draw(I_(m, np.concatenate([P[:, :2], np.full((n, 1), z), np.ones((n, 1)), T], 1)))
        k = int(round(t * 30 * self.NP / 32.0)) % self.NP                                                                      # Schrittzyklus 32 Bilder
        je = {}
        for nm, x, y in self.kolonnen(t):
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]; P = np.stack([x + c * self.kol[:, 0] - s * self.kol[:, 1], y + s * self.kol[:, 0] + c * self.kol[:, 1]], 1); je.setdefault(nm, []).append(P)
        for (x0, y0, w, h, ph) in (() if messe else self.zuege):                                                                                  # exerzierende Zuege: Rechteckbahn
            U = 2 * (w + h); d = (ph * U + 1.45 * t) % U; seg = ("o", x0 + d, y0) if d < w else ("n", x0 + w, y0 + d - w) if d < w + h else ("w", x0 + w - (d - w - h), y0 + h) if d < 2 * w + h else ("s", x0, y0 + h - (d - 2 * w - h))
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[seg[0]]; K = self.kol[:48]; je.setdefault(seg[0], []).append(np.stack([seg[1] + c * K[:, 0] - s * K[:, 1], seg[2] + s * K[:, 0] + c * K[:, 1]], 1))
        for nm, Ps in je.items(): exemplare(self.m_gang[nm][k], np.concatenate(Ps)[:1500])
        self.spitzen = self.kolonnen(t)
        gl = glut or (None, 0.0)
        for nm in ("n", "o", "w"):
            if not messe: break
            m, P = self.viereck[nm]; T = np.ones((len(P), 3))
            if gl[0] == "viereck": T = T * (1 - gl[1]) + AMB * gl[1]
            if dritte > 0:
                sel = (P[:, 2] == 1) & (np.arange(len(P)) % 3 == 0); T[sel] = T[sel] * (1 - dritte) + AMB * 1.25 * dritte
            exemplare(m, P, T)
        if not messe: R.draw(self.m_unt)
        m, P = self.schlange; exemplare(m, P); m, P = self.fertig; exemplare(m, P, None if gl[0] != "ausgabe" else np.ones((len(P), 3)) * (1 - gl[1]) + AMB * gl[1])
        m, P = self.lieger; exemplare(m, P, z=0.24); m, P = self.warter; exemplare(m, P); m, P = self.einzel; exemplare(m, P)
        if nacht > 0.01:
            for nm, x, y in self.spitzen:
                c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]
                for j in range(4): R.draw(self.m_laterne, I.place(x - c * (2 + j * 22.0) - s * 2.6, y - s * (2 + j * 22.0) + c * 2.6, 1.3), emis=nacht, lit=0.0)
        if rauch:
            for i, p in enumerate(self.kuechen + [(58.0, -20.0, 30.6)]):
                for j in range(7):
                    u = ((t * 0.16 + j / 7.0 + i * 0.13) % 1.0); R.draw(self.m_rauch, I.place(p[0] - 6.0 * u * u * 4, p[1] + 3.0 * u * u * 4, p[2] + 9.0 * u, 0.0, 0.5 + 2.6 * u), alpha=0.30 * (1 - u) * (1 - 0.7 * nacht), depth_write=False)
        if schuss and nacht < 0.5:
            for i, p in enumerate(self.schuetzen):
                d_ = (t + i * 1.37) % (4.1 + 0.45 * i)
                if d_ < 0.07: R.draw(self.m_blitz, I.place(p[0] + 1.6, p[1], 0.5, 0.0, 0.22), emis=1.0, lit=0.0)
                if d_ < 1.6: R.draw(self.m_rauch, I.place(p[0] + 1.8 + 0.5 * d_, p[1] + 0.6 * d_, 0.6 + 0.5 * d_, 0.0, 0.25 + 0.6 * d_), alpha=0.34 * (1 - d_ / 1.6), depth_write=False)
