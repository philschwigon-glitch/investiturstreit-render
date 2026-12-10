"""k09 – Donnerstagabend: die Frist und das Mahl (11:08,0–12:03,4). Donnerstag 18 Uhr: die Sonne geht unter, 24 Stunden bis zum Sabbat
(kein Gericht, keine Hinrichtung, kein Begraebnis). Obergemach: Brot und Becher, "einer von euch", Petrus schwoert, einer geht. "Und es war Nacht."
Annahmen: Ort des Hauses nicht ueberliefert (gezeigt: stadt.COENACULUM, Ueberlieferung); Einrichtung, Sitzordnung und Sitzen statt Liegen sind Rekonstruktion.
python3 code/k09_abendmahl.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen
import blase
import k_gemein as KG

A0, A1 = 668.0, 723.4       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
T_IN, T_OUT = 692.0, 718.0  # Vollbild Innenraum (Ueberblendung je 0,8 s um diese Zeiten)
BERN = (1.0, 0.72, 0.27); WARM = (1.0, 0.70, 0.40)
RW, RD, RH = 7.6, 5.8, 3.0  # Obergemach (m)
TX, TY, TH = 3.7, 2.9, 0.50 # Tischmitte, Tischhoehe
SITZ = 0.32
BLAUE = [(0.40, 0.54, 0.80), (0.30, 0.44, 0.74), (0.54, 0.66, 0.88), (0.26, 0.38, 0.66), (0.46, 0.58, 0.80), (0.36, 0.52, 0.80)]

def _hand(d, P, linie, s):                                                                   # Schwurhand (erhobene Hand)
    d.rounded_rectangle((*P(-0.42, -0.10), *P(0.42, 0.78)), radius=int(0.2 * s), fill=blase.BERN)
    for x in (-0.33, -0.11, 0.11, 0.33): d.rounded_rectangle((*P(x - 0.09, -0.95 + 0.12 * abs(x) * 3), *P(x + 0.09, 0.0)), radius=int(0.09 * s), fill=blase.BERN)
    d.rounded_rectangle((*P(-0.80, 0.05), *P(-0.36, 0.30)), radius=int(0.1 * s), fill=blase.BERN)
blase.EXTRA["schwur"] = _hand

def _wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi

class Szene:
    name = "k09"; DUR = A1 - A0; out = "k09_abendmahl.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G
        cx, cy = stadt.COENACULUM; zc = float(G.h(cx, cy)); self.haus = (cx, cy, zc + 9.0); self.hz = zc
        # --- Haus im Modell: erleuchtete Fenster des Obergeschosses, blaue Marken auf dem Dach ---
        g = Geo(); Rh = stadt.Rahmen(stadt.COENACULUM, -0.1); lit = (1.0, 0.72, 0.36)
        for x in (-5.0, -1.7, 1.7, 5.0):
            Rh.kiste(g, x - 0.55, -6.12, zc + 5.6, x + 0.55, -5.9, zc + 7.3, lit, 3.2); Rh.kiste(g, x - 0.55, 5.9, zc + 5.6, x + 0.55, 6.12, zc + 7.3, lit, 3.2)
        for y in (-3.0, 0.0, 3.0):
            Rh.kiste(g, 7.9, y - 0.55, zc + 5.6, 8.12, y + 0.55, zc + 7.3, lit, 3.2); Rh.kiste(g, -8.12, y - 0.55, zc + 5.6, -7.9, y + 0.55, zc + 7.3, lit, 3.2)
        self.m_fen = R.mesh(g); self.p_bl = KG.Punkte(Wt, 13)
        r = np.random.default_rng(9); self.dach = np.array([[*Rh.P(-4.5 + 3.0 * (i % 4) + r.uniform(-0.6, 0.6), -3.0 + 3.0 * (i // 4) + r.uniform(-0.6, 0.6)), zc + 10.6] for i in range(12)])
        tuer = Rh.P(8.6, -2.0); L = [(*Rh.P(3.0, -2.0), zc + 10.6), (*tuer, zc + 10.6)]              # Marke bleibt auf Dachhoehe (in der Gasse waere sie verdeckt)
        for (dx, dy) in ((14, 4), (30, 22), (52, 30), (80, 52)): q = (tuer[0] + dx, tuer[1] + dy); L.append((*q, max(float(G.h(*q)) + 9.5, zc + 9.0)))
        self.jw, self.jw_u = KG.weg(L, 1.5); self.l_jw = R.lines(self.jw)
        # --- Obergemach (eigene kleine Kulisse im Ursprung) ---
        stein = (0.70, 0.64, 0.52)
        g = innen.room(RW, RD, RH, wall=stein, floor=(0.50, 0.44, 0.36), open_=("s", "e"), pattern=None)
        innen.rbox(g, (6.05, RD - 0.012, 0.0), (7.05, RD + 0.0, 2.05), (0.015, 0.02, 0.045), 0.004)                                  # Tueroeffnung (dunkel: draussen ist Nacht)
        for (a_, b_) in ((5.93, 6.05), (7.05, 7.17)): innen.rbox(g, (a_, RD - 0.06, 0.0), (b_, RD, 2.05), (0.56, 0.50, 0.40), 0.01)
        innen.rbox(g, (5.93, RD - 0.06, 2.05), (7.17, RD, 2.19), (0.56, 0.50, 0.40), 0.01)
        for zz in (1.5,):                                                                    # Fensternische (klein, hoch, mit Holzgitter)
            innen.rbox(g, (-0.0, 2.55, zz), (0.012, 3.25, zz + 0.8), (0.02, 0.03, 0.07), 0.004)
            for yy in (2.72, 2.90, 3.08): innen.rbox(g, (0.0, yy - 0.02, zz), (0.04, yy + 0.02, zz + 0.8), innen.WOOD_D, 0.005)
            innen.rbox(g, (0.0, 2.50, zz - 0.06), (0.07, 3.30, zz), (0.56, 0.50, 0.40), 0.01)
        innen.put(g, innen.rug(5.6, 3.6, (0.44, 0.20, 0.16)), TX, TY, 0.0)
        innen.put(g, innen.table(3.4, 1.0, TH, innen.WOOD, cloth=(0.80, 0.76, 0.66)), TX, TY, 0.0)
        pol = (0.50, 0.24, 0.18)                                                             # Sitzpolster rund um den Tisch
        innen.rbox(g, (TX - 1.85, TY + 0.66, 0.0), (TX + 1.85, TY + 1.10, SITZ), pol, 0.05); innen.rbox(g, (TX - 1.50, TY - 1.10, 0.0), (TX + 1.50, TY - 0.66, SITZ), pol, 0.05)
        innen.rbox(g, (TX - 2.30, TY - 0.72, 0.0), (TX - 1.86, TY + 0.72, SITZ), pol, 0.05); innen.rbox(g, (TX + 1.86, TY - 0.72, 0.0), (TX + 2.30, TY + 0.72, SITZ), pol, 0.05)
        zt = TH + 0.008; ton = (0.62, 0.40, 0.26); brot = (0.78, 0.62, 0.38)
        def schale(x, y, r_=0.11, col=ton): gg = Geo(); gg.revolve([(0.001, 0.012), (r_ * 0.5, 0.012), (r_, 0.05), (r_ * 0.92, 0.05), (r_ * 0.45, 0.022), (0.001, 0.022)], 16, col); innen.put(g, gg, x, y, zt)
        def becher(gq, x, y, z, col=ton): gg = Geo(); gg.revolve([(0.001, 0.0), (0.030, 0.0), (0.024, 0.02), (0.040, 0.085), (0.034, 0.085), (0.001, 0.03)], 14, col); innen.put(gq, gg, x, y, z)
        def laib(gq, x, y, z, r_=0.10, halb=0):
            gg = Geo().sphere((0, 0, 0), 1.0, brot, 0.0, 16, 8); innen.add(gq, gg, innen.tr(x, y, z + 0.022) @ innen.sc(r_ * (0.55 if halb else 1.0), r_, 0.024))
        for (x, y) in ((-1.25, 0.0), (1.25, 0.05), (-0.55, -0.18), (0.6, 0.2), (0.0, -0.22)): schale(TX + x, TY + y, 0.13 if abs(x) > 1 else 0.10)
        for (x, y) in ((-1.45, 0.32), (-0.75, 0.33), (0.72, 0.33), (1.44, 0.32), (-1.05, -0.33), (-0.36, -0.34), (0.36, -0.33), (1.08, -0.33), (-1.52, -0.2), (1.52, 0.2)): becher(g, TX + x, TY + y, zt)
        for (x, y) in ((-1.0, 0.18), (0.95, -0.12), (-0.2, 0.05)): laib(g, TX + x, TY + y, zt)
        self.lampen = [(TX - 0.9, TY - 0.02, zt + 0.07), (TX + 0.9, TY + 0.0, zt + 0.07)]
        for (x, y, z) in self.lampen:                                                        # Oellampen auf dem Tisch
            gg = Geo(); gg.revolve([(0.001, 0.0), (0.05, 0.0), (0.065, 0.02), (0.045, 0.04), (0.001, 0.04)], 14, ton); innen.put(g, gg, x, y, zt); g.sphere((x + 0.05, y, z), 0.022, (1.0, 0.78, 0.36), 5.0, 10, 6)
        for (x, y) in ((0.12, RD - 0.5), (RW - 0.9, RD - 0.12), (0.12, 0.9)):               # Wandlampen auf Konsolen
            innen.rbox(g, (x - 0.10, y - 0.10, 1.70), (x + 0.10, y + 0.10, 1.74), stein, 0.01); g.sphere((x, y, 1.80), 0.03, (1.0, 0.78, 0.36), 5.0, 10, 6)
        kg = Geo(); kg.revolve(innen._chaikin([(0.001, 0.0), (0.10, 0.0), (0.20, 0.25), (0.17, 0.48), (0.08, 0.56), (0.10, 0.64), (0.001, 0.64)], 2), 18, ton)     # Wasserkruege
        innen.put(g, kg, 0.55, 0.6, 0.0); innen.put(g, kg, 0.95, 0.45, 0.0, 0.0, 0.8); innen.put(g, kg, RW - 0.6, RD - 0.5, 0.0, 0.0, 0.9)
        self.m_raum = R.mesh(g)
        g = Geo(); innen.rbox(g, (0.0, -0.05, 0.0), (0.98, 0.0, 2.03), innen.WOOD, 0.01)
        for zz in (0.35, 1.0, 1.65): innen.rbox(g, (0.02, -0.075, zz), (0.96, -0.05, zz + 0.10), innen.WOOD_D, 0.008)
        self.m_tuer = R.mesh(g)
        g = Geo(); laib(g, 0, 0, 0, 0.135, halb=1); self.m_halb = R.mesh(g)
        g = Geo(); becher(g, 0, 0, 0, (0.72, 0.52, 0.24)); self.m_kelch = R.mesh(g)
        self.brot0 = np.array([TX, TY + 0.26, zt]); self.kelch0 = np.array([TX + 0.22, TY + 0.36, zt])
        # --- Sitzplaetze: 0 = Jesus (Mitte Nordseite), 1 = Petrus, 12 = der, der geht ---
        pl = [(TX, TY + 0.88, -math.pi / 2)] + [(TX + dx, TY + 0.88, -math.pi / 2) for dx in (-0.72, 0.72, -1.44, 1.44)]
        pl += [(TX + dx, TY - 0.88, math.pi / 2) for dx in (-1.08, -0.36, 0.36, 1.08)] + [(TX - 2.08, TY + dy, 0.0) for dy in (0.36, -0.36)] + [(TX + 2.08, TY - 0.36, math.pi), (TX + 2.08, TY + 0.36, math.pi)]
        self.pl = pl; self.kleid = [None] + [BLAUE[(i * 5 + 2) % 6] for i in range(12)]
        self.kopf = [None] + [((0.84, 0.82, 0.78) if i % 3 == 0 else None) for i in range(12)]; self.bart = [(0.20, 0.15, 0.11)] + [((0.24, 0.19, 0.15), (0.34, 0.30, 0.27), (0.16, 0.12, 0.10))[i % 3] for i in range(12)]
        self.hoehe = [1.70] + [1.64 + 0.02 * ((i * 7) % 6) for i in range(12)]
        self.ph = r.uniform(0, 6.283, 13); self.dyn = {}; self.stat = {}
        J = pl[0]; self.jk = np.array([J[0], J[1], 1.15])
        self.kopfp = [np.array([p[0], p[1], 0.42 + 0.50 * self.hoehe[i]]) for i, p in enumerate(pl)]
        # der Weg des Einen zur Tuer
        p12 = pl[12]; self.gw = np.array([(p12[0] + 0.42, p12[1]), (6.62, 4.2), (6.62, RD - 0.42)]); self.gw_L = float(np.sum(np.linalg.norm(np.diff(self.gw, axis=0), axis=1)))
        self.geher = KG.Geher(Wt, lambda ph: self.gewand(12, walk=ph), n=12)
        self.m_petrus = {}

    # ---------- Figuren ----------
    def gewand(self, i, **kw):
        sitzt = "sitz" in kw                                                                  # im Sitzen kein Guertel (laege sonst auf Halshoehe)
        if i == 0: return KG.gewandfigur(1.70, (0.86, 0.80, 0.66), bart=(0.20, 0.15, 0.11), guertel=None if sitzt else (0.46, 0.34, 0.22), haar=(0.18, 0.13, 0.09), **kw)
        return KG.gewandfigur(self.hoehe[i], self.kleid[i], kopf=self.kopf[i], bart=self.bart[i], guertel=None if sitzt else tuple(c * 0.6 for c in self.kleid[i]), **kw)

    def zu(self, i, ziel, staerke=1.0):
        p = self.pl[i]; return float(np.clip(_wrap(math.atan2(ziel[1] - p[1], ziel[0] - p[0]) - p[2]), -1.25, 1.25)) * staerke

    def pose(self, i, ta):
        """Haltung der Figur i zur Zeit ta: dict fuer gewandfigur (sitzend) oder ("steh", dict) / None (nicht zeichnen)."""
        p = self.pl[i]; ph = self.ph[i]; J = self.pl[0]; P1 = self.pl[1]; P12 = self.pl[12]
        turn = 0.10 * math.sin(ta * 0.5 + ph); nod = 0.06 + 0.04 * math.sin(ta * 0.37 + ph * 2); arms = None; reach = None; lean = 0.04; steh = False
        if i == 0:
            b = ramp(ta, 694.9, 695.5); c = ramp(ta, 695.5, 695.9); d = ease(ramp(ta, 695.9, 696.3)); e = ease(ramp(ta, 696.3, 696.9)); f = ramp(ta, 697.0, 697.6)
            if 0 < b and f < 1:
                HL, HR = self.brothaende(ta); k = b * (1 - f); ruhe = (np.array([p[0] - 0.20, p[1] - 0.36, 0.60]), np.array([p[0] + 0.20, p[1] - 0.36, 0.60]))
                HL = ruhe[1] + (HL - ruhe[1]) * k; HR = ruhe[0] + (HR - ruhe[0]) * k                    # Figur blickt nach -y: ihre linke Hand liegt bei +x
                reach = (innen.lokal(HL, p[0], p[1], 0.0, p[2]), innen.lokal(HR, p[0], p[1], 0.0, p[2])); lean = 0.04 + 0.16 * b * (1 - c * 0.6) * (1 - f); nod = 0.22 * (1 - f) + 0.06
            g_ = pulse(ta, 698.0, 701.4, 0.4, 0.5)
            if g_ > 0: arms = ((0.75 * g_, 1.0 * g_), (0.75 * g_ * ramp(ta, 699.8, 700.3), 1.0 * g_ * ramp(ta, 699.8, 700.3))); nod = 0.0
            s_ = pulse(ta, 702.6, 715.0, 0.5, 1.0); nod = nod + 0.14 * s_; turn = turn * (1 - s_) + 0.5 * math.sin((ta - 702.8) * 0.9) * pulse(ta, 702.8, 705.4, 0.4, 0.5)
        else:
            a = ease(ramp(ta, 695.0 + 0.1 * (i % 4), 695.7 + 0.1 * (i % 4))) * (1 - ease(ramp(ta, 701.6, 702.6)))               # Brot/Becher: alle schauen zur Mitte
            turn = turn * (1 - a) + self.zu(i, J) * a * 0.8
            v = ease(ramp(ta, 704.4 + 0.07 * ((i * 5) % 7), 704.9 + 0.07 * ((i * 5) % 7)))                                       # "betray": Koepfe fahren herum
            w = ease(ramp(ta, 706.0 + 0.12 * ((i * 3) % 5), 706.8 + 0.12 * ((i * 3) % 5))) * (1 - ramp(ta, 707.9, 708.4))        # Stille: man sieht einander an
            nb = self.pl[i + 1 if (i % 2 and i < 12) else i - 1] if i > 1 else self.pl[3 if i == 1 else 0]
            if v > 0: turn = turn * (1 - v) + (self.zu(i, J) * (1 - w) + self.zu(i, nb) * w) * v; nod = nod * (1 - v) + 0.0 * v; lean = 0.04 + 0.10 * v * (1 - w)
            if i != 1:
                q = ease(ramp(ta, 708.3 + 0.05 * i, 708.9 + 0.05 * i)) * (1 - ease(ramp(ta, 713.6, 714.2)))                      # Petrus spricht: alle sehen zu ihm
                if q > 0: turn = turn * (1 - q) + self.zu(i, P1) * q
                h_ = pulse(ta, 713.8 + 0.11 * ((i * 4) % 9), 715.7 + 0.04 * i, 0.35, 0.4)                                        # "all the others swear the same"
                if h_ > 0.01 and i != 12: arms = ((2.5 * h_, 0.35 * h_), (0.0, 0.1)); turn = turn * (1 - h_) + self.zu(i, J) * h_
                if i != 12:
                    z_ = ease(ramp(ta, 716.2 + 0.05 * i, 716.8 + 0.05 * i))                                                      # einer steht auf: Blicke folgen ihm
                    if z_ > 0: gp, _ = self.gehort(ta); turn = turn * (1 - z_) + self.zu(i, gp) * z_ * (0.9 if i % 2 else 0.5)
            if i == 1:
                if 708.5 <= ta < 715.6:
                    steh = True; u = ease(ramp(ta, 708.5, 709.2)) * (1 - ease(ramp(ta, 715.0, 715.6))); k = ease(ramp(ta, 711.2, 711.9)) * (1 - ease(ramp(ta, 713.4, 714.0)))
                    arms = ((1.2 * u + 1.3 * k, 1.5 * u - 1.1 * k), (0.25 * u, 0.5 * u)); turn = self.zu(1, J) * u; nod = 0.05; lean = 0.03
                else: lean = 0.04 + 0.22 * max(pulse(ta, 708.0, 708.5, 0.35, 0.01), pulse(ta, 715.6, 716.1, 0.01, 0.4))
            if i == 12:
                if ta >= 716.45: return None
                lean = 0.04 + 0.24 * ramp(ta, 715.9, 716.45); nod = nod + 0.18 * ramp(ta, 714.2, 715.6); turn = turn * (1 - ramp(ta, 714.2, 715.2)) - 0.5 * ramp(ta, 715.6, 716.3)
        return dict(steh=steh, turn=round(turn, 2), nod=round(nod, 2), arms=None if arms is None else tuple((round(a_, 2), round(b_, 2)) for a_, b_ in arms),
                    reach=None if reach is None else tuple(tuple(round(float(c_), 3) for c_ in h_) for h_ in reach), lean=round(lean, 2))

    def netz(self, i, po):
        key = (po["steh"], po["turn"], po["nod"], po["arms"], po["reach"], po["lean"]); alt = self.dyn.get(i)
        if alt is not None and alt[0] == key: return alt[1]
        if alt is not None:                                                                  # altes Netz freigeben (sonst waechst der Speicher mit jedem Bild)
            vao = alt[1][0]; vb = self.R._vbo.pop(id(vao), None); self.R._svao.pop(id(vao), None); vao.release()
            if vb is not None: vb.release()
        kw = dict(turn=po["turn"], nod=po["nod"], lean=po["lean"])
        if po["arms"] is not None: kw["arms"] = po["arms"]
        if po["reach"] is not None: kw["reach"] = po["reach"]
        if not po["steh"]: kw["sitz"] = SITZ
        m = self.R.mesh(self.gewand(i, **kw)); self.dyn[i] = (key, m); return m

    def brothaende(self, ta):
        """Weltorte der beiden Haende Jesu beim Brotbrechen (links = +x-Seite, rechts = -x-Seite) – das Brot haengt daran."""
        c = ease(ramp(ta, 695.5, 695.9)); d = ease(ramp(ta, 695.9, 696.3)); e = ease(ramp(ta, 696.3, 696.9))
        m = self.brot0 + np.array([0, 0.06, 0.04]) + np.array([0.0, 0.08, 0.30]) * c; s = 0.045 + 0.12 * d + 0.36 * e; z = -0.20 * e
        return m + np.array([s, -0.10 * e, z]), m + np.array([-s, -0.10 * e, z])

    def gehort(self, ta):
        """Ort (x, y) und Richtung des Einen, der geht; Strecke in m."""
        s = self.gw_L * ease(ramp(ta, 716.75, 718.1)) if ta > 716.75 else 0.0; q, w = KG.auf_weg(self.gw, s); self._gs = s; return q, w

    # ---------- Innenbild ----------
    def cam_innen(self, ta):
        return KG.fahrt([(689.5, (TX, TY, 0.8, 11.5, -34, 27, 32)), (692.0, (TX, TY, 0.8, 11.0, -33, 26, 34)), (695.2, (TX, TY + 0.4, 0.85, 6.0, -24, 24, 34)), (697.2, (TX, TY + 0.4, 0.85, 5.6, -20, 25, 34)), (701.8, (TX, TY + 0.2, 0.9, 6.6, -14, 24, 34)),
                         (705.0, (TX, TY + 0.2, 0.9, 7.6, -22, 22, 34)), (707.9, (TX, TY + 0.2, 0.9, 7.0, -24, 22, 34)), (709.4, (TX - 0.5, TY + 0.4, 1.05, 6.6, -14, 19, 34)), (713.4, (TX - 0.4, TY + 0.4, 1.05, 6.2, -12, 18, 34)),
                         (716.0, (TX + 0.6, TY + 0.3, 0.9, 9.0, -36, 24, 34)), (719.0, (TX + 1.0, TY + 0.6, 0.95, 10.0, -42, 24, 34))], ta)

    def innenbild(self, ta, cam, overlay=True):
        R = self.R; flack = 1.0 + 0.05 * math.sin(ta * 9.1) + 0.03 * math.sin(ta * 23.0); still = 1.0 - 0.25 * pulse(ta, 705.2, 708.0, 0.6, 0.5)
        pos = [(i, self.pose(i, ta)) for i in range(13)]; M = []
        for i, po in pos:
            if po is None: continue
            p = self.pl[i]; M.append((i, self.netz(i, po), innen.place(p[0], p[1], 0.0, p[2])))
        gp, gw = self.gehort(ta); geht = ta >= 716.45
        if geht: gm = self.geher.ms if (ta < 716.75 or self._gs >= self.gw_L - 0.01) else self.geher.m[int((self._gs / 1.4) % 1.0 * 12) % 12]; M.append((12, gm, innen.place(gp[0], gp[1], 0.0, gw if ta > 716.75 else math.pi - 0.5 * (1 - ramp(ta, 716.45, 716.75)))))
        lp = (TX, TY, 2.35)
        R.lights = [(lp, 11.0, tuple(c * 0.62 * flack * still for c in WARM)), ((TX, TY - 0.1, 1.0), 4.2, tuple(c * 0.55 * flack for c in (1.0, 0.66, 0.34))),
                    ((RW - 0.5, 0.5, 2.3), 10.0, tuple(c * 0.34 for c in (1.0, 0.76, 0.52))), ((1.0, RD - 1.0, 2.0), 7.0, tuple(c * 0.26 for c in (1.0, 0.72, 0.44)))]
        R.shadow(lp, [self.m_raum] + [(m, Mx) for _, m, Mx in M], soft=0.06)
        R.env = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.08, 0.10, 0.16), skyCol=(0.085, 0.095, 0.14), gndCol=(0.035, 0.035, 0.05), stars=1.0, fogCol=(0.020, 0.028, 0.055), zenith=(0.010, 0.016, 0.04))
        R.hide = 0.0; R.begin(cam, fog=0.0, innen=True); R.draw(self.m_raum)
        R.draw(self.m_tuer, M=innen.place(6.06, RD - 0.02, 0.0, -1.35 * ease(ramp(ta, 717.5, 718.3))))
        for i, m, Mx in M:
            gl = (0, 0, 0)
            if i == 1: gl = tuple(c * 0.10 * pulse(ta, 708.6, 713.6, 0.4, 0.5) for c in BERN)
            if i == 12: gl = tuple(c * 0.16 * pulse(ta, 715.9, 718.8, 0.3, 0.3) for c in KG.BLAU)
            R.draw(m, M=Mx, glow=gl)
        # Brot: liegt – wird gehoben – gebrochen – nach beiden Seiten gereicht; Becher: geht reihum
        if ta < 694.9: R.draw(self.m_halb, M=innen.place(*(self.brot0 + (0.045, 0, 0)))); R.draw(self.m_halb, M=innen.place(*(self.brot0 - (0.045, 0, 0))))
        else:
            HL, HR = self.brothaende(ta); f = ease(ramp(ta, 696.9, 697.5)); zt = TH + 0.008
            for H_, sx in ((HL, 1), (HR, -1)):
                z0 = np.array([TX + sx * 0.52, TY + 0.30, zt]); b = ramp(ta, 694.9, 695.5); q = (self.brot0 + (sx * 0.045, 0, 0)) * (1 - b) + (H_ - (0, 0, 0.03)) * b; q = q * (1 - f) + z0 * f
                R.draw(self.m_halb, M=innen.place(*q, sx * 0.4 * ramp(ta, 695.9, 696.3)), glow=tuple(c * 0.22 * pulse(ta, 695.0, 698.0, 0.3, 0.6) for c in BERN))
        ku = self.kelch_u(ta); kq = self.kelch_ort(ku); R.draw(self.m_kelch, M=innen.place(*kq), glow=tuple(c * 0.25 * pulse(ta, 696.3, 702.2, 0.3, 0.6) for c in BERN))
        a = R.end  # (Abschluss macht der Aufrufer)
        o = Overlay(cam)
        if overlay:
            KG.tafel(o, "THE UPPER ROOM", "house and furnishings not recorded – a reconstruction", pulse(ta, 692.3, 697.6, 0.4, 0.5))
            KG.schild(o, self.kopfp[0] + (0, 0, 0.15), "JESUS", pulse(ta, 692.4, 695.0, 0.3, 0.4), dx=-70, dy=-110, size=28, fill=KG.BLAU_T, dot=False)
            KG.schild(o, self.kopfp[4] + (0, 0, 0.15), "THE TWELVE", pulse(ta, 693.6, 696.2, 0.3, 0.4), dx=-30, dy=-130, size=28, fill=KG.BLAU_T, dot=False)
            # die Worte ueber Brot und Becher (Mk 14,22–24) – woertlich, mit Quelle
            a1 = pulse(ta, 698.1, 701.6, 0.3, 0.5); a2 = ramp(ta, 699.8, 700.2) * a1
            if a1 > 0:
                o.plate((70, 912, 640, 1024), 0.85 * a1); o.text((96, 926), "“THIS IS MY BODY”", "Inter-Bold.otf", 30, AMBER, a1, "l", 1.5, shadow=False)
                o.text((96, 972), "“THIS IS MY BLOOD”", "Inter-Bold.otf", 30, AMBER, a2, "l", 1.5, shadow=False); KG.quelle(o, "MARK 14:22–24", a1)
            a3 = pulse(ta, 703.0, 707.9, 0.3, 0.5)
            if a3 > 0: KG.tafel(o, "“ONE OF YOU WILL BETRAY ME”", None, a3, gross=30); KG.quelle(o, "MARK 14:18", a3)
            for i, tz in ((6, 705.3), (3, 705.7), (10, 706.0), (8, 706.3), (2, 706.6), (11, 706.9)):
                blase.zeichne(o, cam, self.kopfp[i] + (0, 0, 0.22), "frage", pulse(ta, tz, 708.0, 0.2, 0.35), "l" if i % 2 else "r", 0.8)
            pk = np.array([self.pl[1][0], self.pl[1][1], 1.80])
            KG.schild(o, pk, "PETER", pulse(ta, 708.6, 713.5, 0.3, 0.5), dx=-150, dy=-70, size=28, fill=KG.BLAU_T, sub="fisherman from Galilee", dot=False)
            blase.zeichne(o, cam, pk + (0, 0, 0.05), "schwur", pulse(ta, 711.3, 713.6, 0.2, 0.4), "r", 0.95)
            for i, tz in ((4, 714.0), (7, 714.3), (9, 714.5), (5, 714.7), (11, 714.9)):
                blase.zeichne(o, cam, self.kopfp[i] + (0, 0, 0.22), "schwur", pulse(ta, tz, 715.8, 0.18, 0.3), "l" if i % 2 else "r", 0.7)
            a4 = pulse(ta, 716.0, 718.6, 0.3, 0.4)
            if a4 > 0: KG.tafel(o, "ONE OF THE TWELVE LEAVES", None, a4, farbe=KG.BLAU_T, gross=30); KG.quelle(o, "JOHN 13:30", a4)
            self.uhr(o, ta)
        return o

    def kelch_u(self, ta): return ease(ramp(ta, 696.5, 702.0))
    def kelch_ort(self, u):
        """Der Becher wandert einmal um den Tisch (an der Tischkante entlang, von Jesus nach links herum zurueck)."""
        hx, hy = 1.52, 0.36; E = [(0.22, hy), (-hx, hy), (-hx, -hy), (hx, -hy), (hx, hy), (0.22, hy)]; P = np.array([(TX + x, TY + y) for x, y in E])
        q, _ = KG.auf_weg(P, u * 7.52 * 1.0); hub = 0.10 * math.sin(u * math.pi * 12) ** 2 * (1 if 0 < u < 1 else 0)
        return np.array([q[0], q[1], TH + 0.008 + hub])

    # ---------- Stadtbild ----------
    def cam_stadt(self, ta):
        h = self.haus
        if ta < 700: return KG.fahrt([(668.0, (-150, -230, 30, 1500, 294, 19, 36)), (678.0, (-190, -280, 30, 1380, 290, 18, 36)), (688.6, (-280, -400, 30, 1150, 286, 19, 36)),
                                      (691.4, (h[0], h[1], h[2] - 2, 170, 300, 26, 34)), (693.0, (h[0], h[1], h[2] - 2, 120, 302, 27, 34))], ta)
        return KG.fahrt([(717.0, (h[0], h[1], h[2] - 3, 130, 318, 28, 34)), (719.4, (h[0] + 20, h[1] + 10, h[2] - 4, 190, 314, 24, 34)), (723.4, (h[0] + 60, h[1] + 60, h[2], 620, 304, 15, 36))], ta)

    def uhr(self, o, ta):
        sp = ramp(ta, 673.7, 674.2); ant = ease(ramp(ta, 673.7, 675.2)); rot = max(pulse(ta, 673.7, 676.6, 0.3, 0.8), pulse(ta, 684.4, 688.6, 0.3, 0.8) * (0.75 + 0.25 * math.sin((ta - 684.4) * 5.0)))
        KG.uhr(o, 4, 1.0, zusatz="6 PM" if ta < 673.7 else None, marke=(5, "SABBATH · SUNSET", ramp(ta, 675.8, 676.4)), spanne=(4, 5, "24 H", sp, ant), rot=rot)

    def stadtbild(self, ta, t, cam, L=None):
        R = self.R; Wt = self.W; R.lights = []; R.shadow(None)
        nacht = 0.62 * ease(ramp(ta, 671.3, 679.5)) + 0.14 * ease(ramp(ta, 683.0, 690.0)) + 0.22 * ease(ramp(ta, 700.0, 721.0)); leer = ease(ramp(ta, 671.5, 680.0))
        hell = Wt.bild(cam, t, vk=1.0 - 0.9 * leer, nacht=nacht, volk=leer < 0.995, kaiphas=False)
        hell(1.0); R.draw(self.m_fen, emis=ramp(ta, 677.0, 681.0) * (0.75 + 0.25 * nacht))
        if ta > 700:                                                                          # zwoelf blaue Marken bleiben, eine loest sich und geht in die Gasse
            u = ease(ramp(ta, 718.2, 722.0)); s = u * self.jw_u[-1]; gz = max(1.0, cam.dist / 170.0); q = np.array([np.interp(s, self.jw_u, self.jw[:, k]) for k in range(3)])
            self.p_bl.draw(np.concatenate([self.dach, q[None]]), np.array([0.9 * gz] * 12 + [2.0 * gz * (1 - 0.6 * ramp(ta, 721.8, 723.3))]), KG.BLAU, emis=0.45)
            R.line(self.l_jw, KG.BLAU, 2.4, 0.8 * (1 - ramp(ta, 721.8, 723.2)), emis=1.8, to=u, frm=max(0.0, u - 0.5), depth="vorn", vor=0.02)
        Wt.schluss(cam, t, 0.42 * (1 - 0.6 * nacht))
        o = Overlay(cam)
        KG.tafel(o, "THURSDAY  ·  6 PM", "sunset – the Jewish day ends and a new one begins", pulse(ta, 668.5, 673.4, 0.3, 0.5))
        self.frist(o, ta)
        if L is not None:
            aL = pulse(ta, 689.9, 692.6, 0.4, 0.3); KG.lupe(o, L, (1330, 560), 250, o.cam.px(self.haus), aL, KG.BLAU_T, "AN UPSTAIRS ROOM", "location not recorded – shown: the traditional site", seite="u")
        if ta > 700:
            KG.schild(o, self.haus, "THE ELEVEN STAY", pulse(ta, 718.6, 721.8, 0.4, 0.5), dx=-170, dy=-120, size=26, fill=KG.BLAU_T, dot=False)
            a = ramp(ta, 722.0, 722.5)
            if a > 0:
                o.plate((560, 836, 1360, 990), 0.86 * a); o.text((960, 862), "“AND IT WAS NIGHT.”", "Inter-Bold.otf", 50, TEXT, a, "m", 3.0, shadow=False)
                o.text((960, 940), "JOHN 13:30", "Inter-Medium.otf", 22, AMBER, a, "m", 3.0, shadow=False)
        self.uhr(o, ta)
        return o

    def frist(self, o, ta):
        """Die Frist: Leiste Do 18 Uhr → Fr 18 Uhr mit laufender Uhr; darueber drei durchgestrichene Zeichen (Gericht, Hinrichtung, Begraebnis)."""
        a = pulse(ta, 673.7, 689.0, 0.5, 0.6)
        if a <= 0: return
        x0, x1, y = 560, 1360, 950; o.plate((x0 - 60, y - 150 * ramp(ta, 680.6, 681.1) - 62, x1 + 60, y + 62), 0.86 * a)
        rest = 24 * 3600 - max(0.0, ta - 673.7); hh = int(rest // 3600); mm = int(rest % 3600 // 60); ss = int(rest % 60); gr = pulse(ta, 684.4, 688.8, 0.3, 0.6)
        col = KG._mix(AMBER, RED, gr)
        o.text((960, y - 52), f"{hh:02d}:{mm:02d}:{ss:02d}", "Inter-Bold.otf", 40 + 8 * gr, col, a, "m", 3.0, shadow=False)
        o.line([(x0, y + 8), (x1, y + 8)], TEXT_DIM, 3.0, 0.6 * a); u = ease(ramp(ta, 673.7, 675.4)); o.line([(x0, y + 8), (x0 + (x1 - x0) * u, y + 8)], col, 5.0, a)
        for i in range(25): xx = x0 + (x1 - x0) * i / 24; o.line([(xx, y + 2), (xx, y + (16 if i % 6 == 0 else 12))], TEXT_DIM, 1.5, 0.7 * a)
        o.dot((x0 + (x1 - x0) * (1 - rest / 86400.0) + 0, y + 8), 7, AMBER, a)
        o.text((x0, y + 26), "THU 6 PM", "Inter-Bold.otf", 18, AMBER, a, "m", 1.5, shadow=False)
        a2 = ramp(ta, 675.8, 676.4) * a; o.text((x1, y + 26), "FRI 6 PM  ·  SABBATH BEGINS", "Inter-Bold.otf", 18, TEXT, a2, "m", 1.5, shadow=False); o.dot((x1, y + 8), 7, TEXT, a2)
        # drei Zeichen: Waage (Gericht), Kreuz (Hinrichtung), Felsengrab mit Rollstein (Begraebnis) – je rot durchgestrichen
        for k, (tz, name) in enumerate(((681.1, "NO COURT"), (682.0, "NO EXECUTION"), (683.1, "NO BURIAL"))):
            b = ramp(ta, tz, tz + 0.3) * a
            if b <= 0: continue
            cx = 700 + 260 * k; cy = y - 150; w = 2.6; c = TEXT
            if k == 0:
                o.line([(cx, cy - 34), (cx, cy + 30)], c, w, b); o.line([(cx - 18, cy + 30), (cx + 18, cy + 30)], c, w, b); o.line([(cx - 36, cy - 26), (cx + 36, cy - 26)], c, w, b)
                for sx in (-1, 1): o.line([(cx + sx * 36, cy - 26), (cx + sx * 50, cy + 4), (cx + sx * 22, cy + 4), (cx + sx * 36, cy - 26)], c, 2.0, b); o.line([(cx + sx * 52, cy + 5), (cx + sx * 36, cy + 14), (cx + sx * 20, cy + 5)], c, w, b)
            elif k == 1:
                o.line([(cx, cy - 36), (cx, cy + 32)], c, 4.0, b); o.line([(cx - 22, cy - 16), (cx + 22, cy - 16)], c, 4.0, b); o.line([(cx - 26, cy + 32), (cx + 26, cy + 32)], c, w, b)
            else:
                P = [(cx - 40 + 80 * i / 16, cy + 30 - 58 * math.sin(math.pi * i / 16) ** 0.7) for i in range(17)]; o.line([(cx - 48, cy + 30)] + P + [(cx + 48, cy + 30)], c, w, b)
                o.line([(cx - 14, cy + 30), (cx - 14, cy), (cx + 6, cy), (cx + 6, cy + 30)], c, 2.0, b)
                C = [(cx + 20 + 17 * math.cos(6.283 * i / 20), cy + 13 + 17 * math.sin(6.283 * i / 20)) for i in range(21)]; o.line(C, c, w, b)
            s = ramp(ta, tz + 0.15, tz + 0.4) * a; o.line([(cx - 46, cy + 40), (cx - 46 + 92 * s, cy + 40 - 80 * s)], RED, 5.0, s)
            o.text((cx, cy + 50), name, "Inter-Bold.otf", 19, RED, b, "m", 1.5, shadow=False)

    # ---------- Bild ----------
    def frame(self, t):
        R = self.R; ta = A0 + t; fade = ramp(ta, A0, A0 + 0.4)
        k_in = ramp(ta, T_IN - 0.4, T_IN + 0.4); k_out = ramp(ta, T_OUT - 0.4, T_OUT + 0.4); inn = k_in * (1 - k_out)
        A = B = None
        if inn < 1.0:
            L = None
            if 689.8 < ta < 693.0:
                ci = self.cam_innen(ta); self.innenbild(ta, ci, overlay=False); a = R.end(None, bloom=0.5, thr=0.9, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
                from PIL import Image; L = Image.fromarray(a[:, x0:x0 + h].copy())
            cam = self.cam_stadt(ta); o = self.stadtbild(ta, t, cam, L); A = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=fade)
            if inn <= 0: return A
            A = A.copy()
        cam = self.cam_innen(ta); o = self.innenbild(ta, cam); B = R.end(o.im if o.used else None, bloom=0.6, thr=0.9, vig=0.45, fade=fade)
        if A is None: return B
        return (A.astype(np.float32) * (1 - inn) + B.astype(np.float32) * inn + 0.5).astype(np.uint8)

if __name__ == "__main__": run(Szene())
