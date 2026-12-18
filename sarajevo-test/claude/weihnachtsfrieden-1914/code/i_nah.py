"""Block I (Gheluvelt), das Nahe: ausgearbeitete Figuren fuer die Einstellungen auf Augenhoehe (Szene i_gheluvelt.py, Welt gheluvelt.py).
Jede Handlung ist eine reine Funktion der Zeit ta (Sekunden der Aufnahme). Ruhende Figuren werden EINMAL gebaut (G.fest), nur wer sich bewegt, je Bild neu.
Wenzl: ueberall dieselbe Figur (GH.nah(wenzl=True): 1,68 m, blond, Straehne vorn rechts unter dem Muetzenrand).
ANNAHMEN: alle Gesten und Stellungen sind gestellt (das umgedrehte Kochgeschirr, der Blick auf die Graeber, der Postkartenschreiber, Wenzl am Abend mit der Muetze in den Haenden);
der Kompaniefuehrer traegt dieselbe Muetze wie die Mannschaft. Ueberliefert sind nur die Vorgaenge selbst (Sprechertext, quellen/recherche-regiment-okt1914.md)."""
import math
import numpy as np
from drei import Geo
import innen as I, gheluvelt as GH
from gheluvelt import nah, liegend, gewehr98, kopfzeug, hz, sm, T_AUF, T_HINTEN, T_HALT, T_FEUER

B_SITZ = ((0.26, 0.28), (0.50, -0.02)); TRAG = ((0.40, 0.04, 1.16), (0.16, -0.17, 0.98))                    # Beine im Sitzen am Boden · Gewehr vor dem Leib getragen
def rest(ta, t1=T_HALT, v=2.0, w=0.7):
    """Weg, der bis zum Halt bei t1 noch bleibt (weiches Abbremsen statt Stehenbleiben in einem Bild)."""
    d = t1 - ta
    return v * d if d >= w else 0.0 if d <= -w else v * (d + w) ** 2 / (4 * w)
def anlauf(u, v, w=0.6):
    """Weg nach u Sekunden bei weichem Anlaufen auf das Tempo v."""
    return 0.0 if u <= 0 else v * u * u / (2 * w) if u < w else v * (u - w / 2)
def welt(M, p): return (M @ np.append(np.asarray(p, float), 1.0))[:3]

class Nah:
    def __init__(self, G):
        self.G = G; A = G.hinten; wx, wy, _ = G.wenzl; sx, sy_, _ = G.schreiber
        A.weg |= (np.abs(A.x0 - 392.0) < 1.5) & (A.y > wy - 0.8) & (A.y < sy_ + 3.2)               # Platz fuer Wenzl und den Schreiber im hintersten Glied
        A.weg |= (np.abs(A.x0 - 359.5 - 32.5) < 1.5) & (np.abs(A.y - wy) < 4.2)                                         # ... und fuer die Gruppe, bei der die Schuesse einschlagen (dieselben Rotten)
        self.lg = np.nonzero((np.abs(A.x0 - 389.0) < 5.5) & (A.y > -20.0) & (A.y < 10.0) & ~A.weg)[0]; A.nahm[self.lg] = True
        K = G.kol; self.kn = [(gl, ro) for gl in (23, 24, 25) for ro in (2, 3)]
        for gl, ro in self.kn: K.nahm[gl * 4 + ro] = True
    def hauch(self, p, ta, ph=0.0, k=1.0):
        """Atemwolke vor dem Mund (kalter Morgen): kleine, rasch vergehende Dunstkugel."""
        R = self.G.R; u = ((ta + ph) / 3.4) % 1.0
        if u < 0.30: v = u / 0.30; R.draw(self.G.m_rauch, I.place(p[0], p[1], p[2] + 0.05 * v, 0.0, 0.035 + 0.10 * v), alpha=0.16 * k * (1 - v) * min(1.0, v * 6.0), depth_write=False)

    # ------------------------------------------------------------------------------------------------ 28.10., Tag: das Flugzeug
    def tag(self, ta, cam):
        """Wenzl und drei Kameraden schiessen auf das Flugzeug (376,1–378,6); der Unteroffizier erkennt das Kreuz und winkt ab (378,6). Die Gewehre folgen dem Flugzeug."""
        G = self.G; cx, cy, _ = G.MO["lager"]; z0 = hz(cx, cy); fx, fy, fz, _, _ = G.flug(min(max(ta, 375.4), 379.2)); wk = math.atan2(fy - cy, fx - cx); el = math.atan2(fz - z0 - 1.4, math.hypot(fx - cx, fy - cy)); g = Geo()
        for i, (dx, dy, art, bart, t0, da) in enumerate(((0.0, 0.0, 2, None, 376.25, 0.0), (1.5, 1.0, 5, "schnauz", 376.1, 0.05), (-1.0, 1.7, 7, None, 376.5, -0.06), (0.9, -1.5, 8, None, 376.05, 0.04))):
            ab = sm(378.75 + 0.22 * i, 379.6 + 0.22 * i, ta); k = sm(t0, t0 + 0.6, ta) * (1 - ab); schau = sm(374.1 + 0.2 * i, 374.9 + 0.2 * i, ta); d = np.array((math.cos(el), 0.08, math.sin(el))); rec = 0.0; fl = False
            for n in range(2):
                tj = t0 + 0.9 + 1.2 * n + 0.1 * i
                if tj < 378.6 and ta >= tj: rec = max(rec, math.exp(-(ta - tj) * 9.0)); fl = fl or ta - tj < 0.07
            r1 = np.array((0.12, -0.16, 1.34)) - d * 0.045 * rec; l1 = r1 + d * 0.33; r0 = np.array((0.22, -0.17, 1.00)); l0 = np.array((0.47, 0.03, 1.15)); rr = r0 + (r1 - r0) * k; ll = l0 + (l1 - l0) * k
            kw = dict(rucksack=False, lean=-0.14 * k, nod=-0.50 * schau * (1 - 0.3 * k) * (1 - ab) + (0.28 * ab if i == 0 else 0.0), reach=(tuple(ll), tuple(rr)), turn=0.25 * (1 - k) * schau * (1 - ab) - (1.05 * sm(379.3, 380.1, ta) if i == 0 else 0.0))
            f = nah("muetze", art, wenzl=True, **kw) if i == 0 else nah("muetze", art, bart=bart, h=1.73 + 0.03 * (i % 3), **kw); x, y = cx + dx, cy + dy; M = I.place(x, y, hz(x, y), wk + da); I.add(g, f, M); a, b = gewehr98(g, f.hands[0], f.hands[1], M)
            if fl: G.blitze.append((b[0], b[1], b[2], 0.075, 1))
        w = sm(378.6, 378.9, ta) * (1 - sm(381.2, 381.8, ta)); zeig = sm(374.8, 375.4, ta) * (1 - sm(376.2, 376.6, ta)); arm = max(w, zeig)                # Unteroffizier: zeigt hinauf, winkt dann mit beiden Armen ab
        f = nah("muetze", 12, bart="schnauz", rucksack=False, h=1.77, haar=(0.30, 0.20, 0.12), nod=-0.45 * sm(374.2, 374.8, ta) * (1 - 0.8 * w), turn=0.9 * w, lean=-0.06,
                reach=((0.30 + 0.05 * w, 0.24 + 0.16 * w * math.sin(ta * 8.0), 1.50 + 0.30 * arm), (0.25, -0.30 - 0.16 * w * math.sin(ta * 8.0), 1.80) if w > 0.02 else None) if arm > 0.02 else None)
        x, y = cx - 1.9, cy - 0.6; I.add(g, f, I.place(x, y, hz(x, y), wk - 0.35))
        G._mesh("n_tag", g); st = G.fest("n_tag_s", lambda: self._gepaeck(cx, cy)); G.R.draw(st)
    def _gepaeck(self, cx, cy):
        g = Geo()
        for (dx, dy, a_) in ((2.6, -0.4, 0.4), (-2.5, 0.4, 2.0), (0.4, 3.1, 4.0), (3.0, 1.6, 1.0)):                    # abgelegte Rucksaecke mit gerolltem Mantel
            x, y = cx + dx, cy + dy; z = hz(x, y); b = Geo(); b.box((-0.17, -0.15, 0.0), (0.17, 0.15, 0.30), (0.47, 0.46, 0.36)); I.limb(b, (-0.2, 0.19, 0.30), (0.2, 0.19, 0.30), 0.045, 0.045, (0.40, 0.42, 0.40), 6); I.add(g, b, I.place(x, y, z, a_))
        return g

    # ------------------------------------------------------------------------------------------------ 28.10., Abend: kein Essen
    def abend(self, ta, cam):
        """Am Feuer: Wenzl dreht das leere Kochgeschirr um (383,4), einer stochert in der Glut, einer zieht die Knie an, einer steht und schaut der Feldkueche nach."""
        G = self.G; cx, cy, _ = G.MO["lager"]; g = Geo(); kipp = sm(383.4, 384.4, ta)
        for i, a in enumerate((-1.0, 2.2, 3.5)):
            x, y = cx + 1.6 * math.cos(a), cy + 1.6 * math.sin(a); M = G._boden(x, y, a + math.pi)
            if i == 0: f = nah("muetze", 2, wenzl=True, rucksack=False, sit=True, seat=0.03, beine=B_SITZ, lean=0.20, nod=0.34 - 0.30 * sm(384.6, 385.4, ta), turn=-0.5 * sm(385.0, 386.0, ta), reach=((0.42, 0.075, 0.50), (0.42, -0.075, 0.50)))
            elif i == 1: f = nah("muetze", 33, bart="schnauz", rucksack=False, sit=True, seat=0.03, beine=B_SITZ, lean=0.26, nod=0.25, reach=(None, (0.62 + 0.04 * math.sin(ta * 2.1), -0.12, 0.40 + 0.03 * math.sin(ta * 2.1 + 1.0))))
            else: f = nah("muetze", 35, rucksack=False, sit=True, seat=0.03, beine=B_SITZ, lean=0.30 + 0.015 * math.sin(ta * 0.8), nod=0.42, reach=((0.40, 0.05, 0.42), (0.38, -0.05, 0.36)))
            I.add(g, f, M)
            if i == 0:
                c = (welt(M, f.hands[0]) + welt(M, f.hands[1])) / 2; t_ = Geo(); t_.revolve([(0.0, -0.06), (0.062, -0.06), (0.066, 0.06), (0.056, 0.06), (0.052, -0.05), (0.0, -0.05)], 10, (0.36, 0.37, 0.36)); I.add(g, t_, I.tr(*c) @ I.rz(a + math.pi) @ I.ry(math.pi * kipp) @ I.sc(1.0, 0.72, 1.0))
            if i == 1: h_ = welt(M, f.hands[1]); e = np.array((cx + 0.15 * math.cos(a), cy + 0.15 * math.sin(a), hz(cx, cy) + 0.10)); d = e - h_; I.limb(g, h_ - d * 0.25, e, 0.014, 0.010, (0.22, 0.15, 0.10), 5)
        kx, ky = G.kueche(ta)[:2]; x, y = cx + 3.4, cy - 3.3; wk = math.atan2(ky - y, kx - x); f = nah("muetze", 37, bart="schnauz", rucksack=False, h=1.76, lean=0.03, turn=0.12 * math.sin(ta * 0.5), reach=((0.20, 0.14, 0.98), (0.20, -0.14, 0.98)))   # die Haende in die Hueften gestemmt
        I.add(g, f, I.place(x, y, hz(x, y), wk)); G._mesh("n_abend", g)

    # ------------------------------------------------------------------------------------------------ Nachtmarsch
    def marsch(self, ta, cam):
        """Wenzl (25. Glied, rechte Rotte) und seine Nachbarn in der Marschkolonne; an den Graebern (392,6–396,6) dreht er den Kopf nach rechts."""
        G = self.G; g = Geo(); d = 1.45 * ta; schau = sm(392.6, 393.5, ta) * (1 - sm(395.9, 396.8, ta))
        for (gl, ro) in self.kn:
            x, y, z, w = G.kol_ort(ta, gl, ro); ph = (d / I.zyklus(None, "walk", 1.74) + 0.37 * gl + 0.5 * (ro % 2)) % 1.0; wz = (gl, ro) == (24, 3)
            if wz: f = nah("muetze", 2, wenzl=True, gewehr="schulter", walk=ph, tempo="walk", lean=0.06, turn=-1.05 * schau, nod=0.10 + 0.12 * schau, angst=0.5 * schau)
            else: f = nah("muetze", 20 + gl * 4 + ro, bart="schnauz" if (gl + ro) % 3 == 0 else None, gewehr="schulter", walk=ph, tempo="walk", lean=0.07, nod=0.12, h=1.73 + 0.02 * ((gl + ro) % 4), turn=-0.6 * schau if (gl, ro) == (25, 3) else 0.0)
            M = I.place(x, y, z, w); I.add(g, f, M)
            if wz: self.wz = welt(M, (0.0, 0.0, 1.30)); mund = welt(M, (0.16, 0.0, 1.50))
        G._mesh("n_marsch", g); self.hauch(mund, ta, 0.0, 0.7)

    # ------------------------------------------------------------------------------------------------ 29.10., im Nebel hinter dem Huegel
    def _lieger(self, v):
        r = np.random.default_rng(40 + v); g = liegend("muetze", 100 + v, bart="schnauz" if v % 3 == 0 else None, ziel=False, kopf_hoch=(0.25, 0.0, 0.15, -0.25, 0.3, 0.1, -0.2, 0.2)[v], turn=(0.0, 0.5, -0.4, 0.0, 0.9, -0.8, 0.2, 0.0)[v], h=1.70 + 0.012 * v)
        gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), I.tr(0.25, -0.42 if v % 2 else 0.42, 0.0)); return g
    def _auf(self, g, ta, t0, x0, y0, v, art, **kw):
        """Einer steht auf (t0: aus dem Knien hoch) und laeuft im Sturmschritt nach Westen. -> (Matrix, Figur)."""
        u = ta - t0; k = sm(0.0, 0.9, u)
        if u < 0.9: f = nah("muetze", art, kneel=True, lean=1.05 * (1 - k) + 0.16, nod=-0.45 * (1 - k), reach=((0.45, 0.10, 0.30 + 0.75 * k), (0.25, -0.16, 0.28 + 0.65 * k)), **kw); x = x0
        else: d = anlauf(u - 0.9, v); x = x0 - d; f = nah("muetze", art, walk=(d / 2.3) % 1.0, tempo="jog", lean=0.16, reach=TRAG, **kw)
        M = I.place(x, y0, hz(x, y0), math.pi); I.add(g, f, M); gewehr98(g, f.hands[0], f.hands[1], M); return M, f
    def nebel(self, ta, cam):
        """Wenzl liegt im hintersten Glied; der Kompaniefuehrer kniet vor den Maennern, spricht (405,7) und weist ueber die Kuppe nach Westen (410,8); einer schreibt eine Karte (421,3);
        427,7: sie stehen auf und verschwinden nach Westen im Nebel."""
        G = self.G; R = G.R; A = G.hinten; g = Geo(); wx, wy, _ = G.wenzl; fx, fy, _ = G.fuehrer; sx, sy_, _ = G.schreiber
        for n, i in enumerate(self.lg):                                                                               # ruhende Nachbarn: einmal gebaut, bis sie aufstehen
            if ta < A.tup[i]: v = int(i) % 8; R.draw(G.fest("n_lg%d" % v, lambda v=v: self._lieger(v)), G._boden(float(A.x0[i]), float(A.y[i]), math.pi + 0.25 * math.sin(i * 1.7)), tint=(*(0.80 * np.ones(3)), 0.0))
        hor = sm(405.2, 406.0, ta) * (1 - sm(420.6, 421.4, ta)); rum = sm(421.6, 422.5, ta) * (1 - sm(426.6, 427.4, ta)); t_w = T_AUF + 0.25
        if ta < t_w:
            f = liegend("muetze", 2, wenzl=True, ziel=False, kopf_hoch=0.10 + 0.22 * hor + 0.12 * rum + 0.03 * math.sin(ta * 1.3), turn=-0.30 * hor - 1.15 * rum, angst=0.35 + 0.45 * sm(410.8, 419.0, ta), mund=0.15 * sm(416.4, 419.0, ta)); M = G._boden(wx, wy, math.pi); I.add(g, f, M)
            gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), G._boden(wx + 0.25, wy - 0.45, math.pi)); self.wz = welt(M, (-0.35, 0.0, 0.30)); self.hauch(welt(M, (0.86, 0.0, 0.34)), ta, 0.3)
        else: M, f = self._auf(g, ta, t_w, wx, wy, 3.0, 2, wenzl=True, angst=0.8, mund=0.3); self.wz = welt(M, (0.0, 0.0, 1.3))
        zeig = sm(410.8, 411.6, ta) * (1 - sm(417.6, 418.6, ta)); red = sm(405.7, 406.1, ta) * (1 - sm(420.4, 420.9, ta)); t_f = T_AUF - 0.5                                # Kompaniefuehrer: kniet, das Gesicht nach Norden, spricht zu den Maennern (Osten), weist mit links nach Westen
        if ta < t_f + 0.9:
            k = sm(t_f, t_f + 0.9, ta); f = nah("muetze", 45, bart="schnauz", rucksack=False, h=1.79, haar=(0.33, 0.25, 0.16), kneel=k < 0.5, lean=0.24 + 0.07 * red * math.sin(ta * 2.3), nod=-0.10 + 0.07 * red * math.sin(ta * 4.1), turn=-0.95 + 1.70 * sm(411.2, 411.9, ta) * (1 - sm(413.0, 413.8, ta)) * 1.0,
                           reach=((0.10, 0.52 + 0.10 * zeig, 0.62 + 0.42 * zeig) if zeig > 0.02 else (0.36, 0.13, 0.56 + 0.03 * red * math.sin(ta * 4.0)), (0.36 + 0.05 * red * math.sin(ta * 4.6), -0.13, 0.60 + 0.10 * red * max(0.0, math.sin(ta * 4.6))) if k < 0.5 else (0.30, -0.30, 1.55)))
            Mf = I.place(fx, fy, hz(fx, fy), math.pi / 2 + 1.4 * sm(t_f + 0.3, t_f + 0.9, ta))
        else: u = ta - t_f - 0.9; d = anlauf(u, 2.9); f = nah("muetze", 45, bart="schnauz", rucksack=False, h=1.79, haar=(0.33, 0.25, 0.16), walk=(d / 2.3) % 1.0, tempo="jog", lean=0.14, reach=(None, (0.30, -0.30, 1.55 - 0.5 * sm(0.5, 1.5, u)))); Mf = I.place(fx - d, fy, hz(fx - d, fy), math.pi)
        dd = Geo(); sc = f.s; dd.box((0.125 * sc, -0.07 * sc, 0.36 * sc), (0.165 * sc, 0.07 * sc, 0.44 * sc), (0.08, 0.08, 0.09)); dd.box((-0.02 * sc, 0.20 * sc, 0.05 * sc), (0.10 * sc, 0.235 * sc, 0.22 * sc), (0.25, 0.16, 0.10)); I.add(f, dd, f.T); I.add(g, f, Mf)   # Fernglas, Pistolentasche
        if ta < t_f: self.hauch(welt(Mf, (0.20, 0.0, 1.02)), ta * 1.9, 1.1, red)
        wk = 3.75; Ms = G._boden(sx, sy_, wk); t_s = T_AUF + 0.6; self.karte = None                                     # Postkartenschreiber: sitzt an den Tornister gelehnt, die Karte auf dem Knie
        t_ = Geo(); t_.box((-0.44, -0.18, 0.0), (-0.24, 0.18, 0.40), (0.42, 0.33, 0.22)); t_.box((-0.47, -0.21, 0.40), (-0.21, 0.21, 0.47), (0.36, 0.38, 0.40)); I.add(g, t_, Ms)
        if ta < t_s:
            ws = 0.012 * math.sin(ta * 9.0) + 0.02 * math.sin(ta * 1.7); sch = sm(421.0, 421.6, ta) * (1 - sm(426.9, 427.5, ta)); ws *= sch
            f = nah("muetze", 51, rucksack=False, sit=True, seat=0.03, beine=((0.26, 0.30), (0.50, -0.02)), lean=-0.20, nod=0.20 + 0.35 * sch, reach=((0.33, 0.10, 0.50), (0.36 + ws, -0.02 + 0.5 * ws, 0.51))); I.add(g, f, Ms)
            k = Geo(); k.box((-0.075, -0.05, -0.004), (0.075, 0.05, 0.004), (0.90, 0.86, 0.72)); c = np.asarray(f.hands[0], float) * 0.45 + np.asarray(f.hands[1], float) * 0.55 + (0.0, 0.0, -0.035); I.add(g, k, Ms @ I.tr(*c) @ I.ry(-0.35)); self.karte = welt(Ms, c)
            hr_ = np.asarray(f.hands[1], float); I.add(g, GH._stab(hr_ + (0.02, 0.0, 0.07), hr_ + (-0.01, 0.01, -0.045), 0.006, (0.75, 0.62, 0.20)), Ms); gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), G._boden(sx + 0.15, sy_ + 0.75, wk))
        else: self._auf(g, ta, t_s, sx, sy_, 2.8, 51, rucksack=False)
        G._mesh("n_nebel", g)

    # ------------------------------------------------------------------------------------------------ die britische Linie im Tabakfeld
    def brit(self, ta, cam):
        """Britische Berufssoldaten: liegend, khaki, Schirmmuetze; schiessen und repetieren (rechte Hand am Kammerstengel) – schnell und gleichmaessig."""
        G = self.G; g = Geo()
        for i in range(26, 33):
            x, y = G.briten[i]; u = ((ta + 0.63 * i) / 2.1) % 1.0; lad = sm(0.10, 0.22, u) * (1 - sm(0.42, 0.56, u)); rec = math.exp(-u * 2.1 * 9.0)
            f = liegend("brit", 60 + i, bart="schnauz" if i % 2 else None, ziel=True, lade=lad, rueck=0.03 * rec); M = G._boden(x, y, 0.06 * math.sin(i * 2.0)); I.add(g, f, M); a, b = gewehr98(g, f.hl0, f.hr0, M, lang=1.13, holz=(0.34, 0.22, 0.12))
            if u < 0.035: G.blitze.append((b[0], b[1], b[2], 0.16, 0))
        G._mesh("n_brit", g)

    # ------------------------------------------------------------------------------------------------ die Eigenen von hinten
    PK = ((0.0, 0.0, 81, "schnauz"), (5.6, 1.7, 82, None), (0.4, -2.1, 83, None), (5.2, -1.5, 84, "schnauz"))
    def pk_ort(self, ta, i): dx, dy = self.PK[i][:2]; x = 377.0 + dx + rest(ta + 0.1 * i); y = -6.5 + dy; return x, y, hz(x, y)
    def pickel(self, ta, cam):
        """Wuerttemberger/Sachsen in der Gasse vor der Kamera: Pickelhaube mit Ueberzug; sie gehen vor, halten (446,3), legen an (ab 451,9) und schiessen (453,4)."""
        G = self.G
        for i, (dx, dy, art, bart) in enumerate(self.PK):
            x, y, z = self.pk_ort(ta, i); d = rest(ta + 0.1 * i); t1 = T_FEUER - 1.5 + 0.12 * i; an = sm(t1, t1 + 0.6, ta); rec = 0.0; fl = False; steht = sm(T_HALT - 0.6, T_HALT + 0.7, ta + 0.1 * i)
            for n in range(3):
                tj = T_FEUER + 0.05 + 0.35 * i + 1.3 * n
                if ta >= tj: rec = max(rec, math.exp(-(ta - tj) * 9.0)); fl = fl or ta - tj < 0.07
            if d > 0.005: f = nah("pickel", art, bart=bart, walk=(-d / I.zyklus(None, "walk", 1.75) + 0.3 * i) % 1.0, tempo="walk", lean=0.10, reach=TRAG, h=1.75)
            else: r1 = np.array((0.14 - 0.04 * rec, -0.18, 1.37)); l1 = np.array((0.46 - 0.04 * rec, -0.07, 1.40)); r0 = np.array(TRAG[1]); l0 = np.array(TRAG[0]); f = nah("pickel", art, bart=bart, step=0.30, lean=0.04 + 0.05 * an, nod=0.06 * an, turn=0.35 * math.sin(ta * 0.7 + i) * (1 - an), reach=(tuple(l0 + (l1 - l0) * an), tuple(r0 + (r1 - r0) * an)), h=1.75)
            # Runde 15 (Nutzer 1:11: „bei allen Soldaten flimmert die Kleidung von hinten“): jede Figur als EIGENES Netz in ihren eigenen Koordinaten, gestellt mit M.
            # Vorher lagen alle in Weltkoordinaten in einem Netz – das Stoffmuster des Shaders (drei.py, q_cl: 5-10 cm, im Raum des Netzes) stand dann still in der Welt,
            # und die Maenner liefen mit ~2 m/s hindurch (je Bild ~7 cm = mehr als ein Musterstreifen) -> Flimmern auf Rock und Tornister.
            gf = Geo(); I.add(gf, f, np.eye(4)); a, b = gewehr98(gf, f.hands[0], f.hands[1]); M = I.place(x, y, z, math.pi); b = welt(M, b); G._mesh("n_pickel%d" % i, gf, M)
            if fl: G.blitze.append((b[0], b[1], b[2], 0.16, 0))
    RUNDE = (359.5, -9.0)
    def runde(self, ta, cam):
        """Die Bayern vorn, runde graue Muetzen: Wenzl liegt im Anschlag; ab 453,4 schlaegt es von hinten ein – zwei sinken zusammen, einer dreht sich um und winkt, Wenzl schaut zurueck."""
        G = self.G; cx, cy = self.RUNDE; g = Geo(); zur = sm(T_FEUER + 0.25, T_FEUER + 0.8, ta)
        f = liegend("muetze", 2, wenzl=True, ziel=True, kopf_hoch=0.10 + 0.25 * zur, turn=-1.25 * zur, angst=0.4 + 0.6 * zur, mund=0.7 * zur, rucksack=True); M = G._boden(cx, cy, math.pi); I.add(g, f, M); gewehr98(g, f.hl0, f.hr0, M); self.wz = welt(M, (-0.3, 0.0, 0.3))
        for i, (dx, dy, pose, art, tf) in enumerate(((0.7, 1.6, "k", 72, T_FEUER + 0.5), (-0.4, -1.7, "k", 73, 1e9), (1.4, -3.3, "l", 74, T_FEUER + 1.3), (1.0, 3.4, "k", 75, 1e9))):
            x, y = cx + dx, cy + dy; dt = ta - tf; um = sm(T_FEUER + 0.7, T_FEUER + 1.4, ta) if i == 1 else 0.0
            if pose == "l":
                if dt > 0: G.R.draw(G.fest("n_tot74", lambda: liegend("muetze", 74, ziel=False, kopf_hoch=-0.5, tot=True)), G._boden(x, y, math.pi)); continue
                f = G.fest("n_l74", lambda: liegend("muetze", 74, ziel=True, rucksack=False)); M = G._boden(x, y, math.pi); G.R.draw(f, M); continue
            fa = sm(0.0, 0.55, dt); fa = fa * fa
            f = nah("muetze", art, rucksack=False, kneel=True, lean=0.08 + 1.25 * fa, nod=0.6 * fa, turn=-1.15 * um, reach=((0.46, -0.07, 0.98 - 0.6 * fa), (0.14, -0.18, 0.95 - 0.6 * fa)) if um < 0.02 else (None, (0.10, -0.45, 1.30 + 0.25 * um + 0.08 * math.sin(ta * 9.0))))
            M = I.place(x, y, hz(x, y), math.pi); I.add(g, f, M)
            if um < 0.02 and dt < 0.2: gewehr98(g, f.hands[0], f.hands[1], M)
        G._mesh("n_runde", g)

    # ------------------------------------------------------------------------------------------------ der Abend danach
    WENZL_AB = (352.0, 14.0, 0.42)
    def danach(self, ta, cam):
        """Wenzl sitzt barhaeuptig im zertretenen Gras und dreht die runde graue Muetze in den Haenden; neben ihm eine Laterne. Im Hintergrund kniet ein Sanitaeter bei einem Gefallenen."""
        G = self.G; g = Geo(); x, y, wk = self.WENZL_AB; M = G._boden(x, y, wk); dre = 0.5 * math.sin((ta - 456.0) * 0.55); auf_ = sm(461.2, 462.4, ta) * (1 - sm(464.0, 465.0, ta))
        f = nah("bar", 2, wenzl=True, rucksack=False, sit=True, seat=0.03, beine=B_SITZ, lean=0.22, nod=0.30 - 0.30 * auf_, turn=0.25 * auf_, angst=0.55, reach=((0.43, 0.095 + 0.01 * dre, 0.47 + 0.015 * dre), (0.43, -0.095 + 0.01 * dre, 0.47 - 0.015 * dre))); I.add(g, f, M)
        c = (welt(M, f.hands[0]) + welt(M, f.hands[1])) / 2 + (0.0, 0.0, -0.01); self.muetze = c; kopfzeug(g, I.tr(*c) @ I.rz(wk + dre) @ I.ry(-0.55) @ I.tr(0, 0, -0.11), "muetze", r=0.112, seg=18); self.wz = welt(M, (0.0, 0.0, 0.75))
        G._mesh("n_danach", g); G.R.draw(G.fest("n_dan_s", self._danach_fest)); lx, ly = x + 0.75 * math.cos(wk + 1.3), y + 0.75 * math.sin(wk + 1.3); self.laterne = (lx, ly, hz(lx, ly) + 0.30)
        G.R.draw(G.m_laterne, I.place(*self.laterne, 0.0, 0.11), lit=0.0); G.schein.append((*self.laterne, 0.30, 1.0))   # Befund 6: Schein 0,7 m schnitt den Boden (gerade Kante) und zeigte die 26 Stufen als Ringe -> klein, bleibt ueber dem Boden; das Licht macht das Punktlicht
    def _danach_fest(self):
        G = self.G; g = Geo(); x, y, wk = self.WENZL_AB; gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), G._boden(x - 0.3, y - 0.9, wk + 0.3)); lx, ly = x + 0.75 * math.cos(wk + 1.3), y + 0.75 * math.sin(wk + 1.3); lz = hz(lx, ly)
        g.box((lx - 0.07, ly - 0.07, lz), (lx + 0.07, ly + 0.07, lz + 0.05), (0.16, 0.15, 0.14)); g.box((lx - 0.06, ly - 0.06, lz + 0.40), (lx + 0.06, ly + 0.06, lz + 0.46), (0.16, 0.15, 0.14))
        for (a, b) in ((-0.06, -0.06), (0.06, -0.06), (0.06, 0.06), (-0.06, 0.06)): I.limb(g, (lx + a, ly + b, lz + 0.05), (lx + a, ly + b, lz + 0.40), 0.006, 0.006, (0.16, 0.15, 0.14), 4)
        b = Geo(); b.box((-0.17, -0.15, 0.0), (0.17, 0.15, 0.30), (0.47, 0.46, 0.36)); I.add(g, b, G._boden(x - 0.75, y + 0.35, wk + 0.4))
        return g
