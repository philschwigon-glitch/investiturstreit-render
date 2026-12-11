"""k07 – Die Zwickmuehle und der Abend (8:51,6–9:50,5). Drehbuch Nr. 20–21: zwei Moeglichkeiten (festnehmen / gewaehren lassen), Abend:
der Mann geht ueber den Oelberg hinaus (Lk 21,37; Mk 11,11.19), Nacht: Kaiphas allein in seinem Haus (Raum in der Lupe, Gedankenblase), vier Tage.
Die zwei "Optionen" sind ein Gedankenspiel des Sprechers (keine Quelle); Mk 14,1–2 traegt nur "nicht am Fest, sonst Aufruhr". Haus und Zimmer = Annahme.
Beginn OHNE Schnitt nah bei Kaiphas an der Treppenecke (Welt.kp), wie das Ende von k06 (samt blauer Marke ueber Jesus, die dann wegsinkt).
Runde 5: Unterzeilen gestrichen, die den Sprecher wiederholen; der Markt bleibt leer (am selben Tag vertrieben, k06 – Mk 11,15); k08 zeichnet das
Ende dieser Szene als Gast weiter (cam_gast/uhr_gast) – wer hier Schlusskamera, Nachtlicht oder Uhr aendert, muss k08 pruefen.
python3 code/k07_abend.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, TA, SW, SO, Rahmen, kante
import k_gemein as KG, innen, blase
from drei import Geo
from PIL import Image

A0, A1 = 531.6, 590.5       # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

NMAX = 0.60
RW, RD, RH = 7.0, 5.0, 3.0         # Zimmer des Kaiphas (nur in der Lupe; eigenes Bild mit Lampenlicht und Schatten)
SONNE = [(551.9, 84.0, 25.0), (554.2, 150.0, 50.0), (556.4, 215.0, 48.0), (558.6, 250.0, 26.0), (561.5, 264.0, 10.0), (563.6, 269.0, 3.0), (565.2, 272.0, -1.0), (566.8, 275.0, -4.0), (569.2, 277.0, -6.0)]   # (Zeit, Azimut, Hoehe): der Tag vergeht, 564 geht die Sonne im Westen unter

def _welt(p, x, y, z=0.0, ang=0.0): return tuple((innen.place(x, y, z, ang) @ np.array([p[0], p[1], p[2], 1.0]))[:3])

def _raum():
    """Zimmer im Haus des Hohepriesters (Annahme: Oberstadt-Haus – Steinplatten, verputzte Mauern mit Wandnischen, Balkendecke, Tuer,
    Fenster zur Nacht; Liege, Teppich, niedriger Tisch mit Schriftrollen, Oellampen). Gibt (Geo, [Flammenorte]) zurueck."""
    g = innen.raum(RW, RD, RH, offen=("s",), tuer=("n", 3.6, 1.0, 2.1, 0.0), nischen=[("n", 1.5, 0.55, 1.15, 1.75), ("n", 5.7, 0.55, 1.15, 1.75), ("w", 2.6, 0.55, 1.15, 1.75)],
                   fenster=[("e", 2.2, 0.7, 1.35, 2.25)], decke="balken")
    fl = []
    innen.put(g, innen.rug(3.8, 2.0, (0.46, 0.17, 0.14)), 3.3, 2.3, 0.004)
    innen.put(g, innen.kline(2.0, 0.78, 0.42), 1.5, 4.35, 0.0)                                         # Liege unter der Nische an der Rueckwand
    ti = innen.tisch_niedrig(0.95, 0.40); innen.put(g, ti, 5.6, 3.7, 0.0)
    for i, c in enumerate(((0.80, 0.74, 0.58), (0.66, 0.38, 0.24), (0.76, 0.70, 0.54))):               # Schriftrollen auf dem Tisch
        innen.limb(g, (5.42, 3.50 + 0.13 * i, 0.44), (5.74, 3.56 + 0.13 * i, 0.44), 0.032, 0.032, c, 10)
    la = innen.oellampe(); innen.put(g, la, 5.78, 3.92, 0.40, 2.6); fl.append(_welt(la.flamme, 5.78, 3.92, 0.40, 2.6))
    for (x, y) in ((0.75, 3.3), (6.25, 1.3)):                                                          # zwei Lampenstaender aus Bronze
        st = innen.lampenstaender(1.30); innen.put(g, st, x, y, 0.0); fl.append(_welt(st.flamme, x, y, 0.0))
    for i, q in enumerate(g.nischen):                                                                  # in den Nischen: Lampe, Krug, Lampe
        if i == 1: innen.put(g, innen.krug(0.30), q[0], q[1], q[2])
        else: l2 = innen.oellampe(); w_ = -1.57 if i == 0 else 0.0; innen.put(g, l2, q[0], q[1], q[2], w_); fl.append(_welt(l2.flamme, q[0], q[1], q[2], w_))
    innen.put(g, innen.krug(0.42), 6.45, 4.45, 0.0); innen.put(g, innen.krug(0.34, henkel=False), 6.05, 4.55, 0.0)
    return g, fl

def _sym_menge(d, P, linie, s):          # die Menge – in ihrer Mitte der Eine (blau)
    for i, (x, y) in enumerate(((-1.0, 0.42), (-0.52, 0.55), (0.52, 0.55), (1.0, 0.42), (-0.78, -0.12), (0.78, -0.12), (-0.3, -0.3), (0.3, -0.3))):
        d.ellipse([*P(x - 0.17, y - 0.42), *P(x + 0.17, y - 0.08)], fill=blase.TINTE); d.pieslice([*P(x - 0.27, y - 0.06), *P(x + 0.27, y + 0.62)], 180, 360, fill=blase.TINTE)
    bl = (60, 120, 230); d.ellipse([*P(-0.22, -0.36), *P(0.22, 0.08)], fill=bl); d.pieslice([*P(-0.36, 0.12), *P(0.36, 1.1)], 180, 360, fill=bl)

def _sym_kreuze(d, P, linie, s):         # die 2.000 Kreuze des Varus (k02) – woran er denkt, wenn er "Aufstand" denkt
    for x, h, w_ in ((-0.9, 0.62, 0.9), (0.0, 1.0, 1.25), (0.9, 0.62, 0.9)):
        linie([(x, 0.85), (x, 0.85 - 1.7 * h)], blase.ROT, max(2, int(s * 0.19 * w_))); linie([(x - 0.36 * w_, 0.85 - 1.25 * h), (x + 0.36 * w_, 0.85 - 1.25 * h)], blase.ROT, max(2, int(s * 0.19 * w_)))
    linie([(-1.4, 0.88), (1.4, 0.88)])

blase.EXTRA["k07_menge"] = _sym_menge; blase.EXTRA["k07_kreuze"] = _sym_kreuze

class Szene:
    name = "k07"; DUR = A1 - A0; out = "k07_abend.mp4"

    def __init__(self):
        self.cam_gast = None; self.uhr_gast = None                                                     # nur wenn k08 diese Szene als Gast zeichnet (Zeituebergang 590,5–592): dessen Kamera und dessen laufende Wochenuhr
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T; self.kp = kp = Wt.kp
        Rs, Ls = kante(SW, SO); self.J = J = np.array([Wt.jp[0], Wt.jp[1], HOF])                      # Jesus: Suedhof, vor den Staenden (wie am Ende von k06)
        # Menge um ihn: Scheibe, von innen nach aussen sortiert (waechst "Tag fuer Tag"); nicht in die Staende, nicht in den inneren Bezirk
        r = np.random.default_rng(71); n = 9000; rad = 4.0 + 66.0 * np.sqrt(np.arange(n) / n); w = r.uniform(0, 6.283, n)
        x = J[0] + rad * np.cos(w); y = J[1] + rad * np.sin(w); ys = -(x - SW[0]) * Rs.s + (y - SW[1]) * Rs.c; xl = x * T.c + y * T.s; yl = -x * T.s + y * T.c
        ok = (ys > 64) & ~((xl > -42) & (xl < 180) & (np.abs(yl) < 60)) & stadt.inpoly(x, y, stadt.PLATT) & (stadt.dist_linie(x, y, np.concatenate([stadt.PLATT, stadt.PLATT[:1]])) > 19)
        self.mp = np.stack([x[ok], y[ok], np.full(ok.sum(), HOF + 0.02)], 1); self.mr = rad[ok]; self.mw = w[ok]; m = len(self.mp); self.n0 = int(np.searchsorted(self.mr, 34.0))
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.mc = pal[r.integers(0, 6, m)]; self.mph = r.uniform(0, 6.283, m)
        self.p_fig = KG.Punkte(Wt, m, figur=True); self.p_li = KG.Punkte(Wt, m); self.p_bl = KG.Punkte(Wt, 13); 
        self.l_kj = R.lines(np.array([[kp[0], kp[1], kp[2] + 2.5], [J[0], J[1], HOF + 4.0]]))
        # sein Weg hinaus: Hof – Osttor – Kidron – ueber den Oelberg
        L = [(J[0], J[1], HOF + 1), (*T.P(190, -78), HOF + 1), (*T.P(197, -12), HOF + 1), (209.6, -6.5, HOF + 1)] + [(a, b, float(G.h(a, b)) + 2.0) for a, b in stadt.WEGE[0][1:9]]
        self.aus, self.aus_u = KG.weg(L, 3.0); self.l_aus = R.lines(self.aus)
        self.oel = (560.0, 175.0, float(G.h(560, 175)) + 8)
        x0, y0, x1, y1 = stadt.PALAST; self.pal = (x1 - 20, (y0 + y1) / 2 + 60, float(G.h(x1 - 20, (y0 + y1) / 2 + 60)) + 28)
        self.l_pil = R.lines(KG.bogen(self.pal, (J[0], J[1], HOF + 6), 170, 64))
        self.jl = (J[0], J[1], HOF + 6.0)
        kx, ky = stadt.KAIPHAS; self.haus = (kx, ky, float(G.h(kx, ky)) + 7.0)                         # sein Haus in der Oberstadt (Lage = Annahme)
        gr, self.flammen = _raum(); self.m_raum = R.mesh(gr); self.kz = (kp[0], kp[1], kp[2] + 1.25)
        # Pilgerlichter auf ALLEN Wegen bis zum Rand des Gelaendes (stadt.WEGE_LANG, Hoehe weg_h): je Weg fein abgetastet, ein Licht etwa alle 9 m
        rl = np.random.default_rng(77); self.lw = []
        for Wg in stadt.WEGE_LANG:
            P = np.array(Wg, float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); uf = np.arange(0.0, u[-1], 6.0)
            xf = np.interp(uf, u, P[:, 0]); yf = np.interp(uf, u, P[:, 1]); zf = stadt.weg_h(G, xf, yf) + 2.3; n = int(u[-1] / 9.0)
            self.lw.append((uf, xf, yf, zf, rl.uniform(0, uf[-1], n), rl.normal(0, 1.5, n), rl.uniform(3.0, 4.6, n)))
        self.p_pl = KG.Punkte(Wt, sum(len(w_[4]) for w_ in self.lw))
        self.geh = KG.Geher(Wt, lambda ph: KG.kaiphas_figur(nod=0.30, walk=ph) if ph is not None else
                            KG.kaiphas_figur(nod=0.34, turn=-0.25, reach=(None, (0.155, -0.035, 1.435))), n=16, schritt=1.1)   # steht: rechte Hand am Bart
        self.m_dreh = R.mesh(KG.kaiphas_figur(nod=0.32))                                               # beim Umdrehen: steht, Arme haengen
        self.az0 = Wt.kp_az - 28.0 + 360.0                                                             # Kamera hinter seiner rechten Schulter (er schaut zu Jesus)
        a = math.radians(Wt.kp_az); self.men = Wt.menge_um((kp[0] + 14 * math.sin(a), kp[1] + 14 * math.cos(a)), r_nah=24.0, r_frei=0.0, blick=Wt.jp, n_max=150)

    def kamera(self, ta):
        kz = self.kz; az0 = self.az0
        return KG.fahrt([(531.6, (*kz, 6.8, az0, 6, 38)), (536.8, (*kz, 9.0, az0 + 3, 8, 38)), (537.9, (kz[0], kz[1], kz[2] + 1, 30, az0 + 4, 66, 38)), (539.0, (kz[0], kz[1], kz[2] + 4, 115, az0 + 8, 42, 37)), (541.2, (105, -72, 42, 420, az0 + 20, 33, 36)),
                         (547.4, (-200, -170, 40, 1750, 300, 40, 34)), (550.4, (-205, -170, 40, 1700, 299, 40, 34)),
                         (554.8, (105, -75, 42, 440, 296, 36, 36)), (558.4, (100, -75, 42, 430, 292, 35, 36)),
                         (562.4, (300, 20, 50, 520, 280, 15, 36)), (567.4, (330, 40, 50, 560, 276, 15, 36)),     # Blick nach Westen: die Sonne geht hinter der Stadt unter, er kommt ueber den Oelberg
                         (572.6, (-250, -380, 40, 1050, 304, 31, 36)), (577.4, (-235, -365, 40, 1120, 314, 30, 36)), (590.5, (-150, -290, 40, 1420, 343, 28, 36))], ta)

    def sonne(self, ta):
        T_ = [k[0] for k in SONNE]; return float(np.interp(ta, T_, [k[1] for k in SONNE])), float(np.interp(ta, T_, [k[2] for k in SONNE]))

    def kgang(self, ta):
        """Kaiphas im Zimmer: geht auf (570,0–573,0), dreht um, geht ab (573,5–575,0), bleibt stehen, Hand am Bart. -> (x, winkel, strecke, zustand)"""
        if ta < 573.0: x = 1.7 + 2.7 * ramp(ta, 570.0, 573.0); return x, 0.0, x, "geht"
        if ta < 573.5: return 4.4, math.pi * ease(ramp(ta, 573.0, 573.5)), 0.0, "dreht"
        if ta < 575.0: x = 4.4 - 1.3 * ramp(ta, 573.5, 575.0); return x, math.pi, 4.4 + (4.4 - x), "geht"
        return 3.1, math.pi + 0.95 * ease(ramp(ta, 575.0, 575.7)), 0.0, "steht"

    def raumbild(self, t, ta):
        """Lupenbild: Kaiphas in seinem Zimmer – eigenes Innenbild, Licht nur von den Oellampen (Punktlichter, das erste wirft Schatten)."""
        R = self.R; env, li = dict(R.env), list(R.lights); x, ang, weg_, zu = self.kgang(ta); y = 2.2
        m = self.geh.ms if zu == "steht" else self.m_dreh if zu == "dreht" else self.geh.m[int((weg_ / self.geh.schritt) % 1.0 * self.geh.n) % self.geh.n]; M = innen.place(x, y, 0.0, ang)
        lc = drei.Cam((2.4 + 0.32 * x, 2.5, 1.33), 6.7, 5.0 - 4.0 * ramp(ta, 570.0, 590.5), 4.0, 30.0)
        F = self.flammen; R.lights = [innen.oellicht(F[2], ta, 0.95, 8.0, nr=0), innen.oellicht(F[1], ta, 0.85, 8.0, nr=1), innen.oellicht(F[0], ta, 0.55, 5.0, nr=2), innen.oellicht(F[4], ta, 0.45, 5.0, nr=3)]
        R.shadow(R.lights[0][0], [self.m_raum, (m, M)], soft=0.06)
        R.env = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.07, 0.09, 0.15), skyCol=(0.10, 0.10, 0.14), gndCol=(0.045, 0.04, 0.05), stars=1.0, fogCol=(0.020, 0.028, 0.055), zenith=(0.010, 0.016, 0.04))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_raum); R.draw(m, M=M)
        a = R.end(None, bloom=0.4, thr=1.0, vig=0.0); R.env, R.lights = env, li; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        q = lc.px((x, y, 1.90))                                                                          # Scheitel -> Punkt im Lupenbild (-1..1)
        return Image.fromarray(a[:, x0:x0 + h].copy()), ((q[0] - 960) / 540.0, (q[1] - 540) / 540.0)

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp; J = self.J
        cam = self.cam_gast(ta) if self.cam_gast else self.kamera(ta)
        son = self.sonne(ta); leer = ease(ramp(ta, 558.8, 565.6))                                        # Abend: die Sonne geht unter, der Hof leert sich (weich)
        unruhe = pulse(ta, 544.0, 551.6, 0.5, 1.0); sold = pulse(ta, 545.2, 551.4, 0.8, 0.9)             # Option 1 (nur gedacht): Unruhe geht von der Menge aus, Soldaten rot
        aR1 = pulse(ta, 570.5, 577.3, 0.5, 0.5); aR2 = pulse(ta, 585.4, 590.15, 0.5, 0.4); aR = max(aR1, aR2); L = None
        if aR > 0: L, kopf = self.raumbild(t, ta)
        Wt.kp_kopf = (-0.05, 0.0)                                                                        # er schaut hinueber zu Jesus (Welt.kp_az = Vorgabe)
        # Licht: bis zur Daemmerung der Sonnenstand; danach weich in die Mondnacht (0,54 zwischen Tag und Vollmond – das Modell bleibt lesbar)
        wn = ease(ramp(ta, 561.0, 566.2)); ws = ease(ramp(ta, 564.6, 568.4)); orig = KG.licht_misch   # wn: Licht auf dem Modell, ws: Himmel, Sterne, Fenster
        def misch(R_, nacht_, sonne=None):
            orig(R_, 0.0, sonne); a_ = dict(R_.env); hm = dict(R_.himmel)
            if wn > 0:
                orig(R_, NMAX); b_ = dict(R_.env)
                b_["sunCol"] = tuple(c * f for c, f in zip(b_["sunCol"], (0.74, 0.86, 1.10))); b_["skyCol"] = tuple(c * f for c, f in zip(b_["skyCol"], (0.80, 0.92, 1.15)))   # Mondlicht: kuehl
                b_["fogCol"] = (0.070, 0.090, 0.150); b_["zenith"] = (0.014, 0.022, 0.055)                # Nachthimmel dunkelblau (nicht grau wie ein trueber Tag)
                R_.env = {k_: (tuple(x_ + (y_ - x_) * (ws if k_ in ("fogCol", "zenith") else wn) for x_, y_ in zip(a_[k_], b_[k_])) if isinstance(a_[k_], tuple) else a_[k_]) for k_ in a_}
                um = ta >= 565.2; bo = 1.0 + 0.35 * ramp(ta, 562.5, 564.5) + 0.55 * pulse(ta, 562.5, 567.6, 2.0, 2.0)                    # 565,2 (Sonne weg): das direkte Licht wechselt zur Mondseite – vorher ausgeblendet, danach steigt es (kein Sprung)
                R_.env["sunCol"] = tuple(c * 0.62 * ease(ramp(ta, 565.2, 570.0)) for c in b_["sunCol"]) if um else tuple(c * (1 - wn) for c in a_["sunCol"])
                R_.env["skyCol"] = tuple(c * bo for c in R_.env["skyCol"]); R_.env["gndCol"] = tuple(c * bo for c in R_.env["gndCol"])
                R_.env["sunDir"] = b_["sunDir"] if um else a_["sunDir"]; R_.env["stars"] = max(a_["stars"], ws)
                hm["nacht"] = max(hm["nacht"], 0.8 * ws); R_.himmel = hm
        KG.licht_misch = misch
        try: hell = Wt.bild(cam, t, sold=sold, leer=leer, menge=self.men, menge_a=KG.nah_anteil(cam, self.men[2][:2] + (HOF,)), kaiphas=(1.5 if ta < 562 else False),
                            sonne=son, himmel_=ta > 552.0, fog=0.00016 - 0.00009 * pulse(ta, 558.6, 572.0, 2.5, 3.0))
        finally: KG.licht_misch = orig
        nacht = R.himmel["nacht"]
        if nacht > 0.05:                                                                                 # Fensterlichter kraeftiger (die Stadt bleibt lesbar)
            R.ctx.depth_func = "<="; hell(1.0); R.draw(S.m_licht, emis=1.6 * nacht); R.ctx.depth_func = "<"
        # die Menge um ihn (eigene Figuren + Lichter); Option 2: sie waechst Tag fuer Tag (556,2 · 556,9 · 557,6) – der Zuwachs leuchtet blau
        wuchs = (ease(ramp(ta, 556.1, 556.5)) + ease(ramp(ta, 556.8, 557.2)) + ease(ramp(ta, 557.5, 557.9))) / 3.0 * (1 - ramp(ta, 558.6, 560.0))
        rmax = 34.0 + 30.0 * wuchs; g = np.clip((rmax - self.mr) / 3.0, 0, 1) * (1 - leer); k = g > 0.01
        if k.any():
            aus = 1.0 + 0.6 * leer; P = self.mp[k].copy(); P[:, 0] = J[0] + (P[:, 0] - J[0]) * aus; P[:, 1] = J[1] + (P[:, 1] - J[1]) * aus
            hell(1.0 - 0.6 * nacht); self.p_fig.draw(P, 1.12 * g[k], self.mc[k])
            wel = np.clip((ta - 544.0) * 22.0 - self.mr[k], 0, 6) / 6.0 * unruhe                          # rote Welle laeuft von innen nach aussen
            neu = np.clip((self.mr[k] - 33.0) / 3.0, 0, 1) * pulse(ta, 555.9, 558.8, 0.3, 0.8)            # Option 2: was dazukommt, in Blau
            col = np.array(BERN)[None] * (1 - wel[:, None]) + np.array([1.0, 0.22, 0.16])[None] * wel[:, None]
            col = col * (1 - neu[:, None]) + np.array(KG.BLAU)[None] * neu[:, None]
            gr = 0.26 * g[k] * (1.0 + 0.55 * wel * np.sin(ta * 13.0 + self.mph[k]) + 0.5 * neu); Q = P.copy(); Q[:, 2] = HOF + 2.05
            la = 0.55 * pulse(ta, 531.0, 562.0, 0.3, 3.0) * (0.35 + 0.65 * ramp(ta, 537.0, 541.0))        # nah bei Kaiphas zurueckhaltend
            if la > 0: hell(1.0); self.p_li.draw(Q, gr, col, emis=la * (1.0 + 0.8 * unruhe + 0.6 * neu.max(initial=0)))
        hell(1.0)
        wm = 1.0 - ease(ramp(ta, 532.0, 533.8))                                                          # Runde 5: die blaue Marke ueber Jesus steht am Ende von k06 noch – hier dieselbe, sie sinkt weich weg (kein Sprung am Schnitt)
        if wm > 0: sm = float(np.clip(np.linalg.norm(np.asarray(cam.eye, float) - J) / 75.0, 0.5, 3.2)) * wm; Wt.marke((J[0], J[1], HOF + 2.5 + 0.6 * sm), sm, KG.BLAU, emis=0.3)
        a = pulse(ta, 534.2, 540.9, 0.6, 0.5)
        R.line(self.l_kp_(), BERN, 2.6, pulse(ta, 538.4, 541.2, 0.8, 0.4), emis=2.2, depth="vorn", vor=0.02)
        R.line(self.l_kj, BERN, 2.0, a * 0.75, emis=1.6, to=ease(ramp(ta, 534.2, 535.6)), depth="vorn", vor=0.02)   # Blicklinie: von der Terrassenecke frei ueber den Hof (keine Mauer dazwischen)
        # Option 1: "with Pilate ten minutes away" 549,4 – die rote Linie ist da, wenn sein Name faellt
        R.line(self.l_pil, ROT, 3.2, pulse(ta, 547.7, 551.5, 0.2, 0.8), emis=2.4, to=ease(ramp(ta, 547.8, 549.3)), depth="vorn", vor=0.01)
        # die blaue Marke: steht bei der Menge; 561,9 geht hinaus, 564,1 ueber den Huegel nach Osten, verlischt im Dunkeln
        u = ease(ramp(ta, 561.9, 564.2)) * 0.36 + 0.64 * ramp(ta, 564.2, 567.4) ** 1.2; s = u * self.aus_u[-1]; weg_ = 1.0 - ramp(ta, 566.0, 567.6)
        if weg_ > 0:
            def ort(s_): return np.array([np.interp(max(s_, 0.0), self.aus_u, self.aus[:, k_]) for k_ in range(3)])
            gro = (1.2 + 2.0 * ramp(ta, 538.0, 541.2)) + 4.5 * ramp(ta, 561.9, 565.0)                     # in der Ferne groesser gezeichnet, damit man ihn nicht verliert
            Pb = [ort(s)] + [ort(s - 5.0 - 3.2 * i) + np.array([math.sin(i * 2.4) * 3.0, math.cos(i * 1.7) * 3.0, 0]) for i in range(12)] if u > 0 else \
                 [np.array([J[0], J[1], HOF + 1.0])] + [np.array([J[0] + 4.5 * math.cos(i * 0.5236), J[1] + 4.5 * math.sin(i * 0.5236), HOF + 1.0]) for i in range(12)]
            self.p_bl.draw(np.array(Pb), np.array([gro] + [gro * 0.42] * 12) * weg_, KG.BLAU, emis=0.55)
            R.line(self.l_aus, KG.BLAU, 2.6, 0.8 * ramp(ta, 561.9, 562.4) * weg_, emis=2.0, to=u, frm=max(0.0, u - 0.16), depth="vorn", vor=0.02)
        # Nacht: sein Haus – ein Fenster leuchtet (570,4 "Caiaphas has to get rid of this man")
        ah = ramp(ta, 569.6, 570.6)
        if ah > 0: Wt.marke(self.haus, 5.0 + 1.2 * math.sin(ta * 2.2), (1.0, 0.74, 0.34), emis=1.3 * ah)
        # "every day more pilgrims arrive" 577,4 – Lichter auf den Wegen zur Stadt
        a = ramp(ta, 577.4, 578.6)
        if a > 0:
            Q = []
            for (uf, xf, yf, zf, s0, lat, v) in self.lw:                                                 # zur Stadt hin; am Tor und am fernen Ende klein (kein Springen)
                s_ = (s0 - v * t) % uf[-1]; x_ = np.interp(s_, uf, xf); y_ = np.interp(s_, uf, yf); i_ = np.clip(np.searchsorted(uf, s_), 1, len(uf) - 1)
                dx = xf[i_] - xf[i_ - 1]; dy = yf[i_] - yf[i_ - 1]; dn = np.maximum(np.hypot(dx, dy), 1e-9)
                Q.append(np.stack([x_ - dy / dn * lat, y_ + dx / dn * lat, np.interp(s_, uf, zf), np.clip(s_ / 14.0, 0, 1) * np.clip((uf[-1] - s_) / 60.0, 0, 1)], 1))
            Q = np.concatenate(Q); dq = np.linalg.norm(Q[:, :3] - np.asarray(cam.eye)[None], axis=1)
            self.p_pl.draw(Q[:, :3], 2.6 * a * Q[:, 3] * np.clip(dq / 1500.0, 1.0, 5.0) ** 0.85, (1.0, 0.70, 0.30), emis=1.0)
        Wt.schluss(cam, t, 0.42 * (1 - 0.6 * nacht))

        o = Overlay(cam)
        KG.schild(o, self.jl, "JESUS OF NAZARETH", pulse(ta, 534.4, 540.9, 0.4, 0.5), dx=(-120 if ta > 538.5 else -330), dy=(-150 if ta > 538.5 else 70), size=30, fill=KG.BLAU_T, dot=False)
        KG.schild(o, (kp[0], kp[1], kp[2] + 2.0), "CAIAPHAS", pulse(ta, 538.6, 541.1, 0.5, 0.4), dx=90, dy=-70, size=28, fill=AMBER, dot=False)
        # die zwei Moeglichkeiten – als Gedankenspiel gekennzeichnet; rechts oben bleibt stehen, welche schon verworfen ist
        KG.tafel(o, "OPTION 1  ·  ARREST HIM HERE", None, pulse(ta, 541.2, 551.5, 0.4, 0.5), farbe=RED)
        KG.schild(o, self.jl, "REVOLT", pulse(ta, 546.9, 551.4, 0.3, 0.6), dx=140, dy=-120, size=30, fill=RED, dot=False)
        KG.schild(o, self.pal, "PILATE", pulse(ta, 549.4, 551.5, 0.25, 0.6), dx=90, dy=-110, size=30, fill=RED)
        KG.tafel(o, "OPTION 2  ·  LET HIM GO ON", None, pulse(ta, 551.9, 558.5, 0.4, 0.5), farbe=KG.BLAU_T)
        KG.schild(o, self.jl, "THE CROWD", pulse(ta, 555.9, 558.5, 0.3, 0.5), dx=-130, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        # Abend: nur der Ort wird benannt (Lk 21,37: Oelberg; Mk 11,11: Bethanien – wo genau, bleibt offen)
        KG.schild(o, self.oel, "MOUNT OF OLIVES", pulse(ta, 564.3, 568.4, 0.5, 0.6), dx=-110, dy=-120, size=28)
        # Nacht: Kaiphas in seinem Haus (Lupe = Blick ins Zimmer), Gedankenblase mit Bildern
        if L is not None:
            big = aR1 > 0; m = (1330, 520) if big else (1500, 560); r = 300 if big else 215; al = aR1 if big else aR2
            KG.lupe(o, L, m, r, o.cam.px(self.haus), al, AMBER, "CAIAPHAS" if big else None, "at home  ·  site assumed" if big else None, seite="u")
            kx, ky = m[0] + kopf[0] * r, m[1] + kopf[1] * r - 6
            if big:
                blase.zeichne_px(o, (kx, ky), "k07_menge", pulse(ta, 571.3, 574.3, 0.3, 0.3) * al, "l", 1.35, form="gedanke")
                blase.zeichne_px(o, (kx, ky), "k07_kreuze", pulse(ta, 574.5, 577.2, 0.3, 0.3) * al, "l", 1.35, form="gedanke")
            else: blase.zeichne_px(o, (kx, ky), "frage", pulse(ta, 587.0, 590.1, 0.3, 0.35) * al, "l", 1.15, form="gedanke")
        # die Bedingungen, aufs Wort
        a1 = pulse(ta, 572.7, 586.2, 0.35, 0.5); a2 = ramp(ta, 575.4, 575.75) * a1
        if a1 > 0:
            o.plate((70, 900, 590, 1024), 0.85 * a1); o.text((96, 916), "1", "Inter-Bold.otf", 32, TEXT_DIM, a1, "l", 0, shadow=False); o.text((136, 916), "QUIETLY", "Inter-Bold.otf", 32, AMBER, a1, "l", 1.5, shadow=False)
            o.text((96, 968), "2", "Inter-Bold.otf", 32, TEXT_DIM, a2, "l", 0, shadow=False); o.text((136, 968), "BEFORE THE FESTIVAL", "Inter-Bold.otf", 32, AMBER, a2, "l", 1.5, shadow=False)
        # Uhr: "four more days to the festival" 554,2 · Tage zaehlen 556–558 · "the night of the festival" 580,2 · "he has four days" 586,6
        sp = max(pulse(ta, 554.2, 558.6, 0.2, 0.6), ramp(ta, 586.6, 586.9)); ant = ramp(ta, 554.2, 555.0) if ta < 570 else ramp(ta, 586.6, 587.5)
        rot = max(pulse(ta, 554.2, 558.6, 0.2, 0.6), pulse(ta, 580.2, 584.6, 0.3, 0.8) * (0.75 + 0.25 * math.sin((ta - 580.2) * 5.0)), ramp(ta, 586.6, 586.9))
        if self.uhr_gast: self.uhr_gast(o, ta)
        else: KG.uhr(o, 1, 1.0, marke=(5, "PASSOVER", 1.0), spanne=(1, 5, "4 DAYS", sp, ant), rot=rot)
        for i, tz in ((2, 556.2), (3, 556.9), (4, 557.6)):
            o.dot((KG.UX0 + i * KG.UDX, KG.UY + 28), 7.0, AMBER, pulse(ta, tz, 558.7, 0.15, 0.5))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)                             # kein Auf-/Abblenden: k06 endet hier, k08 beginnt mit dieser Totale

    def l_kp_(self): return self.W.l_kp

if __name__ == "__main__": run(Szene())
