"""k11 – Der Rueckweg und das Verhoer (13:55,8–15:14,2). Die Fackeln ziehen von Gethsemane denselben Weg zurueck (stadt.WEG_GETHSEMANE:
Tal – Stadttor im Suedosten), am Fuss der Tempelmauer entlang, durch die Gassen (stadt.GASSEN) hinauf in die Oberstadt, durch das Tor in den
Hof des Hohepriesters; einer folgt im Schatten. 1 Uhr: im Saal im Obergeschoss (stadt.KAIPHAS_SAAL, das Dach oeffnet sich am Ort) – Zeugen
widersprechen sich, die eine Frage, "I am", der Riss im Gewand. Schluss: hinab in den Hof ans Kohlenfeuer (dort schliesst die Petrus-Szene an).
ANFANG: exakt K_10_11 (Fackelring um die blaue Marke im Hain, Nacht, keine Blende). ENDE: exakt K_11_12 (Hof, Feuer, Petrus am Tor).
ANNAHMEN: der Weg des Trupps ist NICHT ueberliefert (im Bild gekennzeichnet); Lage und Form des Hauses angenommen (stadt.haus_kaiphas);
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
if not hasattr(KG, "_k11_misch"): KG._k11_misch = KG.licht_misch      # das unveraenderte Gemisch (mit_mond ersetzt KG.licht_misch zeitweise)

A0, A1 = 835.8, 914.2       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
BERN = (1.0, 0.72, 0.27); FACKEL = (1.0, 0.62, 0.24); GRUEN = (70, 190, 120)
NACHT = 0.84                # wie k10 am Schluss: Mondnacht, lesbar …
HELL = 1.7                  # … Himmel/Mond/Boden um diesen Faktor aufgehellt, Bauten (m_bau) auf 0,72, Mond im Suedosten (Schatten nach Nordwesten)
MOND = (129.3, 40.2); BAU = 0.72; HELL_INNEN = 0.9; HELL_L = 1.2
T_AUF0, T_AUF1 = 876.4, 877.7        # das Dach oeffnet sich (Ueberblendung geschlossen -> offen, Aussen- -> Innenlicht)
T_ZU0, T_ZU1 = 913.05, 913.95        # … und schliesst sich wieder
T_AN = 864.6                         # die Spitze des Zugs steht vor dem Tor
WARM = (1.0, 0.70, 0.40)
RW, RD, RH = 13.0, 8.5, 4.8          # Saal (m); liegt im Haus bei x' -6.5 … 6.5, y' 10.6 … 19.1 (Nordfluegel, Obergeschoss)
RX0, RY0 = -6.5, 10.6; CX0, CX1 = -6.9, 8.6      # Ausschnitt des Nordfluegels, der sich oeffnet (x'); oestlich des Saals ein Vorraum
CM = (6.8, 4.2)                      # Mitte des Saals: dort steht der Gefangene
# Schlussbild von k10 (k10_gethsemane.Szene.fackeln(835.8)): Orte der 26 Fackelflammen im Ring und der Gefangene in der Mitte – hier beginnt k11.
JW0 = (421.92, 155.86)
RING0 = np.array([[418.72, 157.37, 7.65], [418.15, 152.31, 7.38], [423.38, 152.68, 8.74], [426.71, 156.16, 9.7], [418.35, 156.2, 7.51], [419.77, 151.55, 7.79], [424.54, 153.19, 9.07], [426.29, 157.77, 9.63],
                  [418.18, 154.91, 7.43], [421.32, 150.76, 8.18], [425.01, 154.41, 9.23], [426.16, 158.2, 9.6], [419.07, 153.89, 7.63], [423.05, 151.16, 8.63], [425.52, 155.52, 9.39], [417.19, 157.27, 7.24],
                  [419.8, 152.89, 7.81], [424.76, 151.54, 9.08], [425.34, 156.76, 9.38], [417.12, 155.57, 7.18], [420.91, 152.25, 8.09], [426.07, 152.77, 9.45], [425.13, 157.88, 9.36], [417.19, 153.82, 7.16],
                  [422.21, 152.43, 8.43], [426.87, 154.38, 9.69]])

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

def _wickel(a): return (a + math.pi) % (2 * math.pi) - math.pi


class _Teil(Rahmen):
    """Rahmen, der die Kisten von stadt.haus_kaiphas in zwei Netze sortiert: 'rest' (bleibt) und 'deckel' (Dach, Hofwand und Galerie-Aufbau
    ueber dem Saal – das, was sich oeffnet). Geschlossen = rest + deckel = das Haus genau wie im Modell."""
    def __init__(self, o, a, deckel, zk):
        Rahmen.__init__(self, o, a); self.gd = deckel; self.OG = zk + 5.0; self.top = zk + 10.6
    def kiste(self, g, x0, y0, z0, x1, y1, z1, col, emi=0.0):
        K = lambda ziel, a, b, c, d, e, f: Rahmen.kiste(self, ziel, a, b, c, d, e, f, col, emi)
        OG, top = self.OG, self.top; xa, xb = min(x0, x1), max(x0, x1); ya, yb = min(y0, y1), max(y0, y1)
        if xb - xa > 20 and ya >= 6.7 and abs(yb - 10.0) < 0.02 and z0 >= OG - 0.35:   # Galerieplatte und Schattendach endeten genau in der Saalwand (y' = 10) und
            x0, x1 = (xa - 0.2 if abs(xa + 14.0) < 0.02 else xa), (xb + 0.2 if abs(xb - 14.0) < 0.02 else xb)   # in den Fluegelwaenden (x' = +-14): zwei Flaechen in einer Ebene
            y0, y1 = ya, 10.2; xa, xb, yb = x0, x1, y1                                  # flackerten bei Kamerafahrt (Runde 5) -> 0,2 m in die Wand hinein
        def quer(z_0, z_1):                                                      # in x' an den Schnittkanten teilen
            if xa < CX0: K(g, xa, y0, z_0, min(xb, CX0), y1, z_1)
            if xb > CX1: K(g, max(xa, CX1), y0, z_0, xb, y1, z_1)
            if xb > CX0 and xa < CX1: K(self.gd, max(xa, CX0), y0, z_0, min(xb, CX1), y1, z_1)
        if ya >= 9.9 and yb <= 20.3 and z1 > OG + 0.5 and z0 < OG - 1.0 and xb - xa > 40: K(g, x0, y0, z0, x1, y1, OG - 0.38); quer(OG - 0.4, z1); return    # Nordfluegel: unten bleibt, oben teilen
        if ya >= 9.9 and z0 >= OG - 0.01: quer(z0, z1); return                    # Dach, Bruestung, Fenster und Tueren des Obergeschosses am Nordfluegel
        if ya >= 6.7 and yb <= 10.3 and z0 >= OG - 0.01:                         # Galerie vor dem Saal: Bruestung und Schattendach
            quer(z0, z1); return
        K(g, x0, y0, z0, x1, y1, z1)
    def saeulen(self, g, xs, ys, z0, z1, r, col):
        if z0 >= self.OG - 0.01:                                                  # obere Saeulen der Galerie
            xs = np.atleast_1d(xs); m = (xs > CX0) & (xs < CX1)
            if m.any(): Rahmen.saeulen(self, self.gd, xs[m], ys, z0, z1, r, col)
            if (~m).any(): Rahmen.saeulen(self, g, xs[~m], ys, z0, z1, r, col)
        else: Rahmen.saeulen(self, g, xs, ys, z0, z1, r, col)


class Szene:
    name = "k11"; DUR = A1 - A0; out = "k11_verhoer.mp4"

    def __init__(self):
        orig = stadt.haus_kaiphas; stadt.haus_kaiphas = lambda g, G: None            # das Haus zeichnet die Szene selbst (zum Oeffnen in zwei Teilen)
        hs = stadt.haeuser
        def haeuser_merken(g, G): hs(g, G); self._ghaus = g                          # Waende der Haeuser merken (der Verfolger geht an ihnen entlang)
        stadt.haeuser = haeuser_merken
        try: self.W = Wt = KG.Welt()
        finally: stadt.haus_kaiphas = orig; stadt.haeuser = hs
        self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        self.Rk = Rk = Rahmen(stadt.KAIPHAS, stadt.KAIPHAS_DREH); self.zk = zk = float(G.h(*stadt.KAIPHAS)); self.F = F = zk + 0.3; self.OG = OG = zk + 5.0
        g = Geo(); gd = Geo(); RahmenAlt = stadt.Rahmen; teil = _Teil(stadt.KAIPHAS, stadt.KAIPHAS_DREH, gd, zk); stadt.Rahmen = lambda o, a: teil
        try: orig(g, G)
        finally: stadt.Rahmen = RahmenAlt
        PF = stadt.PFLASTER; Rahmen.kiste(teil, g, CX0, 10.04, OG - 0.4, CX1, 10.23, OG - 0.006, PF * 0.95)       # Schwelle zwischen Galerie und Saal
        Rahmen.kiste(teil, g, 6.9, 10.04, OG - 0.4, CX1, 20.0, OG - 0.02, PF * 0.80)                              # Boden des Vorraums oestlich des Saals
        self.m_haus = R.mesh(g); self.m_deckel = R.mesh(gd)
        netze0 = S.netze; S.netze = lambda: netze0() + [self.m_haus, self.m_deckel]                               # das Haus wirft seinen Mondschatten
        self.mdir = KG._richtung(*MOND); self.mondlicht(HELL); Wt.schatten(False)                                 # Schattenkarte des Mondes (wie k10)
        def sdraw(volk=1.0, nacht=0.0, fackeln=0.0, rauch=0.24, soldaten=1.0):                                   # die Stadt wie am Schluss von k10: Bauten gedaempft
            R.draw(S.m_gel); R.stein = 1.0; Wt.hell(BAU); R.draw(S.m_bau); Wt.hell(1.0); R.stein = 0.0; R.draw(S.m_haus); R.draw(S.m_baum)
            if nacht > 0: R.draw(S.m_licht, emis=nacht)
        S.draw = sdraw
        # ---- die Stadt schlaeft: die Lampen gehen aus (843–846); nur wenige bleiben. Am Anfang stehen sie wie in k10 (gleiche Haeuser).
        H = stadt.HAUS; alt = dict(H); n = len(alt["x"]); K0 = np.random.default_rng(3).random(n) < 0.6; ks = K0 & (np.random.default_rng(41).random(n) < 0.12)
        def lampen(k): gl = Geo(); stadt.kisten(gl, alt["x"][k], alt["y"][k], 0.2, 0.55, alt["dreh"][k], alt["z"][k] + 0.9, alt["z"][k] + 2.2, stadt.FEUER, 9.0); return gl
        gl = lampen(ks); H.update({k_: alt[k_][:0] for k_ in ("x", "y", "z", "dreh")})
        try: stadt.lichter(gl, G, seed=3)                                             # Fackeln an den Hallen, Altarfeuer, Kohlenfeuer – ohne die Hauslampen
        finally: H.update(alt)
        S.m_licht = R.mesh(gl); self.m_aus = R.mesh(lampen(K0 & ~ks))
        # ---- der Weg (ANNAHME): Hain – Tal – Stadttor Suedost (WEG_GETHSEMANE rueckwaerts) – Gasse zum Platz vor den Hulda-Toren – Fuss der Suedmauer –
        #      Talstrasse – Gasse hinauf in die Oberstadt (GASSEN) – Tor – Hof
        self.geth = (*JW0, float(G.h(*JW0)) + 1.6); tor_k = stadt.KAIPHAS_TOR[:2]
        L = [JW0] + [tuple(p) for p in stadt.WEG_GETHSEMANE[::-1]] + [tuple(p) for p in stadt.GASSEN[0][1:]] + [(-40, -262), (-86, -272), (-98, -360)] \
            + [tuple(p) for p in stadt.GASSEN[1]] + [tuple(Rk.P(27.5, 0.0)), tuple(tor_k), tuple(Rk.P(16.0, 0.0)), tuple(Rk.P(9.0, 0.0))]
        P, u = KG.weg(L, 2.5); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); self.u = u = np.concatenate([[0], np.cumsum(seg)]); z = G.h(P[:, 0], P[:, 1]).astype(float)
        Rs, Ls = stadt.kante(stadt.SW, stadt.SO); xs = (P[:, 0] - stadt.SW[0]) * Rs.c + (P[:, 1] - stadt.SW[1]) * Rs.s; ys = -(P[:, 0] - stadt.SW[0]) * Rs.s + (P[:, 1] - stadt.SW[1]) * Rs.c
        z = np.where((xs > 8) & (xs < 236) & (ys > -66) & (ys < 5), np.maximum(z, stadt.OPHEL), z)             # Platz vor den Hulda-Toren
        kx = (P[:, 0] - stadt.KAIPHAS[0]) * Rk.c + (P[:, 1] - stadt.KAIPHAS[1]) * Rk.s; z = np.where((kx < 29.0) & (u > u[-1] - 60), F, np.where((kx < 33.8) & (u > u[-1] - 60), np.maximum(z, F - (kx - 29.0) / 4.8 * 1.6), z))
        self.P = np.stack([P[:, 0], P[:, 1], z], 1); self.l_weg = R.lines(self.P + np.array([0, 0, 1.2]))
        def s_bei(x, y): return float(u[int(np.argmin(np.hypot(P[:, 0] - x, P[:, 1] - y)))])
        self.s_tor = s_bei(150, -312); self.s_sw = s_bei(-40, -262); self.s_tal = s_bei(-100, -470); self.s_end = float(u[-1]); self.s_kt = s_bei(*tor_k)
        s1k = 1000.0 if self.s_tal < 990 else self.s_tal + 20
        self.skeys = [(828.0, 0.0), (836.5, 0.0), (842.0, self.s_tor), (847.4, self.s_sw), (850.2, self.s_tal), (853.9, s1k), (T_AN, self.s_kt - 4.0), (T_AN + 12.0, self.s_kt + 13.0), (890.0, self.s_end + 62.0)]
        self.nt = 26; rr = np.random.default_rng(8); self.off = np.sort(rr.uniform(0, 46, self.nt)); self.lat = rr.normal(0, 0.8, self.nt); self.ph = rr.uniform(0, 6.28, self.nt); self.jo = 24.0
        w = rr.uniform(0, 6.283, self.nt); rad = rr.uniform(3.0, 8.5, self.nt); self.park = np.array([Rk.P(1.5 + rad[i] * math.cos(w[i]) * 1.2, rad[i] * math.sin(w[i]) * 0.95) for i in range(self.nt)])
        ri = np.argsort(-((RING0[:, 0] - JW0[0]) * (375.5 - JW0[0]) + (RING0[:, 1] - JW0[1]) * (138.3 - JW0[1])))     # wer dem Ausgang am naechsten steht, geht voran
        self.ring = RING0[ri, :2]; self.ring_z = RING0[ri, 2]
        self.p_f = KG.Punkte(Wt, self.nt + 2, emi=4.0); self.p_b = KG.Punkte(Wt, 2)
        self.tor_k = (*tor_k, F); self.hofp = (*Rk.P(0, 0), F)
        # ---- der eine, der folgt: in der Gasse zur Oberstadt, dicht an den Hauswaenden (Lupe in Echtzeit: er geht, bleibt stehen, geht weiter)
        Gs = np.array(stadt.GASSEN[1], float); self.gs, _ = KG.weg(Gs, 0.5); gz = G.h(self.gs[:, 0], self.gs[:, 1]).astype(float) + 0.22
        gl_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.gs, axis=0), axis=1))]); self.gs = np.stack([self.gs[:, 0], self.gs[:, 1], gz], 1); self.gs_L = float(gl_[-1])
        self._waende(gl_)                                                           # setzt self.f0 (wo er bei 866 s ist), self.SEITE, self.wand(s)
        self.fkeys = [(860.0, -1.2), (866.0, 0.0), (868.5, 3.2), (870.3, 3.3), (872.6, 6.0), (873.7, 6.2), (876.0, 8.6), (906.0, self.gs_L - self.f0 + 11.0), (920.0, self.gs_L - self.f0 + 11.0)]
        fol = lambda ph: KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), walk=ph, tempo="schleichen", lean=0.10, nod=-0.04, sandalen=(0.30, 0.2, 0.13))
        self.fo_geh = KG.Geher(Wt, fol, n=14, schritt=1.15, steh=KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), lean=0.10, nod=-0.08, turn=0.0, arms=((0.40, 1.35), (0.1, 0.4)), sandalen=(0.30, 0.2, 0.13)))
        self.m_petrus = R.mesh(KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), lean=0.06, nod=-0.02, turn=-0.3, sandalen=(0.30, 0.2, 0.13)))
        rr = np.random.default_rng(12); k = np.where((alt["x"] > -640) & (alt["x"] < 20) & (alt["y"] > -800) & (alt["y"] < -150))[0]; k = rr.choice(k, 16, replace=False)
        self.zzz = np.stack([alt["x"][k], alt["y"][k], alt["z"][k] + 9.0], 1); self.zph = rr.uniform(0, 1, 16)
        self._hof(); self._innen(); self._kamera()

    def _waende(self, gl_):
        """Sucht in der Gasse zur Oberstadt ein Stueck mit durchgehender Hauswand auf einer Seite und merkt sich den Wandabstand je Meter:
        der Verfolger geht 0,55 m vor der ECHTEN Wand des Modells (keine Kulisse)."""
        D = self._ghaus.data(); T = D[:, :3].reshape(-1, 3, 3); N = D[::3, 3:6]; gs = self.gs; lo = gs[:, :2].min(0) - 30; hi = gs[:, :2].max(0) + 30
        k = (np.abs(N[:, 2]) < 0.3) & (np.ptp(T[:, :, 2], axis=1) > 2.0) & (T[:, 0, 0] > lo[0]) & (T[:, 0, 0] < hi[0]) & (T[:, 0, 1] > lo[1]) & (T[:, 0, 1] < hi[1]); T = T[k].astype(float)
        d01 = np.hypot(T[:, 0, 0] - T[:, 1, 0], T[:, 0, 1] - T[:, 1, 1]); A = T[:, 0, :2]; B = np.where((d01 > 0.05)[:, None], T[:, 1, :2], T[:, 2, :2]); zlo = T[:, :, 2].min(1)
        S = np.arange(max(0.0, self.gs_L - 135.0), self.gs_L - 62.0, 0.5); Dw = np.full((2, len(S)), 30.0)
        for i, s in enumerate(S):
            q, w = KG.auf_weg(gs, s); c = q[:2]; m = np.hypot(A[:, 0] - c[0], A[:, 1] - c[1]) < 30; a_, b_ = A[m], B[m]; ok = zlo[m] < q[2] + 1.0
            for j, sg in enumerate((1.0, -1.0)):                                     # links (+) und rechts (-) der Gehrichtung
                n = np.array([-math.sin(w), math.cos(w)]) * sg; e = b_ - a_; den = n[0] * e[:, 1] - n[1] * e[:, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den)
                t_ = ((a_[:, 0] - c[0]) * e[:, 1] - (a_[:, 1] - c[1]) * e[:, 0]) / den; u_ = ((a_[:, 0] - c[0]) * n[1] - (a_[:, 1] - c[1]) * n[0]) / den; g_ = ok & (t_ > 0.3) & (u_ >= 0) & (u_ <= 1)
                if g_.any(): Dw[j, i] = float(t_[g_].min())
        best = None; n12 = int(13.0 / 0.5)
        for j in range(2):
            for i in range(0, len(S) - n12):
                mx = Dw[j, i:i + n12].max(); mn = Dw[j, i:i + n12].min(); wert = mx + 0.6 * (mx - mn)
                if mn > 1.6 and (best is None or wert < best[0]): best = (wert, j, i)
        _, j, i = best; self.SEITE = 1.0 if j == 0 else -1.0; self.f0 = float(S[i] + 2.0); d = Dw[j].copy()
        d = np.array([d[max(0, a - 2):a + 3].min() for a in range(len(d))]); d = np.convolve(np.pad(d, 3, mode="edge"), np.ones(7) / 7.0, "valid"); self._wS = S; self._wD = np.minimum(d, 7.0)
        print("k11 Verfolger: Seite", self.SEITE, "Wandabstand", np.round(Dw[j, i:i + n12], 1).tolist(), "f0", self.f0, "von", self.gs_L, flush=True)

    def wand(self, s): return float(np.interp(s, self._wS, self._wD))

    # -------------------------------------------------------------------------------------------- der Hof: Kohlenfeuer, Knechte, Wachen (Mk 14,54)
    def _hof(self):
        R = self.R; Rk = self.Rk; F = self.F; g = Geo(); fx, fy = Rk.P(0, 0); self.feuer = (fx, fy, F)
        g.revolve([(0.62, F), (0.70, F + 0.10), (0.66, F + 0.34), (0.52, F + 0.36), (0.50, F + 0.22)], 14, (0.30, 0.27, 0.24), center=(fx, fy, 0), smooth=False)      # Kohlenbecken aus Stein
        g.revolve([(0.50, F + 0.24), (0.30, F + 0.31), (0.02, F + 0.33)], 12, (0.95, 0.36, 0.10), 5.0, center=(fx, fy, 0), smooth=False)                       # Glut
        rr = np.random.default_rng(4)
        for i in range(14): a = rr.uniform(0, 6.28); r_ = rr.uniform(0.05, 0.42); g.sphere((fx + r_ * math.cos(a), fy + r_ * math.sin(a), F + 0.33), rr.uniform(0.05, 0.09), (0.10, 0.08, 0.07) if i % 3 else (1.0, 0.55, 0.15), 0.0 if i % 3 else 7.0, 6, 4)
        leute = [(1.55, 20, "knecht", 0), (1.7, 75, "magd", 1), (1.6, 140, "knecht", 2), (1.75, 195, "wache", 3), (1.6, 250, "knecht", 4), (1.8, 310, "wache", 5), (2.7, 105, "knecht", 1), (2.9, 225, "knecht", 3)]
        for (rad, grad, art, i) in leute:
            a = math.radians(grad); x, y = Rk.P(rad * math.cos(a), rad * math.sin(a)); ang = math.atan2(fy - y, fx - x); hand = ((0.34, 0.10, 1.02), (0.34, -0.10, 1.02))
            if art == "wache":
                f = KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), reach=((0.32, 0.10, 1.0), (0.26, -0.26, 1.15)), turn=0.2 * (i - 4))
                innen.limb(f, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8)
            elif art == "magd": f = KG.pilger_figur(i, 1.62, frau=True, reach=hand, nod=0.08)
            else: f = KG.pilger_figur(i, 1.66 + 0.03 * i, reach=hand if rad < 2 else None, nod=0.06, turn=0.25 * (i % 3 - 1), lean=0.05)
            innen.put(g, f, x, y, F, ang)
        for (px, py, ang_) in ((17.5, 3.4, math.pi), (-11.2, 8.4, -1.2)):                                                                          # Wache am Tor, Wache an der Treppe
            f = KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), reach=(None, (0.26, -0.26, 1.15)))
            innen.limb(f, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8); x, y = Rk.P(px, py); innen.put(g, f, x, y, F, ang_ + stadt.KAIPHAS_DREH)
        self.m_hof = R.mesh(g)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 7.0, 10, 8); self.m_flamme = R.mesh(g); self.fl_o = [(rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 6.28), rr.uniform(0.8, 1.2)) for _ in range(7)]
        self.pt = (*Rk.P(25.6, 1.25), F)                                             # Petrus: draussen am Tor, an den Torpfosten gedrueckt

    def hof_zeichnen(self, ta, hell):
        R = self.R; hell(1.0); R.draw(self.m_hof, glow=(0.035, 0.016, 0.0)); fx, fy, F = self.feuer
        for (dx, dy, ph, gr) in self.fl_o:
            h = gr * (0.17 + 0.07 * math.sin(ta * 8.3 + ph) + 0.04 * math.sin(ta * 15.1 + 2 * ph)); M = innen.tr(fx + dx, fy + dy, F + 0.33 + h) @ innen.sc(0.07 * gr, 0.07 * gr, h); R.draw(self.m_flamme, M=M)

    def aussenlichter(self, ta):
        """Punktlichter des Aussenbilds: am Anfang der Schein von vier Fackeln (wie am Schluss von k10), spaeter das Kohlenfeuer im Hof."""
        a = 1.0 - ramp(ta, 840.5, 842.8)
        if a <= 0: return [self.feuerlicht(ta)]
        F = self.fackeln(ta)[0]; return [innen.oellicht(tuple(F[i]), ta, 1.25 * a, 15.0, (1.0, 0.56, 0.24), nr=n) for n, i in enumerate((0, 9, 16, 21))]

    def feuerlicht(self, ta): return innen.oellicht((self.feuer[0], self.feuer[1], self.feuer[2] + 0.75), ta, 1.15, 15.0, (1.0, 0.56, 0.24), nr=5)

    # -------------------------------------------------------------------------------------------- der Saal im Obergeschoss (steht im Haus)
    def _innen(self):
        R = self.R; I = innen; wand = (0.80, 0.74, 0.62); stein = (0.66, 0.62, 0.54)
        self.Mr = I.place(*self.Rk.P(RX0, RY0), self.OG, stadt.KAIPHAS_DREH)
        g = I.raum(RW, RD, RH, wand=wand, boden=(0.62, 0.56, 0.47), offen=("s",), tuer=("e", RD - 3.0, 1.3, 2.3, 1.45),
                   nischen=[("n", 1.9, 0.55, 1.25, 1.85), ("n", 5.0, 0.55, 1.25, 1.85), ("n", 8.6, 0.55, 1.25, 1.85), ("n", 11.6, 0.55, 1.25, 1.85), ("w", 2.0, 0.55, 1.25, 1.85), ("w", 6.6, 0.55, 1.25, 1.85)])
        for i, p in enumerate(g.nischen): I.put(g, I.oellampe() if i % 2 == 0 else I.krug(0.30), p[0], p[1], p[2], 0.0 if i < 4 else 0.0)
        for (x, y) in ((0.45, RD - 0.42), (RW - 0.45, RD - 0.42), (3.45, RD - 0.42), (10.2, RD - 0.42)): I.put(g, I.saeule(RH, 0.24, (0.84, 0.80, 0.72)), x, y, 0.0)
        I.rbox(g, (0.0, 4.02, RH - 0.34), (RW, 4.26, RH - 0.10), (0.36, 0.26, 0.17), 0.02)                                # ein Balken quer; daran haengt die Lampe
        I.limb(g, (6.3, 4.14, RH - 0.34), (6.3, 4.14, 3.42), 0.012, 0.012, (0.42, 0.33, 0.20), 6); g.revolve([(0.02, 3.42), (0.26, 3.36), (0.30, 3.30), (0.22, 3.24), (0.02, 3.22)], 14, (0.62, 0.46, 0.22), center=(6.3, 4.14, 0))
        for k in range(4): a = k * math.pi / 2 + 0.4; g.sphere((6.3 + 0.27 * math.cos(a), 4.14 + 0.27 * math.sin(a), 3.39), 0.035, (1.0, 0.74, 0.36), 8.0, 8, 6)
        self.staender = [(0.95, RD - 0.9), (RW - 0.95, RD - 0.9), (1.0, 1.9)]
        for (x, y) in self.staender: I.put(g, I.lampenstaender(1.55), x, y, 0.0)
        self.lampen = [((6.3, 4.14, 3.12), 13.0, 0.56), ((0.95, RD - 0.9, 1.72), 7.5, 0.60), ((RW - 0.95, RD - 0.9, 1.72), 7.5, 0.55), ((1.0, 1.9, 1.72), 7.0, 0.50)]
        self.seats = []; R_ = 3.4
        for i, phi in enumerate(list(np.radians(np.linspace(62, 150, 7))) + list(np.radians((205, 222)))):                # Sitze im Bogen um den Gefangenen
            x, y = CM[0] + R_ * math.cos(phi), CM[1] + R_ * math.sin(phi); f = phi + math.pi; self.seats.append((x, y, f))
            b = Geo(); I.rbox(b, (-0.30, -0.36, 0.0), (0.30, 0.36, 0.40), stein, 0.02); I.rbox(b, (-0.28, -0.34, 0.40), (0.28, 0.34, 0.455), ((0.50, 0.20, 0.16), (0.30, 0.32, 0.46), (0.52, 0.42, 0.22))[i % 3], 0.02)
            I.put(g, b, x - 0.12 * math.cos(f), y - 0.12 * math.sin(f), 0.0, f)
        b = Geo(); hz = (0.46, 0.33, 0.21)                                                                             # sein Stuhl: Lehne, Armlehnen, Polster, auf einer Stufe
        I.rbox(b, (-0.75, -0.75, 0.0), (0.75, 0.75, 0.16), stein, 0.02); I.rbox(b, (-0.36, -0.40, 0.16), (0.36, 0.40, 0.62), hz, 0.02); I.rbox(b, (-0.36, -0.40, 0.62), (-0.27, 0.40, 1.55), hz, 0.02)
        for sg in (-1, 1): I.rbox(b, (-0.36, sg * 0.40 - 0.045, 0.62), (0.32, sg * 0.40 + 0.045, 0.88), hz, 0.02)
        I.rbox(b, (-0.26, -0.34, 0.62), (0.34, 0.34, 0.70), (0.46, 0.18, 0.38), 0.02); I.put(g, b, 2.0, CM[1], 0.0, 0.0)
        self.wp = (8.1, 5.3)                                                        # Wache des Hohepriesters (keine Roemer): dunkler Mantel, Stab
        w = KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), reach=(None, (0.26, -0.26, 1.15)))
        I.limb(w, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8); I.put(g, w, self.wp[0], self.wp[1], 0.0, math.pi + 0.25)
        self.m_room = R.mesh(g)
        # der Gefangene: Haende vorn deutlich gebunden (dicker Strick, mehrfach gewickelt, ein Ende haengt)
        self.jx = CM[0]; self.JW = math.pi + 0.55; j = KG.jesus_figur(reach=((0.235, 0.050, 0.90), (0.235, -0.050, 0.90)), nod=0.05); seil = (0.72, 0.60, 0.38)
        for dx in (-0.028, 0.0, 0.028): I.limb(j, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, seil, 12)
        I.limb(j, (0.25, 0.0, 0.95), (0.25, 0.0, 0.855), 0.022, 0.022, seil, 8); I.limb(j, (0.262, 0.02, 0.87), (0.275, 0.035, 0.66), 0.016, 0.013, seil, 8)
        self.m_jesus = R.mesh(j)
        # der Rat: vier Gewaender/Haltungen, Koepfe (mit Bart) drehen sich in feinen Stufen zum jeweils Sprechenden
        var = [((0.90, 0.88, 0.80), (0.93, 0.91, 0.85), (0.62, 0.60, 0.58), dict()), ((0.30, 0.34, 0.48), (0.86, 0.84, 0.78), (0.30, 0.26, 0.22), dict(lean=0.24, arms=((0.55, 1.75), (0.20, 0.9)))),
               ((0.56, 0.30, 0.24), (0.90, 0.86, 0.76), (0.72, 0.70, 0.66), dict(lean=-0.04, arms=((0.42, 1.55), (0.42, 1.55)))), ((0.82, 0.78, 0.66), (0.40, 0.30, 0.42), (0.24, 0.20, 0.16), dict(lean=0.14))]
        self.TQ = 0.15; self.TN = 7                                                 # Kopfdrehung in Stufen von 0,15 rad, -1,05 … +1,05
        self.m_rat = [[R.mesh(KG.gewandfigur(1.70 + 0.03 * i, kl, kopf=kp_, bart=bt, sitz=0.46, turn=q * self.TQ, **kw)) for q in range(-self.TN, self.TN + 1)] for i, (kl, kp_, bt, kw) in enumerate(var)]
        self.m_rat_ja = [[R.mesh(KG.gewandfigur(1.70 + 0.03 * i, kl, kopf=kp_, bart=bt, sitz=0.46, turn=q * 0.35, arms=((0.05, 0.35), (2.55, 0.25)), nod=0.06)) for q in range(-3, 4)] for i, (kl, kp_, bt, kw) in enumerate(var)]
        rr = np.random.default_rng(5); self.rat_t = rr.uniform(0.0, 0.55, len(self.seats)); self.rat_d = rr.uniform(0.0, 0.5, len(self.seats))
        # Kaiphas: steht vor seinem Stuhl, tritt vor, fragt (Arm), zerreisst das Gewand
        self.KX0, self.KX1 = 3.15, 4.85
        self.k_steh = R.mesh(KG.kaiphas_figur(nod=0.0)); self.k_geh = KG.Geher(self.W, lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), n=12, steh=KG.kaiphas_figur(nod=0.0))
        self.k_frage = [R.mesh(KG.kaiphas_figur(nod=-0.04 * e, arms=((0.05, 0.35), (0.05 + 1.10 * e, 0.35 - 0.10 * e)), lean=0.06 * e)) for e in np.linspace(0, 1, 6)]
        self.NR = 16; self.k_riss = [R.mesh(self._riss(i / (self.NR - 1.0))) for i in range(self.NR)]
        # die Zeugen kommen durch die Tuer aus dem Vorraum und treten vor
        self.z1 = KG.Geher(self.W, lambda ph: KG.pilger_figur(1, 1.70, walk=ph), n=12, steh=KG.gewandfigur(1.70, (0.60, 0.48, 0.36), kopf=(0.86, 0.82, 0.74), bart=(0.22, 0.17, 0.13), arms=((0.05, 0.35), (1.0, 0.5))))
        self.z2 = KG.Geher(self.W, lambda ph: KG.pilger_figur(4, 1.66, walk=ph), n=12, steh=KG.gewandfigur(1.66, (0.66, 0.40, 0.30), bart=(0.22, 0.17, 0.13), arms=((1.0, 0.5), (0.05, 0.35))))
        self.zw = [(self.z1, (888.0, 891.0), np.array([(14.6, 3.0), (12.2, 3.0), (10.4, 2.75), (9.35, 2.55)])), (self.z2, (889.3, 892.6), np.array([(15.4, 3.0), (12.2, 3.05), (10.8, 4.4), (9.75, 5.65)]))]

    def _riss(self, u):
        """Kaiphas zerreisst sein Gewand (u 0..1): beide Haende greifen an den Halsausschnitt und reissen nach aussen-unten; der Stoff klafft von
        der Kehle bis unter die Brust, die Lappen fallen nach aussen, darunter das dunkle Untergewand; gezackte Risskante."""
        e = ease(min(1.0, u / 0.85)); gr = ease(ramp(u, 0.0, 0.22)); w = 0.035 + 0.17 * e; zh = 1.385 - 0.13 * e
        g = KG.kaiphas_figur(nod=-0.16 * e, reach=((0.20, w, zh), (0.20, -w, zh)) if gr >= 1 else None, arms=None if gr >= 1 else ((0.05 + 0.75 * gr, 0.35 + 1.3 * gr), (0.05 + 0.75 * gr, 0.35 + 1.3 * gr)), lean=-0.05 * e)
        if e > 0.01:
            xf = 0.172; t_ = 0.10 + 0.52 * e; ww = 0.02 + 0.14 * e; dk = (0.20, 0.13, 0.17); hl = (0.93, 0.92, 0.86); z0 = 1.445; n = 7
            g.tris([[(xf, ww, z0), (xf, -ww, z0), (xf + 0.012, 0.0, z0 - t_)]], dk)                                   # die klaffende Oeffnung: Untergewand
            for sg in (-1, 1):
                Pk = [(xf + 0.004, sg * ww * (1 - k / n) + sg * (0.012 if k % 2 else 0.0) * (k < n), z0 - t_ * k / n) for k in range(n + 1)]      # gezackte Kante
                Pa = [(xf + 0.03 + 0.03 * e, sg * (ww * (1 - k / n) + 0.045 + 0.06 * e * (1 - k / n)), z0 - 0.02 - t_ * k / n * 0.92) for k in range(n + 1)]   # umgeschlagener Lappen
                for k in range(n):
                    g.tris([[Pk[k], Pa[k], Pk[k + 1]], [Pa[k], Pa[k + 1], Pk[k + 1]]], hl if sg > 0 else tuple(c * 0.94 for c in hl))
                    g.tris([[(Pk[k][0] - 0.002, Pk[k][1], Pk[k][2]), (Pk[k + 1][0] - 0.002, Pk[k + 1][1], Pk[k + 1][2]), (xf - 0.004, sg * ww * (1 - (k + 0.5) / n) * 0.55, Pk[k][2] - 0.01)]], tuple(c * 0.7 for c in dk))
        return g

    # -------------------------------------------------------------------------------------------- Kamera: EINE Fahrt vom Hain bis in den Hof
    def welt_p(self, x, y, z=0.0):
        q = self.Mr @ np.array([x, y, z, 1.0]); return (float(q[0]), float(q[1]), float(q[2]))

    def _kamera(self):
        K = stadt.KAIPHAS; zk = self.zk; gz = float(self.G.h(360, 130)); dg = math.degrees(stadt.KAIPHAS_DREH); H = stadt.KAIPHAS_HOF
        self.K_10_11 = (360.0, 130.0, gz, 380.0, 290.0, 34.0, 36.0); self.K_11_12 = (H[0], H[1], H[2] + 1.5, 46.0, 300.0, 38.0, 36.0)
        aussen = [(835.8, self.K_10_11), (839.4, (300, -20, -8, 520, 268, 31, 36)), (842.4, (170, -270, 5, 560, 286, 35, 36)), (846.2, (20, -300, 18, 820, 305, 40, 36)),
                  (849.6, (-110, -400, 16, 760, 318, 40, 36)), (853.4, (-260, -500, 34, 820, 322, 41, 36)), (857.5, (-260, -430, 36, 1350, 330, 44, 36)), (861.5, (-300, -470, 40, 1250, 326, 43, 36)),
                  (865.2, (-440, -575, 58, 520, 304, 40, 36)), (869.6, (-508, -604, zk + 2, 300, 294, 41, 36)), (873.6, (-516, -606, zk + 2, 262, 290, 40, 36)), (875.7, (K[0], K[1] + 2, zk + 4, 150, 312, 40, 36))]
        def inn(t, x, y, z, d, az, el): p = self.welt_p(x, y, z); return (t, (p[0], p[1], p[2], d, az - dg + 360.0, el, 36))
        kx1 = self.KX1
        innen_ = [inn(877.4, 6.6, 4.4, 1.2, 40.0, -14, 44), inn(879.3, 6.4, 4.2, 1.45, 17.5, 16, 25), inn(882.4, 6.8, 4.1, 1.22, 6.6, 33, 9), inn(885.4, 6.6, 4.2, 1.25, 9.5, 24, 12),
                  inn(888.6, 7.3, 4.2, 1.3, 14.0, -8, 20), inn(895.6, 7.6, 4.2, 1.3, 12.6, -16, 18), inn(897.6, 6.9, 4.2, 1.35, 8.6, 14, 11), inn(900.8, 5.9, 4.2, 1.35, 9.2, -8, 12),
                  inn(905.0, 5.9, 4.2, 1.38, 7.8, -18, 10), inn(907.4, 5.6, 4.0, 1.38, 6.0, -40, 9), inn(908.8, kx1 + 0.10, 3.5, 1.30, 3.6, -58, 5), inn(910.3, kx1 + 0.10, 3.5, 1.30, 3.4, -64, 5),
                  inn(911.5, 6.0, 4.1, 1.35, 9.0, -44, 14), inn(912.6, 6.6, 4.4, 1.4, 20.0, -34, 27)]
        k = self.K_11_12; self.keys = aussen + innen_ + [(A1, (k[0], k[1], k[2], k[3], k[4], k[5], k[6]))]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Zeit -> Ort
    def s_von(self, ta): return glatt_s(self.skeys, ta)

    def fackeln(self, ta):
        """Orte der Fackeln (n, 3), Ort der blauen Marke (Jesus, mitten im Zug), Flackern, Groesse 0..1 (im Hof gehen sie nach und nach aus dem Bild)."""
        s = self.s_von(ta); P = []; a0 = ease(ramp(ta, 836.3, 838.8)); gr = np.ones(self.nt)
        for i in range(self.nt):
            si = s - self.off[i]
            if si >= self.s_end - 1.0:                                              # angekommen: im Hof verteilen
                a = ease(min(1.0, (si - (self.s_end - 1.0)) / 10.0)); q, _ = KG.auf_weg(self.P, self.s_end); pk = self.park[i]
                P.append((q[0] + (pk[0] - q[0]) * a, q[1] + (pk[1] - q[1]) * a, self.F + 2.3)); continue
            q, w = KG.auf_weg(self.P, max(si, 0.0)); lat = self.lat[i] * (0.45 if si > self.s_kt - 14 else 1.0); p = np.array((q[0] - math.sin(w) * lat, q[1] + math.cos(w) * lat, q[2] + 2.3))
            if a0 < 1: p = np.array((*self.ring[i], self.ring_z[i])) * (1 - a0) + p * a0   # am Anfang: der Ring um den Gefangenen loest sich in den Zug auf
            P.append(tuple(p))
        qj, _ = KG.auf_weg(self.P, float(np.clip(s - self.jo, 0, self.s_end))); qj = np.array((qj[0], qj[1], qj[2] + 1.6)); qj = np.array(self.geth) * (1 - a0) + qj * a0; fl = 1.0 + 0.16 * np.sin(ta * 9.0 + self.ph)
        return np.array(P), (float(qj[0]), float(qj[1]), float(qj[2])), fl

    def folger(self, ta):
        """Ort (Fuss), Richtung, Strecke (m) und ob er steht: der eine, der folgt."""
        d = glatt_s(self.fkeys, ta, 0.22); v = glatt_s(self.fkeys, ta + 0.1, 0.22) - glatt_s(self.fkeys, ta - 0.1, 0.22); s = self.f0 + d
        if s >= self.gs_L - 0.5:                                                    # am Ende der Gasse: ueber den Vorplatz zum Torpfosten
            a = ease(min(1.0, (s - (self.gs_L - 0.5)) / 10.0)); q = self.gs[-1]; return (q[0] + (self.pt[0] - q[0]) * a, q[1] + (self.pt[1] - q[1]) * a, q[2] + (self.pt[2] - q[2]) * a), stadt.KAIPHAS_DREH + math.pi, d, a >= 1.0
        q, w = KG.auf_weg(self.gs, s); nah = 0.30 * (1.0 - min(1.0, abs(v) / 0.16)); lat = self.SEITE * max(0.0, self.wand(s) - 0.85 + nah)   # bleibt er stehen, drueckt er sich an die Wand
        x, y = q[0] - math.sin(w) * lat, q[1] + math.cos(w) * lat
        return (x, y, float(self.G.h(x, y)) + 0.05), w, d, abs(v) < 0.035

    def kx(self, ta): return self.KX0 + (self.KX1 - self.KX0) * ease(ramp(ta, 898.3, 900.9))             # Kaiphas tritt vor (leicht schraeg, dem Gefangenen gegenueber)
    def ky(self, ta): return CM[1] - 0.75 * ease(ramp(ta, 898.3, 900.9))
    def kw(self, ta): return math.atan2(CM[1] - self.ky(ta), self.jx - self.kx(ta)) * ease(ramp(ta, 898.3, 900.9))

    def zeugen(self, ta):
        """(Geher, x, y, ang, strecke, steht, da) der beiden Zeugen."""
        out = []
        for G_, (t0, t1), W_ in self.zw:
            u = ease(ramp(ta, t0, t1)); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(W_, axis=0), axis=1))]); q, w = KG.auf_weg(W_, u * L[-1]); steht = u >= 0.985
            if u > 0.8: w = w + _wickel(math.atan2(CM[1] - q[1], CM[0] - 0.4 - q[0]) - w) * ease(ramp(u, 0.8, 0.985))
            out.append((G_, float(q[0]), float(q[1]), w, u * L[-1], steht, ta >= t0 - 0.3))
        return out

    def rat_blick(self, ta, i):
        """Kopfdrehung (rad, + = links) des Ratsherrn i: er schaut zum jeweils Sprechenden (Gefangener – Zeugen – Gefangener – Kaiphas …)."""
        x, y, f = self.seats[i]; d = self.rat_d[i]
        def zu(px, py): return float(np.clip(_wickel(math.atan2(py - y, px - x) - f), -1.05, 1.05))
        tj = 0.0; tz = zu(9.5, 4.1); tk = zu(self.kx(ta), self.ky(ta)); folge = [(888.5, tz), (896.0, tj), (898.5, tk), (905.2, tj), (907.9, tk)]; v = tj
        for (t0, ziel) in folge: v = v + (ziel - v) * ease(ramp(ta, t0 + d, t0 + d + 0.55))
        return v

    # -------------------------------------------------------------------------------------------- Bilder
    def mondlicht(self, f, nacht=None):
        """Licht wie am Schluss von k10: Mondnacht (NACHT), Mond im Suedosten, Himmel/Mond/Boden f-fach aufgehellt."""
        R = self.R; KG._k11_misch(R, NACHT if nacht is None else nacht); B = dict(R.env); B["sunDir"] = self.mdir
        for k_ in ("sunCol", "skyCol", "gndCol"): B[k_] = tuple(v * f for v in B[k_])
        hm = dict(R.himmel); hm["mond"] = MOND; R.env = B; R.himmel = hm

    def mit_mond(self, f, fn):
        """fn() ausfuehren, waehrend Welt.bild statt des Morgen-/Nachtgemischs das Mondlicht dieser Szene setzt (k12 ruft bild() genauso)."""
        alt = KG.licht_misch; KG.licht_misch = lambda R_, nacht, sonne=None: self.mondlicht(f, nacht)
        try: return fn()
        finally: KG.licht_misch = alt

    def lampen_aus(self, ta): return ramp(ta, 843.0, 846.5) * (1.0 - ramp(ta, 880.0, 900.0))

    def figuren_innen(self, ta):
        """Bewegte Figuren im Saal: Liste (Netz, Matrix)."""
        I = innen; Mr = self.Mr; kx = self.kx(ta); ur = ramp(ta, 908.25, 909.75); uf = ramp(ta, 902.4, 903.2) * (1.0 - ramp(ta, 907.4, 908.2))
        if ur > 0: mk = self.k_riss[int(round(min(ur, 1.0) * (self.NR - 1)))]
        elif 898.3 < ta < 900.9 and self.KX0 + 0.01 < kx < self.KX1 - 0.01: mk = self.k_geh.m[int(((kx - self.KX0) / 1.4) % 1.0 * 12) % 12]
        elif uf > 0: mk = self.k_frage[int(round(ease(uf) * 5))]
        else: mk = self.k_steh
        dyn = [(mk, Mr @ I.place(kx, self.ky(ta), 0.0, self.kw(ta))), (self.m_jesus, Mr @ I.place(self.jx, CM[1], 0.0, self.JW))]
        for (G_, x, y, ang, st, steht, da) in self.zeugen(ta):
            if da: dyn.append((G_.ms if steht else G_.m[int((st / 1.4) % 1.0 * 12) % 12], Mr @ I.place(x, y, 0.0, ang)))
        for i, (x, y, f) in enumerate(self.seats):
            v = self.rat_blick(ta, i)
            if ta >= 912.35 + self.rat_t[i]: m = self.m_rat_ja[i % 4][int(np.clip(round(v / 0.35), -3, 3)) + 3]
            else: m = self.m_rat[i % 4][int(np.clip(round(v / self.TQ), -self.TN, self.TN)) + self.TN]
            dyn.append((m, Mr @ I.place(x, y, 0.0, f)))
        return dyn

    def bild(self, cam, ta, t, offen):
        """Die Nachtstadt mit dem Haus des Kaiphas. offen: das Dach ueber dem Saal fehlt, der Saal ist zu sehen, Innenlicht (Lampen mit Schatten)."""
        R = self.R; Wt = self.W; dyn = []; fl = self.feuerlicht(ta)
        if offen:
            dyn = self.figuren_innen(ta); L = [(self.welt_p(*p), r, tuple(c * st for c in innen.oellicht(p, ta, 1.0, r, WARM, nr=i)[2])) for i, (p, r, st) in enumerate(self.lampen)]
            R.lights = L[:3] + [fl]; R.shadow(L[0][0], [(self.m_room, self.Mr)] + dyn, soft=0.06, far=24.0)
            beg = R.begin; R.begin = lambda c, **kw: beg(c, innen=True, **kw)
        else: R.lights = self.aussenlichter(ta)
        try: hell = self.mit_mond(HELL if not offen else HELL_INNEN, lambda: Wt.bild(cam, t, nacht=NACHT, volk=False, kaiphas=False, wege=False, himmel_=True))
        finally:
            if offen: del R.begin
        la = self.lampen_aus(ta)
        if la < 0.999: hell(1.0); R.draw(self.m_aus, emis=NACHT * (1.0 - la))
        hell(1.0); R.draw(self.m_haus)                                             # wie im Modell (m_haus): ohne Quaderfugen
        if not offen: R.draw(self.m_deckel)
        if offen:
            R.draw(self.m_room, M=self.Mr)
            for m, M in dyn: R.draw(m, M=M)
        if float(np.linalg.norm(cam.eye - np.array(self.feuer))) < 420: self.hof_zeichnen(ta, hell)
        return hell

    def bild_haupt(self, cam, ta, t, offen):
        R = self.R; Wt = self.W; hell = self.bild(cam, ta, t, offen)
        F, J, fl = self.fackeln(ta); d = float(np.linalg.norm(cam.eye - np.array(J))); gr = float(np.clip(d / 190.0, 0.55, 7.5)) * (0.42 + 0.58 * ease(ramp(ta, 836.2, 839.0)))     # in der Ferne groesser, damit man den Zug nicht verliert; am Anfang klein wie in k10
        weg_a = 0.32 * pulse(ta, 838.0, T_AN + 6.0, 1.0, 1.5)
        if weg_a > 0: R.line(self.l_weg, BERN, 2.0, weg_a, emis=1.2, to=float(np.clip(self.s_von(ta) / self.s_end, 0, 1)), dash=0.0, depth="vorn", vor=0.02)
        af = 1.0 - ramp(ta, T_AN + 9.5, T_AN + 12.0); aj = 1.0 - ramp(ta, T_AN + 6.0, T_AN + 8.0)                 # im Hof: die Fackeln werden zu den Leuten am Feuer
        if af > 0:
            R.ctx.depth_func = "1"; self.p_f.draw(F, 0.50 * gr * fl * af, FACKEL, emis=0.9, alpha=0.30)          # schimmert durch die Gassen
            if aj > 0: self.p_b.draw([J], 1.15 * gr * aj, KG.BLAU, emis=0.8, alpha=0.5)
            R.ctx.depth_func = "<"; self.p_f.draw(F, 0.50 * gr * fl * af, FACKEL, emis=1.5)
            if aj > 0: self.p_b.draw([J], 1.15 * gr * aj, KG.BLAU, emis=1.1)
        ab = ramp(ta, 865.4, 866.6) * (1.0 - ramp(ta, 876.6, 877.6))                                               # der eine, der folgt: blaue Marke
        if ab > 0:
            q = self.folger(ta)[0]; d = float(np.linalg.norm(cam.eye - np.array(q))); g2 = float(np.clip(d / 190.0, 0.55, 7.5)); q = (q[0], q[1], q[2] + 1.9)
            R.ctx.depth_func = "1"; self.p_b.draw([q], 1.0 * g2 * ab, KG.BLAU, emis=0.75, alpha=0.55); R.ctx.depth_func = "<"; self.p_b.draw([q], 1.0 * g2 * ab, KG.BLAU, emis=1.0)
        ap = ramp(ta, 905.0, 906.0)                                                                               # Schluss: Petrus steht draussen am Tor
        if ap > 0:
            hell(1.9); R.draw(self.m_petrus, M=innen.place(self.pt[0], self.pt[1], self.pt[2], stadt.KAIPHAS_DREH + math.pi - 0.5)); hell(1.0)
            q = (self.pt[0], self.pt[1], self.pt[2] + 2.5); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.34, KG.BLAU, emis=0.75, alpha=0.5); R.ctx.depth_func = "<"; self.p_b.draw([q], 0.34, KG.BLAU, emis=1.1)
        Wt.schluss(cam, t, 0.25)
        u = ramp(ta, 836.0, 842.0)                                                                                 # Schluss von k10: bloom 0.55, thr 1.0, vig 0.35 – weich zu den Werten dieser Szene
        a = R.end(None, bloom=(0.55 + 0.05 * u) if not offen else 0.5, thr=1.0 - 0.05 * u, vig=0.35 + 0.03 * u); R.lights = []; R.shadow(None); return a

    def lupe_folger(self, ta, t):
        """Lupe: derselbe Ort wie die blaue Marke. Er geht dicht an den Hauswaenden, bleibt stehen, geht weiter; vorn in der Gasse der Fackelschein."""
        R = self.R; Wt = self.W; q, w, d, steht = self.folger(ta); az = 90.0 - math.degrees(w)                     # az = seine Gehrichtung
        qm = self.folger(869.9)[0]; p = (0.75 * q[0] + 0.25 * qm[0], 0.75 * q[1] + 0.25 * qm[1], 0.75 * q[2] + 0.25 * qm[2])   # die Kamera geht fast mit
        lc = KG.lupencam(p, az - self.SEITE * (124.0 - 8.0 * ramp(ta, 866.6, 873.9)), 7.0, 7.6, 1.0, 30)       # von schraeg vorn aus der Gasse: er im Halbprofil vor der Hauswand
        F, J, fl = self.fackeln(ta); fm = F[-6:].mean(0)
        e_ = lc.eye; R.lights = [((e_[0], e_[1], e_[2] + 3.0), 30.0, (0.20, 0.24, 0.34)), ((q[0] + 11.0 * math.cos(w), q[1] + 11.0 * math.sin(w), q[2] + 2.4), 22.0, (0.80, 0.47, 0.20))]   # Mondlicht-Aufhellung; Fackelschein von vorn            # Fackelschein von vorn aus der Gasse
        def extra(hell):
            hell(2.6); self.fo_geh.draw(q[0], q[1], q[2], w, d, stehend=steht); hell(1.0); R.draw(self.m_haus); R.draw(self.m_deckel)
            self.p_f.draw(F, 0.42 * fl, FACKEL, emis=1.7)
        L = self.mit_mond(HELL_L, lambda: Wt.lupenbild(lc, t, extra=extra, nacht=NACHT, volk=False, kaiphas=False, wege=False, himmel_=True)); R.lights = []; return L

    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; cam = self.kamera(ta)
        wo = ease(ramp(ta, T_AUF0, T_AUF1)) * (1.0 - ease(ramp(ta, T_ZU0, T_ZU1))); drin = wo > 0.5
        L = None; aL = pulse(ta, 866.6, 873.9, 0.6, 0.6)
        if aL > 0: L = self.lupe_folger(ta, t)
        arr = None
        if wo < 0.999: arr = self.bild_haupt(cam, ta, t, False).astype(np.float32)
        if wo > 0.001:
            ai = self.bild_haupt(cam, ta, t, True).astype(np.float32); arr = ai if arr is None else arr * (1 - wo) + ai * wo
        o = Overlay(cam)
        self.schrift_aussen(o, cam, ta, L, aL, 1.0 - ramp(ta, T_AUF0 - 0.3, T_AUF0 + 0.5) if ta < 890 else ramp(ta, T_ZU1 - 0.2, A1))
        if ta > T_AUF0: self.schrift_innen(o, cam, ta, wo)
        mn = 39.0 + 81.0 * ramp(ta, 836.5, 874.8); mn = 39 if mn < 40 else int(mn // 5 * 5); tag = 4 if mn < 60 else 5     # die Uhr laeuft weiter: k10 endet bei ≈ 11:39 PM, Ankunft 1 Uhr
        zus = "1 A.M." if mn >= 120 else ("≈ 11:%02d PM" % mn if mn < 60 else ("MIDNIGHT" if mn == 60 else "≈ 12:%02d AM" % (mn - 60)))
        KG.uhr(o, tag, 1.0, zusatz=zus, marke=(5, "PASSOVER", 1.0) if tag == 4 else None)
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k10 endet auf K_10_11, k12 beginnt auf K_11_12

    def schrift_aussen(self, o, cam, ta, L, aL, aa):
        if aa <= 0.004: return
        s = self.s_von(ta); F, J, fl = self.fackeln(ta)
        if ta > 900:                                                                # Schluss im Hof
            KG.schild(o, (self.pt[0], self.pt[1], self.pt[2] + 1.9), "AT THE GATE", aa, dx=110, dy=-90, size=26, fill=KG.BLAU_T, dot=False); return
        KG.schild(o, (J[0], J[1], J[2] + 4), "THE ARREST PARTY", aa * pulse(ta, 836.6, 841.2, 0.4, 0.5), dx=-150, dy=-120, size=28, fill=AMBER, sub="torches · one prisoner", dot=False)
        KG.schild(o, (150, -312, float(self.G.h(150, -312)) + 14), "THE SAME GATE", aa * pulse(ta, 841.3, 844.6, 0.35, 0.5), dx=110, dy=-70, size=26, sub="as two hours ago")
        m = ((stadt.SW[0] + stadt.SO[0]) / 2, (stadt.SW[1] + stadt.SO[1]) / 2)
        KG.schild(o, (m[0], m[1], stadt.HOF + 2), "TEMPLE WALL", aa * pulse(ta, 845.6, 848.6, 0.35, 0.5), dx=90, dy=-100, size=26)
        KG.schild(o, (-110, -560, 30), "LOWER CITY", aa * pulse(ta, 848.2, 852.0, 0.35, 0.5), dx=90, dy=70, size=26)
        KG.schild(o, (-420, -470, 70), "UPPER CITY", aa * pulse(ta, 850.8, 854.8, 0.35, 0.5), dx=-160, dy=-110, size=26, sub="where the rich live")
        a = aa * pulse(ta, 839.2, 861.4, 0.5, 0.6)
        if a > 0:                                                                   # Streckenzaehler aus der echten Weglaenge im Modell (bis zum Tor des Hauses)
            km = float(np.clip(s, 0.0, self.s_kt)); KG.tafel(o, f"{int(km // 10 * 10):,} m".replace(",", " "), "route assumed · not recorded", a, breite=430)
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
        q = self.folger(ta)[0]; q = (q[0], q[1], q[2] + 1.9)
        if L is not None: KG.lupe(o, L, (1440, 560), 235, cam.px(q), 1.0, KG.BLAU_T, "ONE FOLLOWS", "keeping to the shadows", seite="u", ein=aL * aa)
        KG.schild(o, q, "ONE OF THE ELEVEN", aa * pulse(ta, 871.2, 874.8, 0.3, 0.5), dx=-170, dy=110, size=26, fill=KG.BLAU_T, dot=False)
        hp = (self.hofp[0], self.hofp[1], self.hofp[2] + 12)
        KG.schild(o, hp, "HOUSE OF THE HIGH PRIEST", aa * pulse(ta, 873.4, 876.6, 0.4, 0.3), dx=-90, dy=-150, size=28, fill=AMBER, sub="location assumed")

    def schrift_innen(self, o, cam, ta, aa):
        def kopf(x, y, h=1.92): return self.welt_p(x, y, h)
        KG.tafel(o, "THE HIGH PRIEST'S HOUSE  ·  1 A.M.", "who and how many were present is not known", aa * pulse(ta, 877.8, 885.2, 0.5, 0.5))
        KG.tafel(o, "NEEDED: A CHARGE THAT HOLDS", None, aa * pulse(ta, 885.8, 895.9, 0.4, 0.5))
        Z = self.zeugen(ta); p1 = kopf(Z[0][1], Z[0][2], 1.86); p2 = kopf(Z[1][1], Z[1][2], 1.82)
        b1 = pulse(ta, 891.4, 895.9, 0.22, 0.3); b2 = pulse(ta, 893.5, 895.9, 0.22, 0.3)
        blase.zeichne(o, cam, p1, "k11_riss", aa * b1, "l", 1.15); blase.zeichne(o, cam, p2, "k11_drei", aa * b2, "r", 1.15)
        un = aa * pulse(ta, 894.4, 895.9, 0.2, 0.3); q1, q2 = cam.px(p1), cam.px(p2)
        if un > 0 and q1 and q2:                                                    # die Aussagen stimmen nicht ueberein
            mx, my = (q1[0] + q2[0]) / 2, min(q1[1], q2[1]) - 60; o.dot((mx, my), 26, (10, 15, 25), 0.9 * un, outline=RED)
            for dy in (-6, 6): o.line([(mx - 12, my + dy), (mx + 12, my + dy)], RED, 4.0, un)
            o.line([(mx - 8, my + 15), (mx + 8, my - 15)], RED, 4.0, un)
        blase.zeichne(o, cam, kopf(self.jx, CM[1], 1.84), "k11_punkte", aa * pulse(ta, 896.3, 898.6, 0.22, 0.3), "l", 0.9)
        # die eine Frage und die Antwort (Mk 14,61–62)
        aq = aa * pulse(ta, 903.2, 907.6, 0.25, 0.4); qk = cam.px(kopf(self.kx(ta), self.ky(ta), 2.0))
        if aq > 0 and qk:
            x, y = qk[0] - 250, max(150, qk[1] - 120); o.plate((x, y, x + 440, y + 64), 0.92 * aq, border=AMBER); o.text((x + 220, y + 14), "ARE YOU THE MESSIAH?", "Inter-Bold.otf", 32, AMBER, aq, "m", 1.5, shadow=False)
            o.line([(x + 250, y + 64), (qk[0], qk[1] - 12)], AMBER, 2.0, aq * 0.9)
        ai = aa * pulse(ta, 906.7, 908.3, 0.2, 0.4); qj = cam.px(kopf(self.jx, CM[1], 1.90))
        if ai > 0 and qj:
            x, y = qj[0] + 40, max(150, qj[1] - 115); o.plate((x, y, x + 170, y + 64), 0.92 * ai, border=KG.BLAU_T); o.text((x + 85, y + 14), "I AM.", "Inter-Bold.otf", 32, KG.BLAU_T, ai, "m", 1.5, shadow=False)
            o.line([(x + 40, y + 64), (qj[0], qj[1] - 12)], KG.BLAU_T, 2.0, ai * 0.9)
        KG.quelle(o, "MARK 14:55–64", aa * pulse(ta, 888.4, 913.0, 0.5, 0.3))
        blase.zeichne(o, cam, kopf(self.kx(ta), self.ky(ta), 1.96), "k11_zeugen", aa * pulse(ta, 910.6, 912.4, 0.2, 0.3), "r", 0.95)
        KG.tafel(o, "HE TEARS HIS ROBE", "the sign: blasphemy", aa * pulse(ta, 908.6, 910.4, 0.3, 0.3))
        KG.tafel(o, "THE ROOM AGREES", None, aa * pulse(ta, 912.6, 913.4, 0.2, 0.25))


if __name__ == "__main__": run(Szene())
