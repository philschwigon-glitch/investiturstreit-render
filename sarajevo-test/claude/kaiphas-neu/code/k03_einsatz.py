"""k03 – Was fuer Kaiphas auf dem Spiel steht (2:44,5–4:09,2). Drehbuch Nr. 9–10: die Rechnung (Rom kommt), drei Vorgaenger,
das Pulverfass, das Warten auf den Messias, drei Zutaten, ein Licht im Norden; Uebergabe an k04 unter der Landkarte.
python3 code/k03_einsatz.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
from PIL import Image
import stadt
from stadt import HOF, ELLE, NW, NO, kante
import innen, blase
import k_gemein as KG

A0, A1 = 164.5, 249.2          # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

# ---- Sprechblasen ohne Text: woran die Leute im Hof beim Wort "Messias" denken (eigene Zeichnungen, blase.EXTRA) ----
def _bg(cx, cy, r, a0, a1, n=14, sx=1.0, sy=1.0): return [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r * sx, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r * sy) for i in range(n + 1)]
def _krone(d, P, linie, s):
    pts = [(-0.95, 0.62), (-1.05, -0.55), (-0.52, 0.0), (0, -0.85), (0.52, 0.0), (1.05, -0.55), (0.95, 0.62)]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1]); linie([(-0.95, 0.30), (0.95, 0.30)])
    for x, y in ((-1.05, -0.55), (0, -0.85), (1.05, -0.55)): q = P(x, y); r = 0.13 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.ROT)
def _harfe(d, P, linie, s):                                                      # Leier Davids (Kinnor): der Koenig wie David
    d.polygon([P(-0.62, 0.45), P(0.62, 0.45), P(0.50, 0.92), P(-0.50, 0.92)], fill=blase.BERN)
    linie(_bg(-0.20, -0.20, 0.62, 100, 250, sx=0.9, sy=1.05)[::-1] + [(-0.62, 0.45)]); linie([(0.62, 0.45)] + _bg(0.20, -0.20, 0.62, 80, -70, sx=0.9, sy=1.05))
    linie([(-0.78, -0.72), (0.78, -0.72)]); linie([(-0.62, 0.45), (0.62, 0.45), (0.50, 0.92), (-0.50, 0.92), (-0.62, 0.45)])
    for x in (-0.36, -0.12, 0.12, 0.36): linie([(x, -0.72), (x * 0.8, 0.45)], w=max(1, int(s * 0.06)))
def _horn(d, P, linie, s):                                                       # Salbhorn, aus dem Oel tropft: "der Gesalbte"
    n = 12; au = []; inn = []
    for i in range(n + 1):
        u = i / n; w = math.radians(-20 + 135 * u); cx, cy = 0.30 + math.cos(w) * -0.75 + 0.1, -0.95 + math.sin(w) * 1.0; br = 0.04 + 0.34 * u
        au.append((cx - math.cos(w) * br * -1, cy - math.sin(w) * br)); inn.append((cx + math.cos(w) * br * -1, cy + math.sin(w) * br))
    d.polygon([P(*q) for q in au + inn[::-1]], fill=blase.BERN); linie(au + inn[::-1] + au[:1])
    for i, (x, y) in enumerate(((-0.30, 0.42), (-0.52, 0.72), (-0.18, 0.86))):
        q = P(x, y); r = (0.13 - 0.02 * i) * s; d.polygon([(q[0], q[1] - 2.0 * r), (q[0] + r, q[1]), (q[0] - r, q[1])], fill=blase.BERN); d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.BERN)
def _kette(d, P, linie, s):                                                      # gesprengte Kette: Freiheit
    w = max(2, int(s * 0.17))
    for cx, a0, a1 in ((-0.98, 40, 320), (0.98, 220, 500)): linie(_bg(cx, 0.1, 0.36, a0, a1, 16, sx=1.25, sy=0.9), w=w)
    for cx in (-1.0, 1.0): pass
    linie(_bg(-0.42, 0.1, 0.30, 80, 280, 12, sx=1.2, sy=0.9), w=w); linie(_bg(0.42, 0.1, 0.30, -100, 100, 12, sx=1.2, sy=0.9), w=w)
    for q in ([(0, -0.35), (0, -0.85)], [(-0.22, -0.40), (-0.42, -0.82)], [(0.22, -0.40), (0.42, -0.82)]): linie(q, blase.ROT, max(2, int(s * 0.12)))
def _meer(d, P, linie, s):                                                       # der Weg durchs Meer: "wie damals in Aegypten"
    BL = (52, 96, 150); d.polygon([P(-0.28, 0.9), P(0.28, 0.9), P(0.10, -0.55), P(-0.10, -0.55)], fill=blase.BERN)
    for sg in (-1, 1):
        for k in range(3):
            x0 = sg * (0.30 + 0.30 * k); linie([(x0 + sg * 0.02, 0.9)] + [(x0 * (0.45 + 0.55 * (1 - u)) + sg * (0.10 + 0.22 * math.sin(u * 3.2)) * u, 0.9 - 1.75 * u * (1 - 0.12 * k)) for u in (0.3, 0.6, 0.85, 1.0)] + [(sg * (0.16 + 0.34 * k) - sg * 0.22, -0.95 + 0.28 * k)], BL, max(2, int(s * 0.13)))
    for i, y in enumerate((0.62, 0.25, -0.10)): q = P(0.07 * (-1) ** i, y); r = (0.075 - 0.012 * i) * s; d.ellipse((q[0] - r, q[1] - 1.5 * r, q[0] + r, q[1] + 1.5 * r), fill=blase.TINTE)
def _stern(d, P, linie, s):                                                      # der Stern, der aufgeht (4. Mose 24,17) ueber den Huegeln
    pts = [(0.15 + math.cos(math.radians(a)) * r, -0.32 + math.sin(math.radians(a)) * r) for a, r in ((22.5 * i - 90, 0.72 if i % 4 == 0 else (0.46 if i % 2 == 0 else 0.20)) for i in range(16))]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1], w=max(1, int(s * 0.08)))
    linie([(-1.2, 0.92)] + _bg(-0.5, 1.25, 0.75, 205, 335, 10) + _bg(0.65, 1.3, 0.62, 215, 330, 8) + [(1.25, 0.95)])
def _helm(d, P, linie, s):                                                       # der roemische Helm, durchgestrichen
    kup = _bg(0, 0.05, 0.62, 180, 360, 14); d.polygon([P(*q) for q in kup + [(0.62, 0.30), (-0.62, 0.30)]], fill=(150, 152, 160)); linie(kup); linie([(-0.85, 0.30), (0.72, 0.30)])
    d.polygon([P(0.28, 0.32), P(0.58, 0.32), P(0.48, 0.85), P(0.30, 0.70)], fill=(150, 152, 160), outline=blase.TINTE)
    d.polygon([P(*q) for q in _bg(0, 0.02, 0.92, 205, 335, 10) + _bg(0, 0.05, 0.64, 335, 205, 10)], fill=blase.ROT)
    linie([(-0.95, 0.85), (0.95, -0.95)], blase.ROT, max(3, int(s * 0.20)))
def _palme(d, P, linie, s):                                                      # Palmzweig: Siegeszeichen (so auf juedischen Muenzen)
    st = [(-0.75 + 1.5 * u, 0.85 - 1.55 * u - 0.35 * math.sin(u * math.pi)) for u in [i / 10 for i in range(11)]]; linie(st, blase.GRUEN, max(2, int(s * 0.14)))
    for i in range(2, 11):
        x, y = st[i]; L = 0.62 * (1 - 0.045 * i) * (0.6 + 0.4 * min(1, i / 4))
        for a in (150, 255): linie([(x, y), (x + math.cos(math.radians(a - 4 * i)) * L, y + math.sin(math.radians(a - 4 * i)) * L)], blase.GRUEN, max(2, int(s * 0.10)))
def _stab(d, P, linie, s):                                                       # Hirtenstab und Krone: der Hirtenjunge, der Koenig wurde
    linie([(-0.55, 0.95), (-0.55, -0.45)] + _bg(-0.22, -0.45, 0.33, 180, 395, 12), w=max(3, int(s * 0.20)))
    pts = [(0.18, 0.50), (0.12, -0.20), (0.40, 0.10), (0.62, -0.38), (0.84, 0.10), (1.12, -0.20), (1.06, 0.50)]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1], w=max(2, int(s * 0.12)))
def _kfrage(d, P, linie, s):                                                     # leerer Thron mit Fragezeichen: Ist es dieses Jahr?
    d.polygon([P(-1.0, -0.85), P(-0.35, -0.85), P(-0.35, 0.15), P(0.05, 0.15), P(0.05, 0.9), P(-1.0, 0.9)], fill=blase.BERN)
    linie([(-1.0, 0.9), (-1.0, -0.85), (-0.35, -0.85), (-0.35, 0.15), (0.05, 0.15), (0.05, 0.9)]); linie([(-1.12, 0.9), (0.2, 0.9)])
    w = max(2, int(s * 0.2)); c = P(0.72, -0.42); r = 0.36 * s; d.arc((c[0] - r, c[1] - r, c[0] + r, c[1] + r), 180, 90, fill=blase.TINTE, width=w); linie([(0.72, -0.06), (0.72, 0.22)], w=w)
    q = P(0.72, 0.62); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=blase.TINTE)
blase.EXTRA.update(krone=_krone, harfe=_harfe, horn=_horn, kette=_kette, meer=_meer, stern=_stern, helm=_helm, palme=_palme, stab=_stab, thron=_kfrage)
# (Zeit von, bis, Symbol, Seite, Wunschort im Bild) – aufs Wort: waiting for someone … promised · the Messiah · set his people free · Egypt · is this the year
BLASEN = [(203.0, 206.6, "stern", "l", (700, 560)), (205.6, 209.6, "thron", "r", (1250, 640)), (208.6, 212.4, "stab", "l", (520, 700)),
          (211.6, 215.4, "krone", "r", (1100, 540)), (213.2, 217.0, "horn", "l", (760, 720)), (215.6, 219.0, "harfe", "r", (1380, 700)),
          (217.6, 221.0, "kette", "l", (640, 580)), (219.6, 223.2, "meer", "r", (1180, 680)), (222.0, 225.6, "palme", "l", (480, 640)),
          (224.2, 228.4, "thron", "r", (1000, 560)), (226.0, 229.6, "frage", "l", (760, 700)), (229.4, 233.0, "helm", "r", (1240, 600)), (231.0, 234.2, "kette", "l", (640, 690))]

class Zuhause:
    """Kaiphas zu Hause (Lupe unten links bei "the first reports came from Galilee"): Zimmer mit Tisch, Schriftrolle, Oellampe; ein Bote tritt ein
    und berichtet, Kaiphas sitzt und dreht den Kopf zu ihm. Eigenes kleines Modell hoch ueber der Stadt (z = 3000), eigenes Licht.
    z = Zuhause(W); im = z.bild(ta)  (VOR W.bild aufrufen);  Zuhause.zeige(o, im, alpha)  – k04 kann das weiterfuehren (ta laeuft dort weiter).
    Annahme: Einrichtung frei gestaltet (Steinhaus der Oberstadt, Mosaikboden angedeutet); kein Fund belegt dieses Zimmer."""
    T0 = 247.5; O = (0.0, 0.0, 3000.0); MITTE = (300, 800); RAD = 205
    def __init__(self, W):
        from drei import Geo
        self.W = W; R = self.R = W.R; g = innen.room(5.6, 4.6, 3.0, wall=(0.80, 0.75, 0.64), floor=(0.52, 0.47, 0.40), open_=("s", "e"), pattern=None, door=("n", 4.5))
        innen.put(g, innen.table(1.5, 0.8, 0.62, col=(0.36, 0.25, 0.15)), 1.9, 2.5, 0, 0); innen.put(g, innen.paper(0.24, 0.46, (0.90, 0.84, 0.66)), 1.9, 2.5, 0.63, 0.3)
        for dy in (-0.26, 0.26): innen.capsule(g, (1.9 - 0.1, 2.5 + dy, 0.65), (1.9 + 0.1, 2.5 + dy + 0.03, 0.65), 0.03, 0.03, (0.80, 0.72, 0.52))                     # Rollenstaebe
        innen.put(g, innen.rug(2.6, 1.8, (0.48, 0.20, 0.17)), 2.1, 2.4, 0.0, 0)
        st = (0.55, 3.9); innen.capsule(g, (*st, 0), (*st, 1.15), 0.05, 0.03, (0.45, 0.33, 0.16)); innen.capsule(g, (*st, 1.15), (*st, 1.21), 0.11, 0.13, (0.55, 0.40, 0.18))      # Lampenstaender
        innen.capsule(g, (*st, 1.24), (*st, 1.36), 0.035, 0.005, (1.0, 0.78, 0.40), emi=3.0); self.lampe = (st[0] + 0.3, st[1] - 0.3, 1.5)
        innen.capsule(g, (2.3, 2.3, 0.63), (2.3, 2.3, 0.70), 0.06, 0.07, (0.50, 0.36, 0.18)); innen.capsule(g, (2.3, 2.3, 0.71), (2.3, 2.3, 0.78), 0.02, 0.004, (1.0, 0.78, 0.40), emi=3.0)   # Lampe auf dem Tisch
        innen.put(g, innen.chair((0.36, 0.25, 0.15)), 1.05, 2.5, 0, 0)
        self.m_raum = R.mesh(g); self._k = {}
        self.bote = KG.Geher(W, lambda ph: KG.gewandfigur(1.70, (0.58, 0.47, 0.34), kopf=(0.72, 0.64, 0.50), guertel=(0.30, 0.22, 0.15), walk=ph), n=10,
                             steh=KG.gewandfigur(1.70, (0.58, 0.47, 0.34), kopf=(0.72, 0.64, 0.50), guertel=(0.30, 0.22, 0.15), arms=((0.9, 1.1), (0.25, 0.5)), nod=0.12))
        self.weg = np.array([(4.5, 5.3), (4.5, 4.0), (3.9, 3.0), (3.25, 2.62)])
    def _kaiphas(self, turn):
        k = round(turn / 0.15)
        if k not in self._k: self._k[k] = self.R.mesh(KG.kaiphas_figur(nod=0.05, turn=k * 0.15, sitz=0.46))
        return self._k[k]
    def bild(self, ta):
        R = self.R; O = self.O; u = ta - self.T0; env, li = dict(R.env), list(R.lights)
        R.env = dict(sunDir=(0.45, -0.55, 0.70), sunCol=(0.95, 0.80, 0.60), skyCol=(0.30, 0.27, 0.25), gndCol=(0.16, 0.13, 0.11), fogCol=(0.030, 0.034, 0.050), zenith=(0.030, 0.034, 0.050), stars=0.0)
        cam = drei.Cam((O[0] + 2.35, O[1] + 2.75, O[2] + 0.95), 7.6, 322, 16, 30); R.begin(cam, fog=0.0)
        R.draw(self.m_raum, M=innen.tr(*O))
        s = 1.25 * max(0.0, u - 0.2); q, w = KG.auf_weg(self.weg, s); L = 1.3 + 1.25 + 0.75; da = s >= L - 0.02                    # Bote: tritt ein, bleibt vor dem Tisch stehen
        if da: w = math.atan2(2.5 - q[1], 1.2 - q[0])
        self.bote.draw(O[0] + q[0], O[1] + q[1], O[2], w, s, stehend=da)
        tn = -0.75 * ease(ramp(u, 0.5, 1.5)) * (1 - 0.6 * ease(ramp(s, L - 1.2, L)))                                               # Kopf erst zur Tuer, dann zum Boten vor dem Tisch
        R.draw(self._kaiphas(tn), M=innen.place(O[0] + 1.05, O[1] + 2.5, O[2], 0.0))
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0); R.env, R.lights = env, li; h, w_ = a.shape[:2]; x0 = (w_ - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())
    @classmethod
    def zeige(cls, o, im, alpha):
        KG.lupe(o, im, cls.MITTE, cls.RAD, None, alpha, AMBER, "CAIAPHAS", "at home · news from the north", seite="r")

class Szene:
    name = "k03"; DUR = A1 - A0; out = "k03_einsatz.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; T = Wt.T; self.kp = kp = Wt.kp
        N, Ln = kante(NW, NO); self.N = N; FE = HOF + 10.0; HA = FE + 40 * ELLE
        ek = [(-6, 0.5), (114, 0.5), (114, 45), (-6, 45)]
        self.l_ant = R.lines([np.array([[*N.P(x, y), z] for x, y in ek + ek[:1]]) for z in (HA + 0.4, HOF + 0.5)] + [np.array([[*N.P(x, y), HOF + 0.5], [*N.P(x, y), HA + 0.4]]) for x, y in ek])
        self.ant = (*N.P(54, 22), HA + 6)
        # "Rome comes": rote Marken stroemen aus der Antonia (Treppen an der Nordhalle) in den Hof
        r = np.random.default_rng(5); n = 520; self.nr = n; k = r.choice(len(S.volk), n, replace=False); self.ziel = S.volk[k]
        sx = r.uniform(15, 95, n); self.start = np.stack(N.P(sx, np.full(n, -19.0)), 1)
        d = np.linalg.norm(self.ziel - self.start, axis=1); self.verz = 0.2 + 3.2 * (d / d.max()) + r.uniform(0, 0.5, n)
        self.rote = KG.Punkte(Wt, n)
        # "they take the temple": innerer Bezirk und Heiligtum rot umrissen
        iz = [(-36, -55), (172, -55), (172, 55), (-36, 55)]
        self.l_tmp = R.lines([np.array([[*T.P(x, y), HOF + 1.2] for x, y in iz + iz[:1]])])
        d_ = S.sold[:, :2] - np.array(T.P(215, -125)); self.sold_o = S.sold[int(np.argmin(np.hypot(d_[:, 0], d_[:, 1])))]     # ein Soldat auf der Osthalle (Schild OCCUPATION)
        self.menge = (*T.P(150, -120), HOF + 3)
        self.blau = KG.Punkte(Wt, 1); self.nord = (-60.0, 2500.0, float(S.G.h(-60, 2500)) + 20); self.l_blau = R.lines([np.array([[-60.0, 2500.0, self.nord[2] + h] for h in (0, 120, 240, 360)])])
        B = 30 * ELLE; HS = 25 * ELLE; rg = []                                               # roter Ring: Dachkanten der Hallen (wie k01)
        for a_, b_ in [(NO, NW), (NW, stadt.SW), (stadt.SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        self.heim = Zuhause(Wt); self._med = None
        self.bl = []; rr = np.random.default_rng(11); V = S.volk[rr.choice(len(S.volk), min(len(S.volk), 3500), replace=False)]; besetzt = []
        for (b0, b1, sym, seite, ziel) in BLASEN:                                             # je Blase ein Mensch, der zur Bildmitte der Fahrt passt
            cm = self.kamera((b0 + b1) / 2); c0, c1 = self.kamera(b0), self.kamera(b1); best = None
            dd = np.linalg.norm(np.c_[V, np.full(len(V), HOF + 1.8)] - cm.eye, axis=1)
            for i in np.where((dd > 55) & (dd < 150))[0]:
                p3 = (V[i, 0], V[i, 1], HOF + 1.95); q = cm.px(p3)
                if q is None or i in besetzt: continue
                e = math.hypot(q[0] - ziel[0], q[1] - ziel[1])
                if best is None or e < best[0]:
                    qa, qb = c0.px(p3), c1.px(p3)
                    if qa is None or qb is None or not all(60 < z_[0] < 1860 and 230 < z_[1] < 1040 for z_ in (qa, qb)): continue
                    best = (e, i, p3)
            if best: besetzt.append(best[1]); self.bl.append((b0, b1, best[2], sym, seite))
        Rs, Ls = kante(stadt.SW, stadt.SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)])); self.l_ring = R.lines(rg)

    def medaillons(self):
        """Die drei Vorgaenger als Figuren (Priesterweiss, verschieden alt), einmal gerendert: runde Bildchen fuer die Zeitleiste."""
        if self._med is None:
            R = self.R; env = dict(R.env); self._med = []; O = (40.0, 0.0, 3000.0)
            wand = innen.room(3.0, 2.0, 3.0, wall=(0.55, 0.52, 0.47), floor=(0.40, 0.37, 0.33), open_=("s", "e", "w"), pattern=None); mw = R.mesh(wand)
            for (h, bart, haut, turn) in ((1.70, (0.62, 0.60, 0.58), None, 0.25), (1.78, (0.20, 0.16, 0.13), None, -0.2), (1.66, (0.40, 0.30, 0.22), None, 0.1)):
                f = KG.gewandfigur(h, (0.93, 0.92, 0.86), kopf=(0.95, 0.94, 0.90), bart=bart, guertel=(0.30, 0.40, 0.58), turn=turn, arms=((0.05, 0.35), (0.05, 0.35))); m = R.mesh(f)
                R.env = dict(sunDir=(0.35, -0.75, 0.55), sunCol=(1.05, 0.95, 0.82), skyCol=(0.34, 0.33, 0.34), gndCol=(0.16, 0.14, 0.13), fogCol=(0.04, 0.05, 0.08), zenith=(0.04, 0.05, 0.08), stars=0.0)
                R.begin(drei.Cam((O[0] + 1.5, O[1] + 1.2, O[2] + h * 0.84), 2.3, 8, 2, 24), fog=0.0); R.draw(mw, M=innen.tr(*O)); R.draw(m, M=innen.place(O[0] + 1.5, O[1] + 1.2, O[2], -math.pi / 2))
                a = R.end(None, bloom=0.2, thr=1.0, vig=0.0); hh, ww = a.shape[:2]; x0 = (ww - hh) // 2; self._med.append(Image.fromarray(a[:, x0:x0 + hh].copy()))
            R.env = env
        return self._med

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2); T = self.W.T
        def au(x, y, h): return (*T.P(x, y), HOF + h)
        return KG.fahrt([(164.5, (-682, -372, 46, 400, 322, 40, 36)), (166.6, (kz[0] - 190, kz[1] - 90, kz[2] + 10, 380, 331, 34, 36)), (169.2, (*kz, 250, 341, 31, 36)), (172.6, (40, 70, 46, 600, 350, 37, 36)), (181.6, (40, 76, 46, 620, 356, 38, 36)),
                         (190.6, (40, 10, 42, 640, 415, 50, 36)), (195.8, (40, 0, 42, 600, 432, 52, 36)), (198.8, (*T.P(60, -125), HOF, 270, 440, 30, 37)),
                         (201.5, KG.blick(au(-95, -125, 48), 443, 15, fov=38)), (214.0, KG.blick(au(-40, -125, 38), 444, 12, fov=38)), (228.5, KG.blick(au(25, -125, 38), 444, 12, fov=38)),
                         (237.6, KG.blick(au(45, -125, 42), 442, 13, fov=38)), (240.6, (60, -40, 50, 330, 404, 24, 36)), (243.6, (0, 500, 40, 1500, 364, 16, 34)), (249.2, (0, 560, 40, 1650, 360, 18, 34))], ta)

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp
        cam = self.kamera(ta)
        ww = pulse(ta, 170.6, 181.9, 0.8, 0.6)                                              # die Rechnung: "if a revolt breaks out … Rome comes"
        ruhe = ramp(ta, 239.1, 242.5)                                                        # "all that's missing …": es wird still
        dk = 1.0 - 0.45 * ww - 0.32 * ruhe - 0.3 * pulse(ta, 190.9, 196.4, 0.8, 0.8); tot = ramp(ta, 175.0, 176.4)
        li = max(pulse(ta, 169.3, 181.5, 0.8, 0.4) * (1 - tot), pulse(ta, 190.9, 239.6, 0.8, 1.5) * 0.9)
        vk = (1.0 - 0.6 * tot * ww) * (1.0 - 0.45 * ruhe)
        sold = max(ww, pulse(ta, 190.9, 196.6, 0.5, 0.8), pulse(ta, 232.6, 239.0, 0.3, 0.8))
        aL = max(pulse(ta, 166.6, 170.4, 0.5, 0.5), pulse(ta, 177.9, 181.6, 0.4, 0.4)); L1 = None
        aT = pulse(ta, 182.0, 190.6, 0.35, 0.5); aK = aT * ramp(ta, 185.5, 185.9); aH = ramp(ta, 247.6, 248.2); LH = None
        if aL > 0 or aK > 0: L1 = Wt.kaiphas_lupe(t, seite=128, el=8, dist=7.6)
        if aT > 0: self.medaillons()
        if aH > 0: LH = self.heim.bild(ta)
        hell = Wt.bild(cam, t, dk=dk, vk=vk, sold=sold, lichter=li)
        if ww > 0 and ta >= 171.3:                                                           # rote Marken aus der Antonia
            u = np.clip((ta - 171.4 - self.verz) / 2.6, 0, 1); u = u * u * (3 - 2 * u); P = self.start + (self.ziel - self.start) * u[:, None]
            hell(1.0); self.rote.draw(np.concatenate([P, np.full((self.nr, 1), HOF + 0.3)], 1), 2.6 * (u > 0) * ww, (1.0, 0.22, 0.17), emis=ww)
            R.line(self.l_ant, ROT, 2.8, ww * ramp(ta, 171.2, 171.6), emis=2.4, depth="vorn", vor=0.01)
            R.line(self.l_tmp, ROT, 4.0, ww, emis=2.6, to=ramp(ta, 176.5, 177.3), depth="vorn", vor=0.01)
        a = max(pulse(ta, 166.0, 170.4, 0.4, 0.6), pulse(ta, 185.5, 190.4, 0.4, 0.4), pulse(ta, 199.0, 202.5, 0.5, 0.8)); R.line(Wt.l_kp, BERN, 2.8, a, emis=2.2, depth="vorn", vor=0.02)
        a = pulse(ta, 177.9, 181.6, 0.3, 0.5); R.line(Wt.l_kp, ROT, 3.2, a, emis=2.4, depth="vorn", vor=0.02)
        a = ramp(ta, 243.9, 244.5)
        if a > 0:
            hell(1.0); self.blau.draw([self.nord], 30.0 * a * (1 + 0.12 * math.sin(ta * 5)), KG.BLAU, emis=2.0)
            R.line(self.l_blau, KG.BLAU, 3.0, 0.8 * a, emis=3.0, depth="vorn", vor=0.3)
        R.line(self.l_ring, ROT, 3.0, 0.9 * pulse(ta, 191.2, 196.6, 0.6, 0.8), emis=2.4, depth="vorn", vor=0.01)
        hell(dk); Wt.schluss(cam, t)

        o = Overlay(cam); kk = (kp[0], kp[1], kp[2] + 2.0)
        if L1 is not None and aL > 0:
            weg = ramp(ta, 180.2, 180.6); m = (1480, 600)
            KG.lupe(o, L1, m, 185, o.cam.px(kk), aL, RED if ta > 177 else AMBER, "CAIAPHAS", "high priest", seite="u")
            if weg > 0:
                for s_ in (1, -1): KG.strich(o, [(m[0] - 131, m[1] - 131 * s_), (m[0] + 131, m[1] + 131 * s_)], weg, RED, 7.0, aL)
        KG.schild(o, self.ant, "ANTONIA FORTRESS", ww * pulse(ta, 171.4, 176.3, 0.3, 0.4), dx=-90, dy=-70, size=28, fill=RED, sub="Roman garrison")
        # drei Vorgaenger: Zeitleiste AD 15–36 (Josephus, Ant. 18.33–35: der Praefekt Valerius Gratus setzt in drei Jahren drei Hohepriester ab)
        a = aT
        if a > 0:
            x0, x1, y0 = 260, 1660, 536; yk = y0 + 70 + 3 * 76 + 44; ya = yk + 84
            o.plate((x0 - 60, y0 - 46, x1 + 60, ya + 96), 0.94 * a); X = lambda j: x0 + 40 + (j - 15) * (x1 - x0 - 80) / 21.0
            o.text((x0 - 30, y0 - 22), "HIGH PRIESTS IN JERUSALEM", "Inter-Bold.otf", 30, TEXT, a, "l", 2.5, shadow=False)
            o.text((x0 + 500, y0 - 19), "appointed and removed by the Roman governor", "Inter-Bold.otf", 23, RED, a, "l", 0.8, shadow=False)
            o.line([(X(15), ya), (X(36), ya)], TEXT_DIM, 1.5, a * 0.8)
            for j in (15, 18, 20, 25, 30, 36):
                o.line([(X(j), ya - 5), (X(j), ya + 5)], TEXT_DIM, 1.5, a * 0.8); o.text((X(j), ya + 10), f"AD {j}", "Inter-Medium.otf", 21, TEXT_DIM, a, "m", 1.0, shadow=False)
            for i, (nm, j0, t0) in enumerate((("ISHMAEL", 15, 182.5), ("ELEAZAR", 16, 183.2), ("SIMON", 17, 183.9))):
                b = a * ramp(ta, t0, t0 + 0.3); yy = y0 + 70 + i * 76; mx = X(j0 + 1) + 54; ab = ramp(ta, t0 + 0.75, t0 + 1.0)
                o.line([(X(j0) + 3, yy), (X(j0 + 1) - 3, yy)], TEXT, 20, b * 0.9); o.line([(X(j0 + 1) - 3, yy - 16), (X(j0 + 1) - 3, yy + 16)], RED, 5, b)
                KG.lupe(o, self._med[i], (mx, yy), 35, None, b, RED if ab > 0.5 else TEXT_DIM)                                   # die Person; rot durchgestrichen = abgesetzt
                KG.strich(o, [(mx - 25, yy + 25), (mx + 25, yy - 25)], ab, RED, 5.0, b)
                o.text((mx + 52, yy - 17), nm, "Inter-Bold.otf", 25, TEXT, b, "l", 1.5, shadow=False); o.text((mx + 66 + 20 * len(nm), yy - 15), "≈ 1 year · removed", "Inter-Medium.otf", 22, TEXT_DIM, b, "l", 0.5, shadow=False)
            g_ = ease(ramp(ta, 185.6, 187.4)); b = aK; yy = yk; mk = (X(36) - 60, yk - 150)
            if b > 0:
                o.line([(X(18) + 3, yy), (X(18) + 3 + (X(36) - X(18) - 6) * max(g_, 0.02), yy)], AMBER, 24, b)
                o.line([(mk[0], mk[1] + 80), (mk[0], yy - 12)], AMBER, 2.5, b); KG.lupe(o, L1, mk, 80, o.cam.px(kk), b, AMBER)                                                                   # derselbe Kaiphas, der unten im Hof steht (Linie dorthin)
                o.text((X(18) + 8, yy + 22), "CAIAPHAS", "Inter-Bold.otf", 30, AMBER, b, "l", 2.0, shadow=False)
                o.text((X(36), yy + 24), "AD 18 – 36  ·  18 YEARS", "Inter-Bold.otf", 26, AMBER, b * ramp(g_, 0.9, 1.0), "r", 1.0, shadow=False)
                c = a * ramp(ta, 187.5, 187.9); o.line([(X(30), yy - 24), (X(30), ya)], TEXT, 2.0, c); o.text((X(30), yy - 54), "NOW · AD 30", "Inter-Bold.otf", 22, TEXT, c, "m", 1.5, shadow=False)
            o.text((x0 - 30, ya + 56), "JOSEPHUS  ·  ANTIQUITIES 18.33–35  ·  YEARS APPROXIMATE  ·  FIGURES: NO PORTRAITS SURVIVE", "Inter-Medium.otf", 18, TEXT_DIM, a * 0.85, "l", 2.0, shadow=False)
        blase.wechsel(o, cam, ta, self.bl, gross=1.5)
        KG.tafel(o, "MESSIAH", "Hebrew mashiach – “the anointed one”", pulse(ta, 214.9, 221.6, 0.35, 0.6))
        # drei Zutaten, aufs Wort
        KG.schild(o, (self.sold_o[0], self.sold_o[1], self.sold_o[2] + 2), "OCCUPATION", pulse(ta, 232.7, 239.2, 0.25, 0.6), dx=-150, dy=-120, size=32, fill=RED)
        a = pulse(ta, 234.5, 239.2, 0.25, 0.6); xm = KG.UX0 + 5 * KG.UDX
        if a > 0: o.plate((xm - 330, 196, xm + 44, 252), 0.9 * a); o.text((xm - 310, 208), "FESTIVAL OF FREEDOM", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5, shadow=False); o.line([(xm, 196), (xm, 172)], AMBER, 2.0, a)
        KG.schild(o, self.menge, "HOPE OF A KING", pulse(ta, 236.7, 239.2, 0.25, 0.6), dx=-170, dy=120, size=32, fill=AMBER)
        # Uebergabe an k04: Landkarte, nur Jerusalem
        ka = ramp(ta, 248.5, 249.1)
        if ka > 0:
            im, px = Wt.karte.bild(35.25, 32.25, 4.4); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            q = px(35.23, 31.78); o.dot(q, 6, AMBER, ka); o.text((q[0] + 14, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
        rot = max(pulse(ta, 222.6, 226.5, 0.3, 0.8), pulse(ta, 234.5, 236.5, 0.2, 0.6))                    # "every year at Passover" · "a festival of liberation"
        KG.uhr(o, 1, 1.0 - ka, marke=(5, "PASSOVER", 1.0), rot=rot)
        if LH is not None: Zuhause.zeige(o, LH, aH)                                          # "the first reports came from Galilee": Kaiphas zu Hause (k04 fuehrt das fort)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

if __name__ == "__main__": run(Szene())
