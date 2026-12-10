"""k23 – Schluss (28:36,5–29:36,3). Drehbuch Nr. 58–59: "Suppose it's true …" · das zweite Feuer am See (Joh 21) · der Oelgarten bei Nacht:
die Fackeln kommen, der Weg in die Wueste ist offen, das eine Licht bleibt · langsam zurueck, bis ganz Jerusalem im Bild ist. Abblende.
Gezeigt wird nur, was der Sprecher sagt; die Aussagen des Schlusses sind Glaubensaussagen des Textes und werden nicht als Befund beschriftet.
Anfang: exakt K_22_23 (goldenes Nachmittagslicht, Sonne (255, 22)), keine Blende. Die Sonne geht waehrend der Szene sichtbar unter
(Kamera dreht langsam nach Westen), dann Nacht mit Vollmond. Ende: einzige Abblende des Videos (letzte 2,5 s).
ANNAHMEN / frei gestaltet: Ufer, Boot, Kohlenfeuer mit Fisch und Brot nach Joh 21,9 – Ort am See nicht ueberliefert (Marke am Nordwestufer,
im Bild "site not recorded"); Leute am Feuer im Hof als Klotzfiguren (wie k11/k12, Lage des Hauses = Annahme); Fackelzug durch das Stadttor
im Suedosten (wie k10, Annahme); der Weg nach Osten ist die Strasse ueber den Oelberg Richtung Jericho (stadt.WEGE_LANG[0]) – dahinter
beginnt die judaeische Wueste; Mondstand schematisch (Vollmond gegenueber der Sonne).
python3 code/k23_schluss.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
from stadt import HOF
import k_gemein as KG, innen
from PIL import Image

A0, A1 = 1716.5, 1776.3     # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "... what it actually says." endet 1716,3; Tonspur endet 1776,1
K_22_23 = (0.0, 0.0, 40.0, 1300.0, 82.0, 26.0, 36.0)        # Anfang (Vorgabe): Ziel, Abstand, Azimut, Neigung, Bildwinkel; Sonne (255, 22)
SONNE0 = (255.0, 22.0)
T_K22 = 92.8                                                 # Dauer von k22: Menge und Rauch laufen ohne Sprung weiter (Welt.bild rechnet mit Szenenzeit)
NMAX = 0.60                                                  # Nacht wie k07: 0,6 zwischen Tag und Vollmond, kuehl getoent – das Modell bleibt lesbar
T_KARTE = (1739.8, 1748.7)                                   # Landkarte mit der Lupe "zweites Feuer" (liegt deckend ueber dem Modell)
T_FRAGE = (1746.0, 1746.9, 1747.7)                           # "asked three times: do you love me?"
T_AB = 1773.7                                                # Abblende 1773,7–1776,2
JW = (421.9, 155.9)                                          # der Eine im Hain (Lichtung vor der Presse, wie k10)
WARM = (1.0, 0.62, 0.25)
PF = lambda **kw: KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)   # Petrus wie k12

def trap(u, a=0.14):
    """0..1 mit sanftem Anlauf und Auslauf, dazwischen gleichmaessig (Trapez der Geschwindigkeit)."""
    u = float(np.clip(u, 0, 1)); v = 1.0 / (1.0 - a)
    if u < a: return 0.5 * v * u * u / a
    if u > 1 - a: return 1.0 - 0.5 * v * (1 - u) ** 2 / a
    return 0.5 * v * a + v * (u - a)

def _ufer():
    """Kulisse der Lupe: Ufer am See im Morgenlicht (lokal: x nach Osten, y nach Norden = aufs Wasser). Gibt (Geo, Feuerort) zurueck."""
    g = Geo(); r = np.random.default_rng(5); sand = np.array([0.74, 0.66, 0.52])
    g.quads([[(-80, -60, 0), (80, -60, 0), (80, 7.0, 0), (-80, 7.0, 0)]], tuple(sand))
    for i in range(9):                                                                                   # Uferstreifen: nasser Sand, dann Wasser in Stufen dunkler
        y0 = 7.0 + i * 0.5; c = sand * (0.86 - 0.03 * i) if i < 2 else np.array([0.36, 0.52, 0.60]) * (1.0 - 0.035 * (i - 2))
        g.quads([[(-80, y0, 0.004 * i), (80, y0, 0.004 * i), (80, y0 + 0.5, 0.004 * i), (-80, y0 + 0.5, 0.004 * i)]], tuple(c))
    g.quads([[(-900, 11.5, 0.03), (900, 11.5, 0.03), (900, 1500, 0.03), (-900, 1500, 0.03)]], (0.30, 0.44, 0.54))
    for x0, w, h, c in ((-900, 700, 55, 0.62), (-300, 800, 85, 0.58), (380, 620, 60, 0.64)):             # Hoehen am anderen Ufer (Dunst)
        g.tris([[(x0, 1500, 0), (x0 + w, 1500, 0), (x0 + w * 0.45, 1500, h)]], (0.50 * c, 0.56 * c, 0.72 * c))
    for i in range(46):                                                                                  # Kiesel am Wasser
        x, y = r.uniform(-9, 9), r.uniform(5.2, 7.4); s = r.uniform(0.05, 0.13); c = r.uniform(0.42, 0.62)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (c, c * 0.96, c * 0.9), 0.0, 8, 5), innen.tr(x, y, s * 0.25) @ innen.sc(s * 1.3, s, s * 0.6))
    for i in range(11):                                                                                  # Feuerstelle: Steinkreis, Glut, zwei Fische, daneben Brot
        a = i * 6.283 / 11; c = 0.40 + 0.1 * r.random(); innen.add(g, Geo().sphere((0, 0, 0), 1.0, (c, c * 0.95, c * 0.9), 0.0, 8, 6), innen.tr(0.42 * math.cos(a), 0.42 * math.sin(a), 0.06) @ innen.sc(0.10, 0.09, 0.075))
    for i in range(16):
        a, d = r.uniform(0, 6.283), r.uniform(0, 0.28); gl = r.uniform(1.2, 3.2); innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.9, 0.30, 0.10), gl, 6, 4), innen.tr(d * math.cos(a), d * math.sin(a), 0.05) @ innen.sc(0.07, 0.06, 0.045))
    for dy in (-0.09, 0.10): innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.56, 0.58, 0.60), 0.0, 10, 6), innen.tr(0.02, dy, 0.115) @ innen.sc(0.17, 0.048, 0.022))
    for i, (x, y) in enumerate(((-0.62, -0.50), (-0.44, -0.62), (-0.70, -0.70))): innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.80, 0.64, 0.40), 0.0, 12, 6), innen.tr(x, y, 0.035) @ innen.sc(0.12, 0.12, 0.035))
    B = innen.place(6.6, 6.9, 0.0, 0.55); holz = (0.40, 0.29, 0.19)                                      # Boot, halb auf den Strand gezogen
    for k in range(-6, 7):
        u = k / 6.0; w = 0.95 * (1 - u * u) ** 0.6 + 0.05; innen.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * (0.9 + 0.1 * (k % 2)) for c in holz), 0.0, 10, 6), B @ innen.tr(u * 3.3, 0, 0.38) @ innen.sc(0.36, w, 0.42))
    q = lambda x, y, z: tuple((B @ np.array([x, y, z, 1.0]))[:3])
    innen.limb(g, q(0.3, 0, 0.5), q(0.3, 0, 3.6), 0.055, 0.04, holz, 8); innen.limb(g, q(0.3, -1.3, 3.2), q(0.3, 1.3, 3.35), 0.035, 0.035, holz, 8)
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.58, 0.48), 0.0, 10, 6), innen.tr(3.4, 5.3, 0.12) @ innen.sc(0.7, 0.5, 0.16))   # Netz auf dem Sand
    for i, (x, y, w_) in enumerate(((3.6, 3.4, 2.5), (4.5, 2.6, 2.75), (2.9, 4.4, 2.3))):                # drei der anderen, am Boden bei den Netzen (blau getoent)
        f = KG.gewandfigur(1.68, ((0.50, 0.55, 0.66), (0.42, 0.48, 0.60), (0.56, 0.58, 0.64))[i], bart=(0.22, 0.17, 0.13), kniend="fersen"); innen.put(g, f, x, y, 0.0, w_)
    return g

class Szene:
    name = "k23"; DUR = A1 - A0; out = "k23_schluss.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        kh = stadt.KAIPHAS; self.kh = (kh[0], kh[1], float(G.h(*kh)) + 0.3); kt = stadt.KAIPHAS_TOR; self.kt = (kt[0] + 1.5, kt[1], float(G.h(kt[0], kt[1])) + 0.3)
        r = np.random.default_rng(3); a = np.linspace(0.3, 5.6, 7); self.hofleute = np.stack([self.kh[0] + 2.1 * np.cos(a), self.kh[1] + 2.1 * np.sin(a), np.full(7, self.kh[2])], 1)
        self.p_hof = KG.Punkte(Wt, 8, figur=True); self.p_mk = KG.Punkte(Wt, 40)
        # Fackelzug: stadt.WEG_GETHSEMANE ab dem Stadttor (wie k10)
        Lw = np.array(stadt.WEG_GETHSEMANE[1:] + [JW], float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lw, axis=0), axis=1))]); uf = np.arange(0.0, u[-1], 3.0)
        xf = np.interp(uf, u, Lw[:, 0]); yf = np.interp(uf, u, Lw[:, 1]); zf = np.maximum(np.asarray(stadt.weg_h(G, xf, yf), float), G.h(xf, yf)) + 2.4; self.fw = (uf, xf, yf, zf)
        self.l_fw = R.lines(np.stack([xf, yf, zf], 1)); self.ftj = r.normal(0, 0.7, 40)
        self.jw = (JW[0], JW[1], float(G.h(*JW)) + 2.2)
        # der offene Weg nach Osten: vom Hain auf die Strasse ueber den Oelberg (WEGE_LANG[0]) und weiter bis zum Rand des Gelaendes
        P0 = np.array(stadt.WEGE_LANG[0], float); P0 = P0[P0[:, 0] > 560.0]; Lo = np.concatenate([[JW, (470.0, 150.0)], P0]); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lo, axis=0), axis=1))])
        uo = np.arange(0.0, u[-1], 12.0); xo = np.interp(uo, u, Lo[:, 0]); yo = np.interp(uo, u, Lo[:, 1]); zo = np.maximum(np.asarray(stadt.weg_h(G, xo, yo), float), G.h(xo, yo)) + 3.0
        self.ost = np.stack([xo, yo, zo], 1); self.l_ost = R.lines(self.ost); i = int(np.searchsorted(uo, 330.0)); self.wueste = tuple(self.ost[min(i, len(uo) - 1)])
        self.zt = float(G.h(300, -80)) + 20.0
        # Lupe: das Ufer
        self.m_ufer = R.mesh(_ufer()); g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 6.0, 10, 8); self.m_flamme = R.mesh(g)
        self.fl_o = [(r.uniform(-0.16, 0.16), r.uniform(-0.16, 0.16), r.uniform(0, 6.28), r.uniform(0.7, 1.1)) for _ in range(6)]
        self.m_jesus = R.mesh(KG.jesus_figur(turn=0.0, nod=0.06, reach=(None, (0.50, -0.20, 1.02))))                 # steht am Feuer, die Rechte offen zu ihm hin
        self.m_petrus = [R.mesh(PF(nod=n_)) for n_ in np.linspace(0.42, 0.02, 7)]                                    # Kopf gesenkt -> er sieht auf (in Stufen)
        self.karte = Wt.karte

    # ---------------------------------------------------------------------------------------------------
    def sonne(self, ta):
        return float(np.interp(ta, [A0, 1740.5], [SONNE0[0], 244.0])), float(np.interp(ta, [A0, 1730.5, 1737.0, 1740.5], [SONNE0[1], 4.6, 0.0, -3.0]))

    def kamera(self, ta):
        if ta < 1744.0:
            K = K_22_23; u = (ta - (A0 + 0.3)) / (1737.6 - A0 - 0.3); g = trap(u); kh = self.kh
            p = np.array([K[0] + (-400 - K[0]) * g, K[1] + (-430 - K[1]) * g, K[2] + (62 - K[2]) * g]); d = math.exp(math.log(K[3]) + (math.log(760.0) - math.log(K[3])) * g)
            az = K[4] + (228.0 - K[4]) * g; el = K[5] + (10.0 - K[5]) * ease(ramp(ta, 1721.0, 1732.5))
            v = ease(ramp(ta, 1736.3, 1739.9))                                                        # hinab zum Hof des Hohepriesters
            p = p + (np.array([kh[0], kh[1], kh[2] + 1.0]) - p) * v; d = math.exp(math.log(d) + (math.log(105.0) - math.log(d)) * v)
            return drei.Cam(p, d, az + 5.0 * v, el + 16.0 * v, K[6])
        zt = self.zt                                                                                   # Oelgarten bei Nacht, dann langsam zurueck: ganz Jerusalem
        return KG.fahrt([(1744.0, (300, -80, zt, 640, 14, 37, 38)), (1756.0, (302, -76, zt, 615, 15, 36, 38)), (1764.4, (304, -72, zt, 590, 16, 35, 38)),
                         (1770.4, (130, -100, 40, 1250, 24, 25, 37)), (1776.3, (0, -100, 40, 2000, 32, 18, 36))], ta)

    def uferbild(self, ta):
        """Lupenbild: das zweite Feuer am See (eigene Kulisse; Morgensonne tief aus Osten als Punktlicht mit Schatten)."""
        R = self.R; env, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None
        k = int(np.clip((ta - 1747.7) / 0.9 * 6, 0, 6)); mp = self.m_petrus[k]; Mj = innen.place(-1.25, 0.25, 0.0, 0.0); Mp = innen.place(1.30, 0.20, 0.0, math.pi)
        lc = drei.Cam((0.05, 0.6, 1.02), 9.6 - 1.1 * ease(ramp(ta, 1740.6, 1748.6)), 14.0 - 6.0 * ramp(ta, 1740.6, 1748.6), 6.5, 27.0)
        son = (38.0, -22.0, 11.0); R.lights = [(son, 400.0, (1.15, 0.82, 0.55)), innen.oellicht((0, 0, 0.35), ta, 0.55, 3.2, nr=0)]
        R.shadow(son, [self.m_ufer, (self.m_jesus, Mj), (mp, Mp)], dir=(-38.0, 22.0, -10.0), fov=50.0, soft=0.03, far=90.0)
        R.env = dict(sunDir=(0.86, -0.42, 0.28), sunCol=(0.30, 0.24, 0.18), skyCol=(0.50, 0.54, 0.66), gndCol=(0.30, 0.26, 0.22), stars=0.0, fogCol=(0.93, 0.76, 0.62), zenith=(0.42, 0.56, 0.78))
        R.begin(lc, fog=0.0004, innen=True); R.draw(self.m_ufer); R.draw(self.m_jesus, M=Mj); R.draw(mp, M=Mp)
        for (dx, dy, ph, gr) in self.fl_o:
            h = gr * (0.11 + 0.045 * math.sin(ta * 8.3 + ph) + 0.025 * math.sin(ta * 15.1 + 2 * ph)); R.draw(self.m_flamme, M=innen.tr(dx, dy, 0.10 + h) @ innen.sc(0.045 * gr, 0.045 * gr, h))
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.env, R.lights = env, li; R.shadow(None)
        if hm is not None: R.himmel = hm
        h, w = a.shape[:2]; x0 = (w - h) // 2; return Image.fromarray(a[:, x0:x0 + h].copy())

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; cam = self.kamera(ta); kh = self.kh
        ka = pulse(ta, T_KARTE[0], T_KARTE[1] + 0.7, 0.6, 0.7); L = None
        if ka > 0 and ta >= 1740.5: L = self.uferbild(ta)
        son = self.sonne(ta); leer = ease(ramp(ta, 1724.0, 1735.0))
        wn = ease(ramp(ta, 1732.5, 1741.5)); ws = ease(ramp(ta, 1735.0, 1742.5)); um = ta >= 1738.6; orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):
            orig(R_, 0.0, sonne); a_ = dict(R_.env); hm = dict(R_.himmel)
            if wn > 0:
                orig(R_, NMAX); b_ = dict(R_.env)
                b_["sunCol"] = tuple(c * f for c, f in zip(b_["sunCol"], (0.74, 0.86, 1.10))); b_["skyCol"] = tuple(c * f for c, f in zip(b_["skyCol"], (0.80, 0.92, 1.15)))
                b_["fogCol"] = (0.070, 0.090, 0.150); b_["zenith"] = (0.014, 0.022, 0.055)
                R_.env = {k_: (tuple(x_ + (y_ - x_) * (ws if k_ in ("fogCol", "zenith") else wn) for x_, y_ in zip(a_[k_], b_[k_])) if isinstance(a_[k_], tuple) else a_[k_]) for k_ in a_}
                R_.env["sunCol"] = tuple(c * 0.66 * ease(ramp(ta, 1738.6, 1743.5)) for c in b_["sunCol"]) if um else tuple(c * (1 - ease(ramp(ta, 1732.5, 1738.6))) for c in a_["sunCol"])
                bo = 1.0 + 0.5 * pulse(ta, 1735.0, 1742.5, 3.0, 2.5) + 0.7 * ease(ramp(ta, 1764.4, 1771.0))      # … und die Schlusstotale ist heller (Mondlicht)                                    # beim Wechsel Sonne -> Mond traegt das Himmelslicht
                R_.env["skyCol"] = tuple(c * bo for c in R_.env["skyCol"]); R_.env["gndCol"] = tuple(c * bo for c in R_.env["gndCol"])
                if um: R_.env["sunCol"] = tuple(c * (1.0 + 0.7 * ease(ramp(ta, 1764.4, 1771.0))) for c in R_.env["sunCol"])
                R_.env["sunDir"] = b_["sunDir"] if um else a_["sunDir"]; R_.env["stars"] = max(a_["stars"], ws)
                hm["nacht"] = max(hm["nacht"], 0.85 * ws); R_.himmel = hm
        KG.licht_misch = misch
        try: hell = Wt.bild(cam, t + T_K22, leer=leer, volk=leer < 0.999, wege=1.0 - leer, kaiphas=ta < 1727.0, sonne=son, himmel_=True, fog=0.00016 - 0.00008 * ramp(ta, 1728.0, 1740.0))
        finally: KG.licht_misch = orig
        nacht = R.himmel["nacht"]; eye = np.asarray(cam.eye, float)
        if nacht > 0.05: R.ctx.depth_func = "<="; hell(1.0); R.draw(S.m_licht, emis=1.5 * nacht); R.ctx.depth_func = "<"
        hell(1.0)
        # "Think of Peter at the fire in the courtyard" 1736,4: Kohlenfeuer im Hof, Leute darum, einer in Blau am Rand
        af = ramp(ta, 1735.6, 1737.2) * (1 - ramp(ta, 1741.0, 1742.0))
        if af > 0 and ta < 1744.0:
            d = float(np.linalg.norm(eye - np.array(kh))); gr = float(np.clip(d / 150.0, 1.0, 5.0))
            col = np.array([(0.62, 0.50, 0.38), (0.50, 0.42, 0.34), (0.70, 0.62, 0.50), (0.46, 0.40, 0.36), (0.60, 0.44, 0.32), (0.54, 0.50, 0.44), (0.66, 0.56, 0.42), KG.BLAU])
            P = np.concatenate([self.hofleute, [[kh[0] + 3.3, kh[1] - 2.4, kh[2]]]]); self.p_hof.draw(P, 1.1 * gr * af, col, emis=1.0 + 1.6 * nacht)
            Wt.marke((kh[0], kh[1], kh[2] + 0.5 * gr), (0.9 + 0.12 * math.sin(ta * 9.0) + 0.06 * math.sin(ta * 21.0)) * gr * af, WARM, emis=1.7)
            Wt.marke((kh[0] + 3.3, kh[1] - 2.4, kh[2] + 2.4 * gr), 0.42 * gr * af, KG.BLAU, emis=1.2)
        # der Oelgarten: die Fackeln kommen durch das Tor im Suedosten, der Eine bleibt; der Weg nach Osten ist offen
        if ta >= 1744.0:
            uf, xf, yf, zf = self.fw; kopf = 0.52 * uf[-1] + 1.4 * (ta - 1744.0); Q = []
            for i in range(40):
                s = kopf - 6.0 * (i // 2) + self.ftj[i]
                if s < 2.0: continue
                x = np.interp(s, uf, xf); y = np.interp(s, uf, yf); j = int(np.clip(np.searchsorted(uf, s), 1, len(uf) - 1)); dx, dy = xf[j] - xf[j - 1], yf[j] - yf[j - 1]; dn = max(math.hypot(dx, dy), 1e-9)
                lat = 0.8 if i % 2 else -0.8; fl = 1.0 + 0.16 * math.sin(ta * 8.0 + i * 1.9) + 0.08 * math.sin(ta * 17.0 + i)
                Q.append((x - dy / dn * lat, y + dx / dn * lat, float(np.interp(s, uf, zf)), fl * min(1.0, s / 14.0)))
            Q = np.array(Q); dq = np.linalg.norm(Q[:, :3] - eye[None], axis=1); weit = ease(ramp(ta, 1764.4, 1772.0)); gr = np.clip(dq / 190.0, 0.5, 30.0) * (1.0 + 1.3 * weit)
            R.line(self.l_fw, WARM, 1.6, 0.35, emis=1.2, to=min(1.0, kopf / uf[-1]), depth="vorn", vor=0.02)
            self.p_mk.draw(Q[:, :3], gr * Q[:, 3] * 0.9, WARM, emis=1.5)
            dj = float(np.linalg.norm(eye - np.array(self.jw))); gj = float(np.clip(dj / 150.0, 0.5, 40.0)) * (1.0 + 0.9 * weit); bl = 1.0 + 0.10 * math.sin(ta * 2.1) + 0.5 * pulse(ta, 1763.0, 1766.5, 0.5, 1.5)
            Wt.marke(self.jw, gj * bl, KG.BLAU, emis=1.25)
            ao = pulse(ta, 1752.6, 1764.8, 0.3, 1.2)
            if ao > 0: R.line(self.l_ost, (0.80, 0.86, 1.0), 2.4, 0.85 * ao, emis=1.6, to=ease(ramp(ta, 1752.6, 1755.0)), dash=26.0, depth="vorn", vor=0.02)
        Wt.schluss(cam, t + T_K22, 0.42 * (1 - 0.7 * nacht) * (1 - ramp(ta, 1736.5, 1739.0)))

        o = Overlay(cam)
        KG.tafel(o, "SUPPOSE IT IS TRUE", "what would that mean for you?", pulse(ta, 1717.4, 1723.3, 0.5, 0.6))
        if ta < 1744.0:
            KG.schild(o, (kh[0], kh[1], kh[2] + 6.0), "PETER AT THE FIRE", pulse(ta, 1736.8, 1739.9, 0.5, 0.3), dx=120, dy=-150, size=28, fill=KG.BLAU_T, sub="the high priest's courtyard  ·  Thursday night", dot=False)
        if ka > 0:                                                                                      # Landkarte: von Jerusalem an den See – das zweite Feuer (Joh 21)
            im, px = self.karte.bild(35.62, 32.30, 2.75); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            J = px(35.23, 31.78); Sx = px(35.545, 32.868)
            o.dot(J, 5, TEXT, ka); o.text((J[0] - 16, J[1] - 14), "JERUSALEM", "Inter-Bold.otf", 22, TEXT, ka, "r", 2.5)
            c = px(35.59, 32.80); o.text((c[0] + 46, c[1] + 4), "SEA OF GALILEE", "Inter-Medium.otf", 19, TEXT_DIM, ka * ramp(ta, 1740.9, 1741.5), "l", 2.5)
            KG.strich(o, [J, px(35.45, 32.1), px(35.56, 32.55), Sx], ease(ramp(ta, 1740.1, 1741.6)), KG.BLAU_T, 2.6, ka * 0.9, luecke=7)
            o.dot(Sx, 6.5 + 1.2 * math.sin(ta * 3.0), (255, 168, 70), ka * ramp(ta, 1741.3, 1741.8))
            if L is not None:
                KG.lupe(o, L, (1310, 505), 300, Sx, col=KG.BLAU_T, titel="A SECOND FIRE", unter="by the lake  ·  John 21  ·  site not recorded", seite="u", ein=ease(ramp(ta, 1740.6, 1741.5)) * (1 - ease(ramp(ta, T_KARTE[1] - 0.5, T_KARTE[1] + 0.2))))
            az_ = ramp(ta, 1745.1, 1745.5) * (1 - ramp(ta, T_KARTE[1] - 0.3, T_KARTE[1] + 0.2))          # der Zaehler aus k12 – diesmal die Frage, drei Mal
            if az_ > 0:
                x0, y0 = 70, 880; o.plate((x0, y0, x0 + 400, y0 + 144), 0.85 * az_); o.text((x0 + 26, y0 + 14), "“DO YOU LOVE ME?”", "Inter-Bold.otf", 28, AMBER, az_, "l", 1.5, shadow=False)
                n = sum(ta >= q for q in T_FRAGE)
                for i in range(3):
                    f = ramp(ta, T_FRAGE[i], T_FRAGE[i] + 0.35); cx = x0 + 52 + i * 62; cy = y0 + 98
                    o.dot((cx, cy), 17, (30, 40, 58), az_, outline=(90, 110, 140))
                    if f > 0: o.dot((cx, cy), 17 * (0.6 + 0.4 * f), KG.BLAU_T, az_ * f)
                o.text((x0 + 300, y0 + 78), "%d / 3" % n, "Inter-Bold.otf", 30, AMBER, az_, "m", 1.0, shadow=False)
            KG.quelle(o, "JOHN 21:9–17", ka * ramp(ta, 1741.5, 1742.0))
        if ta >= T_KARTE[1] - 0.2:
            KG.schild(o, (self.jw[0], self.jw[1], self.jw[2] + 10), "THE OLIVE GROVE", pulse(ta, 1749.6, 1755.6, 0.5, 0.6), dx=-150, dy=-130, size=28, fill=KG.BLAU_T, sub="Thursday night", dot=False)
            KG.schild(o, self.wueste, "THE DESERT", pulse(ta, 1753.4, 1759.0, 0.4, 0.7), dx=-70, dy=100, size=28, sub="at his back  ·  the road east")
            uf, xf, yf, zf = self.fw; kopf = 0.52 * uf[-1] + 1.4 * (ta - 1744.0); fk = (float(np.interp(kopf, uf, xf)), float(np.interp(kopf, uf, yf)), float(np.interp(kopf, uf, zf)) + 6)
            KG.schild(o, fk, "THE TORCHES", pulse(ta, 1761.3, 1765.2, 0.35, 0.6), dx=-120, dy=110, size=28, fill=(255, 170, 80), dot=False)
            KG.quelle(o, "MARK 14:41–42  ·  JOHN 18:4", pulse(ta, 1759.4, 1765.0, 0.5, 0.6))
        fade = 1.0 - ease(ramp(ta, T_AB, 1776.15))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=fade)                 # Anfang ohne Blende (k22 endet hier); am Ende die einzige Abblende

if __name__ == "__main__": run(Szene())
