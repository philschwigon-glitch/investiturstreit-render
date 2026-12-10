"""k02 – Damals (1:25,3–2:44,5). Drehbuch Nr. 6–8: Rueckblende 4 v. Chr. (Passah unter Archelaos, etwa 3 000 Tote im Hof; Josephus
Bell. 2.10–13, Ant. 17.213–218), Aufstand im Land und Varus mit den Legionen aus Syrien (Sepphoris verbrannt, 2 000 Gekreuzigte;
Bell. 2.66–75, Ant. 17.286–295), Josephus als Quelle, Pilatus im Palast (10 Minuten zu Fuss), Feldzeichen bei Nacht (Bell. 2.169–174),
Soldaten in Zivil unter den Protestierenden (Bell. 2.175–177). Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json).
python3 code/k02_damals.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, ELLE, NW, NO, SW, SO, kante, kisten
import innen
import k_gemein as KG

A0, A1 = 85.3, 164.5
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27); J = (35.23, 31.78)
import blase
from PIL import Image, ImageDraw

def _flamme(d, P, linie, s):                                                # Sprechblase: Flamme (das Feuer von Jericho)
    d.polygon([P(0, -1.0), P(0.5, -0.25), P(0.78, 0.35), P(0.45, 0.92), P(-0.45, 0.92), P(-0.78, 0.35), P(-0.35, -0.1), P(-0.3, -0.55)], fill=(232, 96, 44))
    d.polygon([P(0.02, -0.25), P(0.36, 0.38), P(0.22, 0.84), P(-0.22, 0.84), P(-0.36, 0.42)], fill=(255, 200, 92))
def _waage(d, P, linie, s):                                                 # Sprechblase: Waage (Gerechtigkeit)
    linie([(0, -0.85), (0, 0.8)]); linie([(-0.5, 0.82), (0.5, 0.82)]); linie([(-0.9, -0.6), (0.9, -0.6)])
    for k in (-1, 1): linie([(k * 0.9, -0.6), (k * 0.55, 0.15)]); linie([(k * 0.9, -0.6), (k * 1.25, 0.15)]); d.pieslice([*P(k * 0.9 - 0.42, -0.25), *P(k * 0.9 + 0.42, 0.55)], 0, 180, fill=(255, 184, 70))
blase.EXTRA["flamme"] = _flamme; blase.EXTRA["waage"] = _waage

PAL = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)]
def mensch(i, ruf=False, mantel=None, walk=None, arms=None, **kw):
    """Pilger/Staedter (i waehlt Farbe und Art). ruf: eine Faust erhoben."""
    c = PAL[i % 6]; h = 1.60 + 0.03 * (i % 6)
    if arms is None: arms = ((2.75, 0.5), (0.1, 0.3)) if ruf else None
    if i % 3 == 1: return KG.gewandfigur(h - 0.08, c, kopf=tuple(min(1.0, x * 1.15) for x in c), bart=None, mantel=mantel or tuple(x * 0.8 for x in c), arms=arms, walk=walk, **kw)
    return KG.gewandfigur(h, c, kopf=((0.86, 0.82, 0.72) if i % 2 else None), mantel=mantel, arms=arms, walk=walk, **kw)

def soldat(walk=None, lanze=True, schild=True, zeichen=False, tempo="walk"):
    """Wie KG.soldat_figur, aber mit Gehphase; zeichen: statt Lanze ein Feldzeichen (Stange mit Scheiben und Kaiserbild) in der Faust."""
    rot = (0.72, 0.12, 0.09); sx, sy = 0.24, -0.27; kw = {}
    if walk is not None: kw = dict(walk=walk, tempo=tempo)
    g = innen.figur(h=1.74, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17),
                    reach=((0.17, 0.30, 1.06) if schild else None, (sx - 0.045, sy, 1.12)), **kw)
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))
    hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.56), 0.0, 18, 10), innen.tr(hd[0] - hr * 0.08, hd[1], hd[2] + hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))
    if schild:
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.58, 0.16, 0.10), 0.0, 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.70, 0.62, 0.36), 0.0, 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))
    if zeichen:
        gold = (0.86, 0.66, 0.24); innen.limb(g, (sx, sy, 0.0), (sx, sy, 3.25), 0.02, 0.02, (0.34, 0.26, 0.18), 8)
        for z_ in (2.25, 2.52, 2.79): innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.5, 16, 8), innen.tr(sx, sy, z_) @ innen.sc(0.035, 0.13, 0.13))            # Scheiben mit dem Bild des Kaisers
        g.box((sx - 0.02, sy - 0.22, 3.02), (sx + 0.02, sy + 0.22, 3.08), gold, 0.5); innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.6, 12, 8), innen.tr(sx, sy, 3.3) @ innen.sc(0.05, 0.09, 0.12))
    elif lanze:
        innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)
    return g

def az_von(d):                                                              # Blickrichtung (dx, dy) -> Kamerawinkel in Grad
    return math.degrees(math.atan2(d[0], d[1]))

def lpx(lcam, mitte, r, p3):
    """Bildpunkt eines Weltpunkts INNERHALB der Lupe (fuer Sprechblasen/Marken ueber Figuren in der Lupe)."""
    q = lcam.px(p3)
    if q is None: return None
    x = mitte[0] - r + (q[0] - (drei.W - drei.H) / 2) / drei.H * 2 * r; y = mitte[1] - r + q[1] / drei.H * 2 * r
    return (x, y) if math.hypot(x - mitte[0], y - mitte[1]) < r - 30 else None

def boden(g, c, col, r=700.0, seed=1, huegel=(0.50, 0.44, 0.30)):
    """Kulisse abseits des Stadtmodells (hoch am Himmel, nur in der Lupe zu sehen): Bodenplatte und ferne Huegel ringsum."""
    x, y, z = c; g.box((x - r, y - r, z - 3), (x + r, y + r, z), col); rr = np.random.default_rng(seed); n = 46; a = np.linspace(0, 6.283, n, endpoint=False) + rr.uniform(0, 0.1, n)
    d = rr.uniform(0.55, 0.9, n) * r; rx = rr.uniform(70, 150, n); stadt.kugeln(g, x + d * np.cos(a), y + d * np.sin(a), np.full(n, z - 4.0), rx, rx * rr.uniform(0.16, 0.34, n), np.array(huegel), 10, 5)

class Szene:
    name = "k02"; DUR = A1 - A0; out = "k02_damals.mp4"
    LM = (330, 410); LR = 200                                                    # Lupe ueber dem Hof (oben links)
    LM2 = (1560, 560); LR2 = 215                                                 # Lupe rechts (Karte, Stadt, Palast)

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; self.rb = 0.0; T = Wt.T
        orig = KG.licht_misch
        self.zs_w = 0.0; self.zs_k = 0.0
        def misch(R_, nacht, sonne=None):                                        # Rueckblende: Licht kuehler und entsaettigt (nur diese Szene)
            orig(R_, nacht)
            if sonne is not None and self.zs_w > 0:                              # Zeitraffer: Sonnenlauf, weich aus dem festen Morgen heraus und wieder hinein
                a = dict(R_.env); orig(R_, nacht, sonne); b = dict(R_.env); w = self.zs_w; k = self.zs_k
                for k_ in ("sunCol", "skyCol", "gndCol"):                        # je schneller die Tage laufen, desto weicher das Licht (schwache Schatten, kein Flackern)
                    f_ = (1 - 0.45 * k) if k_ == "sunCol" else (1 + 0.55 * k); b[k_] = tuple(v * f_ for v in b[k_])
                e = {}
                for k_ in a:
                    if isinstance(a[k_], tuple): e[k_] = tuple(x + (y - x) * w for x, y in zip(a[k_], b[k_]))
                    else: e[k_] = a[k_] + (b[k_] - a[k_]) * w
                d = np.array(e["sunDir"], float); e["sunDir"] = tuple(d / np.linalg.norm(d)); R_.env = e
            if self.rb > 0:
                for k_ in ("sunCol", "skyCol", "gndCol", "fogCol", "zenith"):
                    c = R_.env[k_]; l = 0.3 * c[0] + 0.55 * c[1] + 0.15 * c[2]; kalt = (l * 0.90, l * 0.98, l * 1.12); R_.env[k_] = tuple(a + (b - a) * 0.62 * self.rb for a, b in zip(c, kalt))
        KG.licht_misch = misch
        # Anschluss an k01: roter Ring auf den Hallendaechern, rote Marken ueber den Soldaten
        B = 30 * ELLE; HS = 25 * ELLE; rg = []
        for a_, b_ in [(NO, NW), (NW, SW), (SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        Rs, Ls = kante(SW, SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)])); self.l_ring = R.lines(rg)
        g = Geo(); sd = S.sold
        for i in range(len(sd)): kisten(g, sd[i:i + 1, 0], sd[i:i + 1, 1], 0.55, 0.55, 0.0, sd[i:i + 1, 2] + 2.3, sd[i:i + 1, 2] + 3.4, (1.0, 0.25, 0.2), 7.0)
        self.m_rm = R.mesh(g)
        g = Geo(); kisten(g, np.zeros(1), np.zeros(1), 0.13, 0.13, 0.0, 0.0, 1.0, (1, 1, 1)); self.li_n = len(g.data()); self.nv = len(S.volk)     # Eckpunkte je Licht (Lichter einzeln loeschen)
        r = np.random.default_rng(5); N, Ln = kante(NW, NO); self._c = {}
        # --- 4 v. Chr.: ANDERE Menge (andere Leute, andere Plaetze), kein Markt in der Koenigshalle, dafuer Staende an der Osthalle
        v = S.volk; k = r.random(len(v)) < 0.86; va = v[k][:, :2] + r.normal(0, 0.55, (int(k.sum()), 2)); Eo, Lo = kante(SO, NO); self.Eo = Eo
        self.st = [(x, 20.0) for x in np.arange(70, Lo - 60, 23.0)]
        for (x, y) in self.st: q = Eo.P(x, y); va = va[np.hypot(va[:, 0] - q[0], va[:, 1] - q[1]) > 4.6]
        self.va = va; self.m_alt = (self.netz_alt(np.ones(len(va), bool)), None, (0.0, 0.0, -1e6))
        # dieselbe Menge in 16 Gruppen (von Norden nach Sueden): waechst im Zeitraffer herein, duennt beim Sturm der Soldaten von Norden her aus
        q0 = np.array(N.P(Ln * 0.42, -36.0)); q1 = np.array(N.P(Ln * 0.42, -150.0)); sd_ = (q1 - q0) / np.linalg.norm(q1 - q0)
        pr_ = (va - q0) @ sd_ + r.normal(0, 45.0, len(va)); self.KG_ = 16; gr_ = np.clip((np.argsort(np.argsort(pr_)) * self.KG_ // len(va)), 0, self.KG_ - 1); self.m_gr = []
        for k_ in range(self.KG_):
            g = Geo(); stadt.figuren(g, va[gr_ == k_, 0], va[gr_ == k_, 1], np.full(int((gr_ == k_).sum()), HOF), np.random.default_rng(200 + k_)); self.m_gr.append(R.mesh(g))
        self.m_st = self.netz_alt(np.zeros(len(va), bool)); g = Geo(); g.box((0, 0, -90), (0.1, 0.1, -89.9), (0, 0, 0)); self.m_nix = (R.mesh(g), None, (0.0, 0.0, -1e6))
        self.va_pr = pr_
        # --- der goldene Adler ueber dem Osttor des inneren Bezirks (Lage am "grossen Tor" angenommen)
        e0 = np.array(T.P(150, 0)); e1 = np.array(T.P(170, 0)); self.ost = (e1 - e0) / np.linalg.norm(e1 - e0); self.ad_ang = math.atan2(self.ost[1], self.ost[0])
        self.ad = (*T.P(157.85, 0), HOF + 18.4); gold = (0.92, 0.70, 0.22); g = Geo()
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.55, 16, 10), innen.sc(0.30, 0.42, 0.85))
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.55, 12, 8), innen.tr(0.12, 0, 0.95) @ innen.sc(0.22, 0.22, 0.26)); innen.limb(g, (0.2, 0, 0.95), (0.52, 0, 0.84), 0.09, 0.01, gold, 8, 0.55)
        for k_ in (-1, 1):
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.55, 16, 8), innen.tr(0.0, k_ * 1.25, 0.42) @ innen.rx(k_ * 0.38) @ innen.sc(0.10, 1.25, 0.50))
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.55, 12, 8), innen.tr(0.0, k_ * 2.1, 0.75) @ innen.rx(k_ * 0.75) @ innen.sc(0.08, 0.75, 0.34))
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, gold, 0.55, 10, 6), innen.tr(0, 0, -0.95) @ innen.sc(0.10, 0.50, 0.34)); self.m_ad = R.mesh(g)
        self.bau_adler()
        # --- Lupe "demanding justice": Stelle im Suedhof
        self.pj = (Wt.jp[0] + 14.0, Wt.jp[1] - 6.0, HOF); self.mj = self.menge_alt(self.pj, 14.0, blick=self.ad, n_max=60, ruf=0.4, frei=(self.pj[0], self.pj[1], 4.6))
        self.bau_rufer()
        # --- 98,0 "the king sent in his soldiers": rote Marken aus der Festung und von den Toren in den Hof
        n = 380; self.ns = n; k = r.choice(len(S.volk), n, replace=False); self.s_dst = S.volk[k][:, :2]
        q = [np.stack(N.P(r.uniform(10, 110, n // 2), np.full(n // 2, -34.0)), 1)]
        Rw, Lw = kante(NW, SW); q.append(np.stack(Rw.P(r.uniform(60, Lw - 80, n - n // 2), np.full(n - n // 2, 22.0)), 1)); self.s_src = np.concatenate(q)
        d = np.linalg.norm(self.s_dst - self.s_src, axis=1); self.s_t0 = 98.0 + 0.9 * r.random(n) + d / 420.0; self.p_rot = KG.Punkte(Wt, n)
        # Lupe: eine Stelle im Nordhof, an der sie hereinstuermen (drei Reihen, im Laufschritt nach Sueden)
        self.ps = (*N.P(Ln * 0.42, -84.0), HOF); q0 = np.array(N.P(Ln * 0.42, -36.0)); q1 = np.array(N.P(Ln * 0.42, -150.0)); self.s_dir = (q1 - q0) / np.linalg.norm(q1 - q0); self.s_q0 = q0
        self.s_ang = math.atan2(self.s_dir[1], self.s_dir[0]); self.ms = self.menge_alt(self.ps, 15.0, blick=q1, n_max=44, gasse=(q0, q1, 3.6))
        self.g_lauf = KG.Geher(Wt, lambda ph: soldat(walk=ph, tempo="jog"), n=10, schritt=2.2, steh=soldat())
        self.bau_tote()
        # --- Kulissen abseits des Modells (nur in der Lupe): Feuer bei Jericho, Marschkolonne, Josephus, Pilatus
        self.bau_feuer(); self.bau_marsch(); self.bau_josephus(); self.bau_pilatus()
        im, px = Wt.karte.bild(35.38, 31.83, 5.6); QS = drei.QS; w_, h_ = 330 * QS, 200 * QS; X0 = (im.size[0] - w_) // 2; Y0 = (im.size[1] - h_) // 2; im = im.crop((X0, Y0, X0 + w_, Y0 + h_)).convert("RGBA"); d_ = ImageDraw.Draw(im)
        P_ = lambda lo, la: (px(lo, la)[0] * QS - X0, px(lo, la)[1] * QS - Y0); a_, b_ = P_(*J), P_(35.44, 31.87); d_.line([a_, b_], fill=(255, 84, 69), width=3 * QS)
        for q_, nm, col, dx in ((a_, "JERUSALEM", (232, 236, 244), -8), (b_, "JERICHO", (255, 84, 69), 10)):
            d_.ellipse((q_[0] - 5 * QS, q_[1] - 5 * QS, q_[0] + 5 * QS, q_[1] + 5 * QS), fill=col); f_ = drei.font("Inter-Bold.otf", 15)
            d_.text((q_[0] + dx * QS, q_[1] + (9 if dx < 0 else -26) * QS), nm, font=f_, fill=col, anchor="ra" if dx < 0 else "la")
        self.im_jer = im
        # --- 121,3: Kreuze an den Strassen vor der Stadt (2 000; aus grossem Abstand, nur als Zeichen)
        g = Geo(); g.box((-0.05, -0.05, 0.0), (0.05, 0.05, 1.0), (1, 1, 1)); g.box((-0.28, -0.05, 0.70), (0.28, 0.05, 0.80), (1, 1, 1))
        kr = []; je = 2000 // 6
        for wi, L in enumerate(stadt.WEGE[:6]):
            P, u = KG.weg(L, 1.0); s = np.linspace(45.0, 1380.0, je + (2000 - 6 * je if wi == 0 else 0)); x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1])
            i = np.clip(np.searchsorted(u, s), 1, len(u) - 1); dd = P[i] - P[i - 1]; dd /= np.maximum(np.linalg.norm(dd, axis=1, keepdims=True), 1e-9)
            sg = np.where(np.arange(len(s)) % 2 == 0, 1.0, -1.0) * (8.0 + 5.0 * (np.arange(len(s)) % 4 >= 2)); x = x - dd[:, 1] * sg; y = y + dd[:, 0] * sg
            kr.append(np.stack([x, y, G.h(x, y) - 0.3, s], 1))
        self.kr = np.concatenate(kr); self.m_kr = R.mesh(g, instances=np.zeros((len(self.kr), 7), np.float32))
        # --- Palast: Platz vor dem Osttor, Terrasse (Lage aus stadt.py; Annahme)
        x0, y0, x1, y1 = stadt.PALAST; self.ter = tuple(stadt.PALAST_TERRASSE); self.hofp = tuple(stadt.PALAST_HOF); pa, pb, pc, pd = stadt.PALAST_PLATZ; zp = self.hofp[2]
        self.pal_m = ((x0 + x1) / 2, (y0 + y1) / 2 + 60, zp + 22)
        hw = [(-108, -100), (-180, -118), (-300, -128), (-436, -160), (-520, -205), (-560, -262), (pc - 4, -300)]
        P, _ = KG.weg(hw, 3.0); self.gehweg = np.concatenate([P, (G.h(P[:, 0], P[:, 1]) + 6.0)[:, None]], 1); self.l_geh = R.lines(self.gehweg)
        # --- Feldzeichen bei Nacht: Kolonne auf der Strasse von der Kueste zum Tor am Palast
        self.fz, self.fz_u = KG.weg([(-1500, 10), (-1200, -60), (-900, -160), (-768, -210)], 2.0); self.p_fz = KG.Punkte(Wt, 80)
        self.g_fz = KG.Geher(Wt, lambda ph: soldat(walk=ph, schild=False, zeichen=True)); self.g_ma = self.g_marsch
        # --- Protest vor Pilatus auf dem Platz: Lichter; einige werden rot (Soldaten in Zivil). In der Lupe: Figuren
        m = 620; self.pr = np.stack([r.uniform(pa + 3, pc - 3, m), r.uniform(pb + 3, pd - 3, m), np.full(m, zp + 2.2)], 1); self.pr_rot = r.random(m) < 0.085
        self.pr_t = 157.7 + 3.6 * r.random(m); self.pr_aus = 162.6 + 1.3 * r.random(m); self.p_pr = KG.Punkte(Wt, m); self.pr_m = (self.hofp[0], self.hofp[1], zp + 3)
        ph = self.hofp; xs = r.uniform(pa + 2, pc - 2, 1500); ys = r.uniform(pb + 2, pd - 2, 1500); keep = []
        for x, y in zip(xs, ys):
            if all((x - a_) ** 2 + (y - b_) ** 2 > 0.85 for a_, b_ in keep): keep.append((x, y))
        keep = np.array(keep); dn = np.hypot(keep[:, 0] - ph[0], keep[:, 1] - ph[1]); fern = keep[dn > 11.0]; nah = keep[dn <= 11.0]
        g = Geo(); stadt.figuren(g, fern[:, 0], fern[:, 1], np.full(len(fern), zp), np.random.default_rng(3)); self.m_prf = R.mesh(g)
        tw = lambda x, y: math.atan2(self.ter[1] - y, self.ter[0] - x); g = Geo(); F = [mensch(i) for i in range(6)] + [mensch(i, ruf=True) for i in range(6)]
        order = np.argsort(np.hypot(nah[:, 0] - ph[0] - 4.7, nah[:, 1] - ph[1] - 1.5)); ziv = set(order[[1, 4, 8, 13, 20]].tolist()); self.ziv = [tuple(nah[i]) for i in ziv]
        for i, (x, y) in enumerate(nah):
            if i not in ziv: innen.put(g, F[int(r.integers(0, 12))], x, y, zp, tw(x, y) + r.normal(0, 0.25))
        self.m_prn = R.mesh(g); dunkel = (0.30, 0.27, 0.25); ga = Geo(); gb = Geo()
        fa = KG.gewandfigur(1.76, (0.50, 0.44, 0.36), bart=(0.2, 0.16, 0.12), mantel=dunkel)
        fb = KG.gewandfigur(1.76, (0.50, 0.44, 0.36), bart=(0.2, 0.16, 0.12), mantel=dunkel, arms=((0.1, 0.3), (2.6, 0.7))); hx, hy, hz = fb.hands[1]
        innen.limb(fb, (hx, hy, hz - 0.10), (hx - 0.12, hy, hz + 0.72), 0.032, 0.065, (0.36, 0.25, 0.15), 8)                                   # der Knueppel
        for j, (x, y) in enumerate(self.ziv):
            k_ = int(np.argmin(np.where((np.hypot(nah[:, 0] - x, nah[:, 1] - y) > 0.3), np.hypot(nah[:, 0] - x, nah[:, 1] - y), 1e9))); w = math.atan2(nah[k_, 1] - y, nah[k_, 0] - x)
            innen.put(ga, fa, x, y, zp, tw(x, y)); innen.put(gb, fb, x, y, zp, w)
        self.m_zva = R.mesh(ga); self.m_zvb = R.mesh(gb)
        g = Geo(); innen.put(g, self.pilatus(False), self.ter[0], self.ter[1], self.ter[2], 0.0); self.m_pil = R.mesh(g)

    # ---------------------------------------------------------------------------------------------------
    def netz_alt(self, maske, mit_staenden=True):
        """Klotz-Menge von 4 v. Chr. (nur die Figuren in maske) und die Staende an der Osthalle."""
        va = self.va[maske]; g = Geo(); stadt.figuren(g, va[:, 0], va[:, 1], np.full(len(va), HOF), np.random.default_rng(99)); Eo = self.Eo
        for i, (x, y) in enumerate(self.st):                                                         # Staende: vier Pfosten, Sonnensegel, Tisch mit Koerben
            c = [(0.62, 0.30, 0.22), (0.70, 0.62, 0.42), (0.36, 0.42, 0.52)][i % 3]
            for dx in (-2.0, 2.0):
                for dy in (-1.3, 1.3): Eo.kiste(g, x + dx - 0.06, y + dy - 0.06, HOF, x + dx + 0.06, y + dy + 0.06, HOF + 2.4, (0.36, 0.27, 0.18))
            Eo.kiste(g, x - 2.25, y - 1.55, HOF + 2.4, x + 2.25, y + 1.55, HOF + 2.48, c); Eo.kiste(g, x - 1.5, y - 0.5, HOF + 0.72, x + 1.5, y + 0.5, HOF + 0.8, (0.48, 0.36, 0.24))
            for dx in (-1.1, -0.4, 0.4, 1.1): Eo.kiste(g, x + dx - 0.22, y - 0.25, HOF + 0.8, x + dx + 0.22, y + 0.25, HOF + 1.0, (0.60, 0.50, 0.30))
        return self.R.mesh(g)

    def menge_alt(self, p, r_nah, blick=None, n_max=44, ruf=0.0, gasse=None):
        """Wie Welt.menge_um, aber mit der Menge von 4 v. Chr.; ruf = Anteil mit erhobener Faust; gasse = (P0, P1, breite) bleibt frei.
        Rueckgabe: (Netz fern, Netz nah, Kreis) fuer bild(menge=…); die Kopfpunkte der Nahen stehen danach in self.koepfe[id]."""
        va = self.va; d = np.hypot(va[:, 0] - p[0], va[:, 1] - p[1]); fern = d > r_nah; nah = ~fern
        if gasse is not None:
            a_, b_, br = gasse; ab = b_ - a_; L = np.linalg.norm(ab); u = np.clip(((va[:, 0] - a_[0]) * ab[0] + (va[:, 1] - a_[1]) * ab[1]) / L ** 2, 0, 1)
            frei = np.hypot(va[:, 0] - a_[0] - u * ab[0], va[:, 1] - a_[1] - u * ab[1]) < br; nah &= ~frei; fern &= ~frei
        idx = np.where(nah)[0]; idx = idx[np.argsort(d[idx])][:n_max]; r = np.random.default_rng(5); bl = p if blick is None else blick; g = Geo(); K = []
        F = [mensch(i) for i in range(6)]; Fr = [mensch(i, ruf=True) for i in range(6)]
        for i in idx:
            w = math.atan2(bl[1] - va[i, 1], bl[0] - va[i, 0]) + r.normal(0, 0.3); k = int(r.integers(0, 6)); ru = r.random() < ruf
            innen.put(g, (Fr if ru else F)[k], va[i, 0], va[i, 1], HOF, w); K.append((va[i, 0], va[i, 1], HOF + 1.78 + 0.03 * k, ru))
        m = (self.netz_alt(fern), self.R.mesh(g) if len(idx) else None, (p[0], p[1], r_nah)); self.koepfe = getattr(self, "koepfe", {}); self.koepfe[id(m)] = K
        return m

    def rauchsaeule(self, c, t, n=70, hoch=55.0):
        """Rauch ueber einem Feuer (Ballen wie beim Altar)."""
        Wt = self.W; R = self.R; n = min(n, Wt.nr); u = (Wt.r_ph[:n] + t / 11.0) % 1.0
        x = c[0] - 16 * u ** 1.5 + Wt.r_xy[:n, 0] * (0.5 + 3 * u); y = c[1] + 5 * u ** 1.5 + Wt.r_xy[:n, 1] * (0.5 + 3 * u); z = c[2] + 2.5 + hoch * u ** 1.05
        rad = (1.6 + 5.0 * u ** 0.8) * Wt.r_g[:n] * np.clip(u / 0.05, 0, 1) * np.clip((1 - u) / 0.3, 0, 1) ** 0.6; gr = (0.16 + 0.34 * u ** 0.7)[:, None] * np.ones(3)[None]
        I = np.zeros((Wt.nr, 7), np.float32); I[:n] = np.concatenate([np.stack([x, y, z, rad], 1), gr], 1); m = R.instances(Wt.m_rk, I)
        R.draw(m, depth_only=True); R.ctx.depth_func = "<="; R.draw(m, alpha=0.62); R.ctx.depth_func = "<"

    def bau_feuer(self):
        """Jericho, 4 v. Chr.: Scheiterhaufen aus der Ferne, Soldaten im Kreis, Zuschauer weit weg. Keine Menschen im Feuer zu sehen."""
        R = self.R; c = self.fe = (7000.0, 0.0, 2600.0); g = Geo(); boden(g, c, (0.66, 0.57, 0.40), seed=2, huegel=(0.58, 0.48, 0.34)); rr = np.random.default_rng(4)
        for k in range(5):                                                                            # Holzstoss, kreuzweise geschichtet
            for j in range(5):
                o_ = -1.8 + 0.9 * j; z0 = c[2] + 0.36 * k
                if k % 2: g.box((c[0] - 2.1, c[1] + o_ - 0.17, z0), (c[0] + 2.1, c[1] + o_ + 0.17, z0 + 0.34), (0.30, 0.21, 0.13))
                else: g.box((c[0] + o_ - 0.17, c[1] - 2.1, z0), (c[0] + o_ + 0.17, c[1] + 2.1, z0 + 0.34), (0.34, 0.24, 0.15))
        a = np.linspace(0, 6.283, 30, endpoint=False); stadt.figuren(g, c[0] + 15 * np.cos(a), c[1] + 15 * np.sin(a), np.full(30, c[2]), rr, rot=True)
        a = rr.uniform(2.2, 5.4, 170); d = rr.uniform(30, 52, 170); stadt.figuren(g, c[0] + d * np.cos(a), c[1] + d * np.sin(a), np.full(170, c[2]), rr)                  # Zuschauer, weit weg
        n = 26; a = rr.uniform(0, 6.283, n); d = rr.uniform(48, 120, n); px = c[0] + d * np.cos(a); py = c[1] + d * np.sin(a); h = rr.uniform(6, 9, n); k_ = np.hypot(px - c[0] - 25, py - c[1] - 61) > 50; px, py, h = px[k_], py[k_], h[k_]; n = len(px)           # Palmen (Jericho, die Palmenstadt)
        kisten(g, px, py, 0.16, 0.16, 0.0, np.full(n, c[2]), c[2] + h, (0.40, 0.31, 0.20)); stadt.kugeln(g, px, py, c[2] + h, np.full(n, 2.7), np.full(n, 1.0), np.array([0.26, 0.40, 0.20]), 9, 4)
        g.box((c[0] - 150, c[1] + 95, c[2]), (c[0] + 40, c[1] + 110, c[2] + 9), (0.82, 0.76, 0.64)); g.box((c[0] - 60, c[1] + 92, c[2]), (c[0] - 30, c[1] + 112, c[2] + 14), (0.84, 0.78, 0.66))   # Mauern des Winterpalasts
        self.m_fe = R.mesh(g); self.m_fl = []
        for v_ in range(4):
            g = Geo(); r2 = np.random.default_rng(20 + v_)
            for k in range(16):
                x, y = r2.uniform(-1.6, 1.6, 2); h = r2.uniform(2.0, 5.2) * (1 - 0.18 * math.hypot(x, y)); col = [(1.0, 0.45, 0.10), (1.0, 0.62, 0.16), (1.0, 0.80, 0.30)][k % 3]
                innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 3.2, 10, 6), innen.tr(c[0] + x, c[1] + y, c[2] + 1.6 + h / 2) @ innen.sc(0.55, 0.55, h / 2))
            self.m_fl.append(R.mesh(g))

    def bau_marsch(self):
        """Die Legionen auf dem Marsch nach Sueden (Kuestenstrasse; Landschaft frei gebaut)."""
        R = self.R; c = self.ma = (7000.0, 4000.0, 2600.0); g = Geo(); boden(g, c, (0.52, 0.50, 0.32), seed=5, huegel=(0.44, 0.44, 0.28)); rr = np.random.default_rng(6)
        g.box((c[0] - 600, c[1] - 3.2, c[2]), (c[0] + 600, c[1] + 3.2, c[2] + 0.06), (0.70, 0.64, 0.50))
        n = 60; x = c[0] + rr.uniform(-160, 160, n); y = c[1] + rr.choice([-1, 1], n) * rr.uniform(9, 90, n); kisten(g, x, y, 0.14, 0.14, 0.0, np.full(n, c[2]), np.full(n, c[2] + 2.2), (0.36, 0.28, 0.2))
        stadt.kugeln(g, x, y, np.full(n, c[2] + 3.4), np.full(n, 2.0), np.full(n, 1.7), np.array([0.34, 0.42, 0.24]), 8, 4)
        self.m_ma = R.mesh(g); self.g_marsch = KG.Geher(self.W, lambda ph: soldat(walk=ph))

    def bau_josephus(self):
        """Josephus schreibt (Rom, um 75–94 n. Chr.). Zimmer und Geraet frei gestaltet."""
        R = self.R; c = self.jo = (-7000.0, 0.0, 2600.0); g = Geo(); boden(g, (c[0], c[1], c[2] - 0.4), (0.50, 0.44, 0.34), seed=7)
        innen.put(g, innen.room(w=4.6, d=3.8, h=2.7, wall=(0.78, 0.70, 0.56), floor=(0.58, 0.44, 0.32), open_=("s", "e"), pattern=None), *c)
        holz = (0.42, 0.29, 0.18); innen.put(g, innen.table(w=1.5, d=0.8, h=0.74, col=holz), c[0] + 2.2, c[1] + 1.85, c[2])
        g.box((c[0] + 1.98, c[1] + 2.40, c[2]), (c[0] + 2.42, c[1] + 2.80, c[2] + 0.44), holz); g.box((c[0] + 1.96, c[1] + 2.38, c[2] + 0.44), (c[0] + 2.44, c[1] + 2.82, c[2] + 0.50), (0.60, 0.22, 0.18))   # Hocker mit Kissen
        zt = c[2] + 0.74; g.box((c[0] + 1.86, c[1] + 1.75, zt), (c[0] + 2.50, c[1] + 2.05, zt + 0.006), (0.90, 0.85, 0.70), 0.12)                      # die Rolle, an der er schreibt
        for x_ in (1.84, 2.52): innen.limb(g, (c[0] + x_, c[1] + 1.72, zt + 0.03), (c[0] + x_, c[1] + 2.08, zt + 0.03), 0.03, 0.03, (0.86, 0.80, 0.64), 10)
        tf = Geo(); tf.revolve([(1e-4, 0.0), (0.04, 0.0), (0.05, 0.035), (0.03, 0.06), (0.02, 0.06)], 12, (0.14, 0.12, 0.12)); innen.put(g, tf, c[0] + 1.72, c[1] + 1.83, zt)             # Tintenfass
        lp = Geo(); lp.revolve([(1e-4, 0.0), (0.05, 0.0), (0.075, 0.025), (0.05, 0.05), (1e-4, 0.05)], 14, (0.62, 0.40, 0.26)); innen.put(g, lp, c[0] + 2.74, c[1] + 1.65, zt)             # Oellampe
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (1.0, 0.78, 0.36), 4.0, 8, 6), innen.tr(c[0] + 2.68, c[1] + 1.65, zt + 0.085) @ innen.sc(0.014, 0.014, 0.035))
        for k in range(3):                                                                            # Regal mit Buchrollen an der Nordwand
            z_ = c[2] + 0.9 + 0.48 * k; g.box((c[0] + 0.5, c[1] + 3.5, z_), (c[0] + 2.0, c[1] + 3.8, z_ + 0.04), holz)
            for j in range(9): innen.limb(g, (c[0] + 0.6 + 0.155 * j, c[1] + 3.5, z_ + 0.09 + 0.02 * ((j + k) % 2)), (c[0] + 0.6 + 0.155 * j, c[1] + 3.78, z_ + 0.09 + 0.02 * ((j + k) % 2)), 0.045, 0.045, (0.84, 0.76, 0.58) if (j + k) % 3 else (0.66, 0.34, 0.24), 10)
        for x_ in (0.5, 2.0): g.box((c[0] + x_ - 0.03, c[1] + 3.5, c[2]), (c[0] + x_ + 0.03, c[1] + 3.8, c[2] + 2.0), holz)
        kb = Geo(); kb.revolve([(0.16, 0.0), (0.20, 0.25), (0.17, 0.42), (0.15, 0.42), (0.17, 0.25), (0.14, 0.02)], 14, (0.55, 0.42, 0.26)); innen.put(g, kb, c[0] + 3.7, c[1] + 3.2, c[2])   # Korb mit Rollen
        for j in range(5): innen.limb(g, (c[0] + 3.62 + 0.04 * j, c[1] + 3.16 + 0.03 * (j % 2), c[2] + 0.1), (c[0] + 3.58 + 0.06 * j, c[1] + 3.2, c[2] + 0.72), 0.04, 0.04, (0.86, 0.80, 0.64), 8)
        self.m_jo = R.mesh(g); self.m_jf = []
        for k in range(4):                                                                            # die Hand wandert ueber die Zeile
            f = KG.gewandfigur(1.70, (0.80, 0.74, 0.62), bart=(0.62, 0.60, 0.56), haar=(0.50, 0.48, 0.45), sitz=0.50, lean=0.16, nod=0.32,
                               reach=((0.44, 0.22, 0.80), (0.42 + 0.01 * (k % 2), -0.20 + 0.09 * k, 0.80)))
            hx, hy, hz = f.hands[1]; innen.limb(f, (hx + 0.03, hy, hz - 0.05), (hx - 0.03, hy - 0.02, hz + 0.12), 0.006, 0.008, (0.30, 0.22, 0.14), 6)   # Schreibrohr
            g = Geo(); innen.put(g, f, c[0] + 2.2, c[1] + 2.6, c[2], -math.pi / 2); self.m_jf.append(R.mesh(g))

    def pilatus(self, sitzt=True):
        """Pilatus (Ritterstand): weisse Tunika mit zwei schmalen Purpurstreifen, Mantel ueber der linken Schulter; bartlos, kurzes Haar."""
        weiss = (0.94, 0.93, 0.88); purpur = (0.42, 0.10, 0.36); mantel = (0.56, 0.13, 0.10)
        if sitzt:
            f = KG.gewandfigur(1.74, weiss, bart=None, haar=(0.26, 0.21, 0.16), sitz=0.48, lean=-0.10, reach=(None, (0.50, -0.30, 0.80)))
            for k in (-1, 1): innen.limb(f, (0.075, k * 0.075, 1.04), (0.145, k * 0.08, 0.60), 0.017, 0.017, purpur, 6)
            innen.add(f, Geo().sphere((0, 0, 0), 1.0, mantel, 0.0, 12, 8), innen.tr(-0.02, 0.17, 1.05) @ innen.sc(0.13, 0.12, 0.09)); innen.add(f, Geo().sphere((0, 0, 0), 1.0, mantel, 0.0, 12, 8), innen.tr(-0.13, 0.10, 0.80) @ innen.sc(0.05, 0.17, 0.30))
        else:
            f = KG.gewandfigur(1.74, weiss, bart=None, haar=(0.26, 0.21, 0.16), arms=((0.05, 0.3), (0.05, 0.3)))
            for k in (-1, 1): innen.limb(f, (0.118, k * 0.07, 1.36), (0.150, k * 0.08, 1.02), 0.012, 0.012, purpur, 6); innen.limb(f, (0.150, k * 0.08, 1.02), (0.232, k * 0.10, 0.10), 0.012, 0.012, purpur, 6)
            innen.add(f, Geo().sphere((0, 0, 0), 1.0, mantel, 0.0, 12, 8), innen.tr(-0.02, 0.17, 1.44) @ innen.sc(0.13, 0.12, 0.09)); innen.add(f, Geo().sphere((0, 0, 0), 1.0, mantel, 0.0, 12, 8), innen.tr(-0.15, 0.08, 0.95) @ innen.sc(0.06, 0.20, 0.52))
        return f

    def bau_pilatus(self):
        """Pilatus im Palast des Herodes: Saeulengang am Garten, Tisch mit Trauben. Einrichtung frei gestaltet."""
        R = self.R; c = self.pi = (-7000.0, 4000.0, 2600.0); g = Geo(); boden(g, (c[0], c[1], c[2] - 0.6), (0.36, 0.44, 0.26), seed=9, huegel=(0.40, 0.44, 0.28)); marm = (0.90, 0.87, 0.80)
        g.box((c[0] - 6, c[1] - 4, c[2] - 0.6), (c[0] + 6, c[1] + 4.5, c[2]), (0.80, 0.76, 0.68))
        for i in range(-6, 6):                                                                        # Plattenboden im Wechsel
            for j in range(-4, 4):
                if (i + j) % 2: g.box((c[0] + i + 0.02, c[1] + j + 0.02, c[2]), (c[0] + i + 0.98, c[1] + j + 0.98, c[2] + 0.006), (0.62, 0.36, 0.30))
        g.box((c[0] - 6, c[1] + 4.0, c[2]), (c[0] + 6, c[1] + 4.5, c[2] + 4.2), (0.72, 0.30, 0.22)); g.box((c[0] - 6, c[1] + 3.96, c[2]), (c[0] + 6, c[1] + 4.0, c[2] + 1.0), (0.24, 0.20, 0.20))   # rote Wand mit dunklem Sockel
        g.box((c[0] - 6.5, c[1] - 4, c[2]), (c[0] - 6, c[1] + 4.5, c[2] + 4.2), (0.86, 0.80, 0.66))
        sl = Geo(); sl.revolve([(0.30, 0.0), (0.30, 0.12), (0.22, 0.16), (0.20, 3.5), (0.28, 3.56), (0.30, 3.8)], 18, marm)
        for x_ in (-5.2, -2.6, 0.0, 2.6, 5.2): innen.put(g, sl, c[0] + x_, c[1] + 2.9, c[2])
        g.box((c[0] - 6, c[1] + 2.5, c[2] + 3.8), (c[0] + 6, c[1] + 4.5, c[2] + 4.3), marm)
        for x_ in (-5.6, 5.6):                                                                        # Kuebel mit Lorbeer
            t_ = Geo(); t_.revolve([(0.22, 0.0), (0.30, 0.5), (0.27, 0.5)], 14, (0.62, 0.38, 0.26)); innen.put(g, t_, c[0] + x_, c[1] - 2.6, c[2]); stadt.kugeln(g, np.array([c[0] + x_]), np.array([c[1] - 2.6]), np.array([c[2] + 1.15]), np.array([0.5]), np.array([0.7]), np.array([0.22, 0.36, 0.20]), 10, 5)
        rr = np.random.default_rng(3); n = 30; x = c[0] + rr.uniform(-40, 40, n); y = c[1] - rr.uniform(9, 60, n)                                      # Garten: Zypressen, Becken
        stadt.kugeln(g, x, y, np.full(n, c[2] + 2.6), np.full(n, 1.0), np.full(n, 3.4), np.array([0.20, 0.32, 0.20]), 8, 5); g.box((c[0] - 5, c[1] - 14, c[2] - 0.55), (c[0] + 5, c[1] - 7, c[2] - 0.5), (0.30, 0.46, 0.56), 0.1)
        # Sessel, Tisch, Schale mit Trauben, Krug, Becher
        px, py = c[0] - 0.3, c[1] + 0.4; holz = (0.40, 0.27, 0.16)
        g.box((px - 0.36, py - 0.30, c[2]), (px + 0.22, py + 0.30, c[2] + 0.42), holz); g.box((px - 0.36, py - 0.30, c[2] + 0.42), (px + 0.22, py + 0.30, c[2] + 0.48), (0.50, 0.14, 0.12)); g.box((px - 0.44, py - 0.30, c[2]), (px - 0.36, py + 0.30, c[2] + 1.02), holz)
        tb = Geo(); tb.revolve([(0.24, 0.0), (0.06, 0.04), (0.05, 0.62), (0.42, 0.66), (0.42, 0.70), (1e-4, 0.70)], 24, marm); tx, ty = px + 0.72, py - 0.42; innen.put(g, tb, tx, ty, c[2])
        sc_ = Geo(); sc_.revolve([(0.07, 0.0), (0.10, 0.02), (0.22, 0.09), (0.21, 0.10), (0.09, 0.035), (1e-4, 0.03)], 20, (0.80, 0.62, 0.26), 0.2); innen.put(g, sc_, tx - 0.05, ty + 0.05, c[2] + 0.70)
        for k in range(26):                                                                           # Trauben
            a = rr.uniform(0, 6.283); d = rr.uniform(0, 0.13); z_ = c[2] + 0.775 + rr.uniform(0, 0.07) * (1 - d / 0.13)
            g.sphere((tx - 0.05 + d * math.cos(a), ty + 0.05 + d * math.sin(a), z_), 0.028, (0.36, 0.12, 0.40) if k % 4 else (0.50, 0.62, 0.24), 0.0, 8, 5)
        kr = Geo(); kr.revolve(innen._chaikin([(0.05, 0.0), (0.10, 0.08), (0.09, 0.20), (0.035, 0.27), (0.045, 0.32)], 1), 16, (0.70, 0.70, 0.74)); innen.put(g, kr, tx + 0.20, ty - 0.16, c[2] + 0.70)
        be = Geo(); be.revolve([(0.025, 0.0), (0.012, 0.04), (0.04, 0.09), (0.045, 0.13)], 12, (0.80, 0.62, 0.26), 0.2); innen.put(g, be, tx - 0.24, ty - 0.20, c[2] + 0.70)
        innen.put(g, self.pilatus(True), px, py, c[2], -0.35)
        d_ = KG.gewandfigur(1.66, (0.62, 0.56, 0.44), bart=None, haar=(0.14, 0.11, 0.09), arms=((1.2, 0.9), (1.2, 0.9))); hx, hy, hz = d_.hands[1]                 # Diener mit Krug
        k2 = Geo(); k2.revolve(innen._chaikin([(0.05, 0.0), (0.11, 0.09), (0.10, 0.22), (0.04, 0.30), (0.05, 0.35)], 1), 14, (0.66, 0.42, 0.28)); innen.add(d_, k2, innen.tr(hx + 0.02, 0.0, hz - 0.10))
        innen.put(g, d_, px + 1.15, py + 1.55, c[2], math.pi + 0.9)
        self.m_pi = R.mesh(g)

    # ---------------------------------------------------------------------------------------------------
    def landkarte(self, o, ta):
        """104,8–121,3: Aufstand im Land, Varus mit den Legionen aus Syrien, Sepphoris, Jerusalem."""
        ka = pulse(ta, 104.6, 121.9, 0.7, 0.7)
        if ka <= 0: return 0.0
        mi = lambda A, B, u: [a + (b - a) * u for a, b in zip(A, B)]
        V0 = (35.2, 32.05, 4.4); V1 = (36.3, 34.0, 12.5); V2 = (35.35, 32.35, 5.0)
        v = mi(V0, V1, ease(ramp(ta, 108.5, 109.7))); v = mi(v, V2, ease(ramp(ta, 112.3, 113.6)))
        im, px = self.W.karte.bild(*v); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        def ort(lo, la, name, a, col=TEXT, size=24, dx=14, dy=-30, anchor="l", r=5):
            q = px(lo, la); o.dot(q, r, col, a)
            if name: o.text((q[0] + dx, q[1] + dy), name, "Inter-Bold.otf", size, col, a, anchor, 2.5)
        # 106,7 "the whole country rose up": Brandherde (Josephus: Jericho, Sepphoris, Emmaus, Peraea, Idumaea, Jerusalem)
        herde = [(35.23, 31.78), (35.44, 31.87), (35.28, 32.75), (34.99, 31.84), (35.66, 31.83), (35.02, 31.42), (35.10, 31.53), (35.19, 32.28), (35.50, 32.50), (34.85, 32.05), (35.57, 32.80), (35.30, 32.05)]
        for i, (lo, la) in enumerate(herde):
            t0 = 106.7 + 0.1 * i; a = ka * ramp(ta, t0, t0 + 0.3) * (1 - 0.75 * ramp(ta, 112.6, 113.6)); q = px(lo, la)
            o.dot(q, 5.5 + 9 * pulse(ta, t0, t0 + 0.9, 0.2, 0.7), AMBER, a * 0.35); o.dot(q, 5.0, AMBER, a)
        a = ka * ramp(ta, 105.0, 105.5) * (1 - ramp(ta, 108.5, 109.2)); q = px(35.3, 31.2); o.text((q[0], q[1]), "JUDAEA", "Inter-Bold.otf", 34, TEXT_DIM, a, "m", 8.0)
        q = px(35.3, 32.95); o.text((q[0] + 40, q[1] - 34), "GALILEE", "Inter-Bold.otf", 28, TEXT_DIM, ka * ramp(ta, 105.0, 105.5) * (1 - ramp(ta, 108.5, 109.2)) + ka * ramp(ta, 113.0, 113.5), "l", 6.0)
        # 108,9 "Rome itself arrived with legions from Syria": rote Linie Antiochia – Kueste – Ptolemais (bis 112,6)
        k1 = [(36.16, 36.2), (35.85, 35.5), (35.9, 34.6), (35.55, 33.9), (35.25, 33.27), (35.08, 32.93)]
        k2 = [(35.08, 32.93), (35.18, 32.84), (35.28, 32.75)]; k3 = [(35.08, 32.93), (35.12, 32.62), (35.19, 32.28), (35.17, 32.07), (35.05, 31.95), (34.99, 31.84), (35.12, 31.80), J]   # Ptolemais - Samaria (verschont) - Arus/Sappho - Emmaus - Jerusalem (Ant. 17.286-295)
        P1 = KG.glatt([px(*q) for q in k1]); P2 = [px(*q) for q in k2]; P3 = KG.glatt([px(*q) for q in k3], 2)
        u1, u2, u3 = ease(ramp(ta, 109.6, 112.7)), ramp(ta, 113.3, 114.3), ease(ramp(ta, 117.6, 120.8))
        KG.strich(o, P1, u1, RED, 4.0, ka); KG.strich(o, P2, u2, RED, 4.0, ka); KG.strich(o, P3, u3, RED, 4.0, ka)
        def kopf(P, u):                                                          # Spitze der Kolonne auf dem Linienzug
            P = np.asarray(P, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); return (float(np.interp(u * L[-1], L, P[:, 0])), float(np.interp(u * L[-1], L, P[:, 1])))
        self.kopf_px = kopf(P3, u3) if u3 > 0 else kopf(P2, u2) if u2 > 0 else kopf(P1, u1)
        if ta >= 109.6: o.dot(self.kopf_px, 15 + 3 * math.sin(ta * 7), RED, ka * 0.30); o.dot(self.kopf_px, 8, RED, ka); o.dot(self.kopf_px, 3.5, (255, 236, 220), ka)
        ort(35.08, 32.93, "PTOLEMAIS", ka * ramp(ta, 112.3, 112.8), TEXT, 20, dx=-14, dy=-12, anchor="r", r=4)
        ort(35.19, 32.28, "SAMARIA", ka * ramp(ta, 118.3, 118.7), TEXT, 20, dx=16, dy=-12, r=4); q = px(35.19, 32.28); o.text((q[0] + 18, q[1] + 16), "spared", "Inter-Medium.otf", 17, TEXT_DIM, ka * ramp(ta, 118.3, 118.7), "l", 0.8)
        ort(34.99, 31.84, "EMMAUS", ka * ramp(ta, 119.6, 120.0), RED, 20, dx=-14, dy=-12, anchor="r", r=4); q = px(34.99, 31.84); o.text((q[0] - 16, q[1] + 16), "burned", "Inter-Medium.otf", 17, TEXT_DIM, ka * ramp(ta, 119.6, 120.0), "r", 0.8)
        a = ka * ramp(ta, 109.3, 109.7); ort(36.16, 36.2, "ANTIOCH", a, RED, 24, dx=16, dy=-34, r=7)
        q = px(37.3, 35.3); o.text(q, "SYRIA", "Inter-Bold.otf", 40, RED, a * (1 - ramp(ta, 112.3, 112.9)), "m", 10.0)
        q = px(36.16, 36.2); o.text((q[0] + 18, q[1] + 6), "Varus, governor of Syria", "Inter-Medium.otf", 19, RED, a * (1 - ramp(ta, 112.3, 112.9)), "l", 0.8)
        o.text((q[0] + 18, q[1] + 32), "2 legions + cavalry and auxiliaries", "Inter-Bold.otf", 19, TEXT, a * ramp(ta, 110.3, 110.8) * (1 - ramp(ta, 112.3, 112.9)), "l", 0.8)
        # 112,9 "in Galilee they burned an entire city": Sepphoris
        a = ka * ramp(ta, 114.1, 114.5); q = px(35.28, 32.75); gl = pulse(ta, 114.2, 118.6, 0.4, 1.5)
        o.dot(q, 10 + 16 * gl * (0.8 + 0.2 * math.sin(ta * 9)), RED, a * 0.30); o.dot(q, 7, RED, a)
        o.text((q[0] + 24, q[1] - 16), "SEPPHORIS", "Inter-Bold.otf", 30, RED, a, "l", 2.5); o.text((q[0] + 26, q[1] + 24), "burned  ·  its people sold as slaves", "Inter-Medium.otf", 19, TEXT, a * ramp(ta, 116.0, 116.5), "l", 0.8)
        a = ka * ramp(ta, 105.0, 105.5) * (1 - ramp(ta, 108.5, 109.2)) + ka * ramp(ta, 113.0, 113.5); ort(*J, "JERUSALEM", a, RED if ta >= 120.8 else TEXT, 28, dx=18, dy=-8, r=6 + 3 * ramp(ta, 120.6, 121.0))
        o.text((96, 1000), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC  ·  4 BC, AFTER JOSEPHUS, ANTIQUITIES 17.286–295", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)
        return ka

    def kamera(self, ta):
        if ta < 110.0: return campath([(85.3, (40, -20, 44, 430, 307, 36, 36)), (110.0, (40, -5, 44, 500, 317, 40, 36))], ta)          # Hof (ab 104,6 unter der Landkarte)
        return KG.fahrt([(110.0, (-480, 230, 30, 1300, 345, 43, 36)), (121.3, (-480, 230, 30, 1300, 345, 43, 36)), (132.0, (-540, 60, 30, 1050, 338, 41, 36)),
                         (139.5, (-330, -210, 40, 1350, 340, 41, 36)), (145.5, (-400, -270, 45, 880, 333, 35, 36)), (150.3, (-640, -300, 50, 560, 304, 31, 36)),
                         (155.2, (-690, -330, 48, 500, 312, 35, 36)), (164.5, (-682, -372, 46, 400, 322, 40, 36))], ta)

    def lupen(self, t, ta):
        """Alle Lupenbilder dieses Bildes (VOR dem Hauptbild rendern). Rueckgabe: dict name -> (alpha, bild, kamera)."""
        Wt = self.W; R = self.R; L = {}; rb = self.rb
        def zeig(name, a, cam, extra=None, **kw):
            if a > 0.004: L[name] = (a, Wt.lupenbild(cam, t, extra=extra, kaiphas=False, **kw), cam)
        # 91,5 "demanding justice": mitten in der Menge von damals
        cam = KG.lupencam(self.pj, az_von((self.pj[0] - self.ad[0], self.pj[1] - self.ad[1])) + 28 - 5 * ramp(ta, 91.5, 94.5), 13.0, 11.5, 1.15, 30)
        zeig("recht", pulse(ta, 91.5, 94.45, 0.3, 0.25), cam, menge=self.mj, dk=0.85)
        # 94,4 der goldene Adler am Tor
        cam = KG.lupencam((self.ad[0], self.ad[1], HOF + 3.0), az_von(-self.ost) + 16, -16.0, 25.0 - 2 * ramp(ta, 94.4, 96.2), 12.5, 44)
        zeig("adler", pulse(ta, 94.45, 96.15, 0.25, 0.25), cam, menge=self.m_alt, dk=0.9, extra=lambda h_: self.adler(ta, h_))
        # 96,1 das Feuer bei Jericho (aus der Ferne)
        c = self.fe; cam = KG.lupencam(c, 22 + 3 * ramp(ta, 96.0, 98.3), 7.0, 66.0, 3.5, 30)
        def feuer(h_):
            h_(1.0); R.draw(self.m_fe); R.draw(self.m_fl[int(ta * 9) % 4], emis=1.0, glow=(0.25, 0.08, 0.0)); R.draw(self.m_fl[int(ta * 9 + 2) % 4], M=innen.place(c[0], c[1], c[2] + 0.2, 1.3) @ innen.sc(0.8, 0.8, 0.75) @ innen.tr(-c[0], -c[1], -c[2])); self.rauchsaeule(c, t)
        zeig("feuer", pulse(ta, 96.15, 98.25, 0.25, 0.3), cam, volk=False, extra=feuer)
        # 98,2 die Soldaten stuermen herein / 100,7 der Hof danach
        ps = self.ps; cam = KG.lupencam(ps, az_von(-self.s_dir) + 30, 11.0, 11.5, 1.1, 32)
        def sturm(h_):
            h_(2.3)
            for j in range(15):
                lat = (j % 3 - 1) * 1.45; s_ = 42.0 + 6.5 * (ta - 98.2) - 2.6 * (j // 3) - 0.5 * (j % 3)
                if s_ < 0: continue
                q = self.s_q0 + self.s_dir * s_ + np.array([-self.s_dir[1], self.s_dir[0]]) * lat; self.g_lauf.draw(q[0], q[1], HOF, self.s_ang, s_ + 0.7 * (j % 3))
            h_(1.0)
        zeig("sturm", pulse(ta, 98.2, 100.65, 0.25, 0.25), cam, menge=self.ms, dk=0.85, extra=sturm)
        zeig("tote", pulse(ta, 100.7, 104.4, 0.3, 0.4), KG.lupencam(ps, az_von(-self.s_dir) + 30 + 4 * ramp(ta, 100.7, 104.4), 16.0, 19.0, 0.6, 30), menge=self.mt, dk=0.55, vk=0.6, extra=lambda h_: (h_(0.9), R.draw(self.m_tot), h_(1.0)))
        # 109,9 die Legionen auf dem Marsch (Kulisse)
        c = self.ma; x0 = c[0] - 10 + 1.35 * (ta - 109.0); cam = KG.lupencam((x0 - 7.5, c[1], c[2]), 298, 9.0, 15.0, 1.2, 30)
        def marsch(h_):
            h_(1.0); R.draw(self.m_ma); h_(1.5); self.g_fz.draw(x0 + 2.2, c[1], c[2] + 0.06, 0.0, x0)
            for j in range(48): self.g_marsch.draw(x0 - 1.9 * (j // 3), c[1] + (j % 3 - 1) * 1.25, c[2] + 0.06, 0.0, x0 + 0.23 * (j % 3) + 0.11 * (j // 3 % 2))
            h_(1.0)
        zeig("marsch", pulse(ta, 109.9, 113.0, 0.3, 0.3), cam, volk=False, extra=marsch)
        # 133,8 Josephus schreibt
        c = self.jo; cam = KG.lupencam((c[0] + 2.2, c[1] + 2.25, c[2]), 318 + 10 * ramp(ta, 133.6, 139.0), 13.0, 5.8, 1.0, 30)
        zeig("jos", pulse(ta, 133.7, 138.9, 0.35, 0.4), cam, volk=False, extra=lambda h_: (h_(1.25), R.draw(self.m_jo), R.draw(self.m_jf[int(abs(math.sin(ta * 1.1)) * 3.99)]), h_(1.0)))
        # 142,9 Pilatus im Palast
        c = self.pi; cam = KG.lupencam((c[0] + 0.05, c[1] + 0.15, c[2]), 296 + 8 * ramp(ta, 142.9, 149.9), 15.0, 4.7, 0.92, 30)
        zeig("pil", pulse(ta, 142.9, 149.9, 0.4, 0.5), cam, volk=False, extra=lambda h_: (h_(1.15), R.draw(self.m_pi), h_(1.0)))
        # 151,0 die Feldzeichen (Nacht): Traeger an der Spitze der Kolonne
        if 150.9 < ta < 155.4:
            kopf = self.fz_u[-1] - 250.0 * (1 - ease(ramp(ta, 150.6, 155.0))); q, w = KG.auf_weg(self.fz, kopf - 5.0); G = self.S.G
            cam = KG.lupencam((q[0], q[1], float(G.h(q[0], q[1])) + 0.3), az_von((-math.cos(w), -math.sin(w))) + 33, 7.0, 12.0, 1.5, 30)
            def zeichen(h_):
                h_(3.0 + 2.0 * ramp(ta, 151.5, 153.0))
                for j in range(12):
                    s_ = kopf - 2.2 * (j // 2); q_, w_ = KG.auf_weg(self.fz, s_); lat = (j % 2 - 0.5) * 1.5; x = q_[0] - math.sin(w_) * lat; y = q_[1] + math.cos(w_) * lat
                    (self.g_fz if j < 6 else self.g_marsch).draw(x, y, float(G.h(x, y)) + 0.3, w_, s_ + 0.3 * (j % 2))
                h_(1.0)
            wk = Wt.walker; Wt.walker = lambda t_: wk(t_) * np.array([1, 1, 1, 0, 1, 1, 1.0])               # in der Lupe keine Klotz-Pilger auf der Strasse
            zeig("fz", pulse(ta, 151.0, 155.2, 0.3, 0.3), cam, nacht=0.86 * ramp(ta, 150.3, 152.6) * (1 - ramp(ta, 155.0, 156.4)), extra=zeichen); Wt.walker = wk
        # 156,0 der Protest auf dem Platz; 157,7 Soldaten in Zivil; 160,5 die Knueppel
        ph = self.hofp; cam = KG.lupencam(ph, 252 + 8 * ramp(ta, 156.0, 163.3), 13.0, 15.0, 1.2, 30)
        zeig("prot", pulse(ta, 156.0, 163.2, 0.3, 0.5), cam, extra=lambda h_: self.protest(ta, h_, True))
        return L

    def adler(self, ta, hell):
        R = self.R; u = ease(ramp(ta, 95.05, 95.95)); x, y, z = self.ad; hell(1.3); R.draw(self.m_adm)
        M = innen.place(x + self.ost[0] * (0.25 + 2.4 * u), y + self.ost[1] * (0.25 + 2.4 * u), z - (z - HOF - 4.3) * u * u, self.ad_ang) @ innen.ry(1.75 * u) @ innen.rx(0.5 * u)
        R.draw(self.m_ad, M=M, glow=(0.10, 0.07, 0.0)); hell(1.0)

    def protest(self, ta, hell, nah):
        """Menge auf dem Platz vor dem Palast (am Tag), Pilatus auf der Terrasse; nah = in der Lupe (rote Marken klein ueber den Soldaten in Zivil)."""
        R = self.R; Wt = self.W; k = 1.25 if nah else 1.0; hell(k); R.draw(self.m_prf); R.draw(self.m_pil)
        R.draw(self.m_prn); zp = self.hofp[2]; R.draw(self.m_zvb if ta >= 160.5 else self.m_zva)
        a = ramp(ta, 157.7, 158.2)
        if a > 0:
            for (x, y) in self.ziv: Wt.marke((x, y, zp + 2.10), (0.11 if nah else 0.5) * a, (1.0, 0.06, 0.04), emis=0.7)
        hell(1.0)

    def frame(self, t):
        Wt = self.W; R = self.R; S = self.S; ta = A0 + t; cam = self.kamera(ta)
        self.rb = ramp(ta, 87.2, 89.6) * (1 - ramp(ta, 130.0, 133.0))                                 # Rueckblende 4 v. Chr.
        zr = pulse(ta, 86.6, 89.9, 0.4, 0.5); fl = 0.5 + 0.5 * math.cos(2 * math.pi * 26.0 * ease(ramp(ta, 86.6, 89.9)))     # Zeitraffer rueckwaerts: Tage und Jahre flackern vorbei
        alt = 88.3 <= ta < 110.0                                                                      # die Menge von damals (andere Leute, Staende an der Osthalle)
        sold = 1.0 - ramp(ta, 86.6, 88.2)
        dk = 0.28 + 0.44 * ramp(ta, 88.2, 90.4) - 0.24 * ramp(ta, 92.6, 94.4); vk = 0.22 + 0.78 * ramp(ta, 88.2, 90.4) - 0.6 * ramp(ta, 100.6, 104.0)
        dk = dk * (1 - 0.55 * zr * fl) + 0.25 * zr * (1 - fl); vk = vk * (1 - zr * (1 - fl))
        if ta >= 110.0: dk = 1.0; vk = 1.0; sold = 0.0
        nacht = 0.86 * ramp(ta, 150.3, 152.6) * (1 - ramp(ta, 155.0, 156.4))                         # nur die Feldzeichen bei Nacht; der Protest spielt am Tag
        L = self.lupen(t, ta) if not (104.9 < ta < 109.7 or 113.2 < ta < 121.6) else {}
        if 104.9 < ta < 121.6:                                                                        # unter der Landkarte: kein Stadtbild noetig
            R.begin(cam); hell = Wt.hell
        else:
            hell = Wt.bild(cam, t, dk=dk, vk=vk, sold=sold, nacht=nacht, menge=self.m_alt if alt else None)
            if sold > 0: hell(max(dk, sold)); R.draw(self.m_rm, emis=sold, alpha=min(1.0, sold)); R.line(self.l_ring, ROT, 3.0, sold * 0.9, emis=2.4, depth="vorn", vor=0.01)
            hell(1.0)
            if ta < 110.0:
                if alt: self.adler(ta, hell)
                a = ramp(ta, 92.8, 94.4)                                                               # die Menge (Lichter) – "demanding justice"
                if a > 0:
                    n = int(self.nv * (1 - ramp(ta, 100.4, 104.2) ** 0.8)); R.draw(Wt.m_li, emis=a, count=n * self.li_n)   # 100,3–104: die Lichter gehen aus
                u = np.clip((ta - self.s_t0) / 1.9, 0, 1); u = u * u * (3 - 2 * u); k = u > 0
                if k.any():
                    p = self.s_src[k] + (self.s_dst[k] - self.s_src[k]) * u[k, None]; self.p_rot.draw(np.concatenate([p, np.full((k.sum(), 1), HOF + 1.2)], 1), 1.9, (1.0, 0.22, 0.16), emis=0.8)
            else:
                hell(dk)
                a = 1 - ramp(ta, 129.6, 132.2)                                                         # Kreuze: wachsen von der Stadt aus die Strassen entlang, verblassen bei "today"
                if ta < 132.3:
                    sc = 12.0 * np.array([ramp(ta, 121.5 + s / 1380.0 * 3.6, 122.3 + s / 1380.0 * 3.6) for s in self.kr[:, 3]]); I = np.concatenate([self.kr[:, :3], sc[:, None], np.tile(np.array([[0.13, 0.10, 0.09]]), (len(sc), 1))], 1)
                    R.draw(R.instances(self.m_kr, I), alpha=a)
                if ta >= 155.0: self.protest(ta, hell, False)
                else: R.draw(self.m_pil)
                R.line(self.l_geh, BERN, 4.0, pulse(ta, 145.7, 150.6, 0.3, 0.8), emis=2.2, to=ramp(ta, 145.9, 147.4), depth="vorn", vor=0.02)
                if 150.4 < ta < 156.2:                                                                 # Feldzeichen: Kolonne zieht bei Nacht zum Tor
                    a = pulse(ta, 150.6, 156.0, 0.6, 0.8); kopf = self.fz_u[-1] - 250.0 * (1 - ease(ramp(ta, 150.6, 155.0))); s = kopf - np.arange(80) * 4.0; s = s[s > 0]
                    x = np.interp(s, self.fz_u, self.fz[:, 0]); y = np.interp(s, self.fz_u, self.fz[:, 1]); z = S.G.h(x, y); st = (np.arange(len(s)) % 8 == 0)
                    self.p_fz.draw(np.stack([x, y, z + np.where(st, 9.0, 1.5)], 1), np.where(st, 4.2, 1.8), np.where(st[:, None], np.array([[1.0, 0.20, 0.14]]), np.array([[0.75, 0.16, 0.12]])), emis=a)
                    self.fz_kopf = (float(x[0]), float(y[0]), float(z[0]) + 9.0)
                a = ramp(ta, 155.0, 156.4)
                if a > 0:                                                                              # Protest: Lichter; 157,2 einzelne werden rot; 162,5 die Lichter gehen aus
                    rot = self.pr_rot & (ta >= self.pr_t); an = rot | (ta < self.pr_aus); col = np.where(rot[:, None], np.array([[1.0, 0.20, 0.14]]), np.array([[1.0, 0.72, 0.30]]))
                    gr = np.where(rot, 1.3 + 1.3 * np.clip(1 - (ta - self.pr_t) / 0.8, 0, 1), 0.0); self.p_pr.draw(self.pr[rot], gr[rot], col[rot], emis=0.6 * a) if rot.any() else None   # am Tag: nur die roten Marken (Soldaten in Zivil)
            hell(dk); Wt.schluss(cam, t)

        o = Overlay(cam); kp = Wt.kp; LM, LR, LM2, LR2 = self.LM, self.LR, self.LM2, self.LR2
        # Anschluss an k01 (blendet in der ersten Sekunde aus)
        a = 1 - ramp(ta, 85.3, 86.3)
        if a > 0:
            o.plate((70, 892, 640, 1024), 0.85 * a); o.text((96, 908), "≈ 100,000", "Inter-Bold.otf", 60, AMBER, a, "l", 3.0, shadow=False); o.text((98, 986), "PILGRIMS IN THE CITY FOR THE FESTIVAL", "Inter-Medium.otf", 20, TEXT, a, "l", 2.0, shadow=False)
            KG.schild(o, (-120, 60, HOF + 16), "ROMAN SOLDIERS", a, dx=-70, dy=-130, size=30, fill=RED, sub="right above their heads")
        # Zeitraffer rueckwaerts: die Jahreszahl laeuft sichtbar zurueck (AD 30 … 4 BC)
        if zr > 0:
            j = 30 - int(round(33 * ease(ramp(ta, 86.9, 89.5)))); txt = f"AD {j}" if j >= 1 else f"{1 - j} BC"; o.plate((760, 86, 1160, 232), 0.82 * zr)
            o.text((960, 96), txt, "Inter-Bold.otf", 84, AMBER, zr, "m", 4.0, shadow=False); o.text((960, 196), "◀◀   YEARS EARLIER", "Inter-Medium.otf", 19, TEXT, zr, "m", 3.0, shadow=False)
        # Rueckblende: Jahr statt Wochenuhr
        if ta < 101.0: KG.tafel(o, "≈ 4 BC", "Passover, weeks after the death of King Herod", pulse(ta, 89.6, 101.0, 0.5, 0.3), gross=44)
        else: KG.tafel(o, "≈ 3,000 DEAD", "in the temple court  ·  Passover, 4 BC", pulse(ta, 101.0, 104.7, 0.3, 0.4), gross=44)
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 89.6, 92.4, 0.4, 0.5), dx=110, dy=-90, size=24, fill=AMBER, sub="then a boy", dot=True)
        N, _ = kante(NW, NO); KG.schild(o, (*N.P(170, -120), HOF + 3), "THE KING'S SOLDIERS", pulse(ta, 98.3, 104.6, 0.3, 0.4), dx=120, dy=-150, size=28, fill=RED, sub="sent in by Archelaus, Herod's son")
        self.landkarte(o, ta)
        def lupe(name, mitte, r, anker, col, titel, unter=None, seite="u"):
            if name in L: KG.lupe(o, L[name][1], mitte, r, anker, L[name][0], col, titel, unter, seite=seite)
        lupe("recht", LM, LR, cam.px((self.pj[0], self.pj[1], HOF + 1.5)), AMBER, "“JUSTICE!”", "for the men Herod had put to death")
        if "recht" in L:                                                                              # Sprechblasen in der Lupe: Feuer und Waage
            a_, _, lc = L["recht"]; K = [k_ for k_ in self.koepfe[id(self.mj)] if k_[3]]; n_ = 0
            for i, k_ in enumerate(K):
                q = lpx(lc, LM, LR, k_[:3])
                if q is None or n_ >= 4 or q[1] < LM[1] - LR + 150: continue
                t0 = 91.9 + 0.5 * n_; blase.zeichne_px(o, (q[0], q[1] - 6), "flamme" if n_ % 2 == 0 else "waage", a_ * ramp(ta, t0, t0 + 0.25), "l" if n_ % 2 else "r", 0.62); n_ += 1
        lupe("adler", LM, LR, cam.px(self.ad), AMBER, "THE GOLDEN EAGLE", "cut down from the temple gate")
        lupe("feuer", LM, LR, None, RED, "BURNED ALIVE", "the men and their teacher  ·  Jericho")
        if "feuer" in L:
            a_ = L["feuer"][0]; X, Y = LM[0] + LR + 40, LM[1] - 100; o.plate((X - 5, Y - 5, X + 335, Y + 205), 0.9 * a_); im = self.im_jer
            if a_ < 0.995: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v_: int(v_ * a_)))
            lay = Image.new("RGBA", o.im.size, (0, 0, 0, 0)); lay.paste(im, (int(X * drei.QS), int(Y * drei.QS))); o.im.alpha_composite(lay); o.used = True
        KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 17.149–167  ·  PLACE OF THE BURNING NOT RECORDED", pulse(ta, 94.6, 98.3, 0.3, 0.3), y=862)
        lupe("sturm", LM, LR, cam.px((self.ps[0], self.ps[1], HOF + 1.5)), RED, "INTO THE CROWD")
        lupe("tote", LM, LR, cam.px((self.ps[0], self.ps[1], HOF + 1.5)), RED, "THE COURT, AFTERWARDS")
        lupe("marsch", (1480, 640), 205, getattr(self, "kopf_px", None), RED, "ON THE MARCH SOUTH")
        KG.tafel(o, "2,000 CRUCIFIED", "along the roads into Jerusalem  ·  4 BC", pulse(ta, 124.3, 132.4, 0.3, 0.6), gross=44)
        lupe("jos", LM2, LR2 + 25, None, AMBER, "FLAVIUS JOSEPHUS", "Jewish historian, born AD 37  ·  writing in Rome")
        KG.quelle(o, "JOSEPHUS  ·  JEWISH WAR 2.75  ·  ANTIQUITIES 17.295", pulse(ta, 134.2, 138.9, 0.3, 0.4), y=1040)
        KG.schild(o, self.pal_m, "HEROD'S PALACE", pulse(ta, 146.3, 150.4, 0.3, 0.5), dx=-90, dy=-120, size=28, fill=RED, sub="seat of the Roman governor")
        m = self.gehweg[int(len(self.gehweg) * 0.42)]; KG.schild(o, tuple(m), "10 MIN ON FOOT", pulse(ta, 147.3, 150.4, 0.25, 0.5), dx=70, dy=110, size=28, fill=AMBER, dot=False)
        lupe("pil", (310, 620), 190, cam.px((self.ter[0], self.ter[1], self.ter[2] + 1.6)), RED, "PONTIUS PILATE", "Roman prefect of Judaea, AD 26–36" if ta >= 144.6 else None)
        KG.tafel(o, "THE EMPEROR'S IMAGE, BY NIGHT", "military standards brought into Jerusalem  ·  ≈ AD 26  ·  Josephus, Jewish War 2.169", pulse(ta, 151.3, 155.1, 0.3, 0.3), farbe=RED, gross=34)
        lupe("fz", (1630, 470), 200, cam.px(self.fz_kopf) if hasattr(self, "fz_kopf") else None, RED, "THE STANDARDS", "each bearing the emperor's image")
        KG.tafel(o, "A PROTEST BEFORE PILATE", "Josephus, Jewish War 2.175–177", pulse(ta, 155.5, 164.1, 0.3, 0.3), gross=34)
        lupe("prot", (1630, 470), 200, cam.px(self.pr_m), RED if ta >= 157.9 else AMBER, "SOLDIERS IN PLAIN CLOTHES" if ta >= 157.9 else "THE CROWD BEFORE PILATE", "clubs under their cloaks" if ta >= 160.3 else None)
        ua = (1 - ramp(ta, 86.4, 87.2)) + ramp(ta, 133.6, 134.8) * (1 - ramp(ta, 150.4, 151.4))
        if ta < 104.6 or ta > 121.2: KG.uhr(o, 1, ua, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

if __name__ == "__main__": run(Szene())
