"""Freiwilligenmeldung und Abschied am Bahnhof – beides im Schwandorf-Modell (schwandorf.py), aus der Vogelperspektive mit Lupen.
BELEGT: Wenzl war 18 (Wehrpflicht ab 20) – also sehr wahrscheinlich Freiwilliger; „Weihnachten wieder zu Hause“ als Spruch jenes Sommers; Bahnhof und Gleise (Lage).
ANGENOMMEN: WO er sich meldete (hier: Tisch auf dem unteren Markt), Ablauf am Tisch, die Schlange, der Abschied am Bahnhof Schwandorf, Zug, Menge, Kreideschrift.
Regel: Wer sich bewegt, bewegt die Beine; Gegenstaende haengen an den tatsaechlichen Haenden."""
import math
import numpy as np
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, ort, heimat, schwandorf as SW, stadtleben as SL

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
GLEIS = ((-368.7, -62.6), (-328.2, -94.5))                                  # Gleis 1 am Empfangsgebaeude (aus den Kartendaten)

class Abschied:
    TZ = 6.0
    def __init__(self, S, L):
        self.S = S; self.L = L; R = self.R = S.R; r = np.random.default_rng(44); g = Geo(); self.tmp = {}; P = np.asarray(SW.MARKT, float); e = (P[1] - P[0]) / np.hypot(*(P[1] - P[0])); self.ax = math.atan2(e[1], e[0])
        # ---------------------------------------------------------------- Meldestelle: Tisch quer zur Schlange, Schild auf zwei Pfosten, Schreiber, Unteroffizier
        tx, ty, tz = S.markt(0.115, 5.0); self.tisch = (tx, ty, tz); a = self.ax; M = I.tr(tx, ty, tz) @ I.rz(a)                               # lokal: +x = marktaufwaerts (dort steht die Schlange), der Schreiber sitzt bei -x
        t = Geo(); t.box((-0.42, -0.9, 0.74), (0.42, 0.9, 0.79), (0.46, 0.34, 0.20))
        for sx in (-0.36, 0.36):
            for sy in (-0.82, 0.82): t.box((sx - 0.03, sy - 0.03, 0.0), (sx + 0.03, sy + 0.03, 0.74), (0.36, 0.26, 0.16))
        t.box((-0.16, 0.30, 0.79), (0.16, 0.74, 0.86), (0.84, 0.82, 0.74)); t.box((-0.30, -0.70, 0.79), (-0.12, -0.52, 0.86), (0.10, 0.10, 0.14))                              # Aktenstapel, Tintenfass
        for sy in (-1.6, 1.6): I.limb(t, (-1.5, sy, 0.0), (-1.5, sy, 3.0), 0.06, 0.05, (0.30, 0.22, 0.14), 6)
        t.box((-1.53, -1.7, 2.25), (-1.47, 1.7, 2.95), (0.90, 0.88, 0.80)); I.add(g, t, M); W = lambda p: (M @ np.array((p[0], p[1], p[2], 1.0)))[:3]; D = lambda p: M[:3, :3] @ np.asarray(p, float)
        im = ort.blatt(1500, 300, [("Meldestelle für Freiwillige", 0.062, True, 0.0)], rahmen=False); ort.druck(g, im, W((-1.44, -1.6, 2.92)), D((0, 3.2, 0)), D((0, 0, -0.64)), D((1, 0, 0)), papier=(0.90, 0.88, 0.80), emi=0.0)
        I.add(g, LF.landser(None, rucksack=False, nah=True, art=7, bart="schnauz", turn=0.3), M @ I.tr(-1.0, 1.25, 0.0))
        # ---- Schlange: 30 Plaetze marktaufwaerts, davor zwei Zulaufpunkte; nach dem Tisch gehen sie zur Sammelreihe
        self.pfad = [W((-1.2, -6.5 - 1.0 * k, 0.0))[:2] for k in (2, 1, 0)] + [W((-0.4, -2.2, 0.0))[:2]] + [W((0.95 + 1.0 * k, 0.15 * math.sin(k * 1.7), 0.0))[:2] for k in range(30)] + [W((36.0, 3.0, 0.0))[:2], W((44.0, -2.0, 0.0))[:2]]
        self.NA = 4                                                                                                                         # Pfad[0..3] = Abgang, Pfad[4] = am Tisch
        gs = Geo(); self.reihe = []
        for k in range(12): p = W((-1.6 - 1.0 * (k % 6), -7.4 - 1.1 * (k // 6), 0.0)); I.put(gs, SL.buerger(int(r.integers(2))), p[0], p[1], float(S.h(p[0], p[1])), a + math.pi / 2 + r.uniform(-0.1, 0.1)); self.reihe.append(p[:2])
        p = W((-4.0, -5.2, 0.0)); I.put(gs, LF.landser(None, rucksack=False, nah=False), p[0], p[1], float(S.h(p[0], p[1])), a - math.pi / 2); I.add(g, gs, np.eye(4))
        self.melde_ort = (tx, ty, tz)
        # ---------------------------------------------------------------- Bahnhof: Bahnsteig, Zug, Menge
        g0, g1 = np.asarray(GLEIS[0]), np.asarray(GLEIS[1]); ge = (g1 - g0) / np.hypot(*(g1 - g0)); gn = np.array((-ge[1], ge[0])); self.ge = ge; self.gn = gn; self.gw = math.atan2(ge[1], ge[0]); mid = (g0 + g1) / 2
        self.bz = float(S.h(mid[0], mid[1])); bz = self.bz
        def Q(u, v, z): p = mid + ge * u + gn * v; return (float(p[0]), float(p[1]), bz + z)
        g.quads([[Q(-70, 2.0, 0.35), Q(70, 2.0, 0.35), Q(70, 11.5, 0.35), Q(-70, 11.5, 0.35)]], (0.62, 0.60, 0.56)); g.quads([[Q(-70, 2.0, 0.0), Q(70, 2.0, 0.0), Q(70, 2.0, 0.35), Q(-70, 2.0, 0.35)]], (0.50, 0.48, 0.45))              # Bahnsteig mit Kante
        zq = lambda u: float(S.h(*(mid + ge * u))) - bz; self.zq = zq
        def band(v0, v1, dz, col, u0=-160, u1=160, st=8.0):                                                                                    # Streifen laengs des Gleises, folgt dem Gelaende
            for u in np.arange(u0, u1, st): g.quads([[Q(u, v0, zq(u) + dz), Q(u + st, v0, zq(u + st) + dz), Q(u + st, v1, zq(u + st) + dz), Q(u, v1, zq(u) + dz)]], col)
        band(-13.0, 2.0, 0.04, (0.50, 0.47, 0.42)); band(11.5, 22.0, 0.05, (0.66, 0.62, 0.54), -72, 72)                                              # Schotterbett, Vorplatz zum Empfangsgebaeude
        for v0 in (0.0, -4.6, -9.2):
            for sv in (-0.72, 0.72): band(v0 + sv - 0.05, v0 + sv + 0.05, 0.20, (0.40, 0.38, 0.38))                                                # Schienen
            for u in np.arange(-158, 158, 1.3): g.quads([[Q(u, v0 - 1.25, zq(u) + 0.10), Q(u + 0.26, v0 - 1.25, zq(u) + 0.10), Q(u + 0.26, v0 + 1.25, zq(u) + 0.10), Q(u, v0 + 1.25, zq(u) + 0.10)]], (0.28, 0.20, 0.14))
        wg_ = LB.waggon("g")
        for (u, v0) in ((-58, -9.2), (-49, -9.2), (-40, -9.2), (22, -4.6), (31, -4.6), (72, -9.2)): x, y, z = Q(u, v0, zq(u) - 0.10); I.put(g, wg_, x, y, z, math.atan2(ge[1], ge[0]))   # abgestellte Gueterwagen
        x, y, z = Q(-66, -2.3, zq(-66)); I.limb(g, (x, y, z), (x, y, z + 6.5), 0.09, 0.07, (0.85, 0.85, 0.82), 6); g.box((x - 0.1, y - 0.1, z + 5.6), (x + 0.1, y + 1.5, z + 5.9), (0.80, 0.12, 0.10))                 # Fluegelsignal
        for u in (-48, -16, 16, 48): I.limb(g, Q(u, 11.0, 0.35), Q(u, 11.0, 3.6), 0.06, 0.05, (0.16, 0.20, 0.18), 6); g.box(tuple(np.array(Q(u, 11.0, 3.6)) - 0.16), tuple(np.array(Q(u, 11.0, 3.6)) + (0.16, 0.16, 0.30)), (0.95, 0.90, 0.70))
        self.Q = Q; self.m_fest = R.mesh(g)
        self.m_lok = R.mesh(LB.lok()); wp = LB.waggon("p")
        heimat.schrift(wp, "Weihnachten wieder daheim!", 0.34, (0.0, 1.45, 1.35), (-1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.93, 0.93, 0.90), 0.3, font="LiberationSerif-Italic.ttf")                                             # Kreide an der Wagenwand (Bahnsteigseite)
        self.m_wag = R.mesh(wp); self.NW = 9
        # Winkende: Zivil mit erhobenem Arm (zwei Armstellungen), dazu Soldaten in den Fenstern als Koepfe mit Muetze
        def winker(v, k):
            f = SL.buerger(v); z0 = 1.40; an = 0.5 + 0.5 * k; I.limb(f, (0.0, -0.225, z0), (0.10, -0.30 - 0.12 * k, z0 + 0.30), 0.05, 0.045, (0.86, 0.84, 0.78) if v == 2 else (0.25, 0.24, 0.26), 5); I.limb(f, (0.10, -0.30 - 0.12 * k, z0 + 0.30), (0.16, -0.26 + 0.20 * k, z0 + 0.60), 0.045, 0.04, (0.86, 0.84, 0.78) if v == 2 else (0.25, 0.24, 0.26), 5)
            f.sphere((0.17, -0.25 + 0.22 * k, z0 + 0.66), 0.045, LF.HAUT, 0.0, 5, 3)
            if v >= 2: f.box((0.15, -0.30 + 0.22 * k, z0 + 0.70), (0.19, -0.14 + 0.22 * k, z0 + 0.86), (0.95, 0.95, 0.93))                 # Taschentuch
            return f
        self.m_wink = [[R.mesh(winker(v, k)) for k in (0, 1)] for v in (0, 1, 2, 3)]; self.menge = []
        for i in range(420):
            u = float(np.clip(r.normal(0, 30), -66, 66)); v = 4.2 + 6.6 * r.random() ** 1.3; p = mid + ge * u + gn * v
            if not S.frei(float(p[0]), float(p[1]), 0.6): continue
            self.menge.append((float(p[0]), float(p[1]), int(r.choice([0, 1, 2, 2, 3])), r.uniform(0, 6.283), r.uniform(2.2, 3.4), r.uniform(0.92, 1.06), r.random() < 0.7, r.uniform(-0.25, 0.25)))
        kp = Geo(); kp.sphere((0, 0, 0), 0.11, LF.HAUT, 0.0, 6, 4); I.limb(kp, (0, 0, 0.04), (0, 0, 0.13), 0.118, 0.126, (0.50, 0.50, 0.45), 7); I.limb(kp, (0, 0.0, -0.05), (0.0, 0.42, 0.10), 0.05, 0.045, LF.FG, 5); kp.sphere((0.0, 0.46, 0.13), 0.045, LF.HAUT, 0.0, 5, 3); self.m_kopf = R.mesh(kp)
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.93, 0.93, 0.95), 0.0, 8, 6); self.m_dampf = R.mesh(d_); self.bahnhof_ort = Q(0.0, 5.0, 0.35)

    def _mesh(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M)

    # ---------------------------------------------------------------- Meldestelle
    def am_tisch(self, u):
        """Die Handlung am Tisch (Umlauf TZ = 6 s, passend zum Aufruecken): der Mann tritt heran (0–1,2), beugt sich vor und unterschreibt (1,4–4,0), richtet sich auf (4,0–4,8), geht ab (ab 5).
        Der Schreiber schiebt das Blatt hin, sieht zu, nickt. Gebaut in Tischkoordinaten (+x = zur Schlange)."""
        u = u % self.TZ; vor = sm(1.2, 1.9, u) * (1 - sm(3.9, 4.7, u)); schr = sm(1.8, 2.1, u) * (1 - sm(3.6, 3.9, u)); wig = 0.035 * math.sin(u * 17.0) * schr; lauf = 0.06 * math.sin(u * 6.0) * schr
        hand = (-0.50 + 0.0, -0.06 + lauf + 0.10 * (u - 2.8) * schr, 0.84 + 0.02 * abs(math.sin(u * 17.0)) * schr)                                   # Ziel der rechten Hand in SEINEN Koordinaten (er blickt nach -x des Tischs)
        f = I.figur(h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=(0.70, 0.54, 0.28), style="kurz", lean=0.34 * vor, nod=0.30 * vor, reach=(None, (0.44 + wig * 0.3, -0.10 + lauf, 0.86 - 0.14 * vor)) if vor > 0.05 else None); LF.gesicht(f, art=2, haar=(0.70, 0.54, 0.28))
        if vor > 0.3: hr = np.asarray(f.hands[1], float); I.limb(f, tuple(hr + (0.0, 0.0, 0.02)), tuple(hr + (0.05, 0.02, -0.12)), 0.012, 0.006, (0.10, 0.10, 0.12), 4)
        s = LF.landser(None, rucksack=False, nah=True, art=5, sit=True, seat=0.46, legs_fwd=0.36, nod=0.25 * vor + 0.12 * sm(4.0, 4.4, u) * (1 - sm(4.6, 5.0, u)), reach=((0.36, 0.16, 0.84), (0.34 + 0.06 * sm(0.6, 1.2, u) * (1 - sm(4.4, 5.0, u)), -0.12, 0.84)), lean=0.10)
        b = Geo(); b.box((-0.11, -0.15, 0.792), (0.11, 0.15, 0.798), (0.93, 0.92, 0.86)); return f, s, b
    def melde_bild(self, t, nah=True):
        R, S = self.R, self.S; tx, ty, tz = self.tisch; a = self.ax; M = I.tr(tx, ty, tz) @ I.rz(a); Pf = self.pfad; TZ = self.TZ; c = math.floor(t / TZ); p = t / TZ - c; u = t - c * TZ; L = self.L
        f, s, b = self.am_tisch(u); geht_ab = u >= 5.0; self._mesh("schreiber", s, M @ I.tr(-0.72, 0.0, 0.0)); self._mesh("blatt", b, M @ I.tr(0.14, -0.05, 0.0))
        if u >= 1.2 and not geht_ab: self._mesh("wenzl", f, M @ I.tr(0.78, 0.0, 0.0) @ I.rz(math.pi))
        for k in range(1, len(Pf)):                                                    # wer auf Platz k steht, geht in diesem Takt auf Platz k-1; der Mann am Tisch (k = NA + 1 -> NA) wird oben als Handlung gezeigt
            A, B = Pf[k], Pf[k - 1]; pid = c + k; v = int(LB._h(pid, 4.0) * 2); gr = 0.94 + 0.12 * LB._h(pid, 3.0); weit = k <= self.NA or k >= len(Pf) - 2
            if k == self.NA + 1:
                e = LB._trap(u, 1.2, 0.25); q = e; m = L.m_ge[v][int(q * L.NP) % L.NP] if 0.03 < e < 0.97 else L.m_st[v]
                if u < 1.2: R.draw(m, I.place(A[0] + (B[0] - A[0]) * e, A[1] + (B[1] - A[1]) * e, float(S.h(A[0], A[1])), math.atan2(B[1] - A[1], B[0] - A[0])) @ I.sc(gr, gr, gr))
                continue
            if k == self.NA:
                if not geht_ab: continue
                e = (u - 5.0) / (TZ - 5.0) * 0.18; d = math.hypot(B[0] - A[0], B[1] - A[1]); q = d * e / 1.5; R.draw(L.m_ge[v][int(q * L.NP) % L.NP], I.place(A[0] + (B[0] - A[0]) * e, A[1] + (B[1] - A[1]) * e, float(S.h(A[0], A[1])), math.atan2(B[1] - A[1], B[0] - A[0])) @ I.sc(gr, gr, gr)); continue
            e = p if weit else LB._trap(u, 1.3, 0.3); d = math.hypot(B[0] - A[0], B[1] - A[1]); N = max(1, int(round(d / 1.5))); geht = 0.0 < e < 1.0; q = N * e + (LB._h(pid, 5.0) if weit else 0.0)
            m = L.m_ge[v][int(q * L.NP) % L.NP] if geht and (weit or 0.04 < q < N - 0.04) else L.m_st[v]; x, y = A[0] + (B[0] - A[0]) * e, A[1] + (B[1] - A[1]) * e
            R.draw(m, I.place(x, y, float(S.h(x, y)), math.atan2(B[1] - A[1], B[0] - A[0]) if (geht or weit) else a + math.pi) @ I.sc(gr, gr, gr))

    # ---------------------------------------------------------------- Bahnhof
    def zug_weg(self, ab): return 0.0 if ab <= 0 else 0.5 * 0.3 * min(ab, 14.0) ** 2 + max(0.0, ab - 14.0) * 0.3 * 14.0                          # faehrt langsam an (0,3 m/s²), nach 14 s gleichmaessig
    def bahnhof_bild(self, t, ab=0.0):
        """ab = Sekunden seit der Abfahrt (<= 0: der Zug steht)."""
        R = self.R; w = self.zug_weg(ab); gw = self.gw; Q = self.Q
        x, y, z = Q(46.0 + w, 0.0, self.zq(46.0 + w) - 0.10); R.draw(self.m_lok, I.place(x, y, z, gw))
        for k in range(self.NW):
            uu = 46.0 - 16.0 - 11.2 * k + w; dz = self.zq(uu) - 0.10; x, y, z = Q(uu, 0.0, dz); R.draw(self.m_wag, I.place(x, y, z, gw))
            for j in range(4):                                                         # Soldaten lehnen aus den Fenstern und winken (Arm bewegt sich)
                ph = t * 2.6 + k * 1.3 + j * 2.1; x2, y2, z2 = Q(uu - 3.5 + j * 2.3, 1.36, 2.75 + dz); R.draw(self.m_kopf, I.place(x2, y2, z2, gw) @ I.rz(0.0) @ I.rx(0.25 * math.sin(ph)))
        for j in range(7): u = ((t * 0.30 + j / 7.0) % 1.0); x, y, z = Q(49.3 + w - (2.0 + 7.0 * min(1.0, max(ab, 0.0) / 10.0)) * u * 4.0, 0.0, self.zq(46.0 + w) + 4.4 + 9.0 * u); R.draw(self.m_dampf, I.place(x, y, z, 0.0, 0.7 + 3.4 * u), alpha=0.42 * (1 - u), lit=0.6, depth_write=False)
        for (x, y, v, ph, f, gr, winkt, dw) in self.menge:                              # die Menge schaut dem Zug nach und winkt
            k = int((t * f + ph) % 2.0 > 1.0) if winkt else 0; zx, zy, _ = Q(46.0 + w - 30.0, 0.0, 0.0); w0 = self.gw - math.pi / 2; wi = w0 + ((math.atan2(zy - y, zx - x) - w0 + math.pi) % (2 * math.pi) - math.pi) * min(1.0, max(ab, 0.0) / 6.0)
            R.draw(self.m_wink[v][k] if winkt else self.L.m_st[v], I.place(x, y, self.bz + 0.35, wi + dw) @ I.sc(gr, gr, gr))
