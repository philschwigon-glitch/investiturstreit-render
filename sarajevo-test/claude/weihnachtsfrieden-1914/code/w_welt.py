"""w_welt · Bauteile fuer w_kain (Kain und Abel) und x_schluss: die zeitlose Welt von Genesis 4 im Spielzeugstil des Films, die Haende-Buehne
(„durch deine Haende“), die Westfront-Karte des Schlusses und die Paulus-Tafel (gemeinsam, damit die Uebergabe w_kain -> x_schluss bildgleich ist).

ANNAHMEN (Sinnbild, kein belegter Ort; im Dateikopf von w_kain wiederholt):
 · Landschaft: offenes, trockenes Huegelland am Morgen (Steppe, ein Acker mit reifem Getreide, Weide mit Schafherde, Lehmhuette mit Flachdach und
   Tuervorhang, Pferch aus Feldsteinen, wenige Oelbaum-artige Baeume). Genesis 4 nennt nur: Abel Schafhirt, Kain Ackerbauer, beide bringen ein Opfer.
 · Opferstaetten: zwei Steinhaufen mit Feuer. Kains Opfer = Garbe vom Feld (liegt am Altar), Abels Opfer = nur das Feuer (kein Tier im Bild).
 · Rauch: Abels Rauch steigt gerade auf und bekommt warmes Licht von oben; Kains Rauch bleibt am Boden – Bildsprache, nicht Bibeltext
   (der Text sagt nur, dass Gott auf Abels Opfer sah und auf Kains nicht).
 · Gott wird nicht gezeigt: nur Licht von oben (weicher, warmer Strahl).
 · Kains Zorn: roter Schein und rote Randlinie an der Figur. „Die Suende lauert an der Tuer“: ein dunkler, roetlicher Schatten auf der Schwelle der
   Huette – kein Wesen, keine Augen. Kain geht zur Huette zurueck (Bildentscheid, damit Tuer und Schatten zusammen im Bild sind).
 · Kleidung: lange Leibroecke (Wolle/Leinen), barfuss-dunkle Schuhe, Koepfe ohne Gesicht, Haende als Kugeln (wie im ganzen Film).
 · Haende-Buehne: drei Paar Haende an einem dunklen Holztisch bei Kerzenlicht (links: wer den Schmerz reicht, Mitte: „deine Haende“, rechts: der
   Naechste); neutrale dunkle Aermel ohne Uniform. Der rote Faden ist ein Bildzeichen fuer den Schmerz."""
import math
import numpy as np
import drei, front, heimat, natur, innen as I, leben as LB, gemein as KG
from drei import Geo, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED

HUETTE = np.array((2.0, 9.0))                    # Mitte der Huette; Tuer in der Suedwand
TUER = np.array((2.0, 7.0, 0.0))                 # Schwelle (Mitte der Tueroeffnung, aussen)
ALTAR_K = np.array((4.6, 0.6)); ALTAR_A = np.array((-5.0, 0.6))
KAIN0 = np.array((5.35, -0.55)); ABEL0 = np.array((-5.85, -0.50))
KAIN1 = np.array((3.75, 5.15))                   # Kain vor der Huettentuer
HAUT = (0.78, 0.60, 0.45)
LEHM = np.array((0.66, 0.54, 0.39))

def _sm(x, a, b):
    u = np.clip((np.asarray(x, float) - a) / (b - a), 0.0, 1.0); return u * u * (3 - 2 * u)

class Welt:
    """Die zeitlose Welt (Genesis 4). Ursprung zwischen den Altaeren, x Ost, y Nord; Ebene z = 0 im Umkreis von 30 m."""
    def __init__(self, R):
        self.R = R; r = np.random.default_rng(1833); self._dyn = {}
        self._boden(r); self._bauten(r); self._pflanzen(r)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.22), 6.0, 10, 8); self.m_flamme = R.mesh(g)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.90, 0.60), 9.0, 10, 8); self.m_kern = R.mesh(g)
        self.m_rauch = R.dampf(0.86); self.m_strahl = R.dampf(1.0); self.m_schatten = R.dampf(0.5)
        self.h_schafe = LB.Herde(R, lambda v, kopf, gang, amp: LB.schaf(kopf, v == 1, gang, amp), 24, r, farben=2, tempo=0.5, schritt=0.5, T=(10.0, 22.0), streu=2.4)
        self.h_schafe.v = (r.random(24) < 0.15).astype(int); self.sO = np.stack([r.normal(0, 4.2, 24), r.normal(0, 3.0, 24)], 1)
        self.zy = I.zyklus(None, "walk", 1.74)

    # ------------------------------------------------------------------------------------------------ Bau
    def z(self, x, y):
        rr = np.hypot(np.asarray(x, float), np.asarray(y, float) - 4.0)
        return 3.2 * _sm(rr, 34.0, 140.0) * (0.55 + 0.45 * np.sin(np.asarray(x, float) / 37.0 + 1.3) * np.cos(np.asarray(y, float) / 41.0))
    def farbe(self, X, Y):
        n1 = front._rausch(X, Y, 9.0, 3); n2 = front._rausch(X + 300, Y - 70, 31.0, 5); n3 = front._rausch(X - 90, Y + 40, 2.3, 8)
        C = np.array((0.60, 0.52, 0.34))[None, None] * (0.90 + 0.10 * n1 + 0.06 * n3)[..., None]
        w = (_sm(-X, 3.0, 13.0) * (1 - _sm(Y, 30.0, 60.0)) * (1 - _sm(-Y, 30.0, 55.0)) * (0.65 + 0.35 * n2))[..., None]          # Weide im Westen: gruener
        C = C * (1 - w) + np.array((0.40, 0.45, 0.24)) * (0.92 + 0.12 * n1)[..., None] * w
        a = (_sm(X, 7.0, 9.0) * (1 - _sm(X, 40.0, 42.0)) * _sm(Y, -9.0, -7.0) * (1 - _sm(Y, 27.0, 29.0)))[..., None]                  # Acker: Erde zwischen den Reihen
        C = C * (1 - a) + np.array((0.42, 0.31, 0.19)) * (0.90 + 0.15 * n3)[..., None] * a
        for (p, q, b) in ((ALTAR_K, TUER[:2], 0.9), (ALTAR_A, TUER[:2], 0.9), (ALTAR_A, (-14.0, 4.0), 0.8)):                         # Trampelpfade
            p, q = np.asarray(p, float), np.asarray(q, float); d = q - p; L = float(np.hypot(*d)); u = np.clip(((X - p[0]) * d[0] + (Y - p[1]) * d[1]) / (L * L), 0, 1)
            e = np.hypot(X - p[0] - u * d[0], Y - p[1] - u * d[1]); k = ((1 - _sm(e, 0.2, b)) * 0.55)[..., None]; C = C * (1 - k) + np.array((0.68, 0.59, 0.43)) * k
        for p in (ALTAR_K, ALTAR_A, TUER[:2] + (0, -0.6)):                                                                          # zertretener Boden an Altaeren und Tuer
            k = ((1 - _sm(np.hypot(X - p[0], Y - p[1]), 0.8, 2.6)) * 0.5)[..., None]; C = C * (1 - k) + np.array((0.66, 0.57, 0.42)) * k
        return C
    def _netz(self, gx, gy, loch=None, dz=0.0):
        X, Y = np.meshgrid(gx, gy); Z = self.z(X, Y) + dz; C = self.farbe(X, Y); P = np.stack([X, Y, Z], -1)
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)
        if loch is not None: k = ~loch((X[:-1, :-1] + X[1:, 1:]) / 2, (Y[:-1, :-1] + Y[1:, 1:]) / 2); Q, CQ = Q[k], CQ[k]
        else: Q, CQ = Q.reshape(-1, 4, 3), CQ.reshape(-1, 4, 3)
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]])); return g
    def _boden(self, r):
        R = self.R
        self.m_nah = R.mesh(self._netz(np.arange(-60.0, 60.01, 0.75), np.arange(-45.0, 75.01, 0.75)))
        self.m_fern = R.mesh(self._netz(np.arange(-1600.0, 1600.1, 20.0), np.arange(-1600.0, 1600.1, 20.0), loch=lambda X, Y: (np.abs(X) + 10.0 < 60.0) & (Y - 10.0 > -45.0) & (Y + 10.0 < 75.0), dz=-0.05))
        g = Geo()
        heimat.kamm(g, (0.0, 0.0), 1500.0, 0.0, 360.0, lambda az: 55.0 + 38.0 * math.sin(math.radians(az) * 3.0 + 1.0) + 16.0 * math.sin(math.radians(az) * 7.0 + 0.3), (0.50, 0.43, 0.33), n=200, fuss=-10.0, col_oben=(0.60, 0.52, 0.40))
        heimat.kamm(g, (0.0, 0.0), 2600.0, 0.0, 360.0, lambda az: 120.0 + 60.0 * math.sin(math.radians(az) * 2.0 + 2.2) + 25.0 * math.sin(math.radians(az) * 5.0), (0.54, 0.50, 0.46), n=200, fuss=-10.0, col_oben=(0.64, 0.60, 0.55))
        self.m_kamm = R.mesh(g)

    def _bauten(self, r):
        R = self.R; g = Geo(); hx, hy = HUETTE; w2, d2, H, D = 2.5, 2.0, 2.45, 0.34; tb = 0.55; th = 1.85; ys = hy - d2
        mk = lambda: tuple(LEHM * r.uniform(0.93, 1.05))
        def wand(x0, y0, x1, y1, z0, z1): I.rbox(g, (x0, y0, z0), (x1, y1, z1), mk(), 0.05)
        wand(hx - w2, ys, hx - tb, ys + D, 0.0, H); wand(hx + tb, ys, hx + w2, ys + D, 0.0, H); wand(hx - tb, ys, hx + tb, ys + D, th, H)          # Suedwand mit Tuer
        wand(hx - w2, hy + d2 - D, hx + w2, hy + d2, 0.0, H); wand(hx - w2, ys, hx - w2 + D, hy + d2, 0.0, H); wand(hx + w2 - D, ys, hx + w2, hy + d2, 0.0, H)
        I.rbox(g, (hx - w2 - 0.12, ys - 0.12, H), (hx + w2 + 0.12, hy + d2 + 0.12, H + 0.16), tuple(LEHM * 0.86), 0.05)                              # Flachdach
        I.rbox(g, (hx - w2 - 0.12, ys - 0.12, H + 0.16), (hx + w2 + 0.12, ys + 0.10, H + 0.38), tuple(LEHM * 0.95), 0.04)                         # Bruestung
        for k in range(7): x = hx - w2 + 0.35 + k * (2 * w2 - 0.7) / 6; I.limb(g, (x, ys + 0.3, H - 0.10), (x, ys - 0.42, H - 0.06), 0.065, 0.06, (0.30, 0.21, 0.13), 7)  # Balkenkoepfe
        g.box((hx - tb - 0.05, ys - 0.30, -0.02), (hx + tb + 0.05, ys + 0.02, 0.06), (0.56, 0.52, 0.46))                                         # Schwellstein
        g.box((hx - w2 + D, ys + D, 0.01), (hx + w2 - D, hy + d2 - D, 0.02), (0.20, 0.16, 0.12))                                                  # Boden innen
        g.quads([[(hx - 1.2, ys + 1.15, 0.02), (hx + 1.2, ys + 1.15, 0.02), (hx + 1.2, ys + 1.15, 2.3), (hx - 1.2, ys + 1.15, 2.3)]], (0.035, 0.028, 0.022))   # Dunkel im Inneren
        for k in range(6):                                                                                                                     # Tuervorhang (halb zurueckgeschlagen, wie die Zeltbahn am Unterstand)
            x0_ = hx - tb + 0.075 * k; c = np.array((0.46, 0.40, 0.30)) * (0.86 + 0.14 * (k % 2)); du = 0.03 * (1 if k % 2 else -1)
            for flip in (0, 1):
                q = [(x0_, ys + D * 0.5 + du, th), (x0_ + 0.075, ys + D * 0.5 - du, th), (x0_ + 0.075 + 0.02 * k, ys + D * 0.5 - du, 0.06), (x0_ + 0.02 * k, ys + D * 0.5 + du, 0.06)]
                g.quads([q if not flip else q[::-1]], tuple(c))
        for (x, y, s) in ((hx + 2.9, ys + 0.4, 1.0), (hx + 3.3, ys + 0.1, 0.8), (hx - 3.0, ys + 0.3, 0.9)): I.put(g, I.krug(0.42 * s, (0.62, 0.42, 0.28)), x, y, 0.0, r.uniform(0, 6))
        # Pferch aus Feldsteinen im Westen
        for k in range(70):
            w = 2 * math.pi * k / 70
            if 0.55 < (w % (2 * math.pi)) < 1.05: continue
            x, y = -15.0 + 6.5 * math.cos(w), 6.0 + 5.0 * math.sin(w)
            for lg in range(2): s = r.uniform(0.22, 0.34); I.rbox(g, (x - s, y - s * 0.7, lg * 0.30), (x + s, y + s * 0.7, lg * 0.30 + 0.32), tuple(np.array((0.60, 0.56, 0.48)) * r.uniform(0.85, 1.08)), 0.07)
        # die zwei Opferstaetten (Steinhaufen), oben flach
        self.feuer = {}
        for key, A in (("k", ALTAR_K), ("a", ALTAR_A)):
            for k in range(16):
                a = r.uniform(0, 6.28); d = r.uniform(0.0, 0.62); s = r.uniform(0.20, 0.32); x, y = A[0] + d * math.cos(a), A[1] + d * math.sin(a); z = 0.42 * (1 - d / 0.75) * r.uniform(0.6, 1.0)
                I.rbox(g, (x - s, y - s * 0.8, z - 0.05), (x + s, y + s * 0.8, z + 0.32), tuple(np.array((0.63, 0.59, 0.51)) * r.uniform(0.82, 1.06)), 0.08)
            I.rbox(g, (A[0] - 0.55, A[1] - 0.45, 0.62), (A[0] + 0.55, A[1] + 0.45, 0.76), (0.58, 0.54, 0.47), 0.05)
            for k in range(5): a = 2 * math.pi * k / 5 + 0.3; I.limb(g, (A[0] + 0.30 * math.cos(a), A[1] + 0.30 * math.sin(a), 0.78), (A[0] - 0.05 * math.cos(a), A[1] - 0.05 * math.sin(a), 0.92), 0.04, 0.035, (0.20, 0.13, 0.08), 6)
            self.feuer[key] = np.array((A[0], A[1], 0.86))
        gb = Geo(); I.limb(gb, (0, 0, 0), (0.85, 0, 0), 0.13, 0.17, (0.80, 0.66, 0.32), 10); I.limb(gb, (0.40, 0, -0.02), (0.44, 0, 0.02), 0.15, 0.15, (0.55, 0.42, 0.20), 10)   # Garbe am Kains Altar
        I.add(g, gb, I.tr(ALTAR_K[0] + 0.30, ALTAR_K[1] - 0.78, 0.15) @ I.rz(0.35))
        self.m_bau = R.mesh(g)
        self.tuer_dunkel = np.array((hx, ys + 0.6, 1.0))

    def _pflanzen(self, r):
        R = self.R; g = Geo(); gold = np.array((0.80, 0.66, 0.31))
        for k in range(36):                                                                                                                   # Kains Acker: reifes Getreide in Reihen (stehende Halmbuendel)
            x = 8.6 + 0.88 * k; c = gold * r.uniform(0.90, 1.05)
            for y in np.arange(-7.0, 27.2, 0.34):
                h = r.uniform(0.55, 0.78); b = Geo(); b.sphere((0, 0, 0), 1.0, tuple(c * r.uniform(0.86, 1.12)), 0.0, 7, 5); I.add(g, b, I.tr(x + r.uniform(-0.10, 0.10), y + r.uniform(-0.06, 0.06), h * 0.5) @ I.sc(r.uniform(0.17, 0.23), 0.2, h * 0.52))
        OEL = ((0.38, 0.42, 0.27), (0.33, 0.38, 0.25), (0.42, 0.44, 0.30))
        for (x, y, h) in ((-22.0, 22.0, 3.6), (-30.0, 14.0, 4.2), (14.0, 34.0, 3.8), (-9.0, 31.0, 3.3), (26.0, -18.0, 4.0), (-36.0, -12.0, 3.7), (40.0, 40.0, 4.4), (-48.0, 38.0, 4.0), (11.0, 16.5, 3.0)):
            natur.baum(r, h=h * 0.55, kr=h * 0.42, farben=OEL, fein=1, form="breit", stamm=(0.33, 0.27, 0.20), x=x, y=y, z=float(self.z(x, y)), g=g)
        for k in range(40):
            a = r.uniform(0, 6.28); d = r.uniform(24.0, 70.0); x, y = d * math.cos(a), 6.0 + d * math.sin(a)
            if 7.0 < x < 42.0 and -9.0 < y < 29.0: continue
            natur.busch(r, r.uniform(0.35, 0.8), farben=OEL, fein=0, g=g, x=x, y=y, z=float(self.z(x, y)))
        self.m_pfl = R.mesh(g)

    # ------------------------------------------------------------------------------------------------ Figuren
    def bruder(self, wer, t, gehen=None, **kw):
        if wer == "k": a = dict(h=1.78, coat=(0.44, 0.38, 0.26), legs=(0.30, 0.25, 0.17), hair=(0.16, 0.11, 0.08), style="kurz")
        else: a = dict(h=1.72, coat=(0.76, 0.72, 0.62), legs=(0.46, 0.42, 0.36), hair=(0.22, 0.15, 0.10), style="kurz")
        a.update(skirt=1, skin=HAUT, shoes=(0.30, 0.22, 0.15), collar=False); a.update(kw)
        if gehen is not None: a["walk"] = gehen / self.zy
        return I.figur(**a)
    def _mesh(self, name, geo):
        R = self.R; alt = self._dyn.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self._dyn[name] = m; return m

    def kain_stand(self, ta):
        """(x, y, Winkel, Weg) – Kain steht am Altar, geht 1849,0–1854,4 zur Huette (echter Gang, Weg bestimmt die Schrittfolge)."""
        A, B = KAIN0, KAIN1; L = float(np.hypot(*(B - A))); T0, T1 = 1849.0, 1854.4
        if ta <= T0: return A[0], A[1], math.atan2(ALTAR_K[1] - A[1], ALTAR_K[0] - A[0]), None
        u = LB._trap(ta - T0, T1 - T0, 0.6); w = math.atan2(B[1] - A[1], B[0] - A[0]); p = A + (B - A) * u
        if ta >= T1: return B[0], B[1], math.atan2(TUER[1] - B[1], TUER[0] - B[0]) * 0.0 + w, None
        return p[0], p[1], w, u * L

    def figuren(self, ta):
        g = Geo(); x, y, w, weg = self.kain_stand(ta)
        zorn = ramp(ta, 1842.6, 1844.4)
        if weg is None and ta < 1849.0:                                                       # am Altar: sieht aufs Feuer; ab 1846 dreht sich der Kopf zum Bruder
            fk = self.bruder("k", ta, nod=0.18 + 0.10 * zorn + 0.02 * math.sin(0.6 * ta), lean=0.03 + 0.03 * zorn, turn=-0.75 * ramp(ta, 1845.8, 1847.6), arms=((0.12 + 0.2 * zorn, 0.35 + 0.6 * zorn), (0.12 + 0.2 * zorn, 0.35 + 0.6 * zorn)))
            wk = w
        elif weg is not None: fk = self.bruder("k", ta, gehen=weg, nod=0.22); wk = w
        else:                                                                                  # vor der Tuer: steht, sieht zur Schwelle hinab
            ein = ramp(ta, 1854.4, 1855.6); wk = w + (math.atan2(TUER[1] - y, TUER[0] - x) - w) * ein
            fk = self.bruder("k", ta, nod=0.30 + 0.05 * math.sin(0.4 * ta), lean=0.04, arms=((0.10, 0.4), (0.10, 0.4)))
        Mk = I.place(x, y, 0.0, wk); I.add(g, fk, Mk); self.kopf_k = (Mk @ np.array((*np.asarray(fk.Hd, float)[:3, 3], 1.0)))[:3]; self.brust_k = (Mk @ np.array((0.0, 0.0, 1.25, 1.0)))[:3]
        gk = Geo(); I.add(gk, fk, Mk); self.geo_k = gk
        wa = math.atan2(ALTAR_A[1] - ABEL0[1], ALTAR_A[0] - ABEL0[0]) + 0.25 * ramp(ta, 1848.0, 1852.0)
        fa = self.bruder("a", ta, nod=0.14 + 0.03 * math.sin(0.5 * ta + 1.0), lean=0.02, turn=0.10 * math.sin(0.23 * ta), reach=(None, (0.18, -0.30, 1.02)))
        Ma = I.place(ABEL0[0], ABEL0[1], 0.0, wa); ga = Geo(); I.add(ga, fa, Ma)
        hr = Ma @ np.array((*fa.hands[1], 1.0)); I.limb(ga, (hr[0], hr[1], 0.0), (hr[0] + 0.02, hr[1], 1.92), 0.024, 0.02, (0.40, 0.29, 0.17), 6)           # Hirtenstab
        self.kopf_a = (Ma @ np.array((*np.asarray(fa.Hd, float)[:3, 3], 1.0)))[:3]; self.brust_a = (Ma @ np.array((0.0, 0.0, 1.22, 1.0)))[:3]
        return gk, ga

    # ------------------------------------------------------------------------------------------------ Bild
    def licht(self):
        KG.licht(self.R, sonne=(128.0, 21.0)); e = self.R.env
        e["fogCol"] = (0.88, 0.80, 0.70); e["skyCol"] = tuple(c * 1.25 for c in e["skyCol"]); e["gndCol"] = tuple(c * 1.3 for c in e["gndCol"]); self.R.lights = []
    def schatten(self, dyn):
        self.R.sonne([self.m_bau, self.m_pfl] + list(dyn), center=(0.0, 4.0, 0.0), radius=46.0, soft=0.10)

    def rauch(self, ta, gunst, tief):
        """Abels Rauch (gunst: steigt gerade, wird warm) und Kains Rauch (tief: bleibt am Boden, kriecht nach Suedosten)."""
        R = self.R
        for key, k in (("a", gunst), ("k", tief)):
            f = self.feuer[key]
            n = 26
            for j in range(n):
                u = (ta * 0.11 + j / n + (0.31 if key == "k" else 0.0)) % 1.0; ph = j * 2.3
                if key == "a":
                    dx = (0.9 * u * u + 0.25 * math.sin(ph + 3 * u)) * (1 - k); z = f[2] + 0.2 + (5.0 + 9.0 * k) * u; s = 0.22 + (0.9 - 0.25 * k) * u
                    tint = (1.0, 0.86, 0.58, 0.85 * k); al = (0.26 + 0.10 * k) * min(1.0, u * 7) * (1 - u) ** 1.2; em = 1.0 + 0.6 * k
                    R.draw(self.m_rauch, I.place(f[0] + dx, f[1] + 0.3 * u * (1 - k), z, 0.0) @ I.sc(s, s, s * (1.0 + 0.5 * k)), alpha=al, lit=1.0 - 0.6 * k, emis=em, tint=tint, depth_write=False)
                else:
                    hoch = (5.0 * (1 - k) + 0.9 * k) * u ** (1.0 if k < 0.5 else 0.55); dr = (0.9 * (1 - k) + 5.5 * k) * u
                    x = f[0] + dr * 0.82 + 0.3 * math.sin(ph + 2 * u); y = f[1] - dr * 0.55 + 0.3 * math.cos(ph); z = f[2] + 0.15 + hoch; s = 0.22 + (0.9 + 0.7 * k) * u
                    al = (0.20 + 0.06 * k) * min(1.0, u * 7) * (1 - u) ** 1.2; c = 0.20 * k
                    R.draw(self.m_rauch, I.place(x, y, z, 0.0) @ I.sc(s, s, s * (1.0 - 0.45 * k)), alpha=al, lit=1.0, tint=(0.36, 0.33, 0.31, c), depth_write=False)
    def flammen(self, ta):
        R = self.R
        for key in ("a", "k"):
            f = self.feuer[key]
            for j in range(5):
                a = 2 * math.pi * j / 5 + 0.7; fl = 1.0 + 0.10 * math.sin(ta * 2.1 + j * 1.7) + 0.05 * math.sin(ta * 3.3 + j)
                R.draw(self.m_flamme, I.place(f[0] + 0.12 * math.cos(a), f[1] + 0.12 * math.sin(a), f[2] + 0.10 * fl, 0.0) @ I.sc(0.09, 0.09, 0.22 * fl), lit=0.0, emis=1.0)
            R.draw(self.m_kern, I.place(f[0], f[1], f[2] + 0.12, 0.0) @ I.sc(0.08, 0.08, 0.16), lit=0.0, emis=1.0)
            R.schein((f[0], f[1], f[2] + 0.25), 0.9, (1.0, 0.62, 0.30), 0.22)
    def strahl(self, p, a, r=1.3, h=40.0, col=(1.0, 0.86, 0.56), z0=0.0, hof=0.22, staerke=1.0):
        """Weicher, warmer Lichtstrahl von oben auf den Punkt p (Gott wird nicht gezeigt: nur Licht). z0 = Unterkante ueber p."""
        if a <= 0.004: return
        R = self.R
        for k, (rr, al) in enumerate(((r * 2.4, 0.030), (r * 1.6, 0.045), (r, 0.06), (r * 0.6, 0.07))):
            R.draw(self.m_strahl, I.place(p[0], p[1], p[2] + z0 + h * 0.5, 0.0) @ I.sc(rr, rr, h * 0.5), alpha=min(0.9, al * a * staerke), lit=0.0, emis=1.0, tint=(*col, 1.0), depth_write=False)
        R.schein((p[0], p[1], p[2] + z0 + 0.4), 1.4 * r, col, hof * a)
    def suende(self, ta, a):
        """Die Suende vor der Tuer: ein dunkler, kuehler, weicher Schatten, der niedrig und geduckt ueber der Schwelle liegt (ein Buckel, kein Fleck, keine
        Fluessigkeit, kein Wesen); atmet langsam. Hoechstens ein ganz schwacher dunkelroter Saum am Rand."""
        if a <= 0.004: return
        R = self.R; T = TUER; at = 1.0 + 0.05 * math.sin(ta * 0.9); vor = 0.06 * math.sin(ta * 0.37)
        # (Breite, Tiefe, Hoehe, Versatz vor der Tuer, Hoehe der Mitte, Deckkraft, Farbe)
        for (sx, sy, sz, dy, z, al, c) in ((1.18, 0.62, 0.40, -0.48, 0.10, 0.07, (0.16, 0.04, 0.04)),                        # schwacher Saum
                                           (1.05, 0.55, 0.36, -0.48, 0.10, 0.72, (0.030, 0.032, 0.044)),                     # der geduckte Leib
                                           (0.70, 0.40, 0.34, -0.40, 0.14, 0.80, (0.018, 0.020, 0.028)),                     # dichter Kern, hoeher (Ruecken)
                                           (0.36, 0.30, 0.22, -0.95, 0.08, 0.65, (0.026, 0.028, 0.040))):                     # vorgeschoben, flacher (wie ein geduckter Kopf)
            R.draw(self.m_schatten, I.place(T[0] + 0.05, T[1] + dy + vor, z, 0.0) @ I.sc(sx * at, sy * at, sz * (0.97 + 0.06 * (at - 1.0) * 10)), alpha=al * a, lit=0.0, tint=(*c, 1.0), depth_write=False)

    def bild(self, cam, ta, gunst=0.0, tief=0.0, zorn=0.0, gott_a=0.0, gott_k=0.0, suende=0.0):
        R = self.R; self.licht(); gk, ga = self.figuren(ta); mk = self._mesh("kain", gk); ma = self._mesh("abel", ga); self.schatten((mk, ma))
        L = []
        for key in ("a", "k"): f = self.feuer[key]; L.append(((f[0], f[1], f[2] + 0.5), 3.2, (0.55, 0.32, 0.14)))
        if gott_k > 0.004: k_ = self.kopf_k; L.append(((k_[0], k_[1] - 0.3, k_[2] + 1.6), 3.4, tuple(c * gott_k for c in (1.25, 1.02, 0.66))))
        R.lights = L
        R.shadow(None); R.begin(cam, fog=0.9 / 1900.0); KG.himmel(R, cam)
        R.draw(self.m_kamm, lit=0.55); R.draw(self.m_fern); R.draw(self.m_nah); R.draw(self.m_bau); R.draw(self.m_pfl)
        R.draw(ma); R.draw(mk)                                                                    # Kain behaelt seine Farben; der Zorn ist nur ein weicher roter Hof
        self.h_schafe.zeichne(ta, lambda i, tt: (-14.5 + self.sO[i, 0] + 0.6 * math.sin(tt * 0.013 + i), 5.0 + self.sO[i, 1]), z=0.0)
        self.flammen(ta); self.rauch(ta, gunst, tief)
        if zorn > 0.004: R.schein(self.brust_k, 1.25, (1.0, 0.20, 0.14), 0.10 * zorn)
        self.strahl(self.feuer["a"], gunst, 1.1, 46.0); self.strahl(self.kopf_k, gott_k, 0.80, 40.0, (1.0, 0.86, 0.58), z0=0.45, hof=0.0, staerke=3.0)
        self.suende(ta, suende)


class Haende:
    """Drei Paar Haende an einem dunklen Holztisch bei Kerzenlicht; ein roter Faden (der Schmerz) kommt von links in die mittleren Haende."""
    X = (-0.78, 0.0, 0.78)
    def __init__(self, R):
        self.R = R; r = np.random.default_rng(1907); g = Geo(); H = 0.74; self.H = H
        for k in range(14): y0 = -0.45 + 0.085 * k; g.box((-1.6, y0, H - 0.04), (1.6, y0 + 0.083, H), tuple(np.array((0.26, 0.18, 0.11)) * r.uniform(0.78, 1.05)))
        g.box((-1.6, -0.47, 0.0), (1.6, 0.75, H - 0.04), (0.14, 0.10, 0.07))
        g.box((-8, 3.2, -0.1), (8, 3.4, 3.5), (0.06, 0.05, 0.045)); g.box((-6, -6, -0.02), (6, 6, 0.0), (0.07, 0.06, 0.05))
        kx, ky = 1.28, 0.42; g.revolve([(0.05, 0.0), (0.05, 0.02), (0.022, 0.03), (0.022, 0.16)], 14, (0.88, 0.84, 0.72), 0.2, (kx, ky, H)); self.kerze = (kx, ky, H + 0.20)
        self.m_tisch = R.mesh(g)
        g = Geo(); g.sphere(self.kerze, 0.017, (1.0, 0.78, 0.42), 9.0, 8, 6); g.sphere((kx, ky, H + 0.224), 0.010, (1.0, 0.9, 0.6), 12.0, 8, 6); self.m_flamme = R.mesh(g)
        AER = ((0.24, 0.23, 0.25), (0.30, 0.24, 0.18), (0.22, 0.24, 0.28))
        g = Geo(); self.hand = {}
        for i, x in enumerate(self.X):
            c = AER[i]; hs = []
            for sd in (-1, 1):
                hx = x + sd * (0.075 if i == 1 else 0.10); hy = -0.02 + (0.03 if i != 1 else 0.0); hz = H + 0.050
                g.sphere((hx, hy, hz), 0.052, I.SKIN, 0.0, 16, 12); hs.append(np.array((hx, hy, hz)))
            self.hand[i] = hs
        self.m_arme = R.mesh(g); self.m_glut = R.dampf(1.0); self._dyn = {}
        self.mitte = (self.hand[1][0] + self.hand[1][1]) / 2 + (0, 0, 0.02)
    def _mesh(self, name, geo):
        R = self.R; alt = self._dyn.get(name)
        if alt is not None:
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        if geo is None: self._dyn.pop(name, None); return None
        m = R.mesh(geo); self._dyn[name] = m; return m
    def faden(self, u, k_farbe, nr=0, w=1.0):
        """Roter Faden: von links (ausserhalb) ueber die linken Haende bis in die mittleren; u = Anteil, wie weit er schon reicht; k_farbe 0 rot .. 1 bernstein."""
        a = np.array((-1.9, 0.10, self.H + 0.12)); b = (self.hand[0][0] + self.hand[0][1]) / 2 + (0, 0, 0.055); c = self.mitte + (0, 0.0, 0.035)
        P = np.array([(1 - s) ** 2 * a + 2 * s * (1 - s) * (a * 0.3 + b * 0.7 + (0, 0, 0.10)) + s * s * b for s in np.linspace(0, 1, 18)] + [(1 - s) * b + s * c + (0, 0, 0.06 * math.sin(math.pi * s)) for s in np.linspace(0, 1, 14)[1:]])
        P = P + np.array((0.0, -0.012 * nr, 0.006 * nr))
        L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); n = int(np.searchsorted(L, u * L[-1])) + 1
        if n < 2: return None, P[0]
        Q = P[:n].copy(); Q[-1] = P[n - 2] + (P[n - 1] - P[n - 2]) * float(np.clip((u * L[-1] - L[n - 2]) / max(L[n - 1] - L[n - 2], 1e-6), 0, 1)) if n < len(P) else P[-1]
        col = np.array((0.80, 0.06, 0.05)) * (1 - k_farbe) + np.array((1.0, 0.62, 0.16)) * k_farbe; g = Geo()
        for p, q in zip(Q[:-1], Q[1:]): I.limb(g, p, q, 0.0075 * w, 0.0075 * w, tuple(col), 7, emi=0.35 + 0.4 * k_farbe)
        return g, Q[-1]
    def bild(self, cam, ta, faeden, geist=0.0, glut=0.0, glut_col=(1.0, 0.66, 0.22)):
        """faeden: Liste (u, k_farbe); geist: angedeuteter Weg zu den rechten Haenden (gestrichelt, verblasst); glut: Schein um die mittleren Haende."""
        R = self.R; fl = 1.0 + 0.018 * math.sin(ta * 2.3) + 0.010 * math.sin(ta * 5.1 + 1.0)
        R.env = dict(sunDir=(0.3, -0.4, 0.86), sunCol=(0.10, 0.09, 0.09), skyCol=(0.17, 0.15, 0.14), gndCol=(0.08, 0.065, 0.05), fogCol=(0.04, 0.035, 0.03), zenith=(0.03, 0.03, 0.035), stars=0.0)
        R.lights = [(self.kerze, 3.6, tuple(c * 2.8 * fl for c in (1.0, 0.62, 0.30))), ((0.0, -0.9, self.H + 1.3), 3.2, (0.62, 0.46, 0.32)), ((0.0, 2.0, self.H + 1.6), 4.0, (0.22, 0.17, 0.13))]
        ms = []
        for i, (u, kf) in enumerate(faeden):
            g, _ = self.faden(u, kf, i); ms.append(self._mesh(f"f{i}", g))
        for i in range(len(faeden), 3): self._mesh(f"f{i}", None)
        R.shadow(self.kerze, [self.m_arme, self.m_tisch], dir=(-0.8, -0.3, -0.5), fov=150.0, soft=0.02, far=6.0)
        R.begin(cam, innen=1.0, fog=0.0)
        R.draw(self.m_tisch); R.draw(self.m_arme); R.draw(self.m_flamme)
        for m in ms:
            if m is not None: R.draw(m)
        R.schein(self.kerze, 0.14, (1.0, 0.70, 0.35), 0.35)
        if geist > 0.004:
            a = self.mitte + (0, 0, 0.05); b = (self.hand[2][0] + self.hand[2][1]) / 2 + (0, 0, 0.06)
            if not hasattr(self, "m_tropfen"): q = Geo(); q.sphere((0, 0, 0), 1.0, (0.85, 0.10, 0.08), 0.6, 8, 6); self.m_tropfen = R.mesh(q)
            for s in np.linspace(0.12, 0.88, 8): p = a + (b - a) * s + (0, 0, 0.05 * math.sin(math.pi * s)); R.draw(self.m_tropfen, I.place(*p, 0.0, 0.006), alpha=geist * 0.55, lit=0.0, emis=1.0, depth_write=False)
        if glut > 0.004:
            m = self.mitte; R.draw(self.m_glut, I.place(m[0], m[1], m[2] + 0.02, 0.0) @ I.sc(0.17, 0.13, 0.07), alpha=0.20 * glut, lit=0.0, tint=(*glut_col, 1.0), depth_write=False)
            R.schein((m[0], m[1], m[2] + 0.03), 0.17, glut_col, 0.26 * glut)


# ---------------------------------------------------------------------------------------------------- Westfront-Karte und Paulus-Tafel (Uebergabe w_kain -> x_schluss)
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]           # wie r_hand (grob)
_KARTE = {}
def westkarte():
    """Westfront-Karte wie r_hand (Schlussbild „wf“): (Bild, px)."""
    if "wf" not in _KARTE: K = KG.Karte1914; _KARTE["wf"] = K().bild(5.3, 49.3, 11.6, {K.D: (KG.FELDGRAU_T, 0.75)}, fluesse=("Rhein", "Rhine"))
    return _KARTE["wf"]
def karte_grund(o, a=1.0):
    """Die Karte mit der roten Front (ruhig)."""
    im, px = westkarte(); im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    P = KG.glatt([px(*p) for p in WESTFRONT], 2); KG.strich(o, P, 1.0, KG.ROT_T, 4.5, a); return px, P

def karte_rgb(R):
    """Die ruhige Westfront-Karte als fertiges Bild (einmal gerechnet; Nachbearbeitung wie r_hand.s_karte). Darueber legt man Overlays mit mit_overlay."""
    if "rgb" not in _KARTE:
        cam = drei.Cam((0, 0, 0), 100.0, 0.0, 60.0, 38.0); R.shadow(None); R.lights = []; R.begin(cam); o = Overlay(cam); karte_grund(o, 1.0)
        _KARTE["rgb"] = R.end(o.im, bloom=0.42, thr=1.0, vig=0.32, fade=1.0)
    return _KARTE["rgb"]
def mit_overlay(b, o):
    """RGB-Feld (float oder uint8) + Overlay (RGBA) -> uint8."""
    b = np.asarray(b, np.float32)
    if not o.used: return np.clip(b + 0.5, 0, 255).astype(np.uint8)
    ov = np.asarray(o.im).astype(np.float32); al = ov[..., 3:4] / 255.0
    return np.clip(b * (1 - al) + ov[..., :3] * al + 0.5, 0, 255).astype(np.uint8)

def paulus(o, ta, a):
    """„Do not be overcome by evil, but overcome evil with good.“ (Roemer 12,21) – Worte des Sprechers im Takt (1924,37 / 1926,62)."""
    import r_hand
    if a <= 0.004: return
    z = [r_hand.worte("“DO NOT BE OVERCOME BY EVIL,", 1924.37, 1926.3), r_hand.worte("BUT OVERCOME EVIL WITH GOOD.”", 1926.62, 1928.45)]
    r_hand.zbox(o, ta, z, 540.0, 46, a, col=AMBER, kopf="PAUL · ROMANS 12:21")
