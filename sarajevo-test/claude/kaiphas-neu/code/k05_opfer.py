"""k05 – Eine Pilgerfamilie, das Opfer, das Heiligtum (5:26,3–7:34,1). Drehbuch Nr. 14–16: Familie kommt durchs Osttor, Wechsler, Lamm/Tauben,
der Tempel als Ringe (Schranke mit Warntafel, Frauenhof, Altar), das Allerheiligste (Zeichnung im Grundriss), Kaiphas am Versoehnungstag.
Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json). Wochenuhr: in der Opfer-Szene aus (Entscheidung des Nutzers), ab 7:00 wieder an.
python3 code/k05_opfer.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM, QS
import stadt, innen
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante
import k_gemein as KG

A0, A1 = 326.3, 454.1
BERN = (1.0, 0.72, 0.27)
ZF = HOF + 3.0; ZA = ZF + 3.75; ZH = ZA + 3.15; XN, XE = 81.4, 152.3; Y0 = 135 * ELLE / 2; XV = XN - 76 * ELLE

def ell(g, p, r, col):
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 14, 8), innen.tr(*p) @ innen.sc(*r))

def lamm(g, x, y, ang=0.0):
    s = Geo(); w = (0.93, 0.91, 0.85); d = (0.30, 0.26, 0.22)
    ell(s, (0, 0, 0.44), (0.34, 0.17, 0.19), w); ell(s, (0.36, 0, 0.60), (0.13, 0.10, 0.11), w); ell(s, (0.46, 0, 0.57), (0.07, 0.06, 0.06), d)
    for sy in (-1, 1): ell(s, (0.33, sy * 0.10, 0.66), (0.03, 0.06, 0.03), d)
    for px, py in ((0.22, 0.09), (0.22, -0.09), (-0.22, 0.09), (-0.22, -0.09)): innen.limb(s, (px, py, 0.0), (px, py, 0.34), 0.028, 0.036, d, 8)
    innen.put(g, s, x, y, 0.0, ang)

def stand_netz():
    """Wechslertisch, Haendler, Lamm, Taubenkaefig – lokal: +x entlang der Koenigshalle (Osten), +y in den Hof (Norden)."""
    g = Geo(); holz = (0.42, 0.29, 0.18)
    innen.rbox(g, (-0.95, -0.42, 0.72), (0.95, 0.42, 0.79), holz, 0.02)
    for px in (-0.85, 0.85):
        for py in (-0.34, 0.34): innen.limb(g, (px, py, 0.0), (px, py, 0.72), 0.035, 0.035, tuple(c * 0.8 for c in holz), 8)
    r = np.random.default_rng(5)
    for i in range(26):                                                              # Muenzen: links fremdes Geld (Bronze, gemischt), rechts tyrisches Silber in Stapeln
        ell(g, (r.uniform(-0.80, -0.15), r.uniform(-0.30, 0.30), 0.80), (0.035, 0.035, 0.012), (0.66, 0.46, 0.22) if i % 3 else (0.80, 0.66, 0.30))
    for i in range(5):
        for k in range(2 + i % 3): ell(g, (0.22 + 0.13 * i, -0.12 + 0.07 * (i % 2), 0.80 + 0.022 * k), (0.045, 0.045, 0.012), (0.84, 0.85, 0.88))
    innen.rbox(g, (0.30, 0.10, 0.79), (0.62, 0.32, 0.93), (0.30, 0.20, 0.12), 0.015)                                     # Kaestchen
    innen.put(g, KG.pilger_figur(4, 1.72), 0.0, -0.85, 0.0, math.pi / 2)                                                  # Wechsler hinter dem Tisch
    lamm(g, -3.3, 1.9, 0.5); lamm(g, -4.0, 1.2, 2.4)
    innen.put(g, KG.pilger_figur(1, 1.70), -4.9, 0.5, 0.0, 0.9)                                                           # Haendler bei den Laemmern
    cx, cy = -6.6, 1.2                                                                                                   # Taubenkaefig auf einem Bock
    innen.rbox(g, (cx - 0.45, cy - 0.32, 0.62), (cx + 0.45, cy + 0.32, 0.68), holz, 0.01)
    for px in (-0.38, 0.38):
        for py in (-0.26, 0.26): innen.limb(g, (cx + px, cy + py, 0.0), (cx + px, cy + py, 0.62), 0.03, 0.03, tuple(c * 0.8 for c in holz), 8)
    innen.rbox(g, (cx - 0.40, cy - 0.28, 1.12), (cx + 0.40, cy + 0.28, 1.16), (0.52, 0.38, 0.22), 0.01)
    for u in np.linspace(-0.38, 0.38, 9):
        for py in (-0.26, 0.26): innen.limb(g, (cx + u, cy + py, 0.68), (cx + u, cy + py, 1.12), 0.008, 0.008, (0.55, 0.42, 0.26), 6)
    for u in np.linspace(-0.26, 0.26, 5)[1:-1]:
        for px in (-0.38, 0.38): innen.limb(g, (cx + px, cy + u, 0.68), (cx + px, cy + u, 1.12), 0.008, 0.008, (0.55, 0.42, 0.26), 6)
    for dx, an in ((-0.14, 0.3), (0.16, 2.6)):                                                                           # zwei Tauben
        s = Geo(); ell(s, (0, 0, 0.09), (0.11, 0.06, 0.07), (0.94, 0.94, 0.92)); ell(s, (0.10, 0, 0.17), (0.045, 0.04, 0.045), (0.94, 0.94, 0.92)); ell(s, (0.15, 0, 0.165), (0.02, 0.012, 0.012), (0.75, 0.55, 0.35))
        innen.put(g, s, cx + dx, cy + 0.02, 0.69, an)
    innen.put(g, KG.pilger_figur(5, 1.66), cx + 0.1, cy - 0.9, 0.0, math.pi / 2)
    return g

FAM = ((0.45, 0.50), (0.25, -0.50), (-0.55, 0.05), (-0.30, -1.10))           # Vater, Mutter, zwei Kinder (lokal, +x = Gehrichtung)
def familie(walk=None, vater=True, rest=True):
    g = Geo(); ph = (lambda k: None if walk is None else (walk + 0.23 * k) % 1.0)
    if vater: innen.put(g, KG.pilger_figur(0, 1.74, walk=ph(0)), *FAM[0])
    if rest:
        innen.put(g, KG.pilger_figur(4, 1.68, walk=ph(1), frau=True), *FAM[1])
        innen.put(g, KG.pilger_figur(2, 1.28, walk=ph(2), kind=True), *FAM[2]); innen.put(g, KG.pilger_figur(5, 1.05, walk=ph(3), kind=True), *FAM[3])
    return g

class Szene:
    name = "k05"; DUR = A1 - A0; out = "k05_opfer.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S; T = self.T = Wt.T
        Eo, Lo = kante(SO, NO); Rs, Ls = kante(SW, SO); self.Rs = Rs; xo = Lo * 0.47
        P3 = lambda q, z: (float(q[0]), float(q[1]), z)
        # Wege der Familie
        g0 = P3(Eo.P(xo, 19.5), HOF); self.stand = st = P3(Rs.P(203.0, 48.0), HOF); self.st_v = P3(Rs.P(203.0, 48.85), HOF)
        self.g0 = np.array(g0); self.w1a, self.u1a = KG.weg([g0, P3(T.P(179.5, -20), HOF), P3(T.P(178, -62), HOF)], 0.5); self.w1b, self.u1b = KG.weg([P3(T.P(178, -62), HOF), P3(T.P(146, -96), HOF)], 0.25)
        self.w2, self.u2 = KG.weg([self.st_v, P3(Rs.P(203, 70), HOF), P3(T.P(178, -62), HOF), P3(T.P(178, 0), HOF), P3(T.P(165, 0), HOF + 2.9), P3(T.P(152, 0), ZF), P3(T.P(118, 0), ZF)], 1.0)
        self.w3, self.u3 = KG.weg([P3(T.P(118, 0), ZF), P3(T.P(96, 0), ZF), P3(T.P(85.5, 0), ZA), P3(T.P(76, 0), ZA)], 0.5)
        self.w4, self.u4 = KG.weg([P3(T.P(118, 0), ZF), P3(T.P(152, 0), ZF), P3(T.P(165, 0), HOF + 2.9), P3(T.P(178, 0), HOF), P3(T.P(179.5, 20), HOF), g0], 1.0)
        self.pk = KG.Punkte(Wt, 8); self.strom = KG.Punkte(Wt, 900)
        # Netze fuer die Lupen
        self.m_gang = [R.mesh(familie(k / 8.0)) for k in range(8)]; self.m_rest = R.mesh(familie(None, vater=False)); self.m_vater = R.mesh(familie(None, rest=False))
        self.m_stand = R.mesh(stand_netz()); self.Mst = innen.place(st[0], st[1], HOF + 0.03, Rs.a)
        loc = lambda x, y, z=0.0: tuple((self.Mst @ np.array([x, y, z, 1.0]))[:3])
        self.p_tisch = loc(0, 0); self.p_lamm = loc(-3.6, 1.6); self.p_taube = loc(-6.6, 1.2); self.loc = loc; self.az_s = 180 - math.degrees(Rs.a)     # Blick in die Halle (nach Sueden)
        # die Ringe: aeusserer Hof, Schranke (Soreg), Frauenhof, Priesterhof mit Altar
        ring = lambda x0, y0, x1, y1, z: np.array([[*T.P(x, y), z] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))])
        B = 30 * ELLE + 1.2; aus = []
        for a_, b_ in [(SW, SO), (SO, NO), (NO, NW), (NW, SW)]:
            Rk, L = kante(a_, b_); off = 39.5 if a_ == SW else B; aus.append([*Rk.P(off if a_ != SW else B, off), HOF + 0.6]); aus.append([*Rk.P(L - B, off), HOF + 0.6])
        aus.append(aus[0]); self.l_hof = R.lines(np.array(aus))
        self.l_soreg = R.lines(ring(-36, -55, 172, 55, HOF + 1.3)); self.l_frau = R.lines(ring(XN + 1.8, -Y0 - 1.8, XE + 1.8, Y0 + 1.8, ZF + 14.9))
        self.l_prie = R.lines(ring(-16.8 - 1.8, -Y0 - 1.8, XN - 1.8, Y0 + 1.8, ZA + 14.9))
        hw = 16 * ELLE + 0.6; ax = XN - 38 * ELLE; self.l_altar = R.lines(ring(ax - hw, -hw, ax + hw, hw, ZA + 1.0)); self.ax = ax
        self.p_soreg = P3(T.P(172, -30), HOF + 1.2); self.p_frau = P3(T.P(117, 0), ZF + 2); self.p_alt = (*Wt.altar[:2], ZA + 6)
        self.p_hof = P3(T.P(150, -95), HOF + 1); self.p_markt = P3(Rs.P(120, 105), HOF + 1); self.p_front = P3(T.P(XV, 0), ZH + 30 * ELLE)
        # Stroeme: von den Toren zum Altarhof und zurueck
        self.wege = [KG.weg([P3(Eo.P(xo, 19.5), HOF), P3(T.P(178, 6), HOF), P3(T.P(165, 2), HOF + 2.9), P3(T.P(152, 2), ZF), P3(T.P(98, 2), ZF), P3(T.P(80, 2), ZA)], 2.0),
                     KG.weg([P3(Rs.P(100, 42), HOF), P3(Rs.P(110, 90), HOF), P3(T.P(178, -62), HOF), P3(T.P(178, -3), HOF), P3(T.P(165, -3), HOF + 2.9), P3(T.P(152, -3), ZF), P3(T.P(98, -3), ZF), P3(T.P(80, -3), ZA)], 2.0),
                     KG.weg([P3(T.P(-80, 130), HOF), P3(T.P(100, 110), HOF), P3(T.P(178, 62), HOF), P3(T.P(178, 5), HOF), P3(T.P(165, 4), HOF + 2.9), P3(T.P(152, 4), ZF), P3(T.P(98, 4), ZF), P3(T.P(80, 4), ZA)], 2.0)]
        self.s_ph = np.random.default_rng(8).random(900)

    # ---------------------------------------------------------------------------------------------------
    def familie_ort(self, ta):
        """Ort des Vaters, Gehrichtung (Winkel), Ort der uebrigen, 'geht'."""
        if ta < 350.6:                                                    # durchs Tor, zuegig den schmalen Streifen entlang (327,2–333,2), dann langsam in den Hof
            if ta < 333.2: Wp, u, s = self.w1a, self.u1a, ease(ramp(ta, 327.2, 333.6)) * self.u1a[-1]
            else: Wp, u, s = self.w1b, self.u1b, (ta - 333.2) / (350.6 - 333.2) * self.u1b[-1]
            i = int(np.clip(np.searchsorted(u, s), 1, len(u) - 1)); p = Wp[i]; d = Wp[i] - Wp[i - 1]; return p, math.atan2(d[1], d[0]), p, True
        if ta < 372.0: return np.array(self.st_v), self.Rs.a - math.pi / 2, np.array(self.loc(2.0, 2.4)), False
        if ta < 391.5:
            s = ease(ramp(ta, 372.0, 388.4)) * self.u2[-1]; i = int(np.clip(np.searchsorted(self.u2, s), 1, len(self.u2) - 1)); p = self.w2[i]; d = self.w2[i] - self.w2[i - 1]
            return p, math.atan2(d[1], d[0]), p, s < self.u2[-1] - 0.5
        rest = self.w2[-1]
        if ta < 408.2: s = ease(ramp(ta, 391.5, 396.4)) * self.u3[-1]
        elif ta < 412.0: s = (1 - ease(ramp(ta, 408.4, 411.6))) * self.u3[-1]
        else:
            s = ease(ramp(ta, 412.0, 420.0)) * self.u4[-1]; i = int(np.clip(np.searchsorted(self.u4, s), 1, len(self.u4) - 1)); p = self.w4[i]; d = self.w4[i] - self.w4[i - 1]
            return p, math.atan2(d[1], d[0]), p, True
        i = int(np.clip(np.searchsorted(self.u3, s), 1, len(self.u3) - 1)); p = self.w3[i]; d = self.w3[i] - self.w3[i - 1]
        return p, math.atan2(d[1], d[0]), rest, True

    def kamera(self, ta):
        T = self.T; st = self.stand; al = self.W.altar; g0 = self.g0
        if ta < 352.3: return campath([(326.3, (*T.P(176, -34), HOF + 2, 185, 28, 33, 34)), (352.3, (*T.P(166, -66), HOF + 2, 150, 36, 34, 34))], ta)     # Osttor von innen; ab 349,6 liegt die Karte darueber
        fx, fy = T.P(60, 0); hx, hy = T.P(XV - 6, 0)
        return KG.fahrt([(352.3, (st[0] - 12, st[1] + 6, HOF + 3, 150, 172, 30, 34)), (364.0, (st[0] - 16, st[1] + 6, HOF + 3, 128, 178, 29, 34)), (371.5, (st[0] - 18, st[1] + 8, HOF + 3, 132, 182, 30, 34)),
                         (378.5, (*T.P(110, -8), HOF + 6, 400, 283, 50, 34)), (391.0, (*T.P(96, 0), HOF + 6, 370, 279, 49, 34)), (398.0, (al[0], al[1], ZA + 4, 190, 284, 36, 34)),
                         (408.0, (al[0], al[1], ZA + 6, 172, 290, 34, 34)), (414.0, (*T.P(110, 0), HOF + 6, 330, 282, 46, 34)), (420.0, (*T.P(120, 0), HOF + 6, 380, 276, 44, 34)),
                         (427.0, (hx, hy, ZH + 22, 205, 262, 20, 34)), (440.0, (hx, hy, ZH + 24, 175, 259, 18, 34)), (454.1, (hx, hy, ZH + 25, 160, 257, 17, 34))], ta)

    # ---------------------------------------------------------------------------------------------------
    def karte(self, o, ta):
        ka = pulse(ta, 349.6, 354.9, 0.6, 0.6)
        if ka <= 0: return
        im, px = self.W.karte.bild(35.05, 32.22, 3.9 - 0.15 * ramp(ta, 349.6, 354.9)); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        J = px(35.23, 31.78); N = px(35.30, 32.70); KG.strich(o, [N, J], ease(ramp(ta, 350.3, 351.5)), AMBER, 3.2, ka, luecke=7)
        o.dot(J, 7, AMBER, ka); o.text((J[0] + 18, J[1] - 8), "JERUSALEM", "Inter-Bold.otf", 28, AMBER, ka, "l", 2.5)
        o.dot(N, 5, TEXT, ka); o.text((N[0] + 150, N[1] - 60), "GALILEE", "Inter-Bold.otf", 34, TEXT, ka, "m", 8.0)
        a = ka * ramp(ta, 351.2, 351.6); m = ((N[0] + J[0]) / 2, (N[1] + J[1]) / 2); o.text((m[0] - 30, m[1] - 22), "≈ 100 KM", "Inter-Bold.otf", 40, AMBER, a, "r", 2.0)
        o.text((m[0] - 30, m[1] + 30), "four to five days on foot", "Inter-Medium.otf", 21, TEXT, a, "r", 0.8)
        q = px(34.2, 32.35); o.text(q, "MEDITERRANEAN", "Inter-Medium.otf", 18, (110, 140, 185), ka, "m", 5.0); q = px(35.58, 32.80); o.text((q[0] + 14, q[1] - 10), "SEA OF GALILEE", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        q = px(35.50, 31.45); o.text((q[0] + 22, q[1]), "DEAD SEA", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        o.text((96, 1000), "TODAY'S COASTLINES", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)

    def warntafel(self, o, ta):
        a = pulse(ta, 378.6, 388.6, 0.5, 0.5)
        if a <= 0: return
        x0, y0, w, h = 1170, 250, 640, 330; lay = o._layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([(x0 - 8) * QS, (y0 - 2) * QS, (x0 + w + 8) * QS, (y0 + h + 14) * QS], 10 * QS, fill=(2, 4, 9, int(120 * a)))
        d.rounded_rectangle([x0 * QS, y0 * QS, (x0 + w) * QS, (y0 + h) * QS], 5 * QS, fill=(203, 192, 168, int(250 * a)), outline=(120, 108, 88, int(255 * a)), width=3 * QS)
        o.im.alpha_composite(lay); o.used = True; ink = (84, 40, 30)
        Z = ["NO FOREIGNER MAY ENTER", "WITHIN THE BARRIER", "AROUND THE SANCTUARY.", "WHOEVER IS CAUGHT", "WILL HAVE HIMSELF TO BLAME", "FOR HIS DEATH."]
        for i, s in enumerate(Z):
            rot = ta >= 381.2 and i >= 3                                                                           # "… will pay with his life"
            o.text((x0 + w / 2, y0 + 30 + i * 46), s, "Inter-Bold.otf", 31, (150, 30, 22) if rot else ink, a * ramp(ta, 378.8 + 0.12 * i, 379.2 + 0.12 * i), "m", 3.0, shadow=False)
        o.text((x0, y0 + h + 22), "WARNING INSCRIPTION OF THE TEMPLE  ·  Greek, here in translation", "Inter-Medium.otf", 17, TEXT, a, "l", 1.2)
        b = a * ramp(ta, 386.0, 386.5); o.plate((x0, y0 + h + 54, x0 + w, y0 + h + 104), 0.9 * b); o.text((x0 + 18, y0 + h + 66), "FOUND IN JERUSALEM, 1871  ·  today in Istanbul", "Inter-Bold.otf", 21, AMBER, b, "l", 1.0, shadow=False)

    def grundriss(self, o, ta):
        """Das Heiligtum im Grundriss (das Modell hat kein Inneres): Vorhalle – Heiliges – Allerheiligstes. Masse nach Mischna Middot 4."""
        a = pulse(ta, 422.6, 454.1, 0.7, 0.01)
        if a <= 0: return
        x0, y0, w, h = 1090, 560, 760, 430; o.plate((x0, y0, x0 + w, y0 + h), 0.92 * a)
        o.text((x0 + 24, y0 + 16), "THE SANCTUARY  ·  floor plan", "Inter-Bold.otf", 20, TEXT, a, "l", 1.5, shadow=False)
        k = 5.6; cy = y0 + 215; xe = x0 + w - 150                                                                 # 1 Elle = 5,6 Bildpunkte; Eingang rechts (Osten)
        X = lambda e: xe - e * k; lay = o._layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
        def rect(e0, e1, hw, fill, outline=(150, 165, 195), wd=2): d.rectangle([X(e1) * QS, (cy - hw * k) * QS, X(e0) * QS, (cy + hw * k) * QS], fill=(*fill, A), outline=(*outline, A), width=wd * QS)
        rect(0, 11, 14, (40, 48, 66)); rect(11, 51, 10, (58, 52, 40)); hell = ramp(ta, 423.8, 424.6); rect(51, 71, 10, (6, 8, 13), outline=tuple(int(150 + (v - 150) * hell) for v in (255, 184, 70)), wd=2 + int(2 * hell))
        d.rectangle([X(11.4) * QS, (cy - 5 * k) * QS, X(10.6) * QS, (cy + 5 * k) * QS], fill=(9, 14, 25, A)); d.rectangle([X(0.4) * QS, (cy - 5 * k) * QS, X(-0.4) * QS, (cy + 5 * k) * QS], fill=(9, 14, 25, A))   # Eingaenge
        for yy in np.linspace(-9.5, 9.5, 12)[::1]: d.line([X(51) * QS, (cy + yy * k) * QS, X(51) * QS, (cy + (yy + 0.9) * k) * QS], fill=(150, 70, 170, A), width=4 * QS)     # Vorhang
        o.im.alpha_composite(lay); o.used = True
        o.text((X(5.5), cy + 14 * k + 10), "PORCH", "Inter-Medium.otf", 15, TEXT_DIM, a, "m", 1.0, shadow=False)
        o.text((X(31), cy - 12), "HOLY PLACE", "Inter-Bold.otf", 19, TEXT, a, "m", 1.5, shadow=False); o.text((X(31), cy + 10 * k + 10), "lampstand · table · incense altar", "Inter-Medium.otf", 15, TEXT_DIM, a, "m", 0.5, shadow=False)
        o.text((X(51), cy - 10 * k - 26), "VEIL", "Inter-Medium.otf", 15, (190, 120, 210), a, "m", 1.0, shadow=False)
        b = a * ramp(ta, 424.0, 424.6); o.text((X(61), cy - 10 * k - 62), "HOLY OF HOLIES", "Inter-Bold.otf", 24, AMBER, b, "m", 1.5, shadow=False)
        o.text((X(61), cy + 10 * k + 10), "20 × 20 cubits  ·  about 10 m", "Inter-Medium.otf", 15, TEXT_DIM, b, "m", 0.5, shadow=False)
        o.text((X(61), cy - 10), "EMPTY", "Inter-Bold.otf", 17, TEXT_DIM, a * ramp(ta, 426.6, 427.1), "m", 3.0, shadow=False)
        o.text((xe + 26, cy - 34), "EAST", "Inter-Medium.otf", 14, TEXT_DIM, a, "l", 1.0, shadow=False); o.text((xe + 26, cy - 14), "court of", "Inter-Medium.otf", 15, TEXT_DIM, a, "l", 0.5, shadow=False); o.text((xe + 26, cy + 6), "the priests", "Inter-Medium.otf", 15, TEXT_DIM, a, "l", 0.5, shadow=False)
        # "the high priest" 438,9 · "Caiaphas goes in alone" 441,9 · "he stands between this people and their God" 450,7
        c = a * ramp(ta, 438.9, 439.4); u = ease(ramp(ta, 441.9, 445.6)); kx = X(-7 + 66 * u); o.dot((kx, cy), 8, AMBER, c)
        if u < 0.05: o.text((kx, cy + 16), "CAIAPHAS", "Inter-Bold.otf", 15, AMBER, c, "m", 1.0, shadow=False)
        e = a * ramp(ta, 450.7, 451.3)
        if e > 0:
            for i in range(9):
                for j in range(3): o.dot((xe + 34 + j * 15 + (i % 2) * 6, cy + 46 + i * 0 + (i - 4) * 0 + 0 + (i * 13) - 0), 3.2, TEXT, e * 0.0)
            KG.strich(o, [(xe + 20, cy), (X(-7 + 66) + 12, cy)], ease(ramp(ta, 450.7, 451.9)), AMBER, 2.4, e, luecke=5)
            o.text((xe + 26, cy + 34), "THE PEOPLE", "Inter-Bold.otf", 15, TEXT, e, "l", 1.0, shadow=False)
        o.text((x0 + 24, y0 + h - 34), "Dimensions: Mishnah Middot 4  ·  1 cubit ≈ 0.52 m", "Inter-Medium.otf", 14, TEXT_DIM, a * 0.9, "l", 0.5, shadow=False)

    # ---------------------------------------------------------------------------------------------------
    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; cam = self.kamera(ta)
        pv, ang, pr, geht = self.familie_ort(ta); am_stand = 350.6 <= ta < 372.0
        Mf = innen.place(pv[0], pv[1], pv[2] + 0.03, ang); Mr = innen.place(pr[0], pr[1], pr[2] + 0.03, ang if not am_stand else self.Rs.a - 2.2)
        def figuren(hell, f=1.0):
            hell(f); R.draw(self.m_stand, M=self.Mst)
            if am_stand: R.draw(self.m_vater, M=innen.place(pv[0] - 0.45, pv[1] - 0.2, HOF + 0.03, ang)); R.draw(self.m_rest, M=Mr)
            elif ta < 350.6 or ta >= 412.0 or ta < 391.5: R.draw(self.m_gang[int(ta * 1.7 * 8) % 8] if geht else self.m_gang[0], M=Mf)
            hell(1.0)
        # Lupen: Familie (328,6–348,6) · Wechsler (359,5–364,6) · Lamm (367,1–369,2) · Tauben (369,3–371,9) · Kaiphas (439,2–449,5)
        aF = pulse(ta, 333.0, 348.9, 0.5, 0.6); aW = pulse(ta, 359.5, 366.9, 0.4, 0.3); aL = pulse(ta, 367.0, 369.25, 0.3, 0.25); aT = pulse(ta, 369.3, 371.9, 0.3, 0.4); aK = pulse(ta, 439.2, 449.6, 0.5, 0.6)
        L = None; ex = lambda hell: figuren(hell, 2.0 if ta < 350 else 1.5)
        if aF > 0: L = Wt.lupenbild(KG.lupencam(pv, 90 - math.degrees(ang) + 180 + 30 - 12 * ramp(ta, 333.0, 348.9), 9.0, 11.0, 0.92, 24), t, extra=ex, volk=False)
        elif aW > 0: L = Wt.lupenbild(KG.lupencam(self.p_tisch, self.az_s - 24 + 6 * ramp(ta, 359.5, 366.9), 13.0, 8.2, 0.95, 24), t, extra=ex, volk=False)
        elif aL > 0: L = Wt.lupenbild(KG.lupencam(self.p_lamm, self.az_s + 10, 13.0, 6.4, 0.60, 24), t, extra=ex, volk=False)
        elif aT > 0: L = Wt.lupenbild(KG.lupencam(self.p_taube, self.az_s - 12, 10.0, 4.6, 0.95, 24), t, extra=ex, volk=False)
        elif aK > 0: L = Wt.lupenbild(KG.lupencam(Wt.kp, 250 + 8 * ramp(ta, 439.2, 449.6), 5.0, 6.6, 1.02), t, kaiphas=2.3)

        hell = Wt.bild(cam, t); figuren(hell)
        # Marken der Familie
        a = ramp(ta, 327.2, 328.0) * (1 - ramp(ta, 419.2, 420.0))
        if a > 0:
            gr = 2.2 + 1.2 * ramp(ta, 374.0, 378.0); dz = 2.6
            if am_stand or ta < 350.6 or ta >= 412.0 or ta < 391.5: P = [(pv[0], pv[1], pv[2] + dz)]
            else: P = [(pv[0], pv[1], pv[2] + dz), (pr[0] + 2.5, pr[1] + 2.5, pr[2] + dz)]
            self.pk.draw(np.array(P), gr * a, BERN, emis=0.45)
        # die Ringe
        Lr = lambda ln, t0, t1, w=3.0: R.line(ln, BERN, w, pulse(ta, t0, t1, 0.5, 0.8), emis=2.3, to=ease(ramp(ta, t0, t0 + 1.2)), depth="vorn", vor=0.03)
        Lr(self.l_hof, 374.5, 381.0); Lr(self.l_soreg, 378.3, 388.8, 3.6); Lr(self.l_frau, 388.9, 396.0); Lr(self.l_prie, 392.2, 399.0, 2.4); Lr(self.l_altar, 393.8, 408.0, 3.2)
        a = pulse(ta, 381.2, 388.6, 0.4, 0.6); R.line(self.l_soreg, (1.0, 0.33, 0.27), 4.2, a * 0.0, emis=2.4, depth="vorn", vor=0.03)
        # "tens of thousands of families are doing the same thing this week" 416,0
        a = pulse(ta, 415.6, 421.5, 0.8, 1.0)
        if a > 0:
            P = []
            for k, (Wp, u) in enumerate(self.wege):
                ph = self.s_ph[k::3]; s = ((ph + (ta - 410.0) * 0.045) % 1.0); s = np.where(s < 0.5, s * 2, 2 - s * 2) * u[-1]                     # hin und zurueck
                q = np.stack([np.interp(s, u, Wp[:, j]) for j in range(3)], 1); q[:, :2] += np.random.default_rng(k).normal(0, 1.4, (len(q), 2)); q[:, 2] += 2.0; P.append(q)
            self.strom.draw(np.concatenate(P), 1.5 * a, BERN, emis=a)
        Wt.schluss(cam, t)

        o = Overlay(cam)
        if L is not None:
            pk3 = (pv[0], pv[1], pv[2] + 3.6)
            if aF > 0: KG.lupe(o, L, (1500, 600), 190, o.cam.px(pk3), aF, AMBER, "A PILGRIM FAMILY", "days on the road to offer a sacrifice", seite="u")
            elif aW > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(0, 0, 2.0)), aW, AMBER, "MONEY CHANGERS", None, seite="u")
            elif aL > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(-3.6, 1.6, 1.5)), aL, AMBER, "A LAMB", "the Passover sacrifice", seite="u")
            elif aT > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(-6.6, 1.2, 1.6)), aT, AMBER, "TWO DOVES", "the offering of the poor", seite="u")
            elif aK > 0: KG.lupe(o, L, (420, 560), 185, o.cam.px((Wt.kp[0], Wt.kp[1], Wt.kp[2] + 2)), aK, AMBER, "CAIAPHAS", "high priest", seite="u")
        g0 = self.g0; KG.schild(o, (g0[0] + 17, g0[1] + 2, HOF + 14), "EAST GATE", pulse(ta, 328.3, 333.4, 0.4, 0.5), dx=-110, dy=-90, size=26)
        KG.tafel(o, "THANKS  ·  FORGIVENESS", "the two great reasons for a sacrifice", pulse(ta, 345.6, 349.6, 0.4, 0.4))
        self.karte(o, ta)
        KG.schild(o, self.p_hof if ta >= 373 else self.p_markt, "COURT OF THE GENTILES", pulse(ta, 355.6, 359.0, 0.4, 0.4), dx=-120, dy=-150, size=30, fill=AMBER, sub="open to everyone" if ta >= 357.2 else None)
        KG.tafel(o, "TYRIAN SILVER", "the coin the temple accepts  ·  everything else is changed here", pulse(ta, 361.4, 366.9, 0.4, 0.4))
        KG.schild(o, self.p_hof, "COURT OF THE GENTILES", pulse(ta, 375.0, 380.6, 0.4, 0.5), dx=110, dy=120, size=26, fill=AMBER, sub="open to everyone")
        KG.schild(o, self.p_soreg, "THE BARRIER", pulse(ta, 378.5, 388.6, 0.4, 0.5), dx=90, dy=150, size=28, fill=AMBER, sub="Jews only beyond this line")
        self.warntafel(o, ta)
        KG.schild(o, self.p_frau, "COURT OF THE WOMEN", pulse(ta, 389.2, 396.6, 0.4, 0.5), dx=120, dy=170, size=28, fill=AMBER)
        KG.schild(o, self.p_alt, "THE ALTAR", pulse(ta, 394.2, 407.6, 0.4, 0.6), dx=-130, dy=-150, size=32, fill=AMBER, sub="priests only" if ta >= 396.7 else None)
        KG.tafel(o, "PASSOVER NIGHT", "the lamb is eaten at home, in memory of the exodus from Egypt", pulse(ta, 409.6, 415.8, 0.4, 0.4))
        KG.schild(o, self.p_front, "THE SANCTUARY", pulse(ta, 420.6, 426.5, 0.5, 0.5), dx=-150, dy=-120, size=32, fill=AMBER)
        self.grundriss(o, ta)
        a = pulse(ta, 434.6, 449.5, 0.4, 0.5); KG.tafel(o, "ONE DAY A YEAR", "the Day of Atonement (Yom Kippur)" if ta >= 436.4 else None, a)
        ua = ramp(ta, 420.2, 421.0); KG.uhr(o, 1, ua, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 326.3, 326.7) * (1 - ramp(ta, 453.7, 454.1)))

if __name__ == "__main__": run(Szene())
