"""k11 – Der Rueckweg und das Verhoer (13:55,8–15:14,2). Die Fackeln ziehen von Gethsemane durch das Kidrontal zurueck, am Fuss der
Tempelmauer entlang, durch die Unterstadt hinauf in die Oberstadt; einer folgt im Schatten. 1 Uhr: im Haus des Hohepriesters –
Zeugen widersprechen sich, die eine Frage, "I am", der Riss im Gewand. Schluss: hinaus in den Hof (dort schliesst die Petrus-Szene an).
ANNAHMEN: der Weg des Trupps ist NICHT ueberliefert (im Bild gekennzeichnet); Lage und Form des Hauses angenommen (stadt.KAIPHAS);
Zahl der Anwesenden offen (keine Zahl im Bild); kein foermliches Urteil behauptet.
python3 code/k11_verhoer.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import Rahmen
import innen, blase
import k_gemein as KG

A0, A1 = 835.8, 914.2       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
BERN = (1.0, 0.72, 0.27); FACKEL = (1.0, 0.62, 0.24); GRUEN = (70, 190, 120)
T_IN0, T_IN1 = 876.1, 877.5          # Ueberblendung ins Haus ("Caiaphas has him")
T_OUT0, T_OUT1 = 913.35, 914.15      # … und wieder hinaus in den Hof
NACHT = 0.78
ROOM_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.26, 0.30, 0.42), skyCol=(0.16, 0.17, 0.23), gndCol=(0.05, 0.05, 0.07), stars=0.7, fogCol=(0.030, 0.042, 0.075), zenith=(0.010, 0.016, 0.040))
WARM = (1.0, 0.70, 0.40)

# ------------------------------------------------------------------------------------------------ Symbole fuer die Sprechblasen
def _tempel(d, P, linie, s, x0=-0.75, x1=0.75):
    linie([(x0 - 0.15, 0.80), (x1 + 0.15, 0.80)]); linie([(x0 - 0.1, -0.30), (x1 + 0.1, -0.30)])
    d.polygon([P(x0 - 0.15, -0.34), P((x0 + x1) / 2, -0.95), P(x1 + 0.15, -0.34)], fill=blase.BERN)
    for i in range(4): x = x0 + (x1 - x0) * i / 3; linie([(x, -0.26), (x, 0.78)])
def _sym_riss(d, P, linie, s):                                    # "er will den Tempel niederreissen"
    _tempel(d, P, linie, s); linie([(0.25, -1.0), (-0.12, -0.42), (0.22, -0.05), (-0.18, 0.38), (0.12, 0.95)], blase.ROT, max(3, int(s * 0.24)))
def _sym_drei(d, P, linie, s):                                    # "… und in drei Tagen einen anderen bauen" – die Aussagen passen nicht zusammen
    _tempel(d, P, linie, s, -1.25, -0.15); f = drei.font("Inter-Bold.otf", 10); f = f.font_variant(size=int(s * 1.7))
    q = P(0.25, -0.86); d.text(q, "3", font=f, fill=blase.GRUEN); f2 = f.font_variant(size=int(s * 0.62)); q = P(0.18, 0.48); d.text(q, "DAYS", font=f2, fill=blase.TINTE)
def _sym_punkte(d, P, linie, s):                                  # er schweigt
    for x in (-0.7, 0.0, 0.7): q = P(x, 0.1); r = s * 0.17; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.TINTE)
def _sym_zeugen(d, P, linie, s):                                  # "wozu noch Zeugen?"
    for x in (-0.55, 0.55):
        q = P(x, -0.42); r = s * 0.30; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.TINTE)
        d.polygon([P(x - 0.42, 0.85), P(x - 0.30, 0.02), P(x + 0.30, 0.02), P(x + 0.42, 0.85)], fill=blase.TINTE)
    linie([(-1.15, -0.85), (1.15, 0.85)], blase.ROT, max(3, int(s * 0.26))); linie([(-1.15, 0.85), (1.15, -0.85)], blase.ROT, max(3, int(s * 0.26)))
blase.EXTRA.update(k11_riss=_sym_riss, k11_drei=_sym_drei, k11_punkte=_sym_punkte, k11_zeugen=_sym_zeugen)

def glatt_s(keys, ta, b=0.7):
    """Stueckweise lineare Zeit-Weg-Kurve, ueber +-b s gemittelt (kein Ruck an den Stuetzstellen)."""
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))


class Szene:
    name = "k11"; DUR = A1 - A0; out = "k11_verhoer.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        Wt.walker = lambda t: np.zeros((1, 7), np.float32)                       # 1 Uhr nachts: niemand auf den Wegen (nur in dieser Szene)
        H = stadt.HAUS; rr = np.random.default_rng(41); k = rr.random(len(H["x"])) < 0.07; alt = dict(H)    # die Stadt schlaeft: nur wenige Lampen
        H.update(x=alt["x"][k], y=alt["y"][k], z=alt["z"][k], dreh=alt["dreh"][k]); g = Geo(); stadt.lichter(g, G, seed=3); S.m_licht = R.mesh(g); H.update(alt)
        # ---- der Weg (ANNAHME): Gethsemane – Kidrontal – am Fuss der Ostmauer – Tor im Suedosten – Fuss der Suedmauer – Talstrasse – Gassen – Oberstadt
        self.Rk = Rk = Rahmen(stadt.KAIPHAS, 0.12); self.zk = zk = float(G.h(*stadt.KAIPHAS))
        tor_k = Rk.P(27.0, 0.0); hof = Rk.P(5.0, 0.0)
        L = [(402, 150), (366, 136), (300, 80), (268, 28), (252, -60), (245, -170), (215, -262), (190, -300), (168, -322), (150, -312), (132, -300), (100, -268),
             (40, -250), (-40, -262), (-86, -270), (-98, -360), (-100, -470), (-180, -498), (-300, -540), (-430, -585), (-520, -610), tuple(tor_k), tuple(hof)]
        P, u = KG.weg(L, 3.0); cx = alt["x"] - np.cos(alt["dreh"]) * 4.7; cy = alt["y"] - np.sin(alt["dreh"]) * 4.7; self.hc = np.stack([cx, cy], 1)
        for _ in range(6):                                                         # durch die Gassen: von den Haeusern wegdruecken, dann glaetten
            d = P[:, None, :] - self.hc[None]; n = np.linalg.norm(d, axis=2); j = np.argmin(n, 1); dm = n[np.arange(len(P)), j]; v = d[np.arange(len(P)), j] / np.maximum(dm, 1e-6)[:, None]
            P = P + v * np.clip(7.2 - dm, 0, None)[:, None] * 0.8; Q = P.copy(); Q[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4; P = Q
        seg = np.linalg.norm(np.diff(P, axis=0), axis=1); self.u = u = np.concatenate([[0], np.cumsum(seg)]); z = G.h(P[:, 0], P[:, 1]).astype(float)
        Rs, Ls = stadt.kante(stadt.SW, stadt.SO); xs = (P[:, 0] - stadt.SW[0]) * Rs.c + (P[:, 1] - stadt.SW[1]) * Rs.s; ys = -(P[:, 0] - stadt.SW[0]) * Rs.s + (P[:, 1] - stadt.SW[1]) * Rs.c
        z = np.where((xs > 8) & (xs < 236) & (ys > -66) & (ys < 5), np.maximum(z, stadt.OPHEL), z)             # Platz vor den Hulda-Toren
        z[u > u[-1] - 34] = zk + 0.3                                               # Tor und Hof des Hauses
        self.P = np.stack([P[:, 0], P[:, 1], z], 1); self.l_weg = R.lines(self.P + np.array([0, 0, 1.2]))
        def s_bei(x, y): return float(u[int(np.argmin(np.hypot(P[:, 0] - x, P[:, 1] - y)))])
        self.s_tor = s_bei(150, -312); self.s_sw = s_bei(-40, -262); self.s_tal = s_bei(-100, -470); self.s_end = float(u[-1])
        s1k = 1000.0 if self.s_tal < 990 else self.s_tal + 20
        self.skeys = [(830.0, -40.0), (835.8, 22.0), (842.0, self.s_tor), (847.4, self.s_sw), (850.2, self.s_tal), (853.9, s1k), (866.0, self.s_end - 190), (874.4, self.s_end), (880.0, self.s_end)]
        self.nt = 26; rr = np.random.default_rng(8); self.off = np.sort(rr.uniform(0, 58, self.nt)); self.lat = rr.normal(0, 0.9, self.nt); self.ph = rr.uniform(0, 6.28, self.nt); self.jo = 29.0
        w = rr.uniform(0, 6.283, self.nt); rad = rr.uniform(4.5, 8.5, self.nt); self.park = np.array([Rk.P(rad[i] * math.cos(w[i]) * 1.3, rad[i] * math.sin(w[i]) * 0.9) for i in range(self.nt)])
        self.p_f = KG.Punkte(Wt, self.nt + 2, emi=4.0); self.p_b = KG.Punkte(Wt, 2); self.FOLGE = 135.0
        self.tor_k = (*tor_k, zk + 0.3); self.hofp = (*Rk.P(0, 0), zk + 0.3); self.geth = (402.0, 150.0, float(G.h(402, 150)))
        # ---- Lupe: der eine, der folgt, an eine Hauswand gedrueckt (Haus nahe der Stelle, an der der blaue Punkt bei 870 s ist)
        sf = self.s_von(870.0) - self.FOLGE; q, ang = KG.auf_weg(self.P, sf); dd = np.hypot(alt["x"] - q[0], alt["y"] - q[1]); j = int(np.argmin(np.where(dd > 2.5, dd, 1e9)))
        c, s_ = math.cos(alt["dreh"][j]), math.sin(alt["dreh"][j]); self.pf = (float(alt["x"][j] + c * 0.42 - s_ * 1.3), float(alt["y"][j] + s_ * 0.42 + c * 1.3), float(alt["z"][j]) + 0.05)
        q2, _ = KG.auf_weg(self.P, sf + 60.0); self.pf_ang = math.atan2(q2[1] - self.pf[1], q2[0] - self.pf[0]); self.pf_az = math.degrees(math.atan2(q2[0] - self.pf[0], q2[1] - self.pf[1]))
        self.m_pf = R.mesh(KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.30, 0.36, 0.50), turn=0.25, nod=-0.05, lean=0.08, arms=((0.25, 0.9), (0.1, 0.4))))
        rr = np.random.default_rng(12); k = np.where((alt["x"] > -640) & (alt["x"] < 20) & (alt["y"] > -800) & (alt["y"] < -150))[0]; k = rr.choice(k, 16, replace=False)
        self.zzz = np.stack([alt["x"][k], alt["y"][k], alt["z"][k] + 9.0], 1); self.zph = rr.uniform(0, 1, 16)
        self._innen()

    # -------------------------------------------------------------------------------------------- das Obergemach (eigene Kulisse, eigenes Licht)
    def _innen(self):
        R = self.R; wand = (0.78, 0.73, 0.62); stein = (0.66, 0.62, 0.54)
        g = innen.room(11.0, 8.0, 3.7, wall=wand, floor=(0.58, 0.53, 0.45), open_=("s", "e"), pattern=None)
        self.C = C = np.array([5.6, 4.0]); self.seats = []
        for i, phi in enumerate(list(np.radians(np.linspace(76, 162, 7))) + list(np.radians((198, 213)))):
            x, y = C[0] + 3.75 * math.cos(phi), C[1] + 3.75 * math.sin(phi); self.seats.append((x, y, phi + math.pi))
            b = Geo(); innen.rbox(b, (-0.30, -0.34, 0.0), (0.30, 0.34, 0.44), stein, 0.02); innen.put(g, b, x - 0.12 * math.cos(phi + math.pi), y - 0.12 * math.sin(phi + math.pi), 0.0, phi + math.pi)
        b = Geo(); innen.rbox(b, (-0.36, -0.42, 0.0), (0.36, 0.42, 0.50), (0.50, 0.36, 0.24), 0.02); innen.rbox(b, (-0.36, -0.42, 0.5), (-0.26, 0.42, 1.25), (0.50, 0.36, 0.24), 0.02); innen.put(g, b, 1.55, 4.0, 0.0, 0.0)   # sein Stuhl
        for (x, y) in ((1.0, 1.0), (1.0, 7.0), (9.6, 7.0), (5.6, 7.45)):                                          # Oellampen auf Staendern
            innen.limb(g, (x, y, 0.0), (x, y, 1.45), 0.05, 0.03, (0.34, 0.26, 0.18), 10); innen.limb(g, (x, y, 1.45), (x, y, 1.50), 0.12, 0.10, (0.55, 0.40, 0.22), 12)
            g.sphere((x, y, 1.60), 0.07, (1.0, 0.72, 0.34), 7.0, 10, 6)
        self.lampen = [((5.6, 4.0, 3.3), 13.0, tuple(c * 0.50 for c in WARM)), ((1.0, 1.0, 1.75), 7.0, tuple(c * 0.55 for c in WARM)), ((1.0, 7.0, 1.75), 7.0, tuple(c * 0.50 for c in WARM)), ((9.6, 7.0, 1.75), 7.5, tuple(c * 0.50 for c in WARM))]
        # Wachen des Hohepriesters (keine Roemer): dunkle Maentel, Stab
        for (x, y) in ((6.85, 4.95),):
            w = KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), reach=(None, (0.26, -0.26, 1.15)))
            innen.limb(w, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8); innen.put(g, w, x, y, 0.0, math.pi)
        self.jx = 5.75; j = KG.jesus_figur(reach=((0.21, 0.05, 0.93), (0.21, -0.05, 0.93)), nod=0.06)                 # gebundene Haende
        innen.limb(j, (0.21, -0.085, 0.935), (0.21, 0.085, 0.935), 0.036, 0.036, (0.50, 0.40, 0.26), 10); innen.put(g, j, self.jx, 4.0, 0.0, math.pi)
        self.m_room = R.mesh(g)
        var = [((0.90, 0.88, 0.80), (0.93, 0.91, 0.85), (0.62, 0.60, 0.58)), ((0.30, 0.34, 0.48), (0.86, 0.84, 0.78), (0.30, 0.26, 0.22)), ((0.56, 0.30, 0.24), (0.90, 0.86, 0.76), (0.72, 0.70, 0.66)), ((0.82, 0.78, 0.66), (0.40, 0.30, 0.42), (0.24, 0.20, 0.16))]
        self.m_rat = [(R.mesh(KG.gewandfigur(1.70 + 0.03 * i, kl, kopf=kp_, bart=bt, sitz=0.46)), R.mesh(KG.gewandfigur(1.70 + 0.03 * i, kl, kopf=kp_, bart=bt, sitz=0.46, arms=((0.05, 0.35), (2.55, 0.25)), nod=0.10))) for i, (kl, kp_, bt) in enumerate(var)]
        self.rat_t = np.random.default_rng(5).uniform(0.0, 0.55, len(self.seats))
        # Kaiphas: steht, geht vor, fragt (Arm), zerreisst das Gewand
        self.k_steh = R.mesh(KG.kaiphas_figur(nod=0.0)); self.k_geh = KG.Geher(self.W, lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), n=10, steh=KG.kaiphas_figur(nod=0.0))
        self.k_frage = R.mesh(KG.kaiphas_figur(nod=-0.04, arms=((0.05, 0.35), (1.15, 0.25)), lean=0.06)); self.k_riss = [R.mesh(self._riss(i / 6.0)) for i in range(7)]
        self.z1 = KG.Geher(self.W, lambda ph: KG.pilger_figur(1, 1.70, walk=ph), n=10, steh=KG.gewandfigur(1.70, (0.60, 0.48, 0.36), kopf=(0.86, 0.82, 0.74), bart=(0.22, 0.17, 0.13), arms=((0.05, 0.35), (1.0, 0.5))))
        self.z2 = KG.Geher(self.W, lambda ph: KG.pilger_figur(4, 1.66, walk=ph), n=10, steh=KG.gewandfigur(1.66, (0.66, 0.40, 0.30), bart=(0.22, 0.17, 0.13), arms=((1.0, 0.5), (0.05, 0.35))))

    def _riss(self, u):
        """Kaiphas zerreisst sein Gewand (u 0..1): beide Haende am Halsausschnitt, dann auseinander; im Riss das dunklere Untergewand."""
        e = ease(u); w = 0.045 + 0.13 * e; g = KG.kaiphas_figur(nod=-0.10 * e, reach=((0.185, w, 1.36 - 0.05 * e), (0.185, -w, 1.36 - 0.05 * e)), lean=-0.04 * e)
        if u > 0.02:
            xf = 0.166; t_ = 0.50 * e; ww = 0.015 + 0.10 * e; c = (0.26, 0.19, 0.20)
            g.tris([[(xf, ww, 1.43), (xf, -ww, 1.43), (xf + 0.012, 0.0, 1.43 - t_)]], c)
            g.tris([[(xf - 0.01, ww, 1.43), (xf + 0.004, ww * 1.5, 1.43 - t_ * 0.5), (xf + 0.012, 0.0, 1.43 - t_)], [(xf - 0.01, -ww, 1.43), (xf + 0.012, 0.0, 1.43 - t_), (xf + 0.004, -ww * 1.5, 1.43 - t_ * 0.5)]], (0.80, 0.78, 0.72))
        return g

    # -------------------------------------------------------------------------------------------- Zeit -> Ort
    def s_von(self, ta): return glatt_s(self.skeys, ta)

    def fackeln(self, ta):
        """Orte der Fackeln (n, 3), Ort der blauen Marke (Jesus, mitten im Zug), Groessenfaktor der Flammen."""
        s = self.s_von(ta) + max(0.0, ta - 874.4) * 9.0; P = []                 # nach der Ankunft ruecken alle in den Hof nach
        for i in range(self.nt):
            si = s - self.off[i]
            if si >= self.s_end - 1.0:                                              # angekommen: im Hof verteilen
                a = ease(min(1.0, (si - (self.s_end - 1.0)) / 14.0 + 0.3)); q, _ = KG.auf_weg(self.P, self.s_end); pk = self.park[i]
                P.append((q[0] + (pk[0] - q[0]) * a, q[1] + (pk[1] - q[1]) * a, self.zk + 2.4)); continue
            q, w = KG.auf_weg(self.P, max(si, 0.0)); P.append((q[0] - math.sin(w) * self.lat[i], q[1] + math.cos(w) * self.lat[i], q[2] + 2.3))
        qj, _ = KG.auf_weg(self.P, float(np.clip(s - self.jo, 0, self.s_end))); fl = 1.0 + 0.16 * np.sin(ta * 9.0 + self.ph)
        return np.array(P), (qj[0], qj[1], qj[2] + 1.6), fl

    def kamera(self, ta):
        K = stadt.KAIPHAS; zk = self.zk
        return KG.fahrt([(835.8, (350, 110, 0, 420, 248, 27, 38)), (839.5, (280, 0, -6, 470, 262, 30, 38)), (842.4, (150, -230, 8, 620, 283, 34, 38)),
                         (846.0, (-40, -330, 16, 1200, 300, 40, 36)), (849.6, (-110, -380, 14, 760, 316, 40, 36)), (853.6, (-230, -450, 30, 1050, 322, 42, 36)),
                         (860.5, (-250, -440, 36, 1300, 328, 43, 36)), (866.5, (-330, -520, 46, 700, 300, 40, 36)), (872.6, (-400, -560, 56, 560, 292, 40, 36)),
                         (875.4, (K[0], K[1], zk + 4, 210, 284, 38, 36)), (877.6, (K[0], K[1] + 6, zk + 6, 95, 280, 36, 36))], ta)

    def kamera_hof(self, ta):                                                       # Schluss: von oben am Haus hinab in den Hof; hier setzt k12 an
        K = self.hofp; u = ease(ramp(ta, T_OUT0, A1 + 0.6)); q = self.Rk.P(12 + 8 * u, 0.0)
        return drei.Cam((q[0], q[1], K[2] + 5 - 3.5 * u), 92 - 10 * u, 282, 46 - 7 * u, 36)

    def kamera_innen(self, ta):
        return KG.fahrt([(876.0, (5.4, 4.0, 1.5, 17.5, 20, 24, 36)), (879.5, (5.5, 4.0, 1.35, 13.5, 26, 17, 36)), (882.6, (5.6, 3.9, 1.20, 7.2, 34, 9, 36)), (885.4, (5.5, 4.0, 1.25, 9.5, 24, 12, 36)),
                         (888.6, (5.9, 4.0, 1.3, 14.5, -6, 20, 36)), (895.6, (6.0, 4.0, 1.3, 13.2, -14, 18, 36)), (897.4, (5.7, 4.0, 1.35, 10.0, 16, 12, 36)), (900.6, (5.0, 4.0, 1.35, 9.6, -8, 12, 36)),
                         (905.0, (4.9, 4.0, 1.38, 8.4, -4, 10, 36)), (908.2, (4.6, 3.9, 1.40, 7.4, -30, 9, 36)), (910.6, (4.5, 3.9, 1.40, 7.0, -36, 9, 36)), (912.6, (5.4, 4.0, 1.4, 14.0, -18, 22, 36)),
                         (914.6, (5.4, 4.0, 1.5, 17.0, -14, 26, 36))], ta)

    # -------------------------------------------------------------------------------------------- Bilder
    def kx(self, ta): return 2.95 + 1.35 * ease(ramp(ta, 898.4, 900.7))             # Kaiphas tritt vor

    def zeugen(self, ta):
        """(Geher, x, y, ang, strecke, steht) der beiden Zeugen."""
        out = []
        for G_, (t0, t1), a, b in ((self.z1, (888.2, 890.7), (11.6, 1.3), (8.0, 1.7)), (self.z2, (889.6, 892.0), (11.8, 6.9), (7.75, 6.0))):
            u = ease(ramp(ta, t0, t1)); L = math.hypot(b[0] - a[0], b[1] - a[1]); x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) if u < 0.97 else math.atan2(4.0 - y, 3.6 - x); out.append((G_, x, y, ang, L * u, u >= 0.97, ta >= t0 - 0.2))
        return out

    def bild_innen(self, cam, ta):
        R = self.R; R.env.update(**ROOM_ENV); R.hide = 0.0; fl = 1.0 + 0.04 * math.sin(ta * 11.0) + 0.03 * math.sin(ta * 17.3)
        R.lights = [(p, r, tuple(c * fl for c in col)) for p, r, col in self.lampen]
        kx = self.kx(ta); Mk = innen.place(kx, 4.0, 0.0, 0.0); ur = ramp(ta, 908.3, 909.7)
        if ur > 0: mk = self.k_riss[int(round(min(ur, 1.0) * 6))]
        elif 898.4 < ta < 900.7: mk = self.k_geh.m[int(((kx - 2.95) / 1.4) % 1.0 * 10) % 10]
        elif 902.6 < ta <= 908.3: mk = self.k_frage
        else: mk = self.k_steh
        dyn = [(mk, Mk)]
        for (G_, x, y, ang, st, steht, da) in self.zeugen(ta):
            if da: dyn.append((G_.ms if steht else G_.m[int((st / 1.4) % 1.0 * 10) % 10], innen.place(x, y, 0.0, ang)))
        ja = ramp(ta, 912.75, 913.0)
        for i, (x, y, ang) in enumerate(self.seats):
            oben = ta >= 912.7 + self.rat_t[i]; dyn.append((self.m_rat[i % 4][1 if oben else 0], innen.place(x, y, 0.0, ang)))
        R.shadow(self.lampen[0][0], [self.m_room] + dyn, soft=0.06); R.begin(cam, fog=0.0, innen=True); R.draw(self.m_room)
        for m, M in dyn: R.draw(m, M=M)
        a = R.end(None, bloom=0.45, thr=1.0, vig=0.40); R.lights = []; R.shadow(None); return a

    def bild_aussen(self, cam, ta, t, hof=False):
        R = self.R; Wt = self.W
        hell = Wt.bild(cam, t, nacht=NACHT, volk=False, kaiphas=False)
        F, J, fl = self.fackeln(ta); d = float(np.linalg.norm(cam.eye - np.array(J))); gr = float(np.clip(d / 190.0, 0.55, 7.5))     # in der Ferne groesser, damit man den Zug nicht verliert
        hell(1.0)
        R.line(self.l_weg, BERN, 2.0, 0.32 * pulse(ta, 837.0, 875.0, 1.0, 1.0), emis=1.2, to=min(1.0, self.s_von(ta) / self.s_end), dash=0.0, depth="vorn", vor=0.02)
        aj = 1.0 - ramp(ta, 874.6, 875.6)
        R.ctx.depth_func = "1"; self.p_f.draw(F, 0.50 * gr * fl, FACKEL, emis=0.9, alpha=0.30)                  # schimmert durch die Gassen
        if aj > 0: self.p_b.draw([J], 1.15 * gr * aj, KG.BLAU, emis=0.8, alpha=0.5)
        R.ctx.depth_func = "<"; self.p_f.draw(F, 0.50 * gr * fl, FACKEL, emis=1.5)
        if aj > 0: self.p_b.draw([J], 1.15 * gr * aj, KG.BLAU, emis=1.1)
        af = ramp(ta, 865.6, 866.8)                                                                               # der eine, der folgt
        if af > 0:
            q = self.folger(ta); R.ctx.depth_func = "1"; self.p_b.draw([q], 1.0 * gr * af, KG.BLAU, emis=0.75, alpha=0.55); R.ctx.depth_func = "<"; self.p_b.draw([q], 1.0 * gr * af, KG.BLAU, emis=1.0)
        Wt.schluss(cam, t, 0.25)
        return R.end(None, bloom=0.6, thr=0.95, vig=0.38)

    def folger(self, ta):
        s = min(self.s_von(ta) - self.FOLGE + (self.FOLGE - 23.0) * ease(ramp(ta, 876.0, 906.0)), self.s_end - 23.0); q, _ = KG.auf_weg(self.P, max(s, 0.0))             # bleibt draussen am Tor stehen
        return (q[0], q[1], q[2] + 1.6)

    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t
        wi = ease(ramp(ta, T_IN0, T_IN1)) * (1.0 - ease(ramp(ta, T_OUT0, T_OUT1))); drin = wi > 0.5
        L = None; aL = pulse(ta, 866.6, 873.9, 0.4, 0.5)
        if aL > 0:
            lc = KG.lupencam(self.pf, self.pf_az + 4 - 8 * ramp(ta, 866.6, 873.9), 9.0, 7.0, 1.0, 28)
            def extra(hell):
                hell(3.4); R.draw(self.m_pf, M=innen.place(self.pf[0], self.pf[1], self.pf[2], self.pf_ang)); hell(1.0); F, J, fl = self.fackeln(ta); self.p_f.draw(F, 0.5 * fl, FACKEL, emis=1.6)
            L = Wt.lupenbild(lc, t, extra=extra, nacht=0.52, volk=False, kaiphas=False)
        arr = None; cam = None
        if wi < 0.999:
            cam = self.kamera(ta) if ta < 890 else self.kamera_hof(ta); arr = self.bild_aussen(cam, ta, t).astype(np.float32)
        if wi > 0.001:
            ci = self.kamera_innen(ta); ai = self.bild_innen(ci, ta).astype(np.float32); arr = ai if arr is None else arr * (1 - wi) + ai * wi
            if drin: cam = ci
        o = Overlay(cam); aa = (1 - wi) if not drin else wi                                                     # Schrift der jeweiligen Welt blendet mit
        if not drin: self.schrift_aussen(o, cam, ta, L, aL, aa)
        else: self.schrift_innen(o, cam, ta, aa)
        tag = 4 if ta < 874.8 else 5
        KG.uhr(o, tag, 1.0, zusatz="NIGHT" if ta < 874.8 else "1 A.M.", marke=(5, "PASSOVER", 1.0) if tag == 4 else None)
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        a = np.asarray(im.convert("RGB")); f = KG.blende(ta, A0, A1 + 9, 0.45)                                   # am Ende KEINE Blende: k12 schliesst im Hof an
        return a if f >= 0.999 else (a.astype(np.float32) * f).astype(np.uint8)

    def schrift_aussen(self, o, cam, ta, L, aL, aa):
        s = self.s_von(ta); F, J, fl = self.fackeln(ta)
        KG.schild(o, (J[0], J[1], J[2] + 4), "THE ARREST PARTY", aa * pulse(ta, 836.4, 842.2, 0.4, 0.5), dx=-150, dy=-120, size=28, fill=AMBER, sub="torches · one prisoner", dot=False)
        KG.schild(o, (165, -100, 60), "TEMPLE WALL", aa * pulse(ta, 845.8, 849.0, 0.35, 0.5), dx=90, dy=-90, size=26)
        KG.schild(o, (-110, -560, 30), "LOWER CITY", aa * pulse(ta, 848.2, 852.6, 0.35, 0.5), dx=90, dy=70, size=26)
        KG.schild(o, (-420, -470, 70), "UPPER CITY", aa * pulse(ta, 851.0, 855.0, 0.35, 0.5), dx=-160, dy=-110, size=26, sub="where the rich live")
        a = aa * pulse(ta, 846.2, 861.4, 0.5, 0.6)
        if a > 0:                                                                   # Streckenzaehler aus der echten Weglaenge im Modell
            km = max(s, 0.0); txt = f"{int(km // 10 * 10):,} m".replace(",", " ") if km < 1000 else "MORE THAN 1 KM"
            KG.tafel(o, txt, "through the sleeping city · route assumed", a, breite=470)
        KG.quelle(o, "ROUTE NOT RECORDED · SHOWN: A PLAUSIBLE WAY", aa * pulse(ta, 838.0, 861.4, 0.6, 0.6))
        a = aa * pulse(ta, 855.4, 861.6, 0.5, 0.5)                                 # die Stadt schlaeft
        if a > 0:
            for i, p in enumerate(self.zzz):
                q = cam.px(p)
                if q is None or not (40 < q[0] < 1880 and 150 < q[1] < 860): continue
                ph = (ta * 0.45 + self.zph[i]) % 1.0; al = a * math.sin(math.pi * ph) * 0.85
                for k_, (dx, dy, sz) in enumerate(((0, 0, 17), (12, -15, 21), (27, -33, 26))): o.text((q[0] + dx, q[1] + dy - 26 * ph), "z", "Inter-Bold.otf", sz, TEXT, al * (0.55 + 0.2 * k_), "m", 0, shadow=True)
            KG.schild(o, (-250, -330, 60), "TENS OF THOUSANDS OF PILGRIMS", a * ramp(ta, 856.0, 856.6), dx=-40, dy=-170, size=28, sub="asleep", dot=False)
        a1 = aa * pulse(ta, 861.9, 866.2, 0.35, 0.5)                               # die erste Bedingung von Montagabend (k07): erfuellt
        if a1 > 0:
            o.plate((70, 900, 590, 1024), 0.85 * a1); o.text((96, 916), "1", "Inter-Bold.otf", 32, TEXT_DIM, a1, "l", 0, shadow=False); o.text((136, 916), "QUIETLY", "Inter-Bold.otf", 32, AMBER, a1, "l", 1.5, shadow=False)
            o.text((96, 968), "2", "Inter-Bold.otf", 32, TEXT_DIM, a1, "l", 0, shadow=False); o.text((136, 968), "BEFORE THE FESTIVAL", "Inter-Bold.otf", 32, TEXT_DIM, a1 * 0.8, "l", 1.5, shadow=False)
            h = a1 * ramp(ta, 864.6, 865.1)
            if h > 0: o.line([(330, 934), (344, 950), (372, 916)], GRUEN, 5.0, h)
        q = self.folger(ta)
        if L is not None: KG.lupe(o, L, (1500, 600), 190, cam.px(q), aL * aa, KG.BLAU_T, "ONE FOLLOWS", "keeping to the shadows", seite="u")
        KG.schild(o, q, "ONE OF THE ELEVEN", aa * pulse(ta, 871.2, 874.6, 0.3, 0.5), dx=-170, dy=-110, size=26, fill=KG.BLAU_T, dot=False)
        hp = (self.hofp[0], self.hofp[1], self.hofp[2] + 12)
        KG.schild(o, hp, "HOUSE OF THE HIGH PRIEST", aa * pulse(ta, 873.6, 877.0, 0.4, 0.3), dx=-90, dy=-130, size=28, fill=AMBER, sub="location assumed")
        if ta > 900:                                                                # Schluss im Hof: der blaue Punkt draussen am Tor
            KG.schild(o, self.folger(ta), "AT THE GATE", aa * ramp(ta, 913.7, 914.1), dx=110, dy=-90, size=26, fill=KG.BLAU_T, dot=False)

    def schrift_innen(self, o, cam, ta, aa):
        def kopf(x, y, h=1.92): return (x, y, h)
        KG.tafel(o, "THE HIGH PRIEST'S HOUSE  ·  1 A.M.", "a hearing by night – who and how many were present is not known", aa * pulse(ta, 877.6, 885.2, 0.5, 0.5))
        KG.tafel(o, "NEEDED: A CHARGE THAT HOLDS", None, aa * pulse(ta, 885.8, 895.9, 0.4, 0.5))
        Z = self.zeugen(ta); p1 = kopf(Z[0][1], Z[0][2]); p2 = kopf(Z[1][1], Z[1][2])
        b1 = pulse(ta, 891.4, 895.9, 0.22, 0.3); b2 = pulse(ta, 893.5, 895.9, 0.22, 0.3)
        blase.zeichne(o, cam, p1, "k11_riss", aa * b1, "r", 1.25); blase.zeichne(o, cam, p2, "k11_drei", aa * b2, "l", 1.25)
        un = aa * pulse(ta, 894.4, 895.9, 0.2, 0.3); q1, q2 = cam.px(p1), cam.px(p2)
        if un > 0 and q1 and q2:                                                    # die Aussagen stimmen nicht ueberein
            mx, my = (q1[0] + q2[0]) / 2, min(q1[1], q2[1]) - 70; o.dot((mx, my), 30, (10, 15, 25), 0.9 * un, outline=RED)
            for dy in (-7, 7): o.line([(mx - 14, my + dy), (mx + 14, my + dy)], RED, 4.0, un)
            o.line([(mx - 9, my + 17), (mx + 9, my - 17)], RED, 4.0, un)
        blase.zeichne(o, cam, kopf(self.jx, 4.0, 1.88), "k11_punkte", aa * pulse(ta, 896.3, 898.6, 0.22, 0.3), "l", 1.2)
        # die eine Frage und die Antwort (Mk 14,61–62)
        aq = aa * pulse(ta, 903.2, 907.9, 0.25, 0.4); qk = cam.px(kopf(self.kx(ta), 4.0, 2.0))
        if aq > 0 and qk:
            x, y = qk[0] - 250, max(150, qk[1] - 150); o.plate((x, y, x + 440, y + 64), 0.92 * aq, border=AMBER); o.text((x + 220, y + 14), "ARE YOU THE MESSIAH?", "Inter-Bold.otf", 32, AMBER, aq, "m", 1.5, shadow=False)
            o.line([(x + 250, y + 64), (qk[0], qk[1] - 16)], AMBER, 2.0, aq * 0.9)
        ai = aa * pulse(ta, 906.7, 910.2, 0.2, 0.5); qj = cam.px(kopf(self.jx, 4.0, 1.95))
        if ai > 0 and qj:
            x, y = qj[0] + 40, max(150, qj[1] - 140); o.plate((x, y, x + 170, y + 64), 0.92 * ai, border=KG.BLAU_T); o.text((x + 85, y + 14), "I AM.", "Inter-Bold.otf", 32, KG.BLAU_T, ai, "m", 1.5, shadow=False)
            o.line([(x + 40, y + 64), (qj[0], qj[1] - 16)], KG.BLAU_T, 2.0, ai * 0.9)
        KG.quelle(o, "MARK 14:55–64", aa * pulse(ta, 888.4, 913.2, 0.5, 0.3))
        blase.zeichne(o, cam, kopf(self.kx(ta), 4.0, 1.98), "k11_zeugen", aa * pulse(ta, 910.5, 912.6, 0.2, 0.3), "r", 1.3)
        KG.tafel(o, "HE TEARS HIS ROBE", "the sign for blasphemy heard", aa * pulse(ta, 908.6, 912.5, 0.3, 0.3))
        KG.tafel(o, "THE ROOM AGREES", None, aa * pulse(ta, 912.8, 913.6, 0.2, 0.2))


if __name__ == "__main__": run(Szene())
