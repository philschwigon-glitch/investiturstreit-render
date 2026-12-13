"""Leben in Schwandorf am Abend des 1. August 1914 (zu schwandorf.py): Kleinigkeiten, die von selbst geschehen.
BELEGT ist nur: Am 1. August wurde die Mobilmachung durch Anschlaege bekannt gemacht (Wortlaut des Plakats sinngemaess). ALLES andere ist ANGENOMMEN
(ortsuebliches Abendleben): Brunnen, Laternen, Linden, Baenke, drei Anschlagstellen, Zulauf der Leute, Spaziergaenger, Fuhrwerk, Kinder, Hund, Huehner, Kaminrauch,
Wenzl mit der Zeitung auf der Bank.
Regel: Wer sich bewegt, bewegt die Beine (Gangphasen haengen an der Wegstrecke). Alles ist eine reine Funktion der Zeit."""
import math
import numpy as np
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, ort, schwandorf as SW, bauten as B

def buerger(v, gang=None, amp=1.0):
    """Mengenfigur Zivil (Blick +x): 0 Buerger im dunklen Anzug mit Hut, 1 Arbeiter in Hemd und Weste mit Schiebermuetze, 2 Frau in Bluse und langem Rock, 3 Frau im dunklen Kleid, 4 Bub."""
    ph = None if gang is None else gang / (2 * math.pi)
    if v == 0: return LF.mann(ph, col=(0.20, 0.20, 0.23), hut=(0.14, 0.13, 0.13), gepaeck=False, gewehr=False, hose=(0.17, 0.17, 0.19), amp=amp)
    if v == 1: return LF.mann(ph, col=(0.74, 0.70, 0.60), hut=(0.34, 0.30, 0.24), gepaeck=False, gewehr=False, hose=(0.30, 0.26, 0.21), amp=amp)
    if v == 4: return LF.mann(ph, col=(0.62, 0.60, 0.52), muetze=False, gepaeck=False, gewehr=False, hose=(0.26, 0.24, 0.22), haar=(0.50, 0.38, 0.22), amp=amp)
    col, rock = (((0.86, 0.84, 0.78), (0.34, 0.30, 0.36)) if v == 2 else ((0.30, 0.26, 0.26), (0.26, 0.22, 0.22)))
    g = LF.mann(ph, col=col, muetze=False, gepaeck=False, gewehr=False, hose=rock, haar=(0.30, 0.20, 0.12), amp=amp * 0.6); sw = 0.0 if ph is None else 0.05 * amp * math.sin(2 * math.pi * ph)
    r = Geo(); r.revolve([(0.17, 0.98), (0.20, 0.80), (0.30, 0.10), (0.31, 0.06), (0.0, 0.06)], 10, rock); I.add(g, r, I.tr(sw, 0, 0) @ I.sc(1.0, 0.9, 1.0)); g.sphere((-0.10, 0.0, 1.66), 0.07, (0.30, 0.20, 0.12), 0.0, 6, 4); return g

def tafel(g, S, x, y, ang, r):
    """Anschlagtafel (Front lokal -y): zwei Pfosten, Bretterwand, Daechlein; darauf die Bekanntmachung und ein zweiter Zettel. -> Mitte des Plakats (Welt)."""
    z = float(S.h(x, y)); M = I.tr(x, y, z) @ I.rz(ang); t = Geo()
    for q in (-1.55, 1.55): I.limb(t, (q, 0.06, 0.0), (q, 0.06, 2.95), 0.075, 0.07, (0.26, 0.18, 0.12))
    for q in np.arange(-1.5, 1.5, 0.25): t.box((q, 0.0, 1.0), (q + 0.245, 0.05, 2.8), np.array((0.34, 0.23, 0.15)) * r.uniform(0.85, 1.1))
    t.quads([[(-1.75, -0.22, 2.86), (1.75, -0.22, 2.86), (1.75, 0.08, 3.04), (-1.75, 0.08, 3.04)], [(-1.75, 0.08, 3.04), (1.75, 0.08, 3.04), (1.75, 0.30, 2.86), (-1.75, 0.30, 2.86)]], (0.30, 0.17, 0.14)); I.add(g, t, M)
    W = lambda p: (M @ np.array((p[0], p[1], p[2], 1.0)))[:3]; D = lambda p: (M[:3, :3] @ np.asarray(p, float))
    im = ort.blatt(760, 1040, [("Bekanntmachung.", 0.092, True, 0.022), ("-", 0, 0, 0.03), ("Mobilmachung", 0.128, True, 0.014), ("befohlen.", 0.104, True, 0.04), ("-", 0, 0, 0.035), ("Erster Mobilmachungstag:", 0.064, True, 0.018), ("2. August 1914.", 0.094, True, 0.05)], spalten=1, seed=3)
    ort.druck(g, im, W((-0.56, -0.03, 2.68)), D((1.12, 0, 0)), D((0, 0, -1.53)), D((0, -1, 0)), papier=(0.80, 0.76, 0.64), emi=0.0)
    im = ort.blatt(420, 560, [("Amtliches", 0.11, True, 0.03), ("-", 0, 0, 0.03)], spalten=2, seed=5); ort.druck(g, im, W((0.72, -0.03, 2.45)), D((0.66, 0, 0)), D((0, 0, -0.88)), D((0, -1, 0)), papier=(0.66, 0.62, 0.50), emi=0.0)
    return tuple(float(v) for v in W((0.0, -0.05, 1.93)))

class Stadtleben:
    NV = 5; NP = 16
    def __init__(self, S):
        self.S = S; R = self.R = S.R; r = self.r = np.random.default_rng(81); g = Geo(); P = np.asarray(SW.MARKT, float)
        def richt(s):
            k = 0 if s < 0.5 else 1; e = P[k + 1] - P[k]; return math.atan2(e[1], e[0])
        # ---- Marktbrunnen, Laternen, Linden, Baenke
        fx, fy, fz = S.markt(0.46, 0.0); g.revolve([(2.5, -0.3), (2.5, 0.75), (2.15, 0.75), (2.15, 0.30), (0.34, 0.30), (0.30, 2.5), (0.55, 2.6), (0.55, 2.75), (0.08, 3.2)], 12, (0.62, 0.60, 0.56), 0.0, (fx, fy, fz)); g.revolve([(2.14, 0.62), (0.0, 0.62)], 12, (0.22, 0.32, 0.38), 0.0, (fx, fy, fz)); self.brunnen = (fx, fy, fz)
        self.fest = [(fx, fy)]
        for s, q in ((0.06, 7.5), (0.20, -8.0), (0.34, 8.0), (0.52, -7.5), (0.66, 7.0), (0.80, -6.5), (0.93, 6.0)):
            x, y, z = S.markt(s, q); I.limb(g, (x, y, z), (x, y, z + 3.3), 0.06, 0.04, (0.10, 0.11, 0.11)); g.box((x - 0.17, y - 0.17, z + 3.3), (x + 0.17, y + 0.17, z + 3.75), (0.95, 0.86, 0.60), 0.4); g.revolve([(0.26, 0.0), (0.03, 0.22)], 4, (0.10, 0.11, 0.11), 0.0, (x, y, z + 3.75)); self.fest.append((x, y))
        self.linden = []
        for s, q in ((0.27, -5.5), (0.385, -8.6), (0.64, 4.0), (0.76, -4.5)):
            x, y, z = S.markt(s, q); I.put(g, SW.laubbaum(r, 1.35), x, y, z, 0.0); self.linden.append((x, y)); self.fest.append((x, y))
        def bank(x, y, z, ang):
            b = Geo(); b.box((-0.9, -0.22, 0.40), (0.9, 0.22, 0.46), (0.40, 0.30, 0.18)); b.box((-0.9, 0.20, 0.46), (0.9, 0.26, 0.92), (0.40, 0.30, 0.18))
            for q in (-0.8, 0.8): b.box((q - 0.04, -0.2, 0.0), (q + 0.04, 0.24, 0.40), (0.16, 0.16, 0.17))
            I.add(g, b, I.tr(x, y, z) @ I.rz(ang))
        # ---- Wenzl, 18, sitzt mit der Zeitung auf der Bank unter der Linde (Sitz lokal: Blick -y der Bank = zum Platz)
        s0, q0 = 0.42, -7.4; bx, by, bz = S.markt(s0, q0); ba = richt(s0) + math.pi; bank(bx, by, bz, ba); self.fest.append((bx, by)); blick = ba - math.pi / 2; self.wenzl = (bx, by, bz); self.wenzl_blick = blick
        f = LF.gesicht(I.figur(h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=(0.70, 0.54, 0.28), style="kurz", sit=True, seat=0.46, reach=((0.40, 0.25, 0.98), (0.40, -0.25, 0.98)), nod=0.38), art=2, haar=(0.70, 0.54, 0.28))
        m = Geo(); hr = f.hr; m.revolve([(hr * 0.98, hr * 0.42), (hr * 1.10, hr * 0.74), (hr * 0.9, hr * 1.02), (0.01, hr * 1.10)], 18, (0.27, 0.25, 0.21)); m.box((hr * 0.7, -hr * 0.62, hr * 0.42), (hr * 1.5, hr * 0.62, hr * 0.50), (0.20, 0.18, 0.15)); I.add(f, m, f.Hd)
        hl, hr_ = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); mm = (hl + hr_) / 2; O = mm + (0.18, 0.29, 0.22); U = np.array((0.0, -0.58, 0.0)); Vv = np.array((-0.22, 0.0, -0.36)); N = np.cross(Vv, U); N /= np.linalg.norm(N); N = N if N[2] > 0 else -N
        im = ort.blatt(900, 640, [("Schwandorfer Tagblatt", 0.070, True, 0.012), ("-", 0, 0, 0.02), ("Wie es zum Kriege kam.", 0.060, True, 0.03)], spalten=4, seed=9, rahmen=False); ort.druck(f, im, O, U, Vv, N, papier=(0.80, 0.77, 0.68), emi=0.0, hub=0.003)
        self.m_wenzl = (R.mesh(f), I.place(bx + 0.12 * math.cos(blick), by + 0.12 * math.sin(blick), bz, blick))
        for s, q in ((0.22, 7.6), (0.63, -6.6)): x, y, z = S.markt(s, q); bank(x, y, z, richt(s) + (0 if q > 0 else math.pi)); self.fest.append((x, y))
        # ---- drei Anschlagstellen: am unteren Markt, in der Mitte (vor Wenzls Bank), oben vor der Kirche
        self.tafeln = []
        for s, q in ((0.16, 3.0), (0.52, -5.5), (0.86, 2.0)):
            x, y, z = S.markt(s, q); ang = richt(s) + (0.0 if q > 0 else math.pi) + (-0.6 if q > 0 else 0.6); pl = tafel(g, S, x, y, ang, r); nx, ny = math.sin(ang), -math.cos(ang); self.tafeln.append((x, y, z, nx, ny, pl)); self.fest.append((x, y))
        # ---- Faesser, Handkarren, Waescheleinen in den Hoefen
        for s, q in ((0.10, -9.0), (0.56, 8.6), (0.70, -7.4)):
            x, y, z = S.markt(s, q)
            for k in range(3): g.revolve([(0.26, 0.0), (0.33, 0.35), (0.26, 0.72), (0.0, 0.72)], 9, (0.36, 0.26, 0.16), 0.0, (x + 0.7 * k, y + 0.2 * (k % 2), z))
        n = 0
        while n < 14:
            x = r.uniform(SW.KERN[0] - 260, SW.KERN[0] + 260); y = r.uniform(SW.KERN[1] - 240, SW.KERN[1] + 220)
            if not S.frei(x, y, 3.0) or float(S.ras(S.r_haus, x, y)) < 0.08: continue
            z = float(S.h(x, y)); a = r.uniform(0, math.pi); L = r.uniform(4.0, 6.5); c, s_ = math.cos(a), math.sin(a); n += 1
            for e in (-1, 1): I.limb(g, (x + e * c * L / 2, y + e * s_ * L / 2, z), (x + e * c * L / 2, y + e * s_ * L / 2, z + 1.9), 0.05, 0.04, (0.32, 0.24, 0.16), 5)
            for k in range(int(L / 0.9)):
                u = -L / 2 + 0.5 + k * 0.9; w = r.uniform(0.5, 0.8); hh = r.uniform(0.6, 1.0); col = ((0.93, 0.92, 0.88), (0.90, 0.90, 0.92), (0.72, 0.78, 0.86), (0.90, 0.84, 0.74))[int(r.integers(4))]
                q4 = [(x + c * (u - w / 2), y + s_ * (u - w / 2), z + 1.85), (x + c * (u + w / 2), y + s_ * (u + w / 2), z + 1.85), (x + c * (u + w / 2), y + s_ * (u + w / 2), z + 1.85 - hh), (x + c * (u - w / 2), y + s_ * (u - w / 2), z + 1.85 - hh)]; g.quads([q4, q4[::-1]], col)
        self.m_klein = R.mesh(g)
        # ---- Mengenfiguren: stehend, 16 Gangphasen, kleine Tritte
        self.m_st = [R.mesh(buerger(v)) for v in range(self.NV)]; self.m_ge = [[R.mesh(buerger(v, 2 * math.pi * k / self.NP)) for k in range(self.NP)] for v in range(self.NV)]
        # ---- Zulauf zu den Anschlaegen: je Tafel 26 Leute, die von ihrem Platz aufbrechen und sich davor sammeln
        self.zu = []
        for k, (x, y, z, nx, ny, pl) in enumerate(self.tafeln):
            s_t = (0.16, 0.52, 0.86)[k]
            for j in range(26):
                a = r.uniform(-1.25, 1.25); d = 2.5 + 0.6 * (j // 5) + r.uniform(0, 0.5); c, s_ = math.cos(a), math.sin(a); tx = x + (nx * c - ny * s_) * d; ty = y + (ny * c + nx * s_) * d
                for _ in range(20):
                    ox, oy, _z = S.markt(float(np.clip(s_t + r.uniform(-0.30, 0.30), 0.0, 1.0)), r.uniform(-9.0, 9.0))
                    if math.hypot(ox - tx, oy - ty) > 14.0 and all(math.hypot(ox - fx_, oy - fy_) > 1.5 for fx_, fy_ in self.fest): break
                self.zu.append((ox, oy, tx, ty, r.uniform(0.0, 5.0) + 0.6 * (j // 5), int(r.choice([0, 0, 1, 1, 2, 3, 4])), r.uniform(0, 6.283), math.atan2(y - ty, x - tx) + r.uniform(-0.2, 0.2), r.uniform(1.35, 1.75), r.uniform(0.94, 1.06)))
        # ---- Spaziergaenger (Herde-Baukasten), Kinder und Hund am Brunnen, Huehner in den Hoefen
        anker = []
        while len(anker) < 34:
            x, y, _z = S.markt(r.uniform(0.0, 1.0), r.uniform(-8.0, 8.0))
            if all(math.hypot(x - a_, y - b_) > 2.5 for a_, b_ in self.fest): anker.append((x, y))
        for w in S.wege:
            if len(anker) < 60 and math.hypot(w[0, 0] - SW.KERN[0], w[0, 1] - SW.KERN[1]) < 260 and r.random() < 0.5: anker.append((float(w[len(w) // 2, 0]), float(w[len(w) // 2, 1])))
        self.anker = anker; self.h_leute = LB.Herde(R, lambda v, kopf, gang, amp: buerger(v, gang, amp), len(anker), r, farben=4, tempo=1.05, schritt=1.4, T=(8.0, 19.0), streu=3.2, gr=(0.94, 1.05), kopf_geh=0.0, schau=0.0, meide=np.array(self.fest), phasen=16, mensch=True); self.h_leute.NK = 1
        self.m_kind = [R.mesh(buerger(4, 2 * math.pi * k / 8)) for k in range(8)]; self.m_hund = [R.mesh(LB.hund(gang=2 * math.pi * k / 8)) for k in range(8)]
        hof = []
        while len(hof) < 9:
            x = r.uniform(SW.KERN[0] - 240, SW.KERN[0] + 240); y = r.uniform(SW.KERN[1] - 220, SW.KERN[1] + 200)
            if S.frei(x, y, 3.5) and float(S.ras(S.r_haus, x, y)) > 0.10: hof.append((x, y))
        self.hof = hof; self.h_huhn = LB.Herde(R, lambda v, kopf, gang, amp: LB.huhn(pickt=kopf, gang=gang, farbe=((0.62, 0.36, 0.18), (0.86, 0.84, 0.78))[v]), 36, r, farben=2, tempo=0.5, schritt=0.22, T=(5.0, 11.0), streu=2.4, gr=(0.9, 1.1), kopf_geh=0.2, schau=0.2)
        # ---- Fuhrwerk: Planwagen mit Zweigespann faehrt im Schritt ueber den Markt
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, r, last="plane"); self.m_wagen = R.mesh(wg); self.m_paar = []
        for k in range(12):
            ph = 2 * math.pi * k / 12; pg = Geo()
            for sy_, cc, d in ((-0.45, (0.36, 0.26, 0.17), 0.0), (0.45, (0.22, 0.16, 0.12), 1.1)): I.put(pg, LB.pferd(cc, geschirr=True, gang=ph + d), 0.0, sy_, 0.03 * abs(math.sin(ph + d)))
            self.m_paar.append(R.mesh(pg))
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 8, 6); self.m_rauch = R.mesh(d_); kk = np.array(S.kamine); self.rauch = kk[r.choice(len(kk), min(60, len(kk)), replace=False)]

    def fuhrwerk(self, t):
        """-> (x, y, z, Winkel, Wegstrecke): im Schritt (1,25 m/s) die Marktachse hinauf, 4 m rechts der Mitte."""
        P = np.asarray(SW.MARKT, float); L = np.hypot(*(P[1:] - P[:-1]).T); weg = (12.0 + 1.25 * t) % (L.sum() + 30.0) - 15.0; s = weg / L.sum(); x, y, z = self.S.markt(float(np.clip(s, -0.08, 1.08)), -3.6); k = 0 if s < L[0] / L.sum() else 1; e = P[k + 1] - P[k]
        a0 = math.atan2(*(P[1] - P[0])[::-1]); a1 = math.atan2(*(P[2] - P[1])[::-1]); u = np.clip((weg - L[0] + 6.0) / 12.0, 0, 1); return (x, y, z, a0 + (a1 - a0) * LB._sm(u), weg)

    def bild(self, t, zulauf=0.0, cam=None, wenzl=True):
        """t = Weltzeit in Sekunden; zulauf = Sekunden, seit die Anschlaege haengen (davor <= 0: alle sind noch an ihrem Platz)."""
        R, S = self.R, self.S; R.draw(self.m_klein)
        if wenzl: R.draw(*self.m_wenzl)
        for (ox, oy, tx, ty, td, v, w0, w1, tempo, gr) in self.zu:
            d = math.hypot(tx - ox, ty - oy); T = d / tempo; u = zulauf - td; wg = math.atan2(ty - oy, tx - ox)
            if u <= 0: x, y, w, m = ox, oy, w0, self.m_st[v]
            elif u < 0.6: x, y, w, m = ox, oy, w0 + ((wg - w0 + math.pi) % (2 * math.pi) - math.pi) * LB._sm(u / 0.6), self.m_st[v]
            elif u < 0.6 + T: p = LB._trap(u - 0.6, T, 0.35); q = max(1, round(d / 1.5)) * p; x, y, w, m = ox + (tx - ox) * p, oy + (ty - oy) * p, wg, self.m_ge[v][int(q * self.NP) % self.NP]
            else: x, y, w, m = tx, ty, wg + ((w1 - wg + math.pi) % (2 * math.pi) - math.pi) * LB._sm((u - 0.6 - T) / 0.6), self.m_st[v]
            R.draw(m, I.place(x, y, float(S.h(x, y)), w) @ I.sc(gr, gr, gr))
        self.h_leute.zeichne(t, lambda i, tt: self.anker[i], z=lambda x, y: float(S.h(x, y)))
        self.h_huhn.zeichne(t, lambda i, tt: self.hof[i % len(self.hof)], z=lambda x, y: float(S.h(x, y)))
        fx, fy, fz = self.brunnen
        for j in range(3):                                                                  # drei Buben rennen um den Brunnen, der Hund hinterher
            rr = 6.5 + 0.7 * j; a = -(2.6 * t / rr) - j * 0.55; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); R.draw(self.m_kind[int(2.6 * t / 1.25 * 8 + j * 3) % 8], I.place(x, y, float(S.h(x, y)), a - math.pi / 2) @ I.sc(0.64, 0.64, 0.64))
        rr = 7.0; a = -(2.6 * t / rr) - 2.2; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); R.draw(self.m_hund[int(2.6 * t / 0.9 * 8) % 8], I.place(x, y, float(S.h(x, y)), a - math.pi / 2))
        x, y, z, an, weg = self.fuhrwerk(t); R.draw(self.m_wagen, I.place(x, y, z, an)); R.draw(self.m_paar[int(weg / 1.7 * 12) % 12], I.place(x + math.cos(an) * 4.3, y + math.sin(an) * 4.3, z, an))
        for i, p in enumerate(self.rauch):
            for j in range(6): u = ((t * 0.10 + j / 6.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(self.m_rauch, I.place(p[0] + 9.0 * u * u + w_ * u, p[1] - 3.0 * u * u, p[2] + 0.2 + 6.0 * u, 0.0, 0.3 + 1.8 * u), alpha=0.16 * min(1.0, u * 8) * (1 - u) ** 1.5, lit=0.35, depth_write=False)
