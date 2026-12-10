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

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; self.rb = 0.0
        orig = KG.licht_misch
        def misch(R_, nacht):                                                    # Rueckblende: Licht kuehler und entsaettigt (nur diese Szene)
            orig(R_, nacht)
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
        # 98,0 "the king sent in his soldiers": rote Marken aus der Festung und von den Toren in den Hof
        r = np.random.default_rng(5); N, Ln = kante(NW, NO); n = 380; self.ns = n
        k = r.choice(len(S.volk), n, replace=False); self.s_dst = S.volk[k]
        q = [np.stack(N.P(r.uniform(10, 110, n // 2), np.full(n // 2, -34.0)), 1)]
        Rw, Lw = kante(NW, SW); q.append(np.stack(Rw.P(r.uniform(60, Lw - 80, n - n // 2), np.full(n - n // 2, 22.0)), 1)); self.s_src = np.concatenate(q)
        d = np.linalg.norm(self.s_dst - self.s_src, axis=1); self.s_t0 = 98.0 + 0.9 * r.random(n) + d / 420.0; self.p_rot = KG.Punkte(Wt, n)
        # 121,3: Kreuze an den Strassen vor der Stadt (2 000; aus grossem Abstand, nur als Zeichen)
        g = Geo(); g.box((-0.05, -0.05, 0.0), (0.05, 0.05, 1.0), (1, 1, 1)); g.box((-0.28, -0.05, 0.70), (0.28, 0.05, 0.80), (1, 1, 1))
        kr = []; je = 2000 // 6
        for wi, L in enumerate(stadt.WEGE[:6]):
            P, u = KG.weg(L, 1.0); s = np.linspace(45.0, 1380.0, je + (2000 - 6 * je if wi == 0 else 0)); x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1])
            i = np.clip(np.searchsorted(u, s), 1, len(u) - 1); dd = P[i] - P[i - 1]; dd /= np.maximum(np.linalg.norm(dd, axis=1, keepdims=True), 1e-9)
            sg = np.where(np.arange(len(s)) % 2 == 0, 1.0, -1.0) * (8.0 + 5.0 * (np.arange(len(s)) % 4 >= 2)); x = x - dd[:, 1] * sg; y = y + dd[:, 0] * sg
            kr.append(np.stack([x, y, G.h(x, y) - 0.3, s], 1))
        self.kr = np.concatenate(kr); self.m_kr = R.mesh(g, instances=np.zeros((len(self.kr), 7), np.float32))
        # Pilatus auf dem Dach des Nordfluegels (Blick nach Osten zum Tempel) – fuer die Lupe
        x0, y0, x1, y1 = stadt.PALAST; zb = float(G.h(-700, -360)) + 1.5; self.zb = zb
        self.pil = (x1 - 16.0, y1 - 82.0, zb + 18.0); g = Geo()
        f = KG.gewandfigur(1.72, (0.93, 0.91, 0.86), bart=None, mantel=(0.62, 0.10, 0.08), haar=(0.24, 0.20, 0.16), guertel=(0.55, 0.42, 0.20), arms=((0.05, 0.3), (0.05, 0.3)))
        innen.put(g, f, *self.pil, math.radians(12)); self.m_pil = R.mesh(g)
        self.pal_m = ((x0 + x1) / 2, y1 - 80, zb + 19)
        hw = [(-108, -100), (-180, -118), (-300, -128), (-436, -160), (-520, -205), (-585, -262), (x1 + 4, -300)]
        P, _ = KG.weg(hw, 3.0); self.gehweg = np.concatenate([P, (G.h(P[:, 0], P[:, 1]) + 6.0)[:, None]], 1); self.l_geh = R.lines(self.gehweg)
        # Feldzeichen bei Nacht: Kolonne auf der Strasse von der Kueste zum Tor am Palast
        self.fz, self.fz_u = KG.weg([(-1500, 10), (-1200, -60), (-900, -160), (-768, -210)], 2.0); self.p_fz = KG.Punkte(Wt, 80)
        # Protest vor Pilatus (im Palastbezirk): Lichter; einige werden rot (Soldaten in Zivil)
        m = 900; self.pr = np.stack([r.uniform(x0 + 16, x1 - 14, m), r.uniform(y0 + 112, y1 - 136, m), np.full(m, zb + 6.8)], 1); self.pr_rot = r.random(m) < 0.085
        self.pr_t = 157.7 + 3.6 * r.random(m); self.pr_aus = 162.6 + 1.3 * r.random(m); self.p_pr = KG.Punkte(Wt, m); self.pr_m = ((x0 + x1) / 2, (y0 + y1) / 2 + 10, zb + 8)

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
        k2 = [(35.08, 32.93), (35.18, 32.84), (35.28, 32.75)]; k3 = [(35.28, 32.75), (35.25, 32.5), (35.19, 32.28), (35.05, 32.05), (34.99, 31.84), (35.12, 31.80), J]
        P1 = KG.glatt([px(*q) for q in k1]); P2 = [px(*q) for q in k2]; P3 = KG.glatt([px(*q) for q in k3], 2)
        KG.strich(o, P1, ease(ramp(ta, 109.6, 112.5)), RED, 4.0, ka); KG.strich(o, P2, ramp(ta, 113.3, 114.3), RED, 4.0, ka); KG.strich(o, P3, ease(ramp(ta, 118.3, 120.8)), RED, 4.0, ka)
        a = ka * ramp(ta, 109.3, 109.7); ort(36.16, 36.2, "ANTIOCH", a, RED, 24, dx=16, dy=-34, r=7)
        q = px(37.3, 35.3); o.text(q, "SYRIA", "Inter-Bold.otf", 40, RED, a * (1 - ramp(ta, 112.3, 112.9)), "m", 10.0)
        q = px(36.16, 36.2); o.text((q[0] + 18, q[1] + 6), "Roman legions under Varus", "Inter-Medium.otf", 19, RED, a * (1 - ramp(ta, 112.3, 112.9)), "l", 0.8)
        # 112,9 "in Galilee they burned an entire city": Sepphoris
        a = ka * ramp(ta, 114.1, 114.5); q = px(35.28, 32.75); gl = pulse(ta, 114.2, 118.6, 0.4, 1.5)
        o.dot(q, 10 + 16 * gl * (0.8 + 0.2 * math.sin(ta * 9)), RED, a * 0.30); o.dot(q, 7, RED, a)
        o.text((q[0] + 24, q[1] - 16), "SEPPHORIS", "Inter-Bold.otf", 30, RED, a, "l", 2.5); o.text((q[0] + 26, q[1] + 24), "burned  ·  its people sold as slaves", "Inter-Medium.otf", 19, TEXT, a * ramp(ta, 116.0, 116.5), "l", 0.8)
        a = ka * ramp(ta, 105.0, 105.5) * (1 - ramp(ta, 108.5, 109.2)) + ka * ramp(ta, 113.0, 113.5); ort(*J, "JERUSALEM", a, RED if ta >= 120.8 else TEXT, 28, dx=18, dy=-8, r=6 + 3 * ramp(ta, 120.6, 121.0))
        o.text((96, 1000), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC  ·  4 BC, AFTER JOSEPHUS", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)
        return ka

    def kamera(self, ta):
        if ta < 110.0: return campath([(85.3, (40, -20, 44, 430, 307, 36, 36)), (110.0, (40, -5, 44, 500, 317, 40, 36))], ta)          # Hof (ab 104,6 unter der Landkarte)
        return KG.fahrt([(110.0, (-480, 230, 30, 1300, 345, 43, 36)), (121.3, (-480, 230, 30, 1300, 345, 43, 36)), (132.0, (-540, 60, 30, 1050, 338, 41, 36)),
                         (139.5, (-330, -210, 40, 1350, 340, 41, 36)), (145.5, (-400, -270, 45, 880, 333, 35, 36)), (150.3, (-640, -300, 50, 560, 304, 31, 36)),
                         (155.2, (-690, -330, 48, 500, 312, 35, 36)), (164.5, (-682, -372, 46, 400, 322, 40, 36))], ta)

    def frame(self, t):
        Wt = self.W; R = self.R; S = self.S; ta = A0 + t; cam = self.kamera(ta)
        self.rb = ramp(ta, 88.2, 90.2) * (1 - ramp(ta, 130.0, 133.0))                                 # Rueckblende 4 v. Chr.
        sold = 1.0 - ramp(ta, 87.0, 89.6)
        dk = 0.28 + 0.44 * ramp(ta, 88.2, 90.4) - 0.24 * ramp(ta, 92.6, 94.4); vk = 0.22 + 0.78 * ramp(ta, 88.2, 90.4) - 0.6 * ramp(ta, 100.6, 104.0)
        if ta >= 110.0: dk = 1.0; vk = 1.0; sold = 0.0
        nacht = 0.86 * ramp(ta, 150.3, 152.6)
        aL = pulse(ta, 142.9, 149.9, 0.4, 0.5); L1 = None
        if aL > 0: L1 = Wt.lupenbild(KG.lupencam(self.pil, 292 + 8 * ramp(ta, 142.9, 149.9), 4.0, 6.4, 1.04), t, extra=lambda h_: (h_(1.5), R.draw(self.m_pil), h_(1.0)), kaiphas=False)
        hell = Wt.bild(cam, t, dk=dk, vk=vk, sold=sold, nacht=nacht)
        if sold > 0: hell(max(dk, sold)); R.draw(self.m_rm, emis=sold, alpha=min(1.0, sold)); R.line(self.l_ring, ROT, 3.0, sold * 0.9, emis=2.4, depth="vorn", vor=0.01)
        hell(1.0)
        if ta < 110.0:
            a = ramp(ta, 92.8, 94.4)                                                                   # die Menge (Lichter) – "demanding justice"
            if a > 0:
                n = int(self.nv * (1 - ramp(ta, 100.4, 104.2) ** 0.8)); R.draw(Wt.m_li, emis=a, count=n * self.li_n)   # 100,3–104: die Lichter gehen aus
            u = np.clip((ta - self.s_t0) / 1.9, 0, 1); u = u * u * (3 - 2 * u); k = u > 0
            if k.any():
                p = self.s_src[k] + (self.s_dst[k] - self.s_src[k]) * u[k, None]; self.p_rot.draw(np.concatenate([p, np.full((k.sum(), 1), HOF + 1.2)], 1), 1.9, (1.0, 0.22, 0.16), emis=0.8)
        else:
            hell(dk)
            a = 1 - ramp(ta, 129.6, 132.2)                                                             # Kreuze: wachsen von der Stadt aus die Strassen entlang, verblassen bei "today"
            if ta < 132.3:
                sc = 12.0 * np.array([ramp(ta, 121.5 + s / 1380.0 * 3.6, 122.3 + s / 1380.0 * 3.6) for s in self.kr[:, 3]]); I = np.concatenate([self.kr[:, :3], sc[:, None], np.tile(np.array([[0.13, 0.10, 0.09]]), (len(sc), 1))], 1)
                R.draw(R.instances(self.m_kr, I), alpha=a)
            R.draw(self.m_pil)
            R.line(self.l_geh, BERN, 4.0, pulse(ta, 145.7, 150.6, 0.3, 0.8), emis=2.2, to=ramp(ta, 145.9, 147.4), depth="vorn", vor=0.02)
            if 150.4 < ta < 156.2:                                                                     # Feldzeichen: Kolonne zieht bei Nacht zum Tor
                a = pulse(ta, 150.6, 156.0, 0.6, 0.8); kopf = self.fz_u[-1] - 250.0 * (1 - ease(ramp(ta, 150.6, 155.0))); s = kopf - np.arange(80) * 4.0; s = s[s > 0]
                x = np.interp(s, self.fz_u, self.fz[:, 0]); y = np.interp(s, self.fz_u, self.fz[:, 1]); z = S.G.h(x, y); st = (np.arange(len(s)) % 8 == 0)
                self.p_fz.draw(np.stack([x, y, z + np.where(st, 9.0, 1.5)], 1), np.where(st, 4.2, 1.8), np.where(st[:, None], np.array([[1.0, 0.20, 0.14]]), np.array([[0.75, 0.16, 0.12]])), emis=a)
            a = ramp(ta, 155.0, 156.4)
            if a > 0:                                                                                  # Protest: Lichter; 157,2 einzelne werden rot; 162,5 die Lichter gehen aus
                rot = self.pr_rot & (ta >= self.pr_t); an = rot | (ta < self.pr_aus); col = np.where(rot[:, None], np.array([[1.0, 0.20, 0.14]]), np.array([[1.0, 0.72, 0.30]]))
                gr = np.where(rot, 1.9 + 1.6 * np.clip(1 - (ta - self.pr_t) / 0.8, 0, 1), 1.15) * an; self.p_pr.draw(self.pr, gr, col, emis=0.5 * a)
        hell(dk); Wt.schluss(cam, t)

        o = Overlay(cam); kp = Wt.kp
        # Anschluss an k01 (blendet in der ersten Sekunde aus)
        a = 1 - ramp(ta, 85.3, 86.3)
        if a > 0:
            o.plate((70, 892, 640, 1024), 0.85 * a); o.text((96, 908), "≈ 100,000", "Inter-Bold.otf", 60, AMBER, a, "l", 3.0, shadow=False); o.text((98, 986), "PILGRIMS IN THE CITY FOR THE FESTIVAL", "Inter-Medium.otf", 20, TEXT, a, "l", 2.0, shadow=False)
            KG.schild(o, (-120, 60, HOF + 16), "ROMAN SOLDIERS", a, dx=-70, dy=-130, size=30, fill=RED, sub="right above their heads")
        # Rueckblende: Jahr statt Wochenuhr
        if ta < 101.0: KG.tafel(o, "≈ 4 BC", "Passover, weeks after the death of King Herod", pulse(ta, 89.6, 101.0, 0.5, 0.3), gross=44)
        else: KG.tafel(o, "≈ 3,000 DEAD", "in the temple court  ·  Passover, 4 BC", pulse(ta, 101.0, 104.7, 0.3, 0.4), gross=44)
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 89.4, 92.4, 0.4, 0.5), dx=110, dy=-90, size=24, fill=AMBER, sub="then a boy", dot=True)
        N, _ = kante(NW, NO); KG.schild(o, (*N.P(70, -150), HOF + 3), "THE KING'S SOLDIERS", pulse(ta, 98.3, 104.6, 0.3, 0.4), dx=-150, dy=-90, size=28, fill=RED, sub="sent in by Archelaus, Herod's son")
        self.landkarte(o, ta)
        KG.tafel(o, "2,000 CRUCIFIED", "along the roads into Jerusalem  ·  4 BC", pulse(ta, 124.3, 132.4, 0.3, 0.6), gross=44)
        KG.tafel(o, "FLAVIUS JOSEPHUS", "Jewish historian, born AD 37  ·  Jewish War 2.75  ·  Antiquities 17.295", pulse(ta, 137.0, 141.6, 0.3, 0.5), gross=36)
        KG.schild(o, self.pal_m, "HEROD'S PALACE", pulse(ta, 146.3, 150.4, 0.3, 0.5), dx=-90, dy=-120, size=28, fill=RED, sub="seat of the Roman governor")
        m = self.gehweg[int(len(self.gehweg) * 0.42)]; KG.schild(o, tuple(m), "10 MIN ON FOOT", pulse(ta, 147.3, 150.4, 0.25, 0.5), dx=70, dy=110, size=28, fill=AMBER, dot=False)
        if L1 is not None: KG.lupe(o, L1, (300, 640), 175, cam.px((self.pil[0], self.pil[1], self.pil[2] + 1.6)), aL, RED, "PONTIUS PILATE", "Roman prefect of Judaea, AD 26–36" if ta >= 144.6 else None, seite="u")
        KG.tafel(o, "THE EMPEROR'S IMAGE, BY NIGHT", "military standards brought into Jerusalem  ·  ≈ AD 26  ·  Josephus, Jewish War 2.169", pulse(ta, 151.3, 155.1, 0.3, 0.3), farbe=RED, gross=34)
        KG.tafel(o, "A PROTEST BEFORE PILATE", "Josephus, Jewish War 2.175–177", pulse(ta, 155.5, 164.1, 0.3, 0.3), gross=34)
        KG.schild(o, self.pr_m, "SOLDIERS IN PLAIN CLOTHES", pulse(ta, 158.0, 164.1, 0.3, 0.3), dx=120, dy=-150, size=28, fill=RED, sub="clubs under their cloaks" if ta >= 160.3 else None, dot=False)
        ua = (1 - ramp(ta, 87.6, 88.8)) + ramp(ta, 133.6, 134.8) * (1 - ramp(ta, 150.4, 151.4))
        if ta < 104.6 or ta > 121.2: KG.uhr(o, 1, ua, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=1 - ramp(ta, 164.1, 164.5))

if __name__ == "__main__": run(Szene())
