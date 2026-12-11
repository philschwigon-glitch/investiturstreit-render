"""k10 – Gethsemane (12:03,4–13:55,8). Donnerstagnacht: vom Obergemach durch die Stadt, zum Stadttor im Suedosten hinaus (stadt.WEG_GETHSEMANE –
NICHT durch den Tempel), durch das Kidrontal in den Olivenhain; das Gebet, die Schlafenden, die Fackelkette (durch dasselbe Tor), der Fluchtweg
(nicht gegangen), das Zeichen (Kuss auf die Wange), das Schwert, die Flucht der Elf, der junge Mann, die Fesselung.
Quellen: Mk 14,26–52; Joh 18,1–12. Angenommen (im Bild gekennzeichnet bzw. quellen/annahmen-modell.md): Lage des Hains (stadt.GETHSEMANE), das
Stadttor, der Weg durch die Stadt, Uhrzeiten (Drehbuch), Zahl der Fackeln, die Stellung der Figuren auf der Lichtung vor der Oelpresse.
Die Entfernung der Fackeln ist der echte Gehweg (3D) im Modell. Lupe = Hauptbild: dieselben Orte (jesus(), junger_stand(), fackeln() …) fuer beide.
Anfangskamera = Schlusskamera k09 (K_09_10), Schlusskamera = K_10_11 (ohne Abblende; k11 beginnt genau dort).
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
NACHT = 0.84                # Mondnacht, lesbar (Rueckmeldung 3)
PAL = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.50, 0.47, 0.42), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)]
PETER_C = (0.40, 0.48, 0.64)  # der mit dem Schwert: schieferblaues Gewand (Blau = Juenger) – klar von Jesus (helles Gewand) zu trennen
HELL, HELL_L = 1.7, 1.15     # Aufhellung des Nachtbilds (Hauptbild, Lupe)
NT = 26                     # Fackeltraeger/Wachen (Zahl frei: Mk 14,43 "eine Schar mit Schwertern und Stangen")
MOND = (129.3, 40.2)        # Vollmond (Pessach) gegen 22–23 Uhr im Suedosten: Schatten fallen nach Nordwesten
FLAMME = (0.35, -0.27, 1.98)  # Ort der Flamme an der Figur wache()
V_GEH = 2.7                 # Schritt der Wachen im Hain (m/s)

def _lin(ta, keys):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.interp(ta, T, V))

def _glatt(ta, keys, b=0.5):
    return (_lin(ta - b, keys) + 2 * _lin(ta, keys) + _lin(ta + b, keys)) / 4.0

def _ang(a, b):
    """Drehwinkel (Bogenmass, fuer innen.place) fuer eine Figur bei a, die nach b schaut."""
    return math.atan2(b[1] - a[1], b[0] - a[0])

def _dreh(a, b, u):
    """Winkel a nach b auf dem kurzen Weg."""
    return a + (((b - a + math.pi) % (2 * math.pi)) - math.pi) * u

def _mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))

def _baeume():
    """Standorte der Oelbaeume – dieselbe Zufallsfolge wie stadt.gethsemane (seed 9): damit niemand in einem Stamm steht und die Lupen frei bleiben."""
    r = np.random.default_rng(9); n = 46; ux = r.uniform(-29, 31, n * 3); uy = r.uniform(-21, 19, n * 3); keep = []
    for i in range(len(ux)):
        if (ux[i] > 12 and uy[i] > 4) or (ux[i] < -22 and abs(uy[i]) < 5): continue
        if all((ux[i] - ux[j]) ** 2 + (uy[i] - uy[j]) ** 2 > 49 for j in keep): keep.append(i)
    ux, uy = ux[keep][:n], uy[keep][:n]; rad = r.uniform(3.0, 4.4, len(ux)); return np.stack([ux, uy, rad], 1)

def junger(i, **kw):
    c = PAL[i % 6]; return KG.gewandfigur(1.64 + 0.025 * (i % 4), c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), guertel=tuple(x * 0.6 for x in c), **kw)

def schlaefer(i, lage):
    """Schlafend am Boden, in den Mantel gehuellt."""
    c = PAL[i % 6]; m = tuple(x * 0.62 for x in PAL[(i + 3) % 6])
    return KG.gewandfigur(1.64 + 0.025 * (i % 4), c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), mantel=m, liegend=lage)

def petrus(hand=None, klinge=None, **kw):
    """Juenger mit dem Schwert (Joh 18,10: Petrus). hand = Ort der rechten Hand (lokal), klinge = Richtung der Klinge."""
    g = KG.gewandfigur(1.72, PETER_C, bart=(0.34, 0.30, 0.27), haar=(0.30, 0.26, 0.22), guertel=(0.24, 0.22, 0.22), reach=None if hand is None else (None, tuple(hand)), **kw)
    if klinge is not None:
        h = np.asarray(g.hands[1], float); d = np.asarray(klinge, float); d = d / np.linalg.norm(d)
        innen.limb(g, h - d * 0.10, h + d * 0.04, 0.020, 0.020, (0.25, 0.18, 0.12)); innen.limb(g, h + d * 0.04 - np.array([0, 0.07, 0]), h + d * 0.04 + np.array([0, 0.07, 0]), 0.012, 0.012, (0.55, 0.50, 0.40))
        innen.limb(g, h + d * 0.05, h + d * 0.66, 0.030, 0.009, (0.82, 0.84, 0.88))
    return g

def wache(fackel=True, keule_links=False, reach=None, **kw):
    """Diener der Hohepriester / Tempelwache: gedecktes Braun, Kopftuch – bewusst NICHT roemisch rot. Fackel oder Knueppel in der Rechten
    (keule_links: Knueppel in der Linken, die Rechte frei)."""
    hand = (0.30, -0.27, 1.12); hl = (0.30, 0.27, 1.12)
    if reach is None: reach = ((hl, None) if keule_links else (None, hand))
    g = KG.gewandfigur(1.72, (0.50, 0.42, 0.30), kopf=(0.64, 0.58, 0.46), kopfart="tuch", bart=(0.20, 0.16, 0.12), guertel=(0.26, 0.20, 0.14), reach=reach, **kw)
    if keule_links: h = np.asarray(g.hands[0], float); innen.limb(g, h - (0.02, 0, 0.12), h + (0.12, 0, 0.62), 0.024, 0.040, (0.34, 0.25, 0.16)); return g
    if fackel is None: return g
    h = np.asarray(g.hands[1], float)
    if fackel:
        innen.limb(g, h - (0, 0, 0.25), h + (0.05, 0, 0.75), 0.022, 0.030, (0.30, 0.22, 0.14))
        g.sphere(tuple(h + (0.05, 0, 0.86)), 0.11, (1.0, 0.62, 0.22), 5.0, 10, 6); g.sphere(tuple(h + (0.05, 0, 1.0)), 0.065, (1.0, 0.80, 0.40), 6.0, 8, 5)
    else: innen.limb(g, h - (0, 0, 0.12), h + (0.12, 0, 0.62), 0.024, 0.040, (0.34, 0.25, 0.16))
    return g

class Folge:
    """Kleine Bewegung als Reihe von Netzen: fn(u) fuer u = 0..1 (oder geos = fertige Schluesselhaltungen). Runde 6: zwischen den Schluesselhaltungen
    wird Eckpunkt fuer Eckpunkt ueberblendet (stufenlos) – vorausgesetzt, alle Haltungen haben dasselbe Netz; sonst wie bisher die naechste Stufe."""
    def __init__(self, R, fn=None, n=6, geos=None):
        if geos is None: n = max(n, 2) * 2 - 1; geos = [fn(i / (n - 1)) for i in range(n)]
        self.R = R; self.n = len(geos); self.D = [np.asarray(g.data(), np.float32).copy() for g in geos]; self.m = [R.mesh(g) for g in geos]
        self.glatt = all(d.shape == self.D[0].shape for d in self.D); self.tmp = {}
    def netz(self, u):
        x = float(np.clip(u, 0, 1)) * (self.n - 1); k = min(int(x), self.n - 2); f = x - k
        if not self.glatt or f < 0.004 or f > 0.996: return self.m[int(round(x))]
        key = round(x, 3); m = self.tmp.get(key)
        if m is not None: return m
        if len(self.tmp) >= 4:                                                                             # alte Zwischennetze freigeben
            for alt in self.tmp.values():
                vao = alt[0]; vb = self.R._vbo.pop(id(vao), None); self.R._svao.pop(id(vao), None); vao.release()
                if vb is not None: vb.release()
            self.tmp = {}
        d = self.D[k] * (1 - f) + self.D[k + 1] * f; nn = d[:, 3:6]; d[:, 3:6] = nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
        m = self.R.mesh(innen.add(Geo(), d)); self.tmp[key] = m; return m

def _stueck(ta, keys):
    """Stueckweise weich (ease je Abschnitt) zwischen (Zeit, Wert)-Paaren."""
    if ta <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys[:-1], keys[1:]):
        if ta < t1: return v0 + (v1 - v0) * ease((ta - t0) / (t1 - t0))
    return keys[-1][1]

LAGE = ["seite", None, "ruecken", "seite", "ruecken", None, "seite", "seite", None, "ruecken", "seite"]   # Runde 6: wer sich hinlegt (None = sinkt im Sitzen zusammen)

def _liegend(i, lage, sitz_d):
    """Liegende Figur (wie in Runde 4) so gedreht und verschoben, dass das Becken dort liegt, wo es im Sitzen war, und der Kopf HINTER dem
    Sitzenden zu liegen kommt (er laesst sich nach hinten sinken): gleiche Eckpunktfolge wie die sitzende Figur -> stufenlos ueberblendbar."""
    c = PAL[i % 6]; g = KG.gewandfigur(1.64 + 0.025 * (i % 4), c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), guertel=tuple(x * 0.6 for x in c), liegend=lage)
    d = np.asarray(g.data(), np.float32).copy(); st = np.asarray(junger(i).data(), np.float32)
    if d.shape != sitz_d.shape or st.shape != d.shape: return None
    d[:, [0, 1, 3, 4]] *= -1.0; h = float(st[:, 2].max()); bk = (st[:, 2] > 0.48 * h) & (st[:, 2] < 0.58 * h)
    d[:, 0] += float(sitz_d[bk, 0].mean() - d[bk, 0].mean()); d[:, 1] += float(sitz_d[bk, 1].mean() - d[bk, 1].mean()); return innen.add(Geo(), d)

class _Teil:
    """Nur der Anfang eines Netzes in der Schattenkarte (m_bau OHNE den Hain der Stadt – den baut diese Szene selbst)."""
    def __init__(self, vao, n): self.vao = vao; self.n = int(n)
    def render(self): self.vao.render(vertices=self.n)

def _rollen(w):
    c, s_ = math.cos(w), math.sin(w); M = np.eye(4); M[1, 1] = c; M[1, 2] = -s_; M[2, 1] = s_; M[2, 2] = c; return M

NEUE_BAEUME = [(3.0, 20.6, 2.8)]   # ein junger Oelbaum an der Nordmauer (nur in dieser Szene); Runde 6: der zweite stand ueber dem neuen Platz der Acht

class Szene:
    name = "k10"; DUR = A1 - A0; out = "k10_gethsemane.mp4"

    def __init__(self):
        # Die Oelbaeume des Hains stecken im Netz m_bau der Stadt (stadt.gethsemane). Fuer die Lupen wird m_bau nur BIS zum Hain gezeichnet
        # (count=self.n_bau; danach kaeme nur noch der Ophel) und der Hain ohne Baeume (m_garten) plus die Baeume, die nicht stoeren, ergaenzt.
        # Runde 5b: Der Hain wird in dieser Szene ganz selbst gebaut (self._hain: Trockenmauer, Pforte, Pfad, Felsstufe mit Grotte, Kollergang,
        # Balkenpresse unter Schutzdach, Ritualbad, Feldsteine, Gras; dieselben Oelbaeume an denselben Orten) – in Haupt- UND Lupenbild.
        orig = stadt.gethsemane; merk = {}
        def _merk(g, G_, *a, **k): merk["n"] = sum(len(x) for x in g.p); return orig(g, G_, *a, **k)
        stadt.gethsemane = _merk
        try: self.W = Wt = KG.Welt()
        finally: stadt.gethsemane = orig
        self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G; self.n_bau = merk["n"]
        g = Geo(); stadt.ophel(g, G); self.m_ophel = R.mesh(g)
        g = Geo(); orig(g, G); self.m_orig = R.mesh(g); self._schm = None                                              # der Hain des Stadtmodells: am Anfang und am Ende (wie k09/k11), dazwischen weich ueberblendet
        # Anschluss an k09 (dessen Schlussbild): erleuchtete Fenster des Obergemachs, blaue Marke am Ende ihres Wegs, Tafel – klingen hier aus
        cx, cy = stadt.COENACULUM; zc = float(G.h(cx, cy)); ZO = zc + 4.55; g = Geo(); Rh = stadt.Rahmen(stadt.COENACULUM, -0.1); lit = (1.0, 0.72, 0.36)
        for x in (-5.0, -1.7, 1.7, 5.0):
            Rh.kiste(g, x - 0.55, -6.12, zc + 5.6, x + 0.55, -5.9, zc + 7.3, lit, 3.2); Rh.kiste(g, x - 0.55, 5.9, zc + 5.6, x + 0.55, 6.12, zc + 7.3, lit, 3.2)
        for y in (-3.0, 0.0, 3.0):
            Rh.kiste(g, 7.9, y - 0.55, zc + 5.6, 8.12, y + 0.55, zc + 7.3, lit, 3.2); Rh.kiste(g, -8.12, y - 0.55, zc + 5.6, -7.9, y + 0.55, zc + 7.3, lit, 3.2)
        self.m_fen9 = R.mesh(g)
        L9 = [(*Rh.P(-6.7, 6.35), ZO + 1.0), (*Rh.P(-6.7, 6.7), ZO + 1.0), (*Rh.P(-5.0, 6.7), ZO + 1.0), (*Rh.P(6.2, 6.7), ZO - 3.0), (*Rh.P(8.5, 6.9), ZO - 3.0)]
        for (dx, dy) in ((11, 14), (14, 30), (12, 52), (18, 80)): q = Rh.P(dx, dy); L9.append((*q, float(G.h(*q)) + 1.6))
        jw9, _u9 = KG.weg(L9, 0.5); self.l_jw9 = R.lines(jw9); self.q9 = np.array(jw9[-1], float); self.p_b9 = KG.Punkte(Wt, 2)
        # Anschluss an k11 (dessen Anfangsbild): Fackelring RING0, blaue Marke bei JW0, Flackern wie dort
        import k11_verhoer as K11
        self.r11 = np.array(K11.RING0, float); j0 = K11.JW0; self.j11 = np.array([j0[0], j0[1], float(G.h(*j0)) + 1.6]); rr = np.random.default_rng(8); rr.uniform(0, 46, 26); rr.normal(0, 0.8, 26); ph = rr.uniform(0, 6.28, 26)
        ri = np.argsort(-((self.r11[:, 0] - j0[0]) * (375.5 - j0[0]) + (self.r11[:, 1] - j0[1]) * (138.3 - j0[1]))); self.ri11 = ri; self.ph11 = np.zeros(26); self.ph11[ri] = ph; self.F11 = K11.FACKEL                                                          # der Ophel kommt in m_bau NACH dem Hain: eigenes Netz
        self.gh = lambda x, y: float(G.h(x, y))
        self.mdir = KG._richtung(*MOND); self._sd = None                                                               # Schattenkarte des Mondes: siehe mondlicht()
        self.Rg = Rg = Rahmen(stadt.GETHSEMANE, 0.18); self.ga = ga = 0.18; self.B3 = _baeume(); self.B = self.B3[:, :2]; self._lb = {}
        P2 = self.P2 = lambda a, b: np.array(Rg.P(a, b), float)
        assert np.allclose(P2(1, 0) - P2(0, 0), (math.cos(ga), math.sin(ga)), atol=1e-6)
        fr = self.frei
        # ---- Orte auf der Lichtung vor der Oelpresse (Gartenrahmen ux nach Ost-Nordost, uy nach Nord-Nordwest; baumfrei ist ux > 12, uy > 4)
        # Runde 5b (Mk 14,32–35): die Acht an der Nordmauer unter Baeumen · die Drei unter dem alten Oelbaum am Rand der Lichtung · Jesus "ein
        # wenig weiter" allein bei einem Felsblock unter dem naechsten Baum (weg von der Presse). Festnahme (jw) und Weg der Fackeln unveraendert.
        self.baum3 = np.array([9.2, 7.8]); self.mitte_l = np.array([17.9, 10.6])
        self.je_l = np.array([19.8, 8.6]); self.js_l = np.array([22.0, -4.6]); self.jw_l = np.array([16.8, 9.0])      # bei den Drei / Gebet / Festnahme
        self.fb_l = np.array([20.55, -4.95])                                                                           # der Felsblock, vor dem er kniet
        self.je, self.js, self.jw = P2(*self.je_l), P2(*self.js_l), P2(*self.jw_l)
        self.wdg = math.radians(192.0); self.wd = self.wdg + ga                                                         # wohin er den Fackeln entgegensieht (Richtung des Wegs)
        self.fv = np.array([math.cos(self.wd), math.sin(self.wd)]); self.lv = np.array([-self.fv[1], self.fv[0]])       # f = den Wachen entgegen, l = links davon (Sueden)
        self.loc = lambda f, l: self.jw + self.fv * f + self.lv * l
        # die Elf: im Bogen noerdlich und westlich von ihm, Fuesse zur Mitte; schlafend liegen sie strahlenfoermig (Kopf aussen)
        r = np.random.default_rng(4); L = []; A = []
        # Runde 6 (Mk 14,32–35; Lk 22,41): alles in EINEM Bild. Die ACHT lagern als lockere Gruppe am Nordwestrand der Lichtung, gleich dort, wo der Weg
        # vom Eingang auf die Lichtung tritt; die DREI rund 7 m weiter zu ihm hin; er betet rund 15 m ("einen Steinwurf") weiter suedlich am Felsblock.
        ACHT = [(12.2, 15.6), (14.8, 15.5), (17.2, 15.7), (13.5, 17.6), (16.1, 17.5), (12.2, 19.5), (14.9, 19.4), (17.4, 19.5)]
        # Runde 5 (Mk 14,32–33): die DREI (Petrus = 0, Jakobus, Johannes) bleiben bei ihm auf der Lichtung; die ACHT sitzen fuer sich,
        # 6–9 m weiter noerdlich unter den Baeumen, abseits des Wegs der Fackeln (Annahme: die Quellen sagen nur "setzt euch hierher"). Alle elf sind danach bei der Festnahme bei ihm.
        mauer_n = lambda ux: 26.0 - (ux + 30.0) * 4.0 / 66.0                                                           # Nordmauer im Gartenrahmen
        for i in range(11):
            if i < 3:                                                                                                  # am Rand der Krone des alten Baums (darunter saehe sie die Kamera von oben nicht), Gesicht zu ihm
                p = np.array([(17.8, 11.6), (18.9, 10.2), (17.0, 9.9)][i]) + r.uniform(-0.1, 0.1, 2); d_ = self.js_l - p; th = math.atan2(d_[1], d_[0]) + math.pi + r.uniform(-0.2, 0.2)
            else:                                                                                                      # vor der Nordmauer zwischen zwei jungen Baeumen, in zwei lockeren Gruppen
                k = i - 3; r.uniform(-0.15, 0.15); p = np.array(ACHT[k]) + r.uniform(-0.12, 0.12, 2); th = math.radians(105.0 + r.uniform(-22, 22))
            L.append(p); A.append(th)
        self.gp_l = np.array(L); self.gp = np.array([P2(*p) for p in L]); self.gz = np.array([self.gh(*p) for p in self.gp]); self.gth = np.array(A) + ga       # Richtung nach aussen (Welt)
        self.gtief = r.uniform(0.62, 1.0, 11); self.groll = np.array([0.0, 0.22, -0.2, 0.26, 0.0, -0.24, 0.0, 0.28, -0.18, 0.0, 0.2])   # wie tief jeder zusammensinkt, zur Seite gekippt (an den Nachbarn / die Mauer)
        self.hinten = np.array([P2(*fr(self.jw_l - (math.cos(self.wdg) * (2.3 + 1.2 * (i % 3)) + math.sin(self.wdg) * (i - 5) * 0.95,
                                                    math.sin(self.wdg) * (2.3 + 1.2 * (i % 3)) - math.cos(self.wdg) * (i - 5) * 0.95))) for i in range(11)])
        # ---- der Weg: Obergemach – Gassen – Stadttor im Suedosten – Kidrontal – Pforte des Hains – Lichtung (Ende = jw)
        Ls = list(stadt.GASSEN[2]) + list(stadt.GASSEN[1][::-1][2:]) + [(-90, -330), (40, -250), (100, -268)] + list(stadt.WEG_GETHSEMANE)
        Lh = [(-32.0, 0.0), (-24.0, 0.0), (-14.0, 1.5), (-4.0, 4.0), (5.0, 9.5), (9.5, 11.6), (13.5, 10.6), tuple(self.jw_l)]; H = np.array(Lh, float)
        Hd, _ = KG.weg(H, 1.0)
        for _k in range(3): Hd = np.array([Hd[0]] + [self._weg_frei(p) for p in Hd[1:-1]] + [Hd[-1]]); Hd[1:-1] = (Hd[:-2] + 2 * Hd[1:-1] + Hd[2:]) / 4
        Lw = Ls + [tuple(P2(*p)) for p in Hd]
        Pw, u = KG.weg(Lw, 1.0); zr = np.asarray(stadt.weg_h(G, Pw[:, 0], Pw[:, 1]), float); k = np.ones(9) / 9; z = np.convolve(np.pad(zr, 4, "edge"), k, "valid")
        self.wp = np.stack([Pw[:, 0], Pw[:, 1], z], 1); self.wu = u; self.s_end = float(u[-1])
        nah_ = lambda q: float(u[np.argmin(np.hypot(Pw[:, 0] - q[0], Pw[:, 1] - q[1]))])
        self.tor2 = np.array(stadt.WEG_GETHSEMANE[1]); self.s_tor = nah_(self.tor2); self.ein = P2(-32.0, 0.0); self.s_ein = nah_(self.ein); self.s_tal = nah_((300.0, -200.0)); self.s_tal2 = nah_((300.0, 80.0))
        self.d3 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.wp, axis=0), axis=1))]); self.d_tor = float(self.d3[-1] - np.interp(self.s_tor, u, self.d3))
        dt = self.d_tor; self.d_fan = 11.0                                                                           # ab hier schwaermen die Wachen aus
        self.dkeys = [(771.3, dt + 30), (773.2, dt), (778.6, 300.0), (781.0, 200.0), (789.2, 28.0), (808.2, 28.0 - V_GEH * 19.0), (900.0, 28.0 - V_GEH * 19.0)]
        Lb = self.wp.copy(); Lb[:, 2] += 1.2; self.l_weg = R.lines(Lb)
        # "his way home": weiter ueber den Huegel nach Bethanien (nur Linie) · Fluchtweg: 15 min bergauf = rund 900 m (4 km/h bergauf: Annahme)
        Lh2, uh = KG.weg([tuple(self.ein)] + list(stadt.WEGE[0][5:10]), 6.0); Lh2 = np.column_stack([Lh2, G.h(Lh2[:, 0], Lh2[:, 1]) + 2.5]); self.l_heim = R.lines(Lh2)
        Lf, uf = KG.weg([tuple(self.jw), tuple(P2(15.0, 21.0)), tuple(P2(24.0, 27.0)), (440, 205)] + list(stadt.WEGE[0][7:12]), 6.0); kf = uf <= 900.0; Lf = Lf[kf]
        Lf = np.column_stack([Lf, G.h(Lf[:, 0], Lf[:, 1]) + 3.0]); self.l_flucht = R.lines(Lf); self.fl_ende = tuple(Lf[-1]); self.fl_kamm = (560.0, 175.0, self.gh(560, 175) + 8)
        self._hain(Hd)
        self.l_gj = R.lines(KG.bogen((*self.je, self.gh(*self.je) + 1.5), (*self.js, self.gh(*self.js) + 1.5), 2.0, 24))
        # ---- Marken
        self.p_bl = KG.Punkte(Wt, 13); self.p_fk = KG.Punkte(Wt, NT + 2, emi=4.0); self.p_x = KG.Punkte(Wt, 4); self.p_sp = KG.Punkte(Wt, 80)
        self.tor = (*self.tor2, self.gh(*self.tor2) + 4.0); self.tal = (300.0, -60.0, self.gh(300, -60) + 4); self.hain = (*stadt.GETHSEMANE, self.gh(*stadt.GETHSEMANE) + 9)
        cx, cy = stadt.COENACULUM; self.haus = (cx, cy, self.gh(cx, cy) + 9.0)
        # ---- Figuren
        self.g_j = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph))
        # Gebet (Runde 5): ein Knie – beide Knie, Haende erhoben – auf den Fersen tief vorgebeugt, Stirn und Unterarme am Boden (Mk 14,35; Mt 26,39;
        # Lk 22,41). Kein flach liegender Koerper mehr (wirkte wie ein Gegenstand). Folgen = weiche Uebergaenge.
        HL, HR = (0.10, 0.24, 0.76), (0.10, -0.24, 0.76); J_ = KG.jesus_figur                                          # haengende Haende (wie im Stand)
        # Runde 6: EINE stufenlose Folge fuer das Gebet: Stand – auf die Fersen – Haende erhoben – vorgebeugt – tief, Stirn und Unterarme am Boden
        self.f_jbet = Folge(R, geos=[J_(reach=(HL, HR)), J_(kniend="fersen", lean=0.05, nod=0.10, reach=((0.20, 0.20, 0.62), (0.20, -0.20, 0.62))), J_(kniend="fersen", lean=0.0, nod=-0.25, reach=((0.30, 0.30, 1.10), (0.30, -0.30, 1.10))),
                                     J_(kniend="fersen", lean=0.25, nod=0.25, reach=((0.34, 0.20, 0.52), (0.34, -0.20, 0.52))), J_(kniend="fersen", lean=1.20, nod=0.60, reach=((0.74, 0.17, 0.07), (0.74, -0.17, 0.07)))])
        self.f_jweck = Folge(R, geos=[J_(reach=(None, HR)), J_(lean=0.22, nod=0.25, reach=(None, (0.50, -0.16, 0.92)))])
        self.f_jarm = Folge(R, lambda u: KG.jesus_figur(turn=-0.25 * u, reach=(None, _mix((0.10, -0.27, 0.86), (0.56, -0.20, 1.34), u))), 5)
        self.f_jbind = Folge(R, geos=[J_(reach=(HL, HR)), J_(nod=0.25, reach=((0.24, 0.045, 0.92), (0.24, -0.045, 0.92)))])
        self.m_steh = [R.mesh(junger(i)) for i in range(6)]
        # Runde 5b: Schlaf = im Sitzen zusammensinken (Folge, weich) – kein Sprung mehr in eine liegende Figur; Aufstehen ueber Zwischenlagen
        self.f_schlaf = []; self.f_wach = []                                                                           # Runde 6: je Juenger sitzen – zusammensinken – (zuruecklehnen – liegen); Aufschrecken rueckwaerts, alles stufenlos
        for i in range(11):
            gt = self.gtief[i]; t_ = i % 6; S_ = junger(t_, sitz=0.14, lean=0.10, nod=0.05); N_ = junger(t_, sitz=0.14, lean=0.10 + 0.46 * gt, nod=0.05 + 0.72 * gt)
            L_ = _liegend(t_, LAGE[i], np.asarray(S_.data(), np.float32)) if LAGE[i] else None
            if L_ is None: self.f_schlaf.append(Folge(R, geos=[S_, N_])); self.f_wach.append(Folge(R, geos=[N_, S_])); continue
            Z_ = junger(t_, sitz=0.14, lean=-0.10, nod=0.30); K_ = junger(t_, sitz=0.14, lean=-0.85, nod=0.12)
            self.f_schlaf.append(Folge(R, geos=[S_, N_, Z_, K_, L_])); self.f_wach.append(Folge(R, geos=[L_, K_, S_]))
        self.f_auf = [Folge(R, geos=[junger(i, sitz=0.14, lean=0.10, nod=0.05), junger(i, sitz=0.30, lean=0.40, nod=0.05), junger(i, lean=0.30), junger(i)]) for i in range(6)]
        self.g_lauf = [KG.Geher(Wt, (lambda i: (lambda ph: junger(i, walk=ph)))(i), n=8) for i in range(6)]
        self.g_renn = [KG.Geher(Wt, (lambda i: (lambda ph: junger(i, walk=ph, tempo="fast", lean=0.12)))(i), n=10, schritt=3.4, steh=junger(i)) for i in range(6)]
        # Petrus: geht mit gezogenem Schwert vor, holt aus, schlaegt, senkt die Klinge
        self.g_pet = KG.Geher(Wt, lambda ph: petrus((0.20, -0.30, 0.92), (0.35, 0, -0.9), walk=ph), n=8)
        self.m_pet = R.mesh(petrus())
        self.f_paus = Folge(R, lambda u: petrus(_mix((0.20, -0.30, 0.92), (0.10, -0.24, 1.98), u), _mix((0.35, 0, -0.9), (-0.45, 0, 0.9), u), lean=-0.06 * u), 5)
        self.f_phieb = Folge(R, lambda u: petrus(_mix((0.10, -0.24, 1.98), (0.66, -0.06, 1.30), u), _mix((-0.45, 0, 0.9), (0.95, 0.10, -0.30), u), lean=-0.06 + 0.24 * u), 5)
        self.f_psenk = Folge(R, lambda u: petrus(_mix((0.66, -0.06, 1.30), (0.26, -0.30, 0.88), u), _mix((0.95, 0.10, -0.30), (0.25, 0, -0.95), u), lean=0.18 * (1 - u), nod=0.25 * u, turn=0.5 * u), 4)
        # Judas: tritt heran, Hand an die Schulter, Kopf an die Wange
        jc = dict(bart=(0.16, 0.12, 0.09), guertel=(0.30, 0.22, 0.16), mantel=(0.36, 0.30, 0.24))
        self.g_judas = KG.Geher(Wt, lambda ph: KG.gewandfigur(1.70, (0.56, 0.47, 0.36), walk=ph, **jc), n=8)
        kopf_j = np.asarray(KG.jesus_figur().head, float); self.kuss_k = None
        def judas_kuss(u, self=self):
            g0 = KG.gewandfigur(1.70, (0.56, 0.47, 0.36), lean=0.20 * u, nod=0.06 * u, turn=0.55 * u, **jc); hd = np.asarray(g0.head, float)
            ziel = np.array([0.185, 0.085])                                                                   # sein Kopf: vor und (von der Kamera aus) knapp hinter Jesu Kopf – Wange an Wange
            fuss = np.array([ziel[0] + hd[0], ziel[1] + hd[1]])                                               # Judas schaut nach -f: f = fuss_f - x', l = fuss_l - y'
            if u >= 1.0: self.kuss_k = fuss
            sch = (fuss[0] - 0.02, fuss[1] + 0.20, 1.50)                                                      # Jesu rechte Schulter (kameraseitig) in Judas' Koordinaten
            return KG.gewandfigur(1.70, (0.56, 0.47, 0.36), lean=0.20 * u, nod=0.06 * u, turn=0.55 * u, reach=(_mix((0.06, 0.27, 0.86), sch, min(1.0, u * 1.25)), None), **jc)
        self.f_kuss = Folge(R, judas_kuss, 6); self.kuss0 = np.array([0.95, 0.10])
        # Wachen: gehend (Fackel / Knueppel) und stehend; der Knecht (Knueppel links, die Rechte faehrt ans Ohr); die beiden, die fesseln
        self.g_wf = KG.Geher(Wt, lambda ph: wache(True, walk=ph), n=8); self.g_wk = KG.Geher(Wt, lambda ph: wache(False, walk=ph), n=8)
        self.g_kn = KG.Geher(Wt, lambda ph: wache(keule_links=True, walk=ph), n=8)
        self.f_ohr = Folge(R, lambda u: wache(keule_links=True, reach=((0.30, 0.27, 1.12 - 0.2 * u), _mix((0.08, -0.27, 0.86), (0.07, -0.135, 1.60), min(1.0, u * 1.6))), lean=-0.20 * u, nod=0.30 * u, turn=-0.35 * u), 5)
        self.g_wl = KG.Geher(Wt, lambda ph: wache(None, reach=(None, None), walk=ph), n=8)
        self.m_bind = R.mesh(wache(None, reach=((0.46, 0.06, 0.95), (0.46, -0.06, 0.95)), nod=0.25)); self.m_halt = R.mesh(wache(None, reach=((0.40, 0.10, 1.20), (0.40, -0.12, 1.05))))
        self.m_greif = R.mesh(wache(None, reach=(None, (0.52, -0.10, 1.30)), lean=0.12))
        g = Geo(); innen.limb(g, (0, -0.06, 0.93), (0, 0.06, 0.93), 0.016, 0.016, (0.62, 0.52, 0.34)); innen.limb(g, (0.0, 0, 0.93), (0.20, 0, 0.90), 0.011, 0.011, (0.62, 0.52, 0.34)); self.m_strick = R.mesh(g)
        # der junge Mann (Mk 14,51 f.): nur ein Leinentuch; reisst sich los und laeuft nackt davon – das Tuch bleibt in der Hand der Wache
        self.m_jung = R.mesh(KG.gewandfigur(1.66, (0.90, 0.88, 0.82), bart=None, haar=(0.16, 0.12, 0.09), lean=-0.10, turn=0.5))
        hs = innen.SKIN; self.g_nackt = KG.Geher(Wt, lambda ph: innen.figur(h=1.66, coat=hs, legs=hs, skirt=0, collar=False, hair=(0.16, 0.12, 0.09), style="kurz", shoes=hs, walk=ph, tempo="fast", lean=0.12), n=10, schritt=3.4)
        g = Geo(); innen.limb(g, (0, 0, 0), (0.05, 0.03, -0.55), 0.05, 0.11, (0.90, 0.88, 0.82)); innen.limb(g, (0.05, 0.03, -0.55), (0.02, -0.04, -0.95), 0.11, 0.07, (0.86, 0.84, 0.78)); self.m_tuch = R.mesh(g)
        # ---- Wachen: Reihenfolge, Plaetze im Halbkreis (West bis Suedost – die Nordseite bleibt fuer die Kamera offen), spaeter der Ring
        r = np.random.default_rng(12); self.tj = r.uniform(-1, 1, NT); self.tph = r.uniform(0, 6.28, NT)
        ordn = [(i * 7) % NT for i in range(NT)]; S1 = np.zeros((NT, 2)); S2 = np.zeros((NT, 2))
        for i in range(NT):
            k = ordn[i] / (NT - 1); w1 = math.radians(152 + 153 * k); r1 = 5.7 + 1.45 * (i % 3) + 0.3 * self.tj[i]; S1[i] = fr(self.jw_l + r1 * np.array([math.cos(w1), math.sin(w1)]), 1.5)
            w2 = math.radians(140 + 250 * k); r2 = 4.0 + 1.3 * (i % 2) + 0.25 * self.tj[i]; S2[i] = fr(self.jw_l + r2 * np.array([math.cos(w2), math.sin(w2)]), 1.5)
        self.I_KN, self.I_GR, self.I_B1, self.I_B2 = 1, 2, 3, 5                                                       # Knecht, der den jungen Mann packt, die beiden, die fesseln
        wg = self.wdg; f_ = np.array([math.cos(wg), math.sin(wg)]); l_ = np.array([-f_[1], f_[0]])
        S1[self.I_KN] = self.jw_l + f_ * 5.4 - l_ * 1.2; S1[self.I_GR] = self.jw_l + 5.9 * np.array([math.cos(math.radians(150)), math.sin(math.radians(150))])
        S1[self.I_B1] = self.jw_l + f_ * 5.3 + l_ * 0.9; S1[self.I_B2] = self.jw_l + f_ * 5.6 + l_ * 2.6
        self.S1 = np.array([P2(*p) for p in S1]); self.S2 = np.array([P2(*p) for p in S2])
        self.fan = self.ort(self.s_von_d(self.d_fan))[:2]
        self.kn_k = self.loc(2.95, -1.3); self.pet_k = self.loc(1.75, -1.3)                                            # Knecht tritt vor / Petrus schlaegt von hier
        # ---- Flucht: Richtungen im Gartenrahmen (nach Norden/Nordosten und Suedosten – weg von den Fackeln), ueber die Trockenmauer hinweg
        wf = np.radians(np.array([58, 70, 82, 94, 106, 118, 130, 142, 64, -42, -58]))[r.permutation(11)]; self.fwg = wf; self.fw = wf + ga
        self.fr = r.uniform(80, 130, 11); self.ft0 = 813.5 + 0.14 * np.arange(11); self.ftd = 828.7 + 0.19 * r.permutation(11)
        self.ecken = np.array([(-34, -24), (34, -26), (36, 22), (-30, 26)], float); self.fmauer = np.array([self._bis_mauer(self._u(self.hinten[i]), wf[i]) for i in range(11)])
        self.jm_l = np.array([12.6, 13.4]); self.jm = P2(*self.jm_l); self.jm_w = math.radians(118.0); self.jm_mauer = self._bis_mauer(self.jm_l, self.jm_w)
        self._auge = None; self._warm = 0.0; self._nahlupe = False
        assert float(np.abs(self.r11[:, :2] - self.S2).max()) < 0.6, "RING0 in k11 passt nicht mehr zu S2"
        self.B3 = np.vstack([self.B3, NEUE_BAEUME]); self.B = self.B3[:, :2]                                         # erst jetzt: Wachen-Plaetze (S1/S2, k11!) sind ohne die neuen Baeume gerechnet

    # ------------------------------------------------------------------ der Hain (Runde 5b)
    def _hain(self, Hd):
        """Gethsemane = 'Oelkelter' (gat schemanim): ummauerter Oelgarten. Alles frei angenommen (Lage der Teile wie in stadt.gethsemane, damit
        die Totale zu k09/k11 passt): Trockenmauer mit Pforte im Westen, Trampelpfad aus Trittsteinen, Felsstufe mit Grotte im Osten, davor der
        Kollergang (rundes Becken, aufrechter Mahlstein an der Deichsel) und die Balkenpresse (Hebelbalken, Korbstapel, Steingewichte) unter
        einem Schutzdach, Ritualbad, Feldsteine, Grasbueschel, Steinkraenze um die Staemme."""
        R = self.R; G = self.G; P2 = self.P2; ga = self.ga; gh = self.gh; ki = stadt.kisten; ku = stadt.kugeln; r = np.random.default_rng(21); g = Geo()
        fels = np.array([0.72, 0.67, 0.57]); HOLZ = np.array(stadt.HOLZ, float); Rg = self.Rg; Hd = np.asarray(Hd, float)
        fl = lambda n: np.asarray(n, np.float32)
        # Mauer und Pforte
        stadt.trockenmauer(g, G, np.array([P2(-32, 4), P2(-30, 26), P2(36, 22), P2(34, -26), P2(-34, -24), P2(-33, -4)]), hoehe=1.3, dicke=0.75, r=np.random.default_rng(5), col=fels * 0.93, lagen=4)
        for sg in (-4.6, 4.6):
            px, py = P2(-32.5, sg); z = gh(px, py)
            for k in range(4): ki(g, px, py, 0.44 - 0.03 * k, 0.42 - 0.03 * k, ga + r.uniform(-0.12, 0.12), z - 0.6 if k == 0 else z + 0.55 * k, z + 0.55 * (k + 1), fels * r.uniform(0.9, 1.02))
        zt = gh(*P2(-30.5, 4.4)); Rg.kiste(g, -32.1, 4.30, zt + 0.12, -28.9, 4.42, zt + 1.45, HOLZ * 0.9)                # Torfluegel, nach innen offen
        for a_ in (-31.9, -30.5, -29.1): Rg.kiste(g, a_ - 0.07, 4.24, zt + 0.08, a_ + 0.07, 4.48, zt + 1.5, HOLZ * 0.75)
        # Trampelpfad: Trittsteine und helle, getretene Erde
        for q in Hd[::1]:
            for k in range(9):
                o = r.normal(0, 0.42, 2); x, y = P2(q[0] + o[0], q[1] + o[1]); z = gh(x, y); h_ = r.uniform(0.07, 0.2)
                ki(g, x, y, h_, h_ * r.uniform(0.6, 1.0), r.uniform(0, 3.1), z - 0.3, z + 0.02 + 0.02 * r.random(), np.array([0.62, 0.58, 0.48]) * r.uniform(0.86, 1.05))
        # Felsstufe mit Grotte (Ostseite): gebrochener Fels statt eines glatten Kastens
        gx, gy = P2(26, 14); zg = gh(gx, gy); H = stadt.Rahmen((gx, gy), ga)
        H.kiste(g, 3.3, -8.3, zg - 3, 11, 7.3, zg + 4.2, fels * 0.95)
        for y in np.arange(-8.6, 8.0, 1.75):
            x0 = 1.9 + r.uniform(0.0, 0.8); tor_ = abs(y) < 2.5; cx_, cy_ = H.P((x0 + 4.4) / 2, y + r.uniform(-0.15, 0.15))
            ki(g, cx_, cy_, (4.4 - x0) / 2, r.uniform(0.85, 1.1), ga + r.uniform(-0.2, 0.2), zg + 2.4 if tor_ else zg - 2.0, zg + r.uniform(3.1, 4.6) - (0.9 if abs(y) > 7 else 0.0), fels * r.uniform(0.86, 1.05))
        for y in np.arange(-7.4, 7.0, 2.4):
            cx_, cy_ = H.P(7.0 + r.uniform(-1.3, 1.2), y + r.uniform(-0.3, 0.3)); ki(g, cx_, cy_, r.uniform(1.6, 2.4), r.uniform(1.1, 1.5), ga + r.uniform(-0.35, 0.35), zg + 3.0, zg + r.uniform(4.6, 5.6), fels * r.uniform(0.9, 1.03))
        H.kiste(g, 1.95, -2.45, zg - 0.3, 3.4, 2.45, zg + 2.42, (0.05, 0.045, 0.045))                                     # Grottenoeffnung
        for sg in (-1, 1): cx_, cy_ = H.P(2.05, sg * 2.95); ki(g, cx_, cy_, 0.5, 0.5, ga + 0.1 * sg, zg - 1.0, zg + 2.7, fels * 1.02)
        ys = np.concatenate([r.uniform(-9.4, -3.6, 7), r.uniform(-9.6, -8.6, 2)]); xs = r.uniform(1.35, 2.3, len(ys)); bx, by = H.P(xs, ys); rx = r.uniform(0.45, 1.0, len(ys))
        ku(g, bx, by, G.h(bx, by) + rx * 0.22, rx, rx * r.uniform(0.55, 0.8, len(ys)), fl(fels[None] * r.uniform(0.85, 1.05, len(ys))[:, None]))
        # Kollergang: rundes Becken, aufrechter Mahlstein an der Deichsel um den Mittelpfosten
        px, py = H.P(-5, -1); zp = gh(px, py)
        g.revolve([(2.0, zp - 0.4), (2.0, zp + 0.55), (1.62, zp + 0.55), (1.5, zp + 0.25)], 20, fels * 1.03, center=(px, py, 0), smooth=False); g.revolve([(1.5, zp + 0.25), (0.05, zp + 0.29)], 20, (0.20, 0.19, 0.11), center=(px, py, 0), smooth=False)
        wm = ga + 2.3; n_ = np.array([math.cos(wm), math.sin(wm), 0.0]); c_ = np.array([px, py, zp + 0.27 + 0.74]) + n_ * 0.95
        innen.limb(g, c_ - n_ * 0.19, c_ + n_ * 0.19, 0.74, 0.74, tuple(fels * 1.1), seg=20); innen.limb(g, c_ - n_ * 0.21, c_ + n_ * 0.21, 0.13, 0.13, tuple(HOLZ * 0.7))
        innen.limb(g, (px, py, zp + 0.2), (px, py, zp + 1.55), 0.12, 0.10, tuple(HOLZ)); innen.limb(g, np.array([px, py, zp + 1.03]) - n_ * 0.3, np.array([px, py, zp + 0.98]) + n_ * 2.75, 0.065, 0.055, tuple(HOLZ * 1.05))
        # Balkenpresse unter dem Schutzdach (am Fels, Nordostecke der Lichtung)
        qx, qy = H.P(-2, 4.4); zq = gh(qx, qy); H3 = stadt.Rahmen((qx, qy), ga); Q3 = lambda a_, b_, c__: np.array([*H3.P(a_, b_), zq + c__])
        for sg in (-1, 1): H3.kiste(g, sg * 0.34 - 0.16, 2.85, zq - 0.4, sg * 0.34 + 0.16, 3.35, zq + 2.0, fels * 0.97)     # Widerlager: zwei Steinpfeiler
        innen.limb(g, Q3(0, 3.3, 1.72), Q3(0, -2.8, 1.22), 0.15, 0.11, tuple(HOLZ))                                       # Hebelbalken
        g.revolve([(0.92, zq - 0.3), (0.92, zq + 0.32), (0.78, zq + 0.32), (0.72, zq + 0.24), (0.05, zq + 0.26)], 16, fels * 1.04, center=(*H3.P(0, 1.2), 0), smooth=False)   # Pressbett mit Rinne
        for k in range(6): g.revolve([(0.05, zq + 0.30 + 0.12 * k), (0.56, zq + 0.30 + 0.12 * k), (0.56, zq + 0.40 + 0.12 * k), (0.05, zq + 0.41 + 0.12 * k)], 14, (0.56, 0.46, 0.28) if k % 2 else (0.46, 0.38, 0.24), center=(*H3.P(0, 1.2), 0), smooth=False)   # Pressmatten (Koerbe)
        H3.kiste(g, -0.45, 0.8, zq + 1.03, 0.45, 1.6, zq + 1.12, HOLZ * 0.85)
        for k, yy in enumerate((-1.8, -2.25, -2.65)):                                                                     # Steingewichte am Balkenende
            a_ = Q3(0, yy, 1.26 - 0.036 * k * 1.2); innen.limb(g, a_, Q3(0, yy, 0.62), 0.016, 0.016, (0.45, 0.38, 0.26)); wx, wy = H3.P(0, yy); ku(g, np.array([wx]), np.array([wy]), np.array([zq + 0.40]), np.array([0.27]), np.array([0.25]), fl([fels * (0.9 + 0.05 * k)]))
        g.revolve([(0.36, zq - 0.2), (0.42, zq + 0.34), (0.30, zq + 0.34), (0.26, zq + 0.12), (0.03, zq + 0.12)], 12, fels * 0.98, center=(*H3.P(0.72, 0.1), 0), smooth=False)   # Auffangbecken
        for k, (a_, b_) in enumerate(((-0.8, 3.75), (0.85, 3.8), (-0.85, -0.5))):                                           # Oelkruege am Fels
            zz = gh(*H3.P(a_, b_)); g.revolve([(0.10, zz), (0.24, zz + 0.25), (0.25, zz + 0.5), (0.12, zz + 0.72), (0.14, zz + 0.84), (0.03, zz + 0.84)], 10, (0.62, 0.42, 0.28) if k != 1 else (0.55, 0.38, 0.27), center=(*H3.P(a_, b_), 0))
        for a_ in (-1.0, 1.0):                                                                                            # Schutzdach: vier Pfosten, Stangen, Reisig
            for b_ in (0.25, 3.75): innen.limb(g, Q3(a_, b_, -0.3), Q3(a_, b_, 2.62 if a_ < 0 else 2.92), 0.07, 0.06, tuple(HOLZ * 0.9))
        for b_ in np.linspace(0.05, 3.95, 7): innen.limb(g, Q3(-1.3, b_, 2.56), Q3(1.3, b_, 2.99), 0.045, 0.04, tuple(HOLZ * 0.8))
        for k in range(26):
            a_ = r.uniform(-1.2, 1.2); b_ = r.uniform(0.1, 3.9); x, y = H3.P(a_, b_); ki(g, x, y, r.uniform(0.3, 0.55), r.uniform(0.12, 0.2), ga + r.uniform(-0.5, 0.5), zq + 2.80 + 0.165 * a_, zq + 2.86 + 0.165 * a_ + 0.03 * r.random(), np.array([0.44, 0.39, 0.24]) * r.uniform(0.8, 1.1))
        # Ritualbad (wie im Stadtmodell)
        mx, my = P2(22, -18); zm = gh(mx, my); M_ = stadt.Rahmen((mx, my), ga)
        stadt.ring(M_, g, -2.6, -2.0, 2.6, 2.0, zm - 1, zm + 0.35, 0.5, fels * 0.95); M_.kiste(g, -2.1, -1.5, zm - 1, 2.1, 1.5, zm - 0.25, (0.20, 0.36, 0.42))
        for i in range(3): M_.kiste(g, -2.1 + 0.7 * i, -1.5, zm - 1, -1.4 + 0.7 * i, 1.5, zm + 0.2 - 0.25 * i, fels * 0.9)
        # der Felsblock am Gebetsplatz
        bx, by = P2(*self.fb_l); zb = gh(bx, by); ku(g, np.array([bx, bx + 0.5, bx - 0.25]), np.array([by, by - 0.45, by + 0.55]), np.array([zb + 0.2, zb + 0.1, zb + 0.08]), np.array([0.66, 0.42, 0.3]), np.array([0.5, 0.32, 0.22]), fl([fels * 1.0, fels * 0.9, fels * 0.94]))
        # Steinkraenze um die Staemme, Feldsteine, Grasbueschel (nicht auf dem Pfad, nicht dort, wo jemand sitzt oder kniet)
        alle = np.vstack([self.B3, NEUE_BAEUME])
        for (ux, uy, rad) in alle:
            w = np.arange(9) * 0.698 + r.uniform(0, 1); x, y = P2(ux + 1.02 * np.cos(w), uy + 1.02 * np.sin(w)); x = np.asarray(x); y = np.asarray(y); z = G.h(x, y)
            ki(g, x, y, r.uniform(0.14, 0.24, 9), r.uniform(0.12, 0.2, 9), w + r.uniform(-0.4, 0.4, 9), z - 0.3, z + r.uniform(0.1, 0.22, 9), fl(fels[None] * r.uniform(0.82, 1.02, 9)[:, None]))
        orte = np.vstack([self.gp_l, [self.je_l, self.js_l, self.jw_l, self.fb_l]])
        def ok(u, pfad=1.5, platz=0.0):
            if abs(u[0]) > 30 and abs(u[1]) < 5.5: return False
            if np.min(np.hypot(Hd[:, 0] - u[0], Hd[:, 1] - u[1])) < pfad or np.min(np.hypot(orte[:, 0] - u[0], orte[:, 1] - u[1])) < 1.3: return False
            if np.hypot(u[0] - 21, u[1] - 13) < 2.6 or (u[0] > 22.5 and u[1] > 15) or u[0] > 27 and 4 < u[1] < 23 or (abs(u[0] - 22) < 3.4 and abs(u[1] + 18) < 2.8): return False
            return np.hypot(*(u - self.jw_l)) > platz
        U = [u for u in np.column_stack([r.uniform(-32, 34, 900), r.uniform(-23.5, 21.5, 900)]) if ok(u)][:560]; U = np.array(U); x, y = P2(U[:, 0], U[:, 1]); x = np.asarray(x); y = np.asarray(y); n = len(U)
        nah_j = np.hypot(U[:, 0] - self.jw_l[0], U[:, 1] - self.jw_l[1]) < 11.0; rx = r.uniform(0.14, 0.34, n) * np.where(nah_j, 0.7, 1.0); rz = rx * r.uniform(0.4, 0.6, n)
        gr = np.array([0.44, 0.48, 0.31]); cg = gr[None] * r.uniform(0.85, 1.12, n)[:, None] + np.array([0.08, 0.06, 0.0])[None] * r.random(n)[:, None]
        ku(g, x, y, G.h(x, y) + rz * 0.25, rx, rz, fl(cg), seg=6, ringe=3)
        U = np.array([u for u in np.column_stack([r.uniform(-32, 34, 420), r.uniform(-23.5, 21.5, 420)]) if ok(u, 1.2, 10.5)]); x, y = P2(U[:, 0], U[:, 1]); x = np.asarray(x); y = np.asarray(y); n = len(U); z = G.h(x, y); hs = r.uniform(0.08, 0.26, n)
        ki(g, x, y, hs * r.uniform(0.9, 1.6, n), hs * r.uniform(0.7, 1.2, n), r.uniform(0, 3.1, n), z - 0.3, z + hs * 0.8, fl(fels[None] * r.uniform(0.8, 1.05, n)[:, None]))
        E = np.array([(-30, 26), (36, 22), (34, -26), (-34, -24)], float)                                                 # grosse Bloecke innen an der Mauer
        for k in range(4):
            a_, b_ = E[k], E[(k + 1) % 4]; m_ = E.mean(0)
            for t_ in r.uniform(0.04, 0.96, 6):
                u = a_ + (b_ - a_) * t_; u = u + (m_ - u) / np.hypot(*(m_ - u)) * r.uniform(1.3, 2.0)
                if not ok(u, 2.2) or (k == 0 and 3.5 < u[0] < 19): continue
                x, y = P2(*u); rr = r.uniform(0.4, 0.8); ku(g, np.array([x]), np.array([y]), np.array([gh(x, y) + rr * 0.25]), np.array([rr]), np.array([rr * r.uniform(0.55, 0.8)]), fl([fels * r.uniform(0.85, 1.0)]))
        self.m_hain = R.mesh(g)
        g = Geo()
        for i, (ux, uy, rad) in enumerate(alle): self._olive(g, i, ux, uy, rad)
        self.m_oliven = R.mesh(g)

    def _olive(self, g, i, ux, uy, rad):
        x, y = self.P2(ux, uy); stadt.oliven(g, self.G, np.array([x]), np.array([y]), rad * 1.05, np.random.default_rng(109 + i))

    def _cs(self, ta):
        """0..1: Lichtstimmung des Hains (kuehles Mondlicht, weiche Schatten) – an beiden Enden 0 = genau wie k09/k11."""
        return ease(ramp(ta, 740.0, 746.0)) * (1.0 - ease(ramp(ta, 823.0, 829.0)))

    def _hainmodus(self, ta):
        """(Anteil eigener Hain, Anteil Hain des Stadtmodells, eigene Schatten?) – Wechsel nur aus grosser Entfernung, in zwei weichen Schritten."""
        if ta < 737.5: return ramp(ta, 735.5, 737.5), 1.0, False
        if ta < 832.5: return 1.0, max(1.0 - ramp(ta, 737.5, 739.5), ramp(ta, 830.0, 832.5)), True
        return 1.0 - ramp(ta, 832.5, 835.2), 1.0, False

    def _schatten(self, ta):
        """Schattenkarte des Mondes. Mitte der Szene: mit DEM Hain dieser Szene, weicher und etwas schwaecher; Anfang/Ende: genau W.schatten (wie k09/k11)."""
        import inspect
        R = self.R; S = self.S; key = id(S.m_bau[0]); c = round(self._cs(ta), 3); eigen = self._hainmodus(ta)[2]; self._schm = (eigen, c)
        if not eigen:
            if isinstance(R._svao.get(key), _Teil): del R._svao[key]
            self.W.schatten(False); self._st0 = 1.0; return
        if not isinstance(R._svao.get(key), _Teil):
            if not hasattr(R, "sprog"): R.sprog = R.ctx.program(vertex_shader=drei.SH_VS, fragment_shader=drei.SH_FS)
            R._svao[key] = _Teil(R.ctx.vertex_array(R.sprog, [(R._vbo[key], "3f 28x", "p")]), self.n_bau)
        kw = {k: v.default for k, v in inspect.signature(S.schatten).parameters.items() if v.default is not inspect.Parameter.empty}
        netze = [m for m in (S.m_gel, S.m_bau, S.m_haus, S.m_baum, getattr(S, "m_sold", None), self.m_ophel, self.m_hain, self.m_oliven) if m is not None]
        R.sonne(netze, kw.get("center", (-150, -250, 30)), kw.get("radius", 1500.0), kw.get("size", 8192), kw.get("soft", 1.0) + (2.4 - kw.get("soft", 1.0)) * c, 1.0 - 0.2 * c)
        self.W._sch = dict(volk=False, dir=np.array(R.env["sunDir"], float)); self._st0 = 1.0 - 0.2 * c

    def _schattenstaerke(self, ta):
        """Runde 6: Solange der Mond in wenigen Sekunden vom Stand von k09 in den Suedosten wandert (726–733,5 s), fegten die Schlagschatten aller
        Baeume und Straeucher sichtbar ueber den Hang und die Schattenkarte wurde je Bild neu gerastert – das flackerte. Die Schlagschatten blenden
        deshalb vorher weich aus und erst wieder ein, wenn der Mond steht (das Licht selbst wandert weiter)."""
        R = self.R; k = 1.0 - ease(ramp(ta, 724.0, 725.8)) * (1.0 - ease(ramp(ta, 733.6, 736.6)))
        if R._sun is None: return
        R._sun = tuple(R._sun[:3]) + (self._st0 * k,) + tuple(R._sun[4:])
        if getattr(R, "_sunarg", None) is not None: a_ = list(R._sunarg); a_[5] = self._st0 * k; R._sunarg = tuple(a_)

    # ------------------------------------------------------------------ Gelaende, Hindernisse
    def _u(self, p):
        d = np.asarray(p, float)[:2] - np.array(stadt.GETHSEMANE); c, s = math.cos(self.ga), math.sin(self.ga); return np.array([c * d[0] + s * d[1], -s * d[0] + c * d[1]])

    def frei(self, u, r_stamm=1.25):
        """Ort im Gartenrahmen so verschieben, dass er in keinem Stamm, nicht in der Presse, im Pressbalken oder im Fels der Grotte liegt (stetig)."""
        u = np.array(u, float)
        for _ in range(2):
            d = u - self.B; dd = np.hypot(d[:, 0], d[:, 1]); k = int(np.argmin(dd))
            if dd[k] < r_stamm: u = self.B[k] + (d[k] / max(dd[k], 1e-3)) * r_stamm
            d = u - (21.0, 13.0); dd = float(np.hypot(*d))
            if dd < 2.75: u = np.array([21.0, 13.0]) + d / max(dd, 1e-3) * 2.75
            if u[0] > 27.2 and 4.3 < u[1] < 22.6: u[0] = 27.2
            if 22.9 < u[0] < 25.1 and u[1] > 15.6: u[0] = 22.9 if u[0] < 24.0 else 25.1
        return u

    def _weg_frei(self, u):
        d = u - self.B; dd = np.hypot(d[:, 0], d[:, 1]); k = int(np.argmin(dd))
        return self.B[k] + d[k] / max(dd[k], 1e-3) * 2.9 if dd[k] < 2.9 else u

    def frei_w(self, p, r_stamm=1.25):
        u = self._u(p)
        if abs(u[0]) > 40 or abs(u[1]) > 30: return np.asarray(p, float)[:2]
        return self.P2(*self.frei(u, r_stamm))

    def _bis_mauer(self, u0, w):
        """Strecke vom Punkt u0 (Gartenrahmen) in Richtung w bis zur Umfassungsmauer."""
        d = np.array([math.cos(w), math.sin(w)]); best = 1e9; E = self.ecken
        for i in range(4):
            a, b = E[i], E[(i + 1) % 4]; e = b - a; den = d[0] * e[1] - d[1] * e[0]
            if abs(den) < 1e-9: continue
            t = ((a[0] - u0[0]) * e[1] - (a[1] - u0[1]) * e[0]) / den; s = ((a[0] - u0[0]) * d[1] - (a[1] - u0[1]) * d[0]) / den
            if t > 0 and 0 <= s <= 1: best = min(best, t)
        return best

    # ------------------------------------------------------------------ Bewegungen
    def ort(self, s):
        s = float(np.clip(s, 0, self.s_end)); return np.array([np.interp(s, self.wu, self.wp[:, k]) for k in range(3)])

    def ort_ang(self, s):
        a = self.ort(s - 0.8); b = self.ort(s + 0.8); return math.atan2(b[1] - a[1], b[0] - a[0])

    def s_von_d(self, d):
        """Wegstelle (Grundriss-Laenge), von der es noch d Meter Gehweg bis zum Wegende sind."""
        return float(np.interp(self.d3[-1] - d, self.d3, self.wu))

    def s_gruppe(self, ta):
        return _glatt(ta, [(723.7, 0.0), (727.5, self.s_tor), (731.6, self.s_tal), (736.6, self.s_tal2), (739.8, self.s_ein), (743.0, self.s_end)], 0.4)

    def jesus(self, ta):
        """(x, y, z, ang, art, strecke, u); art: steh | geh | ein | hoch | tief | weck | arm | bind"""
        je, jw, js = self.je, self.jw, self.js; mitte = self.P2(*self.mitte_l); a_gr = _ang(je, mitte); a_tal = _ang(je, self.tor2)
        def aufw(a, b, u):
            p = a + (b - a) * u; return (p[0], p[1], self.gh(*p), _ang(a, b), "geh" if 0.0 < u < 1.0 else "steh", float(np.hypot(*(b - a))) * u, 0.0)
        st = lambda p, w, art="steh", u=0.0: (p[0], p[1], self.gh(*p), w, art, 0.0, u)
        if ta < 749.2: return st(je, a_gr)
        if ta < 756.0: return aufw(je, js, ramp(ta, 749.2, 756.0))                                                    # "ein wenig weiter" (Mk 14,35): gut 8 m
        if ta < 763.6:
            a_pr = _ang(js, (0.0, 0.0))                                                                             # er betet zum Tempel hin gewandt (Annahme; so sieht ihn die Kamera von der Seite statt von hinten)
            # Runde 6, stufenlos: 756,0 sinkt auf die Fersen · 757,0 Haende erhoben · 757,3–758,6 beugt sich tief · 761,5 richtet sich auf · 763,6 steht
            p_ = _stueck(ta, [(756.0, 0.0), (756.6, 1.0), (757.1, 2.0), (757.3, 2.0), (757.9, 3.0), (758.6, 4.0), (761.5, 4.0), (762.3, 3.0), (762.9, 1.0), (763.6, 0.0)])
            if p_ > 3.5: p_ -= 0.05 * (1.0 + math.sin((ta - 758.6) * 1.6)) * pulse(ta, 758.6, 761.5, 0.5, 0.5)
            return st(js, _dreh(_ang(je, js), a_pr, ease(ramp(ta, 756.0, 756.6))) if ta < 760 else _dreh(a_pr, _ang(js, je), ease(ramp(ta, 762.9, 763.6))), "bet", p_ / 4.0)
        if ta < 769.4: return aufw(js, je, ramp(ta, 763.6, 769.4))
        if ta < 790.2: return st(je, _dreh(_ang(js, je), a_tal, ease(ramp(ta, 769.4, 770.6))))
        if ta < 793.2:
            q = je + (mitte - je) * 0.45
            if ta < 791.0: return aufw(je, q, ramp(ta, 790.2, 791.0))
            return st(q, a_gr, "weck", pulse(ta, 791.0, 793.1, 0.5, 0.45))
        if ta < 796.4: return aufw(je + (mitte - je) * 0.45, jw, ramp(ta, 793.2, 796.4))
        if 811.5 < ta < 813.5: return st(jw, _dreh(self.wd, _ang(jw, self.pet_k), 0.55 * pulse(ta, 811.5, 813.5, 0.5, 0.4)), "arm", pulse(ta, 811.5, 813.5, 0.5, 0.4))
        return st(jw, self.wd, "bind", ease(ramp(ta, 831.6, 832.5))) if ta > 831.6 else st(jw, self.wd)

    def fackeln(self, ta):
        """Je Wache: Ort (n, 3; Fuss), Blickwinkel, sichtbar (0..1), geht (bool), Strecke; dazu der Abstand der Spitze bis zu ihm (Gehweg)."""
        dv = _glatt(ta, self.dkeys, 0.35); jw = self.jw; P = np.zeros((NT, 3)); A = np.zeros(NT); V = np.zeros(NT); Gt = np.zeros(NT, bool); St = np.zeros(NT)
        u2 = ramp(ta, 814.6, 829.5); unterwegs = ta < 808.2
        for i in range(NT):
            rk = i // 2; di = dv + 1.6 * rk; s = self.s_von_d(max(di, self.d_fan)); p = self.ort(s); a = self.ort_ang(s); lat = (0.7 if i % 2 else -0.7) + 0.25 * self.tj[i]
            p[0] += -math.sin(a) * lat; p[1] += math.cos(a) * lat; V[i] = ramp(s, self.s_tor - 14.0, self.s_tor - 4.0); St[i] = -di; Gt[i] = unterwegs
            if di < self.d_fan:                                                                                 # ausschwaermen: vom Weg zum Platz im Halbkreis
                q = self.S1[i]; L = float(np.hypot(*(q - p[:2]))); ui = float(np.clip((self.d_fan - di) / max(L, 0.1), 0, 1))
                if ui < 1.0: a = _dreh(a, _ang(p[:2], q), min(1.0, ui * 6)); p[:2] = p[:2] + (q - p[:2]) * ui
                else: p[:2] = q; a = _ang(q, jw); Gt[i] = False
            if u2 > 0:                                                                                          # spaeter: der Ring um den Einen
                k = (i * 5 % NT) / NT; ui = float(np.clip(u2 * 1.5 - 0.5 * k, 0, 1)); q = self.S2[i]
                if 0.0 < ui < 1.0: a = _ang(p[:2], q); Gt[i] = True; St[i] = ui * float(np.hypot(*(q - p[:2])))
                ue = ease(ui); p[:2] = p[:2] + (q - p[:2]) * ue
                if ui >= 1.0: a = _ang(q, jw)
            if abs(p[0] - jw[0]) < 60 and abs(p[1] - jw[1]) < 60: p[:2] = self.frei_w(p[:2], 1.3)
            p[2] = float(np.asarray(stadt.weg_h(self.G, np.array([p[0]]), np.array([p[1]]))).ravel()[0]) if di > self.d_fan + 60 else self.gh(p[0], p[1]); P[i] = p; A[i] = a
        return P, A, V, Gt, St, dv

    def junger_stand(self, ta):
        """Je Juenger: (art, x, y, z, ang, strecke, sicht) – art: sitz | nick | lieg | steh | lauf | renn | weg"""
        out = []
        for i in range(11):
            x, y = self.gp[i]; z = self.gz[i]; th = self.gth[i]; t1 = 757.6 + 0.30 * i; t2 = 790.9 + 0.22 * i
            if ta < t2:                                                                                         # sitzt, sinkt zusammen, legt sich hin (weich)
                a_ = ease(ramp(ta, t1, t1 + 2.0)); b_ = _stueck(ta, [(t1 + 2.4, 0.0), (t1 + 3.3, 1.0), (t1 + 4.3, 2.0), (t1 + 5.6, 3.0)])
                out.append(("schlaf", x, y, z, th + math.pi, (a_ + b_) / 4.0 if LAGE[i] else a_, 1.0)); continue
            elif ta < t2 + 0.9: out.append(("wach", x, y, z, th + math.pi, ease(ramp(ta, t2, t2 + 0.9)), 1.0)); continue   # schreckt hoch
            elif ta < t2 + 1.8: out.append(("auf", x, y, z, th + math.pi, ramp(ta, t2 + 0.9, t2 + 1.8), 1.0)); continue
            elif ta < self.ft0[i]:                                                                              # sie stehen auf und folgen ihm, bleiben hinter ihm
                q = self.hinten[i]; t3 = max(793.6 + 0.12 * i, t2 + 1.8); d_ = q - self.gp[i]; L = float(np.hypot(*d_)); u = ramp(ta, t3, t3 + L / 1.7); art = "lauf" if 0.0 < u < 1.0 else "steh"
                x, y = self.frei_w(self.gp[i] + d_ * u); z = self.gh(x, y); a = math.atan2(d_[1], d_[0]) if art == "lauf" else (th + math.pi if u <= 0 else self.wd + 0.25 * math.sin(i * 2.1))
                out.append((art, x, y, z, a, L * u, 1.0)); continue
            else:
                dt = ta - self.ft0[i]; rr = min(6.2 * dt - 2.0 * (1 - math.exp(-dt * 1.5)), self.fr[i]); w = self.fw[i]; x, y = self.hinten[i]; x += rr * math.cos(w); y += rr * math.sin(w)
                x, y = self.frei_w((x, y)); z = self.gh(x, y) + 1.25 * math.exp(-((rr - self.fmauer[i]) / 1.1) ** 2)   # Satz ueber die Trockenmauer
                out.append(("renn" if rr < self.fr[i] - 0.1 else "weg", x, y, z, w, rr, float(1.0 - ramp(ta, self.ftd[i], self.ftd[i] + 0.3)))); continue
            out.append((art, x, y, z, a, 0.0, 1.0))
        return out

    def petrus_stand(self, ta):
        """Der mit dem Schwert – Juenger 0. Rueckgabe (x, y, z, ang, netz | None, strecke) oder None (dann laeuft er als gewoehnlicher Juenger)."""
        if not (804.3 <= ta < self.ft0[0]): return None
        a = self.hinten[0]; b = self.pet_k; L = float(np.hypot(*(b - a))); u = ramp(ta, 804.3, 806.2); p = a + (b - a) * ease(u); w = _ang(self.pet_k, self.kn_k)
        if u < 1.0: return (p[0], p[1], self.gh(*p), _dreh(_ang(a, b), w, ramp(u, 0.7, 1.0)), None, L * ease(u))
        if ta < 806.75: m = self.f_paus.netz(ramp(ta, 806.2, 806.7))
        elif ta < 807.6: m = self.f_phieb.netz(ramp(ta, 806.75, 807.05))
        else: m = self.f_psenk.netz(ramp(ta, 807.6, 808.6) * 0.67 + 0.33 * ramp(ta, 811.8, 812.8))
        return (b[0], b[1], self.gh(*b), w, m, 0.0)

    def knecht_stand(self, ta, p0):
        """Der Knecht des Hohenpriesters: tritt vor (804,3), der Hieb trifft das rechte Ohr (807,0), er faehrt mit der Hand ans Ohr und weicht zurueck."""
        k = self.kn_k; u = ramp(ta, 803.9, 805.7); p = p0 + (k - p0) * ease(u); w = _ang(k, self.jw)
        if u < 1.0: return (p[0], p[1], self.gh(*p), _ang(p0, k) if u > 0 else _ang(p0, self.jw), None, float(np.hypot(*(k - p0))) * ease(u), u > 0)
        v = ease(ramp(ta, 807.0, 808.3)); p = k + self.fv * 0.6 * v + self.lv * -0.15 * v; ur = ramp(ta, 807.0, 807.5)
        return (p[0], p[1], self.gh(*p), w, self.f_ohr.netz(ur), 0.0, False)

    def judas(self, ta):
        """(x, y, z, ang, netz | None, strecke) oder None."""
        if ta < 799.3 or ta > 813.6: return None
        a = self.loc(5.2, 0.4); b = self.loc(*self.kuss0); c = self.loc(*self.kuss_k); e = self.loc(4.6, 1.9); w = self.wd + math.pi
        if ta < 801.5: u = ramp(ta, 799.6, 801.5); p = a + (b - a) * u; return (p[0], p[1], self.gh(*p), w, None, 4.3 * u if 0 < u < 1 else None)
        if ta < 804.25:                                                                                       # "Rabbi" – und der Kuss auf die Wange
            u = ease(ramp(ta, 802.3, 803.0)) * (1.0 - ease(ramp(ta, 803.85, 804.25))); p = b + (c - b) * u; return (p[0], p[1], self.gh(*p), w, self.f_kuss.netz(u), None)
        u = ramp(ta, 804.3, 806.4); p = b + (e - b) * u; return (p[0], p[1], self.gh(*p), _ang(b, e) if 0 < u < 1 else w, None, 4.2 * u if 0 < u < 1 else None)

    def jung(self, ta):
        """Der junge Mann: (x, y, z, ang, zustand, strecke); zustand: kommt | gepackt | rennt"""
        if ta < 820.6 or ta > 829.5: return None
        p1 = self.jm; p0 = self.P2(*(self.jm_l + (-3.4, 2.4))); w0 = _ang(p0, p1)
        if ta < 822.6: u = ramp(ta, 820.8, 822.4); p = p0 + (p1 - p0) * u; return (p[0], p[1], self.gh(*p), w0, "kommt", 4.2 * u)
        if ta < 825.3: return (p1[0], p1[1], self.gh(*p1), w0, "gepackt", 0.0)
        dt = ta - 825.3; rr = 6.6 * dt - 2.0 * (1 - math.exp(-dt * 1.5)); w = self.jm_w + self.ga; x, y = self.frei_w((p1[0] + rr * math.cos(w), p1[1] + rr * math.sin(w)))
        return (x, y, self.gh(x, y) + 1.25 * math.exp(-((rr - self.jm_mauer) / 1.1) ** 2), w, "rennt", rr)

    # ------------------------------------------------------------------ Figuren zeichnen (Hauptbild nah und Lupe: dieselben Orte)
    def figuren(self, ta, hell, f=1.0):
        R = self.R; hell(f); w = self._warm; gl = (0.16 * w, 0.08 * w, 0.02 * w); au = self._auge; pl = innen.place     # Fackelschein: warm auf den Figuren
        nahe = lambda x, y: au is not None and math.hypot(x - au[0], y - au[1]) < 1.9                                  # niemand steht der Lupenkamera vor der Linse
        jx, jy, jz, ja, art, st, ju_ = self.jesus(ta)
        if art in ("steh", "geh"): self.g_j.draw(jx, jy, jz, ja, st, stehend=(art == "steh"), glow=gl)
        elif art == "arm": R.draw(self.f_jarm.netz(ju_), M=pl(jx, jy, jz, ja), glow=gl)
        elif art == "bet":
            c_, s_ = math.cos(ja), math.sin(ja); jz = jz + (max(self.gh(jx + c_ * d_, jy + s_ * d_) for d_ in (-0.3, 0.0, 0.4, 0.8)) + 0.01 - jz) * min(1.0, ju_ * 4.0)                  # nichts versinkt im Hang
            hell(f * 1.08); R.draw(self.f_jbet.netz(ju_), M=pl(jx, jy, jz, ja), glow=gl); hell(f)
        else: R.draw({"weck": self.f_jweck, "bind": self.f_jbind}[art].netz(ju_), M=pl(jx, jy, jz, ja), glow=gl)
        if art == "bind" and ju_ > 0.8: R.draw(self.m_strick, M=pl(jx, jy, jz, ja))
        pt = self.petrus_stand(ta)
        for i, (art, x, y, z, a, st, v) in enumerate(self.junger_stand(ta)):
            if i == 0 and pt is not None:
                if pt[4] is None: self.g_pet.draw(pt[0], pt[1], pt[2], pt[3], pt[5], glow=gl)
                else: R.draw(pt[4], M=pl(*pt[:4]), glow=gl)
                continue
            if nahe(x, y) or art == "weg": continue
            if art == "lauf": self.g_lauf[i % 6].draw(x, y, z, a, st, glow=gl)
            elif art == "renn":
                if i == 0: R.draw(self.m_pet, M=pl(x, y, z, a), glow=gl) if st < 0.4 else self.g_renn[0].draw(x, y, z, a, st, glow=gl)
                else: self.g_renn[i % 6].draw(x, y, z, a, st, glow=gl)
            elif art == "schlaf": R.draw(self.f_schlaf[i].netz(st), M=pl(x, y, z, a) @ _rollen(0.0 if LAGE[i] else self.groll[i] * st), glow=gl)
            elif art == "wach": R.draw(self.f_wach[i].netz(st), M=pl(x, y, z, a) @ _rollen(0.0 if LAGE[i] else self.groll[i] * (1 - st)), glow=gl)
            elif art == "auf": R.draw(self.f_auf[i % 6].netz(st), M=pl(x, y, z, a), glow=gl)
            else: R.draw(self.m_steh[i % 6], M=pl(x, y, z, a), glow=gl)
        ju = self.judas(ta)
        if ju is not None:
            if ju[4] is not None: R.draw(ju[4], M=pl(*ju[:4]), glow=gl)
            else: self.g_judas.draw(ju[0], ju[1], ju[2], ju[3], ju[5] or 0.0, stehend=ju[5] is None, glow=gl)
        jm = self.jung(ta); tuch = None
        if ta > 771.0:
            P, A, V, Gt, St, d = self.fackeln(ta); hell(f * 1.15); gw = (0.26 * w, 0.13 * w, 0.035 * w)
            for i in range(NT):
                if V[i] < 0.5 or nahe(P[i, 0], P[i, 1]): continue
                x, y, z, a = P[i, 0], P[i, 1], P[i, 2], A[i]
                if i == self.I_KN and ta > 803.9:
                    kx = self.knecht_stand(ta, self.S1[i])
                    if kx[4] is None: self.g_kn.draw(kx[0], kx[1], kx[2], kx[3], kx[5], stehend=not kx[6], glow=gw)
                    else: R.draw(kx[4], M=pl(*kx[:4]), glow=gw)
                    continue
                if i == self.I_KN: self.g_kn.draw(x, y, z, a, St[i], stehend=not Gt[i], glow=gw); continue
                if i == self.I_GR and 821.6 < ta < 829.6:                                                       # er packt den jungen Mann am Tuch
                    q0 = self.S1[i]; q1 = self.jm + (q0 - self.jm) / max(np.hypot(*(q0 - self.jm)), 1e-3) * 0.85; u = ramp(ta, 821.6, 822.8)
                    p = q0 + (q1 - q0) * u; a = _ang(p, self.jm)
                    if u < 1.0: self.g_wl.draw(p[0], p[1], self.gh(*p), a, 4.0 * u, glow=gw)
                    else:
                        R.draw(self.m_greif, M=pl(p[0], p[1], self.gh(*p), a), glow=gw)
                        if ta > 825.3: tuch = pl(p[0], p[1], self.gh(*p), a) @ innen.tr(0.52, -0.10, 1.30)
                    continue
                if i in (self.I_B1, self.I_B2) and ta > 829.6:                                                  # die beiden, die ihm die Haende binden
                    q0 = self.S2[i]; q1 = self.loc(0.72, 0.0) if i == self.I_B1 else self.loc(-0.05, 0.62); u = ramp(ta, 829.8, 832.0); p = q0 + (q1 - q0) * ease(u); a = _ang(p, self.jw)
                    if u < 1.0: self.g_wl.draw(p[0], p[1], self.gh(*p), a, float(np.hypot(*(q1 - q0))) * ease(u), glow=gw)
                    else: R.draw(self.m_bind if i == self.I_B1 else self.m_halt, M=pl(p[0], p[1], self.gh(*p), a), glow=gw)
                    continue
                (self.g_wf if i % 3 != 2 else self.g_wk).draw(x, y, z, a, St[i], stehend=not Gt[i], glow=gw)
        if jm is not None:
            hell(f * 1.25)
            if jm[4] == "rennt": self.g_nackt.draw(jm[0], jm[1], jm[2], jm[3], jm[5], glow=gl)
            elif jm[4] == "kommt": R.draw(self.m_jung, M=pl(*jm[:4]), glow=gl)
            else: R.draw(self.m_jung, M=pl(jm[0], jm[1], jm[2], jm[3] + 0.5 * math.sin((ta - 822.6) * 9.0) * ramp(ta, 823.6, 825.3)), glow=gl)
        if tuch is not None: hell(f * 1.25); R.draw(self.m_tuch, M=tuch)
        hell(1.0)

    # ------------------------------------------------------------------ Welt, Licht
    def fackellicht(self, ta):
        """Bis zu vier warme Punktlichter an den Fackeln (Schein auf Boden, Staemmen, Figuren)."""
        R = self.R; R.lights = []
        if ta < 771.2: return
        P, A, V, Gt, St, d = self.fackeln(ta)
        for n, i in enumerate((0, 9, 16, 21)):
            if V[i] < 0.5 or i % 3 == 2: continue
            M = innen.place(P[i, 0], P[i, 1], P[i, 2], A[i]); q = (M @ np.array([*FLAMME, 1.0]))[:3]; q = q + (self.r11[self.ri11[i]] - q) * ease(ramp(ta, 830.6, 835.4))   # Schluss: Lichter dorthin, wo k11 sie hat
            R.lights.append(innen.oellicht(q, ta, 1.25, 15.0, (1.0, 0.56, 0.24), nr=n))

    def mondlicht(self, ta, f):
        """Licht setzen. Am Anfang genau das Licht vom Schluss von k09 (Vollmond tief im Osten: sonne=(288, -5.9), Himmel/Boden 2,3-fach, Mond
        1,65-fach aufgehellt), dann weich in die Mondnacht dieser Szene (Mond im Suedosten, 40 Grad hoch). Solange der Mond wandert, wird die
        Schattenkarte je Bild neu gerechnet. Rueckgabe: (Anteil dieser Szene 0..1, Helligkeit der Bauten)."""
        R = self.R; b = ease(ramp(ta, 724.0, 727.6)); m = ease(ramp(ta, 726.2, 733.5))
        KG.licht_misch(R, NACHT); B = dict(R.env); B["sunDir"] = self.mdir
        for k_ in ("sunCol", "skyCol", "gndCol"): B[k_] = tuple(v * f for v in B[k_])
        hm = dict(R.himmel); hm["mond"] = MOND
        if b < 1.0 or m < 1.0:
            KG.licht(R, sonne=(288.0, -5.9)); A = dict(R.env); hA = dict(R.himmel)
            for k_ in ("skyCol", "gndCol", "sunCol"): A[k_] = tuple(c * (2.3 if k_ != "sunCol" else 1.65) for c in A[k_])
            E = {k_: (tuple(x + (y - x) * b for x, y in zip(A[k_], B[k_])) if isinstance(A[k_], tuple) else A[k_] + (B[k_] - A[k_]) * b) for k_ in A}
            maz = 108.0 + (MOND[0] - 108.0) * m; E["sunDir"] = KG._richtung(maz, 9.0 + (MOND[1] - 9.0) * m)
            hm = dict(sonne=hA["sonne"], mond=(maz, 5.9 + (MOND[1] - 5.9) * m), nacht=hA["nacht"] + (hm["nacht"] - hA["nacht"]) * b); B = E
        c = self._cs(ta)                                                                                                # im Hain: kuehles, blaues Mondlicht (am Anfang/Ende wie k09/k11)
        if c > 0:
            B = dict(B)
            for k_, tn in (("sunCol", (1.03, 1.10, 1.30)), ("skyCol", (1.0, 1.10, 1.34)), ("gndCol", (0.98, 1.08, 1.28))): B[k_] = tuple(v * (1.0 + (t_ - 1.0) * c) for v, t_ in zip(B[k_], tn))
        R.env = B; R.himmel = hm; d = np.array(B["sunDir"], float); d /= np.linalg.norm(d)
        if self._sd is None or float(d @ self._sd) < 0.99999 or self._schm != (self._hainmodus(ta)[2], round(c, 3)): self._schatten(ta); self._sd = d
        return b, 1.0 + (0.72 - 1.0) * b

    def welt(self, cam, ta, f=1.0, lupe=None):
        """Die Nachtstadt OHNE Tagesmenge und ohne Pilger auf den Wegen (es ist nach zehn), um f aufgehellt (Mondlicht – das Bild muss lesbar sein).
        Mond und Sterne am Himmel; das Gold der Tempelfront leuchtet nachts nicht. lupe = Schluessel: statt des Baum-Netzes der Stadt nur die
        Oelbaeume des Hains, die NICHT zwischen Kamera und Figuren oder ueber der Kamera stehen."""
        R = self.R; Wt = self.W; S = self.S; b, bau = self.mondlicht(ta, f)
        self._schattenstaerke(ta); Wt.e0 = dict(R.env); self.fackellicht(ta); s3 = R._sun
        if lupe is not None and s3 is not None and len(s3) == 4 and getattr(self, "_sun_lupe", None) is not None: R._sun = tuple(s3[:3]) + (s3[3] * self._sun_lupe,) + tuple(s3[4:])
        R.begin(cam, fog=0.00016); R._sun = s3; KG.himmel(R, cam)
        nt = 0.7102 + (NACHT - 0.7102) * b; dunkel = 1.0 - 0.92 * nt
        if lupe is None:
            R.draw(S.m_gel); R.stein = 1.0; Wt.hell(bau); R.draw(S.m_bau, emis=dunkel, count=self.n_bau); R.draw(self.m_ophel, emis=dunkel); ae, ao, _e = self._hainmodus(ta)
            def _o(al): R.stein = 1.0; Wt.hell(bau); R.draw(self.m_orig, emis=dunkel, alpha=al); Wt.hell(1.0); R.stein = 0.0
            def _m(al): R.stein = 0.0; Wt.hell(1.0); R.draw(self.m_hain, alpha=al); R.draw(self.m_oliven, alpha=al)
            if ao >= 0.999: _o(1.0)
            elif ae >= 0.999: _m(1.0)
            Wt.hell(1.0); R.stein = 0.0; R.draw(S.m_haus); R.draw(S.m_baum)
            if ao >= 0.999 and ae > 0.004: _m(ae)
            elif ae >= 0.999 and ao > 0.004 and ao < 0.999: _o(ao)
            R.stein = 0.0; Wt.hell(1.0); R.draw(S.m_licht, emis=nt); R.draw(S.m_sold)
        else:
            R.draw(S.m_gel); R.stein = 1.0; Wt.hell(0.72); R.draw(S.m_bau, emis=dunkel, count=self.n_bau); Wt.hell(1.0); R.stein = 0.0; R.draw(self.m_hain); R.draw(S.m_haus); R.draw(S.m_licht, emis=NACHT); R.draw(self.lupenbaeume(lupe, cam))
        return Wt.hell

    def lupenbaeume(self, key, cam):
        """Oelbaeume des Hains fuer eine Lupe (feste Kamera): nur die, die HINTER den Figuren stehen oder klar seitlich ausserhalb des Bildes –
        nichts haengt ueber der Kamera oder in der Sichtlinie (Rueckmeldung 4: 'oben versperrt etwas das Bild')."""
        if key not in self._lb:
            e = np.array(cam.eye[:2]); z = np.array(cam.target[:2]); d = z - e; L = float(np.hypot(*d)); d /= L; g = Geo(); r = np.random.default_rng(3); tf = math.tan(math.radians(cam.fov * 0.5)) * 1.25
            for i, (ux, uy, rad) in enumerate(self.B3):
                x, y = self.Rg.P(ux, uy); v = np.array([x, y]) - e; u = float(v @ d); q = abs(float(v[0] * d[1] - v[1] * d[0])); rr = rad * 1.45 + 1.6
                if u < (L - 0.8 if key in ("A1", "A2", "F") else L + rr * 0.6 + 3.0) and q < rr + max(u, 0.0) * tf: continue   # A1/A2: der Baum, unter dem sie sitzen / hinter dem Beter, bleibt                               # vor/ueber den Figuren im Bild (Runde 5: die Baeume HINTER den Figuren bleiben – sonst kahler Hang mit Schattenflecken)
                if float(np.hypot(*v)) < rr + 3.0: continue                                                                                # ueber der Kamera
                self._olive(g, i, ux, uy, rad)                                                                   # derselbe Baum wie im Hauptbild
            self._lb[key] = self.R.mesh(g)
        return self._lb[key]

    def lupenbild(self, Lp, ta):
        from PIL import Image
        cam = Lp[1]; self._auge = np.array(cam.eye[:2]); self._warm = ramp(ta, 794.0, 797.5)
        sun = self.R._sun; self._sun_lupe = 0.55                                                                          # in der Lupe fehlen die Baeume vor der Kamera: ihr Schlagschatten laege sonst als schwarzer Fleck im Gras
        hell = self.welt(cam, ta, HELL_L, lupe=Lp[5]); self.figuren(ta, hell, 1.7); self._auge = None; self._warm = 0.0; self._sun_lupe = None
        a = self.R.end(None, bloom=0.4, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    # ------------------------------------------------------------------ Kamera
    def azg(self, th):
        """Kamera-Azimut (Grad) fuer die Blickrichtung th (Grad) im Gartenrahmen."""
        return 90.0 - (th + math.degrees(self.ga))

    def kamera(self, ta):
        h = self.haus; c0 = self.P2(16.6, 11.2); gz = self.gh(*c0) + 1.2; jw = self.jw; az_n = self.azg(290.0) + 360.0      # Nahsicht: von Nord-Nordwest ueber die Mauer auf die Lichtung
        KN = lambda dist, daz=0.0, el=37.0, p=c0: (p[0], p[1], gz, dist, az_n + daz, el, 34)
        auge = (*self.P2(44.0, 46.0), gz + 21.0); KT = KG.blick(auge, 222.0, 13.0, 62.0, 40.0); KT2 = KG.blick(auge, 220.5, 13.0, 62.0, 40.0)                               # von oberhalb des Hains ueber die Lichtung hinweg zum Stadttor
        K = [(723.4, (h[0] + 80, h[1] + 25, h[2] - 9.0 + 30.0, 360, 107, 4.5, 36)),                                         # = Schlusskamera k09 (K_09_10): Blick nach Osten, den Zwoelf nach
             (725.3, (-230, -520, 60, 470, 97, 13, 36)), (727.8, (40, -340, 20, 560, 80, 21, 37)), (732.0, (290, -130, 0, 540, 56, 25, 38)), (737.2, (350, 30, 0, 480, 42, 26, 38)),
             (741.5, (395, 125, gz, 250, 64, 29, 36)), (745.5, (c0[0], c0[1], gz, 115, 118, 34, 34)), (750.2, KN(46, 0, 37.0, self.P2(17.5, 8.0))), (756.2, KN(38, -2, 37.0, self.P2(18.0, 6.5))), (763.4, KN(37, -3, 37.0, self.P2(18.0, 6.5))), (767.2, KN(46, -4, 37.0, self.P2(17.5, 8.0))),   # Runde 6: naeher, alle drei Gruppen im Bild
             (770.6, KT), (771.6, KT), (781.0, KT2), (781.9, KT2),
             (785.4, (640, 110, 40, 1500, 250, 60, 36)), (789.2, (650, 110, 40, 1450, 250, 60, 36)),
             (793.0, KN(50, 3)), (800.0, KN(40, 0, 36, jw)), (813.2, KN(36, -3, 36, jw)),
             (816.4, KN(58, 4, 41, jw)), (820.5, KN(115, 28, 45, jw)), (825.0, KN(175, 66, 48, jw)), (829.8, (jw[0] - 10, jw[1], gz, 250, 262, 44, 35)),
             (835.8, (360.0, 130.0, self.gh(360, 130), 380.0, 290.0, 34.0, 36.0))]                                         # K_10_11: k11 beginnt genau hier
        return KG.fahrt(K, ta)

    def lcam(self, ziel, th, dist, fov=32.0, augh=1.35, zielh=1.0):
        """Lupenkamera knapp ueber dem Boden: blickt in Richtung th (Grad, Gartenrahmen) auf ziel (Welt); Auge augh ueber dem Gelaende am Augpunkt."""
        az = self.azg(th); a = math.radians(az); ex, ey = ziel[0] - math.sin(a) * dist, ziel[1] - math.cos(a) * dist; ez = self.gh(ex, ey) + augh; tz = self.gh(ziel[0], ziel[1]) + zielh
        return drei.Cam((ziel[0], ziel[1], tz), math.hypot(dist, ez - tz), az, math.degrees(math.atan2(ez - tz, dist)), fov)

    def lupencam(self, ta):
        """Welche Lupe laeuft: (ein 0..1, Kamera, Ankerpunkt 3D, Titel, Unterzeile, Schluessel) oder None. Feste, tiefe, nahe Kameras auf der Lichtung
        (freier Himmel); Baeume vor den Figuren werden in der Lupe weggelassen (lupenbaeume)."""
        jx, jy, jz, ja, art, st, ju_ = self.jesus(ta); an = (jx, jy, jz + 1.2)
        a = pulse(ta, 750.4, 767.7, 0.6, 0.5)
        if a > 0:
            if ta < 753.9 or ta >= 764.6:                                                                       # A1/A3: bei den Drei unter dem Oelbaum (wach – spaeter schlafend)
                return a, self.lcam(self.P2(18.3, 10.3), 98.0, 8.5, 38.0, 1.5, 0.9), an, None, None, "A1"
            return a, self.lcam(self.js - self.P2(0, 0) + self.P2(-0.45, 0.2), 115.0, 6.0 - 0.4 * ramp(ta, 754.0, 763.0), 38.0, 1.25, 0.75), an, None, None, "A2"    # A2: das Gebet im Profil, vom Mond beschienen; dahinter die drei Schlafenden, Oelbaeume, Mauer
        a = pulse(ta, 790.0, 796.6, 0.5, 0.35)
        if a > 0: return a, self.lcam(self.P2(18.3, 10.3), 98.0, 8.5, 38.0, 1.5, 0.9), an, None, None, "A1"                  # B: er weckt sie
        a = pulse(ta, 796.9, 804.5, 0.35, 0.3)
        if a > 0: return a, self.lcam(self.loc(0.35, 0.0), 286.0, 5.2 - 0.6 * ramp(ta, 797.5, 803.0), 30.0, 1.5, 1.25), an, "JUDAS" if ta > 799.9 else None, "one of the twelve", "C2"   # C: das Zeichen
        a = pulse(ta, 804.6, 813.3, 0.3, 0.3)
        if a > 0: p = self.loc(1.95, -0.75); return a, self.lcam(p, 281.0, 8.2, 32.0, 1.5, 1.1), (p[0], p[1], jz + 1.2), None, None, "D"   # D: das Schwert
        a = pulse(ta, 821.3, 829.2, 0.4, 0.4)                                                                    # F (Runde 5): der junge Mann – KEIN Juenger der Zwoelf (Mk 14,51 f.); von hinten, er laeuft von der Kamera weg
        if a > 0:
            jm = self.jung(ta); q = self.jm if jm is None else np.array(jm[:2]); q = self.jm + (q - self.jm) * 0.10            # von Nordosten (dort steht keine Wache im Weg): er, die Wache, die ihn packt, dahinter Fackeln und Oelbaum; er laeuft nach rechts hinten weg
            return a, self.lcam(q, 200.0, 7.6, 38.0, 1.6, 1.0), (self.jm[0], self.jm[1], self.gh(*self.jm) + 1.2), None, None, "F"
        a = pulse(ta, 831.4, 835.2, 0.5, 0.45)
        if a > 0: return a, self.lcam(self.loc(0.3, 0.2), 284.0, 5.6, 32.0, 1.5, 1.1), an, None, None, "E"     # E: sie binden ihm die Haende
        return None

    # ------------------------------------------------------------------ Bild
    def frame(self, t):
        """Runde 6: Waehrend des schnellen Flugs ueber das Tal (724–742 s) wandern die vielen kleinen dunklen Baeume und Straeucher je Bild um
        8–10 Pixel – das stroboskopiert ("flackert"), obwohl das Modell selbst ruhig steht (bei stehender Kamera aendern sich < 0,03 % der Pixel).
        Dort wird jedes Bild aus drei Teilbildern (Verschluss rund 2/3 der Bildzeit) gemittelt = Bewegungsunschaerfe; Schilder und Uhr bleiben scharf."""
        ta = A0 + t; g = ease(ramp(ta, 724.0, 725.2)) * (1.0 - ease(ramp(ta, 741.2, 742.4)))
        if g <= 0.0: return self._frame(t)
        acc = None; ov = None
        for dt in (-g / 90.0, 0.0, g / 90.0):
            self._teil = dt; im, o_ = self._frame(t); a = np.asarray(im, np.float32)[..., :3]; acc = a if acc is None else acc + a
            if dt == 0.0: ov = o_
        self._teil = None; acc /= 3.0
        if ov is not None:
            o_ = np.asarray(ov, np.float32); al = o_[..., 3:4] / 255.0; acc = acc * (1.0 - al) + o_[..., :3] * al
        from PIL import Image
        return Image.fromarray(np.clip(acc + 0.5, 0, 255).astype(np.uint8)) if not isinstance(im, np.ndarray) else np.clip(acc + 0.5, 0, 255).astype(np.uint8)

    def _frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; teil = getattr(self, "_teil", None); cam = self.kamera(ta + (teil or 0.0))
        Lp = self.lupencam(ta); L = None
        if Lp is not None: L = self.lupenbild(Lp, ta)
        hell = self.welt(cam, ta, HELL)
        dj = float(np.linalg.norm(np.asarray(cam.eye, float)[:2] - self.jw)); nah = dj < 330 and cam.dist < 400
        if nah and ta > 742.6: self._warm = ramp(ta, 794.0, 797.5) * (1 - ramp(dj, 120, 260)); self.figuren(ta, hell, 1.7 + 0.45 * self._cs(ta)); self._warm = 0.0
        hell(1.0); self.lichter(ta, cam)
        # Linien: Weg vom Haus durch die Stadt, zum Tor hinaus, durchs Tal in den Hain · Heimweg nach Bethanien · Gebet · Fluchtweg
        if ta < 726.6:                                                                                           # Schlussbild von k09 klingt aus: Fenster, blaue Marke mit Wegstueck
            R.draw(self.m_fen9, emis=(0.75 + 0.25 * R.himmel["nacht"]) * (1.0 - ease(ramp(ta, 723.5, 726.5)))); a9 = 1.0 - ramp(ta, 723.5, 724.4)
            if a9 > 0:
                self.p_b9.draw(self.q9[None], np.array([1.5 * max(0.8, cam.dist / 90.0) * a9]), KG.BLAU, emis=0.6)
                R.line(self.l_jw9, KG.BLAU, 2.4, 0.8 * a9, emis=1.8, to=1.0, frm=0.6, depth="vorn", vor=0.02)
        sg = self.s_gruppe(ta); a = pulse(ta, 723.9, 749.0, 0.5, 1.5)
        R.line(self.l_weg, KG.BLAU, 2.6, 0.75 * a, emis=1.8, to=max(sg, 0.0) / self.s_end, depth="vorn", vor=0.02)
        R.line(self.l_heim, KG.BLAU, 2.2, 0.55 * pulse(ta, 733.1, 738.8, 0.3, 0.6), emis=1.4, to=ease(ramp(ta, 733.1, 735.8)), dash=10.0, depth="vorn", vor=0.02)
        R.line(self.l_gj, BERN, 2.0, 0.7 * pulse(ta, 766.0, 767.7, 0.2, 0.3), emis=1.8, depth="vorn", vor=0.03)
        R.line(self.l_flucht, BERN, 3.0, 0.9 * pulse(ta, 783.0, 789.6, 0.3, 0.5), emis=2.0, to=ease(ramp(ta, 783.2, 787.4)), dash=14.0, depth="vorn", vor=0.02)
        a = pulse(ta, 770.6, 782.0, 0.4, 0.8)                                                                    # das Stadttor geht auf: warmer Schein in der Oeffnung
        if a > 0: self.p_x.draw(np.array([self.tor]), 5.0 * a, FEUER, emis=0.9)

        o = Overlay(cam); jx, jy, jz, ja, art, st, ju_ = self.jesus(ta)
        if L is not None: KG.lupe(o, L, (440, 610), 250, o.cam.px(Lp[2]), 1.0, KG.BLAU_T, Lp[3], Lp[4], seite="u", ein=Lp[0])
        a9 = 1.0 - ramp(ta, 723.6, 724.4)                                                                        # Tafel vom Schluss von k09 blendet aus
        if a9 > 0:
            o.plate((560, 836, 1360, 990), 0.86 * a9); o.text((960, 862), "“AND IT WAS NIGHT.”", "Inter-Bold.otf", 50, TEXT, a9, "m", 3.0, shadow=False); o.text((960, 940), "JOHN 13:30", "Inter-Medium.otf", 22, AMBER, a9, "m", 3.0, shadow=False)
        KG.schild(o, self.tor, "CITY GATE", max(pulse(ta, 725.8, 729.3, 0.3, 0.4), pulse(ta, 770.4, 777.6, 0.4, 0.5)), dx=-110, dy=-120, size=26, sub="assumed")
        KG.schild(o, self.tal, "KIDRON VALLEY", pulse(ta, 729.8, 733.4, 0.3, 0.4), dx=110, dy=90, size=26)
        KG.schild(o, self.fl_kamm, "MOUNT OF OLIVES", max(pulse(ta, 733.8, 738.6, 0.3, 0.5), pulse(ta, 783.4, 789.5, 0.4, 0.4)), dx=(-190 if ta < 760 else 80), dy=(70 if ta < 760 else -90), size=26,
                  sub="his way home: to Bethany" if ta < 760 else None)
        KG.schild(o, self.hain, "GETHSEMANE", pulse(ta, 741.6, 749.6, 0.4, 0.5), dx=-110, dy=-130, size=30, sub="exact site not known")
        KG.tafel(o, "JUDAS KNOWS THE PLACE", None, pulse(ta, 745.5, 749.9, 0.3, 0.4)); KG.quelle(o, "JOHN 18:2", pulse(ta, 745.5, 749.9, 0.3, 0.4))
        KG.tafel(o, "‘FEAR AND ANGUISH’", None, pulse(ta, 760.9, 763.6, 0.3, 0.3)); KG.quelle(o, "MARK 14:33", pulse(ta, 757.3, 763.6, 0.3, 0.3))
        a3 = pulse(ta, 765.9, 767.7, 0.2, 0.3)                                                                   # "three times"
        if a3 > 0:
            o.plate((1424, 936, 1576, 984), 0.85 * a3)
            for i, tz in enumerate((766.3, 766.65, 767.0)): o.dot((1460 + 40 * i, 960), 9.0, AMBER if ta >= tz else TEXT_DIM, a3 * (1.0 if ta >= tz else 0.5))
            KG.quelle(o, "MARK 14:37–41", a3)
        # Entfernung der Fackelspitze zu ihm (echter Gehweg im Modell); Zeitraffer -> die Uhr laeuft mit
        P, Af, V, Gt, St, d = self.fackeln(ta); a = pulse(ta, 777.9, 782.4, 0.25, 0.5)
        if a > 0:
            q = (P[0, 0], P[0, 1], P[0, 2] + 3.0); KG.schild(o, q, "%d m" % (int(round(d / 10.0)) * 10), a, dx=120, dy=-90, size=34, fill=AMBER, dot=False)
        KG.schild(o, self.fl_ende, "15 MIN UPHILL", pulse(ta, 786.3, 789.0, 0.3, 0.4), dx=-60, dy=-110, size=30, fill=AMBER, sub="not taken")
        KG.quelle(o, "MARK 14:42", pulse(ta, 791.4, 795.2, 0.3, 0.3))
        KG.tafel(o, "THE SIGNAL: A KISS", None, pulse(ta, 798.6, 804.4, 0.3, 0.3)); KG.quelle(o, "MARK 14:44–45", pulse(ta, 798.6, 804.4, 0.3, 0.3))
        KG.quelle(o, "MARK 14:47", pulse(ta, 804.8, 809.5, 0.3, 0.2))
        KG.tafel(o, "JOHN: IT WAS PETER", None, pulse(ta, 809.7, 813.2, 0.25, 0.3)); KG.quelle(o, "JOHN 18:10", pulse(ta, 809.7, 813.2, 0.25, 0.3))
        KG.quelle(o, "MARK 14:50", pulse(ta, 813.6, 822.2, 0.3, 0.3))
        KG.tafel(o, "A YOUNG MAN ESCAPES", "not one of the twelve", pulse(ta, 822.7, 828.2, 0.3, 0.3)); KG.quelle(o, "MARK 14:51–52", pulse(ta, 822.7, 828.2, 0.3, 0.3))
        # die Elf und der Eine: Punktreihe, die verlischt
        a = ramp(ta, 813.4, 814.0) * (1 - ramp(ta, 834.6, 835.4))
        if a > 0:
            aa = a * (1 - pulse(ta, 822.5, 828.4, 0.2, 0.2)); o.plate((70, 938, 500, 1000), 0.85 * aa); td = np.sort(self.ftd)
            for i in range(11):
                an = 1.0 - ramp(ta, td[i], td[i] + 0.25); o.dot((104 + 30 * i, 969), 7.5, KG.BLAU_T if an > 0.5 else (60, 70, 90), aa * (0.35 + 0.65 * an))
            o.dot((104 + 30 * 11 + 22, 969), 11.0, KG.BLAU_T, aa)
        if ta > 830.0: KG.schild(o, (jx, jy, jz + 2.4), "ONE IS LEFT", pulse(ta, 830.2, 835.0, 0.3, 0.5), dx=170, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        # Uhr: Donnerstag; Uhrzeiten nach dem Drehbuch (nicht ueberliefert) – deshalb mit "≈"
        if ta < 767.6: zus = "≈ 10 PM"
        else:
            mn = 30 + int(np.clip((self.d_tor - d) / 72.0, 0, 9)) if ta > 778.3 else 30; zus = "≈ 11:%02d PM" % mn
        # Anfang = Schlussstand der Uhr von k09 (Klammer "24 H", Marke "SABBATH · SUNSET"); die Klammer geht weich, die Marke wechselt ueber Null
        if ta < 725.6: KG.uhr(o, 4, 1.0, marke=(5, "SABBATH · SUNSET", 1.0 - ramp(ta, 724.9, 725.6)), spanne=(4, 5, "24 H", 1.0 - ramp(ta, 724.4, 725.4), 1.0))
        else: KG.uhr(o, 4, 1.0, zusatz=zus if ta > 726.8 else None, marke=(5, "PASSOVER", ramp(ta, 725.6, 726.4)))
        if teil is not None: return R.end(None, bloom=0.55, thr=1.0, vig=0.35), (o.im if o.used else None)
        return R.end(o.im if o.used else None, bloom=0.55, thr=1.0, vig=0.35)

    def lichter(self, ta, cam):
        """Leuchtende Marken: die Zwoelf (blau), die Fackeln (warm), der junge Mann (blass). Jede Marke waechst mit IHREM Abstand zur Kamera (gleich
        gross im Bild); in der Nahsicht (unter ~80 m) tragen die Figuren selbst, die Marken verschwinden."""
        eye = np.asarray(cam.eye, float)
        def gr(P, f=0.0068, lo=0.0, hi=6.5):
            P = np.asarray(P, float).reshape(-1, 3); dd = np.linalg.norm(P - eye, axis=1); return np.clip(dd * f, lo, hi) * np.clip((dd - 75.0) / 70.0, 0, 1), dd
        jx, jy, jz, ja, art, st, ju_ = self.jesus(ta); hoch = ramp(ta, 741.5, 744.5)
        if ta < 744.6:                                                                                           # unterwegs: Kette auf dem Weg, sammelt sich dann am Platz
            sg = self.s_gruppe(ta); u = ease(ramp(ta, 742.6, 744.6)); Pb = []; Vb = []
            for i in range(12):
                p = self.ort(sg - 2.4 * i); w = self.ort_ang(sg - 2.4 * i); la = math.sin(i * 2.4) * 1.1; p[0] += -math.sin(w) * la; p[1] += math.cos(w) * la
                q = np.array([*self.gp[i - 1], self.gz[i - 1]]) if i > 0 else np.array([*self.je, self.gh(*self.je)]); p = p + (q - p) * u
                Pb.append(p); Vb.append((1.0 if i == 0 else 0.55) * ramp(sg - 2.4 * i, 1.0, 12.0))
            Pb = np.array(Pb); g_, dd = gr(Pb); Pb[:, 2] += 2.25 + g_ * 0.5 + 4.2 * hoch; self.p_bl.draw(Pb, g_ * np.array(Vb), KG.BLAU, emis=0.6)
        else:
            Pb = [(jx, jy, jz)]; Vb = [1.0 + 0.25 * ramp(ta, 830.0, 831.0)]
            for i, (art_, x, y, z, a, st_, v) in enumerate(self.junger_stand(ta)):
                Pb.append((x, y, z)); Vb.append((0.55 + 0.45 * ramp(ta, 813.4, 815.0)) * v * (1.0 - 0.25 * st_ if art_ == "schlaf" else 1.0))
            Pb = np.array(Pb); g_, dd = gr(Pb); Pb[:, 2] += 2.25 + g_ * 0.5 + 4.2; gb = g_ * np.array(Vb); w11 = ease(ramp(ta, 830.6, 835.4))
            if w11 > 0:                                                                                           # Schluss: die Marke des Einen wird zur Marke, mit der k11 beginnt (Ort, Groesse, Leuchten)
                g11 = float(np.clip(np.linalg.norm(eye - self.j11) / 190.0, 0.55, 7.5)) * 0.42; q = Pb[0] + (self.j11 - Pb[0]) * w11; gq = gb[0] + (1.15 * g11 - gb[0]) * w11
                self.R.ctx.depth_func = "1"; self.p_bl.draw(q[None], gq, KG.BLAU, emis=0.8, alpha=0.5 * w11); self.R.ctx.depth_func = "<"; self.p_bl.draw(q[None], gq, KG.BLAU, emis=0.6 + 0.5 * w11)
                if len(Pb) > 1: self.p_bl.draw(Pb[1:], gb[1:], KG.BLAU, emis=0.6)
            else: self.p_bl.draw(Pb, gb, KG.BLAU, emis=0.6)
            if ta > 813.4:                                                                                       # kurze Spuren hinter den Fliehenden
                Sp = []
                for k in range(1, 7):
                    for (art_, x, y, z, a, st_, v) in self.junger_stand(ta - 0.22 * k):
                        if art_ == "renn": Sp.append((x, y, z, 0.5 * (1 - k / 7.5) * float(1.0 - ramp(ta, 828.2, 829.0))))
                if Sp: Sp = np.array(Sp); g_, dd = gr(Sp[:, :3]); Q = Sp[:, :3].copy(); Q[:, 2] += 2.25 + g_ * 0.5 + 4.2; self.p_sp.draw(Q, g_ * Sp[:, 3], KG.BLAU, emis=0.35)
        if ta > 771.0:
            P, A, V, Gt, St, d = self.fackeln(ta); g_, dd = gr(P, 0.0034, 0.0, 3.0); Q = P.copy(); Q[:, 2] += 2.3 + g_ * 0.3
            gf = g_ * V * (1.0 + 0.22 * np.sin(ta * 11.0 + self.tph)); w11 = ease(ramp(ta, 830.6, 835.4))
            if w11 > 0:                                                                                           # Schluss: Fackelmarken genau auf den Ring, mit dem k11 beginnt
                g11 = float(np.clip(np.linalg.norm(eye - self.j11) / 190.0, 0.55, 7.5)) * 0.42; Q = Q + (self.r11 - Q) * w11; gf = gf + (0.50 * g11 * (1.0 + 0.16 * np.sin(ta * 9.0 + self.ph11)) - gf) * w11
                col = tuple(a_ + (b_ - a_) * w11 for a_, b_ in zip(FEUER, self.F11)); self.R.ctx.depth_func = "1"; self.p_fk.draw(Q, gf, col, emis=0.9, alpha=0.30 * w11); self.R.ctx.depth_func = "<"; self.p_fk.draw(Q, gf, col, emis=1.1 + 0.4 * w11)
            else: self.p_fk.draw(Q, gf, FEUER, emis=1.1)
        jm = self.jung(ta)
        if jm is not None:
            a = pulse(ta, 822.6, 828.6, 0.3, 0.6); q = np.array([[jm[0], jm[1], jm[2]]]); g_, dd = gr(q); q[:, 2] += 2.25 + g_ * 0.5 + 4.2; self.p_x.draw(q, g_ * 0.6 * a, BLASS, emis=0.7)

if __name__ == "__main__": run(Szene())
