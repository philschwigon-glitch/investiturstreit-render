"""k02 – Damals (1:25,3–2:44,5). Drehbuch Nr. 6–8: Rueckblende 4 v. Chr. (Passah unter Archelaos, etwa 3 000 Tote im Hof; Josephus
Bell. 2.10–13, Ant. 17.213–218), Aufstand im Land und Varus mit den Legionen aus Syrien (Sepphoris verbrannt, 2 000 Gekreuzigte;
Bell. 2.66–75, Ant. 17.286–295), Josephus als Quelle, Pilatus im Palast (10 Minuten zu Fuss), Feldzeichen bei Nacht (Bell. 2.169–174),
Soldaten in Zivil unter den Protestierenden (Bell. 2.175–177). Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json).
Runde 5: Anfang = Schlussbild von k01 (K_01_02: Blick von Westen ueber Tempel und Oelberg in den Morgenhimmel). Zeitreise: die Sonne laeuft
viermal RUECKWAERTS ueber den Himmel (sinkt im Osten), Tag/Nacht als weiche Sinuskurve, die Jahreszahl zaehlt AD 30 -> 4 BC (der Film datiert
die Woche auf etwa 30 n. Chr.). Dann senkt sich der Blick in denselben Hof; bei "executed" steigt die Kamera nach Osten und kommt in Jericho an
(Karte Jerusalem–Jericho). Neue Lupen: Sepphoris brennt, die Bewohner werden weggefuehrt (Ant. 17.289; Stadtbild frei gestaltet), Kreuze
beiderseits der Strasse (Bell. 2.75; Gestalten nur als dunkle Umrisse). Pilatus und Gaeste liegen laengs auf den Klinen (linker Ellbogen
auf dem Kissen, Kopf zum Tisch, Fuesse nach hinten aussen). Feldzeichen: Bell. 2.169–174, Ant. 18.55–59 – bei Nacht und VERHUELLT in die
Stadt gebracht; in der Lupe faellt das Tuch, damit man das Kaiserbild (imago, Bildscheibe an der Stange) sieht (Stilisierung: nach Josephus
sah man die Bilder erst am Morgen). Form der Standarte frei nach roemischen Signa.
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
try:                                                                        # Anschluss an k01 (Runde 5); Rueckfall, falls die Konstanten fehlen
    import k01_montag as _k01
    K01 = tuple(_k01.K_01_02); SON01 = tuple(_k01.SONNE_01_02)
except Exception:
    K01 = KG.blick((-330.0, -40.0, 170.0), 86.0, -14.0, 300.0, 36.0); SON01 = (84.0, 25.0)
UEB0, UEB1 = 90.9, 92.1                                                            # Ueberblendung Himmel -> Vogelperspektive von Suedosten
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
        gold = (0.90, 0.70, 0.26); dkl = (0.36, 0.25, 0.10); innen.limb(g, (sx, sy, 0.0), (sx, sy, 3.52), 0.022, 0.022, (0.34, 0.26, 0.18), 8)
        E_ = lambda col, emi=0.5, sg=18: Geo().sphere((0, 0, 0), 1.0, col, emi, sg, 10)
        zi = 2.98; innen.add(g, E_(gold, 0.22, 28), innen.tr(sx, sy, zi) @ innen.sc(0.030, 0.235, 0.235))                               # die Bildscheibe (imago) ...
        for k_ in range(16): a_ = k_ * math.pi / 8; innen.add(g, E_(tuple(c * 0.82 for c in gold), 0.2, 8), innen.tr(sx, sy + 0.235 * math.cos(a_), zi + 0.235 * math.sin(a_)) @ innen.sc(0.040, 0.040, 0.040))   # Kranz
        for k_ in (-1, 1):                                                                                                             # ... mit dem Brustbild des Kaisers (dunkles Relief, beide Seiten)
            innen.add(g, E_(dkl, 0.0), innen.tr(sx + k_ * 0.030, sy, zi + 0.050) @ innen.sc(0.016, 0.072, 0.088))
            innen.add(g, E_(dkl, 0.0), innen.tr(sx + k_ * 0.028, sy, zi - 0.105) @ innen.sc(0.014, 0.135, 0.062))
            innen.add(g, E_(dkl, 0.0), innen.tr(sx + k_ * 0.030, sy, zi - 0.030) @ innen.sc(0.014, 0.036, 0.040))
        g.box((sx - 0.02, sy - 0.30, 3.28), (sx + 0.02, sy + 0.30, 3.33), gold, 0.2)                                                   # Querholz mit zwei Baendern
        for k_ in (-1, 1): g.box((sx - 0.012, sy + k_ * 0.29 - 0.028, 3.02), (sx + 0.012, sy + k_ * 0.29 + 0.028, 3.28), (0.62, 0.12, 0.10), 0.3)
        for z_ in (2.56, 2.30): innen.add(g, E_(gold, 0.2), innen.tr(sx, sy, z_) @ innen.sc(0.030, 0.115, 0.115))                      # zwei schlichte Scheiben (phalerae)
        innen.add(g, E_(gold, 0.5, 12), innen.tr(sx, sy, 2.10) @ innen.sc(0.04, 0.10, 0.045)); innen.limb(g, (sx, sy, 3.33), (sx, sy, 3.60), 0.04, 0.004, gold, 8, 0.5)
    elif lanze:
        innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)
    return g

def tuch():
    """Das Tuch ueber dem Feldzeichen (Ant. 18.56: verhuellt hereingebracht): Sack um den oberen Teil der Stange (Mass wie in soldat())."""
    g = Geo(); q = Geo(); q.revolve(innen._chaikin([(0.10, 1.93), (0.30, 2.02), (0.34, 2.60), (0.36, 3.15), (0.30, 3.45), (0.10, 3.64), (1e-3, 3.66)], 2), 20, (0.40, 0.36, 0.31))
    innen.add(g, q, innen.tr(0.24 - 0.045, -0.27, 0.0) @ innen.sc(0.42, 1.0, 1.0)); return g

def lager(fn, h, **kw):
    """Zu Tisch gelagerte Figur mit der Technik aus k09 (lagerfigur biegt die stehende Gewandfigur: linke Seite, linker Unterarm auf dem Kissen,
    Kopf aufrecht). Lagerkoordinaten: +x Brust, +y Kopfende, z = 0 Polster, Becken im Ursprung."""
    import k09_abendmahl as K9
    return K9.lagerfigur(fn, h, **kw)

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
    KW, KS = 2, 170.0                                                            # Kreuz-Lupe: Strasse (Nummer in stadt.WEGE_LANG) und Stelle (m ab Tor)

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; self.rb = 0.0; T = Wt.T
        orig = KG.licht_misch
        self.zs_w = 0.0; self.zs_n = 0.0
        def misch(R_, nacht, sonne=None):                                        # Rueckblende: Licht kuehler und entsaettigt (nur diese Szene)
            orig(R_, nacht)
            if self.zs_w > 0:                                                    # Zeitraffer: Lichtrichtung bleibt fest (ruhig); die Scheibe wandert, der Himmel wird weich dunkler/blauer
                hm = dict(R_.himmel); hm["sonne"] = self.zs_show; hm["nacht"] = 0.0; R_.himmel = hm; n_ = self.zs_n
                for k_ in ("fogCol", "zenith"): c = R_.env[k_]; R_.env[k_] = (c[0] * (1 - 0.34 * n_), c[1] * (1 - 0.28 * n_), c[2] * (1 - 0.17 * n_))
            if self.rb > 0:
                for k_ in ("sunCol", "skyCol", "gndCol", "fogCol", "zenith"):
                    c = R_.env[k_]; l = 0.3 * c[0] + 0.55 * c[1] + 0.15 * c[2]; kalt = (l * 0.90, l * 0.98, l * 1.12); R_.env[k_] = tuple(a + (b - a) * 0.62 * self.rb for a, b in zip(c, kalt))
        KG.licht_misch = misch
        orig_h = KG.himmel
        def himmel_(R_, cam_, staerke=1.0): orig_h(R_, cam_, staerke * (self.zs_vis if self.zs_w > 0 else 1.0))     # Zeitraffer: Scheibe und Schein verblassen weich, bevor sie hinter dem Oelberg verschwinden
        KG.himmel = himmel_; self.zs_vis = 1.0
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
        self.va = va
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
        # --- Lupe "demanding justice": Stelle im Suedhof
        self.pj = (Wt.jp[0] + 14.0, Wt.jp[1] - 6.0, HOF)
        # --- 98,0 "the king sent in his soldiers": rote Marken aus der Festung und von den Toren in den Hof
        n = 380; self.ns = n; k = r.choice(len(S.volk), n, replace=False); self.s_dst = S.volk[k][:, :2]
        q = [np.stack(N.P(r.uniform(10, 110, n // 2), np.full(n // 2, -34.0)), 1)]
        Rw, Lw = kante(NW, SW); q.append(np.stack(Rw.P(r.uniform(60, Lw - 80, n - n // 2), np.full(n - n // 2, 22.0)), 1)); self.s_src = np.concatenate(q)
        d = np.linalg.norm(self.s_dst - self.s_src, axis=1); self.s_t0 = 98.0 + 0.9 * r.random(n) + d / 420.0; self.p_rot = KG.Punkte(Wt, n)
        # Lupe: eine Stelle im Nordhof, an der sie hereinstuermen (drei Reihen, im Laufschritt nach Sueden)
        self.ps = (*N.P(Ln * 0.42, -84.0), HOF); q0 = np.array(N.P(Ln * 0.42, -36.0)); q1 = np.array(N.P(Ln * 0.42, -150.0)); self.s_dir = (q1 - q0) / np.linalg.norm(q1 - q0); self.s_q0 = q0
        self.s_ang = math.atan2(self.s_dir[1], self.s_dir[0]); self.s_q1 = q1
        # --- Kulissen abseits des Modells (nur in der Lupe): Feuer bei Jericho, Marschkolonne, Josephus, Pilatus
        self._gebaut = set(); self.pr_m = (stadt.PALAST_HOF[0], stadt.PALAST_HOF[1], stadt.PALAST_HOF[2] + 3)
        im, px = Wt.karte.bild(35.34, 31.83, 3.3); QS = drei.QS; w_, h_ = 470 * QS, 270 * QS; X0 = (im.size[0] - w_) // 2; Y0 = (im.size[1] - h_) // 2; self.im_jer = im.crop((X0, Y0, X0 + w_, Y0 + h_)).convert("RGBA")
        self.jer_px = lambda lo, la: (px(lo, la)[0] - X0 / QS, px(lo, la)[1] - Y0 / QS)                 # Ort im Kartenausschnitt (Bildpunkte ab dessen linker oberer Ecke)
        # --- 121,3: Kreuze an den Strassen vor der Stadt (2 000; aus grossem Abstand, nur als Zeichen)
        g = Geo(); g.box((-0.075, -0.075, 0.0), (0.075, 0.075, 1.0), (1, 1, 1)); g.box((-0.34, -0.075, 0.68), (0.34, 0.075, 0.82), (1, 1, 1))
        kr = []
        for wi, L in enumerate(stadt.WEGE_LANG):                                                      # bis zum Rand des Gelaendes; nach aussen weiter auseinander
            P, u = KG.weg(L, 2.0); sl = [45.0]
            while sl[-1] < u[-1] - 30.0: sl.append(sl[-1] + 2.6 + sl[-1] / 80.0)
            s = np.array(sl); x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1])
            i = np.clip(np.searchsorted(u, s), 1, len(u) - 1); dd = P[i] - P[i - 1]; dd /= np.maximum(np.linalg.norm(dd, axis=1, keepdims=True), 1e-9)
            sg = np.where(np.arange(len(s)) % 2 == 0, 1.0, -1.0) * (8.0 + 5.0 * (np.arange(len(s)) % 4 >= 2)) * (1 + np.minimum(s, 6000.0) / 5000.0); x = x - dd[:, 1] * sg; y = y + dd[:, 0] * sg
            kr.append(np.stack([x, y, stadt.weg_h(G, x, y) - 0.3, s, (s / u[-1]) ** 0.45], 1))
        self.kr = np.concatenate(kr); self.m_kr = R.mesh(g, instances=np.zeros((len(self.kr), 7), np.float32))
        # --- Palast: Platz vor dem Osttor, Terrasse (Lage aus stadt.py; Annahme)
        x0, y0, x1, y1 = stadt.PALAST; self.ter = tuple(stadt.PALAST_TERRASSE); self.hofp = tuple(stadt.PALAST_HOF); pa, pb, pc, pd = stadt.PALAST_PLATZ; zp = self.hofp[2]
        self.pal_m = ((x0 + x1) / 2, (y0 + y1) / 2 + 60, zp + 22)
        hw = [(-108, -100), (-180, -118), (-300, -128), (-436, -160), (-520, -205), (-560, -262), (-574, -296), (-592, -309), (-652, -309)]   # endet IM Palast (hinter Tor und Terrasse)
        P, _ = KG.weg(hw, 3.0); zg = G.h(P[:, 0], P[:, 1]) + 6.0; zg = np.where(P[:, 0] < -578, np.maximum(zg, zp + 7.0 + 12.0 * np.clip((-590 - P[:, 0]) / 20.0, 0, 1)), zg)
        self.gehweg = np.concatenate([P, zg[:, None]], 1); self.l_geh = R.lines(self.gehweg); self.pal_in = tuple(self.gehweg[-1])
        # --- Feldzeichen bei Nacht: Kolonne auf der Strasse von der Kueste zum Tor am Palast
        self.fz, self.fz_u = KG.weg([(-1500, 10), (-1200, -60), (-900, -160), (-768, -210)], 2.0); self.p_fz = KG.Punkte(Wt, 80)
        self.r_pr = r
        # --- Protest vor Pilatus auf dem Platz: Lichter; einige werden rot (Soldaten in Zivil). In der Lupe: Figuren

    def brauch(self, *namen):
        """Kulissen und Figurengruppen erst bauen, wenn ihr Abschnitt drankommt (spart Speicher und Startzeit je Teilstueck)."""
        for n in namen:
            if n not in self._gebaut: self._gebaut.add(n); getattr(self, "bau_" + n)()

    def bau_sturm(self):
        self.ms = self.menge_alt(self.ps, 15.0, blick=self.s_q1, n_max=44, gasse=(self.s_q0, self.s_q1, 3.6))
        self.g_lauf = KG.Geher(self.W, lambda ph: soldat(walk=ph, tempo="jog"), n=10, schritt=2.2, steh=soldat())

    def bau_fz(self):
        self.brauch("marsch"); self.g_fz = KG.Geher(self.W, lambda ph: soldat(walk=ph, schild=False, zeichen=True)); self.m_tuch = self.R.mesh(tuch())

    def bau_protest(self):
        """Protest vor Pilatus auf dem Platz: ferne Kloetze, nahe Figuren (weichen spaeter zurueck), Soldaten in Zivil, Getroffene, Pilatus auf der Terrasse."""
        Wt = self.W; R = self.R; r = self.r_pr; pa, pb, pc, pd = stadt.PALAST_PLATZ; zp = self.hofp[2]
        m = 620; self.pr = np.stack([r.uniform(pa + 3, pc - 3, m), r.uniform(pb + 3, pd - 3, m), np.full(m, zp + 2.2)], 1); self.pr_rot = r.random(m) < 0.085
        self.pr_t = 157.7 + 3.6 * r.random(m); self.p_pr = KG.Punkte(Wt, m); self.pr_m = (self.hofp[0], self.hofp[1], zp + 3)
        ph = self.hofp; xs = r.uniform(pa + 2, pc - 2, 1500); ys = r.uniform(pb + 2, pd - 2, 1500); keep = []
        for x, y in zip(xs, ys):
            if all((x - a_) ** 2 + (y - b_) ** 2 > 0.85 for a_, b_ in keep): keep.append((x, y))
        keep = np.array(keep); dn = np.hypot(keep[:, 0] - ph[0], keep[:, 1] - ph[1]); fern = keep[dn > 11.0]; nah = keep[dn <= 11.0]
        fl = np.zeros(len(fern), bool); fl[r.choice(len(fern), 46, replace=False)] = True                                            # die spaeter am Boden liegen
        g = Geo(); stadt.figuren(g, fern[~fl, 0], fern[~fl, 1], np.full(int((~fl).sum()), zp), np.random.default_rng(3)); self.m_prf = R.mesh(g)
        g = Geo(); stadt.figuren(g, fern[fl, 0], fern[fl, 1], np.full(int(fl.sum()), zp), np.random.default_rng(31)); self.m_prf2 = R.mesh(g)
        self.lieg_pr = Wt.liegende(np.concatenate([fern[fl], np.full((int(fl.sum()), 1), zp + 0.03)], 1), seed=6)
        tw = lambda x, y: math.atan2(self.ter[1] - y, self.ter[0] - x)
        zc = np.array([ph[0] + 4.7, ph[1] + 1.5]); order = np.argsort(np.hypot(nah[:, 0] - zc[0], nah[:, 1] - zc[1])); zi = order[[1, 4, 8, 13, 20]].tolist(); self.ziv = []; opfer = []
        for i in zi:                                                                                                                # je Soldat in Zivil: der naechste Nachbar wird getroffen
            d_ = np.hypot(nah[:, 0] - nah[i, 0], nah[:, 1] - nah[i, 1]); d_[zi] = 1e9; d_[opfer] = 1e9; k_ = int(np.argmin(d_)); opfer.append(k_)
            self.ziv.append((nah[i, 0], nah[i, 1], tw(*nah[i]), math.atan2(nah[k_, 1] - nah[i, 1], nah[k_, 0] - nah[i, 0])))
        self.opf = [(nah[k_, 0], nah[k_, 1], tw(*nah[k_]), self.ziv[j][3], j) for j, k_ in enumerate(opfer)]
        self.pn = []                                                                                                                # die uebrigen Nahen: weichen spaeter zurueck
        for i, (x, y) in enumerate(nah):
            if i in zi or i in opfer: continue
            d_ = math.hypot(x - zc[0], y - zc[1]); wa = math.atan2(y - zc[1], x - zc[0])
            self.pn.append((x, y, tw(x, y) + r.normal(0, 0.25), wa, 0.5 + 3.6 * max(0.0, 1 - (d_ / 11.5) ** 2), 161.15 + 0.06 * d_ + 0.3 * r.random(), int(r.integers(0, 4)), bool(r.random() < 0.5)))
        self.g_pn = [KG.Geher(Wt, (lambda ph_, i=i: mensch(i, walk=ph_)), n=10, steh=mensch(i)) for i in range(4)]; self.m_pnr = [R.mesh(mensch(i, ruf=True)) for i in range(4)]
        self.m_opf = [R.mesh(mensch(j + 1)) for j in range(5)]; self.m_opl = [R.mesh(mensch(j + 1, liegend="bauch")) for j in range(5)]
        dunkel = (0.30, 0.27, 0.25); self.zv_a = [0.1, 0.75, 1.4, 2.05, 2.7, 1.8, 0.9]; self.m_zv = []                                 # Soldat in Zivil: Arm mit Knueppel in 7 Stellungen
        for a_ in self.zv_a:
            fb = KG.gewandfigur(1.76, (0.50, 0.44, 0.36), bart=(0.2, 0.16, 0.12), mantel=dunkel, arms=((0.1, 0.3), (a_, 0.3 + 0.15 * a_))); hx, hy, hz = fb.hands[1]; ps_ = (2.7 - a_) * 0.75 - 0.16
            if a_ > 0.4: innen.limb(fb, (hx - 0.10 * math.sin(ps_), hy, hz - 0.10 * math.cos(ps_)), (hx + 0.72 * math.sin(ps_), hy, hz + 0.72 * math.cos(ps_)), 0.032, 0.065, (0.36, 0.25, 0.15), 8)   # der Knueppel
            self.m_zv.append(R.mesh(fb))
        g = Geo(); innen.put(g, self.pilatus("steh"), self.ter[0], self.ter[1], self.ter[2], 0.0); self.m_pil = R.mesh(g)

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

    def menge_alt(self, p, r_nah, blick=None, n_max=44, ruf=0.0, gasse=None, frei=None):
        """Wie Welt.menge_um, aber mit der Menge von 4 v. Chr.; ruf = Anteil mit erhobener Faust; gasse = (P0, P1, breite) bleibt frei.
        Rueckgabe: (Netz fern, Netz nah, Kreis) fuer bild(menge=…); die Kopfpunkte der Nahen stehen danach in self.koepfe[id]."""
        va = self.va; d = np.hypot(va[:, 0] - p[0], va[:, 1] - p[1]); fern = d > r_nah; nah = ~fern
        if gasse is not None:
            a_, b_, br = gasse; ab = b_ - a_; L = np.linalg.norm(ab); u = np.clip(((va[:, 0] - a_[0]) * ab[0] + (va[:, 1] - a_[1]) * ab[1]) / L ** 2, 0, 1)
            frei = np.hypot(va[:, 0] - a_[0] - u * ab[0], va[:, 1] - a_[1] - u * ab[1]) < br; nah &= ~frei; fern &= ~frei
        if frei is not None: fr = np.hypot(va[:, 0] - frei[0], va[:, 1] - frei[1]) < frei[2]; nah &= ~fr; fern &= ~fr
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

    def bau_adler(self):
        """Der Torbau (Schoene Pforte) hat im Modell ein Dach auf HOF+22, Ostkante bei x = 157,4. Drei Maenner stehen AUF dem Dach (zwei halten
        die Seile), zwei haengen an den Seilen neben dem Adler und schlagen mit Aexten (Ant. 17.155: an Seilen herabgelassen, mit Aexten)."""
        R = self.R; T = self.W.T; zt = HOF + 22.0; seil = (0.56, 0.47, 0.32); az_ = self.ad_ang; g = Geo(); yh = (-3.45, 3.45); zf = HOF + 16.7
        for i, y in enumerate((yh[0], 0.0, yh[1])):
            q = T.P(156.35, y); f = mensch(i * 2 + 2, ruf=True) if i == 1 else mensch(i * 2 + 2, haltend=True, lean=0.22)
            innen.put(g, f, q[0], q[1], zt, az_)
        self.m_adm = R.mesh(g); self.m_adh = []
        for k in range(6):
            g = Geo(); sw = 0.5 - 0.5 * math.cos(2 * math.pi * k / 6)                                  # 0 = ausgeholt, 1 = Schlag
            for j, y in enumerate(yh):
                s_ = sw if j == 0 else 1 - sw; f = mensch(j * 3, arms=((3.0, 0.15), (2.55 - 1.2 * s_, 0.85 - 0.5 * s_)), nod=-0.1)
                hx, hy, hz = f.hands[1]; e = 1.35 - 1.25 * s_; dx, dz = math.cos(e), math.sin(e)             # Axt: Stiel und Blatt
                innen.limb(f, (hx - 0.10 * dx, hy, hz - 0.10 * dz), (hx + 0.50 * dx, hy, hz + 0.50 * dz), 0.016, 0.016, (0.40, 0.29, 0.18), 6)
                tx, tz = hx + 0.50 * dx, hz + 0.50 * dz; f.box((tx - 0.03, hy - 0.012, tz - 0.07), (tx + 0.13, hy + 0.012, tz + 0.07), (0.66, 0.66, 0.70), 0.2)
                q = np.array(T.P(157.95, y)); qa = np.array(T.P(157.95, 0.0)); w = math.atan2(qa[1] - q[1], qa[0] - q[0]); M = innen.place(q[0], q[1], zf, w); innen.add(g, f, M)
                h0 = (M @ np.array([*f.hands[0], 1.0]))[:3]; k0 = T.P(157.38, y); k1 = T.P(156.60, y)        # Seil: Hand – Dachkante – Haende des Mannes oben
                innen.limb(g, h0, (k0[0], k0[1], zt + 0.03), 0.022, 0.022, seil, 6); innen.limb(g, (k0[0], k0[1], zt + 0.03), (k1[0], k1[1], zt + 1.05), 0.022, 0.022, seil, 6)
                innen.limb(g, h0, (h0[0], h0[1], zf + 0.95), 0.022, 0.022, seil, 6)                           # um den Leib geknotet
            self.m_adh.append(R.mesh(g))
        # Lupe: nahe Figuren unten vor dem Tor (jenseits der Schranke), die hinaufschauen
        q = T.P(181.0, 0.0); self.madl = self.menge_alt((q[0], q[1], HOF), 30.0, blick=self.ad, n_max=70, ruf=0.45)

    def bau_rufer(self):
        """Lupe 'JUSTICE!': zehn Rufer in zwei Reihen an der Stelle pj (der Kreis ist in der Menge freigehalten); die Faeuste gehen auf und ab (8 Phasen)."""
        self.mj = self.menge_alt(self.pj, 14.0, blick=self.ad, n_max=60, ruf=0.4, frei=(self.pj[0], self.pj[1], 4.6))
        R = self.R; pj = self.pj; w0 = math.atan2(self.ad[1] - pj[1], self.ad[0] - pj[0]); c_, s_ = math.cos(w0), math.sin(w0); self.ruf_p = []; rr = np.random.default_rng(12)
        for i in range(10):
            lat = (i % 5 - 2) * 1.3 + (0.65 if i >= 5 else 0.0); vor = (1.5 if i < 5 else -0.4) + rr.uniform(-0.2, 0.2)
            self.ruf_p.append((pj[0] + c_ * vor - s_ * lat, pj[1] + s_ * vor + c_ * lat, w0 + rr.normal(0, 0.14), i))
        self.m_ruf = []
        for k in range(8):
            g = Geo()
            for (x, y, w, i) in self.ruf_p:
                u = math.sin(2 * math.pi * (k / 8 + 0.37 * i)); a = (2.45 + 0.40 * u, 0.55 - 0.30 * u); b = (2.45 - 0.40 * u, 0.55 + 0.30 * u)
                arms = (a, b) if i % 3 == 0 else ((0.1, 0.3), a) if i % 2 else (a, (0.1, 0.3))
                innen.put(g, mensch(i, arms=arms, nod=-0.14), x, y, HOF, w)
            self.m_ruf.append(R.mesh(g))

    def bau_tote(self):
        """Etwa 3 000 Tote im Hof (Bell. 2.13): echte liegende Menschen an den Plaetzen der Menge, in der Reihenfolge des Sturms von Norden her.
        Rund um die Lupenstelle ps liegen ausgearbeitete Figuren (dieselbe Stelle im Hauptbild)."""
        Wt = self.W; R = self.R; va = self.va; ps = self.ps; rr = np.random.default_rng(8)
        k = rr.choice(len(va), 3000, replace=False); k = k[np.argsort(self.va_pr[k])]; P = va[k] + rr.normal(0, 0.35, (len(k), 2))
        self.lieg = Wt.liegende(P[np.hypot(P[:, 0] - ps[0], P[:, 1] - ps[1]) > 8.5], seed=4, gross=1.15)
        g = Geo(); pl = []
        for i in range(60):
            if len(pl) >= 17: break
            dd = rr.uniform(0.8, 8.0); w = rr.uniform(0, 6.28); x = ps[0] + dd * math.cos(w); y = ps[1] + dd * math.sin(w)
            if any(math.hypot(x - a_, y - b_) < 2.0 for a_, b_ in pl): continue
            pl.append((x, y)); innen.put(g, mensch(len(pl), liegend=("ruecken", "seite", "bauch")[len(pl) % 3]), x, y, HOF + 0.01, rr.uniform(0, 6.28))
        for i in range(9): dd = rr.uniform(2, 12); w = rr.uniform(0, 6.28); g.box((ps[0] + dd * math.cos(w) - 0.14, ps[1] + dd * math.sin(w) - 0.05, HOF), (ps[0] + dd * math.cos(w) + 0.14, ps[1] + dd * math.sin(w) + 0.05, HOF + 0.05), (0.42, 0.30, 0.20))   # verlorene Sandalen
        f = soldat()
        for (u_, v_, w_) in ((9.5, 3.0, 2.6), (10.0, -4.5, 3.4), (-6.0, 9.0, -1.2), (-10.5, -4.0, 0.4), (1.5, -11.5, 1.3)): innen.put(g, f, ps[0] + u_, ps[1] + v_, HOF, w_)
        self.m_tot = R.mesh(g)

    def bau_feuer(self):
        """Jericho, 4 v. Chr. (Kulisse abseits des Modells, frei gebaut): Platz vor dem Winterpalast des Herodes in der Palmenoase, Scheiterhaufen,
        Soldaten im Kreis, die Verurteilten bewacht daneben, Zuschauer weit weg. Aus der Vogelperspektive; keine Menschen im Feuer zu sehen.
        Der Ort der Verbrennung ist nicht ueberliefert (das Verhoer fand in Jericho statt, Ant. 17.160 ff.) – im Bild gekennzeichnet."""
        R = self.R; c = self.fe = (7000.0, 0.0, 2600.0); g = Geo(); boden(g, c, (0.70, 0.61, 0.43), r=1100.0, seed=2, huegel=(0.60, 0.50, 0.36)); rr = np.random.default_rng(4); cx, cy, cz = c
        stein = (0.86, 0.80, 0.68); dach = (0.74, 0.67, 0.55); pfl = (0.76, 0.70, 0.58)
        g.box((cx - 46, cy - 40, cz), (cx + 46, cy + 52, cz + 0.05), pfl)                                                            # gepflasterter Platz
        for i in range(-5, 6):
            for j in range(-5, 6):
                if (i + j) % 2: g.box((cx + i * 8.0 - 3.9, cy + 6 + j * 8.0 - 3.9, cz + 0.05), (cx + i * 8.0 + 3.9, cy + 6 + j * 8.0 + 3.9, cz + 0.07), tuple(v * 0.955 for v in pfl))
        g.box((cx - 5, cy - 420, cz), (cx + 5, cy - 40, cz + 0.04), (0.78, 0.70, 0.55))                                              # Strasse von Sueden
        for k_ in range(40):                                                                                                         # Wadi (trockenes Bachbett) im Osten
            y = cy - 420 + k_ * 24.0; x = cx + 150 + 38 * math.sin(k_ * 0.55); g.box((x - 11, y - 13, cz), (x + 11, y + 13, cz + 0.03), (0.80, 0.74, 0.62))
        for (fx, fy, fw, fh) in ((-190, -150, 90, 70), (-190, -60, 90, 60), (-300, -100, 80, 120), (70, -200, 60, 90), (-120, -260, 110, 60)):   # Gaerten (Balsam, Datteln)
            g.box((cx + fx, cy + fy, cz), (cx + fx + fw, cy + fy + fh, cz + 0.03), (0.44, 0.52, 0.28))
            for q in np.arange(fx + 4, fx + fw, 6.0): g.box((cx + q, cy + fy + 1, cz + 0.03), (cx + q + 2.4, cy + fy + fh - 1, cz + 0.30), (0.33, 0.45, 0.24))
        # Winterpalast im Norden: Fluegel um einen Gartenhof mit Becken, Saeulenhalle zum Platz, Turm
        py = cy + 58
        def bau(x0, y0, x1, y1, h, col=stein):
            g.box((cx + x0, py + y0, cz), (cx + x1, py + y1, cz + h), col); g.box((cx + x0 - 0.5, py + y0 - 0.5, cz + h), (cx + x1 + 0.5, py + y1 + 0.5, cz + h + 0.7), dach)
        bau(-90, 0, 70, 12, 9); bau(-90, 12, -74, 80, 9); bau(54, 12, 70, 80, 9); bau(-90, 80, 70, 94, 11); bau(-112, 20, -90, 60, 13); bau(70, 30, 110, 62, 8); bau(-14, -6, 14, 0, 12)
        g.box((cx - 74, py + 12, cz), (cx + 54, py + 80, cz + 0.06), (0.42, 0.50, 0.28)); g.box((cx - 40, py + 34, cz + 0.06), (cx + 22, py + 58, cz + 0.5), stein); g.box((cx - 38.5, py + 35.5, cz + 0.5), (cx + 20.5, py + 56.5, cz + 0.56), (0.22, 0.42, 0.50), 0.05)
        xs = np.arange(-86, 68, 5.0); xs = xs[np.abs(xs + 0.0) > 15]; kisten(g, cx + xs, np.full(len(xs), py - 5.0), 0.45, 0.45, 0.0, np.full(len(xs), cz), np.full(len(xs), cz + 6.0), stein)   # Saeulenhalle
        for sg in (-1, 1): g.box((cx + sg * 16 if sg > 0 else cx - 90, py - 6.2, cz + 6.0), (cx + 70 if sg > 0 else cx - 16, py + 0.5, cz + 6.8), dach)
        n = 40; zx = cx + rr.uniform(-72, 52, n); zy = py + rr.uniform(14, 78, n); k_ = ~((zx > cx - 43) & (zx < cx + 25) & (zy > py + 31) & (zy < py + 61)); zx, zy = zx[k_], zy[k_]
        stadt.kugeln(g, zx, zy, np.full(len(zx), cz + 3.2), np.full(len(zx), 1.1), np.full(len(zx), 3.6), np.array([0.20, 0.33, 0.20]), 8, 5)
        # Holzstoss, kreuzweise geschichtet (6 x 6 m)
        for k in range(7):
            for j in range(7):
                o_ = -2.7 + 0.9 * j; z0 = cz + 0.36 * k
                if k % 2: g.box((cx - 3.0, cy + o_ - 0.17, z0), (cx + 3.0, cy + o_ + 0.17, z0 + 0.34), (0.30, 0.21, 0.13))
                else: g.box((cx + o_ - 0.17, cy - 3.0, z0), (cx + o_ + 0.17, cy + 3.0, z0 + 0.34), (0.34, 0.24, 0.15))
        f = soldat(); 
        for a in np.linspace(0, 6.283, 26, endpoint=False): innen.put(g, f, cx + 13 * math.cos(a), cy + 13 * math.sin(a), cz, a + math.pi)        # Soldaten im Kreis, Blick zum Holzstoss
        vx, vy = cx - 9.0, cy - 6.5                                                                                                    # die Verurteilten (helle Gewaender), bewacht
        for i in range(10): a = i * 0.628; d = 0.55 + 0.9 * (i % 2); innen.put(g, KG.gewandfigur(1.60 + 0.03 * (i % 4), (0.92, 0.90, 0.82), nod=0.3, arms=((0.25, 0.1), (0.25, 0.1)), bart=(0.3, 0.26, 0.22) if i % 3 == 0 else None), vx + d * math.cos(a), vy + d * math.sin(a), cz, 0.6 + 0.3 * math.sin(i * 2.1))
        for a in np.linspace(0, 6.283, 6, endpoint=False): innen.put(g, f, vx + 3.6 * math.cos(a), vy + 3.6 * math.sin(a), cz, a + math.pi)
        m = 400; a = rr.uniform(2.6, 6.6, m); d = rr.uniform(24, 40, m) + rr.exponential(4.0, m); zx = cx + d * np.cos(a); zy = cy + d * np.sin(a); k_ = (np.abs(zx - cx) < 45) & (zy > cy - 39) & (zy < cy + 50)
        zu = []                                                                                                                        # Zuschauer, weit weg: echte Figuren (einzeln gezeichnet), Blick zum Feuer
        for x_, y_ in zip(zx[k_], zy[k_]):
            if len(zu) >= 130: break
            if all((x_ - q[0]) ** 2 + (y_ - q[1]) ** 2 > 1.0 for q in zu): zu.append((x_, y_, math.atan2(cy - y_, cx - x_) + rr.normal(0, 0.25), int(rr.integers(0, 6))))
        self.fe_zu = zu; self.m_zu = [R.mesh(mensch(i)) for i in range(6)]
        # Palmenhaine (Jericho, "die Palmenstadt"): Reihen mit Luecken
        U, V = np.meshgrid(np.arange(-560, 560, 13.0), np.arange(-520, 520, 13.0)); px = cx + U.ravel() + rr.normal(0, 2.2, U.size); py_ = cy + V.ravel() + rr.normal(0, 2.2, U.size)
        dx, dy = px - cx, py_ - cy; k_ = (rr.random(U.size) < 0.62) & ~((np.abs(dx) < 58) & (dy > -52) & (dy < 64)) & ~((dx > -125) & (dx < 122) & (dy > 46) & (dy < 162)) & ~((np.abs(dx) < 9) & (dy < -40))
        k_ &= np.abs(dx - 150 - 38 * np.sin((dy + 420) / 24.0 * 0.55)) > 16; k_ &= (np.sin(dx * 0.011 + 1.0) + np.sin(dy * 0.013)) > -0.9
        for (fx, fy, fw, fh) in ((-190, -150, 90, 70), (-190, -60, 90, 60), (-300, -100, 80, 120), (70, -200, 60, 90), (-120, -260, 110, 60)): k_ &= ~((dx > fx - 3) & (dx < fx + fw + 3) & (dy > fy - 3) & (dy < fy + fh + 3))
        px, py_ = px[k_], py_[k_]; n = len(px); h = rr.uniform(7, 11, n)
        kisten(g, px, py_, 0.20, 0.20, 0.0, np.full(n, cz), cz + h, (0.42, 0.33, 0.22)); stadt.kugeln(g, px, py_, cz + h, np.full(n, 3.0), np.full(n, 1.0), np.array([0.27, 0.42, 0.20]), 9, 4)
        stadt.kugeln(g, px, py_, cz + h + 0.5, np.full(n, 1.5), np.full(n, 1.1), np.array([0.33, 0.48, 0.23]), 7, 4)
        self.m_fe = R.mesh(g); self.m_fl = []
        for v_ in range(4):
            g = Geo(); r2 = np.random.default_rng(20 + v_)
            for k in range(26):
                x, y = r2.uniform(-2.5, 2.5, 2); h = r2.uniform(2.5, 6.5) * (1 - 0.14 * math.hypot(x, y)); col = [(1.0, 0.45, 0.10), (1.0, 0.62, 0.16), (1.0, 0.80, 0.30)][k % 3]
                innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 3.2, 10, 6), innen.tr(cx + x, cy + y, cz + 2.3 + h / 2) @ innen.sc(0.7, 0.7, h / 2))
            self.m_fl.append(R.mesh(g))

    def jericho(self, t, ta):
        """Ganzes Bild aus der Vogelperspektive ueber dem Platz in Jericho (wird VOR dem Hauptbild gerendert und weich darueber geblendet)."""
        self.brauch("feuer"); Wt = self.W; R = self.R; c = self.fe; u = ramp(ta, 95.5, 98.4); u = 1 - (1 - u) ** 2.2                    # Ankunft: die Kamera kommt von Suedwesten herab und wird langsamer
        cam = Cam((c[0] - 3.0, c[1] + 14.0 * (1 - u) + 3.0, c[2] + 1.0), math.exp(math.log(520.0) + (math.log(118.0) - math.log(520.0)) * u), 38.0 - 22.0 * u, 20.0 + 14.0 * u, 36.0)
        hell = Wt.bild(cam, t, volk=False, kaiphas=False, wege=False); hell(1.0); R.draw(self.m_fe)
        for (x_, y_, w_, k_) in self.fe_zu: R.draw(self.m_zu[k_], M=innen.place(x_, y_, c[2], w_))
        R.draw(self.m_fl[int(ta * 9) % 4], emis=1.0, glow=(0.25, 0.08, 0.0)); R.draw(self.m_fl[int(ta * 9 + 2) % 4], M=innen.place(c[0], c[1], c[2] + 0.2, 1.3) @ innen.sc(0.8, 0.8, 0.75) @ innen.tr(-c[0], -c[1], -c[2]))
        self.rauchsaeule(c, t, n=90, hoch=70.0)
        return Image.fromarray(R.end(None, bloom=0.5, thr=1.0, vig=0.35)), cam

    def bau_sepph(self):
        """Sepphoris, 4 v. Chr. (Kulisse, frei gestaltet): ummauerte Stadt auf dem Huegel (der Ort lag 'wie ein Vogel' auf der Kuppe), sie brennt;
        vorn auf der Strasse werden Bewohner weggefuehrt (Ant. 17.289: Stadt verbrannt, Einwohner versklavt). Keine Gewalt im Bild."""
        self.brauch("marsch"); R = self.R; c = self.se = (0.0, 7000.0, 2600.0); cx, cy, cz = c; g = Geo(); boden(g, c, (0.50, 0.47, 0.30), seed=11, huegel=(0.42, 0.44, 0.27)); rr = np.random.default_rng(14)
        hx, hy, hr, hh = cx - 45.0, cy + 75.0, 100.0, 20.0; hz = lambda x, y: cz - 5.0 + (hh + 5.0) * np.sqrt(np.clip(1 - ((x - hx) ** 2 + (y - hy) ** 2) / hr ** 2, 0, 1))
        stadt.kugeln(g, np.array([hx]), np.array([hy]), np.array([cz - 5.0]), np.array([hr]), np.array([hh + 5.0]), np.array([0.50, 0.46, 0.30]), 40, 12)
        g.box((cx - 500, cy - 43.2, cz), (cx + 500, cy - 36.8, cz + 0.06), (0.70, 0.64, 0.50))                                           # Strasse im Vordergrund
        n = 150; a = rr.uniform(0, 6.283, n); d = 62.0 * np.sqrt(rr.random(n)); x = hx + d * np.cos(a); y = hy + d * np.sin(a); bx = rr.uniform(2.6, 4.6, n); by = rr.uniform(2.6, 4.6, n); h = rr.uniform(3.0, 6.5, n)
        z0 = hz(x, y); col = np.array([0.84, 0.78, 0.66]); kisten(g, x, y, bx, by, rr.uniform(0, 1.57, n), z0 - 3.0, z0 + h, tuple(col)); self.se_h = np.stack([x, y, z0 + h], 1)
        kisten(g, x[::3], y[::3], bx[::3] + 0.3, by[::3] + 0.3, 0.0, z0[::3] + h[::3], z0[::3] + h[::3] + 0.25, (0.60, 0.50, 0.38))
        a = np.linspace(0, 6.283, 48, endpoint=False); x = hx + 70 * np.cos(a); y = hy + 70 * np.sin(a); z0 = hz(x, y); kisten(g, x, y, 0.9, 4.7, a, z0 - 4.0, z0 + 5.0, (0.78, 0.72, 0.60))   # Stadtmauer
        kisten(g, x[::6], y[::6], 2.2, 2.2, a[::6], z0[::6] - 4.0, z0[::6] + 8.0, (0.74, 0.68, 0.56))
        n = 70; a = rr.uniform(0, 6.283, n); d = rr.uniform(120, 330, n); x = cx + d * np.cos(a); y = cy + 40 + d * np.sin(a); k_ = np.abs(y - cy + 40) > 9; x, y = x[k_], y[k_]; n = len(x)
        kisten(g, x, y, 0.16, 0.16, 0.0, np.full(n, cz), np.full(n, cz + 2.4), (0.36, 0.28, 0.2)); stadt.kugeln(g, x, y, np.full(n, cz + 3.6), np.full(n, 2.3), np.full(n, 1.9), np.array([0.34, 0.42, 0.24]), 8, 4)
        self.m_se = R.mesh(g); self.m_sfl = []; k = rr.choice(len(self.se_h), 46, replace=False); self.se_f = self.se_h[k]
        for v_ in range(4):                                                                                                              # Flammen auf den Daechern (4 Fassungen)
            g = Geo(); r2 = np.random.default_rng(40 + v_)
            for (x, y, z) in self.se_f:
                for j in range(4):
                    dx, dy = r2.uniform(-1.8, 1.8, 2); h = r2.uniform(3.0, 8.0); colf = [(1.0, 0.45, 0.10), (1.0, 0.62, 0.16), (1.0, 0.80, 0.30)][j % 3]
                    innen.add(g, Geo().sphere((0, 0, 0), 1.0, colf, 3.2, 8, 5), innen.tr(x + dx, y + dy, z - 0.5 + h / 2) @ innen.sc(1.1, 1.1, h / 2))
            self.m_sfl.append(R.mesh(g))
        self.se_r = [(hx - 30, hy - 10, float(hz(hx - 30, hy - 10)) + 4), (hx + 22, hy + 6, float(hz(hx + 22, hy + 6)) + 4), (hx - 2, hy - 30, float(hz(hx - 2, hy - 30)) + 4)]
        self.g_gef = [KG.Geher(self.W, (lambda ph, i=i: mensch(i, walk=ph, nod=0.34, arms=((0.35, 0.05), (0.35, 0.05)))), n=8) for i in (0, 1, 2)]

    def bau_kreuzweg(self):
        """Lupe 'crucified': ein Stueck der Strasse vor der Stadt (wirklicher Ort im Modell), Kreuze beiderseits in einer Reihe (Bell. 2.75).
        Gestalten nur als dunkle Umrisse, ein Ton, keine Einzelheiten; zwei Wachen auf der Strasse."""
        R = self.R; G = self.S.G; L = np.asarray(stadt.WEGE_LANG[self.KW], float)[:, :2]; g = Geo(); holz = (0.30, 0.22, 0.15); dunkel = (0.25, 0.19, 0.16)
        k = Geo(); k.box((-0.085, -0.085, -0.4), (0.085, 0.085, 2.75), holz); k.box((-0.86, -0.075, 2.35), (0.86, 0.075, 2.50), holz); f = -0.20
        innen.capsule(k, (0, f, 1.22), (0, f + 0.02, 1.92), 0.150, 0.165, dunkel, 12); k.sphere((0.03, f - 0.06, 2.12), 0.115, dunkel, 0.0, 12, 8)
        for s_ in (1, -1): innen.capsule(k, (s_ * 0.17, f + 0.03, 1.93), (s_ * 0.78, -0.10, 2.36), 0.050, 0.042, dunkel, 8); innen.capsule(k, (s_ * 0.07, f, 1.24), (s_ * 0.05, f - 0.03, 0.50), 0.078, 0.055, dunkel, 8)
        for i in range(7):
            q, w = KG.auf_weg(L, self.KS - 52.0 + 8.0 * i + (4.0 if i % 2 else 0.0)); sg = 1 if i % 2 == 0 else -1; nx, ny = -math.sin(w) * sg, math.cos(w) * sg; x, y = q[0] + nx * 4.4, q[1] + ny * 4.4
            innen.put(g, k, x, y, float(stadt.weg_h(G, np.array([x]), np.array([y]))[0]), w + math.pi / 2 + 0.25 * sg)                 # Blick zur Strasse hinaus (den Ankommenden entgegen)
        q, w = KG.auf_weg(L, self.KS - 7.0); z = float(stadt.weg_h(G, np.array([q[0]]), np.array([q[1]]))[0])
        for sg in (-1, 1): innen.put(g, soldat(), q[0] - math.sin(w) * sg * 1.6, q[1] + math.cos(w) * sg * 1.6, z, w + 0.3 * sg)
        self.m_kw = R.mesh(g)

    def bau_marsch(self):
        """Die Legionen auf dem Marsch nach Sueden (Kuestenstrasse; Landschaft frei gebaut)."""
        R = self.R; c = self.ma = (7000.0, 4000.0, 2600.0); g = Geo(); boden(g, c, (0.52, 0.50, 0.32), seed=5, huegel=(0.44, 0.44, 0.28)); rr = np.random.default_rng(6)
        g.box((c[0] - 600, c[1] - 3.2, c[2]), (c[0] + 600, c[1] + 3.2, c[2] + 0.06), (0.70, 0.64, 0.50))
        n = 60; x = c[0] + rr.uniform(-160, 160, n); y = c[1] + rr.choice([-1, 1], n) * rr.uniform(9, 90, n); kisten(g, x, y, 0.14, 0.14, 0.0, np.full(n, c[2]), np.full(n, c[2] + 2.2), (0.36, 0.28, 0.2))
        stadt.kugeln(g, x, y, np.full(n, c[2] + 3.4), np.full(n, 2.0), np.full(n, 1.7), np.array([0.34, 0.42, 0.24]), 8, 4)
        self.m_ma = R.mesh(g); self.g_marsch = KG.Geher(self.W, lambda ph: soldat(walk=ph))

    def bau_josephus(self):
        """Josephus schreibt (Rom, um 75–94 n. Chr.). Zimmer und Geraet frei gestaltet."""
        R = self.R; c = self.jo = (-7000.0, 0.0, 2600.0); g = Geo(); boden(g, (c[0], c[1], c[2] - 0.7), (0.50, 0.44, 0.34), seed=7)
        rm = innen.raum(w=4.6, d=3.8, h=2.8, wand=(0.80, 0.72, 0.58), boden=(0.62, 0.50, 0.38), offen=("s", "e"), fenster=[("n", 3.25, 0.7, 1.15, 2.0)], nischen=[("w", 1.2, 0.55, 1.05, 1.65)], platte=0.55)
        innen.put(g, rm, *c)
        if rm.nischen: nx, ny, nz = rm.nischen[0]; innen.put(g, innen.oellampe(), c[0] + nx, c[1] + ny, c[2] + nz, 0.0)
        innen.put(g, innen.rug(2.2, 1.5, (0.52, 0.22, 0.17)), c[0] + 2.2, c[1] + 1.6, c[2] + 0.004)
        holz = (0.42, 0.29, 0.18); innen.put(g, innen.table(w=1.5, d=0.8, h=0.74, col=holz), c[0] + 2.2, c[1] + 1.85, c[2])
        g.box((c[0] + 1.98, c[1] + 2.40, c[2]), (c[0] + 2.42, c[1] + 2.80, c[2] + 0.44), holz); g.box((c[0] + 1.96, c[1] + 2.38, c[2] + 0.44), (c[0] + 2.44, c[1] + 2.82, c[2] + 0.50), (0.60, 0.22, 0.18))   # Hocker mit Kissen
        zt = c[2] + 0.74; g.box((c[0] + 1.86, c[1] + 1.75, zt), (c[0] + 2.50, c[1] + 2.05, zt + 0.006), (0.90, 0.85, 0.70), 0.12)                      # die Rolle, an der er schreibt
        for x_ in (1.84, 2.52): innen.limb(g, (c[0] + x_, c[1] + 1.72, zt + 0.03), (c[0] + x_, c[1] + 2.08, zt + 0.03), 0.03, 0.03, (0.86, 0.80, 0.64), 10)
        tf = Geo(); tf.revolve([(1e-4, 0.0), (0.04, 0.0), (0.05, 0.035), (0.03, 0.06), (0.02, 0.06)], 12, (0.14, 0.12, 0.12)); innen.put(g, tf, c[0] + 1.72, c[1] + 1.83, zt)             # Tintenfass
        innen.put(g, innen.oellampe(), c[0] + 2.74, c[1] + 1.65, zt, 2.6)
        for k in range(3):                                                                            # Regal mit Buchrollen an der Nordwand
            z_ = c[2] + 0.9 + 0.48 * k; g.box((c[0] + 0.5, c[1] + 3.45, z_), (c[0] + 2.0, c[1] + 3.75, z_ + 0.04), holz)
            for j in range(9): innen.limb(g, (c[0] + 0.6 + 0.155 * j, c[1] + 3.46, z_ + 0.09 + 0.02 * ((j + k) % 2)), (c[0] + 0.6 + 0.155 * j, c[1] + 3.73, z_ + 0.09 + 0.02 * ((j + k) % 2)), 0.045, 0.045, (0.84, 0.76, 0.58) if (j + k) % 3 else (0.66, 0.34, 0.24), 10)
        for x_ in (0.5, 2.0): g.box((c[0] + x_ - 0.03, c[1] + 3.45, c[2]), (c[0] + x_ + 0.03, c[1] + 3.75, c[2] + 2.0), holz)
        kb = Geo(); kb.revolve([(0.16, 0.0), (0.20, 0.25), (0.17, 0.42), (0.15, 0.42), (0.17, 0.25), (0.14, 0.02)], 14, (0.55, 0.42, 0.26)); innen.put(g, kb, c[0] + 3.7, c[1] + 3.2, c[2])   # Korb mit Rollen
        for j in range(5): innen.limb(g, (c[0] + 3.62 + 0.04 * j, c[1] + 3.16 + 0.03 * (j % 2), c[2] + 0.1), (c[0] + 3.58 + 0.06 * j, c[1] + 3.2, c[2] + 0.72), 0.04, 0.04, (0.86, 0.80, 0.64), 8)
        g.box((c[0] + 0.25, c[1] + 0.5, c[2]), (c[0] + 0.85, c[1] + 1.7, c[2] + 0.5), (0.36, 0.25, 0.16)); g.box((c[0] + 0.23, c[1] + 0.48, c[2] + 0.5), (c[0] + 0.87, c[1] + 1.72, c[2] + 0.56), (0.30, 0.20, 0.13))   # Truhe
        innen.put(g, innen.krug(0.62), c[0] + 0.55, c[1] + 2.5, c[2])
        self.m_jo = R.mesh(g); self.m_jf = []
        for k in range(4):                                                                            # die Hand wandert ueber die Zeile
            f = KG.gewandfigur(1.70, (0.80, 0.74, 0.62), bart=(0.62, 0.60, 0.56), haar=(0.50, 0.48, 0.45), sitz=0.50, lean=0.16, nod=0.32,
                               reach=((0.44, 0.22, 0.80), (0.42 + 0.01 * (k % 2), -0.20 + 0.09 * k, 0.80)))
            hx, hy, hz = f.hands[1]; innen.limb(f, (hx + 0.03, hy, hz - 0.05), (hx - 0.03, hy - 0.02, hz + 0.12), 0.006, 0.008, (0.30, 0.22, 0.14), 6)   # Schreibrohr
            g = Geo(); innen.put(g, f, c[0] + 2.2, c[1] + 2.6, c[2], -math.pi / 2); self.m_jf.append(R.mesh(g))

    def pilatus(self, pose="gelagert"):
        """Pilatus (Ritterstand): weisse Tunika mit zwei schmalen Purpurstreifen (angustus clavus); bartlos, kurzes Haar. pose: "gelagert" | "steh"."""
        weiss = (0.94, 0.93, 0.88); purpur = (0.45, 0.10, 0.38); mantel = (0.56, 0.13, 0.10); orig = innen.figur
        def fig(**kw):                                                           # die Streifen sitzen am Rumpf (vor der Lage im Raum angebracht)
            g = orig(**kw); s_ = kw.get("h", 1.75) / 1.75
            for k in (-1, 1):
                P = [(g.T @ np.array([x_ * s_, k * y_ * s_, z_ * s_, 1.0]))[:3] for (x_, y_, z_) in ((0.132, 0.062, 0.55), (0.164, 0.070, 0.40), (0.172, 0.076, 0.22), (0.174, 0.080, 0.10))]
                for a_, b_ in zip(P, P[1:]): innen.limb(g, a_, b_, 0.027, 0.027, purpur, 8)
            return g
        innen.figur = fig
        try:
            if pose == "gelagert":                                               # wie in k09: 46 Grad auf die linke Seite, Rumpf aufgerichtet; die Rechte hebt den Becher
                f = lager(lambda **kw: KG.gewandfigur(1.74, weiss, bart=None, haar=(0.26, 0.21, 0.16), saum=purpur, **kw), 1.74, reach=(None, (0.40, 0.26, 0.46)), turn=-0.25)   # die Rechte haelt den Becher vor der Brust
                hx, hy, hz = f.hands[1]; innen.add(f, innen.becher(0.12), innen.tr(hx + 0.02, hy, hz + 0.02))
            else: f = KG.gewandfigur(1.74, weiss, bart=None, haar=(0.26, 0.21, 0.16), arms=((0.05, 0.3), (0.05, 0.3)), saum=purpur, ueberwurf=mantel)
        finally: innen.figur = orig
        return f

    def bau_pilatus(self):
        """Pilatus speist im Palast des Herodes: Speisesaal (Triclinium) mit drei Liegen um die gedeckte Tafel, Saeulen zum Garten, Diener, Musikant.
        Einrichtung, Gaeste und Saal frei gestaltet (die Frau des Pilatus ist nur in Mt 27,19 erwaehnt)."""
        R = self.R; c = self.pi = (-7000.0, 4000.0, 2600.0); cx, cy, cz = c; g = Geo(); boden(g, (cx, cy, cz - 0.75), (0.38, 0.47, 0.27), seed=9, huegel=(0.40, 0.44, 0.28)); marm = (0.90, 0.87, 0.80)
        w_, d_, h_ = 11.0, 7.6, 4.3; x0, y0 = cx - 5.5, cy - 3.6; rot = (0.80, 0.36, 0.26)
        rm = innen.raum(w=w_, d=d_, h=h_, wand=rot, boden=(0.86, 0.83, 0.76), offen=("s", "e", "w"), nischen=[("n", 1.6, 0.7, 1.35, 2.35), ("n", 9.4, 0.7, 1.35, 2.35)], platte=0.92, sockel=0.7)
        innen.put(g, rm, x0, y0, cz); yn = y0 + d_
        g.box((x0 - 0.3, yn - 0.03, cz), (x0 + w_ + 0.3, yn + 0.05, cz + 0.95), (0.42, 0.33, 0.28), 0.18)                                    # dunkler Sockel, davor: gemalte Felder
        for (a_, b_) in ((2.4, 4.6), (4.9, 6.1), (6.4, 8.6)):
            for (p0, p1) in (((a_, 1.25), (b_, 1.31)), ((a_, 3.25), (b_, 3.31)), ((a_, 1.25), (a_ + 0.06, 3.31)), ((b_ - 0.06, 1.25), (b_, 3.31))):
                g.box((x0 + p0[0], yn - 0.014, cz + p0[1]), (x0 + p1[0], yn + 0.05, cz + p1[1]), (0.90, 0.74, 0.36))
        g.box((x0 + 5.2, yn - 0.02, cz + 1.9), (x0 + 5.8, yn + 0.05, cz + 2.7), (0.20, 0.34, 0.30))
        for nz_ in rm.nischen: innen.put(g, innen.krug(0.46, col=innen.BRONZE), x0 + nz_[0], y0 + nz_[1], cz + nz_[2])
        sl = innen.saeule(h=3.9, r=0.25, col=marm)                                                                                     # Saeulen zum Garten (Westen) und an der Nordwand
        for i in range(5): innen.put(g, sl, x0 + 0.05, y0 + 0.45 + i * 1.72, cz)
        g.box((x0 - 0.33, y0 + 0.05, cz + 3.9), (x0 + 0.43, yn + 0.3, cz + 4.35), marm)
        # Garten im Westen: Becken, Hecken, Zypressen, Blumen
        rr = np.random.default_rng(3); g.box((x0 - 15, cy - 2.2, cz - 0.7), (x0 - 3.2, cy + 2.6, cz - 0.28), marm); g.box((x0 - 14.6, cy - 1.8, cz - 0.28), (x0 - 3.6, cy + 2.2, cz - 0.24), (0.24, 0.44, 0.52), 0.06)
        for yy in (cy - 4.0, cy + 4.4): g.box((x0 - 16, yy - 0.4, cz - 0.75), (x0 - 2.5, yy + 0.4, cz + 0.1), (0.24, 0.38, 0.22))
        n = 36; x = x0 - rr.uniform(3, 46, n); y = cy + rr.choice([-1, 1], n) * rr.uniform(5.5, 30, n); stadt.kugeln(g, x, y, np.full(n, cz + 2.4), np.full(n, 1.0), np.full(n, 3.5), np.array([0.20, 0.32, 0.20]), 8, 5)
        n = 60; x = x0 - rr.uniform(2.2, 16, n); y = cy + rr.choice([-1, 1], n) * rr.uniform(2.9, 3.5, n); stadt.kugeln(g, x, y, np.full(n, cz - 0.55), np.full(n, 0.18), np.full(n, 0.18), np.array([0.80, 0.30, 0.34]), 6, 4)
        g.box((x0 - 60, cy - 34, cz - 0.75), (x0 - 46, cy + 34, cz + 6.0), (0.86, 0.80, 0.68))                                         # Fluegel des Palasts jenseits des Gartens
        for (a_, b_) in ((2.5, 4.5), (6.5, 8.5)): g.box((x0 + a_ + 0.1, yn - 0.008, cz + 1.35), (x0 + b_ - 0.1, yn + 0.05, cz + 3.2), (0.94, 0.86, 0.66), 0.5)        # helle Wandfelder
        for i in range(9):                                                                                                               # Vorhang rechts (Falten), an einer Stange
            xv = x0 + 9.9 + 0.13 * i; g.box((xv, yn - 0.10 - 0.035 * (i % 2), cz + 0.12), (xv + 0.125, yn - 0.02, cz + 3.5), (0.84, 0.62, 0.26) if i % 2 else (0.74, 0.52, 0.20), 0.2)
        innen.limb(g, (x0 + 9.7, yn - 0.07, cz + 3.55), (x0 + 11.0, yn - 0.07, cz + 3.55), 0.025, 0.025, innen.BRONZE, 8)
        # Triclinium: drei Liegen im U um die Tafel, das U ist zum Betrachter (Ostsuedost) offen; alle drei sind von vorn-seitlich zu sehen
        hk = 0.44; tx, ty = cx - 0.1, cy + 0.35; self.pi_k = []
        def liege(theta, fig, pol, dl, rad=1.86):                                         # Kline tangential, Kopfende um dl Grad zum Tisch gedreht; Brust zum Tisch, Fuesse nach hinten aussen
            th = math.radians(theta); x, y = tx + rad * math.cos(th), ty + rad * math.sin(th); M = innen.place(x, y, cz, th + math.pi / 2 - math.radians(dl)); F = M @ innen.tr(-0.16, 0.10, hk) @ innen.rz(math.pi / 2)
            innen.add(g, innen.kline(l=2.35, b=1.02, h=hk, polster=pol), M); e = (np.asarray(fig.ell) + np.asarray(fig.hands[0])) / 2; wk = math.atan2(fig.hands[0][1] - fig.ell[1], fig.hands[0][0] - fig.ell[0])
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.84, 0.70, 0.40), 0.0, 18, 10), F @ innen.tr(e[0], e[1], 0.036) @ innen.rz(wk) @ innen.sc(0.27, 0.15, 0.062))   # Rollkissen unter dem linken Unterarm
            innen.add(g, fig, F); self.pi_k.append((x, y, th))
        liege(150.0, self.pilatus("gelagert"), (0.46, 0.14, 0.38), 18.0, 2.0)
        liege(66.0, lager(lambda **kw: KG.gewandfigur(1.62, (0.64, 0.56, 0.70), bart=None, kopf=(0.90, 0.86, 0.76), kopfart="tuch", haar=(0.16, 0.12, 0.10), saum=(0.86, 0.70, 0.30), **kw), 1.62, turn=-0.35), (0.50, 0.22, 0.18), 26.0, 2.1)
        liege(234.0, lager(lambda **kw: KG.gewandfigur(1.78, (0.56, 0.36, 0.30), bart=None, haar=(0.22, 0.17, 0.12), saum=(0.80, 0.66, 0.30), **kw), 1.78, turn=0.2, greif=False), (0.50, 0.22, 0.18), 26.0, 2.1)
        # die Tafel: runde Platte auf drei schlichten gedrechselten Beinen, voll gedeckt
        dm, ht = 1.56, 0.46; tb = Geo(); holz = (0.46, 0.31, 0.18)
        tb.revolve(innen._chaikin([(1e-3, ht - 0.05), (dm / 2 - 0.04, ht - 0.05), (dm / 2, ht - 0.03), (dm / 2, ht - 0.008), (dm / 2 - 0.012, ht), (1e-3, ht)], 1), 40, holz)
        bein = Geo(); bein.revolve(innen._chaikin([(0.030, 0.0), (0.050, 0.03), (0.034, 0.09), (0.052, 0.17), (0.036, 0.26), (0.048, ht - 0.10), (0.044, ht - 0.05)], 2), 14, tuple(c * 0.82 for c in holz))
        for k in range(3): a_ = k * 2.094 + 0.5; innen.put(tb, bein, (dm / 2 - 0.16) * math.cos(a_), (dm / 2 - 0.16) * math.sin(a_), 0.0)
        for i, (was, a_, q, r_) in enumerate((("brot", 0.0, 0.0, 0.19), ("trauben", 0.4, 0.50, 0.17), ("fisch", 1.45, 0.50, 0.18), ("fleisch", 2.5, 0.50, 0.17), ("feigen", 3.55, 0.50, 0.15), ("granat", 4.6, 0.50, 0.15), ("oliven", 5.6, 0.50, 0.13))):
            innen.put(tb, innen.schale(r_, was, seed=4 + i, col=innen.BRONZE if i % 2 else innen.TON), q * math.cos(a_), q * math.sin(a_), ht, a_)
        innen.put(tb, innen.krug(0.30, col=innen.BRONZE), 0.26 * math.cos(3.0), 0.26 * math.sin(3.0), ht, 0.4)
        for a_ in (0.95, 2.0, 3.05, 4.1, 5.1): innen.put(tb, innen.becher(0.10), 0.70 * math.cos(a_), 0.70 * math.sin(a_), ht)
        innen.put(g, tb, tx, ty, cz); innen.put(g, innen.rug(6.0, 5.8, (0.52, 0.24, 0.18)), tx, ty, cz + 0.004)
        # Anrichte an der Nordwand: noch mehr Schuesseln, Kruege, Amphoren; zwei Lampenstaender
        ax, ay = cx + 2.9, yn - 0.75; innen.put(g, innen.tisch_niedrig(dm=1.9, h=0.62, rund=False, bronze=True), ax, ay, cz)
        for i, (was, dx) in enumerate((("fleisch", -0.66), ("feigen", -0.22), ("trauben", 0.22), ("brot", 0.66))): innen.put(g, innen.schale(0.17, was, seed=30 + i), ax + dx, ay, cz + 0.62)
        for i, dx in enumerate((-0.45, 0.0, 0.45)): innen.put(g, innen.krug(0.30, col=innen.BRONZE if i == 1 else innen.TON), ax + dx, ay + 0.36, cz + 0.62, 0.7 * i)
        for i, (dx, dy) in enumerate(((1.5, 0.1), (1.95, -0.25), (1.6, -0.6))): innen.put(g, innen.krug(0.85 + 0.08 * i), ax + dx, ay + dy, cz, 1.1 * i)
        for (lx, ly) in ((x0 + 1.3, yn - 0.9), (ax - 1.5, yn - 0.6), (cx + 5.0, cy + 0.6)): innen.put(g, innen.lampenstaender(1.5), lx, ly, cz)
        # Diener mit Weinkrug, Diener mit Platte, Musikant mit Leier
        d1 = KG.gewandfigur(1.66, (0.72, 0.66, 0.52), bart=None, haar=(0.14, 0.11, 0.09), haltend="r", guertel=(0.40, 0.30, 0.20)); innen.add(d1, innen.krug(0.32), innen.tr(d1.halt[0] + 0.02, d1.halt[1], d1.halt[2] - 0.16))
        innen.put(g, d1, tx + 3.35 * math.cos(2.78), ty + 3.35 * math.sin(2.78), cz, 2.78 + math.pi)
        d2 = KG.gewandfigur(1.70, (0.64, 0.60, 0.50), bart=None, haar=(0.20, 0.15, 0.11), haltend=True, guertel=(0.40, 0.30, 0.20)); innen.add(d2, innen.schale(0.22, "fleisch", seed=41, col=innen.BRONZE), innen.tr(d2.halt[0] + 0.06, d2.halt[1], d2.halt[2] + 0.02))
        innen.put(g, d2, tx + 3.3 * math.cos(1.85), ty + 3.3 * math.sin(1.85), cz, 1.85 + math.pi)
        mu = KG.gewandfigur(1.64, (0.50, 0.58, 0.62), bart=None, haar=(0.16, 0.12, 0.10), haarstil="nacken", sitz=0.44, haltend=True); hx, hy, hz = mu.halt
        for k in (-1, 1): innen.limb(mu, (hx + 0.05, hy + k * 0.06, hz - 0.12), (hx + 0.07, hy + k * 0.16, hz + 0.34), 0.016, 0.012, (0.46, 0.30, 0.16), 6)
        innen.limb(mu, (hx + 0.07, hy - 0.17, hz + 0.32), (hx + 0.07, hy + 0.17, hz + 0.32), 0.012, 0.012, (0.46, 0.30, 0.16), 6); innen.add(mu, Geo().sphere((0, 0, 0), 1.0, (0.50, 0.33, 0.18), 0.0, 12, 8), innen.tr(hx + 0.05, hy, hz - 0.12) @ innen.sc(0.07, 0.13, 0.10))
        for k in range(5): innen.limb(mu, (hx + 0.075, hy - 0.08 + 0.04 * k, hz - 0.06), (hx + 0.075, hy - 0.10 + 0.05 * k, hz + 0.32), 0.003, 0.003, (0.92, 0.88, 0.74), 4)
        mx, my = tx - 3.7, ty + 0.2; g.box((mx - 0.24, my - 0.22, cz), (mx + 0.20, my + 0.22, cz + 0.44), (0.40, 0.27, 0.16)); innen.put(g, mu, mx, my, cz, -0.25)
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
        o.text((q[0] + 24, q[1] - 16), "SEPPHORIS", "Inter-Bold.otf", 30, RED, a, "l", 2.5); self.sep_px = q
        a = ka * ramp(ta, 105.0, 105.5) * (1 - ramp(ta, 108.5, 109.2)) + ka * ramp(ta, 113.0, 113.5); ort(*J, "JERUSALEM", a, RED if ta >= 120.8 else TEXT, 28, dx=18, dy=-8, r=6 + 3 * ramp(ta, 120.6, 121.0))
        o.text((96, 1000), "ROUTE SCHEMATIC  ·  JOSEPHUS, ANTIQUITIES 17.286–295", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)
        return ka

    ZT0, ZT1, ZN, ZP0 = 85.5, 90.9, 4, 8.0 / 37.0 * 0.6                        # Zeitraffer: Beginn, Ende, Zahl der Tage, Anfangsphase (Sonne 25 Grad hoch)
    def zlauf(self, ta):
        """Fortschritt 0..1 des Zeitraffers: weich an- und auslaufend (Trapez: je 18 % der Zeit beschleunigen/bremsen)."""
        u = min(1.0, max(0.0, (ta - self.ZT0) / (self.ZT1 - self.ZT0))); k = 0.18
        v = u * u / (2 * k) if u < k else (k / 2 + (u - k)) if u < 1 - k else (1 - k) - (1 - u) ** 2 / (2 * k); return v / (1 - k)
    def sonne(self, ta):
        """Zeitraffer RUECKWAERTS (85,5–90,9): VIER Tage. Blick nach Osten: die Morgensonne SINKT hinter den Oelberg (rueckwaerts laufender
        Sonnenaufgang), es wird weich dunkel, die naechste Sonne kommt von oben ins Bild und sinkt wieder. Die Lichtrichtung (Schatten) bleibt
        fest; Helligkeit von Welt und Himmel folgen einer glatten Kosinuskurve. Setzt zs_show (Scheibe), zs_dim (Welt), zs_n (Nacht 0..1)."""
        if not (self.ZT0 < ta < self.ZT1): self.zs_n = 0.0; return 0.0
        p = self.ZP0 + self.ZN * self.zlauf(ta); q = p % 1.0; d = q / 0.6
        el = 33.0 - 37.0 * d if q < 0.66 else 75.0 - 42.0 * (q - 0.66) / 0.34                         # nach dem Untergang kommt die naechste Sonne von weit oben (ihr Schein tritt weich ins Bild)
        self.zs_show = (SON01[0] + 6.0 * (min(d, 1.1) - self.ZP0 / 0.6) * (el < 34.0), el)
        self.zs_vis = float(np.clip((el - 0.5) / 9.0, 0, 1)) ** 0.8
        self.zs_n = 0.5 - 0.5 * math.cos(2 * math.pi * (p - self.ZP0)); self.zs_dim = 1.0 - 0.24 * self.zs_n
        return 1.0

    def kamera(self, ta):
        # Runde 6: ab 92,1 wieder die Vogelperspektive von SUEDOSTEN (Tempelfront, Tor mit dem Adler im Hauptbild). Der Wechsel vom Blick
        # in den Osthimmel dorthin ist eine weiche Ueberblendung 90,9–92,1 (frame() rechnet in dieser Zeit beide Kameras, self._ost waehlt).
        if (ta >= UEB1 or (self._ost and ta >= UEB0 - 0.2)) and ta < 110.0:
            return KG.fahrt([(UEB0 - 0.2, (40, -18, 44, 436, 308.4, 36.2, 36)), (97.0, (40, -13.5, 44, 451, 311, 37.6, 36)), (99.8, (40, -12, 44, 455, 312, 38, 36)),
                             (103.4, (self.ps[0] + 6, self.ps[1] - 14, 40, 96, 322, 40, 36)), (110.0, (self.ps[0] + 6, self.ps[1] - 10, 40, 90, 324, 41, 36))], ta)
        if ta < 97.0:                                                                                  # Himmel (Zeitreise) – Blick senkt sich Richtung Hof (wird 90,9–92,1 ueberblendet)
            e0 = Cam(K01[:3], *K01[3:]).eye; B = lambda dx, dy, dz, az, el, d: KG.blick((e0[0] + dx, e0[1] + dy, e0[2] + dz), az, el, d, 36.0)
            ka = B(30, -12, 35, 82, 29, 380); kb = B(36, -15, 37, 80.5, 30, 380)
            if ta < 95.0: return campath([(85.3, K01), (90.5, B(0, 0, 0, K01[4] + 0.6, K01[5] + 1.2, K01[3])), (92.9, ka), (95.0, kb)], ta) if ta < 92.9 else KG.fahrt([(92.9, ka), (95.0, kb)], ta)
            u = ramp(ta, 95.0, 97.0) ** 1.6; kc = B(170, 0, 190, 68, 10, 380); return Cam(*(lambda v: (v[:3], *v[3:]))([a + (b - a) * u for a, b in zip(kb, kc)]))
        if ta < 110.0:
            return KG.fahrt([(97.0, (40, -13.5, 44, 451, 311, 37.6, 36)), (99.8, (40, -12, 44, 455, 312, 38, 36)), (103.4, (self.ps[0] + 6, self.ps[1] - 14, 40, 96, 322, 40, 36)), (110.0, (self.ps[0] + 6, self.ps[1] - 10, 40, 90, 324, 41, 36))], ta)
        return KG.fahrt([(110.0, (-480, 230, 30, 1300, 345, 43, 36)), (121.3, (-480, 230, 30, 1300, 345, 43, 36)), (132.0, (-540, 60, 30, 1050, 338, 41, 36)),
                         (139.5, (-330, -210, 40, 1350, 340, 41, 36)), (145.5, (-400, -270, 45, 880, 333, 35, 36)), (150.3, (-640, -300, 50, 560, 304, 31, 36)),
                         (155.2, (-690, -330, 48, 500, 312, 35, 36)), (164.5, (-682, -372, 46, 400, 322, 40, 36))], ta)

    def lupen(self, t, ta):
        """Alle Lupenbilder dieses Bildes (VOR dem Hauptbild rendern). Rueckgabe: dict name -> (alpha, bild, kamera)."""
        Wt = self.W; R = self.R; L = {}; rb = self.rb
        def zeig(name, a, cam, extra=None, **kw):
            if a > 0.004: L[name] = (a, Wt.lupenbild(cam, t, extra=extra, kaiphas=False, **kw), cam)
        if 91.2 < ta < 94.2: self.brauch("rufer")
        if 92.4 < ta < 110.0: self.brauch("adler")
        if 99.5 < ta < 110.0: self.brauch("tote")
        if 98.0 < ta < 100.8: self.brauch("sturm")
        if 109.5 < ta < 113.2: self.brauch("fz")
        if 113.9 < ta < 119.0: self.brauch("sepph")
        if 123.9 < ta < 130.6: self.brauch("kreuzweg")
        if 133.4 < ta < 139.2: self.brauch("josephus")
        if 142.6 < ta < 150.2: self.brauch("pilatus")
        if 150.2 < ta < 155.6: self.brauch("fz")
        if 154.4 < ta: self.brauch("protest")
        # 91,4 "demanding justice": zehn Rufer vorn, die Menge von damals ringsum
        if 92.0 < ta < 94.1:
            cam = KG.lupencam(self.pj, az_von((self.pj[0] - self.ad[0], self.pj[1] - self.ad[1])) + 24 - 6 * ramp(ta, 91.4, 94.0), 12.0, 10.5, 1.25, 30)
            zeig("recht", pulse(ta, 92.1, 94.0, 0.3, 0.25), cam, menge=self.mj, dk=0.9, extra=lambda h_: (h_(1.3), R.draw(self.m_ruf[int(ta * 13.0) % 8]), h_(1.0)))
        # 94,0 der goldene Adler am Tor: erst oben (Maenner an Seilen, Aexte), dann folgt der Blick dem Sturz
        u = ease(ramp(ta, 94.7, 95.55))
        if 93.9 < ta < 96.0:
            cam = KG.lupencam((self.ad[0], self.ad[1], HOF), az_von(-self.ost) + 20 - 6 * u, -13.0 + 27.0 * u, 15.5 + 2.5 * u, 18.2 - 11.2 * u, 44)
            zeig("adler", pulse(ta, 94.0, 95.95, 0.25, 0.25), cam, menge=self.madl, dk=0.95, extra=lambda h_: self.adler(ta, h_))
        # 98,2 die Soldaten stuermen herein / 100,7 der Hof danach
        ps = self.ps; cam = KG.lupencam(ps, az_von(-self.s_dir) + 30, 11.0, 11.5, 1.1, 32)
        def sturm(h_):
            h_(2.3)
            for j in range(15):
                lat = (j % 3 - 1) * 1.45; s_ = 42.0 + 6.5 * (ta - 98.2) - 2.6 * (j // 3) - 0.5 * (j % 3)
                if s_ < 0: continue
                q = self.s_q0 + self.s_dir * s_ + np.array([-self.s_dir[1], self.s_dir[0]]) * lat; self.g_lauf.draw(q[0], q[1], HOF, self.s_ang, s_ + 0.7 * (j % 3))
            h_(1.0)
        if 98.1 < ta < 100.7: zeig("sturm", pulse(ta, 98.2, 100.65, 0.25, 0.25), cam, menge=self.ms, dk=0.85, extra=sturm)
        if False: zeig("tote", pulse(ta, 100.7, 104.4, 0.3, 0.4), KG.lupencam(ps, az_von(-self.s_dir) + 30 + 4 * ramp(ta, 100.7, 104.4), 19.0, 17.0, 0.5, 30), menge=self.m_nix, dk=0.7, vk=0.9,
             extra=lambda h_: (h_(1.0), R.draw(self.m_st), self.lieg.draw(1.0), h_(1.1), R.draw(self.m_tot), h_(1.0)))
        # 109,9 die Legionen auf dem Marsch (Kulisse)
        c = getattr(self, "ma", (0, 0, 0)); x0 = c[0] - 10 + 1.35 * (ta - 109.0); cam = KG.lupencam((x0 - 7.5, c[1], c[2]), 298, 9.0, 15.0, 1.2, 30)
        def marsch(h_):
            h_(1.0); R.draw(self.m_ma); h_(1.5); self.g_fz.draw(x0 + 2.2, c[1], c[2] + 0.06, 0.0, x0)
            for j in range(48): self.g_marsch.draw(x0 - 1.9 * (j // 3), c[1] + (j % 3 - 1) * 1.25, c[2] + 0.06, 0.0, x0 + 0.23 * (j % 3) + 0.11 * (j // 3 % 2))
            h_(1.0)
        zeig("marsch", pulse(ta, 109.9, 113.0, 0.3, 0.3), cam, volk=False, wege=False, extra=marsch)
        # 114,3 Sepphoris brennt; vorn werden die Bewohner weggefuehrt
        if 114.0 < ta < 118.9:
            c = self.se; xk = c[0] + 2.5 + 1.0 * (ta - 116.5); cam = KG.lupencam((c[0] - 1.0, c[1] - 40.0, c[2]), 328 + 6 * ramp(ta, 114.2, 118.8), -1.5, 14.5, 3.3, 42)
            def sepph(h_):
                h_(1.45); R.draw(self.m_se); R.draw(self.m_sfl[int(ta * 9) % 4], emis=1.0, glow=(0.25, 0.08, 0.0))
                for j in range(14): self.g_gef[j % 3].draw(xk - 1.5 * (j // 2) - 0.3 * (j % 2), c[1] - 40.0 + (j % 2 - 0.5) * 1.3, c[2] + 0.06, 0.0, xk + 0.37 * j)
                for j, (dx, dy) in enumerate(((1.8, 0.0), (-3.0, 2.3), (-7.5, -2.3), (-12.4, 0.0))): self.g_marsch.draw(xk + dx, c[1] - 40.0 + dy, c[2] + 0.06, 0.0, xk + 0.3 * j)
                h_(1.0)
                for q in self.se_r: self.rauchsaeule(q, t, n=60, hoch=70.0)
            zeig("sepph", pulse(ta, 114.2, 118.8, 0.35, 0.4), cam, volk=False, wege=False, extra=sepph)
        # 124,5 "crucified": Kreuze beiderseits der Strasse (nah)
        if 124.0 < ta < 130.5:
            Lw = np.asarray(stadt.WEGE_LANG[self.KW], float)[:, :2]; q, w = KG.auf_weg(Lw, self.KS); z = float(stadt.weg_h(self.S.G, np.array([q[0]]), np.array([q[1]]))[0])
            cam = KG.lupencam((q[0], q[1], z), az_von((-math.cos(w), -math.sin(w))) + 14 - 5 * ramp(ta, 124.2, 130.4), 6.0, 17.0, 2.2, 38)
            zeig("kreuz", pulse(ta, 124.3, 130.3, 0.4, 0.5), cam, wege=False, extra=lambda h_: (h_(1.15), R.draw(self.m_kw), h_(1.0)))
        # 133,8 Josephus schreibt
        c = getattr(self, "jo", (0, 0, 0)); cam = KG.lupencam((c[0] + 2.2, c[1] + 2.25, c[2]), 318 + 10 * ramp(ta, 133.6, 139.0), 15.0, 6.6, 1.0, 30)
        zeig("jos", pulse(ta, 133.7, 138.9, 0.35, 0.4), cam, volk=False, wege=False, extra=lambda h_: (h_(1.25), R.draw(self.m_jo), R.draw(self.m_jf[int(abs(math.sin(ta * 1.1)) * 3.99)]), h_(1.0)))
        # 142,9 Pilatus speist im Palast
        c = getattr(self, "pi", (0, 0, 0)); cam = KG.lupencam((c[0] - 0.35, c[1] + 0.45, c[2]), 284 + 6 * ramp(ta, 142.9, 149.9), 27.0, 9.6, 0.7, 30)
        if os.environ.get("K02_SEITE") and hasattr(self, "pi_k"):                                      # Pruefansicht: von der Seite auf Polsterhoehe (Kontakt Figur/Liege)
            kx, ky, kth = self.pi_k[int(os.environ["K02_SEITE"]) % 3]; cam = KG.lupencam((kx, ky, c[2]), math.degrees(-kth) + 90.0 + 180.0, 1.0, 4.2, 0.62, 30)
            if os.environ["K02_SEITE"] == "3": cam = KG.lupencam((c[0] - 0.1, c[1] + 0.35, c[2]), 0.0, 89.0, 10.5, 0.5, 30)        # Draufsicht: haengt etwas ueber die Kanten?
        zeig("pil", pulse(ta, 142.9, 149.9, 0.4, 0.5), cam, volk=False, wege=False, extra=lambda h_: (h_(1.18), R.draw(self.m_pi), h_(1.0)))
        # 151,0 die Feldzeichen (Nacht): Traeger an der Spitze der Kolonne
        if 150.5 < ta < 155.4:
            kopf = self.fz_u[-1] - 250.0 * (1 - ease(ramp(ta, 150.6, 155.0))); q, w = KG.auf_weg(self.fz, kopf - 2.2); G = self.S.G
            cam = KG.lupencam((q[0], q[1], float(G.h(q[0], q[1])) + 0.3), az_von((-math.cos(w), -math.sin(w))) + 38, 1.0, 9.6, 2.05, 30)
            ft = 1 - 0.91 * ease(ramp(ta, 151.2, 152.1)); fq = 0.5 + 0.5 * ft; Mt = innen.tr(0.195, -0.27, 1.93) @ innen.sc(fq, fq, ft) @ innen.tr(-0.195, 0.27, -1.93)     # das Tuch gleitet an der Stange herab
            def zeichen(h_):
                h_(1.0 + 2.3 * ramp(ta, 150.3, 152.6) * (1 - ramp(ta, 155.0, 156.4)))
                for j in range(14):
                    s_ = kopf - 2.2 * (j // 2); q_, w_ = KG.auf_weg(self.fz, s_); lat = (j % 2 - 0.5) * 1.7; x = q_[0] - math.sin(w_) * lat; y = q_[1] + math.cos(w_) * lat; z = float(G.h(x, y)) + 0.3
                    (self.g_fz if j < 4 else self.g_marsch).draw(x, y, z, w_, s_ + 0.3 * (j % 2))
                    if j < 4: R.draw(self.m_tuch, M=innen.place(x, y, z, w_) @ Mt)
                h_(1.0)
            zeig("fz", pulse(ta, 150.6, 155.2, 0.3, 0.3), cam, nacht=0.86 * ramp(ta, 150.3, 152.6) * (1 - ramp(ta, 155.0, 156.4)), wege=False, extra=zeichen)
        # 156,0 der Protest auf dem Platz; 157,7 Soldaten in Zivil; 160,5 die Knueppel; 161,0 der Schlag
        ph = self.hofp; cam = KG.lupencam(ph, 252 + 8 * ramp(ta, 156.0, 163.6), 13.0 + 3.0 * ramp(ta, 160.8, 162.2), 15.0, 1.2, 30)
        zeig("prot", pulse(ta, 156.0, 164.0, 0.3, 0.5), cam, wege=False, extra=lambda h_: self.protest(ta, h_, True))
        return L

    def adler(self, ta, hell):
        """Im Hauptbild UND in der Lupe: Maenner auf dem Torbau und an den Seilen, der Adler faellt (94,7–95,5) und bleibt vor dem Tor liegen."""
        R = self.R; u = ramp(ta, 94.7, 95.5); x, y, z = self.ad; hell(1.3)
        if ta >= 92.6 and "adler" in self._gebaut: R.draw(self.m_adm); R.draw(self.m_adh[int(ta * 15.0) % 6 if ta < 94.75 else 2])
        M = innen.place(x + self.ost[0] * 1.25 * ease(u), y + self.ost[1] * 1.25 * ease(u), z - (z - HOF - 3.36) * u * u, self.ad_ang) @ innen.ry(1.57 * ease(u)) @ innen.rx(0.35 * math.sin(math.pi * u))
        R.draw(self.m_ad, M=M, glow=(0.10, 0.07, 0.0)); hell(1.0)

    def protest(self, ta, hell, nah):
        """Menge auf dem Platz vor dem Palast (am Tag), Pilatus auf der Terrasse; dieselben Figuren im Hauptbild und in der Lupe (nah: kleine rote
        Marken ueber den Soldaten in Zivil). 160,5 Knueppel heraus, 161,0 EIN Schlag; die Getroffenen fallen, die Umstehenden weichen zurueck."""
        R = self.R; Wt = self.W; k = 1.25 if nah else 1.0; hell(k); zp = self.hofp[2]; R.draw(self.m_prf); R.draw(self.m_pil)
        f = 1.0 - ease(ramp(ta, 161.3, 162.9))                                                        # weiter hinten: einige sinken zu Boden
        if f > 0.012: R.draw(self.m_prf2, M=self._zs(zp, f))
        self.lieg_pr.draw(ramp(ta, 161.3, 162.9))
        for (x, y, w0, wa, s1, t0, v, ruf) in self.pn:
            s_ = s1 * ease(ramp(ta, t0 + 0.3, t0 + 0.3 + 0.9 * s1 + 0.5)); dw = (wa - w0 + math.pi) % (2 * math.pi) - math.pi; w = w0 + dw * ease(ramp(ta, t0, t0 + 0.45))
            if ta < t0:
                if ruf: R.draw(self.m_pnr[v], M=innen.place(x, y, zp, w0))
                else: self.g_pn[v].draw(x, y, zp, w0, stehend=True)
            else: self.g_pn[v].draw(x + math.cos(wa) * s_, y + math.sin(wa) * s_, zp, w, strecke=s_, stehend=(s_ <= 0.01 or s_ >= s1 - 0.01))
        a = 0.1 + 2.6 * ease(ramp(ta, 160.45, 160.95)) - 1.8 * ramp(ta, 161.0, 161.16); A = self.zv_a
        i = int(np.argmin([abs(a - v) for v in A[:5]])) if ta < 161.0 else (4 if ta < 161.05 else 5 if ta < 161.11 else 6)
        for (x, y, w0, w1) in self.ziv:
            dw = (w1 - w0 + math.pi) % (2 * math.pi) - math.pi; R.draw(self.m_zv[i], M=innen.place(x, y, zp, w0 + dw * ease(ramp(ta, 160.4, 160.8))))
        for (x, y, w0, w1, j) in self.opf:                                                            # die Getroffenen: fallen vom Schlaeger weg nach vorn
            th = ramp(ta, 161.12, 161.5) ** 2 * (math.pi / 2); dw = (w1 - w0 + math.pi) % (2 * math.pi) - math.pi; w = w0 + dw * ease(ramp(ta, 161.05, 161.3))
            if th < math.pi / 2 - 1e-3: R.draw(self.m_opf[j], M=innen.place(x, y, zp, w) @ innen.ry(th))
            else: R.draw(self.m_opl[j], M=innen.place(x, y, zp + 0.01, w))
        a = ramp(ta, 157.7, 158.2)
        if a > 0:
            for (x, y, _, _) in self.ziv: Wt.marke((x, y, zp + 2.10), (0.11 if nah else 0.5) * a, (1.0, 0.06, 0.04), emis=0.7)
        hell(1.0)

    def _zs(self, z0, f):
        M = np.eye(4); M[2, 2] = max(f, 1e-3); M[2, 3] = z0 * (1 - max(f, 1e-3)); return M

    _ost = False

    def frame(self, t):
        ta = A0 + t
        if not (UEB0 < ta < UEB1): self._ost = False; return self._frame(t)
        u = ease(ramp(ta, UEB0, UEB1)); self._ost = False; A = np.asarray(self._frame(t), np.float32)
        self._ost = True; B = self._frame(t); self._ost = False
        return np.clip(A * (1 - u) + np.asarray(B, np.float32) * u + 0.5, 0, 255).astype(np.asarray(B).dtype)

    def _frame(self, t):
        Wt = self.W; R = self.R; S = self.S; ta = A0 + t; cam = self.kamera(ta)
        self.rb = ramp(ta, 87.6, 90.4) * (1 - ramp(ta, 130.0, 133.0))                                 # Rueckblende 4 v. Chr.
        self.zs_dim = 1.0; self.zs_w = self.sonne(ta)                                                 # Zeitraffer rueckwaerts: die Sonne laeuft, die Jahre zaehlen zurueck
        tw = ta if ta < 110.0 else t                                                                  # Weltzeit (Rauch, Menge): bis zur Landkarte die von k01 (nahtlos), danach wie bisher (Anschluss k03)
        alt = 88.0 <= ta < 110.0                                                                      # die Menge von damals (andere Leute, Staende an der Osthalle) – wechselt, waehrend man in den Himmel schaut
        sold = 0.0
        dk = 1.0 - 0.12 * ramp(ta, 88.6, 90.0) - 0.22 * ramp(ta, 92.6, 94.4) + 0.18 * ramp(ta, 100.2, 102.5)
        vk = 1.0 - 0.15 * ramp(ta, 100.6, 103.0)
        dk *= self.zs_dim; vk *= self.zs_dim
        if ta >= 110.0: dk = 1.0; vk = 1.0
        nacht = 0.86 * ramp(ta, 150.3, 152.6) * (1 - ramp(ta, 155.0, 156.4))                         # nur die Feldzeichen bei Nacht; der Protest spielt am Tag
        L = self.lupen(t, ta) if not (104.9 < ta < 109.7) else {}
        aj = pulse(ta, 95.55, 98.35, 0.75, 0.55); jb = self.jericho(t, ta) if aj > 0.004 else None      # "executed": Ankunft ueber Jericho
        if 105.33 < ta < 121.17 or aj > 0.996:                                                        # NUR wenn Landkarte / Jericho-Bild voll decken: kein Stadtbild noetig (vorher blinkte der Uebergang bei 104,9)
            R.begin(cam); hell = Wt.hell
        else:
            leer = ramp(ta, 99.6, 103.4) if 88.0 <= ta < 110.0 else 0.0
            hell = Wt.bild(cam, tw, dk=dk, vk=vk, sold=sold, nacht=nacht, menge=self.m_nix if alt else None, leer=min(1.0, leer), himmel_=(ta < 97.0))
            if alt:                                                                                   # die Menge von damals; 99,6 ff. duennt sie von Norden her aus
                hell(vk); K = self.KG_; R.draw(self.m_st)
                for k_ in range(K):
                    f = 1 - ease(ramp(ta, 99.5 + 3.0 * k_ / K, 100.5 + 3.0 * k_ / K))
                    if f > 0.012: R.draw(self.m_gr[k_], M=None if f > 0.999 else self._zs(HOF, f))
                if ta > 99.7: self.brauch("tote"); hell(1.25); self.lieg.draw(ramp(ta, 99.8, 103.2)); R.draw(self.m_tot, M=self._zs(HOF, ease(ramp(ta, 100.2, 101.0))))
            hell(1.0)
            if ta < 110.0:
                if alt: self.adler(ta, hell)
                a = ramp(ta, 92.8, 94.4)                                                               # die Menge (Lichter) – "demanding justice"
                if a > 0:
                    n = int(self.nv * (1 - ramp(ta, 99.6, 103.0) ** 0.8)); R.draw(Wt.m_li, emis=a, count=n * self.li_n)    # 99,6–103: die Lichter gehen aus
                u = np.clip((ta - self.s_t0) / 1.9, 0, 1); u = u * u * (3 - 2 * u); k = u > 0
                if k.any():
                    p = self.s_src[k] + (self.s_dst[k] - self.s_src[k]) * u[k, None]; self.p_rot.draw(np.concatenate([p, np.full((k.sum(), 1), HOF + 1.2 + 1.3 * ramp(ta, 100.6, 102.6))], 1), 1.9 - 1.45 * ramp(ta, 100.6, 102.6), (1.0, 0.22, 0.16), emis=0.8)
            else:
                hell(dk)
                a = 1 - ramp(ta, 129.6, 132.2)                                                         # Kreuze: wachsen von der Stadt aus die Strassen entlang bis zum Horizont, verblassen bei "today"
                if ta < 132.3:
                    kr = self.kr; sc = 12.0 * (1 + np.minimum(kr[:, 3], 6000.0) / 4000.0) * np.clip((ta - 121.5 - kr[:, 4] * 3.4) / 0.8, 0, 1); I = np.concatenate([kr[:, :3], sc[:, None], np.tile(np.array([[0.13, 0.10, 0.09]]), (len(sc), 1))], 1)
                    R.draw(R.instances(self.m_kr, I), alpha=a)
                if ta >= 154.6: self.brauch("protest"); self.protest(ta, hell, False)
                a = pulse(ta, 145.7, 150.6, 0.3, 0.8)
                R.line(self.l_geh, BERN, 4.0, a, emis=2.2, to=ramp(ta, 145.9, 147.4), depth="vorn", vor=0.02)
                if a > 0 and ta > 147.3: Wt.marke(self.pal_in, 7.0 * a * (1 + 0.25 * math.sin(ta * 5.0)), (1.0, 0.72, 0.27), emis=1.0)
                if 150.4 < ta < 156.2:                                                                 # Feldzeichen: Kolonne zieht bei Nacht zum Tor
                    a = pulse(ta, 150.6, 156.0, 0.6, 0.8); kopf = self.fz_u[-1] - 250.0 * (1 - ease(ramp(ta, 150.6, 155.0))); s = kopf - np.arange(80) * 4.0; s = s[s > 0]
                    x = np.interp(s, self.fz_u, self.fz[:, 0]); y = np.interp(s, self.fz_u, self.fz[:, 1]); z = S.G.h(x, y); st = (np.arange(len(s)) % 8 == 0)
                    self.p_fz.draw(np.stack([x, y, z + np.where(st, 9.0, 1.5)], 1), np.where(st, 4.2, 1.8), np.where(st[:, None], np.array([[1.0, 0.20, 0.14]]), np.array([[0.75, 0.16, 0.12]])), emis=a)
                    self.fz_kopf = (float(x[0]), float(y[0]), float(z[0]) + 9.0)
                a = ramp(ta, 155.0, 156.4)
                if a > 0:                                                                              # Protest: 157,7 einzelne werden rot (Soldaten in Zivil)
                    rot = self.pr_rot & (ta >= self.pr_t); col = np.array([[1.0, 0.20, 0.14]])
                    gr = np.where(rot, 1.3 + 1.3 * np.clip(1 - (ta - self.pr_t) / 0.8, 0, 1), 0.0); self.p_pr.draw(self.pr[rot], gr[rot], col, emis=0.6 * a) if rot.any() else None
            hell(dk); Wt.schluss(cam, tw, staerke=0.42 * (1 - pulse(ta, 85.6, 92.6, 1.0, 1.6)))

        o = Overlay(cam); kp = Wt.kp; LM, LR, LM2, LR2 = self.LM, self.LR, self.LM2, self.LR2
        if jb is not None:                                                                            # Jericho: ganzes Bild, weich ueber den Hof geblendet (kein Schnitt)
            im, jc = jb; im = im.convert("RGBA")
            if im.size != o.im.size: im = im.resize(o.im.size, Image.BILINEAR)
            a_ = aj * aj * (3 - 2 * aj); im.putalpha(int(round(255 * a_))); o.im.alpha_composite(im); o.used = True; c = self.fe; oc = o.cam; o.cam = jc
            KG.schild(o, (c[0], c[1], c[2] + 5.0), "BURNED ALIVE", a_ * ramp(ta, 96.6, 97.0), dx=150, dy=-170, size=32, fill=RED)
            o.cam = oc
        am = pulse(ta, 94.9, 98.35, 0.4, 0.55)                                                           # Karte: wohin die Fahrt geht (Linie waechst von Jerusalem nach Jericho)
        if am > 0:
            X, Y = 1378, 742; o.plate((X - 5, Y - 5, X + 475, Y + 275), 0.92 * am); mp = self.im_jer
            if am < 0.995: mp = mp.copy(); mp.putalpha(mp.getchannel("A").point(lambda v_: int(v_ * am)))
            lay = Image.new("RGBA", o.im.size, (0, 0, 0, 0)); lay.paste(mp, (int(X * drei.QS), int(Y * drei.QS))); o.im.alpha_composite(lay); o.used = True
            a_ = self.jer_px(*J); b_ = self.jer_px(35.444, 31.871); a_ = (X + a_[0], Y + a_[1]); b_ = (X + b_[0], Y + b_[1]); ul = ease(ramp(ta, 95.2, 96.7))
            KG.strich(o, [a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 - 6), b_], ul, RED, 4.0, am)
            o.dot(a_, 6, TEXT, am); o.text((a_[0] - 12, a_[1] + 10), "JERUSALEM", "Inter-Bold.otf", 19, TEXT, am, "r", 1.5)
            o.dot(b_, 7, RED, am * ramp(ta, 96.3, 96.7)); o.text((b_[0] + 12, b_[1] - 30), "JERICHO", "Inter-Bold.otf", 22, RED, am * ramp(ta, 95.4, 95.8), "l", 1.5); o.text((b_[0] + 12, b_[1] - 4), "≈ 25 km", "Inter-Medium.otf", 17, TEXT, am * ramp(ta, 95.4, 95.8), "l", 0.8)
        aj_ = 1 - aj
        # Zeitreise: die Jahreszahl laeuft gross am Himmel zurueck (AD 30 … 4 BC), im Takt der Sonnenlaeufe
        zr = pulse(ta, 85.7, 91.3, 0.5, 0.6)
        if zr > 0:
            j = 30 - int(round(33 * self.zlauf(ta))); txt = f"AD {j}" if j >= 1 else f"{1 - j} BC"
            o.text((480, 250), txt, "Inter-Bold.otf", 150, AMBER, zr, "m", 6.0)
        # Rueckblende: Jahr statt Wochenuhr
        if ta < 101.0: KG.tafel(o, "≈ 4 BC", "the same court, 33 years earlier", pulse(ta, 90.7, 101.0, 0.5, 0.3) * (1 - aj), gross=44)
        else: KG.tafel(o, "≈ 3,000 DEAD", None, pulse(ta, 101.0, 104.7, 0.3, 0.4), gross=44)
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 92.2, 94.4, 0.4, 0.4), dx=110, dy=-90, size=24, fill=AMBER, dot=True)
        N, _ = kante(NW, NO); KG.schild(o, (*N.P(170, -120), HOF + 3), "THE KING'S SOLDIERS", pulse(ta, 98.5, 101.0, 0.3, 0.4), dx=120, dy=-150, size=28, fill=RED, sub="Archelaus, son of Herod")
        self.landkarte(o, ta)
        def lupe(name, mitte, r, anker, col, titel, unter=None, seite="u"):
            if name in L: KG.lupe(o, L[name][1], mitte, r, anker, L[name][0], col, titel, unter, seite=seite)
        lupe("recht", LM, LR, cam.px((self.pj[0], self.pj[1], HOF + 1.5)), AMBER, "“JUSTICE!”")
        if "recht" in L:                                                                              # Sprechblasen ueber den Rufern: Feuer und Waage (klein, dicht am Kopf)
            a_, _, lc = L["recht"]; n_ = 0
            for (x, y, w, i) in self.ruf_p:
                if i not in (0, 2, 4, 6, 8): continue
                q = lpx(lc, LM, LR, (x, y, HOF + 1.95))
                if q is not None and q[1] > LM[1] - LR + 95: t0 = 92.3 + 0.28 * n_; blase.zeichne_px(o, (q[0], q[1]), "flamme" if n_ % 2 == 0 else "waage", a_ * pulse(ta, t0, t0 + 1.5, 0.2, 0.3), "l" if n_ % 2 else "r", 0.46)
                n_ += 1
        lupe("adler", LM, LR, cam.px(self.ad), AMBER, "THE GOLDEN EAGLE", "cut down from the temple gate")
        KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 17.149–167  ·  PLACE OF THE BURNING ASSUMED", pulse(ta, 94.2, 98.3, 0.3, 0.3), y=1040)
        lupe("sturm", LM, LR, cam.px((self.ps[0], self.ps[1], HOF + 1.5)), RED, None)
        lupe("marsch", (1480, 640), 205, getattr(self, "kopf_px", None), RED, None)
        lupe("sepph", (1480, 650), 215, getattr(self, "sep_px", None), RED, None)
        if "kreuz" in L:
            Lw = np.asarray(stadt.WEGE_LANG[self.KW], float)[:, :2]; q, _ = KG.auf_weg(Lw, self.KS); lupe("kreuz", (360, 420), LR2 + 15, cam.px((q[0], q[1], float(stadt.weg_h(S.G, np.array([q[0]]), np.array([q[1]]))[0]) + 2.0)), RED, None)
        KG.tafel(o, "2,000 CRUCIFIED", None, pulse(ta, 124.3, 132.4, 0.3, 0.6), gross=44)
        lupe("jos", LM2, LR2 + 25, None, AMBER, "FLAVIUS JOSEPHUS", "born AD 37  ·  writing in Rome")
        KG.quelle(o, "JOSEPHUS  ·  JEWISH WAR 2.75  ·  ANTIQUITIES 17.295", pulse(ta, 134.2, 138.9, 0.3, 0.4), y=1040)
        KG.schild(o, self.pal_m, "HEROD'S PALACE", pulse(ta, 146.3, 150.4, 0.3, 0.5), dx=-90, dy=-120, size=28, fill=RED, sub="seat of the Roman governor")
        m = self.gehweg[int(len(self.gehweg) * 0.42)]; KG.schild(o, tuple(m), "10 MIN ON FOOT", pulse(ta, 147.3, 150.4, 0.25, 0.5), dx=70, dy=110, size=28, fill=AMBER, dot=False)
        lupe("pil", (330, 590), 235, cam.px(self.pal_in), RED, "PONTIUS PILATE", "Roman prefect of Judaea, AD 26–36" if ta >= 144.6 else None)
        KG.tafel(o, "THE EMPEROR'S IMAGE", "≈ AD 26  ·  Josephus, Jewish War 2.169–174", pulse(ta, 151.2, 155.1, 0.3, 0.3), farbe=RED, gross=34)
        lupe("fz", (1630, 470), 200, cam.px(self.fz_kopf) if hasattr(self, "fz_kopf") else None, RED, "ROMAN STANDARDS")
        KG.tafel(o, "A PROTEST BEFORE PILATE", "Josephus, Jewish War 2.175–177", pulse(ta, 155.5, 164.1, 0.3, 0.3), gross=34)
        lupe("prot", (1630, 470), 215, cam.px(self.pr_m), RED if ta >= 157.9 else AMBER, "SOLDIERS IN PLAIN CLOTHES" if ta >= 157.9 else "THE CROWD BEFORE PILATE", None)
        ua = (1 - ramp(ta, 85.9, 86.5)) + ramp(ta, 133.6, 134.8) * (1 - ramp(ta, 150.4, 151.4))
        if ta < 104.6 or ta > 121.2: KG.uhr(o, 1, ua, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

if __name__ == "__main__": run(Szene())
