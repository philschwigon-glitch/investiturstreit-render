"""Gemeinsame Kulisse, zweite Fassung: Tempelberg (tempel2), Stadt und Gelaende (stadt2, berg), Menge, Hofgeschehen, Posten, Kaiphas.
Was im Hof zu sehen ist und woher es stammt (Stellen in quellen/konzept-genauigkeit.md):
  Rauch vom Altar (Morgen-Tamid, Ex 29,38-42) · Priester am Altar, Leviten auf den 15 Stufen (m. Tamid 7; m. Middot 2,5) ·
  Wechslertische (m. Schek. 1,3) und Taubenhaendler mit Kaefigen (Mt 21,12; Joh 2,14) in der Koeniglichen Halle – Ort ANNAHME ·
  Laemmer (Joh 2,14) · Lehrer mit Zuhoerern in der Osthalle (Joh 10,23) · Bettler an den Treppen (Apg 3,2) ·
  Posten der Hilfstruppen auf den Hallendaechern (Bell. 2,224; 5,244) · alle im Bezirk barfuss (m. Ber. 9,5).
Die Verteilung der einzelnen Menschen und Staende ist frei gesetzt (ANNAHME)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import antike as A
import gestalt as G
import lage as L
import berg as B
import tempel2 as T
import stadt2

NOTE = "Reconstruction: Josephus, Mishnah Middot, excavations · terrain: elevation data, valleys deepened · houses, crowd, stalls placed freely"
ROT = (1.0, 0.20, 0.12); BERN = (1.0, 0.62, 0.18)
KAIPHAS = (86.0, -194.0)          # Standort im Bild (ANNAHME): Suedrand im Osten, vor der Koeniglichen Halle (Rueckmeldung 7)
K_ANG = 1.0                       # er blickt nach Nordnordosten in den Hof
K_TURN = (0.05, -0.75)            # Kopfdrehung: zuerst in den Hof, dann hinauf zum Dach der Osthalle (rechts von ihm)


def sonne(hoehe_grad=15.0, nord=0.08):
    """Sonne Anfang April kurz nach dem Aufgang ueber dem Oelberg: Azimut ~ 85 Grad (knapp noerdlich von Ost)."""
    ox, oy = L.OST; nx, ny = L.NORD; h = math.radians(hoehe_grad); v = np.array([(ox + nx * nord) * math.cos(h), (oy + ny * nord) * math.cos(h), math.sin(h)]); return tuple(v / np.linalg.norm(v))


# Licht linear: tiefe warme Morgensonne, kuehles Himmelslicht in den Schatten, pfirsichfarbener Horizont, Dunst leuchtet zur Sonne hin
TAG = dict(sunDir=sonne(), sunCol=(2.8, 2.2, 1.45), volCol=(2.1, 1.85, 1.15), skyCol=(0.34, 0.42, 0.62), gndCol=(0.30, 0.24, 0.19), fogCol=(0.74, 0.71, 0.62), zenith=(0.10, 0.25, 0.62), hazeCol=(1.20, 1.02, 0.56), hazeAmt=0.7, wolken=1.0, wolkeCol=(1.12, 0.98, 0.80), stars=0.0)
_W4 = (0.0, math.pi / 2, math.pi, -math.pi / 2)


def _vier(fn):
    """Ein Figurennetz in vier Blickrichtungen (Exemplare koennen nicht gedreht werden)."""
    out = []
    for w in _W4: g = Geo(); I.put(g, fn(), 0, 0, 0, w); out.append(g)
    return out


def schaf():
    g = Geo(); w = (0.90, 0.87, 0.80); g.sphere((0, 0, 0.42), 1.0, w, 0.0, 8, 5); d = g.data()
    g = Geo(); I.add(g, d, I.tr(0, 0, 0.42) @ I.sc(0.36, 0.20, 0.20) @ I.tr(0, 0, -0.42)); g.sphere((0.36, 0, 0.50), 0.10, (0.30, 0.26, 0.22), 0.0, 6, 4)
    for sx in (-0.2, 0.2):
        for sy in (-0.09, 0.09): g.box((sx - 0.025, sy - 0.025, 0), (sx + 0.025, sy + 0.025, 0.28), (0.30, 0.26, 0.22))
    return g


def wechslertisch(i=0):
    """Niedriger Tisch mit Muenzstapeln, dahinter ein sitzender Wechsler."""
    g = Geo(); holz = (0.46, 0.33, 0.20); g.box((-0.55, -0.35, 0.62), (0.55, 0.35, 0.68), holz)
    for sx in (-0.48, 0.42):
        for sy in (-0.28, 0.22): g.box((sx, sy, 0), (sx + 0.06, sy + 0.06, 0.62), holz)
    rng = np.random.default_rng(i)
    for k in range(7): x, y = rng.uniform(-0.4, 0.4), rng.uniform(-0.22, 0.22); g.revolve([(0.022, 0.68), (0.022, 0.68 + rng.uniform(0.01, 0.06))], 8, (0.80, 0.80, 0.78), 0.1, (x, y, 0), cap=True)
    g.box((-0.20, 0.50, 0.0), (0.20, 0.82, 0.40), holz); I.put(g, G.pilger(200 + 3 * i, sitz=0.40, arme=((0.9, 0.7, 0.05), (0.8, 0.9, 0.05)), fein=1), 0.0, 0.62, 0, -math.pi / 2)
    return g


def taubenstand(i=0):
    """Gestapelte Weidenkaefige mit Tauben, Haendler steht dahinter."""
    g = Geo(); korb = (0.60, 0.48, 0.30)
    for (x, y, z) in ((-0.5, 0, 0), (0.1, 0, 0), (0.7, 0, 0), (-0.2, 0, 0.42), (0.4, 0, 0.42), (0.1, 0, 0.84)):
        for a, b in (((x - 0.26, y - 0.22, z), (x + 0.26, y + 0.22, z + 0.03)), ((x - 0.26, y - 0.22, z + 0.37), (x + 0.26, y + 0.22, z + 0.40))): g.box(a, b, korb)
        for u in np.linspace(-0.25, 0.25, 7):
            g.box((x + u - 0.008, y - 0.22, z), (x + u + 0.008, y - 0.205, z + 0.40), korb); g.box((x + u - 0.008, y + 0.205, z), (x + u + 0.008, y + 0.22, z + 0.40), korb)
        g.sphere((x, y, z + 0.13), 0.07, (0.86, 0.86, 0.88), 0.0, 6, 4); g.sphere((x + 0.07, y, z + 0.19), 0.035, (0.86, 0.86, 0.88), 0.0, 5, 3)
    I.put(g, G.pilger(300 + 3 * i, arme=((0.5, 0.6, 0.05), (0.2, 0.3, 0.05)), fein=1), 0.1, 0.75, 0, -math.pi / 2)
    return g


class Hof2:
    NAH, MITTEL = 16.0, 75.0          # Abstaende, bis zu denen die feine / mittlere Figur gezeichnet wird

    def __init__(self, R, menge=26000, seed=7, laeufer=18, kaiphas_posen=10):
        self.R = R; rng = np.random.default_rng(seed); R.env.update(TAG); kx, ky = KAIPHAS
        self.g_nah = R.mesh(B.gelaende(-900, 1100, -1100, 900, 10.0)); self.g_fern = R.mesh(B.gelaende(-4200, 4400, -4200, 4000, 60.0, loch=(-900, 1100, -1100, 900), glatt=2))
        g = B.umfassung(); I.add(g, T.pflaster()); I.add(g, T.hallen()); I.add(g, T.schaechte()); I.add(g, T.suedtreppe()); I.add(g, T.robinson()); I.add(g, T.schuschan())
        I.add(g, T.bezirk(), T.H_M); sg, self.tafeln = T.schranke(); I.add(g, sg, T.H_M); self.berg = R.mesh(g)
        ag, self.tuerme = T.antonia(); self.antonia = R.mesh(ag); self.saeulen = R.mesh(T.saeule(24), T.saeulen()); self.stadt = stadt2.Stadt(R)
        # ---- Menge im Aussenhof: dicht im Sueden (vor der Koeniglichen Halle) und um den inneren Bezirk, lockerer im Norden
        # Menschen stehen in Gruppen (Familien, Reisegesellschaften) mit Luecken und Gassen dazwischen, nicht gleichmaessig verteilt
        from scipy.spatial import cKDTree
        sa, sb, su, sn, sl = T._kante('S'); P = []; grp = []; ng = 0
        while len(P) < menge * 1.5:
            x = rng.uniform(-160, 160, 20000); y = rng.uniform(-250, 250, 20000)
            w = np.where(y < -40, 1.0, 0.42) * np.where(T.in_halle(x, y), 0.55, 1.0) * (0.35 + 0.65 * (np.sin(x * 0.11 + 1.3 * np.sin(y * 0.07)) * np.sin(y * 0.09 + 1.1 * np.sin(x * 0.05)) > -0.35))
            ok = rng.random(20000) < w
            for cx, cy in zip(x[ok], y[ok]):
                k = int(rng.choice((1, 2, 3, 4, 5, 6, 8), p=(0.22, 0.22, 0.18, 0.14, 0.10, 0.08, 0.06))); r = 0.34 * math.sqrt(k) + 0.15
                aa = rng.uniform(0, 6.28, k); rr = r * np.sqrt(rng.uniform(0.15, 1.0, k)) if k > 1 else np.zeros(1)
                P += list(zip(cx + rr * np.cos(aa), cy + rr * np.sin(aa))); grp += [ng] * k; ng += 1
        P = np.array(P); grp = np.array(grp); x, y = P[:, 0], P[:, 1]; dS = (x - sa[0]) * sn[0] + (y - sa[1]) * sn[1]
        ok = T.hof_frei(x, y, 0.8) & ~self._gasse(x, y) & (np.hypot(x - kx, y - ky) > 3.3) & ~((dS > T.KS[3] + 2.0) & (dS < T.KS[3] + 20.0))
        P = P[ok]; grp = grp[ok]; keep = np.ones(len(P), bool)
        for a, b in cKDTree(P).query_pairs(0.50): keep[b] = False
        P = P[keep][:menge]; grp = grp[keep][:menge]; n = len(P); self.menge_p = P; self.n_menge = n
        typ = rng.choice(len(G.MENGE_TYPEN), n, p=[0.22, 0.15, 0.13, 0.06, 0.21, 0.11, 0.12])                       # wurf, umhang, tunika, schleier_m, frau, frau2, kind
        frau = (typ == 4) | (typ == 5); kind = typ == 6
        rot = np.arctan2(T.H0[1] - P[:, 1], T.H0[0] - P[:, 0]) + rng.normal(0, 0.45, n)                              # die meisten schauen zum Heiligtum
        frei_ = rng.random(n) < 0.30; rot[frei_] = rng.uniform(0, 2 * math.pi, frei_.sum())
        gm = np.zeros((grp.max() + 1, 3)); np.add.at(gm, grp, np.concatenate([P, np.ones((n, 1))], 1)); gm = gm[:, :2] / np.maximum(gm[:, 2:], 1)      # Gruppenmitte
        zur = np.hypot(gm[grp, 0] - P[:, 0], gm[grp, 1] - P[:, 1]) > 0.25; rede = zur & (rng.random(grp.max() + 1)[grp] < 0.45)                      # ein Teil der Gruppen steht im Gespraech einander zugewandt
        rot[rede] = np.arctan2(gm[grp[rede], 1] - P[rede, 1], gm[grp[rede], 0] - P[rede, 0]) + rng.normal(0, 0.3, rede.sum())
        tint = np.where(frau[:, None], np.array(G.FARBEN + G.NATUR[:2])[rng.integers(len(G.FARBEN) + 2, size=n)], np.array(G.NATUR)[rng.integers(len(G.NATUR), size=n)]) * rng.uniform(0.90, 1.04, (n, 1))
        gr = np.where(kind, rng.uniform(0.60, 0.78, n), np.where(frau, rng.uniform(0.97, 1.03, n), rng.uniform(0.95, 1.04, n)))
        self.m_inst = np.concatenate([P, np.zeros((n, 1)), gr[:, None], tint, rot[:, None]], 1).astype(np.float32); self.m_typ = typ
        self.menge = []                                                                                              # je Typ drei Feinheiten
        for k, name in enumerate(G.MENGE_TYPEN):
            nk = int((typ == k).sum()); self.menge.append([R.mesh(G.menge_netz(name, 0), self.m_inst[typ == k]), R.mesh(G.menge_netz(name, 1), platz=min(nk, 5000)), R.mesh(G.menge_netz(name, 2), platz=min(nk, 220))])
        # ---- Pilger auf der Suedtreppe: steigen zum Doppeltor hinauf (wandern je Bild, siehe _treppe)
        a, b, u, nrm, lg = T._kante("S"); s0, w = T.TUNNEL[0][0], 64.0; nt = 420
        self.tr = dict(s=s0 + rng.uniform(-w / 2 + 1.5, w / 2 - 1.5, nt), d0=rng.uniform(0, 30 * 0.62 + 14.0, nt), v=rng.uniform(0.32, 0.50, nt), gr=rng.uniform(0.94, 1.04, nt), typ=rng.choice(6, nt),
                       tint=np.array(G.NATUR + G.FARBEN)[rng.integers(12, size=nt)] * rng.uniform(0.9, 1.04, (nt, 1)), kante=(a, u, nrm))
        self.tr["gr"][self.tr["typ"] == 5] *= 0.72
        self.treppe = [R.mesh(G.menge_netz(G.MENGE_TYPEN[k if k < 5 else 6], 1), platz=nt) for k in range(6)]
        # ---- Staende in und vor der Koeniglichen Halle (Ort ANNAHME): Wechsler, Tauben; Laemmer in Huerden
        fest = Geo(); self.staende = []
        for k in range(26):
            s = 30.0 + k * 8.6 + rng.uniform(-1, 1); d = T.KS[3] + 4.5 + (k % 2) * 3.5; p = a + u * s + nrm * d
            if T.im_schacht(p[0], p[1], 3.0): continue
            I.put(fest, wechslertisch(k) if k % 3 else taubenstand(k), p[0], p[1], 0, math.pi * (k % 2)); self.staende.append((p[0], p[1], "tisch" if k % 3 else "tauben"))
        sch = []
        for (s_, d_) in ((48.0, T.KS[3] + 16.0), (150.0, T.KS[3] + 16.0), (220.0, T.KS[3] + 12.0)):      # der oestliche Pferch liegt NEBEN dem Kameraweg, nicht darunter (Rueckmeldung 27)
            c = a + u * s_ + nrm * d_
            for (p0, p1) in (((-4, -2.5), (4, -2.4)), ((-4, 2.4), (4, 2.5)), ((-4, -2.5), (-3.9, 2.5)), ((3.9, -2.5), (4, 2.5))): fest.box((c[0] + p0[0], c[1] + p0[1], 0.0), (c[0] + p1[0], c[1] + p1[1], 0.75), (0.48, 0.36, 0.22))
            for k in range(14): sch.append((c[0] + rng.uniform(-3.4, 3.4), c[1] + rng.uniform(-2.0, 2.0), 0, rng.uniform(0.75, 1.0), 1, 1, 1, rng.uniform(0, 6.28)))
        import markt                                                                                                 # feste Staende: Koenigliche Halle und Weststrasse (Rueckmeldung 13, B)
        mg, msch, mrind, self.markt_meiden = markt.halle(); I.add(fest, mg.data()); I.add(fest, markt.weststrasse().data())
        sch = sch + [tuple(r) for r in msch]; self.rinder = R.mesh(markt.tier("rind"), mrind)
        self.schafe = R.mesh(schaf(), np.array(sch, np.float32)); self.huerden = [tuple(a + u * s_ + nrm * d_) for s_, d_ in ((48.0, T.KS[3] + 16.0),)]
        # ---- Lehrer mit Zuhoerern in der Osthalle (Halle Salomos)
        ao, bo, uo, no_, lgo = T._kante("O"); c = ao + uo * (lgo * 0.42) + no_ * (T.HT * 0.55); self.lehrer_p = (c[0], c[1])
        I.put(fest, G.pilger(77, sitz=0.45, arme=((1.0, 0.5, 0.1), (0.4, 0.6, 0.05)), fein=1), c[0], c[1], 0, math.atan2(no_[1], no_[0])); fest.box((c[0] - 0.25, c[1] - 0.25, 0), (c[0] + 0.25, c[1] + 0.25, 0.45), (0.80, 0.77, 0.70))
        for k in range(16):
            ang = -1.2 + 2.4 * (k % 8) / 7; r = 2.4 + 1.1 * (k // 8); wx = math.atan2(no_[1], no_[0]) + ang; p = (c[0] + r * math.cos(wx), c[1] + r * math.sin(wx))
            I.put(fest, G.pilger(80 + k, sitz=0.12, nod=0.1, fein=1) if k < 8 else G.pilger(80 + k, nod=0.1, fein=1), p[0], p[1], 0, wx + math.pi)
        # ---- Bettler an den Treppenausgaengen
        for j, (s_, w_) in enumerate(T.TUNNEL):
            p = a + u * (s_ + w_ / 2 + 1.6) + nrm * (T.T_D1 + 1.5); I.put(fest, G.pilger(120 + j * 3, sitz=0.10, arme=((1.2, 0.3, 0.1), (0.2, 0.4, 0.05)), nod=-0.2, fein=1), p[0], p[1], 0, math.pi / 2)
        # ---- innerer Bezirk: Priester am Altar und auf der Rampe, Leviten auf den halbrunden Stufen, zwei Trompeter, Torwachen
        def li(x, y, z, w, f): px, py, _ = T.rahmen(x, y); I.put(fest, f, px, py, z, w + T.PHI)
        ax = T.ALTAR_X
        for k in range(5): li(ax - 5 + k * 2.4, 4.6 * (-1) ** k, T.Z_PRI + 9 * T.E + 0.12, math.pi if k % 2 else 0.0, G.priester(arme=((0.9, 0.5, 0.05), (0.9, 0.5, 0.05)), fein=1))
        for k in range(3): li(ax, -16 * T.E - 26 * T.E + k * 9 * T.E, T.Z_PRI + 9 * T.E * (k * 9 / 32 + 6 / 32), math.pi / 2, G.priester(walk=k / 3, fein=1))
        for k in range(8): li(ax + 14 + rng.uniform(-3, 3), rng.uniform(-22, 22), T.Z_PRI, rng.uniform(0, 6.28), G.priester(fein=1))
        for k in range(12): li(T.AZ_O + 1.2 + 5.2 + 0.62 * (k % 3) * 2, -5.5 + k * 1.0, T.Z_FRAU + (T.Z_ISR - T.Z_FRAU) * (15 - 9 - (k % 3) * 2) / 15, 0.0, G.priester(levit=True, arme=((0.7, 0.9, 0.05), (0.7, 0.9, 0.05)), fein=1))
        for sy in (-1, 1): li(T.AZ_O - 2.0, sy * 6.0, T.Z_ISR, 0.0, G.priester(arme=((1.5, 1.9, 0.05), (0.2, 0.3, 0.05)), fein=1))      # Trompeter am Nikanortor (m. Tamid 7,3)
        for sy in (-1, 1): li(T.FR_O + 3.0, sy * 4.6, T.Z_HEL, 0.0, G.priester(levit=True, fein=1))                         # Leviten als Torwachen (m. Middot 1,1)
        fi = []
        for k in range(900):                                                                                         # Volk im Frauenhof und im Hof Israels
            x = rng.uniform(T.AZ_O + 14, T.FR_O - 1.5); y = rng.uniform(-T.BR + 1.5, T.BR - 1.5)
            if (abs(x - T.AZ_O) < 21.5 or abs(x - T.FR_O) < 21.5) and abs(abs(y) - T.BR) < 21.5: continue
            px, py, _ = T.rahmen(x, y); fi.append((px, py, T.Z_FRAU, rng.uniform(0.9, 1.02), *(np.array((G.NATUR + G.FARBEN)[int(rng.integers(12))]) * rng.uniform(0.9, 1.05)), math.pi + T.PHI + rng.normal(0, 0.3)))
        fi = np.array(fi, np.float32); self.innen_volk = [R.mesh(G.menge_netz("umhang", 0), fi[::2]), R.mesh(G.menge_netz("frau", 0), fi[1::2])]
        self.fest = R.mesh(fest)
        # ---- Posten auf den Daechern (ein Netz, gedreht je Standplatz)
        PP = [(x, y, z + 0.75, w) for x, y, z, w in T.dachposten()]; self.posten_p = PP      # Wehrgang hinter der Bruestung (ANNAHME), damit die Posten ueber die Bruestung sehen
        self.bank = R.mesh(Geo().box((-0.8, -4.2, -0.75), (0.8, 4.2, 0.0), (0.88, 0.85, 0.78)), np.array([(x, y, z, 1.0, 1, 1, 1, w2) for x, y, z, w2 in PP], np.float32))
        self.posten = [R.mesh(G.soldat(fein=1), np.array([(x, y, z, 1.0, 1, 1, 1, w2) for x, y, z, w2 in PP], np.float32))]
        self.posten_nah = R.mesh(G.soldat(fein=2))
        # ---- Kaiphas: steht am Rand, Blick in den Hof; "blick" 0..1 hebt den Kopf zu den Daechern
        self.k_ang = K_ANG; self.kaiphas = []
        for i in range(kaiphas_posen):
            v = i / (kaiphas_posen - 1); g = Geo(); f = G.kaiphas(nod=0.06 - 0.50 * v, turn=K_TURN[0] + (K_TURN[1] - K_TURN[0]) * v, lean=-0.035 * v)
            I.put(g, f, kx, ky, 0, self.k_ang); self.kaiphas.append(R.mesh(g))
            if i == 0: self.k_kopf = (I.place(kx, ky, 0, self.k_ang) @ np.append(f.kopf, 1.0))[:3]
        # ---- Gehende in der Gasse vor der Westhalle (echter Schritt, 12 Phasen je Typ)
        self.typen = [[R.mesh(G.pilger(40 + i, kind=(i == 5), walk=k / 12)) for k in range(12)] for i in range(6)]; self.laeufer = []
        self.zyk = [4 * 0.30 * (float(np.random.default_rng(1000 + 40 + i).uniform(1.05, 1.32) if i == 5 else 1.66) / 1.72) for i in range(6)]
        for j in range(laeufer):
            r2 = np.random.default_rng(100 + j); nord = j % 2 == 0
            self.laeufer.append(dict(typ=j % 6, x=-130.2 + 1.7 * (j % 3) + r2.uniform(-0.3, 0.3), y0=r2.uniform(-190, 60), v=r2.uniform(0.80, 1.10) * (0.8 if j % 6 == 5 else 1.0), dir=1 if nord else -1))
        self.LY0, self.LY1 = -196.0, 70.0
        # ---- Rauch vom Altar: aufsteigende, groesser und duenner werdende Ballen
        self.rauch = R.mesh(Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.58), 0.0, 14, 9)); self.altar = T.rahmen(T.ALTAR_X, 0.0, T.Z_PRI + 9 * T.E)
        # ---- Sonnenschatten weit: Bauten, Saeulen, Menge (fern, alle), Staende – einmal
        self.fern_alle = [mm[0] for mm in self.menge]
        R.sonne([self.berg, self.antonia, self.saeulen, self.fest] + self.innen_volk + self.fern_alle + self.posten + self.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=0.9)
        self._nah_netze = []

    @staticmethod
    def _gasse(x, y):
        return (x > -132.5) & (x < -124.5) & (y > -200) & (y < 74)

    def _stufen(self, cam):
        """Menge je Bild auf drei Feinheiten verteilen (nach Abstand zur Kamera), was hinter der Kamera steht, entfaellt."""
        R = self.R; e = np.asarray(cam.eye, float); P = self.m_inst; d = np.sqrt((P[:, 0] - e[0]) ** 2 + (P[:, 1] - e[1]) ** 2 + e[2] ** 2 * 0 + (e[2] - 1.0) ** 2)
        f = np.asarray(cam.target, float) - e; f /= np.linalg.norm(f); vor = (P[:, 0] - e[0]) * f[0] + (P[:, 1] - e[1]) * f[1] + (1.0 - e[2]) * f[2]
        sicht = vor > -3.0 - 0.9 * d * math.sin(math.radians(min(85.0, cam.fov * 1.1)))                                # grosszuegiger Kegel
        skala = 38.0 / cam.fov; nah = self.NAH * skala; mittel = self.MITTEL * skala; out = []
        for k, (m0, m1, m2) in enumerate(self.menge):
            idx = np.where((self.m_typ == k) & sicht)[0]; dk = d[idx]
            i2 = idx[dk < nah]; i1 = idx[(dk >= nah) & (dk < mittel)]; i0 = idx[dk >= mittel]
            c2 = R._ib[id(m2[0])][1]; c1 = R._ib[id(m1[0])][1]
            if len(i2) > c2: o = np.argsort(d[i2]); i1 = np.concatenate([i1, i2[o[c2:]]]); i2 = i2[o[:c2]]
            if len(i1) > c1: o = np.argsort(d[i1]); i0 = np.concatenate([i0, i1[o[c1:]]]); i1 = i1[o[:c1]]
            out.append((R.instances(m0, P[i0]), R.instances(m1, P[i1]), R.instances(m2, P[i2])))
        return out

    def _treppe(self, t):
        """Pilger auf der Suedtreppe: wandern hinauf (30 Stufen je 0,62 m tief / 0,21 m hoch), oben durchs Tor, unten kommen neue."""
        tr = self.tr; a, u, nrm = tr["kante"]; weg = 30 * 0.62 + 14.0; d = (tr["d0"] + tr["v"] * t) % weg                 # d = Weg vom unteren Platz aus
        ab = weg - d - 0.0                                                                                             # Abstand vom oberen Treppenende
        stufe = np.clip(ab / 0.62, 0, 30); f = stufe - np.floor(stufe); z = -12.4 - (np.floor(stufe) + np.clip((f - 0.5) * 3.0 + 0.5, 0, 1)) * 0.21
        z = np.where(ab > 30 * 0.62, -12.4 - 30 * 0.21, z); wipp = 0.025 * np.abs(np.sin((d / 0.62) * math.pi))
        p = a[None] + u[None] * tr["s"][:, None] - nrm[None] * (ab + 0.3)[:, None]; rot = math.atan2(nrm[1], nrm[0]) + 0.12 * np.sin(tr["d0"] * 3.0)
        inst = np.concatenate([p, (z + wipp)[:, None], tr["gr"][:, None], tr["tint"], np.broadcast_to(rot, (len(d),))[:, None]], 1).astype(np.float32)
        return [self.R.instances(m, inst[tr["typ"] == k]) for k, m in enumerate(self.treppe)]

    def vorbereiten(self, cam, t, nah_schatten=True, extra=()):
        """Vor R.begin(): Exemplare verteilen, Bewegtes setzen, nahe Schattenkarte um das Geschehen rechnen."""
        R = self.R; self._st = self._stufen(cam); self._tr = self._treppe(t); self._lf = []
        for Lf in self.laeufer:
            span = self.LY1 - self.LY0; y = self.LY0 + ((Lf["y0"] - self.LY0 + Lf["dir"] * Lf["v"] * t) % span); ph = (Lf["v"] * t / self.zyk[Lf["typ"]] + Lf["y0"]) % 1.0
            self._lf.append((self.typen[Lf["typ"]][int(ph * 12) % 12], I.place(Lf["x"], y, 0, math.pi / 2 * Lf["dir"])))
        if nah_schatten and cam.dist < 160.0:
            f = np.asarray(cam.target, float) - np.asarray(cam.eye, float); f /= np.linalg.norm(f); rad = float(np.clip(cam.dist * 1.5, 16.0, 70.0)); mitte = np.asarray(cam.eye, float) + f * min(cam.dist, rad * 0.8)
            netze = [self.berg, self.saeulen, self.fest, self.antonia] + [m for st in self._st for m in st] + self._tr + self.posten + [self.kaiphas[self._k]] + self._lf + list(extra)
            R.sonne(netze, tuple(mitte), rad, size=4096, soft=0.10 + rad * 0.002, stufe=1, tiefe=900.0)
        else: R.sonne(None, stufe=1)

    def draw(self, cam, t, blick=0.0, glut_kaiphas=0.0, glut_posten=0.0, glut_antonia=0.0, antonia_alpha=1.0, kaiphas=True):
        R = self.R; R.draw(self.g_fern); R.draw(self.g_nah); self.stadt.draw(); R.draw(self.berg); R.draw(self.saeulen)
        R.draw(self.antonia, glow=tuple(c * 0.5 * glut_antonia for c in ROT))
        hide = R.hide; R.draw(self.fest); R.draw(self.schafe); R.draw(self.rinder)                # Tiere stehen, verlagern nur leicht das Gewicht (Rueckmeldung 26)
        for m in self.innen_volk: R.draw(m, sway=1.0)
        for m in self._tr: R.draw(m, sway=1.0)
        for st in self._st:
            for m in st: R.draw(m, sway=1.0)
        R.hide = 0.0
        gp = tuple(c * 0.22 * glut_posten for c in ROT)
        R.draw(self.bank)
        for m in self.posten: R.draw(m, glow=gp, tint=(*ROT, 0.30 * glut_posten), sway=0.35)
        if kaiphas: R.draw(self.kaiphas[self._k], glow=tuple(c * 0.55 * glut_kaiphas for c in BERN))
        for m, M in self._lf: R.draw(m, M)
        ax, ay, az = self.altar                                                                                     # Rauch zuletzt (durchscheinend)
        for i in range(40):
            u = ((t * 0.040 + i / 40.0) % 1.0); z = az + 0.5 + 170.0 * u ** 1.15; dr = 34.0 * u ** 1.5; r = 1.4 + 15.0 * u
            x = ax - dr * 0.75 + 2.2 * math.sin(i * 2.4 + t * 0.21) * u * 4; y = ay - dr * 0.35 + 2.0 * math.cos(i * 1.7 + t * 0.17) * u * 4
            R.draw(self.rauch, I.tr(x, y, z) @ I.sc(r, r, r * 0.85), alpha=0.50 * (1 - u) ** 1.3 * min(1.0, u * 8), depth_write=False, korn=0.0, stoff=0.0, weich=1.6)
        R.hide = hide

    def setze_blick(self, blick):
        self._k = min(len(self.kaiphas) - 1, max(0, int(round(blick * (len(self.kaiphas) - 1)))))


def cam_von(eye, ziel, fov=38.0):
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; lg = float(np.linalg.norm(d))
    return Cam(z, lg, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / lg)), fov)


if __name__ == "__main__":
    import time as _t
    class S:
        name, out, DUR = "t-hof2", "t-hof2.mp4", 10.0
        def __init__(self): self.R = Renderer(); st = _t.time(); self.h = Hof2(self.R); print("Menge:", self.h.n_menge, "Aufbau %.0f s" % (_t.time() - st)); self.R.look.update(belichtung=0.55, fogZ=-30.0)
        def frame(self, t):
            R, h = self.R, self.h; kx, ky = KAIPHAS; hx, hy, hz = h.altar; a, b, u, n, lg = T._kante("S"); st = h.staende[4]
            cams = [cam_von((-700, -420, 190), (0, -20, 10), 34), cam_von((-150, -180, 2.2), (hx, hy, 14), 44), cam_von((kx - 5.5, ky + 2.6, 1.9), (kx + 6, ky - 2.5, 1.5), 40),
                    cam_von((st[0] + 4.5, st[1] + 7.0, 1.9), (st[0], st[1], 0.8), 45), cam_von((hx - 110, hy - 10, 30), (hx + 10, hy, 16), 30), cam_von((-110, -330, -6), (-56, -252, -11), 50),
                    cam_von((-150.5, -120, T.DACH + 2.0), (-148, -150, T.DACH + 0.6), 45), cam_von((h.lehrer_p[0] - 9, h.lehrer_p[1] - 6, 2.0), (h.lehrer_p[0], h.lehrer_p[1], 0.9), 45),
                    cam_von((900, 100, 105), (0, 0, 25), 34), cam_von((-120, -175, 1.65), (-60, -225, T.KH_S), 50)]
            cam = cams[int(t) % len(cams)]; R.lights = []; R.time = t * 3.1; h.setze_blick(0.0); st = _t.time(); h.vorbereiten(cam, t * 3.1); R.begin(cam, fog=0.0011); h.draw(cam, t * 3.1); im = R.end(None, bloom=0.22, thr=1.5, vig=0.3); print("Bild %.1f s" % (_t.time() - st)); return im
    run(S())
