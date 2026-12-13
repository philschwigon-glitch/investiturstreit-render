"""Umgebung fuer die Stationen der Bahnfahrt (reise.py), damit die Orte von oben nicht im Leeren stehen: Bauernland bei Tag und Nacht (Aachen, Belgien),
Stadt bei Nacht um die Boerse von Lille, Strassenzuege von Loewen. Alles SINNBILD (ortsuebliche Bebauung, kein Stadtplan); steht auf dem ebenen Boden der Orte (z = 0)."""
import math
import numpy as np
from drei import Geo
import innen as I
import bauten as B, schwandorf as SW, muenchen as MU, leben as LB

def land(R, seed, x0=-800.0, x1=800.0, frei=30.0, kanal=None, nacht=False, ruinen=0.0, yg=(-300.0, 300.0), verbot=None):
    """Hoefe, Doerfer mit Kirche, Hecken, Pappelreihen, Heuschober, Kuehe, Feldwege laengs einer Bahn auf der x-Achse. frei = Abstand zur Bahn.
    -> (festes Netz, Baum-Exemplare, Kaminorte)."""
    r = np.random.default_rng(seed); g = Geo(); baeume = []; kam = []; orte = []
    def ok(x, y, rad):
        if abs(y) < frei + rad or (kanal is not None and abs(x - kanal) < 16 + rad): return False
        if verbot is not None and verbot[0] - rad < y < verbot[1] + rad: return False
        return all(math.hypot(x - a, y - b) > rad + c for a, b, c in orte)
    for k in range(int((x1 - x0) / 280.0) + 2):                                                                                         # Doerfer: Kirche, 14–22 Haeuser an einer Strasse
        cx, cy = r.uniform(x0, x1), float(r.choice([-1, 1])) * r.uniform(frei + 85, 240)
        if not ok(cx, cy, 80): continue
        orte.append((cx, cy, 80)); wk = r.uniform(0, math.pi); e = np.array((math.cos(wk), math.sin(wk))); nn = np.array((-e[1], e[0])); L = r.uniform(80, 130)
        g.quads([[(*(np.array((cx, cy)) - e * L - nn * 2.6), 0.05), (*(np.array((cx, cy)) + e * L - nn * 2.6), 0.05), (*(np.array((cx, cy)) + e * L + nn * 2.6), 0.05), (*(np.array((cx, cy)) - e * L + nn * 2.6), 0.05)]], (0.50, 0.46, 0.38) if not nacht else (0.20, 0.20, 0.19))
        for s in np.arange(-L + 8, L - 8, 13.0):
            for sd in (-1, 1):
                if r.random() < 0.2: continue
                w_, d_, hh = r.uniform(7.5, 10.0), r.uniform(10, 15), r.uniform(4.6, 6.4); p = np.array((cx, cy)) + e * (s + r.uniform(-2, 2)) + nn * sd * (2.6 + d_ / 2 + r.uniform(1.5, 4.0))
                if ruinen and r.random() < ruinen:                                                                                    # ausgebrannt: Mauern ohne Dach, schwarze Fensterhoehlen
                    hs = Geo(); ru = np.array((0.36, 0.33, 0.30)) * r.uniform(0.8, 1.1)
                    for (a0, a1, b0, b1) in ((-w_ / 2, w_ / 2, -d_ / 2, -d_ / 2 + 0.4), (-w_ / 2, w_ / 2, d_ / 2 - 0.4, d_ / 2), (-w_ / 2, -w_ / 2 + 0.4, -d_ / 2, d_ / 2), (w_ / 2 - 0.4, w_ / 2, -d_ / 2, d_ / 2)): hs.box((a0, b0, 0.0), (a1, b1, hh * r.uniform(0.5, 1.0)), ru)
                    hs.box((-w_ / 2 + 0.4, -d_ / 2 + 0.4, 0.0), (w_ / 2 - 0.4, d_ / 2 - 0.4, 0.5), (0.10, 0.09, 0.09))
                else:
                    hs, kk = SW.stadthaus(r, w_, d_, hh, np.array(((0.86, 0.82, 0.72), (0.70, 0.42, 0.34), (0.80, 0.74, 0.62))[int(r.integers(3))]) * r.uniform(0.9, 1.05), ((0.52, 0.28, 0.20), (0.34, 0.33, 0.36))[int(r.integers(2))], licht=0.12 if nacht else 0.0)
                    M_ = I.tr(p[0], p[1], 0.0) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)); kam += [tuple((M_ @ np.array((*q, 1.0)))[:3]) for q in kk]
                I.add(g, hs, I.tr(p[0], p[1], 0.0) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)))
        kx, ky = np.array((cx, cy)) + nn * 22.0; g.box((kx - 5, ky - 11, 0), (kx + 5, ky + 11, 9.0), (0.80, 0.78, 0.72)); g.quads([[(kx - 5.4, ky - 11.4, 9.0), (kx, ky - 11.4, 14.0), (kx, ky + 11.4, 14.0), (kx - 5.4, ky + 11.4, 9.0)], [(kx, ky - 11.4, 14.0), (kx + 5.4, ky - 11.4, 9.0), (kx + 5.4, ky + 11.4, 9.0), (kx, ky + 11.4, 14.0)]], (0.30, 0.30, 0.34))
        g.box((kx - 3, ky - 17, 0), (kx + 3, ky - 11, 19.0), (0.78, 0.76, 0.70)); g.revolve([(4.2, 0.0), (0.05, 13.0)], 4, (0.28, 0.30, 0.34), 0.0, (kx, ky - 14, 19.0))
        for i in range(26): a_ = r.uniform(0, 6.28); d_ = r.uniform(20, 78); baeume.append((cx + math.cos(a_) * d_, cy + math.sin(a_) * d_, 0.0, r.uniform(0.8, 1.3), *np.clip(1.0 + r.normal(0, 0.1, 3), 0.75, 1.25)))
    for k in range(int((x1 - x0) / 20.0)):                                                                                              # Einzelhoefe
        x, y = r.uniform(x0, x1), float(r.choice([-1, 1])) * r.uniform(frei + 25, yg[1])
        if not ok(x, y, 30): continue
        orte.append((x, y, 30)); hf, O, _ = B.bauernhof(r, licht=nacht and r.random() < 0.5); I.add(g, hf, I.tr(x, y, 0.0) @ I.rz(r.uniform(0, 6.28)))
        for i in range(5): baeume.append((x + r.uniform(-24, 24), y + r.uniform(-24, 24), 0.0, r.uniform(0.6, 1.0), 1.0, 1.0, 1.0))
    for k in range(int((x1 - x0) / 7.0)):                                                                                              # Hecken und Pappelreihen an Feldgrenzen
        x, y = r.uniform(x0, x1), float(r.choice([-1, 1])) * r.uniform(frei + 6, yg[1]); w = r.choice([0.0, math.pi / 2]) + r.uniform(-0.12, 0.12); L = r.uniform(40, 150); pap = r.random() < 0.3
        for s in np.arange(0, L, 7.0 if pap else 3.2):
            px, py = x + math.cos(w) * s, y + math.sin(w) * s
            if not ok(px, py, 3) : continue
            if pap: I.limb(g, (px, py, 0), (px, py, 3.0), 0.16, 0.12, (0.26, 0.20, 0.14), 5); hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.22, 0.32, 0.14)) * r.uniform(0.85, 1.1), 0.0, 7, 5); I.add(g, hs, I.tr(px, py, 8.5) @ I.sc(1.5, 1.5, 6.5))
            else: hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.24, 0.31, 0.15)) * r.uniform(0.8, 1.15), 0.0, 6, 4); I.add(g, hs, I.tr(px, py, 0.7) @ I.sc(r.uniform(1.4, 2.0), r.uniform(1.2, 1.7), r.uniform(1.0, 1.5)))
    for k in range(int((x1 - x0) / 11.0)):                                                                                              # Heuschober, Kuehe
        x, y = r.uniform(x0, x1), float(r.choice([-1, 1])) * r.uniform(frei + 8, yg[1] * 0.8)
        if not ok(x, y, 6): continue
        if k % 2: g.revolve([(0.0, 0.0), (2.6, 0.0), (2.9, 1.6), (1.6, 3.6), (0.0, 4.4)], 10, np.array((0.62, 0.52, 0.26)) * r.uniform(0.85, 1.05), 0.0, (x, y, 0.0))
        elif not nacht:
            for j in range(int(r.integers(3, 8))): I.put(g, LB.kuh(grast=r.random() < 0.7), x + r.uniform(-9, 9), y + r.uniform(-9, 9), 0.0, r.uniform(0, 6.28))
    return R.mesh(g), R.mesh(SW.laubbaum(np.random.default_rng(seed + 1), 1.0), instances=np.array(baeume, np.float32)), kam

def stadt(R, seed, kern=31.0, weit=330.0, licht=0.10, platz=(0.0, -78.0, 46.0, 30.0)):
    """Altstadt um einen Hof (Lille, Boerse): unregelmaessige Blockraender, enge Gassen, ein Platz suedlich davor (platz = Mitte x, y, halbe Breite, halbe Tiefe), Gaslaternen."""
    r = np.random.default_rng(seed); g = Geo(); putze = ((0.70, 0.42, 0.34), (0.80, 0.74, 0.62), (0.66, 0.36, 0.30), (0.84, 0.80, 0.70), (0.74, 0.66, 0.52)); rote = ((0.30, 0.31, 0.36), (0.44, 0.24, 0.19), (0.26, 0.27, 0.31))
    gx = [-weit]; gy = [-weit]
    while gx[-1] < weit: gx.append(gx[-1] + r.uniform(52, 96))
    while gy[-1] < weit: gy.append(gy[-1] + r.uniform(46, 84))
    lam = []
    for i in range(len(gx) - 1):
        for j in range(len(gy) - 1):
            x0, x1, y0, y1 = gx[i] + 4.5, gx[i + 1] - 4.5, gy[j] + 4.5, gy[j + 1] - 4.5; d = 10.5
            for (ax, ay, ex_, ey_, nx_, ny_) in ((x0, y0, 1, 0, 0, -1), (x1, y0, 0, 1, 1, 0), (x1, y1, -1, 0, 0, 1), (x0, y1, 0, -1, -1, 0)):
                Ls = (x1 - x0) if ex_ else (y1 - y0); s = 0.0
                while s < Ls - 7.0:
                    L = min(float(r.uniform(7.0, 14.0)), Ls - s); L = L if Ls - s - L > 7.0 else Ls - s; hh = float(r.choice([10.9, 14.2, 14.2, 17.5])); mx = ax + ex_ * (s + L / 2) - nx_ * d / 2; my = ay + ey_ * (s + L / 2) - ny_ * d / 2; s += L
                    if max(abs(mx), abs(my)) < kern + d or (abs(mx - platz[0]) < platz[2] + d / 2 and abs(my - platz[1]) < platz[3] + d / 2): continue
                    if max(abs(mx), abs(my)) < 170: hs = MU.mietshaus(r, L - 0.1, d, hh, np.array(putze[int(r.integers(len(putze)))]) * r.uniform(0.9, 1.05), rote[int(r.integers(3))], laden=r.random() < 0.3, licht=licht)
                    else: hs = Geo(); hs.box((-d / 2, -L / 2 + 0.05, 0.0), (d / 2, L / 2 - 0.05, hh), np.array(putze[int(r.integers(len(putze)))])); B.dach(hs, d / 2, L / 2 - 0.05, hh, hh + 0.42 * d, np.asarray(rote[int(r.integers(3))]), ue=0.2)
                    I.add(g, hs, I.tr(mx, my, 0.0) @ I.rz(math.atan2(-ny_, -nx_) + math.pi))
            if max(abs(gx[i]), abs(gy[j])) < 150: px, py = gx[i] + 3.6, gy[j] + 3.6; I.limb(g, (px, py, 0.0), (px, py, 3.6), 0.07, 0.05, (0.12, 0.13, 0.13), 5); g.box((px - 0.17, py - 0.17, 3.6), (px + 0.17, py + 0.17, 4.0), (1.0, 0.85, 0.55), 1.6); lam.append((px, py, 3.8))
    return R.mesh(g), lam
