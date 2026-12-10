"""k08 – Mittwoch: der Rat im Haus des Hohepriesters, Judas (9:50,5–11:08,0). Drehbuch Nr. 22–23:
Zeitraffer zweier Tage (morgens kommt er ueber den Huegel, abends verschwindet er), das Haus des Hohepriesters von innen
(Mk 14,2 · Joh 11,50 · die Rechnung mit den 2.000 Kreuzen), die Tuer geht auf: Judas, 30 Silberstuecke (Mt 26,15),
Schluss: die Nacht oestlich der Stadt – wo ist er nachts?
python3 code/k08_mittwoch.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
from PIL import Image
import stadt
from stadt import HOF
import k_gemein as KG
import innen, blase

A0, A1 = 590.5, 668.0       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
T_IN, T_OUT = 607.3, 660.9  # Mitte der Ueberblendungen Modell -> Innenraum -> Modell
BERN = (1.0, 0.72, 0.27)
IN_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.33, 0.44), skyCol=(0.21, 0.20, 0.22), gndCol=(0.07, 0.06, 0.05), fogCol=(0.020, 0.028, 0.055), zenith=(0.010, 0.018, 0.045), stars=1.0)
CR_ENV = dict(sunDir=(-0.75, 0.2, 0.30), sunCol=(1.10, 0.55, 0.30), skyCol=(0.30, 0.22, 0.24), gndCol=(0.10, 0.07, 0.06), fogCol=(0.50, 0.30, 0.24), zenith=(0.16, 0.14, 0.24), stars=0.0)
STEIN = (0.66, 0.62, 0.54); BODEN = (0.52, 0.48, 0.42); SILBER = (0.80, 0.82, 0.86)
RW, RD, RH = 9.0, 6.5, 3.3; TY0, TY1 = 2.55, 3.85           # Raum; Tueroeffnung in der Ostwand
TISCH = (3.7, 3.0, 0.58)                                      # Tischmitte, Plattenhoehe


# ---------------------------------------------------------------- eigene Zeichen fuer die Sprechblasen
def _s_tempel(d, P, linie, s):
    d.rectangle((*P(-0.80, -0.30), *P(0.80, 0.62)), fill=blase.BERN); d.polygon([P(-0.98, -0.30), P(0, -0.86), P(0.98, -0.30)], fill=blase.BERN)
    for x in (-0.52, -0.17, 0.17, 0.52): linie([(x, -0.20), (x, 0.60)], w=max(2, int(s * 0.10)))
    linie([(-1.0, 0.66), (1.0, 0.66)]); linie([(-0.98, -0.30), (0, -0.86), (0.98, -0.30), (-0.98, -0.30)])
def _kreuz_rot(d, P, linie, s): linie([(-1.05, -0.86), (1.05, 0.86)], blase.ROT, int(s * 0.26)); linie([(-1.05, 0.86), (1.05, -0.86)], blase.ROT, int(s * 0.26))
def _s_tempel_nein(d, P, linie, s): _s_tempel(d, P, linie, s); _kreuz_rot(d, P, linie, s)
def _s_fest_nein(d, P, linie, s):                             # die Woche der Uhr: sieben Punkte, das Fest (FRI) gross – durchgestrichen
    linie([(-1.25, 0.20), (1.25, 0.20)], w=max(2, int(s * 0.07)))
    for i in range(7):
        x = -1.2 + 0.4 * i; r = 0.30 if i == 5 else 0.09; q = P(x, 0.20); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.BERN if i == 5 else blase.TINTE)
    q = P(0.80, -0.55); r = 0.26; d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.TINTE); q = P(0.92, -0.62); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.GRUND)   # Mond
    linie([(0.25, -0.50), (1.35, 0.90)], blase.ROT, int(s * 0.24)); linie([(0.25, 0.90), (1.35, -0.50)], blase.ROT, int(s * 0.24))
def _s_aufruhr(d, P, linie, s):                               # erhobene Faeuste, Flammen dahinter
    d.polygon([P(-1.1, 0.85), P(-0.85, -0.15), P(-0.5, 0.35), P(-0.15, -0.75), P(0.25, 0.25), P(0.6, -0.45), P(0.85, 0.3), P(1.1, -0.1), P(1.15, 0.85)], fill=blase.ROT)
    for x, y in ((-0.62, 0.10), (0.0, -0.22), (0.62, 0.14)):
        linie([(x, 0.90), (x, y + 0.25)], w=int(s * 0.22)); q = P(x, y); r = 0.21 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.TINTE)
def _s_muenze_frage(d, P, linie, s):
    for i, (x, y) in enumerate(((-0.78, 0.50), (-0.52, 0.18), (-0.82, -0.14))):
        q = P(x, y); r = 0.36 * s; d.ellipse((q[0] - r, q[1] - r * 0.62, q[0] + r, q[1] + r * 0.62), fill=(150, 156, 168), outline=blase.TINTE, width=max(2, int(s * 0.07)))
    w = int(s * 0.20); r = 0.42; cx, cy = P(0.55, 0)
    d.arc((cx - r * s, cy - 0.85 * s, cx + r * s, cy - 0.85 * s + 2 * r * s), 180, 90, fill=blase.TINTE, width=w); linie([(0.55, 0.02), (0.55, 0.30)], w=w)
    q = P(0.55, 0.72); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=blase.TINTE)
def _s_waage(d, P, linie, s):                                 # ein Mann gegen viele Kreuze: die Schale mit den Kreuzen sinkt
    linie([(0, -0.90), (0, 0.80)]); linie([(-0.45, 0.84), (0.45, 0.84)]); linie([(-1.05, -0.80), (1.05, -0.40)])
    linie([(-1.05, -0.80), (-1.40, -0.15)], w=max(2, int(s * 0.07))); linie([(-1.05, -0.80), (-0.70, -0.15)], w=max(2, int(s * 0.07))); linie([(-1.45, -0.15), (-0.65, -0.15)])
    linie([(1.05, -0.40), (0.62, 0.42)], w=max(2, int(s * 0.07))); linie([(1.05, -0.40), (1.48, 0.42)], w=max(2, int(s * 0.07))); linie([(0.55, 0.42), (1.55, 0.42)])
    q = P(-1.05, -0.52); r = 0.11 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=(60, 110, 200)); linie([(-1.05, -0.40), (-1.05, -0.18)], (60, 110, 200), int(s * 0.16))
    for x in (0.74, 1.05, 1.36):
        linie([(x, 0.02), (x, 0.40)], blase.ROT, int(s * 0.10)); linie([(x - 0.11, 0.13), (x + 0.11, 0.13)], blase.ROT, int(s * 0.10))
def _s_nacht_frage(d, P, linie, s):                           # Mond und Fragezeichen: wo ist er nachts?
    q = P(-0.62, -0.10); r = 0.50; d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.TINTE); q = P(-0.40, -0.24); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.GRUND)
    w = int(s * 0.22); r = 0.44; cx, cy = P(0.62, 0); B = (60, 110, 200)
    d.arc((cx - r * s, cy - 0.88 * s, cx + r * s, cy - 0.88 * s + 2 * r * s), 180, 90, fill=B, width=w); linie([(0.62, 0.0), (0.62, 0.30)], B, w)
    q = P(0.62, 0.74); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=B)
blase.EXTRA.update(k8_tempel_nein=_s_tempel_nein, k8_fest_nein=_s_fest_nein, k8_aufruhr=_s_aufruhr, k8_muenze=_s_muenze_frage, k8_waage=_s_waage, k8_nacht=_s_nacht_frage)


def zitat(o, zeilen, quelle, a, y=842, col=AMBER):
    """Zitat als Schrift (Quelle, nicht Nacherzaehlung): Platte unten Mitte, Quellenzeile darunter."""
    if a <= 0.004: return
    f = drei.font("Inter-Bold.otf", 36); w = max((sum(f.getlength(c) for c in z) + 1.5 * drei.QS * (len(z) - 1)) / drei.QS for z in zeilen) + 90; h = 52 * len(zeilen) + 74
    o.plate((960 - w / 2, y, 960 + w / 2, y + h), 0.88 * a)
    for i, z in enumerate(zeilen): o.text((960, y + 22 + 52 * i), z, "Inter-Bold.otf", 36, col, a, "m", 1.5, shadow=False)
    o.text((960, y + 30 + 52 * len(zeilen)), quelle, "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 1.5, shadow=False)


def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi


class Szene:
    name = "k08"; DUR = A1 - A0; out = "k08_mittwoch.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T
        self.J = J = np.array([Wt.jp[0], Wt.jp[1], HOF])
        # sein Weg: ueber den Oelberg herab – Kidron – Osttor – Suedhof (morgens herein, abends hinaus)
        L = [(a, b, float(G.h(a, b)) + 2.0) for a, b in stadt.WEGE[0][1:9]][::-1] + [(209.6, -6.5, HOF + 1), (*T.P(197, -12), HOF + 1), (*T.P(190, -78), HOF + 1), (J[0], J[1], HOF + 1)]
        self.ein, self.ein_u = KG.weg(L, 3.0); self.l_ein = R.lines(self.ein)
        self.p_bl = KG.Punkte(Wt, 13); r = np.random.default_rng(81); n = 700; rad = 5.0 + 30.0 * np.sqrt(r.random(n)); w = r.uniform(0, 6.283, n)
        self.ring = np.stack([J[0] + rad * np.cos(w), J[1] + rad * np.sin(w), np.full(n, HOF + 2.05)], 1); self.ring_ph = r.uniform(0, 6.283, n); self.p_li = KG.Punkte(Wt, n)
        self.oel = (560.0, 175.0, float(G.h(560, 175)) + 8)
        kx, ky = stadt.KAIPHAS; self.kh = (kx, ky, float(G.h(kx, ky)) + 11.0)
        self.frag = [(a, b, float(G.h(a, b)) + 10.0) for a, b in ((stadt.GETHSEMANE[0] + 40, stadt.GETHSEMANE[1]), (760.0, 90.0), (1250.0, -230.0))]
        self.l_such = [R.lines(KG.bogen(self.kh, f, 260 + 60 * i, 64)) for i, f in enumerate(self.frag)]
        self._raum(); self._kreuze()

    # ---------------------------------------------------------------- der Saal im Haus des Hohepriesters
    def _raum(self):
        R = self.R; g = Geo(); r = np.random.default_rng(8); t = 0.35
        nx, ny = 9, 7; Q, C = [], []                                                                     # Steinplatten
        for i in range(-4, nx + 4):
            for j in range(-6, ny):
                x0, x1, y0, y1 = i * RW / nx, (i + 1) * RW / nx, j * RD / ny, (j + 1) * RD / ny; e = 0.012
                if x0 < -0.01 or x1 > RW + 0.01: continue
                Q.append([(x0 + e, y0 + e, 0), (x1 - e, y0 + e, 0), (x1 - e, y1 - e, 0), (x0 + e, y1 - e, 0)]); C.append(np.array(BODEN) * (0.90 + 0.18 * r.random()))
        g.quads([[(0, -6 * RD / ny, -0.01), (RW, -6 * RD / ny, -0.01), (RW, RD, -0.01), (0, RD, -0.01)]], tuple(c * 0.6 for c in BODEN)); g.quads(Q, np.array(C, np.float32))
        def quader(x0, y0, x1, y1, z0, z1, col=STEIN): g.box((x0, y0, z0), (x1, y1, z1), col)
        quader(-t, RD, RW + t, RD + t, 0, RH); quader(-t, -5.6, 0, RD, 0, RH)                             # Nord- und Westwand
        quader(RW, TY1, RW + t, RD, 0, RH); quader(RW, -5.6, RW + t, TY0, 0, RH); quader(RW, TY0, RW + t, TY1, 2.25, RH)   # Ostwand mit Tueroeffnung
        for z in (0.82, 1.64, 2.46):                                                                      # Quaderfugen (eingelassen: dunkle Streifen knapp vor der Wand)
            g.box((0, RD - 0.006, z - 0.012), (RW, RD, z + 0.012), tuple(c * 0.72 for c in STEIN)); g.box((0, -5.6, z - 0.012), (0.006, RD, z + 0.012), tuple(c * 0.72 for c in STEIN))
            g.box((RW - 0.006, -5.6, z - 0.012), (RW, TY0, z + 0.012), tuple(c * 0.72 for c in STEIN)); g.box((RW - 0.006, TY1, z - 0.012), (RW, RD, z + 0.012), tuple(c * 0.72 for c in STEIN))
        for x in (TY0 - 0.14, TY1): g.box((RW - 0.05, x, 0), (RW + t, x + 0.14, 2.39), (0.40, 0.30, 0.20))   # Tuerrahmen
        g.box((RW - 0.05, TY0 - 0.14, 2.25), (RW + t, TY1 + 0.14, 2.39), (0.40, 0.30, 0.20))
        g.box((RW + t, TY0 - 2.5, 0), (RW + 3.2, TY1 + 2.5, 0.0), BODEN); g.box((RW + 3.2, TY0 - 2.5, 0), (RW + 3.3, TY1 + 2.5, RH), (0.10, 0.11, 0.15))   # dunkler Gang hinter der Tuer
        g.box((RW + t, TY0 - 2.6, 0), (RW + 3.3, TY0 - 2.5, RH), (0.10, 0.11, 0.15)); g.box((RW + t, TY1 + 2.5, 0), (RW + 3.3, TY1 + 2.6, RH), (0.10, 0.11, 0.15))
        bk = (0.60, 0.56, 0.49); pol = ((0.50, 0.20, 0.18), (0.36, 0.30, 0.46), (0.55, 0.42, 0.20))       # Steinbaenke mit Polstern an Nord- und Westwand
        g.box((0.9, RD - 0.62, 0), (8.3, RD, 0.40), bk); g.box((0, 0.9, 0), (0.62, RD - 0.62, 0.40), bk)
        for i in range(5): innen.rbox(g, (1.05 + i * 1.45, RD - 0.60, 0.40), (2.35 + i * 1.45, RD - 0.04, 0.46), pol[i % 3], 0.02)
        for i in range(3): innen.rbox(g, (0.04, 1.1 + i * 1.5, 0.40), (0.60, 2.4 + i * 1.5, 0.46), pol[(i + 1) % 3], 0.02)
        innen.add(g, innen.rug(4.4, 2.6, (0.46, 0.20, 0.16)), innen.tr(TISCH[0] + 0.3, TISCH[1], 0.004))
        innen.put(g, innen.table(1.7, 0.95, TISCH[2], innen.WOOD_D), TISCH[0], TISCH[1])
        self.lampen = [(0.55, 0.55, 1.42), (RW - 0.6, RD - 0.9, 1.42), (TISCH[0] - 0.62, TISCH[1] + 0.28, TISCH[2] + 0.16)]     # Oellampen: zwei auf Staendern, eine auf dem Tisch
        for (x, y, z) in self.lampen[:2]:
            innen.limb(g, (x, y, 0), (x, y, z - 0.10), 0.025, 0.018, (0.42, 0.34, 0.20), 10); sch = Geo(); sch.revolve([(0.02, z - 0.10), (0.11, z - 0.07), (0.12, z - 0.02), (0.05, z)], 14, (0.55, 0.44, 0.24)); innen.add(g, sch, innen.tr(x, y, 0))
            base = Geo(); base.revolve([(0.16, 0), (0.15, 0.03), (0.03, 0.06)], 14, (0.42, 0.34, 0.20)); innen.add(g, base, innen.tr(x, y, 0))
        x, y, z = self.lampen[2]; sch = Geo(); sch.revolve([(0.03, 0), (0.09, 0.02), (0.10, 0.06), (0.04, 0.09)], 14, (0.60, 0.42, 0.28)); innen.add(g, sch, innen.tr(x, y, TISCH[2]))
        for (x, y, z) in self.lampen: g.sphere((x, y, z + 0.05), 0.035, (1.0, 0.78, 0.40), 7.0, 8, 6)
        innen.add(g, innen.cloth(2.6, 1.6, (0.40, 0.20, 0.22), amp=0.0, stripes=None), innen.tr(4.6, RD - 0.02, 2.0) @ innen.rx(math.pi / 2)) if False else None
        g.box((3.2, RD - 0.03, 1.15), (6.0, RD, 2.75), (0.36, 0.20, 0.20)); g.box((3.32, RD - 0.04, 1.27), (5.88, RD, 2.63), (0.50, 0.30, 0.22))                                    # Wandbehang
        self.m_raum = R.mesh(g)
        g = Geo(); innen.rbox(g, (-0.03, 0.0, 0.02), (0.03, TY1 - TY0, 2.24), (0.36, 0.25, 0.15), 0.01)                                                                           # Tuerblatt, Angel bei y = TY1 (lokal y = 0 … Breite)
        for z in (0.5, 1.2, 1.9): g.box((-0.04, 0.05, z), (0.04, TY1 - TY0 - 0.05, z + 0.07), (0.26, 0.18, 0.11))
        self.m_tuer = R.mesh(g)
        # die Runde: 5 auf der Nordbank, 3 auf der Westbank (Oberpriester und Aelteste; Zahl frei gewaehlt)
        kp = self.kpos = (6.15, 4.15); self.tuer = (RW - 0.2, (TY0 + TY1) / 2); mant = ((0.62, 0.50, 0.30), (0.40, 0.36, 0.44), (0.52, 0.34, 0.26), (0.46, 0.48, 0.36), None, (0.34, 0.30, 0.28), (0.58, 0.54, 0.46), (0.44, 0.30, 0.38))
        sitz = [(1.7 + i * 1.45, RD - 0.34, -math.pi / 2) for i in range(5)] + [(0.34, 1.75 + i * 1.5, 0.0) for i in range(3)]
        self.koepfe = []; self.m_runde = []
        for zustand in range(3):                                                                         # 0 = hoert Kaiphas zu · 1 = halb · 2 = schaut zur Tuer
            g = Geo()
            for i, (x, y, a) in enumerate(sitz):
                w0 = wrap(math.atan2(kp[1] - y, kp[0] - x) - a); w1 = wrap(math.atan2(self.tuer[1] - y, self.tuer[0] - x) - a); tu = float(np.clip(w0 + (w1 - w0) * zustand / 2.0, -1.15, 1.15))
                alt = i in (1, 4, 6); f = KG.gewandfigur(1.66 + 0.03 * (i % 4), (0.93, 0.91, 0.85) if i % 2 == 0 else (0.86, 0.82, 0.72), kopf=(0.95, 0.94, 0.90) if i % 3 != 1 else (0.72, 0.62, 0.44),
                                                           bart=(0.78, 0.77, 0.74) if alt else (0.26, 0.22, 0.19), mantel=mant[i], sitz=0.46, turn=tu, nod=0.05 + 0.08 * (i % 2), lean=0.10 if zustand == 2 else 0.04)
                innen.put(g, f, x, y, 0.0, a)
                if zustand == 0: hd = np.asarray(f.head); self.koepfe.append(tuple((innen.place(x, y, 0.0, a) @ np.array([hd[0], hd[1], hd[2] + f.hr + 0.10, 1.0]))[:3]))
            self.m_runde.append(R.mesh(g))
        # Kaiphas steht (Rede mit erhobener Hand / hoert / dreht sich zur Tuer) – gezeichnet mit eigener Matrix
        self.m_k = [R.mesh(KG.kaiphas_figur(nod=-0.02, turn=0.0)), R.mesh(KG.kaiphas_figur(nod=-0.08, turn=0.15, arms=((0.10, 0.30), (1.05, 0.95)))), R.mesh(KG.kaiphas_figur(nod=0.16, turn=-0.1, arms=((0.25, 1.9), (0.10, 0.35))))]
        # der Schatzmeister hinter dem Tisch: steht / zaehlt (Hand auf die Platte)
        self.spos = (TISCH[0] + 0.35, TISCH[1] + 0.92, -math.pi / 2)
        kw = dict(h=1.70, kleid=(0.88, 0.84, 0.74), kopf=(0.70, 0.60, 0.42), bart=(0.22, 0.19, 0.16), mantel=(0.50, 0.40, 0.24))
        self.m_s = [R.mesh(KG.gewandfigur(turn=-0.5, nod=0.05, **kw)), R.mesh(KG.gewandfigur(nod=0.42, lean=0.30, reach=(None, (0.50, -0.10, TISCH[2] + 0.06)), **kw))]
        # Judas: Blau = der Kreis um Jesus
        jk = dict(h=1.70, kleid=(0.30, 0.46, 0.80), bart=(0.20, 0.15, 0.11), guertel=(0.20, 0.26, 0.42), haar=(0.18, 0.13, 0.09), mantel=(0.24, 0.36, 0.66))
        self.judas = KG.Geher(Wt := self.W, lambda ph: KG.gewandfigur(walk=ph, **jk), steh=KG.gewandfigur(arms=((0.15, 0.5), (0.95, 0.75)), **jk))
        self.jweg = np.array([(RW + 2.2, 3.25), (RW - 0.3, 3.22), (7.55, 3.12), (5.75, 2.72)])
        # 30 Silberstuecke auf dem Tisch (drei Reihen zu zehn)
        g = Geo(); g.revolve([(0.0, 0.0), (0.021, 0.0), (0.021, 0.006), (0.0, 0.006)], 12, SILBER, 0.35); self.m_mz = R.mesh(g, instances=np.zeros((30, 7), np.float32))
        self.mz = np.array([(TISCH[0] + 0.02 + 0.062 * (i % 10), TISCH[1] - 0.20 + 0.075 * (i // 10), TISCH[2] + 0.001, 1.0, 1, 1, 1) for i in range(30)], np.float32)
        g = Geo(); g.sphere((0, 0, 0.06), 0.085, (0.42, 0.30, 0.20), 0.0, 12, 8); g.sphere((0, 0, 0.15), 0.035, (0.34, 0.24, 0.16), 0.0, 8, 6); self.m_beutel = R.mesh(g)

    def _kreuze(self):
        """Gedankenbild: die 2.000 Kreuze an den Strassen (4 v. Chr., Motiv aus k02) – eigene kleine Kulisse fuer die Gedanken-Lupe."""
        R = self.R; g = Geo(); c = (0.20, 0.13, 0.10); g.box((-0.10, -0.10, 0), (0.10, 0.10, 3.1), c); g.box((-0.08, -0.85, 2.35), (0.08, 0.85, 2.55), c)
        n = 2000; i = np.arange(n); r = np.random.default_rng(4); reihe = i % 4; x = 6.0 + (i // 4) * 5.2 + r.normal(0, 0.5, n); y = np.where(reihe < 2, -1, 1) * (4.5 + 3.6 * (reihe % 2)) + r.normal(0, 0.4, n)
        I = np.stack([x, y, np.zeros(n), r.uniform(0.92, 1.08, n), np.ones(n), np.ones(n), np.ones(n)], 1).astype(np.float32); self.m_kr = R.mesh(g, instances=I); self.kr_I = I
        g = Geo(); g.quads([[(-200, -900, 0), (4000, -900, 0), (4000, 900, 0), (-200, 900, 0)]], (0.46, 0.38, 0.28)); g.quads([[(-200, -2.6, 0.02), (4000, -2.6, 0.02), (4000, 2.6, 0.02), (-200, 2.6, 0.02)]], (0.62, 0.54, 0.42)); self.m_krb = R.mesh(g)

    def gedankenbild(self, ta):
        R = self.R; R.env.update(CR_ENV); R.lights = []; u = ramp(ta, 629.0, 636.0)
        cam = drei.Cam((60 + 30 * u, 0, 2.0), 46.0, 90 - 7, 7.0, 34); R.begin(cam, fog=0.0016); R.draw(self.m_krb); R.draw(R.instances(self.m_kr, self.kr_I))
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2; return Image.fromarray(a[:, x0:x0 + h].copy())

    # ---------------------------------------------------------------- Modell: Zeitraffer und Schluss
    def modell(self, ta, t):
        R = self.R; Wt = self.W; J = self.J; R.lights = []
        V1 = (250, 0, 50, 1000, 76, 25, 36); kh = self.kh
        if ta < 640:
            cam = KG.fahrt([(590.5, (270, 10, 50, 1060, 72, 24, 36)), (595.0, V1), (602.6, (240, -5, 50, 960, 78, 26, 36)), (604.4, (-150, -260, 60, 1250, 112, 34, 36)), (606.7, (kh[0], kh[1], kh[2] - 6, 240, 66, 38, 36)), (608.2, (kh[0], kh[1], kh[2] - 6, 150, 62, 40, 36))], ta)
        else:
            cam = KG.fahrt([(660.0, (kh[0] + 40, kh[1], kh[2], 330, 74, 30, 36)), (663.0, (-100, -300, 60, 1500, 78, 24, 36)), (668.0, (150, -150, 60, 1900, 80, 21, 36))], ta)
        # Licht: Nacht (Mo/Di) – Tag Di – Nacht – Morgen Mi – Abend Mi – Nacht
        tag = max(pulse(ta, 591.2, 594.2, 0.7, 0.9), pulse(ta, 594.9, 602.6, 1.0, 1.6)) if ta < 640 else 0.0; nacht = 0.86 * (1 - tag)
        hell = Wt.bild(cam, t, vk=0.25 + 0.75 * tag, nacht=nacht, volk=tag > 0.08, kaiphas=False, lichter=0.0)
        # der blaue Punkt mit den Zwoelf: herein (u 0→1), steht, hinaus (1→0)
        if ta < 640:
            u = ease(ramp(ta, 591.3, 592.5)) * (1 - ease(ramp(ta, 593.1, 594.3))) if ta < 594.6 else ease(ramp(ta, 595.6, 598.0)) * (1 - ease(ramp(ta, 601.3, 603.4)))
            da = (ramp(ta, 591.2, 591.5) * (1 - ramp(ta, 594.0, 594.4))) if ta < 594.6 else ramp(ta, 595.4, 595.9) * (1 - ramp(ta, 603.0, 603.6))
            if da > 0:
                s = u * self.ein_u[-1]
                def ort(s_): return np.array([np.interp(max(s_, 0.0), self.ein_u, self.ein[:, k_]) for k_ in range(3)])
                gro = 11.0 - 5.0 * u
                Pb = [ort(s)] + [ort(s - 5.0 - 3.2 * i) + np.array([math.sin(i * 2.4) * 3.0, math.cos(i * 1.7) * 3.0, 0]) for i in range(12)]
                hell(1.0); self.p_bl.draw(np.array(Pb), np.array([gro] + [gro * 0.42] * 12) * da, KG.BLAU, emis=0.6)
                R.line(self.l_ein, KG.BLAU, 2.6, 0.75 * da * (1 - ramp(u, 0.97, 1.0) if ta < 600 else 1.0) * (1.0 if 0.02 < u < 0.985 else 0.0), emis=2.0, to=u, frm=max(0.0, u - 0.18), depth="vorn", vor=0.02)
            la = pulse(ta, 598.0, 601.6, 0.5, 0.6) + 0.7 * pulse(ta, 592.4, 593.3, 0.2, 0.3)
            if la > 0: hell(1.0); self.p_li.draw(self.ring, 0.34 * (1.0 + 0.3 * np.sin(ta * 5.0 + self.ring_ph)), BERN, emis=0.9 * la)
        else:
            for i, ln in enumerate(self.l_such): R.line(ln, KG.BLAU, 2.4, 0.8 * pulse(ta, 664.6 + 0.5 * i, 668.5, 0.4, 0.2), emis=2.0, to=ease(ramp(ta, 664.6 + 0.5 * i, 666.0 + 0.5 * i)), dash=14.0, depth="vorn", vor=0.02)
        hell(1.0); Wt.schluss(cam, t, 0.42 * (1 - 0.6 * nacht))
        o = Overlay(cam)
        if ta < 640:
            KG.schild(o, self.oel, "MOUNT OF OLIVES", pulse(ta, 595.9, 598.2, 0.3, 0.5), dx=-60, dy=-110, size=26)
            KG.schild(o, (J[0], J[1], HOF + 8), "IN THE TEMPLE", pulse(ta, 598.2, 601.0, 0.3, 0.4), dx=-170, dy=-120, size=28, fill=KG.BLAU_T, sub="surrounded by thousands", dot=False)
            KG.schild(o, kh, "HOUSE OF THE HIGH PRIEST", ramp(ta, 604.4, 605.0), dx=80, dy=-120, size=28, fill=AMBER, sub="location assumed · upper city")
        else:
            KG.schild(o, kh, "HOUSE OF THE HIGH PRIEST", 1 - ramp(ta, 662.6, 663.4), dx=80, dy=-120, size=28, fill=AMBER, sub="location assumed · upper city")
            for i, f in enumerate(self.frag): blase.zeichne(o, cam, f, "k8_nacht", pulse(ta, 665.4 + 0.5 * i, 668.6, 0.3, 0.2), "l" if i % 2 == 0 else "r", 0.95)
        self.uhr(o, ta)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

    def uhr(self, o, ta):
        tag = 1 if ta < 590.7 else (2 if ta < 591.0 else 3)                                                # "Wednesday" 590,7: der Zeiger springt ueber Dienstag auf Mittwoch
        KG.uhr(o, tag, 1.0, marke=(5, "PASSOVER", 1.0), spanne=(1, 3, "2 DAYS", pulse(ta, 591.9, 595.4, 0.25, 0.5), ramp(ta, 591.9, 592.7)), rot=0.7 * pulse(ta, 590.7, 592.0, 0.1, 0.8))

    # ---------------------------------------------------------------- der Saal
    def judas_ort(self, ta):
        P = self.jweg; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        s = L[2] * ease(ramp(ta, 637.4, 641.2)) + (L[3] - L[2]) * ease(ramp(ta, 645.4, 647.2)); q, ang = KG.auf_weg(P, s)
        steht = not (637.4 < ta < 641.2 or 645.4 < ta < 647.2); return q, ang, s, steht

    def saal(self, ta, t):
        R = self.R; kx, ky = self.kpos
        GB = self.gedankenbild(ta) if 629.0 < ta < 636.4 else None
        tz = ease(ramp(ta, 635.9, 637.1)); zu = 0 if ta < 636.3 else (1 if ta < 636.7 else 2)              # Tuer geht auf, die Koepfe drehen sich
        if ta > 653.4: zu = 1 if ta < 653.9 else 0                                                         # … und wieder zum Tisch
        # Kaiphas: Richtung (zur Runde – dreht sich zur Tuer – zum Tisch) und Haltung
        aK = math.pi + 0.42 + 0.12 * math.sin(ta * 0.5); aT = math.atan2(self.tuer[1] - ky, self.tuer[0] - kx); aM = math.atan2(TISCH[1] - ky, TISCH[0] - kx) + 2 * math.pi
        dreh = ease(ramp(ta, 636.6, 638.2)); zur = ease(ramp(ta, 653.2, 655.0)); ang = aK + wrap(aT - aK) * dreh + wrap(aM - aT) * zur
        rede = 618.9 < ta < 628.9; denkt = 629.6 < ta < 635.8; mk = self.m_k[1 if rede else (2 if denkt else 0)]; MK = innen.place(kx, ky, 0.0, ang)
        (jx, jy), jang, js, jsteht = self.judas_ort(ta); MT = innen.place(RW, TY1, 0.0, 0.0) @ innen.rz(-math.pi * 0.52 * tz) @ innen.tr(0, -(TY1 - TY0), 0)
        zaehlt = 654.2 < ta < 659.2; ms = self.m_s[1 if zaehlt else 0]; MS = innen.place(*self.spos[:2], 0.0, self.spos[2])
        nm = int(np.clip((ta - 654.6) / 3.3 * 30 + 1, 0, 30)) if ta >= 654.6 else 0
        # Kamera: von Sueden in den Saal (Suedwand fehlt); langsam auf Kaiphas zu; zur Tuer; auf den Tisch; zurueck
        K = [(606.5, (4.3, 3.9, 1.15, 10.6, -6, 15, 36)), (613.0, (4.2, 3.9, 1.15, 9.8, -3, 13, 36)), (618.6, (4.5, 3.9, 1.20, 9.4, 3, 12, 36)), (628.6, (5.4, 4.0, 1.40, 6.6, 12, 9, 36)), (635.4, (5.5, 4.0, 1.45, 6.2, 15, 8, 36)),
             (638.4, (6.6, 3.6, 1.30, 8.6, 20, 11, 36)), (645.0, (6.8, 3.5, 1.30, 7.6, 24, 10, 36)), (650.0, (5.8, 3.3, 1.30, 7.0, 18, 11, 36)), (653.4, (5.4, 3.2, 1.25, 7.0, 15, 13, 36)),
             (656.0, (TISCH[0] + 0.45, TISCH[1] + 0.25, 0.85, 3.9, 8, 27, 36)), (658.6, (TISCH[0] + 0.45, TISCH[1] + 0.25, 0.85, 3.7, 4, 28, 36)), (662.0, (5.2, 3.8, 1.35, 8.4, 10, 12, 36))]
        cam = KG.fahrt(K, ta)
        R.env.update(IN_ENV); fl = 1.0 + 0.05 * math.sin(ta * 9.0) + 0.03 * math.sin(ta * 23.0)                # Oellampen flackern leicht
        l0, l1, l2 = self.lampen
        R.lights = [((4.6, 2.6, 2.85), 12.0, tuple(c * 0.50 * fl for c in (1.0, 0.76, 0.48))), ((l0[0] + 0.3, l0[1] + 0.3, l0[2] + 0.4), 7.0, tuple(c * 0.55 for c in (1.0, 0.70, 0.40))),
                    ((l1[0] - 0.3, l1[1] - 0.3, l1[2] + 0.4), 7.0, tuple(c * 0.55 * fl for c in (1.0, 0.70, 0.40))), ((5.0, -1.5, 2.2), 11.0, (0.30, 0.25, 0.20))]
        netze = [(self.m_raum, None), (self.m_runde[zu], None), (mk, MK), (ms, MS), (self.m_tuer, MT)]
        jm = self.judas.ms if jsteht else self.judas.m[int((js / self.judas.schritt) % 1.0 * self.judas.n) % self.judas.n]; MJ = innen.place(jx, jy, 0.0, jang if not jsteht or ta < 645 else math.atan2(ky - jy, kx - jx))
        if ta > 636.6: netze.append((jm, MJ))
        R.shadow((4.6, 2.6, 2.85), [n_[0] if n_[1] is None else n_ for n_ in netze], soft=0.06); R.begin(cam, fog=0.0, innen=True)
        for n_ in netze: R.draw(n_[0], M=n_[1])
        if nm > 0: R.draw(R.instances(self.m_mz, self.mz[:nm])); R.draw(self.m_beutel, M=innen.place(TISCH[0] - 0.18, TISCH[1] - 0.05, TISCH[2]))
        R.shadow(None)

        o = Overlay(cam); kh = (kx, ky, 1.95); kf = self.koepfe
        # "they can't touch him in the temple" 608,8 · "and during the festival even less" 610,9 · "or the people will riot" 616,3
        blase.wechsel(o, cam, ta, [(608.9, 611.2, kf[1], "k8_tempel_nein", "l"), (611.0, 613.6, kf[6], "k8_fest_nein", "r"), (616.2, 618.5, kf[3], "k8_aufruhr", "l"), (616.7, 618.5, kf[5], "k8_aufruhr", "r")], gross=1.25)
        zitat(o, ["“NOT DURING THE FESTIVAL,", "OR THE PEOPLE MAY RIOT.”"], "MARK 14:2", pulse(ta, 613.3, 618.4, 0.35, 0.4))
        KG.schild(o, kh, "CAIAPHAS", pulse(ta, 619.2, 623.6, 0.3, 0.4), dx=110, dy=-90, size=28, fill=AMBER, dot=False)
        zitat(o, ["“IT IS BETTER FOR ONE MAN TO DIE", "THAN FOR THE WHOLE NATION TO PERISH.”"], "JOHN 11:50  ·  words the Gospel of John gives to Caiaphas", pulse(ta, 624.6, 629.6, 0.35, 0.4))
        # "he's doing the sums with 2,000 crosses" 632,4: Gedankenbild (Lupe an seinem Kopf) + Waage
        if GB is not None:
            a = pulse(ta, 630.0, 635.9, 0.5, 0.4); kpx = cam.px((kx, ky, 1.80)); cx, cy = 520, 400
            if kpx is not None:
                for i, f in enumerate((0.30, 0.52, 0.72)): o.dot((cx + 215 + (kpx[0] - cx - 215) * f, cy + 60 + (kpx[1] - cy - 60) * f), 7 + 5 * (2 - i), (238, 232, 218), a * ramp(ta, 630.0 + 0.12 * (2 - i), 630.3 + 0.12 * (2 - i)))
            KG.lupe(o, GB, (cx, cy), 205, None, a, (238, 232, 218), "2,000 CROSSES", "4 BC  ·  Josephus, Jewish War 2.75", seite="u")
            blase.zeichne_px(o, (cx + 330, cy - 120), "k8_waage", pulse(ta, 632.3, 635.9, 0.3, 0.4), "l", 1.5)
        # Judas
        jh = (jx, jy, 1.92)
        if ta > 637.0:
            KG.schild(o, jh, "ONE OF THE TWELVE" if ta < 644.3 else "JUDAS", pulse(ta, 639.5, 649.6, 0.3, 0.4), dx=90, dy=-120, size=28, fill=KG.BLAU_T, sub="from the inner circle" if ta < 644.3 else "one of the Twelve", dot=False)
            blase.zeichne(o, cam, jh, "k8_muenze", pulse(ta, 647.2, 650.4, 0.25, 0.3), "r", 1.4)
            blase.zeichne(o, cam, jh, "frage", pulse(ta, 650.7, 653.3, 0.25, 0.3), "r", 1.3)
            KG.tafel(o, "MOTIVE UNKNOWN", "the sources give no reason", pulse(ta, 651.0, 653.4, 0.3, 0.3))
        # 30 Silberstuecke
        a = pulse(ta, 654.4, 660.3, 0.3, 0.4)
        if a > 0:
            KG.tafel(o, f"{max(nm, 1)}" if nm < 30 else "30 PIECES OF SILVER", "pieces of silver" if nm < 30 else None, a, farbe=(214, 220, 232), breite=470); KG.quelle(o, "MATTHEW 26:15", a)
        self.uhr(o, ta)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.42)

    def frame(self, t):
        ta = A0 + t; d = 0.45
        if ta < T_IN - d or ta > T_OUT + d: return self.modell(ta, t)
        if T_IN + d < ta < T_OUT - d: return self.saal(ta, t)
        u = ease(ramp(ta, T_IN - d, T_IN + d)) if ta < 630 else 1.0 - ease(ramp(ta, T_OUT - d, T_OUT + d))   # Ueberblendung Modell <-> Saal
        a = self.modell(ta, t).astype(np.float32); b = self.saal(ta, t).astype(np.float32)
        return (a * (1 - u) + b * u + 0.5).astype(np.uint8)


if __name__ == "__main__": run(Szene())
