"""k23 – Schluss (28:36,5–29:36,3). Drehbuch Nr. 58–59: "Suppose it's true …" · Petrus am Feuer im Hof und das zweite Feuer am See (Joh 21) ·
der Oelgarten bei Nacht: die Fackeln kommen, der Weg in die Wueste ist offen, er bleibt · langsam zurueck, bis ganz Jerusalem im Bild ist. Abblende.
Gezeigt wird nur, was der Sprecher sagt; die Aussagen des Schlusses sind Glaubensaussagen des Textes und werden nicht als Befund beschriftet.

ABLAUF (Rueckmeldung 5): Anfang im GARTEN VON HEUTE (dieselbe Kulisse und Kamerafahrt wie am Ende von k22: K22.Garten; der Leser hebt bei
"what would that mean for you" den Kopf) – 1723,3–1725,0 Ueberblendung auf Jerusalem im Abendlicht – EINE ruhige Fahrt zur Oberstadt, es wird
Nacht (1728–1741) – 1736,6 Lupe links: das Feuer im Hof (K22.Hof, DENIED 3x, Mk 14,66–72) – 1739,0 Landkarte, 1740,6 Lupe rechts: das Feuer
am See (DO YOU LOVE ME? 3x, Joh 21,15–17): zwei gleich grosse Lupen nebeneinander = die Spiegelung; kein Zaehler – 1749 Oelgarten bei Nacht:
die Fackelkette kommt stetig vom Kidron zum Hain, 1756,6–1766 Lupe AUS SEINER SICHT (ueber die Schulter, dieselben Fackeln am selben Ort),
der Weg nach Osten bleibt als Linie – Rueckzug zur Totale, einzige Abblende des Videos (letzte 2,5 s).

QUELLEN: Mk 14,54.66–72 (Feuer im Hof, drei Leugnungen); Joh 21,9.15–17 (Kohlenfeuer am See, drei Mal "Liebst du mich?"); Joh 18,1–4
(Garten jenseits des Kidron; Laternen, Fackeln; "Jesus wusste alles, was ueber ihn kommen sollte"); Mk 14,42.
ANNAHMEN / frei gestaltet: Garten und Leser von heute; Ufer, Boot, Kohlenfeuer mit Fisch und Brot nach Joh 21,9 – Ort am See nicht
ueberliefert (Marke am Nordwestufer); Lage des Hauses des Hohepriesters = Annahme (im Hauptbild nur der Feuerschein, die Menschen zeigt die
Lupe); Fackelzug durch das Stadttor im Suedosten (wie k10, Annahme), Zahl und Aussehen der Traeger frei (eine Gestalt fuer alle);
ZEITGERAFFT: die Kette legt im Bild rund 6 m/s zurueck (etwa vierfaches Gehtempo), damit das Naeherkommen aus 600 m Abstand zu sehen ist;
der Weg nach Osten ist die Strasse ueber den Oelberg Richtung Jericho (stadt.WEGE_LANG[0]) – dahinter beginnt die judaeische Wueste;
Mondstand schematisch (Vollmond gegenueber der Sonne); wo genau er im Hain stand, ist nicht ueberliefert (Lichtung vor der Presse, wie k10).
python3 code/k23_schluss.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
import k_gemein as KG, innen
import k22_bilanz as K22                                     # der Garten (Anschluss) und der Hof bei Nacht (dieselbe Kulisse wie die BEFORE-Lupe)
from PIL import Image

A0, A1 = 1716.5, 1776.3     # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "... what it actually says." endet 1715,8; Tonspur endet 1776,1
T_K22 = 92.8                                                 # Dauer von k22 (Welt.bild rechnet mit Szenenzeit; Rauch laeuft weiter)
T_STADT = (1723.3, 1725.0)                                   # Ueberblendung Garten -> Jerusalem ("then death wouldn't be the end" 1723,5)
SONNE0 = (252.0, 9.0)
NMAX = 0.60                                                  # Nacht wie k07: 0,6 zwischen Tag und Vollmond, kuehl getoent – das Modell bleibt lesbar
T_KARTE = (1739.0, 1748.7)                                   # Landkarte unter den beiden Lupen
T_AB = 1773.7                                                # Abblende 1773,7–1776,2
JW = (377.6, 138.8)                                          # der Eine im Hain: IM EINGANG des Hains (Joh 18,4: er geht ihnen entgegen) – 45 m westlich der Stelle aus k10; von dort ist der Blick ins Tal frei
WARM = (1.0, 0.62, 0.25)
PF = lambda **kw: KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)   # Petrus wie k12

def _traeger(ph):
    """Fackeltraeger (eine Gestalt fuer alle, frei): dunkles Gewand, die Rechte haelt die Fackel hoch."""
    g = KG.gewandfigur(1.74, (0.34, 0.32, 0.36), kopf=(0.28, 0.26, 0.30), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=ph, reach=(None, (0.30, -0.26, 1.42)))
    innen.limb(g, (0.30, -0.26, 1.30), (0.33, -0.26, 2.02), 0.022, 0.03, (0.30, 0.22, 0.15), 8); return g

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
        # Rueckmeldung 6: zwei Feldterrassen-Mauern des Umlands liefen 43 m und 110 m vor dem Hain QUER ueber den Weg (in der Lupe aus seiner Sicht) – nur in dieser Szene weglassen
        kis = stadt.kisten; ter = stadt.terrassen
        def kis2(g_, cx, cy, hx, hy, ang, z0, z1, col, *a_, **k_):
            cx = np.asarray(cx, float); cy_ = np.asarray(cy, float); m = np.ones(len(cx), bool)
            for (wx, wy, wr) in ((331.0, 125.0, 34.0), (270.0, 30.0, 16.0), (270.0, 55.0, 16.0), (270.0, 80.0, 16.0), (275.0, 102.0, 16.0), (281.0, 120.0, 14.0)): m &= np.hypot(cx - wx, cy_ - wy) > wr
            f = lambda v: (np.asarray(v)[m] if np.ndim(v) >= 1 and len(v) == len(cx) else v)
            return kis(g_, cx[m], f(cy), f(hx), f(hy), f(ang), f(z0), f(z1), f(col), *a_, **k_)
        def ter2(*a_, **k_):
            stadt.kisten = kis2
            try: return ter(*a_, **k_)
            finally: stadt.kisten = kis
        stadt.terrassen = ter2
        try: self.W = Wt = KG.Welt()
        finally: stadt.terrassen = ter
        self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        kh = stadt.KAIPHAS; self.kh = (kh[0], kh[1], float(G.h(*kh)) + 0.3)
        r = np.random.default_rng(3); self.p_mk = KG.Punkte(Wt, 40)
        # Fackelzug: stadt.WEG_GETHSEMANE ab dem Stadttor (wie k10)
        Lw = np.array(stadt.WEG_GETHSEMANE[1:] + [JW], float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lw, axis=0), axis=1))]); uf = np.arange(0.0, u[-1], 3.0)
        xf = np.interp(uf, u, Lw[:, 0]); yf = np.interp(uf, u, Lw[:, 1]); zb = np.maximum(np.asarray(stadt.weg_h(G, xf, yf), float), G.h(xf, yf)); self.fw = (uf, xf, yf, zb + 2.4, zb)
        self.l_fw = R.lines(np.stack([xf, yf, zb + 2.4], 1)); self.ftj = r.normal(0, 0.7, 40)
        self.jb = float(G.h(*JW)); self.jw = (JW[0], JW[1], self.jb + 2.2)
        # der offene Weg nach Osten: vom Hain auf die Strasse ueber den Oelberg (WEGE_LANG[0]) und weiter bis zum Rand des Gelaendes
        P0 = np.array(stadt.WEGE_LANG[0], float); P0 = P0[P0[:, 0] > 560.0]; Lo = np.concatenate([[JW, (470.0, 150.0)], P0]); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lo, axis=0), axis=1))])
        uo = np.arange(0.0, u[-1], 12.0); xo = np.interp(uo, u, Lo[:, 0]); yo = np.interp(uo, u, Lo[:, 1]); zo = np.maximum(np.asarray(stadt.weg_h(G, xo, yo), float), G.h(xo, yo)) + 3.0
        self.ost = np.stack([xo, yo, zo], 1); self.l_ost = R.lines(self.ost); i = int(np.searchsorted(uo, 330.0)); self.wueste = tuple(self.ost[min(i, len(uo) - 1)])
        self.zt = float(G.h(300, -80)) + 20.0
        # Kulissen: Garten (Anschluss an k22), Hof bei Nacht, Ufer
        self.garten = K22.Garten(R); self.hof = K22.Hof(R)
        self.m_ufer = R.mesh(_ufer()); g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 6.0, 10, 8); self.m_flamme = R.mesh(g)
        self.fl_o = [(r.uniform(-0.16, 0.16), r.uniform(-0.16, 0.16), r.uniform(0, 6.28), r.uniform(0.7, 1.1)) for _ in range(6)]
        self.m_jesus = R.mesh(KG.jesus_figur(turn=0.0, nod=0.06, reach=(None, (0.50, -0.20, 1.02))))                 # steht am Feuer, die Rechte offen zu ihm hin
        self.m_petrus = [R.mesh(PF(nod=n_)) for n_ in np.linspace(0.42, 0.02, 7)]                                    # Kopf gesenkt -> er sieht auf (in Stufen)
        self.m_jhain = R.mesh(KG.jesus_figur()); self.traeger = KG.Geher(Wt, _traeger, n=10)                         # im Hain: er steht; die Fackeltraeger gehen
        self.karte = Wt.karte; self._kb = None; self._lh = 1.0

    # ---------------------------------------------------------------------------------------------------
    def sonne(self, ta):
        return float(np.interp(ta, [T_STADT[0], 1740.5], [SONNE0[0], 244.0])), float(np.interp(ta, [T_STADT[0], 1731.0, 1736.3, 1740.5], [SONNE0[1], 3.5, 0.0, -3.5]))

    def kamera(self, ta):
        if ta < 1744.0:                                                                               # EINE ruhige Fahrt: Totale im Abendlicht -> ueber dem Haus des Hohepriesters
            kh = self.kh
            return KG.fahrt([(1722.0, (-440.0, -330.0, 60.0, 1080.0, 61.0, 33.0, 36.0)), (1729.5, (-500.0, -470.0, 62.0, 720.0, 63.0, 33.5, 36.0)),
                             (1737.0, (kh[0], kh[1], kh[2] + 1.0, 300.0, 66.0, 35.0, 36.0)), (1744.0, (kh[0], kh[1], kh[2] + 1.0, 270.0, 68.0, 35.0, 36.0))], ta)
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

    def fackeln(self, ta):
        """Die Fackelkette: (n, 6) = x, y, Boden, Richtung, Bogenlaenge, Flackern. STETIG: rund 6 m/s (zeitgerafft), Kopf 1744 bei 70 % des Wegs."""
        uf, xf, yf, zf, zb = self.fw; kopf = uf[-1] * (0.70 + 0.20 * (ta - 1744.0) / 22.0); Q = []
        for i in range(40):
            s = kopf - 6.0 * (i // 2) + self.ftj[i]
            if s < 2.0 or s > uf[-1] - 7.0: continue
            x = np.interp(s, uf, xf); y = np.interp(s, uf, yf); j = int(np.clip(np.searchsorted(uf, s), 1, len(uf) - 1)); dx, dy = xf[j] - xf[j - 1], yf[j] - yf[j - 1]; dn = max(math.hypot(dx, dy), 1e-9)
            lat = 0.8 if i % 2 else -0.8; fl = 1.0 + 0.16 * math.sin(ta * 8.0 + i * 1.9) + 0.08 * math.sin(ta * 17.0 + i)
            Q.append((x - dy / dn * lat, y + dx / dn * lat, float(np.interp(s, uf, zb)), math.atan2(dy, dx), s, fl * min(1.0, s / 14.0)))
        return np.array(Q), min(kopf, uf[-1] - 7.0)

    def sichtbild(self, ta, t, Q, kopf, kw):
        """Lupe AUS SEINER SICHT: ueber seine Schulter aus dem Hain auf die naeher kommende Fackelkette (dieselben Orte wie im Hauptbild)."""
        R = self.R; w_ = math.radians(233.0); d = np.array([math.sin(w_), math.cos(w_)]); q = np.array([-d[1], d[0]])   # Blick fest nach Westsuedwest: der Weg im Kidrontal, dahinter die Ostmauer des Tempels
        auge = np.array([JW[0] - 5.5 * d[0] + 1.1 * q[0], JW[1] - 5.5 * d[1] + 1.1 * q[1], self.jb + 2.5]); ziel = np.array([JW[0] + 30.0 * d[0] + 1.5 * q[0], JW[1] + 30.0 * d[1] + 1.5 * q[1], self.jb + 1.3])
        v = ziel - auge; lc = drei.Cam(tuple(ziel), float(np.linalg.norm(v)), math.degrees(math.atan2(v[0], v[1])), math.degrees(math.atan2(-v[2], math.hypot(v[0], v[1]))), 35.0)
        def extra(hell):
            hell(1.5); R.draw(self.m_jhain, M=innen.place(JW[0], JW[1], self.jb, math.atan2(d[1], d[0])))
            hell(2.6)
            for (x, y, z, ang, s, fl) in Q: self.traeger.draw(x, y, z, ang, strecke=s)
            hell(1.0)
            if len(Q):
                c, s_ = np.cos(Q[:, 3]), np.sin(Q[:, 3]); P = np.stack([Q[:, 0] + 0.33 * c + 0.26 * s_, Q[:, 1] + 0.33 * s_ - 0.26 * c, Q[:, 2] + 2.06], 1); self.p_mk.draw(P, 0.85 * Q[:, 5], WARM, emis=2.8)
        self._lh = 1.9                                                                                # die Lupe ist heller als das Hauptbild (Mondlicht)
        try: return self.W.lupenbild(lc, t + T_K22, extra=extra, **kw)
        finally: self._lh = 1.0

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; b = ease(ramp(ta, *T_STADT))
        if b <= 0: return self.garten.bild(ta)                                                         # Anfang: der Garten von heute (wie das Ende von k22)
        A = self.garten.bild(ta) if b < 1 else None
        cam = self.kamera(ta); kh = self.kh
        ka = pulse(ta, T_KARTE[0], T_KARTE[1] + 0.7, 0.8, 0.7); LH = LU = LS = None
        aH = ramp(ta, 1736.6, 1737.6) * (1 - ease(ramp(ta, T_KARTE[1] - 0.5, T_KARTE[1] + 0.2))); aU = ease(ramp(ta, 1740.6, 1741.5)) * (1 - ease(ramp(ta, T_KARTE[1] - 0.5, T_KARTE[1] + 0.2)))
        aS = ramp(ta, 1756.6, 1757.6) * (1 - ramp(ta, 1765.2, 1766.2))
        if aH > 0: LH = self.hof.bild(ta, ramp(ta, 1736.6, 1748.7))
        if aU > 0: LU = self.uferbild(ta)
        son = self.sonne(ta)
        wn = ease(ramp(ta, 1728.0, 1741.5)); ws = ease(ramp(ta, 1733.0, 1740.3)); um = ta >= 1738.6; orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):
            orig(R_, 0.0, sonne); a_ = dict(R_.env); hm = dict(R_.himmel)
            if wn > 0:
                orig(R_, NMAX); b_ = dict(R_.env)
                b_["sunCol"] = tuple(c * f for c, f in zip(b_["sunCol"], (0.74, 0.86, 1.10))); b_["skyCol"] = tuple(c * f for c, f in zip(b_["skyCol"], (0.80, 0.92, 1.15)))
                b_["fogCol"] = (0.070, 0.090, 0.150); b_["zenith"] = (0.014, 0.022, 0.055)
                R_.env = {k_: (tuple(x_ + (y_ - x_) * (ws if k_ in ("fogCol", "zenith") else wn) for x_, y_ in zip(a_[k_], b_[k_])) if isinstance(a_[k_], tuple) else a_[k_]) for k_ in a_}
                R_.env["sunCol"] = tuple(c * 0.66 * ease(ramp(ta, 1738.6, 1743.5)) for c in b_["sunCol"]) if um else tuple(c * (1 - ease(ramp(ta, 1728.0, 1738.6))) for c in a_["sunCol"])
                bo = 1.0 + 0.5 * pulse(ta, 1734.0, 1742.5, 4.0, 2.5) + 0.7 * ease(ramp(ta, 1764.4, 1771.0))      # beim Wechsel Sonne -> Mond traegt das Himmelslicht; die Schlusstotale ist heller
                R_.env["skyCol"] = tuple(c * bo for c in R_.env["skyCol"]); R_.env["gndCol"] = tuple(c * bo for c in R_.env["gndCol"])
                if um: R_.env["sunCol"] = tuple(c * (1.0 + 0.7 * ease(ramp(ta, 1764.4, 1771.0))) for c in R_.env["sunCol"])
                R_.env["sunDir"] = b_["sunDir"] if um else a_["sunDir"]; R_.env["stars"] = max(a_["stars"], ws)
                hm["nacht"] = max(hm["nacht"], 0.85 * ws); R_.himmel = hm
                if self._lh != 1.0:
                    for k_ in ("sunCol", "skyCol", "gndCol"): R_.env[k_] = tuple(c * self._lh for c in R_.env[k_])
        kw = dict(leer=1.0, volk=False, wege=0.0, kaiphas=False, sonne=son, himmel_=True, fog=0.00016 - 0.00008 * ramp(ta, 1728.0, 1740.0))   # Abend: Hof und Wege sind leer
        Q = None
        if ta >= 1744.0: Q, kopf = self.fackeln(ta)
        KG.licht_misch = misch
        try:
            if aS > 0: LS = self.sichtbild(ta, t, Q, kopf, kw)
            hell = Wt.bild(cam, t + T_K22, **kw)
        finally: KG.licht_misch = orig
        nacht = R.himmel["nacht"]; eye = np.asarray(cam.eye, float)
        if nacht > 0.05: R.ctx.depth_func = "<="; hell(1.0); R.draw(S.m_licht, emis=1.5 * nacht); R.ctx.depth_func = "<"
        hell(1.0)
        # "Think of Peter at the fire in the courtyard" 1736,4: im Hauptbild nur der Feuerschein im Hof – die Menschen zeigt die Lupe
        af = ramp(ta, 1734.0, 1736.4) * (1 - ramp(ta, 1741.0, 1742.0))
        if af > 0 and ta < 1744.0:
            d = float(np.linalg.norm(eye - np.array(kh))); gr = float(np.clip(d / 150.0, 1.0, 5.0))
            Wt.marke((kh[0], kh[1], kh[2] + 0.5 * gr), (0.9 + 0.12 * math.sin(ta * 9.0) + 0.06 * math.sin(ta * 21.0)) * gr * af, WARM, emis=1.7)
        # der Oelgarten: die Fackeln kommen stetig naeher, der Eine bleibt; der Weg nach Osten ist offen
        if ta >= 1744.0:
            uf = self.fw[0]; dq = np.linalg.norm(np.stack([Q[:, 0], Q[:, 1], Q[:, 2] + 2.4], 1) - eye[None], axis=1); weit = ease(ramp(ta, 1764.4, 1772.0)); gr = np.clip(dq / 190.0, 0.5, 30.0) * (1.0 + 1.3 * weit)
            R.line(self.l_fw, WARM, 2.2, 0.30, emis=1.2, to=min(1.0, kopf / uf[-1]), depth="vorn", vor=0.02)
            self.p_mk.draw(np.stack([Q[:, 0], Q[:, 1], Q[:, 2] + 2.4], 1), gr * Q[:, 5] * 0.9, WARM, emis=1.5)
            dj = float(np.linalg.norm(eye - np.array(self.jw))); gj = float(np.clip(dj / 150.0, 0.5, 40.0)) * (1.0 + 0.9 * weit); bl = 1.0 + 0.10 * math.sin(ta * 2.1) + 0.5 * pulse(ta, 1763.0, 1766.5, 0.5, 1.5)
            Wt.marke(self.jw, gj * bl, KG.BLAU, emis=1.25)
            ao = pulse(ta, 1752.6, 1766.5, 0.3, 1.2)
            if ao > 0: R.line(self.l_ost, (0.80, 0.86, 1.0), 3.0, 0.85 * ao, emis=1.6, to=ease(ramp(ta, 1752.6, 1755.0)), dash=26.0, depth="vorn", vor=0.02)
        Wt.schluss(cam, t + T_K22, 0.42 * (1 - 0.7 * nacht) * (1 - ramp(ta, 1734.5, 1737.5)))

        o = Overlay(cam); BL = KG.BLAU_T
        if ka > 0:                                                                                      # Landkarte: Jerusalem und der See – zwei Feuer
            if self._kb is None: self._kb = self.karte.bild(35.62, 32.30, 2.75)
            im, px = self._kb; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            J = px(35.23, 31.78); Sx = px(35.545, 32.868)
            o.dot(J, 6.5 + 1.2 * math.sin(ta * 3.0 + 1.0), (255, 168, 70), ka); o.text((J[0] + 18, J[1] - 12), "JERUSALEM", "Inter-Bold.otf", 22, TEXT, ka, "l", 2.5)
            c = px(35.59, 32.80); o.text((c[0] + 46, c[1] + 4), "SEA OF GALILEE", "Inter-Medium.otf", 19, TEXT_DIM, ka * ramp(ta, 1740.9, 1741.5), "l", 2.5)
            KG.strich(o, [J, px(35.45, 32.1), px(35.56, 32.55), Sx], ease(ramp(ta, 1739.6, 1741.2)), BL, 2.6, ka * 0.9, luecke=7)
            o.dot(Sx, 6.5 + 1.2 * math.sin(ta * 3.0), (255, 168, 70), ka * ramp(ta, 1741.0, 1741.5))
        if LH is not None:                                                                              # links: das Feuer im Hof
            an = cam.px((kh[0], kh[1], kh[2] + 1.0)); an = (960.0, 540.0) if an is None else an[:2]
            if ka > 0: J = px(35.23, 31.78); an = (an[0] + (J[0] - an[0]) * ka, an[1] + (J[1] - an[1]) * ka)
            KG.lupe(o, LH, (470, 440), 250, an, col=BL, ein=aH)
            self.schrift(o, 470, "DENIED  3×", "Mark 14:66–72", TEXT, aH * ramp(ta, 1737.7, 1738.2))
        if LU is not None:                                                                              # rechts: das zweite Feuer am See – gleiche Bildsprache
            KG.lupe(o, LU, (1450, 440), 250, Sx, col=BL, ein=aU)
            self.schrift(o, 1450, "“DO YOU LOVE ME?”  3×", "John 21:15–17", BL, aU * ramp(ta, 1747.0, 1747.5))   # die ganze Tafel auf einmal, zum Wort "do you love me" 1747,5
        if ta >= T_KARTE[1] - 0.2:
            KG.schild(o, (self.jw[0], self.jw[1], self.jw[2] + 10), "THE OLIVE GROVE", pulse(ta, 1749.6, 1753.2, 0.5, 0.5), dx=-150, dy=-130, size=28, fill=BL, dot=False)
            KG.schild(o, self.wueste, "THE DESERT", pulse(ta, 1753.4, 1758.6, 0.4, 0.7), dx=-70, dy=100, size=28, sub="the road east")
            if LS is not None:
                an = cam.px(self.jw); KG.lupe(o, LS, (1480, 360), 300, None if an is None else an[:2], col=BL, ein=aS)
            KG.quelle(o, "JOHN 18:1–4  ·  MARK 14:42", pulse(ta, 1757.0, 1766.0, 0.5, 0.6))
        fade = 1.0 - ease(ramp(ta, T_AB, 1776.15))
        B = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=fade)                    # am Ende die einzige Abblende des Videos
        if A is None: return B
        return (A.astype(np.float32) * (1 - b) + B.astype(np.float32) * b + 0.5).astype(np.uint8)

    def schrift(self, o, mx, titel, stelle, col, a, nur_platte=False):  # nur_platte: unbenutzt
        """Tafel unter einer Lupe: eine grosse Zeile, darunter klein die Stelle. -> (x links, x rechts) des Textes"""
        w = drei.font("Inter-Bold.otf", 34).getlength(titel) / drei.QS + 1.5 * (len(titel) - 1); x0, x1 = mx - w / 2, mx + w / 2
        if a > 0:
            o.plate((x0 - 30, 716, x1 + 30, 822), 0.88 * a); o.text((mx, 784), stelle, "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 1.0, shadow=False)
            if not nur_platte: o.text((x0, 734), titel, "Inter-Bold.otf", 34, col, a, "l", 1.5, shadow=False)
        return x0, x1

if __name__ == "__main__": run(Szene())
