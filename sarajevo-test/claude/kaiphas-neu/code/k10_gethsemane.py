"""k10 – Gethsemane (12:03,4–13:55,8). Donnerstagnacht: Weg durch das Osttor ins Kidrontal, der Olivenhain am Hangfuss, das Gebet,
die Fackelkette, der Fluchtweg (nicht gegangen), das Zeichen, das Schwert, die Flucht der Elf, die Festnahme.
Quellen: Mk 14,26–52; Joh 18,1–12. Angenommen (im Bild gekennzeichnet bzw. quellen/annahmen-modell.md): Lage des Hains (stadt.GETHSEMANE),
Osttor, Uhrzeiten (Drehbuch), Zahl der Fackeln. Die Entfernung der Fackeln ist der echte Gehweg (3D) im Modell.
python3 code/k10_gethsemane.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
from stadt import HOF, Rahmen
import innen
import k_gemein as KG

A0, A1 = 723.4, 835.8       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
BERN = (1.0, 0.72, 0.27); FEUER = (1.0, 0.60, 0.20); BLASS = (0.96, 0.90, 0.80)
NACHT = 0.66                # heller als k07 (Rueckmeldung: Nacht muss lesbar bleiben) – Mondlicht
PAL = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)]
JC = (0.80, 0.74, 0.62)     # Jesus' Gewand (wie KG.jesus_figur)
HELL, HELL_L = 1.8, 2.0   # Aufhellung des Nachtbilds (Hauptbild, Lupe)
NT = 26                     # Fackeln (Zahl frei: Mk 14,43 "eine Schar mit Schwertern und Stangen")

def _lin(ta, keys):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.interp(ta, T, V))

def _glatt(ta, keys, b=0.5):
    return (_lin(ta - b, keys) + 2 * _lin(ta, keys) + _lin(ta + b, keys)) / 4.0

def _az(a, b):
    """Kamera-Azimut (Grad) fuer den Blick von a nach b."""
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))

def _ang(a, b):
    """Drehwinkel (Bogenmass, fuer innen.place) fuer eine Figur bei a, die nach b schaut."""
    return math.atan2(b[1] - a[1], b[0] - a[0])

def _baeume():
    """Standorte der Oelbaeume – dieselbe Zufallsfolge wie stadt.gethsemane (seed 9); nur um die Figuren nicht in Staemme zu stellen."""
    r = np.random.default_rng(9); n = 46; ux = r.uniform(-29, 31, n * 3); uy = r.uniform(-21, 19, n * 3); keep = []
    for i in range(len(ux)):
        if (ux[i] > 12 and uy[i] > 4) or (ux[i] < -22 and abs(uy[i]) < 5): continue
        if all((ux[i] - ux[j]) ** 2 + (uy[i] - uy[j]) ** 2 > 49 for j in keep): keep.append(i)
    ux, uy = ux[keep][:n], uy[keep][:n]; rad = r.uniform(3.0, 4.4, len(ux)); return np.stack([ux, uy, rad], 1)

def junger(i, **kw):
    c = PAL[i % 6]; return KG.gewandfigur(1.64 + 0.025 * (i % 4), c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), **kw)

def liegend(i):
    g = Geo(); innen.add(g, junger(i), innen.tr(0, 0, 0.27) @ innen.ry(-math.pi / 2)); return g                  # auf dem Ruecken, Kopf bei -x

def jesus_knie(lean, nod, reach=None):
    kw = dict(h=1.70, coat=JC, legs=JC, skirt=0, collar=False, hair=(0.18, 0.13, 0.09), style="kurz", shoes=(0.42, 0.30, 0.20), kneel=True, lean=lean, nod=nod)
    if reach is not None: kw["reach"] = reach
    g = innen.figur(**kw); hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.20, 0.15, 0.11), 0.0, 14, 8), innen.tr(hd[0] + hr * 0.42 * math.cos(lean), hd[1], hd[2] - hr * 0.62) @ innen.sc(hr * 0.62, hr * 0.74, hr * 0.62))
    return g

def wache(fackel=True, **kw):
    """Diener der Hohepriester / Tempelwache: gedecktes Braun, Kopftuch – bewusst NICHT roemisch rot. Mit Fackel oder Knueppel in der Rechten."""
    hand = (0.30, -0.27, 1.12); g = KG.gewandfigur(1.72, (0.50, 0.42, 0.30), kopf=(0.64, 0.58, 0.46), bart=(0.20, 0.16, 0.12), guertel=(0.26, 0.20, 0.14), reach=(None, hand), **kw)
    if fackel:
        innen.limb(g, (hand[0], hand[1], hand[2] - 0.25), (hand[0] + 0.05, hand[1], hand[2] + 0.75), 0.022, 0.030, (0.30, 0.22, 0.14))
        g.sphere((hand[0] + 0.05, hand[1], hand[2] + 0.86), 0.11, (1.0, 0.62, 0.22), 5.0, 10, 6); g.sphere((hand[0] + 0.05, hand[1], hand[2] + 1.0), 0.065, (1.0, 0.80, 0.40), 6.0, 8, 5)
    else: innen.limb(g, (hand[0], hand[1], hand[2] - 0.12), (hand[0] + 0.12, hand[1], hand[2] + 0.62), 0.024, 0.040, (0.34, 0.25, 0.16))
    return g

class Szene:
    name = "k10"; DUR = A1 - A0; out = "k10_gethsemane.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G; T = Wt.T
        self.gh = lambda x, y: float(G.h(x, y))
        self.Rg = Rg = Rahmen(stadt.GETHSEMANE, 0.18); self.B3 = _baeume(); B = self.B3[:, :2]; self.B = B; self._lb = {}
        # freier Platz fuer die Gruppe (moeglichst weit von Staemmen), tief im Hain
        best = None
        for ux in np.arange(2.0, 11.01, 0.5):
            for uy in np.arange(-4.0, 3.01, 0.5):
                d = float(np.min(np.hypot(B[:, 0] - ux, B[:, 1] - uy)))
                if best is None or d > best[0]: best = (d, ux, uy)
        self.gl = gl = np.array(best[1:]); P2 = lambda a, b: np.array(Rg.P(a, b), float)
        self.gs = gs = P2(*gl); self.ein = ein = P2(-32.0, 0.0)
        bj = None
        for ux in np.arange(-21.0, -11.99, 0.5):                                                                # Platz der Festnahme: freie Stelle zwischen Pforte und Gruppe ("Steht auf, lasst uns gehen", Mk 14,42)
            for uy in np.arange(-3.0, 3.01, 0.5):
                d = float(np.min(np.hypot(B[:, 0] - ux, B[:, 1] - uy)))
                if bj is None or d > bj[0]: bj = (d, ux, uy)
        self.je_l = gl + (4.2, 1.0); self.jw_l = np.array(bj[1:]); self.js_l = np.array([15.5, 6.0])           # Jesus: oestlich der Gruppe / westlich (zur Pforte) / Gebetsplatz (Lichtung)
        self.je, self.jw, self.js = P2(*self.je_l), P2(*self.jw_l), P2(*self.js_l)
        # elf Plaetze im lockeren Kreis; von Staemmen weggerueckt
        r = np.random.default_rng(4); L = []
        for i in range(11):
            w = i * 2 * math.pi / 11 + r.uniform(-0.15, 0.15); rad = 2.1 + 1.5 * (i % 2) + r.uniform(0, 0.4); p = gl + (rad * math.cos(w), rad * math.sin(w) * 0.85)
            for _ in range(4):
                dv = p - B; dd = np.hypot(dv[:, 0], dv[:, 1]); k = int(np.argmin(dd))
                if dd[k] < 2.5: p = B[k] + dv[k] / max(dd[k], 1e-3) * 2.6
            L.append(p)
        self.gp_l = np.array(L); self.gp = np.array([P2(*p) for p in L]); self.gz = np.array([self.gh(*p) for p in self.gp])
        self.gang = np.array([_ang(p, gs) + r.uniform(-0.5, 0.5) for p in self.gp]); self.gart = np.array([0, 1, 0, 2, 1, 0, 2, 0, 1, 2, 0])    # Schlafhaltung: 0 sitzend zusammengesunken, 1 liegend, 2 sitzend
        # Weg: Hof – Osttor – Kidron – Pforte – Gruppe (Ende = jw). u = Laenge im Grundriss, d3 = echter Gehweg (mit Gefaelle)
        Lw = [T.P(150, -12), T.P(197, -12), (209.6, -6.5)] + list(stadt.WEGE[0][1:5]) + [tuple(ein), tuple(P2(-27.0, 0.0)), tuple(self.jw)]
        Pw, u = KG.weg(Lw, 1.5); s_tor = float(u[np.argmin(np.hypot(Pw[:, 0] - 209.6, Pw[:, 1] + 6.5))])
        z = np.where(u <= s_tor + 0.5, float(HOF), G.h(Pw[:, 0], Pw[:, 1])); k = np.ones(9) / 9; zz = np.convolve(np.pad(z, 4, "edge"), k, "valid"); z = np.where(u <= s_tor + 6, z, zz)
        self.wp = np.stack([Pw[:, 0], Pw[:, 1], z], 1); self.wu = u; self.s_tor = s_tor; self.s_end = float(u[-1])
        self.s_ein = float(u[np.argmin(np.hypot(Pw[:, 0] - ein[0], Pw[:, 1] - ein[1]))])
        self.d3 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.wp, axis=0), axis=1))]); self.d_tor = float(self.d3[-1] - np.interp(s_tor, u, self.d3))
        self.off = float(np.hypot(*(self.je - self.jw)))                                                         # Jesus steht bis 790 oestlich der Gruppe: so viel weiter weg
        dt = self.d_tor
        self.dkeys = [(771.6, dt + 26), (773.4, dt), (778.3, min(dt - 5.0, 300.0 - self.off)), (781.0, 200.0 - self.off), (796.8, 7.5), (900.0, 7.5)]
        Lb = self.wp.copy(); Lb[:, 2] += 1.2; self.l_weg = R.lines(Lb)
        # "his way home": weiter ueber den Huegel nach Bethanien (nur Linie) · Fluchtweg: 15 min bergauf = rund 900 m (4 km/h bergauf: Annahme)
        Lh, uh = KG.weg([tuple(ein)] + list(stadt.WEGE[0][5:10]), 6.0); Lh = np.column_stack([Lh, G.h(Lh[:, 0], Lh[:, 1]) + 2.5]); self.l_heim = R.lines(Lh)
        Lf, uf = KG.weg([tuple(self.jw), tuple(P2(34.0, 20.0)), (440, 205)] + list(stadt.WEGE[0][7:12]), 6.0); kf = uf <= 900.0; Lf = Lf[kf]
        Lf = np.column_stack([Lf, G.h(Lf[:, 0], Lf[:, 1]) + 3.0]); self.l_flucht = R.lines(Lf); self.fl = Lf; self.fl_ende = tuple(Lf[-1]); self.fl_kamm = (560.0, 175.0, self.gh(560, 175) + 8)
        self.l_gj = R.lines(KG.bogen((*self.je, self.gh(*self.je) + 1.5), (*self.js, self.gh(*self.js) + 1.5), 3.0, 24))
        # Marken
        self.p_bl = KG.Punkte(Wt, 13); self.p_fk = KG.Punkte(Wt, NT + 2, emi=4.0); self.p_x = KG.Punkte(Wt, 4); self.p_sp = KG.Punkte(Wt, 80)
        self.tor = (209.6, -6.5, HOF + 3.0); self.tal = (300.0, 80.0, self.gh(300, 80) + 4); self.hain = (*stadt.GETHSEMANE, self.gh(*stadt.GETHSEMANE) + 9)
        # Figuren
        self.g_j = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph)); self.m_jknie = R.mesh(jesus_knie(0.30, 0.55)); self.m_jlieg = R.mesh(jesus_knie(1.22, 0.25, reach=((0.78, 0.17, 0.10), (0.78, -0.17, 0.10))))
        self.m_jarm = R.mesh(KG.jesus_figur(reach=((0.52, 0.20, 1.28), None))); self.m_jbind = R.mesh(KG.jesus_figur(nod=0.25, reach=((0.24, 0.04, 0.92), (0.24, -0.04, 0.92))))
        self.m_steh = [R.mesh(junger(i)) for i in range(6)]; self.m_sitz = [R.mesh(junger(i, sitz=0.14, nod=0.05)) for i in range(6)]
        self.m_schlaf = [R.mesh(junger(i, sitz=0.14, lean=0.55, nod=0.75)) for i in range(6)]; self.m_lieg = [R.mesh(liegend(i)) for i in range(6)]
        self.g_lauf = [KG.Geher(Wt, (lambda i: (lambda ph: junger(i, walk=ph)))(i), n=8) for i in range(3)]
        sw = junger(0, reach=(None, (0.38, -0.22, 1.62))); innen.limb(sw, (0.38, -0.22, 1.60), (0.62, -0.22, 2.12), 0.022, 0.012, (0.72, 0.74, 0.78)); self.m_schwert = R.mesh(sw)
        sw = junger(0, reach=(None, (0.42, -0.20, 0.86))); innen.limb(sw, (0.42, -0.20, 0.86), (0.86, -0.20, 0.62), 0.022, 0.012, (0.72, 0.74, 0.78)); self.m_schwert2 = R.mesh(sw)
        self.g_judas = KG.Geher(Wt, lambda ph: KG.gewandfigur(1.70, (0.56, 0.47, 0.36), bart=(0.16, 0.12, 0.09), guertel=(0.30, 0.22, 0.16), walk=ph), n=8)
        self.m_wf = R.mesh(wache(True)); self.m_wk = R.mesh(wache(False)); self.m_knecht = R.mesh(wache(False, lean=-0.16, turn=0.5)); kn = KG.gewandfigur(1.72, (0.50, 0.42, 0.30), kopf=(0.64, 0.58, 0.46), bart=(0.20, 0.16, 0.12), guertel=(0.26, 0.20, 0.14), lean=-0.22, nod=0.2, reach=(None, (0.06, -0.13, 1.60)))
        self.m_knecht2 = R.mesh(kn)
        # Flucht: Richtungen im Gartenrahmen (nach Osten/Norden/Sueden – weg von der Pforte), Reichweite, Verloeschen
        r = np.random.default_rng(12); self.fw = Rg.a + np.linspace(-1.75, 1.75, 11)[r.permutation(11)]; self.fr = r.uniform(75, 135, 11); self.ft0 = 813.4 + 0.13 * np.arange(11); self.ftd = 828.7 + 0.19 * r.permutation(11)
        self.tj = r.uniform(-0.8, 0.8, NT); self.tph = r.uniform(0, 6.28, NT)
        self.wd = _ang(self.jw, ein); self.ring0 = self.wd; az = math.radians(90.0 - math.degrees(self.wd) + 62); self._auge = None; self._warm = 0.0; self.ring0 = math.atan2(math.cos(az), math.sin(az))   # Ring bleibt zur Lupenkamera hin offen
        self.hinten = np.array([P2(self.jw_l[0] + 2.2 + 1.3 * (i % 3), self.jw_l[1] + (i - 5) * 1.05) for i in range(11)])
        self._x = 0                                                                             # Richtung Gruppe -> Pforte (Westen)

    # ------------------------------------------------------------------ Bewegungen
    def ort(self, s):
        s = float(np.clip(s, 0, self.s_end)); return np.array([np.interp(s, self.wu, self.wp[:, k]) for k in range(3)])

    def ort_ang(self, s):
        a = self.ort(s - 0.8); b = self.ort(s + 0.8); return math.atan2(b[1] - a[1], b[0] - a[0])

    def s_von_d(self, d):
        """Wegstelle (Grundriss-Laenge), von der es noch d Meter Gehweg bis zum Wegende sind."""
        return float(np.interp(self.d3[-1] - d, self.d3, self.wu))

    def s_gruppe(self, ta):
        return _glatt(ta, [(724.9, self.s_tor - 60.0), (728.4, self.s_tor), (739.6, self.s_ein), (742.4, self.s_end)], 0.4)

    def jesus(self, ta):
        """(x, y, z, ang, art, strecke); art: steh | geh | knie | lieg | arm | bind"""
        je, jw, js = self.je, self.jw, self.js
        def aufw(a, b, u, art="geh"):
            p = a + (b - a) * u; return (p[0], p[1], self.gh(*p), _ang(a, b), art if 0.0 < u < 1.0 else "steh", float(np.hypot(*(b - a))) * u)
        if ta < 753.9: return (*je, self.gh(*je), _ang(je, self.gs), "steh", 0.0)
        if ta < 755.6: return aufw(je, js, ease(ramp(ta, 753.9, 755.6)) if False else ramp(ta, 753.9, 755.6))
        if ta < 763.9:
            art = "knie" if (ta < 756.3 or ta > 763.3) else "lieg"; return (*js, self.gh(*js), _ang(je, js), art, 0.0)
        if ta < 765.2: return aufw(js, je, ramp(ta, 763.9, 765.2))
        if ta < 790.2: return (*je, self.gh(*je), _ang(je, self.gs) if ta < 768.5 else self.wd, "steh", 0.0)
        if ta < 797.4:                                                                                           # er geht um die Schlafenden herum und nach vorn, den Fackeln entgegen
            m = np.array(self.Rg.P(self.gl[0], self.gl[1] - 5.4))
            return aufw(je, m, ramp(ta, 790.2, 792.4)) if ta < 792.4 else aufw(m, jw, ramp(ta, 792.4, 797.4))
        art = "arm" if 811.6 < ta < 813.3 else ("bind" if ta > 832.9 else "steh")
        return (*jw, self.gh(*jw), self.wd + (0.55 if art == "arm" else 0.0), art, 0.0)

    def fackeln(self, ta):
        """Orte (n, 3; Fuss), Blickwinkel, sichtbar (0..1) der Wachen/Fackeln."""
        d = _glatt(ta, self.dkeys, 0.35); sh = self.s_von_d(d); jw = self.jw; P = np.zeros((NT, 3)); A = np.zeros(NT); V = np.zeros(NT)
        u1 = ease(ramp(ta, 796.2, 800.0)); u2 = ease(ramp(ta, 815.0, 831.5))
        for i in range(NT):
            s = sh - 2.3 * i; V[i] = ramp(s, self.s_tor - 14.0, self.s_tor - 6.0); p = self.ort(s); a = self.ort_ang(s)
            p[0] += -math.sin(a) * self.tj[i]; p[1] += math.cos(a) * self.tj[i]
            if u1 > 0:                                                                                           # am Ziel: Bogen vor der Gruppe, spaeter Ring um den Einen
                sp = math.radians(105 + 180 * u2); rad = (6.2 + 1.7 * (i % 3)) * (1 - u2) + (4.6 + 1.5 * (i % 2)) * u2; w0 = self.wd + (((self.ring0 - self.wd + math.pi) % (2 * math.pi)) - math.pi) * u2
                w = w0 + sp * ((i * 7 % NT) / (NT - 1) - 0.5); q = np.array([jw[0] + rad * math.cos(w), jw[1] + rad * math.sin(w)])
                k = (i * 5 % NT) / NT; ui = ease(np.clip((u1 * 1.6 - 0.6 * k), 0, 1)); p[:2] = p[:2] + (q - p[:2]) * ui; a = a + (((w + math.pi) - a + math.pi) % (2 * math.pi) - math.pi) * ui
            if u1 <= 0 or True: p[2] = self.gh(p[0], p[1]) if s > self.s_tor + 6 or u1 > 0 else p[2]
            P[i] = p; A[i] = a
        return P, A, V, d

    def junger_stand(self, ta):
        """Je Juenger: (art, x, y, z, ang, strecke, sicht) – art: sitz | schlaf | lieg | steh | lauf | weg"""
        out = []
        for i in range(11):
            x, y = self.gp[i]; z = self.gz[i]; a = self.gang[i]
            if ta < 759.2 + 0.35 * i: art = "sitz"
            elif ta < 790.9 + 0.24 * i: art = ("schlaf", "lieg", "schlaf")[self.gart[i]]
            elif ta < self.ft0[i]:                                                                              # sie stehen auf und folgen ihm nach vorn, bleiben hinter ihm
                q = self.hinten[i]; u = ramp(ta, 793.9 + 0.12 * i, 798.2 + 0.12 * i); art = "lauf" if 0.0 < u < 1.0 else "steh"; d_ = q - self.gp[i]
                x, y = self.gp[i] + d_ * u; z = self.gh(x, y); a = math.atan2(d_[1], d_[0]) if art == "lauf" else self.wd + 0.25 * math.sin(i * 2.1)
                out.append((art, x, y, z, a, float(np.hypot(*d_)) * u / 0.55, 1.0)); continue
            else:
                dt = ta - self.ft0[i]; rr = min(6.5 * dt, self.fr[i]); w = self.fw[i]; x, y = self.hinten[i]; x += rr * math.cos(w); y += rr * math.sin(w); z = self.gh(x, y)
                out.append(("lauf" if rr < self.fr[i] - 0.1 else "weg", x, y, z, w, rr, float(1.0 - ramp(ta, self.ftd[i], self.ftd[i] + 0.3)))); continue
            out.append((art, x, y, z, a, 0.0, 1.0))
        return out

    def petrus(self, ta):
        """Der mit dem Schwert (Joh 18,10: Petrus) – Juenger 0 tritt vor. Rueckgabe (x, y, z, ang, netz) oder None."""
        if not (804.4 <= ta < self.ft0[0]): return None
        c, s = math.cos(self.wd), math.sin(self.wd); p = self.jw + np.array([c * 1.9 - s * 1.7, s * 1.9 + c * 1.7])
        return (p[0], p[1], self.gh(*p), self.wd - 0.25, self.m_schwert if ta < 806.9 else self.m_schwert2)

    def knecht(self):
        c, s = math.cos(self.wd), math.sin(self.wd); p = self.jw + np.array([c * 3.0 - s * 1.6, s * 3.0 + c * 1.6]); return (p[0], p[1], self.gh(*p), self.wd + math.pi + 0.3)

    def judas(self, ta):
        if ta < 799.6 or ta > 813.6: return None
        c, s = math.cos(self.wd), math.sin(self.wd); a = self.jw + np.array([c * 5.6, s * 5.6]); b = self.jw + np.array([c * 0.62, s * 0.62]); e = self.jw + np.array([c * 2.6 + s * 2.4, s * 2.6 - c * 2.4])
        if ta < 803.3: u = ramp(ta, 800.0, 802.6); p = a + (b - a) * u; return (p[0], p[1], self.gh(*p), self.wd + math.pi, 0.0 < u < 1.0, 5.0 * u)
        u = ramp(ta, 804.3, 805.6); p = b + (e - b) * u; return (p[0], p[1], self.gh(*p), self.wd + math.pi if u <= 0 else _ang(b, e) if u < 1 else self.wd + math.pi, 0.0 < u < 1.0, 3.5 * u)

    # ------------------------------------------------------------------ Figuren zeichnen (Hauptbild nah und Lupe)
    def figuren(self, ta, hell, f=1.0, wachen=True):
        R = self.R; hell(f); w = self._warm; gl = (0.20 * w, 0.10 * w, 0.025 * w); au = self._auge                 # Fackelschein: warm auf den Figuren (nur Lupe)
        nahe = lambda x, y: au is not None and math.hypot(x - au[0], y - au[1]) < 1.9                             # niemand steht der Lupenkamera vor der Linse
        jx, jy, jz, ja, art, st = self.jesus(ta)
        if art in ("steh", "geh"): self.g_j.draw(jx, jy, jz, ja, st, stehend=(art == "steh"), glow=gl)
        else: R.draw({"knie": self.m_jknie, "lieg": self.m_jlieg, "arm": self.m_jarm, "bind": self.m_jbind}[art], M=innen.place(jx, jy, jz, ja), glow=gl)
        pt = self.petrus(ta)
        for i, (art, x, y, z, a, st, v) in enumerate(self.junger_stand(ta)):
            if i == 0 and pt is not None: R.draw(pt[4], M=innen.place(*pt[:4]), glow=gl); continue
            if nahe(x, y): continue
            if art == "lauf":
                if st < 60.0: self.g_lauf[i % 3].draw(x, y, z, a, st * 0.55, glow=gl)
            elif art != "weg": R.draw({"sitz": self.m_sitz, "schlaf": self.m_schlaf, "lieg": self.m_lieg, "steh": self.m_steh}[art][i % 6], M=innen.place(x, y, z, a), glow=gl)
        ju = self.judas(ta)
        if ju is not None: self.g_judas.draw(ju[0], ju[1], ju[2], ju[3], ju[5], stehend=not ju[4], glow=gl)
        if wachen and ta > 771.0:
            P, A, V, d = self.fackeln(ta); hell(f * 1.15); kx = self.knecht(); gw = (0.30 * w, 0.15 * w, 0.04 * w)
            for i in range(NT):
                if V[i] < 0.5 or nahe(P[i, 0], P[i, 1]): continue
                if i == 1 and ta > 803.5: R.draw(self.m_knecht if ta < 806.9 else self.m_knecht2, M=innen.place(*kx), glow=gw); continue
                R.draw(self.m_wf if i % 3 != 2 else self.m_wk, M=innen.place(P[i, 0], P[i, 1], P[i, 2], A[i]), glow=gw)
        hell(1.0)

    # ------------------------------------------------------------------ Kamera
    def welt(self, cam, f=1.0, lupe=None):
        """Die Nachtstadt OHNE Tagesmenge und ohne Pilger auf den Wegen (es ist nach zehn), um f aufgehellt (Mondlicht – das Bild muss lesbar sein).
        lupe = Schluessel: statt des Baum-Netzes der Stadt nur die Oelbaeume des Hains, die NICHT zwischen Kamera und Figuren stehen."""
        R = self.R; Wt = self.W; S = self.S; KG.licht_misch(R, NACHT)
        for k_ in ("sunCol", "skyCol", "gndCol"): R.env[k_] = tuple(v * f for v in R.env[k_])
        Wt.e0 = dict(R.env); R.begin(cam, fog=0.00016)
        if lupe is None: S.draw(volk=0.0, rauch=0.0, nacht=NACHT); R.draw(S.m_sold)
        else:
            R.draw(S.m_gel); R.stein = 1.0; R.draw(S.m_bau); R.stein = 0.0; R.draw(S.m_haus); R.draw(S.m_licht, emis=NACHT); R.draw(self.lupenbaeume(lupe, cam))
        return Wt.hell

    def lupenbaeume(self, key, cam):
        """Oelbaeume des Hains fuer eine Lupe (feste Kamera): alle, deren Krone nicht in der Sichtlinie Auge -> Ziel (und kurz dahinter) haengt."""
        if key not in self._lb:
            e = np.array(cam.eye[:2]); z = np.array(cam.target[:2]); d = z - e; L = float(np.hypot(*d)); d /= L; g = Geo(); r = np.random.default_rng(3); n = 0
            for (ux, uy, rad) in self.B3:
                x, y = self.Rg.P(ux, uy); v = np.array([x, y]) - e; u = float(np.clip(v @ d, 0.0, L + 3.0)); q = float(np.hypot(*(v - d * u)))
                if q < rad + 2.2 + 0.15 * u or float(np.hypot(*v)) < rad + 3.5: continue                                                             # Krone ragte ins Bild / ueber die Figuren
                zz = self.gh(x, y); c = np.array([0.40, 0.46, 0.36]) * (0.85 + 0.25 * r.random()); n += 1
                stadt.kisten(g, x, y, 0.55, 0.45, r.uniform(0, 3), zz - 1, zz + 1.6, (0.30, 0.25, 0.20)); stadt.kisten(g, x + 0.2, y - 0.15, 0.4, 0.5, r.uniform(0, 3), zz + 1.2, zz + 2.6, (0.33, 0.27, 0.21))
                stadt.kugeln(g, np.array([x, x + 1.4, x - 1.2]), np.array([y, y + 0.8, y - 1.0]), np.array([zz + 3.6, zz + 3.0, zz + 3.2]), np.array([rad, rad * 0.6, rad * 0.55]), np.array([rad * 0.55, rad * 0.4, rad * 0.4]), np.tile(c, (3, 1)).astype(np.float32))
            self._lb[key] = self.R.mesh(g)
        return self._lb[key]

    def lupenbild(self, Lp, ta):
        from PIL import Image
        cam = Lp[1]; self._auge = np.array(cam.eye[:2]); self._warm = ramp(ta, 794.5, 798.0)
        hell = self.welt(cam, HELL_L, lupe=Lp[5]); self.figuren(ta, hell, 2.0); self.lichter(ta, cam, nah=True); self._auge = None; self._warm = 0.0
        a = self.R.end(None, bloom=0.4, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def kamera(self, ta):
        g = self.hain; gs = (*self.gs, self.gh(*self.gs) + 1.5); gz = gs[2]
        K3 = (gs[0] + 3, gs[1] + 1, gz, 84, 296, 36, 34); jw = self.jw; K6 = (jw[0] + 5, jw[1] + 1, gz, 84, 292, 37, 34)
        return KG.fahrt([(723.4, (300, 66, 8, 560, 244, 22, 38)), (733.0, (320, 85, 8, 470, 246, 22, 38)), (738.5, (375, 125, gz, 260, 250, 28, 36)), (744.5, (g[0] - 6, g[1], gz, 130, 280, 34, 34)),
                         (750.5, K3), (767.0, (gs[0] + 3, gs[1] + 1, gz, 78, 290, 36, 34)),
                         (771.0, (300, 66, 8, 300, 236, 11, 40)), (781.6, (296, 64, 8, 280, 234, 11, 40)),
                         (785.4, (640, 110, 40, 1500, 250, 60, 36)), (789.4, (650, 110, 40, 1450, 250, 60, 36)),
                         (793.4, K6), (796.0, (jw[0] + 5, jw[1] + 1, gz, 82, 291, 37, 34)), (800.0, (jw[0] + 4, jw[1] + 1, gz, 80, 290, 37, 34)), (812.8, (jw[0] + 3, jw[1] + 1, gz, 74, 286, 37, 34)),
                         (816.5, (gs[0] + 10, gs[1] + 4, gz, 300, 280, 52, 34)), (829.5, (gs[0] + 10, gs[1] + 4, gz, 330, 276, 54, 34)),
                         (833.2, (self.jw[0], self.jw[1], gz, 110, 280, 38, 34)), (835.8, (self.jw[0], self.jw[1], gz, 100, 282, 38, 34))], ta)

    def lcam(self, ziel, az, dist, fov=30.0, augh=1.35, zielh=1.0):
        """Lupenkamera knapp ueber dem Boden (unter den Baumkronen): Auge augh ueber dem Gelaende AM AUGPUNKT (der Hang steigt nach Osten)."""
        a = math.radians(az); ex, ey = ziel[0] - math.sin(a) * dist, ziel[1] - math.cos(a) * dist; ez = self.gh(ex, ey) + augh; tz = self.gh(ziel[0], ziel[1]) + zielh
        return drei.Cam((ziel[0], ziel[1], tz), math.hypot(dist, ez - tz), az, math.degrees(math.atan2(ez - tz, dist)), fov)

    def frei_az(self, ziel, az0, dist, kand=(0, 12, -12, 24, -24, 36, -36, 180, 168, 192, 156, 204)):
        """Azimut nahe az0, bei dem weder das Auge noch die Sichtlinie nah an einem Stamm (Krone!) liegt."""
        Bw = np.array([self.Rg.P(*b) for b in self.B]); best = None
        for k in kand:
            a = math.radians(az0 + k); d = 1e9
            for u in (1.0, 0.8, 0.6, 0.4):
                q = (ziel[0] - math.sin(a) * dist * u, ziel[1] - math.cos(a) * dist * u); d = min(d, float(np.min(np.hypot(Bw[:, 0] - q[0], Bw[:, 1] - q[1]))) + (1.0 - u) * 1.5)
            if d > 3.3: return az0 + k
            if best is None or d > best[0]: best = (d, az0 + k)
        return best[1]

    def lupencam(self, ta):
        """Welche Lupe laeuft: (alpha, Kamera, Ankerpunkt 3D, Titel, Unterzeile, Schluessel) oder None. Feste, tiefe, nahe Kameras; die Baeume in der
        Sichtlinie werden in der Lupe weggelassen (lupenbaeume)."""
        jx, jy, jz, ja, art, st = self.jesus(ta); az_w = 90.0 - math.degrees(self.wd); c, s = math.cos(self.wd), math.sin(self.wd); an = (jx, jy, jz + 1.2)
        loc = lambda f, l: self.jw + np.array([c * f - s * l, s * f + c * l])                                    # f = Richtung Pforte, l = links davon
        a = pulse(ta, 750.6, 767.6, 0.5, 0.5)
        if a > 0:
            if ta < 753.75 or ta >= 764.7:                                                                       # A1/A3: bei den Elf (wach – spaeter schlafend)
                z = self.je + (self.gs - self.je) * 0.45; return a, self.lcam(z, _az(self.je, self.gs) + 38, 7.6, 34.0, 1.25, 0.75), an, None, None, "A1"
            return a, self.lcam(self.js, _az(self.js, self.gs) + 30, 5.8 - 0.5 * ramp(ta, 753.8, 763.0), 34.0, 0.95, 0.55), an, None, None, "A2"   # A2: das Gebet, von der Seite; hinten die Schlafenden
        a = pulse(ta, 790.0, 796.8, 0.5, 0.35)
        if a > 0: return a, self.lcam(self.gs, az_w + 40, 9.5 - 0.8 * ramp(ta, 790, 796.8), 34.0, 1.3, 0.8), an, None, None, "B"
        a = pulse(ta, 796.9, 804.5, 0.35, 0.3)
        if a > 0: return a, self.lcam(loc(0.32, 0.0), az_w + 62, 4.9 - 0.5 * ramp(ta, 796.9, 804.5), 30.0, 1.3, 1.0), an, "JUDAS" if ta > 799.9 else None, "one of the twelve", "C"   # C: das Zeichen
        a = pulse(ta, 804.6, 813.2, 0.3, 0.3)
        if a > 0: p = loc(2.45, 1.65); return a, self.lcam(p, az_w + 90, 5.0, 30.0, 1.3, 1.05), (p[0], p[1], jz + 1.2), None, None, "D"                 # D: das Schwert
        a = ramp(ta, 832.4, 832.9)
        if a > 0: return a, self.lcam(loc(0.32, 0.0), az_w + 62, 5.6 - 0.4 * ramp(ta, 832.4, 835.8), 32.0, 1.3, 1.0), an, None, None, "C"
        return None

    # ------------------------------------------------------------------ Bild
    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; cam = self.kamera(ta); kw = dict(nacht=NACHT, volk=False, kaiphas=False)
        Lp = self.lupencam(ta); L = None
        if Lp is not None: L = self.lupenbild(Lp, ta)
        hell = self.welt(cam, HELL)
        nah = cam.dist < 240
        if nah and ta > 743.0: self.figuren(ta, hell, 1.2)
        hell(1.0); self.lichter(ta, cam)
        # Linien: Weg vom Tor in den Hain (zeichnet sich mit der Gruppe) · Heimweg nach Bethanien · Gebet · Fluchtweg
        sg = self.s_gruppe(ta); a = pulse(ta, 725.0, 749.0, 0.5, 1.5)
        R.line(self.l_weg, KG.BLAU, 2.6, 0.75 * a, emis=1.8, to=max(sg, 0.0) / self.s_end, frm=max(0.0, self.s_tor - 60.0) / self.s_end, depth="vorn", vor=0.02)
        R.line(self.l_heim, KG.BLAU, 2.2, 0.55 * pulse(ta, 733.1, 738.6, 0.3, 0.6), emis=1.4, to=ease(ramp(ta, 733.1, 735.6)), dash=10.0, depth="vorn", vor=0.02)
        R.line(self.l_gj, BERN, 2.2, 0.8 * pulse(ta, 765.3, 767.7, 0.2, 0.3), emis=1.8, depth="vorn", vor=0.03)
        R.line(self.l_flucht, BERN, 3.0, 0.9 * pulse(ta, 783.0, 789.6, 0.3, 0.5), emis=2.0, to=ease(ramp(ta, 783.2, 787.4)), dash=14.0, depth="vorn", vor=0.02)
        a = pulse(ta, 771.3, 782.0, 0.4, 0.8)                                                                    # das Tor geht auf: warmer Schein in der Oeffnung
        if a > 0: self.p_x.draw(np.array([self.tor]), 5.5 * a, FEUER, emis=0.9)

        o = Overlay(cam); jx, jy, jz, ja, art, st = self.jesus(ta)
        if L is not None: KG.lupe(o, L, (1500, 620), 240, o.cam.px(Lp[2]), Lp[0], KG.BLAU_T, Lp[3], Lp[4], seite="u")
        KG.schild(o, self.tor, "EAST GATE", max(pulse(ta, 727.6, 731.2, 0.3, 0.5), pulse(ta, 770.6, 777.6, 0.4, 0.5)), dx=-90, dy=-110, size=26, sub="assumed – gate not recorded")
        KG.schild(o, self.tal, "KIDRON VALLEY", pulse(ta, 729.2, 733.6, 0.3, 0.5), dx=90, dy=90, size=26)
        KG.schild(o, self.fl_kamm, "MOUNT OF OLIVES", max(pulse(ta, 731.6, 738.2, 0.3, 0.5), pulse(ta, 783.4, 789.5, 0.4, 0.4)), dx=80, dy=-90, size=26,
                  sub="his way home: to Bethany" if ta < 760 else None)
        KG.schild(o, self.hain, "GETHSEMANE", pulse(ta, 742.3, 750.2, 0.4, 0.5), dx=-110, dy=-130, size=30, sub="olive grove · exact site not known")
        KG.tafel(o, "JUDAS KNOWS THE PLACE", None, pulse(ta, 745.5, 749.9, 0.3, 0.4)); KG.quelle(o, "JOHN 18:2", pulse(ta, 745.5, 749.9, 0.3, 0.4))
        KG.tafel(o, "‘FEAR AND ANGUISH’", None, pulse(ta, 760.9, 763.6, 0.3, 0.3)); KG.quelle(o, "MARK 14:33", pulse(ta, 757.3, 763.6, 0.3, 0.3))
        a3 = pulse(ta, 765.9, 767.7, 0.2, 0.3)                                                                   # "three times"
        if a3 > 0:
            o.plate((1424, 876, 1576, 924), 0.85 * a3)
            for i, tz in enumerate((766.3, 766.65, 767.0)): o.dot((1460 + 40 * i, 900), 9.0, AMBER if ta >= tz else TEXT_DIM, a3 * (1.0 if ta >= tz else 0.5))
            KG.quelle(o, "MARK 14:37–41", a3)
        # Entfernung der Fackelspitze zu ihm (echter Gehweg im Modell); Zeitraffer -> die Uhr laeuft mit
        P, Af, V, d = self.fackeln(ta); a = pulse(ta, 778.2, 782.6, 0.25, 0.5)
        if a > 0:
            q = (P[0, 0], P[0, 1], P[0, 2] + 3.0); KG.schild(o, q, "%d m" % (int(round((d + self.off) / 10.0)) * 10), a, dx=110, dy=-90, size=34, fill=AMBER, dot=False)
        a = pulse(ta, 786.3, 789.6, 0.3, 0.4)
        KG.schild(o, self.fl_ende, "15 MIN UPHILL", a, dx=-60, dy=-110, size=30, fill=AMBER, sub="then the desert  ·  not taken")
        KG.quelle(o, "MARK 14:42", pulse(ta, 791.4, 795.2, 0.3, 0.3))
        KG.tafel(o, "THE SIGNAL", None, pulse(ta, 798.6, 804.4, 0.3, 0.3)); KG.quelle(o, "MARK 14:44–45", pulse(ta, 798.6, 804.4, 0.3, 0.3))
        KG.quelle(o, "MARK 14:47", pulse(ta, 804.8, 809.5, 0.3, 0.2))
        KG.tafel(o, "JOHN: IT WAS PETER", "the other gospels give no name", pulse(ta, 809.7, 813.2, 0.25, 0.3)); KG.quelle(o, "JOHN 18:10", pulse(ta, 809.7, 813.2, 0.25, 0.3))
        KG.quelle(o, "MARK 14:50", pulse(ta, 813.6, 822.2, 0.3, 0.3))
        KG.tafel(o, "A YOUNG MAN ESCAPES", "leaving his clothes behind", pulse(ta, 822.7, 828.2, 0.3, 0.3)); KG.quelle(o, "MARK 14:51–52", pulse(ta, 822.7, 828.2, 0.3, 0.3))
        # die Elf und der Eine: Punktreihe, die verlischt
        a = ramp(ta, 813.4, 814.0)
        if a > 0:
            o.plate((70, 938, 500, 1000), 0.85 * a * (1 - pulse(ta, 822.5, 828.4, 0.2, 0.2)))
            aa = a * (1 - pulse(ta, 822.5, 828.4, 0.2, 0.2)); td = np.sort(self.ftd)
            for i in range(11):
                an = 1.0 - ramp(ta, td[i], td[i] + 0.25); o.dot((104 + 30 * i, 969), 7.5, KG.BLAU_T if an > 0.5 else (60, 70, 90), aa * (0.35 + 0.65 * an))
            o.dot((104 + 30 * 11 + 22, 969), 11.0, KG.BLAU_T, aa)
        if ta > 831.9: KG.schild(o, (jx, jy, jz + 2.4), "ONE IS LEFT", pulse(ta, 832.0, 835.8, 0.3, 0.0) * (1 - ramp(ta, 834.6, 835.2) * 0.0), dx=-150, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        # Uhr: Donnerstag; Uhrzeiten nach dem Drehbuch (nicht ueberliefert) – deshalb mit "≈"
        if ta < 767.6: zus = "≈ 10 PM"
        else:
            mn = 30 + int(np.clip((self.d_tor - d) / 72.0, 0, 9)) if ta > 778.3 else 30; zus = "≈ 11:%02d PM" % mn
        KG.uhr(o, 4, 1.0, zusatz=zus, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.55, thr=1.0, vig=0.35, fade=ramp(ta, A0, A0 + 0.45))

    def lichter(self, ta, cam, nah=False):
        """Leuchtende Marken: die Zwoelf (blau), die Fackeln (warm), der junge Mann (blass). Groesse waechst mit dem Kameraabstand."""
        gro = float(np.clip(cam.dist * 0.0068, 0.30, 6.5)); hz = 2.25 + gro * 0.5 + 4.2 * ramp(ta, 741.5, 744.5) * (1 - ramp(ta, 813.4, 815.0) * 0.0); jx, jy, jz, ja, art, st = self.jesus(ta)
        if ta < 744.6:                                                                                           # unterwegs: Kette auf dem Weg, sammelt sich dann am Platz
            sg = self.s_gruppe(ta); u = ease(ramp(ta, 742.6, 744.6)); Pb = []; Gb = []
            for i in range(12):
                p = self.ort(sg - 2.4 * i); w = self.ort_ang(sg - 2.4 * i); la = math.sin(i * 2.4) * 1.1; p[0] += -math.sin(w) * la; p[1] += math.cos(w) * la
                if i > 0: q = np.array([*self.gp[i - 1], self.gz[i - 1]]); p = p + (q - p) * u
                else: q = np.array([*self.je, self.gh(*self.je)]); p = p + (q - p) * u
                p[2] += hz; Pb.append(p); Gb.append(gro * (1.0 if i == 0 else 0.55) * ramp(sg - 2.4 * i, self.s_tor - 60.0, self.s_tor - 52.0))
            self.p_bl.draw(np.array(Pb), np.array(Gb), KG.BLAU, emis=0.6)
        else:
            Pb = [(jx, jy, jz + hz + (0.0 if art in ("steh", "geh", "arm", "bind") else -1.0))]; Gb = [gro * (1.0 + 0.25 * ramp(ta, 831.8, 832.6))]; bl = 1.0 if ta < 832 else 1.0
            for i, (art_, x, y, z, a, st_, v) in enumerate(self.junger_stand(ta)):
                tief = 1.0 if art_ in ("sitz", "schlaf", "lieg") else 0.0; Pb.append((x, y, z + hz - 0.9 * tief)); Gb.append(gro * (0.55 + 0.45 * ramp(ta, 813.4, 815.0)) * v * (0.75 if art_ in ("schlaf", "lieg") else 1.0))
            if ta > 813.4 and not nah:                                                                         # kurze Spuren hinter den Fliehenden
                Sp = []; Sg = []
                for k in range(1, 7):
                    for (art_, x, y, z, a, st_, v) in self.junger_stand(ta - 0.22 * k):
                        if art_ == "lauf": Sp.append((x, y, z + hz)); Sg.append(gro * 0.5 * (1 - k / 7.5) * float(1.0 - ramp(ta, 828.2, 829.0)))
                if Sp: self.p_sp.draw(np.array(Sp), np.array(Sg), KG.BLAU, emis=0.35)
            if nah: Gb = [g_ * 0.0 for g_ in Gb]                                                                 # in der Lupe sprechen die Figuren selbst
            self.p_bl.draw(np.array(Pb), np.array(Gb), KG.BLAU, emis=0.6)
        if ta > 771.0:
            P, A, V, d = self.fackeln(ta); Q = P.copy(); Q[:, 2] += 2.3 + gro * 0.3
            gf = float(np.clip(cam.dist * 0.0042, 0.16, 3.6)) * V * (1.0 + 0.22 * np.sin(ta * 11.0 + self.tph)) * (0.0 if nah else 1.0)
            self.p_fk.draw(Q, gf, FEUER, emis=1.1)
        a = pulse(ta, 822.6, 828.3, 0.3, 0.5)                                                                    # der junge Mann: gepackt (steht bei den Fackeln), reisst sich los 825,3, laeuft nach Sueden davon
        if a > 0 and not nah:
            c, s = math.cos(self.wd), math.sin(self.wd); p0 = self.jw + np.array([c * 7.5 + s * 5.0, s * 7.5 - c * 5.0]); rr = 9.0 * max(0.0, ta - 825.3); w = self.Rg.a - 1.9
            x, y = p0[0] + rr * math.cos(w), p0[1] + rr * math.sin(w); self.p_x.draw(np.array([[x, y, self.gh(x, y) + hz]]), gro * 0.6 * a, BLASS, emis=0.7)

if __name__ == "__main__": run(Szene())
