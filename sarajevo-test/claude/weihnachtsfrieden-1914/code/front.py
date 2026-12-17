"""Das Hauptmodell: der Frontabschnitt Messines – St. Yvon – Ploegsteert im Dezember 1914 (echtes Gelaende, data/gelaende-front.npz).
Einheiten: Meter um (50,7560 N; 2,8950 O), x Ost, y Nord, z = Hoehe ueber Meer.

Belegt: Gelaende (heutige Oberflaeche), Lage der Orte. ANGENOMMEN (quellen/annahmen.md): genauer Verlauf beider Stellungen, Lage und
Aussehen des Unterstands, Aussehen der Ruinen. Der Unterstand liegt als aufgeschnittenes Erdmodell im Gelaende (Schnittgrube davor).
ANGENOMMEN auch die Kleinigkeiten im Unterstand (_zier): Tannenbaeumchen mit Kerzen (Baeumchen kamen Weihnachten 1914 mit der Feldpost bis in die Graeben – fuer DIESEN
Unterstand nicht belegt), Mantel und Helm mit Ueberzug am Nagel, Kochgeschirr mit dampfendem Rest, Feldpostkarten an der Wand, Zeltbahn als Tuervorhang,
zwei Posten auf dem Auftritt, eine Ratte auf dem Laufrost (Ratten in den Graeben sind allgemein belegt)."""
import math, os
import numpy as np
import drei
from drei import Geo
import innen as I

LAT0, LON0 = 50.7560, 2.8950
MX, MY = 111320.0 * math.cos(math.radians(LAT0)), 110900.0
def xy(lat, lon): return ((lon - LON0) * MX, (lat - LAT0) * MY)

MESSINES = xy(50.7655, 2.8980); WIJTSCHATE = xy(50.7855, 2.8815); ST_YVON = xy(50.7436, 2.9045); PLOEGSTEERT_WALD = xy(50.7330, 2.8930)
UNTERSTAND = (-780.0, 1000.0)                     # im vordersten deutschen Graben westlich von Messines (Annahme)
# deutsche vorderste Linie von Nord nach Sued (Annahme nach allgemeiner Lage Ende 1914: westlich von Wijtschate und Messines, oestlich von St. Yvon)
_D = [xy(50.8300, 2.9050), xy(50.8100, 2.8930), xy(50.7960, 2.8700), xy(50.7860, 2.8660), xy(50.7760, 2.8770)] + [(UNTERSTAND[0], UNTERSTAND[1] + d) for d in (220.0, 90.0, -90.0, -220.0)] + \
     [xy(50.7560, 2.8890), xy(50.7480, 2.8990), xy(50.7436, 2.9075), xy(50.7350, 2.9130), xy(50.7240, 2.9130), xy(50.7050, 2.9200), xy(50.6850, 2.9000)]
FELDGRAU = (0.34, 0.37, 0.33); KHAKI = (0.50, 0.43, 0.27); ERDE = (0.21, 0.165, 0.12); LEHM = (0.30, 0.24, 0.16); HOLZ = (0.33, 0.24, 0.15); STROH = (0.36, 0.30, 0.17)

def _glatt(L, n=3):
    L = np.asarray(L, float)
    for _ in range(n):
        Q = np.empty((2 * len(L) - 2, 2)); Q[0::2] = 0.75 * L[:-1] + 0.25 * L[1:]; Q[1::2] = 0.25 * L[:-1] + 0.75 * L[1:]; L = np.concatenate([L[:1], Q, L[-1:]])
    return L
def _sm(x, a, b): u = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def _rausch(x, y, zelle, seed=0):
    """Wertrauschen 0..1 (weich) auf Zellen der Groesse `zelle`."""
    gx, gy = np.asarray(x) / zelle, np.asarray(y) / zelle; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); fx, fy = gx - ix, gy - iy
    def hsh(i, j): return np.modf(np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453)[0] % 1.0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    return (hsh(ix, iy) * (1 - fx) + hsh(ix + 1, iy) * fx) * (1 - fy) + (hsh(ix, iy + 1) * (1 - fx) + hsh(ix + 1, iy + 1) * fx) * fy

MESSING = (0.74, 0.58, 0.24); PASPEL = (0.66, 0.13, 0.11)
WENZL_HAAR = (0.70, 0.54, 0.28)                                    # Josef Wenzl: strohblond, blonde Straehne vorn rechts, helle Augen – in jeder Szene gleich (wenzl_zuege)
_gesicht = [0]
def augen(g, wenzl=False, art=None, nah=False):
    """Gesicht. Vorgabe (Mengen, alles Ferne): nur zwei dunkle Punkte – ruhig, flimmert nicht. nah=True: ausgearbeitet, NUR fuer Einzelfiguren in Nahaufnahme."""
    if nah is None: return g                                    # ganz ohne Gesicht (die Szene setzt ein eigenes)
    import kopf
    if kopf.OHNE: return g                                      # Entscheidung 15.12.: alle Figuren ohne Gesicht, auch die fernen (keine Augenpunkte)
    if not nah:
        hr = g.hr; e = Geo()
        for sd in (1, -1): e.sphere((hr * 0.87, sd * hr * 0.36, hr * 0.10), hr * 0.085, (0.10, 0.08, 0.07), 0.0, 8, 6)
        I.add(g, e, g.Hd); return g
    return _gesicht_nah(g, wenzl, art)
def _gesicht_nah(g, wenzl=False, art=None):
    """Gesicht: Augen mit Brauen, Nase, Mund (Holzfiguren-Stil). art = Zahl -> Spielart (Vorgabe: reihum, damit nicht alle gleich aussehen); wenzl = sein Gesicht."""
    hr = g.hr; e = Geo(); _gesicht[0] += 1; a = (_gesicht[0] if art is None else art) * 2.399; v = lambda k: math.sin(a * (k + 1.3))        # -1..1, je Merkmal anders
    haut = np.array(I.SKIN, float); dk = (0.10, 0.08, 0.07); ab = 0.36 + 0.03 * v(1); gr = 0.085 * (1.18 if wenzl else 1.0 + 0.10 * v(2)); br = (0.60, 0.46, 0.25) if wenzl else tuple(np.array((0.16, 0.12, 0.09)) * (1.0 + 0.5 * max(0.0, v(6))))
    for sd in (1, -1):
        if wenzl: a_ = Geo(); a_.sphere((0, 0, 0), 1.0, dk, 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.900, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.045, hr * 0.058, hr * 0.070))      # Pupille; der helle Augapfel kommt aus wenzl_zuege
        else: e.sphere((hr * 0.87, sd * hr * ab, hr * 0.10), hr * gr, dk, 0.0, 8, 6)
        k = 0.10 * v(3) + (0.10 if wenzl else 0.0); y0, y1 = sd * hr * (ab - 0.15), sd * hr * (ab + 0.15); I.limb(e, (hr * 0.90, y0, hr * (0.27 + k * 0.5)), (hr * 0.83, y1, hr * (0.27 - k * 0.5)), hr * 0.028, hr * 0.022, br, 6)
    nl = 0.10 if wenzl else 0.13 + 0.04 * v(4); e.sphere((hr * (0.97 + nl * 0.3), 0, hr * -0.12), hr * nl, tuple(haut * (0.93, 0.86, 0.84)), 0.0, 8, 6)
    mw = 0.17 if wenzl else 0.20 + 0.05 * v(5); mr = 0.022 if wenzl else 0.03; I.limb(e, (hr * 0.865, -hr * mw, hr * -0.44), (hr * 0.865, hr * mw, hr * -0.44), hr * mr, hr * mr, (0.56, 0.32, 0.27) if wenzl else (0.48, 0.24, 0.20), 6)
    if not wenzl and v(7) > 0.45:                                                                                                         # Schnurrbart (etwa jeder Vierte)
        for sd in (1, -1): I.limb(e, (hr * 0.93, 0, hr * -0.30), (hr * 0.86, sd * hr * 0.30, hr * -0.36), hr * 0.06, hr * 0.03, br, 6)
    I.add(g, e, g.Hd); return g

def wenzl_zuege(g):
    """Woran man Josef Wenzl in JEDER Szene erkennt (Vorgabe Runde 3): heller Augapfel hinter der dunklen Pupille, eine blonde Straehne vorn rechts unter dem Muetzenrand;
    keine Wangenscheiben. Wird von soldat(wenzl=True) gesetzt und gilt damit auch fuer lechfeld.landser / volk.landser."""
    import kopf
    if kopf.OHNE: return g
    hr = g.hr; e = Geo(); w = (0.94, 0.93, 0.89); h = np.array(WENZL_HAAR, float)
    for sd in (1, -1): a_ = Geo(); a_.sphere((0, 0, 0), 1.0, w, 0.0, 10, 6); I.add(e, a_, I.tr(hr * (0.853 if I.KOPF2 else 0.868), sd * hr * (0.36 if I.KOPF2 else 0.335), hr * (0.02 if I.KOPF2 else 0.10)) @ I.sc(hr * 0.050, hr * (0.125 if I.KOPF2 else 0.105), hr * (0.085 if I.KOPF2 else 0.098)))
    I.limb(e, (hr * 0.80, -hr * 0.52, hr * 0.47), (hr * 0.955, -hr * 0.30, hr * 0.27), hr * 0.085, hr * 0.035, tuple(h), 6); I.limb(e, (hr * 0.84, -hr * 0.36, hr * 0.46), (hr * 0.965, -hr * 0.16, hr * 0.33), hr * 0.07, hr * 0.03, tuple(h * 1.06), 6)
    I.add(g, e, g.Hd); return g

SCHULTER_NEIG = 0.30
def soldat(deutsch=True, muetze=True, wenzl=False, nah=False, **kw):
    """Soldat im Holzspielzeug-Stil. Deutsche: feldgrauer Rock mit Messingknoepfen, roter Kragenvorstoss, Schulterklappen und die
    schirmlose Feldmuetze (Besatzstreifen im Feld grau ueberzogen, roter Vorstoss am Deckel, zwei Kokarden) – keine Helme."""
    col = FELDGRAU if deutsch else KHAKI; kw.setdefault("coat", col); kw.setdefault("legs", tuple(c * 0.86 for c in col)); kw.setdefault("shoes", (0.10, 0.08, 0.07)); kw.setdefault("style", "kurz")
    if wenzl: kw["hair"] = WENZL_HAAR
    g = augen(I.figur(**kw), wenzl, nah=nah); s = g.s; hr = g.hr; d = Geo()
    if wenzl and not (I.KOPF2 and nah is None): wenzl_zuege(g)                 # mit dem neuen Kopf (kopf.py) kommen Wenzls Zuege aus kopf.gesicht
    if deutsch:
        for z in (0.11, 0.18, 0.25, 0.32, 0.39, 0.46, 0.53):
            r = float(np.interp(z, [0.10, 0.28, 0.44, 0.53], [0.187, 0.20, 0.225, 0.215])) * s; d.sphere((0.66 * r + 0.003 * s, 0, z * s), 0.0125 * s, MESSING, 0.15, 8, 6)
        for sd in (1, -1):
            if I.KOPF2:                                                                                             # Runde 6b: Schulterklappe liegt schraeg AUF der Schulter (stand vorher waagrecht ab wie ein Brettchen), rote Kante ringsum, Knopf am Hals
                k_ = Geo(); y0, y1 = (0.0, 0.118 * s) if sd > 0 else (-0.118 * s, 0.0); k_.box((-0.040 * s, y0, -0.004 * s), (0.040 * s, y1, 0.007 * s), PASPEL); k_.box((-0.033 * s, y0 + 0.006 * s, 0.0), (0.033 * s, y1 - 0.006 * s, 0.014 * s), tuple(c * 1.06 for c in col))   # Runde 12: Lagen 7 mm auseinander (flimmerte)
                k_.sphere((0.0, sd * 0.016 * s, 0.015 * s), 0.011 * s, MESSING, 0.15, 8, 6); I.add(d, k_, I.tr(0.004 * s, sd * 0.098 * s, 0.603 * s) @ I.rx(-sd * SCHULTER_NEIG))
            else: d.box((-0.035 * s, sd * 0.125 * s, 0.566 * s), (0.045 * s, sd * 0.235 * s, 0.582 * s), tuple(c * 1.08 for c in col)); d.box((-0.04 * s, sd * 0.232 * s, 0.565 * s), (0.05 * s, sd * 0.240 * s, 0.584 * s), PASPEL)
        I.add(g, d, g.T); nk = Geo(); nk.revolve([(0.0765 * s, 0.650 * s), (0.0800 * s, 0.659 * s), (0.0745 * s, 0.668 * s)] if I.KOPF2 else [(0.093 * s, 0.644 * s), (0.099 * s, 0.654 * s), (0.093 * s, 0.664 * s)], 20, PASPEL); I.add(g, nk, g.T @ I.sc(0.84, 1, 1))
    if muetze:
        m = Geo(); gr = (0.43, 0.45, 0.42) if deutsch else tuple(c * 0.92 for c in KHAKI)
        m.revolve([(hr * 0.975, hr * 0.42), (hr * 0.985, hr * 0.78)], 24, gr); m.revolve([(hr * 0.985, hr * 0.78), (hr * 1.05, hr * 1.00), (hr * 1.03, hr * 1.09), (hr * 0.5, hr * 1.15), (1e-4, hr * 1.16)], 24, col)                                # Deckel geschlossen (kein Loch in der Mitte)
        if deutsch:
            m.revolve([(hr * 1.045, hr * 0.985), (hr * 1.065, hr * 1.005), (hr * 1.04, hr * 1.025)], 24, PASPEL)
            m.sphere((hr * 0.985, 0, hr * 0.60), 0.015 * s, (0.80, 0.84, 0.92), 0.1, 8, 6); m.sphere((hr * 1.02, 0, hr * 0.90), 0.015 * s, (0.75, 0.16, 0.14), 0.1, 8, 6)
        else: m.box((hr * 0.8, -hr * 0.7, hr * 0.36), (hr * 1.55, hr * 0.7, hr * 0.44), (0.20, 0.17, 0.12))
        I.add(g, m, g.Hd)
    return g

BRIEF = ["Liebe Eltern!", "Es klingt kaum glaubhaft,", "was ich euch jetzt", "berichte, ist aber", "pure Wahrheit. Kaum", "fing es an Tag zu", "werden, erschienen", "schon die Engländer", "und winkten uns zu …"]

class Front:
    def __init__(self, R, fein=True):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-front.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"])
        self.x0, self.y0 = UNTERSTAND; self.z0 = float(self.h(self.x0, self.y0)); self.HALB = 60.0
        self.dl = _glatt(_D, 3)                     # am Unterstand gerade Nord–Sued
        nrm = np.zeros_like(self.dl); t = np.gradient(self.dl, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nrm[:, 0], nrm[:, 1] = t[:, 1], -t[:, 0]   # links der Suedrichtung = Westen
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.dl, axis=0), axis=1))])
        ab = 150.0 + 110.0 * _rausch(s, s * 0, 900.0, 5)                                                         # Abstand der Linien 150–260 m (Annahme)
        self.bl = self.dl + nrm * ab[:, None] * np.sign(-nrm[:, 0])[:, None] * 1.0
        self._gelaende(); self._orte()
        z3 = lambda L, dz: np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + dz], 1)
        self.l_deutsch = R.lines(z3(self._dicht(self.dl), 1.2)); self.l_brit = R.lines(z3(self._dicht(self.bl), 1.2))
        if fein: self._flicken(); self._flicken(False); self._kasten()
        ohne = lambda L: [P for P in (L[L[:, 1] > self.y0 + 59.0], L[L[:, 1] < self.y0 - 59.0]) if len(P) > 1]
        self.l_d_boden = R.lines(ohne(z3(self._dicht(self.dl, 6.0), 0.12))); self.l_b_boden = R.lines(z3(self._dicht(self.bl, 6.0), 0.12))

    def h(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1
        u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv
    def _dicht(self, L, schritt=25.0):
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); u = np.arange(0, s[-1], schritt)
        return np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1)

    def farbe(self, x, y):
        """Winterfelder bei Nacht/Regen: Acker, Stoppel, Wiese in grossen Schlaegen; nahe den Stellungen zerwuehlt."""
        a = _rausch(x, y, 260.0, 1); b = _rausch(x + 900, y - 300, 90.0, 2); c = _rausch(x, y, 14.0, 3)
        col = np.where((a < 0.36)[..., None], np.array([0.200, 0.160, 0.115]), np.where((a < 0.68)[..., None], np.array([0.165, 0.205, 0.125]), np.array([0.235, 0.215, 0.135])))
        return col * (0.86 + 0.20 * b + 0.10 * c)[..., None]

    def _gelaende(self):
        R = self.R; st = 2; Z = self.Z[::st, ::st]; n = Z.shape[0]; g = np.linspace(-self.r, self.r, n); X, Y = np.meshgrid(g, g); D = self.d * st
        P = np.stack([X, Y, Z], -1); C = self.farbe(X, Y)
        mx = (X[:-1, :-1] + D / 2); my = (Y[:-1, :-1] + D / 2); H = self.HALB
        self.hx = (math.floor((self.x0 - H + self.r) / D) * D - self.r, math.ceil((self.x0 + H + self.r) / D) * D - self.r); self.hy = (math.floor((self.y0 - H + self.r) / D) * D - self.r, math.ceil((self.y0 + H + self.r) / D) * D - self.r)
        k = ~((mx > self.hx[0]) & (mx < self.hx[1]) & (my > self.hy[0]) & (my < self.hy[1]))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        gg = Geo(); gg.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        zr = float(np.mean([Z[0].mean(), Z[-1].mean(), Z[:, 0].mean(), Z[:, -1].mean()])); r = self.r; F = 70000.0; cr = (0.185, 0.185, 0.125)      # Schuerze bis zum Horizont
        for (a, b, c_, d_) in (((-F, -F), (F, -F), (F, -r), (-F, -r)), ((-F, r), (F, r), (F, F), (-F, F)), ((-F, -r), (-r, -r), (-r, r), (-F, r)), ((r, -r), (F, -r), (F, r), (r, r))):
            gg.quads([[(*a, zr - 3), (*b, zr - 3), (*c_, zr - 3), (*d_, zr - 3)]], cr)
        self.m_gel = R.mesh(gg)

    def _orte(self):
        """Doerfer als Ruinen (Annahme), Wald von Ploegsteert, Hauptstrassen."""
        R = self.R; r = np.random.default_rng(14); g = Geo()
        for (cx, cy), n_, rad in ((MESSINES, 90, 330.0), (WIJTSCHATE, 70, 300.0), (ST_YVON, 14, 110.0)):
            for _ in range(n_):
                a = r.uniform(0, 6.283); q = rad * math.sqrt(r.uniform(0, 1)); x, y = cx + q * math.cos(a), cy + q * math.sin(a); z = float(self.h(x, y)); w, dd = r.uniform(7, 14), r.uniform(6, 10)
                hh = r.uniform(1.6, 6.5); col = np.array((0.33, 0.25, 0.20)) * r.uniform(0.8, 1.15)
                g.box((x - w / 2, y - dd / 2, z - 0.5), (x + w / 2, y + dd / 2, z + hh), col)
                if r.random() < 0.5: g.box((x - w / 2, y - dd / 2, z + hh), (x - w / 2 + 0.6, y + dd / 2, z + hh + r.uniform(1.0, 3.5)), col * 0.9)      # stehengebliebene Giebelwand
        mx, my = MESSINES; z = float(self.h(mx, my)); g.box((mx - 9, my - 22, z), (mx + 9, my + 22, z + 9), (0.36, 0.30, 0.25)); g.box((mx - 5, my + 22, z), (mx + 5, my + 32, z + 21), (0.34, 0.28, 0.24))   # Kirche/Kloster, Turmstumpf
        self.m_ort = R.mesh(g)
        tg = Geo(); tg.revolve([(0.16, 0.0), (0.14, 2.2)], 6, (0.16, 0.12, 0.09)); tg.revolve([(1.9, 2.0), (1.5, 5.0), (0.7, 8.5), (0.05, 10.5)], 8, (0.10, 0.12, 0.09))      # kahler Winterbaum (dunkle Krone)
        wx, wy = PLOEGSTEERT_WALD; pts = []
        while len(pts) < 5200:
            x, y = wx + r.uniform(-1150, 1150), wy + r.uniform(-700, 650)
            if ((x - wx) / 1150) ** 2 + ((y - wy) / 700) ** 2 < 1: pts.append((x, y))
        for (cx, cy), n_, rad in ((MESSINES, 60, 420.0), (WIJTSCHATE, 60, 420.0), (ST_YVON, 25, 180.0)):
            for _ in range(n_): a = r.uniform(0, 6.283); q = rad * math.sqrt(r.uniform(0.2, 1)); pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
        pts = np.array(pts); self.baeume = np.concatenate([pts, self.h(pts[:, 0], pts[:, 1])[:, None], r.uniform(0.8, 1.5, len(pts))[:, None], np.ones((len(pts), 3))], 1)
        self.m_baum = R.mesh(tg, instances=self.baeume)
        S = [[MESSINES, (-2200, 600), (-5200, 300), (-9000, 0)], [MESSINES, xy(50.752, 2.899), ST_YVON, xy(50.727, 2.884), (-1500, -9000)], [MESSINES, WIJTSCHATE, xy(50.81, 2.875), (-1200, 9000)], [MESSINES, (3000, 1400), (9000, 2000)]]
        self.l_str = R.lines([np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + 0.6], 1) for L in (self._dicht(_glatt(s, 2), 30.0) for s in S)])

    # ------------------------------------------------------------------------------------------- Nahbereich um den Unterstand
    def profil(self, u, v):
        """Hoehe relativ zum Gelaende im Nahbereich (u Ost, v Nord vom Unterstand): Graben mit Brustwehr (Westen = Feindseite) und Rueckenwehr."""
        uu = u
        gr = -1.9 * (1 - _sm(np.abs(uu), 0.75, 1.05)) + 0.6 * ((uu > -0.76) & (uu < -0.2)); bw = 0.50 * np.exp(-((uu + 1.9) / 0.75) ** 2); rw = 0.28 * np.exp(-((uu - 1.8) / 0.7) ** 2)
        tr = sum(-0.9 * np.exp(-(((u - a) / c) ** 2 + ((v - b) / c) ** 2)) for a, b, c in ((-22, 14, 3.2), (-31, -18, 4.0), (-14, 33, 2.6), (17, -30, 3.4), (-40, 40, 3.0), (-47, 3, 2.4), (-36, 21, 2.0), (-52, -30, 3.3), (-27, -44, 2.2), (-9, -24, 1.8), (-44, -9, 1.6), (22, 38, 2.6)))   # Granattrichter
        return gr + bw + rw + tr

    def _flicken(self, offen=True):
        """Gelaende 0,5 m fein im Loch des groben Netzes; davor (Sueden) die Schnittgrube, in der die Kamera steht."""
        R = self.R; D = 0.5; gx = np.arange(self.hx[0], self.hx[1] + D / 2, D); gy = np.arange(self.hy[0], self.hy[1] + D / 2, D); X, Y = np.meshgrid(gx, gy); U, V = X - self.x0, Y - self.y0
        rand = np.minimum(np.minimum(X - self.hx[0], self.hx[1] - X), np.minimum(Y - self.hy[0], self.hy[1] - Y)); w = _sm(rand, 0.0, 8.0)        # am Rand ins grobe Gelaende uebergehen
        flach = _sm(np.maximum(np.abs(U) - 8.0, np.maximum(-V - 14.0, V - 9.0)), 6.0, 0.0)                                                              # um den Kasten herum eben (z0)
        Zg = self.h(X, Y); Zb = Zg * (1 - flach) + self.z0 * flach
        grube = 3.3 * _sm(V, -14.0, -5.0) * (V < 0.01) * (1.0 if offen else 0.0) * _sm(np.abs(U), 11.0, 8.2)
        Z = Zb + (self.profil(U, V) * ((V > 0.01) if offen else 1.0) - grube) * w
        C = self.farbe(X, Y) * (0.80 + 0.25 * _rausch(X, Y, 1.7, 9))[..., None]; nah = np.exp(-(U / 14.0) ** 2)[..., None]; C = C * (1 - 0.55 * nah) + np.array(ERDE) * 0.9 * (0.55 * nah)       # zerwuehlte Erde an der Stellung
        C = np.where((grube > 0.2)[..., None], np.array(ERDE) * 0.8, C)
        P = np.stack([X, Y, Z], -1); mu, mv = U[:-1, :-1] + D / 2, V[:-1, :-1] + D / 2; k = ~((np.abs(mu) < 8.0) & (mv > 0.0) & (mv < 9.0))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        if not offen: self.m_flick_zu = R.mesh(g); return
        r = np.random.default_rng(3); dr = []                                                                                                      # Drahtverhau 14–22 m vor der Brustwehr
        for v in np.arange(-56, 57, 3.5):
            for u in (-15.0, -18.5, -22.0):
                uu, vv = u + r.uniform(-0.6, 0.6), v + r.uniform(-0.8, 0.8); z = float(np.interp(0, [0], [0])) + float(self.h(self.x0 + uu, self.y0 + vv))
                g.box((self.x0 + uu - 0.04, self.y0 + vv - 0.04, z - 0.2), (self.x0 + uu + 0.04, self.y0 + vv + 0.04, z + 1.1), (0.22, 0.17, 0.12)); dr.append((self.x0 + uu, self.y0 + vv, z + 1.0))
        dr = np.array(dr).reshape(-1, 3, 3); L = [dr[:, i] for i in range(3)] + [np.stack([dr[j, i % 3] for i, j in enumerate(range(len(dr)))]) for _ in range(1)] + [np.stack([dr[j, (i + 1) % 3] - (0, 0, 0.45) for i, j in enumerate(range(len(dr)))])]
        self.l_draht = R.lines(L); self.m_flick = R.mesh(g)

    def W(self, u, v, w=0.0): return (self.x0 + u, self.y0 + v, self.z0 + w)

    def _kasten(self):
        """Der aufgeschnittene Erdblock: u -8..8 (Ost), v 0..9 (Nord), Schnittflaeche bei v = 0 (Blick von Sueden). Graben |u| < 0,7, Sohle -1,9;
        Unterstand in der Rueckwand: u 0,7..4,2, v 0..2,5, w -1,9..-0,25."""
        R = self.R; g = Geo(); x0, y0, z0 = self.x0, self.y0, self.z0; r = np.random.default_rng(5); T = -3.3; e = 0.02; UE = 4.2
        def kb(u0, u1, v0, v1, w0, w1, col, emi=0.0): g.box((x0 + u0, y0 + v0, z0 + w0), (x0 + u1, y0 + v1, z0 + w1), col, emi)
        ob = tuple(c * 0.95 for c in (0.19, 0.17, 0.12))
        for (u0, u1, v0, v1, w0, w1) in ((-8, -0.7, e, 9, T, 0), (-0.7, 0.7, e, 9, T, -1.9), (0.7, 8, e, 9, T, -1.9), (UE, 8, e, 9, -1.9, 0), (0.7, UE, 2.5, 9, -1.9, 0), (0.7, UE, e, 2.5, -0.25, 0)):
            kb(u0, u1, v0, v1, w0, w1, ob)
        def schnitt(u0, u1, w0, w1):                                                                                                               # Schnittflaeche: Erdschichten (oben Humus, darunter Lehm)
            n = max(2, int((u1 - u0) / 0.5)); us = np.linspace(u0, u1, n + 1); ws = np.linspace(w0, w1, max(2, int((w1 - w0) / 0.3)) + 1); Q = []; Cq = []
            for a, b in zip(us[:-1], us[1:]):
                for c_, d_ in zip(ws[:-1], ws[1:]):
                    Q.append([(x0 + a, y0, z0 + c_), (x0 + b, y0, z0 + c_), (x0 + b, y0, z0 + d_), (x0 + a, y0, z0 + d_)]); m = (c_ + d_) / 2
                    base = np.array((0.15, 0.12, 0.09)) if m > -0.35 else np.array(LEHM) * (0.92 if (int((m + 4) / 0.45) % 2) else 1.0); Cq.append(base * r.uniform(0.9, 1.1))
            g.quads(Q, np.array(Cq))
        for a in ((-8, -0.7, T, 0), (-0.7, 0.7, T, -1.9), (0.7, 8, T, -1.9), (UE, 8, -1.9, 0), (0.7, UE, -0.25, 0)): schnitt(*a)
        for v in np.arange(0.15, 9.0, 0.52):                                                                                                      # Brustwehr: Sandsaecke und Erde (Westen), Rueckenwehr
            for lage, (uu, ww) in enumerate(((-1.45, 0.0), (-2.0, 0.0), (-1.1, 0.02))):
                I.rbox(g, (x0 + uu - 0.27, y0 + v, z0 + ww), (x0 + uu + 0.27, y0 + v + 0.47, z0 + ww + 0.21), np.array((0.36, 0.31, 0.22)) * r.uniform(0.85, 1.1), 0.06)
        kb(1.1, 2.6, 2.6, 9, 0, 0.26, ERDE); kb(-3.2, -2.3, e, 9, 0, 0.14, ERDE)
        kb(-0.7, -0.22, e, 9, -1.9, -1.30, tuple(c * 1.1 for c in LEHM))                                                                           # Schuetzenauftritt
        kb(-0.22, 0.7, e, 9, -1.9, -1.80, (0.09, 0.10, 0.11), 0.0)                                                                                 # Wasser/Schlamm auf der Sohle
        for v in np.arange(0.3, 9.0, 0.36): kb(-0.18, 0.62, v, v + 0.24, -1.80, -1.75, np.array(HOLZ) * r.uniform(0.8, 1.1))                       # Laufrost
        for u in (-0.72, 0.66):                                                                                                                    # Bretter an den Waenden
            for v in np.arange(0.2, 9.0, 1.6): kb(u, u + 0.06, v, v + 0.1, -1.9, -0.1, HOLZ)
        self.m_kasten = R.mesh(g)
        # ---- Unterstand (eigenes Netz: wirft Schatten im Kerzenlicht)
        g = Geo(); kb(0.72, UE - 0.02, e, 2.48, -1.9, -1.84, STROH)                                                                                # Strohschuette
        for u in (0.80, UE - 0.10):
            for v in (0.12, 2.36): I.limb(g, (x0 + u, y0 + v, z0 - 1.9), (x0 + u, y0 + v, z0 - 0.38), 0.07, 0.065, HOLZ)                             # Stempel
        for v in np.arange(0.12, 2.5, 0.28): I.limb(g, (x0 + 0.62, y0 + v, z0 - 0.33), (x0 + UE + 0.02, y0 + v, z0 - 0.33), 0.075, 0.07, np.array(HOLZ) * r.uniform(0.8, 1.1))   # Deckbalken
        for w in np.arange(-1.8, -0.5, 0.26): kb(UE - 0.10, UE - 0.04, 0.1, 2.4, w, w + 0.22, np.array(HOLZ) * r.uniform(0.75, 1.0))               # Bretterwand hinten
        for u in np.arange(0.9, UE - 0.2, 0.30): kb(u, u + 0.26, 2.38, 2.44, -1.84, -0.44, np.array(HOLZ) * r.uniform(0.62, 0.85))                 # Bretterwand Nord
        TH = 0.66; tx, ty = 2.10, 1.05; kz = z0 - 1.84 + TH; self.TH = TH                                                                          # Kiste als Tisch, kleinere als Sitz
        I.put(g, I.crate(0.72, 0.58, TH, HOLZ), x0 + tx, y0 + ty, z0 - 1.84, 0.0); I.put(g, I.crate(0.44, 0.40, 0.42, tuple(c * 0.9 for c in HOLZ)), x0 + tx - 0.66, y0 + ty, z0 - 1.84, 0.0)
        kx, ky = x0 + tx + 0.22, y0 + ty + 0.17                                                                                                    # Kerze in einer Flasche
        g.revolve([(0.038, 0.0), (0.038, 0.10), (0.014, 0.15), (0.014, 0.19)], 14, (0.13, 0.22, 0.14), 0.05, (kx, ky, kz)); g.revolve([(0.011, 0.19), (0.011, 0.27)], 10, (0.88, 0.84, 0.72), 0.3, (kx, ky, kz)); self.kerze = (kx, ky, kz + 0.31)
        g.revolve([(0.042, 0.0), (0.045, 0.085), (0.041, 0.085), (0.038, 0.006)], 14, (0.42, 0.45, 0.48), 0.0, (x0 + tx + 0.20, y0 + ty - 0.17, kz))   # Blechbecher
        g.box((x0 + tx + 0.245, y0 + ty - 0.18, kz + 0.02), (x0 + tx + 0.275, y0 + ty - 0.16, kz + 0.07), (0.42, 0.45, 0.48))
        ex, ey = x0 + tx - 0.02, y0 + ty + 0.20; g.box((ex - 0.055, ey - 0.08, kz), (ex + 0.055, ey + 0.08, kz + 0.004), (0.62, 0.58, 0.47), 0.0)  # Umschlag (Feldpost)
        g.tris([[(ex + 0.055, ey - 0.08, kz + 0.0055), (ex + 0.055, ey + 0.08, kz + 0.0055), (ex - 0.005, ey, kz + 0.0055)]], (0.70, 0.66, 0.55))
        I.limb(g, (x0 + UE - 0.3, y0 + 0.5, z0 - 1.84), (x0 + UE - 0.13, y0 + 0.5, z0 - 0.62), 0.022, 0.016, (0.24, 0.17, 0.10)); kb(UE - 0.42, UE - 0.2, 1.9, 2.3, -1.84, -1.5, (0.30, 0.31, 0.27))   # Gewehr, Tornister
        I.rbox(g, (x0 + 0.95, y0 + 1.75, z0 - 1.84), (x0 + 2.9, y0 + 2.33, z0 - 1.62), (0.30, 0.31, 0.29), 0.09)                                    # Deckenlager an der Nordwand
        self.m_bude = R.mesh(g)
        g = Geo(); g.sphere(self.kerze, 0.017, (1.0, 0.78, 0.42), 9.0, 8, 6); g.sphere((self.kerze[0], self.kerze[1], self.kerze[2] + 0.024), 0.010, (1.0, 0.9, 0.6), 12.0, 8, 6); self.m_flamme = R.mesh(g)
        bx, by = x0 + tx - 0.07, y0 + ty - 0.04; self.blatt_o = (bx, by, kz + 0.004); g = Geo(); g.box((bx - 0.15, by - 0.105, kz), (bx + 0.15, by + 0.105, kz + 0.003), (0.80, 0.77, 0.67), 0.0); self.m_blatt = R.mesh(g)
        # Der Brief in deutscher Schreibschrift (kursive Antiqua statt Kurrent, damit man es lesen kann). Wortlaut nach dem veroeffentlichten Brief
        # (aus dem Gedaechtnis wiedergegeben, siehe annahmen-modell.md). Zeilen: oben = vom Schreiber weg (+x); er schreibt von +y nach -y.
        from PIL import Image, ImageDraw, ImageFont
        fn = next((p for p in ("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", "/usr/share/fonts/truetype/liberation2/LiberationSerif-Italic.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf") if os.path.exists(p)), None)
        font = ImageFont.truetype(fn, 96) if fn else ImageFont.load_default(); GR = 96; sk = 0.172 / 1080.0                                             # Meter je Bildpunkt (laengste Zeile ~1500 Punkte)
        Qd, key, SP, SL = [], [], [], []; off = 0.0; zt = kz + 0.0046; self.zeilen = len(BRIEF)
        for i, txt in enumerate(BRIEF):
            wpx = int(font.getlength(txt)) + 40; im = Image.new("L", (wpx, GR * 2), 255); ImageDraw.Draw(im).text((10, GR // 2), txt, fill=0, font=font); A = np.asarray(im) < 140
            cols = np.where(A.any(0))[0]; c0, c1 = int(cols[0]), int(cols[-1]); xx = bx + 0.118 - i * 0.0285; y0_ = by + 0.090 - (0.012 if i else 0.0); base = GR // 2 + int(GR * 0.72)       # Grundlinie
            j = 0; H = A.shape[0]
            while j < H:
                k = j + 1
                while k < H and k - j < 2 and np.array_equal(A[k], A[j]): k += 1
                d = np.diff(np.concatenate([[0], A[j].astype(np.int8), [0]])); s0 = np.where(d == 1)[0]; s1 = np.where(d == -1)[0]
                for p0, p1 in zip(s0, s1):
                    X0, X1 = xx + (base - j) * sk, xx + (base - k) * sk; Y0, Y1 = y0_ - (p0 - c0) * sk, y0_ - (p1 - c0) * sk
                    q4 = [(X0, Y0, zt), (X1, Y0, zt), (X1, Y1, zt), (X0, Y1, zt)]; Qd.append((q4, q4[::-1])); key.append(off + ((p0 + p1) / 2 - c0) * sk)
                j = k
            n_ = max(2, int((c1 - c0) * sk / 0.001)); u_ = np.linspace(0, (c1 - c0) * sk, n_); SP.append(np.stack([np.full(n_, xx + 0.0025), y0_ - u_, np.full(n_, zt)], 1)); SL.append(off + u_); off += (c1 - c0) * sk
        o_ = np.argsort(np.array(key), kind="stable"); self._key = np.array(key)[o_]; QQ = np.array([q for n_ in o_ for q in Qd[n_]], np.float32); g = Geo(); g.tris(np.stack([QQ[:, [0, 1, 2]], QQ[:, [0, 2, 3]]], 1).reshape(-1, 3, 3), (0.10, 0.09, 0.12)); self.m_schrift = R.mesh(g)   # Dreiecke in Schreibfolge (fuer count)
        self._sp = np.concatenate(SP); self._sl = np.concatenate(SL); self.sitz = (x0 + tx - 0.66, y0 + ty, z0 - 1.84); self._tmp = None
        # ---- Posten am Tag (26.12.): stehen auf dem Auftritt und schauen ueber die Brustwehr nach Westen
        self.posten = []; rr = np.random.default_rng(8)
        for k, v in enumerate((1.3, 2.9, 4.6, 6.1, 7.9)):
            f = soldat(h=rr.uniform(1.70, 1.80), reach=((0.34, 0.16, 1.48), (0.34, -0.16, 1.48)) if k % 2 == 0 else None, arms=((0.15, 0.3), (0.1, 0.2)), turn=rr.uniform(-0.3, 0.3), hair=tuple(c * rr.uniform(0.7, 1.2) for c in (0.30, 0.22, 0.13)))
            self.posten.append((R.mesh(f), I.place(x0 - 0.46, y0 + v, z0 - 1.30, math.pi))); 
        for v in np.concatenate([np.arange(-54, -2, 5.3), np.arange(12.5, 56, 5.3)]):
            k = int(abs(v) * 7) % len(self.posten); self.posten.append((self.posten[k][0], I.place(x0 - 0.46 + rr.uniform(-0.04, 0.04), y0 + v + rr.uniform(-0.8, 0.8), z0 - 1.30, math.pi + rr.uniform(-0.25, 0.25))))
        g = Geo()
        for v in np.concatenate([np.arange(-58.0, -0.3, 0.52), np.arange(9.1, 58.0, 0.52)]):
            for (uu, ww) in ((-1.45, 0.0), (-2.0, 0.0), (-1.1, 0.02)):
                z = float(self.h(x0 + uu, y0 + v)) if abs(v - 4.5) > 19 else z0
                I.rbox(g, (x0 + uu - 0.27, y0 + v, z + ww), (x0 + uu + 0.27, y0 + v + 0.47, z + ww + 0.21), np.array((0.36, 0.31, 0.22)) * rr.uniform(0.85, 1.1), 0.06)
        ax, ay = x0 - 118.0, y0 + 38.0; az_ = float(self.h(ax, ay))                                                           # zerschossenes Gehoeft im Niemandsland (Annahme)
        g.box((ax - 7, ay - 5, az_ - 0.5), (ax + 7, ay - 4.5, az_ + 2.6), (0.40, 0.30, 0.25)); g.box((ax - 7, ay - 5, az_ - 0.5), (ax - 6.5, ay + 5, az_ + 4.4), (0.38, 0.29, 0.24)); g.box((ax + 6.5, ay - 5, az_ - 0.5), (ax + 7, ay + 2, az_ + 1.5), (0.40, 0.30, 0.25)); g.box((ax - 3, ay + 1, az_ - 0.3), (ax + 4, ay + 4, az_ + 0.5), (0.30, 0.24, 0.20))
        self.m_tag = R.mesh(g)
        tg = Geo(); I.limb(tg, (0, 0, -0.3), (0.1, 0, 3.4), 0.16, 0.10, (0.17, 0.13, 0.10))                                                         # zerschossene Kopfweiden / kahle Baeume
        for a_, l_, zz in ((0.3, 2.3, 3.2), (2.2, 1.9, 3.0), (4.1, 2.1, 3.3), (5.3, 1.4, 2.4)): I.limb(tg, (0.08, 0, zz), (0.08 + math.cos(a_) * l_ * 0.6, math.sin(a_) * l_ * 0.6, zz + l_), 0.07, 0.02, (0.17, 0.13, 0.10))
        P = []
        while len(P) < 46:
            u, v = rr.uniform(-330, 60), rr.uniform(-260, 300)
            if abs(u) > 9 and abs(u + 205) > 14: P.append((x0 + u, y0 + v, float(self.h(x0 + u, y0 + v)), rr.uniform(0.7, 1.5), 1, 1, 1))
        self.m_weiden = R.mesh(tg, instances=np.array(P))
        self.wenzl_tag = (x0 - 0.46, y0 + 4.6, z0 - 1.30 + 1.80)

    def stift(self, p):
        """Weltpunkt der Bleistiftspitze, wenn der Anteil p (0..1) der Schrift geschrieben ist."""
        u = float(np.clip(p, 0, 1)) * self._sl[-1]; return np.array([np.interp(u, self._sl, self._sp[:, k]) for k in range(3)])
    def hand_weg(self, p, fenster=0.006, n=33):
        """Ruhiger Weg der Hand: Mittel der Stiftspitze ueber ein Fenster der Schrift (glaettet das Zittern der Buchstaben und die Spruenge
        an Wortluecken und Zeilenwechseln). Rueckgabe: (Spitze, Handmitte ueber dem Blatt, Abheben 0..1)."""
        w = np.hanning(n + 2)[1:-1]; w /= w.sum(); P = np.array([self.stift(p + d) for d in np.linspace(-fenster, fenster, n)]); m = (P * w[:, None]).sum(0)
        fein = self.stift(p); d = fein - m; a = float(np.linalg.norm(d[:2])); lim = 0.004                       # die Spitze darf der Schrift nur wenige Millimeter folgen
        if a > lim: d = d * (lim / a)
        return m + d, m, float(np.clip((a - lim) / 0.02, 0.0, 1.0))
    def schreiber(self, nod=0.40, p=0.3, heben=0.0):
        """Der Schreiber (sitzt auf der kleinen Kiste, Blick nach Osten zum Tisch); die rechte Hand fuehrt den Bleistift an die Stelle p der Schrift.
        heben 0..1: Hand hebt sich vom Blatt. Wird je Bild neu gebaut (das alte Netz wird freigegeben)."""
        R = self.R
        if self._tmp is not None:
            sv = R._svao.pop(id(self._tmp[0]), None)                                # sonst nimmt die Schattenkarte bei gleicher Objektnummer ein totes Netz (einzelne gestreifte Bilder)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(self._tmp[0]), None); self._tmp[0].release()
            if vbo is not None: vbo.release()
        sp, mitte, hb = self.hand_weg(p); hb = max(hb, heben); sitz = np.array(self.sitz)
        tip = sp - sitz + (0.0, 0.0, 0.012 * hb); hand = mitte - sitz + (-0.062, -0.052, 0.055 + 0.012 * hb)
        kw = dict(h=1.72, sit=True, seat=0.42, lean=0.34 - 0.26 * max(0.0, 0.40 - nod), nod=nod, reach=((0.50, 0.19, self.TH + 0.035), tuple(hand)), wenzl=True, legs_fwd=0.36)
        if getattr(self, "neu", False):
            import volk; f = volk.landser(None, rucksack=False, nah=True, art=2, **kw)      # neue Figur (Gesicht wie in Muenchen/Lechfeld)
        else: f = soldat(**kw)
        hr = np.asarray(f.hands[1], float); I.limb(f, hr + (-0.03, -0.035, 0.11), tip, 0.0055, 0.0025, (0.16, 0.12, 0.08))
        self._tmp = R.mesh(f); return self._tmp, I.place(self.sitz[0], self.sitz[1], self.sitz[2], 0.0)

    def _zier(self):
        """Kleinigkeiten, die den Unterstand bewohnt machen (alles ANGENOMMEN, siehe Dateikopf). Eigenes Netz m_zier (wirft Schatten im Kerzenlicht)."""
        import lechfeld as LF
        R = self.R; g = Geo(); x0, y0, z0 = self.x0, self.y0, self.z0; r = np.random.default_rng(28); B = z0 - 1.84; UE = 4.2; FG = np.array(FELDGRAU)
        # Kiste mit Tannenbaeumchen (45 cm) an der Nordwand, drei brennende Kerzen
        bx, by = x0 + 3.42, y0 + 2.02; I.put(g, I.crate(0.42, 0.36, 0.46, tuple(c * 0.85 for c in HOLZ)), bx, by, B, 0.1); tz = B + 0.46
        g.revolve([(0.050, 0.0), (0.050, 0.05), (0.0, 0.05)], 8, (0.30, 0.22, 0.14), 0.0, (bx, by, tz)); I.limb(g, (bx, by, tz + 0.05), (bx, by, tz + 0.50), 0.012, 0.006, (0.22, 0.16, 0.10), 5)
        self.baumkerzen = []
        for k, (zz, rr) in enumerate(((0.10, 0.17), (0.20, 0.135), (0.30, 0.10), (0.39, 0.065))):
            g.revolve([(0.012, zz), (rr, zz - 0.015), (rr * 0.55, zz + 0.07), (0.010, zz + 0.12)], 9, tuple(np.array((0.09, 0.20, 0.11)) * (0.9 + 0.08 * k)), 0.0, (bx, by, tz))
            if k < 3:
                a_ = 0.9 + 2.2 * k; kx, ky, kz = bx + math.cos(a_) * rr * 0.86, by + math.sin(a_) * rr * 0.86 - 0.0, tz + zz + 0.012
                I.limb(g, (kx, ky, kz), (kx, ky, kz + 0.045), 0.006, 0.006, (0.90, 0.86, 0.74), 5); self.baumkerzen.append((kx, ky, kz + 0.056))
        # Mantel am Nagel (Nordwand, ueber dem Lager), Helm mit Ueberzug daneben, Feldpostkarten
        m = Geo(); m.revolve([(0.0, 0.0), (0.21, 0.0), (0.19, 0.45), (0.17, 0.80), (0.19, 0.95), (0.06, 1.02), (0.0, 1.03)], 10, tuple(FG * 0.92))
        for sd in (-1, 1): I.limb(m, (0.0, sd * 0.17, 0.93), (0.0, sd * 0.25, 0.36), 0.060, 0.050, tuple(FG * 0.86), 7)
        I.add(g, m, I.tr(x0 + 1.52, y0 + 2.33, z0 - 1.52) @ I.rz(math.pi / 2) @ I.sc(1.0, 0.28, 1.0)); g.box((x0 + 1.50, y0 + 2.30, z0 - 0.50), (x0 + 1.54, y0 + 2.39, z0 - 0.46), (0.12, 0.12, 0.13))
        hx, hy, hz = x0 + 2.22, y0 + 2.27, z0 - 0.78; g.revolve([(0.105, 0.0), (0.108, 0.07), (0.085, 0.13), (0.02, 0.165), (0.012, 0.21), (0.0, 0.215)], 12, (0.45, 0.44, 0.35), 0.0, (hx, hy, hz)); g.box((hx - 0.15, hy - 0.11, hz - 0.012), (hx + 0.15, hy + 0.02, hz), (0.45, 0.44, 0.35))
        for k, (u, w, c) in enumerate(((2.62, -0.92, (0.78, 0.74, 0.62)), (2.80, -0.86, (0.70, 0.66, 0.56)), (2.72, -1.08, (0.80, 0.78, 0.70)))):
            g.box((x0 + u - 0.07, y0 + 2.365, z0 + w - 0.045), (x0 + u + 0.07, y0 + 2.378, z0 + w + 0.045), c); g.box((x0 + u - 0.05, y0 + 2.360, z0 + w - 0.028), (x0 + u + 0.05, y0 + 2.366, z0 + w + 0.028), tuple(np.array(c) * (0.45 + 0.1 * k)))
        # Bord mit Buechsen und Flasche an der Nordwand
        g.box((x0 + 3.05, y0 + 2.16, z0 - 0.80), (x0 + 3.95, y0 + 2.38, z0 - 0.77), HOLZ)
        for u, hh, rr, c in ((3.18, 0.11, 0.045, (0.46, 0.44, 0.40)), (3.32, 0.09, 0.050, (0.52, 0.36, 0.22)), (3.62, 0.20, 0.034, (0.13, 0.20, 0.13)), (3.80, 0.12, 0.045, (0.40, 0.42, 0.44))): g.revolve([(rr, 0.0), (rr, hh), (rr * 0.45 if hh > 0.15 else 0.0, hh + (0.05 if hh > 0.15 else 0.0)), (0.0, hh + 0.05)], 10, c, 0.0, (x0 + u, y0 + 2.27, z0 - 0.77))
        # Kochgeschirr auf einer niedrigen Kiste neben dem Lager: der Rest dampft noch
        cx, cy = x0 + 3.12, y0 + 1.36; I.put(g, I.crate(0.36, 0.30, 0.30, tuple(c * 0.8 for c in HOLZ)), cx, cy, B, -0.2); kz = B + 0.30
        kg = Geo(); kg.revolve([(0.0, 0.0), (0.075, 0.0), (0.075, 0.13), (0.068, 0.13), (0.068, 0.012), (0.0, 0.012)], 12, (0.20, 0.21, 0.20)); kg.revolve([(0.0, 0.085), (0.066, 0.085)], 12, (0.42, 0.30, 0.16)); I.add(g, kg, I.tr(cx, cy, kz) @ I.sc(1.0, 0.62, 1.0)); self.dampf_o = (cx, cy, kz + 0.14)
        I.limb(g, (cx + 0.10, cy - 0.08, kz + 0.008), (cx + 0.27, cy - 0.05, kz + 0.008), 0.006, 0.006, (0.50, 0.50, 0.52), 5); g.sphere((cx + 0.10, cy - 0.08, kz + 0.008), 0.018, (0.50, 0.50, 0.52), 0.0, 6, 3)
        # Zeltbahn als Vorhang am Eingang zum Graben (halb zurueckgeschlagen), Spaten an der Wand
        for k in range(7):
            v0 = 1.42 + 0.155 * k; du = 0.035 * (1 if k % 2 else -1); c = np.array((0.36, 0.33, 0.25)) * (0.86 + 0.16 * (k % 2)); lo = -1.74 + 0.05 * math.sin(k * 1.7)
            g.quads([[(x0 + 0.74 + du, y0 + v0, z0 - 0.42), (x0 + 0.74 - du, y0 + v0 + 0.155, z0 - 0.42), (x0 + 0.74 - du, y0 + v0 + 0.155, z0 + lo), (x0 + 0.74 + du, y0 + v0, z0 + lo)]] * 1, tuple(c))
            g.quads([[(x0 + 0.74 + du, y0 + v0, z0 + lo), (x0 + 0.74 - du, y0 + v0 + 0.155, z0 + lo), (x0 + 0.74 - du, y0 + v0 + 0.155, z0 - 0.42), (x0 + 0.74 + du, y0 + v0, z0 - 0.42)]], tuple(c))
        I.limb(g, (x0 + UE - 0.16, y0 + 1.25, B), (x0 + UE - 0.11, y0 + 1.25, B + 0.95), 0.016, 0.016, (0.30, 0.21, 0.12), 6); g.box((x0 + UE - 0.19, y0 + 1.16, B), (x0 + UE - 0.15, y0 + 1.34, B + 0.24), (0.20, 0.20, 0.22))
        # zwei Posten auf dem Auftritt im Graben (Blick nach Westen ueber die Brustwehr), Gewehr auf den Sandsaecken
        gw = Geo(); I.limb(gw, (0.0, 0.0, 0.0), (1.02, 0.0, 0.0), 0.030, 0.022, (0.26, 0.17, 0.10), 8); I.limb(gw, (0.95, 0.0, 0.0), (1.25, 0.0, 0.0), 0.012, 0.012, (0.16, 0.16, 0.18), 6)
        for k, (v, art, kw) in enumerate(((4.3, 21, dict(reach=((0.44, 0.17, 1.36), (0.44, -0.17, 1.36)), nod=-0.04)), (7.4, 23, dict(arms=((0.2, 0.5), (0.2, 0.5)), turn=0.3)))):
            import volk; f = volk.landser(None, rucksack=False, nah=True, art=art, bart="schnauz" if k else None, h=1.72 + 0.04 * k, **kw); I.put(g, f, x0 - 0.50, y0 + v, z0 - 1.30, math.pi)
            if k == 0: I.add(g, gw, I.place(x0 - 0.80, y0 + v + 0.30, z0 + 0.24, math.pi + 0.06))
        self.m_zier = R.mesh(g)
        g = Geo()
        for p_ in self.baumkerzen: g.sphere(p_, 0.008, (1.0, 0.80, 0.45), 9.0, 6, 4); g.sphere((p_[0], p_[1], p_[2] + 0.012), 0.005, (1.0, 0.9, 0.6), 12.0, 6, 4)
        self.m_bkerze = R.mesh(g); g = Geo(); g.sphere((0, 0, 0), 1.0, (0.80, 0.78, 0.74), 0.0, 8, 6); self.m_dampf = R.mesh(g)
        self.m_ratte = []
        for k in range(8):                                                                # Ratte (22 cm + Schwanz), 8 Laufphasen: die Beine greifen abwechselnd
            ph = 2 * math.pi * k / 8; q = Geo(); c = np.array((0.23, 0.20, 0.18)); b = Geo(); b.sphere((0, 0, 0), 1.0, c, 0.0, 8, 6); I.add(q, b, I.tr(0.0, 0.0, 0.052 + 0.004 * math.sin(2 * ph)) @ I.sc(0.105, 0.042, 0.040))
            q.sphere((0.105, 0, 0.055), 0.028, c * 1.05, 0.0, 6, 5); I.limb(q, (0.12, 0, 0.052), (0.155, 0, 0.045), 0.016, 0.006, c * 1.1, 5)
            for sd in (-1, 1): q.sphere((0.098, sd * 0.022, 0.078), 0.012, c * 1.25, 0.0, 4, 3)
            I.limb(q, (-0.10, 0, 0.05), (-0.20, 0.02 * math.sin(ph), 0.03), 0.008, 0.005, (0.42, 0.33, 0.30), 4); I.limb(q, (-0.20, 0.02 * math.sin(ph), 0.03), (-0.29, -0.02 * math.sin(ph), 0.025), 0.005, 0.002, (0.42, 0.33, 0.30), 4)
            for ux, sd, d in ((0.06, 1, 0.0), (0.06, -1, math.pi), (-0.06, 1, math.pi), (-0.06, -1, 0.0)): I.limb(q, (ux, sd * 0.03, 0.04), (ux + 0.035 * math.sin(ph + d), sd * 0.034, 0.004 + 0.012 * max(0.0, math.cos(ph + d))), 0.008, 0.005, c * 0.9, 4)
            self.m_ratte.append(R.mesh(q))
    def ratte(self, t):
        """Die Ratte laeuft auf dem Laufrost im Graben auf den Eingang zu, haelt an, wittert, laeuft weiter (Umlauf 14 s). -> (Netz, Matrix); Schrittfolge haengt am Weg."""
        u = t % 14.0; sm = lambda a, b, x: float(np.clip((x - a) / (b - a), 0, 1)) ** 2 * (3 - 2 * float(np.clip((x - a) / (b - a), 0, 1)))
        w = 2.6 * sm(0.5, 3.4, u) + 3.4 * sm(6.0, 9.5, u); v = 7.4 - w; ruht = (u < 0.5) or (3.4 <= u < 6.0) or (u >= 9.5); k = 0 if ruht else int(w / 0.11 * 8) % 8
        return self.m_ratte[k], I.place(self.x0 + 0.20 + 0.10 * math.sin(v * 1.3), self.y0 + v, self.z0 - 1.75, -math.pi / 2 + 0.13 * math.cos(v * 1.3))

    # ------------------------------------------------------------------------------------------- Zeichnen
    def nachtlicht(self, hell=1.0):
        """Bedeckte Dezembernacht (27./28.12.: Regen): kein Mond, keine Sterne, schwaches kaltes Himmelslicht."""
        self.R.env = dict(sunDir=(0.3, -0.4, 0.86), sunCol=tuple(c * hell for c in (0.40, 0.52, 0.80)), skyCol=tuple(c * hell for c in (0.20, 0.27, 0.46)), gndCol=tuple(c * hell for c in (0.064, 0.080, 0.128)),
                          fogCol=(0.024, 0.034, 0.062), zenith=(0.008, 0.013, 0.030), stars=0.0)
    def kerzenlicht(self, t, staerke=1.0):
        fl = 1.0 + 0.018 * math.sin(t * 2.3) + 0.010 * math.sin(t * 5.1 + 1.0)                  # ruhige Flamme: langsam und schwach (schnelles Flackern wirkt wie ein Bildfehler)
        self.R.lights = [(self.kerze, 5.5, tuple(c * 1.75 * fl * staerke for c in (1.0, 0.60, 0.26)))]
    def taglicht(self):
        """26. Dezember: klarer, kalter Frosttag – tiefe Wintersonne im Sueden, heller Dunst."""
        self.R.env = dict(sunDir=(0.30, -0.86, 0.42), sunCol=(1.05, 0.98, 0.88), skyCol=(0.52, 0.58, 0.70), gndCol=(0.30, 0.31, 0.34), fogCol=(0.80, 0.83, 0.88), zenith=(0.50, 0.62, 0.80), stars=0.0); self.R.lights = []
    def tagbild(self, cam, fog=None):
        """Die Stellung bei Tag, von aussen (ohne Schnittgrube): Reif auf dem Boden, Posten an der Brustwehr, beide Graeben als dunkle Baender."""
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); reif = (0.84, 0.87, 0.92, 0.40)
        R.draw(self.m_gel, tint=reif); R.draw(self.m_ort); R.draw(self.m_baum); R.draw(self.m_flick_zu, tint=reif); R.draw(self.m_kasten, tint=reif); R.draw(self.m_tag, tint=(0.86, 0.88, 0.92, 0.25)); R.draw(self.m_weiden)
        for m, M in self.posten: R.draw(m, M)
        R.line(self.l_draht, (0.20, 0.20, 0.22), 1.3, 0.9, depth=True)
        R.line(self.l_d_boden, (0.24, 0.20, 0.16), 2.4, 0.95, emis=1.0, meters=True, depth="vorn", vor=0.25); R.line(self.l_b_boden, (0.24, 0.20, 0.16), 2.4, 0.95, emis=1.0, meters=True, depth="vorn", vor=0.25)
    def bild(self, cam, t, innen=1.0, fern=1.0, linie=1.0, schrift=1.0, fig=None, fog=None, brit=0.35, breit=9.0, kerze=1.0):
        """Ein Bild der Front. innen = Anteil Kerzenlicht/Innenlicht (Unterstand), fern = grobes Gelaende und Orte zeichnen, linie = rote Frontlinie."""
        R = self.R; self.kerzenlicht(t, innen * kerze)
        if not hasattr(self, "m_zier"): self._zier()
        if innen > 0: R.shadow(self.kerze, [fig, self.m_bude, self.m_kasten, self.m_zier], dir=(-0.35, 0.0, -1.0), fov=165.0, soft=0.035, far=8.0)
        else: R.shadow(None)
        R.begin(cam, fog=fog, innen=innen if innen > 0 else False)
        if fern > 0: R.draw(self.m_gel); R.draw(self.m_ort); R.draw(self.m_baum); R.line(self.l_str, (0.42, 0.44, 0.50), 5.0, 0.35 * fern, meters=True, depth="vorn", vor=0.3)
        fw = float(np.clip((math.log(max(cam.dist, 1.0)) - math.log(70.0)) / (math.log(420.0) - math.log(70.0)), 0.0, 1.0)); fc = self.farbe(np.array([self.x0 + 30.0]), np.array([self.y0 + 30.0]))[0]   # aus der Hoehe: Nahflicken an das grobe Gelaende angleichen (sonst steht er als helles Rechteck im Dunkeln)
        R.draw(self.m_flick, tint=(float(fc[0]), float(fc[1]), float(fc[2]), 0.9 * fw)); R.draw(self.m_kasten); R.draw(self.m_bude); R.draw(self.m_blatt); R.draw(fig[0], fig[1]); R.draw(self.m_flamme, emis=min(1.0, innen * 1.2 + 0.25))
        if cam.dist < 160.0:
            R.draw(self.m_zier); R.draw(self.m_bkerze, emis=min(1.0, innen * 1.2 + 0.25)); rm, rM = self.ratte(t); R.draw(rm, rM)
            for j in range(5):                                                               # Dampf ueber dem Kochgeschirr: langsam, schwach
                u_ = (t * 0.22 + j / 5.0) % 1.0; d_ = self.dampf_o; R.draw(self.m_dampf, I.place(d_[0] + 0.03 * math.sin(t * 0.9 + j * 2.0) * u_, d_[1] + 0.02 * math.cos(t * 0.7 + j) * u_, d_[2] + 0.42 * u_, 0.0, 0.025 + 0.06 * u_), alpha=0.10 * min(1.0, u_ * 6) * (1 - u_) ** 1.4, lit=0.6, depth_write=False)
        if innen > 0 and fern > 0 and 3.0 < cam.dist < 400.0:                                # ferne Front: lautloses, weiches Flackern am Horizont (unregelmaessig, klein, weit weg)
            if not hasattr(self, "m_fern"): q = Geo(); q.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.66), 0.0, 28, 12); self.m_fern = R.mesh(q)
            for j, (az_, d_) in enumerate(((-58.0, 3300.0), (-37.0, 3500.0), (-20.0, 3200.0), (-74.0, 3400.0), (-48.0, 3600.0))):
                T_ = 2.3 + 0.9 * j; k_ = math.floor(t / T_ + 0.37 * j); h_ = math.sin(k_ * 12.9898 + j * 78.233) * 43758.5453; h_ -= math.floor(h_)
                if h_ > 0.55: continue                                                              # nicht jede Periode
                u_ = (t / T_ + 0.37 * j - k_ - 0.15 - 0.6 * h_) / 0.11; f_ = math.exp(-u_ * u_) * (0.78 + 0.22 * math.sin(t * 31.0 + j))
                if f_ > 0.02:
                    a_ = math.radians(az_); x_, y_ = self.x0 + d_ * math.sin(a_), self.y0 + d_ * math.cos(a_)
                    for (b_, hh, al) in ((640.0 * (1 - q_ / 32.0) ** 1.6 + 30.0, 150.0 * (1 - q_ / 32.0) ** 1.6 + 5.0, 0.011) for q_ in range(32)): R.draw(self.m_fern, I.tr(x_, y_, self.z0 + 30.0) @ I.sc(b_, b_, hh), alpha=al * f_, lit=0.0, emis=1.6, depth_write=False)
        da = 0.8 * (1.0 - float(np.clip((cam.dist - 60.0) / 140.0, 0.0, 1.0)))                                   # duenner Draht flimmert aus der Ferne: ausblenden
        if da > 0.01: R.line(self.l_draht, (0.30, 0.30, 0.33), 1.2, da, depth=True)
        n_ = int(np.searchsorted(self._key, schrift * self._sl[-1]))
        if n_ > 0: R.draw(self.m_schrift, count=12 * n_)
        if linie > 0:
            R.line(self.l_deutsch, (1.0, 0.30, 0.24), breit, 0.9 * linie, emis=2.6, meters=True, depth="vorn", vor=0.3)
            R.line(self.l_brit, (0.80, 0.70, 0.46), breit * 0.7, brit * linie, emis=1.2, meters=True, depth="vorn", vor=0.3, dash=30.0)
