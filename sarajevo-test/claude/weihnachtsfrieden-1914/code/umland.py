"""Umgebung fuer die Stationen der Bahnfahrt (reise.py), damit die Orte von oben nicht im Leeren stehen: Bauernland bei Tag und Nacht (Aachen, Belgien),
Stadt bei Nacht um die Boerse von Lille, Strassenzuege von Loewen. Alles SINNBILD (ortsuebliche Bebauung, kein Stadtplan); steht auf dem ebenen Boden der Orte (z = 0)."""
import math
import numpy as np
import drei
from drei import Geo
import innen as I
import bauten as B, schwandorf as SW, muenchen as MU, leben as LB

import drei as _drei
LOOK7 = _drei.LOOK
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
            if LOOK7:
                import natur; nr = np.random.default_rng(int(abs(px * 131.0 + py * 71.0) * 10) % 2147483647)
                if pap: natur.pappel(nr, 15.0, tuple(np.array((0.22, 0.32, 0.14)) * r.uniform(0.85, 1.1)), 0, g=g, x=px, y=py)
                else: sx_, sy_, sz_ = r.uniform(0.8, 1.15) * 0 + r.uniform(1.4, 2.0), r.uniform(1.2, 1.7), r.uniform(1.0, 1.5); I.add(g, natur.busch(nr, 1.0, natur.GRUEN, 0), I.tr(px, py, 0.0) @ I.rz(nr.uniform(0, 6.28)) @ I.sc(sx_ * 0.95, sy_ * 0.95, sz_ * 1.5))
                continue
            if pap: I.limb(g, (px, py, 0), (px, py, 3.0), 0.16, 0.12, (0.26, 0.20, 0.14), 5); hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.22, 0.32, 0.14)) * r.uniform(0.85, 1.1), 0.0, 7, 5); I.add(g, hs, I.tr(px, py, 8.5) @ I.sc(1.5, 1.5, 6.5))
            else: hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.24, 0.31, 0.15)) * r.uniform(0.8, 1.15), 0.0, 6, 4); I.add(g, hs, I.tr(px, py, 0.7) @ I.sc(r.uniform(1.4, 2.0), r.uniform(1.2, 1.7), r.uniform(1.0, 1.5)))
    for k in range(int((x1 - x0) / 11.0)):                                                                                              # Heuschober, Kuehe
        x, y = r.uniform(x0, x1), float(r.choice([-1, 1])) * r.uniform(frei + 8, yg[1] * 0.8)
        if not ok(x, y, 6): continue
        if k % 2: g.revolve([(0.0, 0.0), (2.6, 0.0), (2.9, 1.6), (1.6, 3.6), (0.0, 4.4)], 10, np.array((0.62, 0.52, 0.26)) * r.uniform(0.85, 1.05), 0.0, (x, y, 0.0))
        elif not nacht:
            for j in range(int(r.integers(3, 8))): I.put(g, LB.kuh(grast=r.random() < 0.7), x + r.uniform(-9, 9), y + r.uniform(-9, 9), 0.0, r.uniform(0, 6.28))
    if nacht and drei.LOOK:                                                                                                             # Runde 8: Nachtland – Tagfarben leuchteten unter dem Nachtlicht (gruene Buesche, rote Daecher): entsaettigen, abdunkeln; Fensterlicht bleibt
        def nd(d):
            d = np.array(d, np.float32); k = (d[:, 9] <= 0.0) | (d[:, 7] > d[:, 6]); c = d[k, 6:9]; m = c.mean(1, keepdims=True); d[k, 6:9] = (m + (c - m) * 0.30) * np.array((0.50, 0.54, 0.62), np.float32); return d
        return R.mesh(nd(g.data())), R.mesh(nd(SW.laubbaum(np.random.default_rng(seed + 1), 1.0).data()), instances=np.array(baeume, np.float32)), kam
    return R.mesh(g), R.mesh(SW.laubbaum(np.random.default_rng(seed + 1), 1.0), instances=np.array(baeume, np.float32)), kam

def stadt(R, seed, kern=31.0, weit=330.0, licht=0.10, platz=(0.0, -78.0, 46.0, 30.0), ton=1.0, satt=1.0):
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
    if ton != 1.0 or satt != 1.0:                                                                                                        # Nachtstadt: Flaechen dunkler und fahler (Leuchtfenster bleiben)
        for k in range(len(g.c)): c = np.asarray(g.c[k], np.float32); e = np.asarray(g.e[k], np.float32).reshape(c.shape[:-1] + (-1,))[..., :1]; m = c.mean(-1, keepdims=True); g.c[k] = np.where(e > 0, c, (m + (c - m) * satt) * ton).astype(np.float32)
    return R.mesh(g), lam

def weite(R, seed, art="land", lokal=(-900.0, -700.0, 900.0, 700.0), halb=6500.0, st=90.0, hoehe=None, dz=-0.5):
    """Weiter Grund um einen Schauplatz fuer die Kartenfluege (Runde „beste Qualitaet“): beim Hinein- und Hinausflug steht die Kamera senkrecht ueber dem Ort und
    sieht kilometerweit – das Ortsmodell (lokal = x0, y0, x1, y1) darf dann nicht im Leeren enden. EIN Boden mit weichen Flurfarben (Gewanne nur als sanfte
    Helligkeitsstufen), Waldstuecke und Feldgehoelze als Exemplare, Doerfer, die Bahn als Band nach Osten und Westen. art: land | nacht | rhein | stadt.
    hoehe(XX, YY) -> Gelaende (Rhein). Alles SINNBILD (ortsuebliche Landschaft, keine Karte). -> Liste von Netzen."""
    import front, reise
    r = np.random.default_rng(seed); g = Geo(); n = int(round(2 * halb / st)) + 1; X = np.linspace(-halb, halb, n); XX, YY = np.meshgrid(X, X); H = (lambda a, b: np.zeros_like(np.asarray(a, float))) if hoehe is None else hoehe; ZZ = H(XX, YY) + dz
    dunkel = art in ("nacht", "stadt"); F = np.array(((0.36, 0.40, 0.22), (0.43, 0.38, 0.23), (0.30, 0.36, 0.18), (0.46, 0.43, 0.27), (0.33, 0.30, 0.20)))
    if dunkel: F = F * 0.46 + np.array((0.0, 0.012, 0.03))
    if art == "stadt": F = F * 0.0 + np.array((0.14, 0.14, 0.15))
    n1 = np.clip(front._rausch(XX, YY, 520.0, seed) * 1.3 - 0.15, 0, 0.999) * 4.0; i0 = n1.astype(int); fr = (n1 - i0)[..., None]; C = F[i0] * (1 - fr) + F[np.minimum(i0 + 1, 4)] * fr
    pz = np.floor((XX * 0.8 + YY * 0.6) / 230.0 + 0.6 * front._rausch(XX, YY, 700.0, seed + 1)) + 31.0 * np.floor((YY * 0.8 - XX * 0.6) / 310.0); C = C * (0.90 + 0.20 * (np.modf(np.abs(np.sin(pz * 127.1) * 43758.5453))[0])[..., None])
    wald = np.clip((front._rausch(XX, YY, 900.0, seed + 2) - 0.58) * 6.0, 0, 1)
    if art == "rhein":
        wald = np.maximum(wald * (YY > 60), np.clip((ZZ - 98.0) / 10.0, 0, 1)); ws = ((YY < -14.0) & (YY > -700.0))[..., None]; C = np.where(ws, np.array((0.50, 0.54, 0.55)), C); ZZ = np.where(ws[..., 0], reise.Reise.WASSER - 0.05, ZZ); wald = wald * (~ws[..., 0])
    C = C * (1 - wald[..., None]) + np.array((0.20, 0.25, 0.12)) * (0.45 if dunkel else 1.0) * wald[..., None]
    P = np.stack([XX, YY, ZZ], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    mx, my = Q[:, :, 0].mean(1), Q[:, :, 1].mean(1); k = ~((mx > lokal[0] + st) & (mx < lokal[2] - st) & (my > lokal[1] + st) & (my < lokal[3] - st)); Q, CQ = Q[k], CQ[k]
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
    aussen = lambda x, y, rd=0.0: not (lokal[0] - rd < x < lokal[2] + rd and lokal[1] - rd < y < lokal[3] + rd)
    nass = lambda x, y: art == "rhein" and -720.0 < y < 0.0
    hz = lambda x, y: float(H(np.array(x), np.array(y)))
    for (xa, xb) in ((-halb, lokal[0]), (lokal[2], halb)): g.box((xa, -3.2, hz(xa, 0.0) + dz), (xb, 3.2, 0.32), tuple(c * (0.5 if dunkel else 1.0) for c in reise.SCHOTTER))          # die Bahn laeuft weiter
    baeume = []
    for i in range(5200):                                                                                                                # Waldstuecke (dicht) und einzelne Feldgehoelze
        x, y = r.uniform(-halb, halb, 2); w = float(np.clip((front._rausch(np.array(x), np.array(y), 900.0, seed + 2) - 0.58) * 6.0, 0, 1))
        if art == "rhein": w = max(w * (y > 60), float(np.clip((hz(x, y) - 98.0) / 10.0, 0, 1)))
        if not aussen(x, y) or nass(x, y) or abs(y) < 14 or (r.random() > w and r.random() > 0.05) or art == "stadt": continue
        baeume.append((x, y, hz(x, y) + dz, r.uniform(1.6, 2.6), *(np.clip(1.0 + r.normal(0, 0.12, 3), 0.7, 1.3) * (0.42 if dunkel else 1.0))))
    putz = ((0.80, 0.76, 0.66), (0.66, 0.42, 0.33), (0.74, 0.68, 0.56)); dach = ((0.46, 0.25, 0.19), (0.28, 0.28, 0.32))
    if art == "stadt":                                                                                                                   # Vorstaedte: lockere Haeuserzeilen bis weit hinaus, dann Felder
        for x in np.arange(-2400.0, 2400.0, 46.0):
            for y in np.arange(-2400.0, 2400.0, 52.0):
                d = math.hypot(x, y)
                if not aussen(x, y, -60.0) or r.random() < 0.15 + 0.75 * min(1.0, max(0.0, (d - 900.0) / 1500.0)): continue
                reise.haus(g, x + r.uniform(-8, 8), y + r.uniform(-8, 8), r.uniform(9, 13), r.uniform(16, 30), r.uniform(8, 12), float(r.choice([0.0, 90.0])), np.array(((0.44, 0.26, 0.22), (0.50, 0.44, 0.36), (0.40, 0.30, 0.26))[int(r.integers(3))]) * r.uniform(0.8, 1.1), (0.14, 0.14, 0.17), fenster=False, z=dz)
    else:
        for k in range(46):                                                                                                              # Doerfer: Kirche und zwei Dutzend Haeuser an einer Strasse
            cx, cy = r.uniform(-halb + 300, halb - 300, 2)
            if not aussen(cx, cy, 160.0) or nass(cx, cy) or abs(cy) < 120 or (art == "rhein" and hz(cx, cy) > 60): continue
            wk = r.uniform(0, math.pi); e = np.array((math.cos(wk), math.sin(wk))); nn = np.array((-e[1], e[0])); L = r.uniform(90, 170); c0 = np.array((cx, cy))
            g.quads([[(*(c0 - e * L - nn * 3.5), hz(cx, cy) + dz + 0.3), (*(c0 + e * L - nn * 3.5), hz(cx, cy) + dz + 0.3), (*(c0 + e * L + nn * 3.5), hz(cx, cy) + dz + 0.3), (*(c0 - e * L + nn * 3.5), hz(cx, cy) + dz + 0.3)]], (0.50, 0.46, 0.38) if not dunkel else (0.20, 0.20, 0.19))
            for s_ in np.arange(-L + 8, L - 8, 15.0):
                for sd in (-1, 1):
                    if r.random() < 0.25: continue
                    p = c0 + e * (s_ + r.uniform(-2, 2)) + nn * sd * r.uniform(10, 16); reise.haus(g, p[0], p[1], r.uniform(8, 11), r.uniform(11, 16), r.uniform(4.8, 6.6), math.degrees(wk) + 90.0, np.array(putz[int(r.integers(3))]) * r.uniform(0.9, 1.05) * (0.5 if dunkel else 1.0), tuple(c * (0.5 if dunkel else 1.0) for c in dach[int(r.integers(2))]), fenster=False, z=hz(p[0], p[1]) + dz)
            kx, ky = c0 + nn * 26.0; zk = hz(kx, ky) + dz; kc = tuple(c * (0.5 if dunkel else 1.0) for c in (0.80, 0.78, 0.72)); g.box((kx - 5, ky - 11, zk), (kx + 5, ky + 11, zk + 10.0), kc); g.box((kx - 3.2, ky - 17, zk), (kx + 3.2, ky - 11, zk + 21.0), kc); g.revolve([(4.4, 0.0), (0.05, 13.0)], 4, (0.18, 0.19, 0.22), 0.0, (kx, ky - 14, zk + 21.0))
            for i in range(22): a_ = r.uniform(0, 6.28); d_ = r.uniform(25, 120); baeume.append((cx + math.cos(a_) * d_, cy + math.sin(a_) * d_, hz(cx, cy) + dz, r.uniform(0.9, 1.5), *((0.42,) * 3 if dunkel else (1.0,) * 3)))
    out = [R.mesh(g)]
    if baeume: out.append(R.mesh(SW.laubbaum(np.random.default_rng(seed + 5), 1.0), instances=np.array(baeume, np.float32)))
    return out

def moewe(k, n=6):
    """Moewe im Flug (Flugrichtung +x), Fluegelschlag-Phase k von n."""
    g = Geo(); w = (0.93, 0.93, 0.91); gr = (0.62, 0.66, 0.70); a = math.sin(2 * math.pi * k / n); dz = 0.05 + 0.20 * a; I.limb(g, (-0.20, 0, 0), (0.18, 0, 0.01), 0.055, 0.04, w, 6); g.box((0.18, -0.012, -0.005), (0.25, 0.012, 0.02), (0.90, 0.70, 0.20))
    for s in (1, -1):
        A, B_, C, D = (0.10, 0.04 * s, 0.0), (-0.10, 0.04 * s, 0.0), (-0.07, 0.34 * s, dz), (0.07, 0.34 * s, dz); E_, F = (-0.10, 0.66 * s, dz * 1.5 - 0.04 * a), (0.0, 0.66 * s, dz * 1.5 - 0.04 * a)
        for q in ([A, B_, C, D], [D, C, E_, F]): g.quads([q, q[::-1]], gr if q[0] is D else w)
    return g

class Rheinleben:
    """Kleinigkeiten am Rhein, die von selbst geschehen (SINNBILDER): Moewen ueber dem Schleppzug (mit Fluegelschlag), ein Fischer im Nachen, Leute am Ufer,
    die dem Zug winken, Trockenmauern in den Weinbergen. Reine Funktion der Zeit."""
    NM = 6
    def __init__(self, R, W):
        import lechfeld as LF, stadtleben as SL
        self.R, self.W = R, W; r = np.random.default_rng(77); H = W.rhein_h; self.m_moewe = [R.mesh(moewe(k, self.NM)) for k in range(self.NM)]
        self.vg = [(r.uniform(0, 6.28), r.uniform(7, 26), r.uniform(4.5, 15.0), r.uniform(0.16, 0.30) * r.choice([-1, 1]), r.uniform(-8, 30), r.uniform(-14, 10), r.uniform(0, 1)) for _ in range(18)]
        g = Geo(); st = (0.56, 0.52, 0.44)                                                                                           # Trockenmauern der Weinbergterrassen, den Hang entlang
        for y in (74.0, 104.0, 136.0, 170.0, 206.0, 244.0, 284.0):
            x = -700.0 + r.uniform(0, 30)
            while x < 700.0:
                L = r.uniform(26.0, 60.0)
                if not ((-200 < x < 360 and y < 180) or (abs(x - 70) < 40 and y > 260)):
                    z0, z1 = float(H(x, y)), float(H(x + L, y)); c = tuple(np.array(st) * r.uniform(0.85, 1.08)); g.quads([[(x, y, z0 - 0.4), (x + L, y, z1 - 0.4), (x + L, y, z1 + 1.1), (x, y, z0 + 1.1)], [(x, y + 0.6, z0 + 1.1), (x, y, z0 + 1.1), (x + L, y, z1 + 1.1), (x + L, y + 0.6, z1 + 1.1)]], c)
                x += L + r.uniform(4.0, 16.0)
        # Nachen mit Fischer (sitzt, Angel), am Nordufer verankert
        bx, by = -46.0, -19.5; hz = (0.30, 0.22, 0.14); self.boot = (bx, by); b = Geo(); b.box((-2.1, -0.62, 0.0), (2.1, 0.62, 0.42), hz); b.box((-1.9, -0.50, 0.42), (1.9, 0.50, 0.44), (0.20, 0.15, 0.10)); b.tris([[(2.1, -0.62, 0.0), (2.1, 0.62, 0.0), (3.0, 0, 0.36)], [(2.1, 0.62, 0.42), (2.1, -0.62, 0.42), (3.0, 0, 0.42)], [(2.1, -0.62, 0.0), (3.0, 0, 0.36), (2.1, -0.62, 0.42)], [(2.1, 0.62, 0.42), (3.0, 0, 0.36), (2.1, 0.62, 0.0)], [(2.1, -0.62, 0.42), (3.0, 0, 0.36), (3.0, 0, 0.42)], [(3.0, 0, 0.42), (3.0, 0, 0.36), (2.1, 0.62, 0.42)]], hz)
        b.box((-0.5, -0.6, 0.40), (-0.2, 0.6, 0.46), (0.36, 0.27, 0.17)); f = I.figur(coat=(0.30, 0.33, 0.42), legs=(0.24, 0.22, 0.20), sit=True, seat=0.46, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.12); LF.gesicht(f, 23, "schnauz")
        I.add(b, f, I.tr(-0.35, 0.0, 0.0) @ I.rz(-math.pi / 2)); hd = f.hands[1]; p0 = np.array((-0.35 + hd[1], -hd[0], hd[2])); I.limb(b, tuple(p0), (p0[0] + 0.2, p0[1] - 2.6, p0[2] + 1.3), 0.014, 0.008, (0.55, 0.45, 0.25), 5); self.m_boot = R.mesh(b)
        # Leute am Ufer, die winken: 8 Armphasen je Gestalt
        self.m_wink = []; self.wink = []
        for v, (col, rock, hair) in enumerate((((0.86, 0.84, 0.78), (0.34, 0.30, 0.36), (0.35, 0.24, 0.15)), ((0.30, 0.28, 0.30), (0.22, 0.21, 0.24), (0.22, 0.18, 0.14)), ((0.62, 0.52, 0.40), (0.30, 0.26, 0.22), (0.50, 0.38, 0.22)))):
            L = []
            for k in range(8):
                a = math.sin(2 * math.pi * k / 8); f = I.figur(h=1.62 if v == 0 else (1.74 if v == 1 else 1.30), coat=col, legs=rock, hair=hair, skirt=1 if v == 0 else 0, long_hair=True if v == 0 else None, arms=((0.1, 0.1), (2.75 + 0.10 * a, 0.5 + 0.35 * a)), spread=0.25 + 0.2 * a)
                LF.gesicht(f, 31 + v, None); L.append(R.mesh(f))
            self.m_wink.append(L)
        for (x, v, ph) in ((-30.0, 0, 0.0), (-28.9, 2, 0.4), (-12.0, 1, 0.7), (22.0, 0, 0.2), (23.2, 1, 0.55), (58.0, 2, 0.1), (59.0, 0, 0.8), (96.0, 1, 0.3)): self.wink.append((x, -8.6, float(H(x, -8.6)), v, ph))
        if LOOK7:                                                                                                                  # Runde 7c: mehr Leute am Leinpfad (auch dort, wo der Zug bei 214–246 s faehrt), Gaense am Ufer – alles SINNBILDER
            for (x, v, ph) in ((128.0, 0, 0.15), (129.1, 2, 0.6), (164.0, 1, 0.35), (197.0, 2, 0.05), (198.0, 0, 0.5), (199.2, 2, 0.8), (236.0, 1, 0.25), (268.0, 0, 0.7), (269.1, 1, 0.1), (305.0, 2, 0.45)): self.wink.append((x, -8.6, float(H(x, -8.6)), v, ph))
            import leben as LB_; self.m_gans = R.mesh(LB_.gans()); self.gans = [(r.uniform(-60, 330), r.uniform(-13.5, -10.5), r.uniform(0, 6.28), r.uniform(0.15, 0.4)) for _ in range(22)]
        self.m_mauer = R.mesh(g)
    def bild(self, cam, t):
        R, W = self.R, self.W; R.draw(self.m_mauer); xs = W.schlepp_x(t); bx, by = self.boot; R.draw(self.m_boot, I.tr(bx, by, W.WASSER - 0.12 + 0.04 * math.sin(t * 1.3)) @ I.ry(0.03 * math.sin(t * 0.9)))
        if LOOK7 and cam.eye[2] < 140.0:
            for (x, y, w0, v_) in self.gans: R.draw(self.m_gans, I.tr(x + 0.9 * math.sin(t * v_ * 0.5 + w0), y + 0.5 * math.sin(t * 0.21 + w0 * 2), W.WASSER - 0.17 + 0.025 * math.sin(t * 1.7 + w0)) @ I.rz(w0 + 0.5 * math.sin(t * 0.3 + w0)))
        if cam.eye[2] < 140.0:
            for (x, y, z, v, ph) in self.wink: k = int((t * 1.6 + ph) * 8) % 8; R.draw(self.m_wink[v][k], I.tr(x, y, z) @ I.rz(math.pi / 2 + 0.25 * math.sin(x)))
            for (w0, rad, z, om, cx, cy, ph) in self.vg:
                w = w0 + om * t * 6.28 / max(rad, 1.0) * 5.0; x, y = xs + cx + rad * math.cos(w), -34.0 + cy + 0.6 * rad * math.sin(w); ri = math.atan2(0.6 * math.cos(w) * math.copysign(1, om), -math.sin(w) * math.copysign(1, om))
                R.draw(self.m_moewe[int((t * 3.2 + ph) * self.NM) % self.NM], I.tr(x, y, W.WASSER + z + 0.5 * math.sin(t * 0.7 + ph * 6)) @ I.rz(ri) @ I.sc(1.5, 1.5, 1.5))
