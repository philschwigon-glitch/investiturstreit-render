"""Hauptmodell 1: Truppenuebungsplatz Lager Lechfeld, Oktober 1914 (Vogelperspektive, Kamera nicht naeher als ~60 m; Nahes nur in der Lupe).
LAGE NACH QUELLEN (quellen/recherche-lechfeld-lage.md, data/lechfeld-osm.json): Ursprung = Wasserturm (steht noch). Das Modell liegt im LAGERRASTER:
y = laengs der Bahn nach Norden (18,8 Grad oestlich von geographisch Nord), x = quer nach Osten. Geographisch (Ost, Nord) -> Modell: lager(). Meter.
BELEGT: Lager oestlich der Bahn (205 m), Wasserturm, Lazarett westlich der Bahn, Bahnhof, Wiese noerdlich des Turms, Massivbau-Viertel im Norden,
Barackenfeld als langer Streifen im Sueden, Windschutz-Waldstreifen, Heide nach Osten bis zum Lech, Orte, Wallfahrtskirche Klosterlechfeld.
PLAUSIBEL (aus Luftbild 1944/45 und Postkarten): Lagerstrasse 45 m westlich am Turm, Kaserne, Chaussee mit Allee, Barackenraster.
ANGENOMMEN: Einzelbauten im Massivbau-Viertel, Exerzierplatz, Schiessbahnen (Lage und Schussrichtung unbekannt), Orte von Feldaltar, Unterricht, Gewehrausgabe."""
import drei as _drei
import sys, math, json, os, numpy as np
import drei, innen as I, front, heimat, ort, bauten
from drei import Geo

FG = np.array(front.FELDGRAU); HAUT = np.array(I.SKIN)
ACHSE = 18.8                                                # Modell-Nord liegt so viele Grad oestlich von geographisch Nord
def lager(x, y): return (0.947 * x - 0.322 * y, 0.322 * x + 0.947 * y)
BAHN = -205.0; CHAUS = -150.0; STR = -45.0; MSTR = 111.0    # Bahn, Chaussee, Lagerstrasse am Turm, Mittlere Lagerstrasse (x)
BF = (11.0, -1500.0, 211.0, -160.0)                         # Barackenfeld x0, y0, x1, y1
WIESE = (-38.0, 20.0, 102.0, 168.0)                         # Wiese noerdlich des Turms (belegt, Postkarte 1914)
EX = (236.0, -560.0, 424.0, -215.0)                         # Exerzierplatz (angenommen) x0, y0, x1, y1
ALTAR = (32.0, 50.0); UNT = (300.0, -178.0); AUSG = (-40.5, -95.0); FEUER = (520.0, -700.0); ZIEL_X = 820.0
MARSCH_Y = -140.0                                           # Querweg noerdlich des Barackenfelds, weiter als Heideweg nach Osten (Ausmarsch)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "lechfeld-osm.json")

def band(g, pts, b, col, z, r=None, teil=60.0):
    """Flaches Band (Weg, Gleisbett, Fluss) entlang einer Linie; lange Stuecke werden geteilt, Farbe leicht wechselnd."""
    P = [np.asarray(pts[0], float)]
    for p in pts[1:]:
        p = np.asarray(p, float); n = max(1, int(np.linalg.norm(p - P[-1]) / teil))
        for k in range(1, n + 1): P.append(P[-1] + (p - P[-1]) / (n - k + 1))
    P = np.array(P); T = np.gradient(P, axis=0); T /= np.maximum(1e-6, np.linalg.norm(T, axis=1))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1) * (np.asarray(b, float).reshape(-1, 1) if np.ndim(b) else b) / 2
    L = P - N; Rr = P + N; col = np.asarray(col, float); Q = []; C = []
    for i in range(len(P) - 1):
        Q.append([(L[i][0], L[i][1], z), (L[i + 1][0], L[i + 1][1], z), (Rr[i + 1][0], Rr[i + 1][1], z), (Rr[i][0], Rr[i][1], z)]); C.append(col * (1.0 if r is None else r.uniform(0.94, 1.06)))
    g.quads(Q, np.array(C))
def mann(phase=None, col=FG, muetze=True, gepaeck=True, gewehr=True, sitz=False, liegt=False, hut=None, haar=(0.25, 0.20, 0.14), hose=None, amp=1.0, augen=False, nimmt=None, fein=False):
    """Menschenform fuer Exemplar-Mengen (Blick +x), rund modelliert (Rueckmeldung: keine Bloecke). phase = Gehzyklus 0..1 (None = steht).
    nimmt = 0..1: steht und nimmt ein Gewehr, das 0,5 m vor ihm quer auf dem Tisch liegt (z 0,87): greifen, vor die Brust heben, auf die linke Schulter legen."""
    F = 2 if fein else 1; limb = lambda g_, a_, b_, r1, r2, c_, n=6: I.limb(g_, a_, b_, r1, r2, c_, n * F)                      # fein = doppelt so viele Seiten (fuer Figuren nah an der Kamera)
    g = Geo(); col = np.asarray(col, float); hose = col * 0.84 if hose is None else np.asarray(hose, float); a = 0.0 if phase is None else 0.50 * amp * math.sin(2 * math.pi * phase)
    led = (0.30, 0.20, 0.12); mz = (0.50, 0.50, 0.45) if hut is None else hut
    def rumpf(M):
        b = Geo(); b.revolve([(0.0, 0.0), (0.150, 0.02), (0.168, 0.16), (0.186, 0.42), (0.170, 0.56), (0.075, 0.63), (0.0, 0.64)], 10 * F, col); I.add(g, b, M @ I.sc(0.72, 1.12, 1.0))
        r = Geo(); r.revolve([(0.172, 0.13), (0.178, 0.155), (0.172, 0.18)], 10 * F, led); I.add(g, r, M @ I.sc(0.72, 1.12, 1.0))
    def kopf(p):
        g.sphere(p, 0.108, HAUT, 0.0, 8 * F, 6 * F); limb(g, (p[0], p[1], p[2] - 0.16), (p[0], p[1], p[2] - 0.06), 0.055, 0.05, HAUT, 5)
        if fein and hut is None and muetze: limb(g, (p[0], p[1], p[2] - 0.175), (p[0], p[1], p[2] - 0.135), 0.066, 0.062, (0.80, 0.10, 0.08), 8)   # roter Kragen wie beim Landser
        if augen and _kopf.OHNE:                                                                                               # Runde 10 (Nutzer, 4:54): Koepfe ohne Gesicht gelten auch fuer Mengen -> statt Augen/Nase nur Ohren
            for sd in (1, -1): o_ = Geo(); o_.sphere((0, 0, 0), 1.0, np.asarray(HAUT, float) * 0.96, 0.0, 6, 4); I.add(g, o_, I.tr(p[0] + 0.002, sd * 0.104, p[2] + 0.002) @ I.sc(0.011, 0.006, 0.016))
        elif augen:                                                                                                            # zwei ruhige Augenpunkte (nur wo die Menge nah an der Kamera steht; Vorgabe aus)
            for sd in (1, -1):                                                                                                 # klein und flach wie bei gesicht(): Auge, Braue; dazu Nasenkeil (keine schwarzen Kugeln)
                a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.11, 0.09, 0.08), 0.0, 6, 4); I.add(g, a_, I.tr(p[0] + 0.097, sd * 0.036, p[2] + 0.011) @ I.sc(0.005, 0.0067, 0.0081))
                limb(g, (p[0] + 0.099, sd * 0.022, p[2] + 0.027), (p[0] + 0.095, sd * 0.051, p[2] + 0.025), 0.0026, 0.002, np.asarray(haar, float) * 0.9, 4)
            limb(g, (p[0] + 0.100, 0, p[2] + 0.014), (p[0] + 0.112, 0, p[2] - 0.016), 0.005, 0.0073, np.asarray(HAUT, float) * 0.95, 5)
        if muetze:
            limb(g, (p[0], p[1], p[2] + 0.045), (p[0], p[1], p[2] + 0.135), 0.118, 0.126, mz, 9)
            if hut is None: sch = Geo(); sch.sphere((0, 0, 0), 1.0, (0.10, 0.10, 0.11), 0.0, 6, 3); I.add(g, sch, I.tr(p[0] + 0.12, p[1], p[2] + 0.055) @ I.sc(0.085, 0.10, 0.014))
        else: hh = Geo(); hh.sphere((0, 0, 0), 1.0, haar, 0.0, 8, 5); I.add(g, hh, I.tr(p[0] - 0.012, p[1], p[2] + 0.028) @ I.sc(0.108, 0.110, 0.095))
    def hand_(el, ha, sd, griff=False):                                                                                        # fein = Hand mit Fingern wie bei den ausgearbeiteten Figuren (Runde 5: EIN Figurentyp nah an der Kamera)
        if not (fein and I.HAND): g.sphere(tuple(ha), 0.044, HAUT, 0.0, 5 * F, 3 * F); return
        d_ = np.asarray(ha, float) - np.asarray(el, float); d_ /= np.linalg.norm(d_); I._hand(g, np.asarray(ha, float) - d_ * 0.035, d_, np.array([0.0, -sd, 0.0]), 1.0, HAUT, 1.15 if griff else 0.45)
    def stiefel(kn, fu, vor=(1.0, 0.0)):
        limb(g, (kn[0] + (fu[0] - kn[0]) * 0.25, fu[1], kn[2] + (fu[2] - kn[2]) * 0.25), fu, 0.074, 0.066, led, 6); limb(g, (fu[0] - 0.03 * vor[0], fu[1], fu[2] - 0.03 * vor[1]), (fu[0] + 0.15 * vor[0], fu[1], fu[2] + 0.15 * vor[1]), 0.062, 0.05, led, 5)
    if liegt:
        b = Geo(); b.sphere((0, 0, 0), 1.0, col, 0.0, 9, 6); I.add(g, b, I.tr(0.16, 0, 0.15) @ I.sc(0.36, 0.21, 0.14))
        for sd in (1, -1): limb(g, (-0.12, sd * 0.09, 0.12), (-0.62, sd * 0.15, 0.09), 0.085, 0.07, hose, 6); stiefel((-0.62, sd * 0.15, 0.09), (-1.0, sd * 0.17, 0.07), (-1.0, 0.0)); limb(g, (0.40, sd * 0.20, 0.20), (0.72, sd * 0.10, 0.10), 0.05, 0.045, col, 5)
        muetze_ = muetze; kopf((0.62, 0, 0.26)); limb(g, (0.35, 0.08, 0.2), (1.55, 0.02, 0.26), 0.022, 0.016, (0.26, 0.17, 0.10), 5); return g
    if sitz:
        rumpf(I.tr(0, 0, 0.10))
        for sd in (1, -1):
            limb(g, (0.02, sd * 0.09, 0.14), (0.42, sd * 0.11, 0.30), 0.085, 0.075, hose, 6); stiefel((0.42, sd * 0.11, 0.30), (0.56, sd * 0.11, 0.07)); limb(g, (0.0, sd * 0.215, 0.66), (0.10, sd * 0.20, 0.40), 0.052, 0.046, col, 5); limb(g, (0.10, sd * 0.20, 0.40), (0.34, sd * 0.13, 0.36), 0.046, 0.04, col, 5); g.sphere((0.36, sd * 0.13, 0.36), 0.042, HAUT, 0.0, 5 * F, 3 * F)
        kopf((0.02, 0, 0.87)); return g
    if phase is not None and I.MOCAP:                                                                                          # Gang aus einer echten Bewegungsaufnahme (code/mocap.py); phase 0,25 = linker Fuss vorn wie bisher
        import mocap; P = mocap.pose("gehen", phase - 0.25, 1.03, weg=1.5); T = P["T"]; tp = lambda p: tuple((T @ np.array([p[0], p[1], p[2], 1.0]))[:3]); ku = 0.55 + 0.45 * amp
        for k, sd in enumerate((1, -1)):
            hip = P["huefte"][k]; fz = np.array(P["fuss"][k]); fz[0] *= ku; kn, fu = I._ik(hip, fz, 0.45, 0.41, P["pol"][k]); pi_ = float(np.clip(P["pitch"][k], -0.5, 1.1)) * ku
            limb(g, tuple(hip), tuple(kn), 0.088, 0.076, hose, 6); limb(g, tuple(kn), tuple(fu), 0.074, 0.066, hose, 6); stiefel(tuple(kn), tuple(fu), (math.cos(pi_), -math.sin(pi_)))
            sh = np.array(tp((0.0, sd * 0.225, 0.56))); el = sh + P["ob"][k] * 0.30; ha = el + P["un"][k] * 0.27
            if gewehr and sd > 0: el, ha = I._ik(sh, np.array(tp((0.21, 0.17, 0.11))), 0.30, 0.27, (-0.35, 0.75, -1.0))                # „Gewehr ueber“: linke Hand am Kolben
            limb(g, tuple(sh), tuple(el), 0.056, 0.048, col, 5); limb(g, tuple(el), tuple(ha), 0.048, 0.042, col, 5); hand_(el, ha, sd, gewehr and sd > 0)
        rumpf(T @ I.tr(0, 0, -0.04)); kopf(tp((0.02, 0, 0.72)))
        if gepaeck:
            b = Geo(); b.sphere((0, 0, 0), 1.0, (0.36, 0.27, 0.17), 0.0, 7, 5); I.add(g, b, T @ I.tr(-0.20, 0, 0.35) @ I.sc(0.10, 0.17, 0.20)); mr = (0.40, 0.41, 0.37)
            limb(g, tp((-0.21, -0.17, 0.56)), tp((-0.21, 0.17, 0.56)), 0.045, 0.045, mr, 6)
            for sd in (1, -1): limb(g, tp((-0.21, sd * 0.185, 0.56)), tp((-0.21, sd * 0.185, 0.22)), 0.045, 0.042, mr, 6)
        if gewehr: limb(g, tp((0.22, 0.17, 0.10)), tp((-0.30, 0.24, 1.20)), 0.026, 0.012, (0.26, 0.17, 0.10), 5)
        return g
    gw = None; hz = (None, None); KO, MU = np.array((0.22, 0.17, 0.96)), np.array((-0.30, 0.24, 2.06))                         # Gewehr ueber: Kolben vor dem Leib in der linken Hand, Lauf auf der linken Schulter
    if phase is None and gewehr and nimmt is None: gw = (KO, MU); hz = (KO + (0, 0, 0.02), None)
    if nimmt is not None:
        sm = lambda a_, b_, x: (lambda v: v * v * (3 - 2 * v))(min(1.0, max(0.0, (x - a_) / (b_ - a_)))); mix = lambda p, q, f: np.asarray(p, float) * (1 - f) + np.asarray(q, float) * f
        T1, T2 = np.array((0.50, -0.62, 0.87)), np.array((0.50, 0.62, 0.87)); B1, B2 = np.array((0.34, -0.28, 1.02)), np.array((0.24, 0.40, 1.62)); h1, h2, h3 = sm(0.0, 0.28, nimmt), sm(0.30, 0.62, nimmt), sm(0.66, 1.0, nimmt)
        p1 = mix(mix(T1, B1, h2), KO, h3); p2 = mix(mix(T2, B2, h2), MU, h3); ax = (p2 - p1) / np.linalg.norm(p2 - p1); p2 = p1 + ax * 1.25; gw = (p1, p2)
        gl = mix(p1 + ax * 0.82, p1 + ax * 0.02, h3); gr = p1 + ax * 0.40                                                              # linke Hand vorn am Schaft, wandert beim Schultern zum Kolben; rechte am Kolbenhals
        hz = (mix((0.03, 0.235, 0.86), gl, h1), mix(mix((0.03, -0.235, 0.86), gr, h1), (0.03, -0.235, 0.86), sm(0.80, 1.0, nimmt)))
        if nimmt < 0.30: gw = (T1, T2)                                                                                                 # liegt noch auf dem Tisch
    for sd, s_ in ((1, a), (-1, -a)):
        hip = (0.0, sd * 0.085, 0.92); beug = max(0.0, -math.cos(2 * math.pi * (phase or 0.0)) * sd) * 0.5 * amp if phase is not None else 0.0                    # das Schwungbein beugt das Knie
        kn = (math.sin(s_) * 0.45, sd * 0.085, 0.92 - math.cos(s_) * 0.45); fu = (kn[0] + math.sin(s_ - beug) * 0.41, sd * 0.085, max(0.06, kn[2] - math.cos(s_ - beug) * 0.41))
        limb(g, hip, kn, 0.088, 0.076, hose, 6); limb(g, kn, fu, 0.074, 0.066, hose, 6); stiefel(kn, fu)
        sh = (0.0, sd * 0.225, 1.42); el = (math.sin(-s_ * 0.7) * 0.30, sd * 0.24, 1.42 - math.cos(s_ * 0.7) * 0.30); ha = (el[0] + math.sin(-s_ * 0.7 + 0.25) * 0.27, sd * 0.235, el[2] - math.cos(-s_ * 0.7 + 0.25) * 0.27)
        if gw is not None and hz[0 if sd > 0 else 1] is not None: el, ha = I._ik(np.array(sh), np.array(hz[0 if sd > 0 else 1]), 0.30, 0.27, (-0.35, sd * 0.75, -1.0)); el, ha = tuple(el), tuple(ha)
        limb(g, sh, el, 0.056, 0.048, col, 5); limb(g, el, ha, 0.048, 0.042, col, 5); hand_(el, ha, sd, gw is not None and hz[0 if sd > 0 else 1] is not None)
    rumpf(I.tr(0, 0, 0.86)); kopf((0.02, 0, 1.60))
    if gw is not None: limb(g, tuple(gw[0]), tuple(gw[1]), 0.026, 0.012, (0.26, 0.17, 0.10), 5); gewehr = False
    if gepaeck:
        b = Geo(); b.sphere((0, 0, 0), 1.0, (0.36, 0.27, 0.17), 0.0, 7, 5); I.add(g, b, I.tr(-0.20, 0, 1.23) @ I.sc(0.10, 0.17, 0.20)); mr = (0.40, 0.41, 0.37)
        limb(g, (-0.21, -0.17, 1.44), (-0.21, 0.17, 1.44), 0.045, 0.045, mr, 6)
        for sd in (1, -1): limb(g, (-0.21, sd * 0.185, 1.44), (-0.21, sd * 0.185, 1.10), 0.045, 0.042, mr, 6)
    if gewehr: limb(g, (0.10, -0.26, 0.98), (-0.12, -0.24, 1.98), 0.022, 0.014, (0.26, 0.17, 0.10), 5)
    return g

def baracke(g, x, y, r, L=90.0, B=8.0):
    """Mannschaftsbaracke (Postkarte 1911): eingeschossig, hell verputzt, flaches Satteldach, First quer zum Lager, Giebel mit gemauertem Kamin zur Lagerstrasse."""
    a, b, h, f = L / 2, B / 2, 3.1, 4.5; w = np.array((0.90, 0.88, 0.82)) * r.uniform(0.94, 1.03); d = np.array((0.30, 0.30, 0.33)) * r.uniform(0.9, 1.1) if r.random() < 0.75 else np.array((0.44, 0.30, 0.25)) * r.uniform(0.9, 1.1)
    g.box((x - a, y - b, 0.0), (x + a, y + b, h), w); g.box((x - a - 0.05, y - b - 0.05, 0.0), (x + a + 0.05, y + b + 0.05, 0.5), w * 0.72); n = max(5, int(L / 4.4))
    for sd in (1, -1):
        g.quads([[(x - a - 0.4, y + sd * (b + 0.5), h - 0.1), (x + a + 0.4, y + sd * (b + 0.5), h - 0.1), (x + a + 0.4, y, f), (x - a - 0.4, y, f)][::-sd]], d)
        g.tris([[(x + sd * a, y - b, h), (x + sd * a, y + b, h), (x + sd * a, y, f)][::sd]], w * 0.9)
        for i in range(n): u = x - a + (i + 0.5) * L / n; g.box((u - 0.55, y + sd * b - 0.03, 1.1), (u + 0.55, y + sd * b + 0.03, 2.3), (0.12, 0.14, 0.17) if i % 5 != 2 else (0.30, 0.22, 0.14))
        g.box((x + sd * a - 0.04, y - 0.6, 0.0), (x + sd * a + 0.04, y + 0.6, 2.2), (0.30, 0.22, 0.14)); g.box((x + sd * (a - 0.9) - 0.35, y - 0.35, f - 0.5), (x + sd * (a - 0.9) + 0.35, y + 0.35, f + 1.1), (0.55, 0.34, 0.27))
    g.box((x - 0.35, y - 0.35, f - 0.6), (x + 0.35, y + 0.35, f + 1.0), (0.55, 0.34, 0.27))

FREI = [(STR + 2.5, 288, STR + 9.5, 314)]      # hier stehen Gespanne: keine Baeume
def baum(g, x, y, r, art="laub", gr=1.0):
    if any(x0 < x < x1 and y0 < y < y1 for (x0, y0, x1, y1) in FREI): return
    if drei.LOOK and art in ("laub", "klein", "jung"):                                                                         # Runde 7: weiche Kronen (natur.baum). Die alte Form wird in ein Wegwerf-Netz gebaut, damit dieselben Zufallszahlen verbraucht werden (alle Orte bleiben)
        import natur; _baum_alt(Geo(), x, y, r, art, gr); nr = np.random.default_rng(int(abs(x * 131.0 + y * 71.0) * 10) % 2147483647)
        if art == "jung":
            natur.baum(nr, nr.uniform(2.5, 3.1), nr.uniform(1.25, 1.6), natur.HERBST, 2, g=g, x=x, y=y); I.limb(g, (x + 0.30, y, 0), (x + 0.30, y, 1.75), 0.038, 0.032, (0.60, 0.51, 0.36), 5); I.limb(g, (x, y, 1.5), (x + 0.30, y, 1.5), 0.022, 0.022, (0.22, 0.18, 0.14), 4)
        elif art == "klein": h = nr.uniform(6, 9) * gr; natur.baum(nr, h * 0.50, h * 0.36, natur.HERBST + ((0.16, 0.24, 0.17),), 0, g=g, x=x, y=y)
        else: h = nr.uniform(7, 11) * gr; natur.baum(nr, h * 0.52, h * 0.40, natur.HERBST, 1, ("rund", "hoch", "breit")[int(nr.integers(3))], g=g, x=x, y=y)
        return
    _baum_alt(g, x, y, r, art, gr)
def _baum_alt(g, x, y, r, art="laub", gr=1.0):
    if art == "jung":                                                                                                          # gepfaehlter junger Alleebaum (Postkarte 1914): Stamm mit Astgabel, Pfahl mit Band, Krone aus vielen ueberlappenden Ballen (unten dunkler, oben licht), Herbstfarben
        hh = r.uniform(2.6, 3.3); c0 = np.array(((0.52, 0.43, 0.17), (0.58, 0.39, 0.14), (0.42, 0.43, 0.18), (0.62, 0.47, 0.15), (0.47, 0.30, 0.13))[int(r.integers(5))]); st = (0.27, 0.20, 0.14); nx_ = r.uniform(-0.12, 0.12)
        I.limb(g, (x, y, 0), (x + nx_, y, hh), 0.085, 0.055, st, 6); I.limb(g, (x + 0.30, y, 0), (x + 0.30, y, 1.75), 0.038, 0.032, (0.60, 0.51, 0.36), 5); I.limb(g, (x + nx_ * 0.5, y, 1.5), (x + 0.30, y, 1.5), 0.022, 0.022, (0.22, 0.18, 0.14), 4)
        kr = r.uniform(1.15, 1.5); cz = hh + kr * 0.75
        for k in range(3): a_ = k * 2.1 + r.uniform(0, 0.6); I.limb(g, (x + nx_, y, hh - 0.15), (x + nx_ + 0.55 * kr * math.cos(a_), y + 0.55 * kr * math.sin(a_), hh + 0.5 * kr), 0.045, 0.025, st, 4)
        for k in range(11):
            a_ = k * 2.4 + r.uniform(-0.3, 0.3); e_ = (k / 10.0) * 1.9 - 0.75; rr = kr * 0.62 * math.cos(e_ * 0.8); q = (x + nx_ + rr * math.cos(a_), y + rr * math.sin(a_), cz + kr * 0.55 * math.sin(e_))
            g.sphere(q, kr * r.uniform(0.40, 0.52), c0 * (0.80 + 0.16 * (k / 10.0)) * r.uniform(0.93, 1.07), 0.0, 8, 6)
        g.sphere((x + nx_, y, cz), kr * 0.62, c0 * 0.86, 0.0, 8, 6)
    elif art == "klein":                                    # billig, fuer Waldstreifen, Alleen, Auwald (viele)
        h = r.uniform(6, 9) * gr; I.limb(g, (x, y, 0), (x, y, h * 0.5), 0.16, 0.12, (0.27, 0.20, 0.14), 4); c = np.array(((0.50, 0.40, 0.16), (0.40, 0.42, 0.18), (0.56, 0.34, 0.14), (0.30, 0.36, 0.17), (0.16, 0.24, 0.17))[int(r.integers(5))]) * r.uniform(0.85, 1.12)
        g.sphere((x, y, h * 0.68), h * 0.30, c, 0.0, 6, 4); g.sphere((x + r.uniform(-0.8, 0.8), y + r.uniform(-0.8, 0.8), h * 0.86), h * 0.20, c * 1.08, 0.0, 5, 3)
    elif art == "fichte":
        h = r.uniform(9, 14) * gr; I.limb(g, (x, y, 0), (x, y, h * 0.3), 0.22, 0.18, (0.25, 0.19, 0.13), 6); c = np.array((0.14, 0.22, 0.16)) * r.uniform(0.85, 1.15)
        for k in range(3): g.revolve([(h * 0.24 * (1 - k * 0.22), h * (0.2 + k * 0.22)), (0.0, h * (0.55 + k * 0.22))], 8, c * (1 + 0.08 * k), center=(x, y, 0))
    else:
        h = r.uniform(7, 11) * gr; I.limb(g, (x, y, 0), (x, y, h * 0.55), 0.26, 0.16, (0.27, 0.20, 0.14), 6); c = np.array(((0.52, 0.40, 0.16), (0.44, 0.43, 0.18), (0.56, 0.33, 0.14))[int(r.integers(3))]) * r.uniform(0.85, 1.12)
        for k in range(4): g.sphere((x + r.uniform(-1.2, 1.2) * gr, y + r.uniform(-1.2, 1.2) * gr, h * r.uniform(0.6, 0.9)), h * r.uniform(0.2, 0.3), c * r.uniform(0.9, 1.1), 0.0, 7, 5)

def buschel(g, x0, y0, x1, y1, n, r, heide=False, meide=None, gras=False):
    """Grasbueschel (je zwei gekreuzte Dreiecke), auf der Heide dazu Wacholder, Heidekraut-Polster, Kiesel und Maulwurfshuegel (Lechfeldheide: magere Schotterheide)."""
    T = []; C = []
    for i in range(n if gras else 0):                                                 # Rueckmeldung: die spitzen Grasbueschel sahen wie komische Buesche aus -> aus (gras=False)
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if meide is not None and meide(x, y): continue
        h_ = r.uniform(0.10, 0.26); w_ = r.uniform(0.12, 0.26); a_ = r.uniform(0, 3.14); c_ = np.array(((0.50, 0.50, 0.28), (0.56, 0.52, 0.31), (0.46, 0.50, 0.27), (0.60, 0.54, 0.33))[int(r.integers(4))]) * r.uniform(0.92, 1.12)
        for b_ in (a_, a_ + 1.57): dx, dy = w_ * math.cos(b_), w_ * math.sin(b_); T.append([(x - dx, y - dy, 0.02), (x + dx, y + dy, 0.02), (x + 0.3 * dx, y + 0.3 * dy, h_)]); T.append([(x + dx, y + dy, 0.02), (x - dx, y - dy, 0.02), (x - 0.3 * dx, y - 0.3 * dy, h_)]); C += [c_, c_ * 1.25]
    if T: g.tris(np.array(T), np.repeat(np.array(C)[:, None, :], 3, 1))
    if heide:
        for i in range(n // 60):
            x, y = r.uniform(x0, x1), r.uniform(y0, y1); k = r.random()
            if meide is not None and meide(x, y): continue
            if k < 0.22: hh = r.uniform(1.2, 3.2); g.revolve([(hh * 0.22, 0.0), (hh * 0.26, hh * 0.3), (hh * 0.12, hh * 0.8), (0.0, hh)], 7, np.array((0.20, 0.27, 0.19)) * r.uniform(0.85, 1.1), center=(x, y, 0))                 # Wacholder
            elif k < 0.62: rr = r.uniform(0.4, 1.1); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, np.array(((0.36, 0.26, 0.30), (0.30, 0.30, 0.18), (0.42, 0.33, 0.22))[int(r.integers(3))]) * r.uniform(0.85, 1.1), 0.0, 6, 4); I.add(g, m_, I.tr(x, y, rr * 0.2) @ I.sc(rr, rr * r.uniform(0.7, 1.0), rr * 0.4))   # Heidekraut, verblueht
            elif k < 0.85: rr = r.uniform(0.12, 0.3); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, np.array((0.62, 0.60, 0.56)) * r.uniform(0.8, 1.1), 0.0, 5, 3); I.add(g, m_, I.tr(x, y, rr * 0.3) @ I.sc(rr, rr * 0.8, rr * 0.5))                  # Lechkiesel
            else: rr = r.uniform(0.25, 0.45); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, (0.30, 0.24, 0.17), 0.0, 6, 3); I.add(g, m_, I.tr(x, y, 0.0) @ I.sc(rr, rr, rr * 0.55))                                                        # Maulwurfshuegel

def wallfahrtskirche(g, x, y):
    """Maria Hilf, Klosterlechfeld (belegt): Rotunde im Osten (1603) mit gruener Kupferkuppel und Laterne, Langhaus im Westen mit rotem Ziegeldach,
    zwei runde Seitenkapellen mit roten Kuppeln und gruenen Zwiebellaternen, Kloster suedlich als Vierfluegelbau. Im Lagerraster vereinfacht achsparallel."""
    w = (0.93, 0.91, 0.85); ku = (0.38, 0.58, 0.48); rot = (0.58, 0.28, 0.20)
    g.revolve([(10.0, 0.0), (10.0, 12.0)], 20, w, center=(x + 10, y, 0)); g.revolve([(12.5, 0.0), (12.5, 4.5), (10.0, 6.0)], 20, w, center=(x + 10, y, 0)); g.revolve([(12.6, 4.5), (10.0, 6.2)], 20, ku, center=(x + 10, y, 0.05))
    g.revolve([(10.3, 12.0), (9.4, 15.5), (7.2, 18.5), (4.0, 20.6), (2.2, 21.2)], 20, ku, center=(x + 10, y, 0)); g.revolve([(2.0, 21.0), (2.0, 24.5)], 10, w, center=(x + 10, y, 0)); g.revolve([(2.3, 24.5), (2.7, 25.6), (1.6, 27.0), (0.3, 28.6), (0.0, 30.5)], 10, ku, center=(x + 10, y, 0))
    ort.haus(g, x - 14, y, 0.0, 14.0, 28.0, 11.0, 90.0, w, rot, fenster=False)
    for sd in (-1, 1):
        g.revolve([(4.6, 0.0), (4.6, 8.0)], 14, w, center=(x - 1, y + sd * 10.5, 0)); g.revolve([(4.9, 8.0), (4.6, 10.0), (3.0, 12.2), (1.2, 13.2)], 14, rot, center=(x - 1, y + sd * 10.5, 0)); g.revolve([(1.0, 13.0), (1.0, 14.6), (1.4, 15.2), (0.7, 16.4), (0.0, 17.8)], 8, ku, center=(x - 1, y + sd * 10.5, 0))
    for (dx, dy, bw, bd, an) in ((-22.0, -22.0, 9.0, 44.0, 90.0), (-22.0, -52.0, 9.0, 44.0, 90.0), (-40.0, -37.0, 9.0, 30.0, 0.0), (-4.0, -37.0, 9.0, 30.0, 0.0)): ort.haus(g, x + dx, y + dy, 0.0, bw, bd, 7.0, an, w, rot, fenster=False)
    g.revolve([(7.0, 0.0), (7.0, 3.0), (5.0, 3.0), (5.0, 5.0)], 14, (0.80, 0.78, 0.72), center=(x + 123, y + 8, 0))                                                            # Kalvarienberg
    for dx_, hh in ((-1.8, 8.0), (0.0, 9.5), (1.8, 8.0)): g.box((x + 123 + dx_ - 0.1, y + 7.9, 5.0), (x + 123 + dx_ + 0.1, y + 8.1, hh), (0.25, 0.18, 0.12)); g.box((x + 123 + dx_ - 0.7, y + 7.9, hh - 1.1), (x + 123 + dx_ + 0.7, y + 8.1, hh - 0.9), (0.25, 0.18, 0.12))

def rad(w, x, y, R=0.6, col=(0.24, 0.18, 0.11)):
    """Speichenrad in der x-z-Ebene: Felge mit Eisenreifen, 12 Speichen, Nabe."""
    f = Geo(); f.revolve([(R - 0.07, -0.035), (R, -0.035), (R, 0.035), (R - 0.07, 0.035), (R - 0.07, -0.035)], 20, col); f.revolve([(R, -0.04), (R + 0.012, -0.04), (R + 0.012, 0.04), (R, 0.04)], 20, (0.13, 0.13, 0.14))
    f.revolve([(0.0, -0.10), (0.085, -0.10), (0.11, 0.0), (0.085, 0.10), (0.0, 0.10)], 10, (0.20, 0.15, 0.10)); I.add(w, f, I.tr(x, y, R) @ I.rx(math.pi / 2))
    for k in range(12): a = k * math.pi / 6; I.limb(w, (x, y, R), (x + (R - 0.05) * math.cos(a), y, R + (R - 0.05) * math.sin(a)), 0.022, 0.018, col, 4)
def wagen(g, x, y, ang, r, last="kisten", pferde=2):
    """Zweispaenniger Heereswagen (lokal: Deichsel nach +x): Kastenwagen mit Speichenraedern (hinten groesser), Kutschbock, Bremse; Last Kisten oder Plane ueber Spriegeln."""
    w = Geo(); gr_ = np.array((0.36, 0.38, 0.33)); w.box((-2.0, -0.72, 0.86), (1.55, 0.72, 0.94), gr_ * 0.9)
    for sd in (-1, 1):
        w.box((-2.0, sd * 0.72 - 0.03, 0.94), (1.55, sd * 0.72 + 0.03, 1.40), gr_)
        for k in range(5): w.box((-1.9 + k * 0.82, sd * 0.75 - 0.02, 0.90), (-1.82 + k * 0.82, sd * 0.75 + 0.02, 1.44), gr_ * 0.75)                 # Rungen
        rad(w, -1.25, sd * 0.90, 0.66); rad(w, 1.05, sd * 0.90, 0.52)
    w.box((-2.03, -0.72, 0.94), (-1.97, 0.72, 1.40), gr_); w.box((1.50, -0.72, 0.94), (1.56, 0.72, 1.30), gr_)
    I.limb(w, (-1.25, -0.9, 0.66), (-1.25, 0.9, 0.66), 0.04, 0.04, (0.14, 0.14, 0.15), 5); I.limb(w, (1.05, -0.9, 0.52), (1.05, 0.9, 0.52), 0.04, 0.04, (0.14, 0.14, 0.15), 5)
    w.box((1.0, -0.62, 1.42), (1.48, 0.62, 1.50), (0.30, 0.22, 0.14)); w.box((1.0, -0.62, 1.50), (1.06, 0.62, 1.80), (0.30, 0.22, 0.14)); w.box((1.50, -0.5, 0.80), (1.95, 0.5, 0.86), gr_ * 0.8)      # Kutschbock, Fussbrett
    if last == "kisten":
        for k in range(5): w.box((-1.9 + k * 0.58, -0.64, 0.94), (-1.36 + k * 0.58, 0.64, 1.26 + 0.26 * (k % 2)), np.array((0.50, 0.40, 0.24)) * r.uniform(0.9, 1.1))
    elif last == "plane":
        pl = Geo(); pl.revolve([(0.80, -2.0), (0.80, 0.95)], 12, (0.63, 0.61, 0.50)); pl_ = Geo(); I.add(pl_, pl, I.ry(math.pi / 2)); d = pl_.data(); d = d.reshape(-1, 3, d.shape[-1]) if d.ndim == 2 else d
        ok = d[:, :, 2].min(1) > -0.02; e = Geo(); I.add(e, d[ok].reshape(-1, d.shape[-1]), I.tr(0, 0, 1.38) @ I.sc(1, 0.95, 0.85)); I.add(w, e)
        for k in range(4): xx = -1.9 + k * 0.93; I.limb(w, (xx, -0.76, 1.38), (xx, -0.76, 1.42), 0.03, 0.03, (0.3, 0.22, 0.14), 4)
    I.limb(w, (1.55, 0, 0.70), (4.5, 0, 0.92), 0.04, 0.035, (0.30, 0.22, 0.14), 5); w.box((2.0, -0.75, 0.70), (2.08, 0.75, 0.76), (0.30, 0.22, 0.14))
    for k in range(pferde):
        sy_ = (k - (pferde - 1) / 2) * 0.9; c = np.array(((0.30, 0.20, 0.13), (0.22, 0.16, 0.12), (0.42, 0.30, 0.20))[int(r.integers(3))])
        import leben; I.put(w, leben.pferd(c, kopf_unten=(r.random() < 0.0), geschirr=True), 3.25, sy_, 0.0)   # Runde 10: angespannt = Kopf oben (gesenkt wirkte es von hinten wie ein Nasenbaer)
    I.add(g, w, I.tr(x, y, 0) @ I.rz(ang))

def ausruestung(g, gewehr=None, rucksack=True, muetze=True):
    """Feldausruestung des R.I.R. 16 auf eine front.soldat-Figur (muetze=False) setzen: Wachstuchmuetze mit grauem Ueberzug und Schirm (belegt: Weber),
    Rucksack statt Tornister (belegt), Koppel mit Patronentaschen, Brotbeutel, Feldflasche, Seitengewehr, gerollter Mantel. gewehr: None | "schulter" | "fuss"."""
    sc = g.s; hr = g.hr; d = Geo(); led = (0.34, 0.23, 0.13); tuch = (0.47, 0.46, 0.36)
    ring = Geo(); ring.revolve([(0.204 * sc, 0.232 * sc), (0.210 * sc, 0.238 * sc), (0.210 * sc, 0.278 * sc), (0.204 * sc, 0.284 * sc)], 20, led); I.add(g, ring, g.T @ I.sc(0.70, 1, 1))
    d.box((0.134 * sc, -0.027 * sc, 0.236 * sc), (0.150 * sc, 0.027 * sc, 0.280 * sc), front.MESSING)
    for sd in (1, -1):
        for k in range(3): d.box(((0.118 - k * 0.016) * sc, sd * (0.045 + k * 0.047) * sc - 0.02 * sc, 0.222 * sc), ((0.168 - k * 0.024) * sc, sd * (0.045 + k * 0.047) * sc + 0.02 * sc, 0.292 * sc), led)
        d.box((-0.02 * sc, sd * 0.10 * sc, 0.30 * sc), (0.150 * sc, sd * 0.135 * sc, 0.575 * sc), led) if rucksack else None                      # Tragriemen (liegen flach auf der Brust)
    d.box((-0.17 * sc, -0.225 * sc, 0.085 * sc), (-0.01 * sc, -0.165 * sc, 0.235 * sc), tuch); d.sphere((0.02 * sc, -0.215 * sc, 0.13 * sc), 0.052 * sc, (0.36, 0.33, 0.25), 0.0, 8, 6)    # Brotbeutel, Feldflasche (rechts)
    I.limb(d, (-0.02 * sc, 0.215 * sc, 0.24 * sc), (-0.10 * sc, 0.235 * sc, -0.12 * sc), 0.016 * sc, 0.012 * sc, (0.10, 0.09, 0.08), 6)                     # Seitengewehr (links)
    if rucksack and drei.LOOK:                                                                                                            # Runde 9 (Nutzer: „komisches schwarzes Ding hinten drauf“): weicher Rucksack mit Klappe und zwei Riemen, Mantelrolle hufeisenfoermig darum, Kochgeschirr als rundes Gefaess mit Riemen obenauf
        def kug(c, r3, col, n=12):
            q = Geo(); q.sphere((0, 0, 0), 1.0, col, 0.0, n, max(6, n * 2 // 3)); I.add(d, q, I.tr(c[0] * sc, c[1] * sc, c[2] * sc) @ I.sc(r3[0] * sc, r3[1] * sc, r3[2] * sc))
        kug((-0.205, 0.0, 0.375), (0.092, 0.158, 0.138), tuch); kug((-0.232, 0.0, 0.432), (0.078, 0.150, 0.088), tuple(c * 0.90 for c in tuch))           # Sack, Klappe
        for sd in (1, -1): I.limb(d, (-0.292 * sc, sd * 0.068 * sc, 0.475 * sc), (-0.300 * sc, sd * 0.068 * sc, 0.315 * sc), 0.0085 * sc, 0.0085 * sc, led, 5); d.box((-0.312 * sc, sd * 0.068 * sc - 0.012 * sc, 0.345 * sc), (-0.296 * sc, sd * 0.068 * sc + 0.012 * sc, 0.365 * sc), front.MESSING)
        man = (0.40, 0.42, 0.40); I.limb(d, (-0.215 * sc, -0.17 * sc, 0.545 * sc), (-0.215 * sc, 0.17 * sc, 0.545 * sc), 0.042 * sc, 0.042 * sc, man, 8)
        for sd in (1, -1): I.limb(d, (-0.215 * sc, sd * 0.185 * sc, 0.545 * sc), (-0.215 * sc, sd * 0.185 * sc, 0.27 * sc), 0.042 * sc, 0.042 * sc, man, 8); d.sphere((-0.215 * sc, sd * 0.185 * sc, 0.548 * sc), 0.043 * sc, man, 0.0, 8, 6)
        for yy in (-0.10, 0.10): I.limb(d, (-0.215 * sc, yy * sc, 0.500 * sc), (-0.215 * sc, yy * sc, 0.592 * sc), 0.0075 * sc, 0.0075 * sc, led, 5)                # Mantelriemen
        kg_ = (0.20, 0.20, 0.21); kug((-0.262, 0.0, 0.585), (0.046, 0.074, 0.058), kg_, 10); kug((-0.262, 0.0, 0.628), (0.043, 0.070, 0.022), tuple(c * 1.25 for c in kg_), 10)   # Kochgeschirr (geschwaerzt), Deckel
        I.limb(d, (-0.262 * sc, 0.0, 0.530 * sc), (-0.262 * sc, 0.0, 0.652 * sc), 0.0075 * sc, 0.0075 * sc, led, 5)
    elif rucksack:
        d.box((-0.305 * sc, -0.155 * sc, 0.255 * sc), (-0.125 * sc, 0.155 * sc, 0.515 * sc), tuch); d.box((-0.325 * sc, -0.10 * sc, 0.29 * sc), (-0.305 * sc, 0.10 * sc, 0.44 * sc), (0.40, 0.39, 0.30)); d.box((-0.345 * sc, -0.062 * sc, 0.33 * sc), (-0.325 * sc, 0.062 * sc, 0.43 * sc), (0.11, 0.11, 0.12))
        man = (0.40, 0.42, 0.40); I.limb(d, (-0.215 * sc, -0.17 * sc, 0.545 * sc), (-0.215 * sc, 0.17 * sc, 0.545 * sc), 0.042 * sc, 0.042 * sc, man, 8)
        for sd in (1, -1): I.limb(d, (-0.215 * sc, sd * 0.185 * sc, 0.545 * sc), (-0.215 * sc, sd * 0.185 * sc, 0.27 * sc), 0.042 * sc, 0.042 * sc, man, 8)
    if gewehr == "schulter":                                                                                                              # „Gewehr ueber“: Kolben in der linken Hand vor dem Leib, Lauf liegt AUF der linken Schulter
        ko = np.array([0.22, 0.17, 0.14]) * sc; mu = np.array([-0.333, 0.245, 1.26]) * sc; ri = (mu - ko) / np.linalg.norm(mu - ko)
        I.limb(d, tuple(ko), tuple(ko + ri * 0.62 * sc), 0.030 * sc, 0.020 * sc, (0.30, 0.19, 0.11), 6); I.limb(d, tuple(ko + ri * 0.55 * sc), tuple(mu), 0.012 * sc, 0.009 * sc, (0.10, 0.10, 0.11), 5)
    if gewehr == "fuss": I.limb(d, (0.10 * sc, -0.27 * sc, -0.50 * sc), (0.10 * sc, -0.25 * sc, 0.21 * sc), 0.020 * sc, 0.011 * sc, (0.30, 0.19, 0.11), 6); I.limb(d, (0.10 * sc, -0.255 * sc, -0.05 * sc), (0.10 * sc, -0.25 * sc, 0.235 * sc), 0.008 * sc, 0.007 * sc, (0.10, 0.10, 0.11), 5)
    I.add(g, d, g.T)
    if muetze and I.KOPF2: import kopf; I.add(g, kopf.muetze(I, hr), g.Hd)
    elif muetze:
        m = Geo(); gr = (0.50, 0.50, 0.45); m.revolve([(hr * 1.00, hr * 0.36), (hr * 1.045, hr * 1.00), (hr * 1.00, hr * 1.09), (0.004, hr * 1.11)], 24, gr); m.revolve([(hr * 1.005, hr * 0.36), (hr * 1.015, hr * 0.50)], 24, tuple(c * 0.9 for c in gr))
        m.box((hr * 0.72, -hr * 0.72, hr * 0.33), (hr * 1.48, hr * 0.72, hr * 0.39), (0.10, 0.10, 0.11)); I.add(g, m, g.Hd)
    return g

_art = [0]
import kopf as _kopf
GESICHT2 = os.environ.get("GESICHT_ALT") is None                                                            # Runde 5: Augen mit Weiss/Iris/Lid, Lippen, Kinn
def gesicht(g, art=None, bart=None, haar=(0.20, 0.15, 0.10), wenzl=False):
    """Ruhiges Gesicht fuer Nahfiguren (Rueckmeldung: keine Kugelwangen, keine Kugelnase): kleine dunkle Augen, schmale Brauen, Nasenruecken als
    flacher Keil, schmaler Mund, Ohren. art = feste Spielart (bei je Bild neu gebauten Figuren IMMER angeben – sonst wechselt das Gesicht von Bild zu Bild
    und flimmert); bart = None | "schnauz"."""
    if art is None: _art[0] += 1; art = _art[0]
    if I.KOPF2: import kopf; I.add(g, kopf.gesicht(I, g.hr, I.SKIN, art, bart, haar, wenzl, geformt=getattr(g, "kopf_art", None) is not None), g.Hd); return g
    hr = g.hr; e = Geo(); v = lambda k: math.sin(art * 2.399 * (k + 1.3)); haut = np.array(I.SKIN, float); dk = (0.11, 0.09, 0.08); ab = 0.36 + 0.02 * v(1); br = np.asarray(haar, float) * 0.9
    for sd in (1, -1):
        if GESICHT2:                                                                                                         # Runde 5: Auge = helles Weiss, dunkle Iris (Farbe je Mann), Oberlid; weiter klein und ruhig
            w_ = Geo(); w_.sphere((0, 0, 0), 1.0, (0.86, 0.84, 0.80), 0.0, 10, 6); I.add(e, w_, I.tr(hr * 0.872, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.052, hr * 0.135, hr * 0.088))
            ir = ((0.20, 0.13, 0.08), (0.24, 0.30, 0.36), (0.16, 0.20, 0.14), (0.12, 0.09, 0.07))[int(abs(v(7)) * 3.99)]; a_ = Geo(); a_.sphere((0, 0, 0), 1.0, ir, 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.898, sd * hr * (ab - 0.008), hr * 0.095) @ I.sc(hr * 0.038, hr * 0.070, hr * 0.082))
            p_ = Geo(); p_.sphere((0, 0, 0), 1.0, (0.04, 0.03, 0.03), 0.0, 6, 4); I.add(e, p_, I.tr(hr * 0.924, sd * hr * (ab - 0.008), hr * 0.095) @ I.sc(hr * 0.018, hr * 0.034, hr * 0.040))
            I.limb(e, (hr * 0.905, sd * hr * (ab - 0.145), hr * 0.190), (hr * 0.872, sd * hr * (ab + 0.150), hr * 0.180), hr * 0.022, hr * 0.018, haut * 0.90, 5)
        else: a_ = Geo(); a_.sphere((0, 0, 0), 1.0, dk, 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.895, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.045, hr * 0.062, hr * 0.075))
        k = 0.02 * v(3); I.limb(e, (hr * 0.915, sd * hr * (ab - 0.15), hr * (0.300 + k)), (hr * 0.865, sd * hr * (ab + 0.17), hr * (0.285 - k)), hr * 0.028, hr * 0.020, br, 5)
        o_ = Geo(); o_.sphere((0, 0, 0), 1.0, haut * 0.96, 0.0, 6, 5); I.add(e, o_, I.tr(hr * 0.02, sd * hr * 0.97, hr * 0.02) @ I.sc(hr * 0.10, hr * 0.05, hr * 0.15))
    nl = 0.26 + 0.04 * v(4); I.limb(e, (hr * 0.93, 0, hr * 0.13), (hr * 1.035, 0, hr * (0.13 - nl)), hr * 0.045, hr * 0.068, haut * 0.95, 6)
    mw = 0.21 + 0.03 * v(5); I.limb(e, (hr * 0.895, -hr * mw, hr * -0.44), (hr * 0.895, hr * mw, hr * -0.44), hr * 0.026, hr * 0.026, (0.42, 0.21, 0.19), 5)
    if GESICHT2:                                                                                                             # Unterlippe, Nasenfluegel (ein Kinn als eigener Koerper sah wie eine Kugel aus -> weggelassen)
        I.limb(e, (hr * 0.900, -hr * mw * 0.7, hr * -0.485), (hr * 0.900, hr * mw * 0.7, hr * -0.485), hr * 0.026, hr * 0.026, (0.66, 0.42, 0.36), 5)
        for sd in (1, -1): n_ = Geo(); n_.sphere((0, 0, 0), 1.0, haut * 0.93, 0.0, 6, 4); I.add(e, n_, I.tr(hr * 0.975, sd * hr * 0.075, hr * (0.13 - nl) + hr * 0.01) @ I.sc(hr * 0.05, hr * 0.045, hr * 0.04))
    if bart == "schnauz":
        for sd in (1, -1): I.limb(e, (hr * 0.955, 0, hr * -0.30), (hr * 0.86, sd * hr * 0.34, hr * -0.37), hr * 0.055, hr * 0.028, br, 5)
    I.add(g, e, g.Hd @ (I.tr(-hr * 0.015, 0, -hr * 0.08) if I.KOPF2 else np.eye(4))); return g                             # Runde 6: Gesicht etwas tiefer (sass direkt unter dem Muetzenrand, die untere Gesichtshaelfte war leer)
SCHREIBER_DYN = False                                                      # e_lechfeld setzt True: der Schreiber am mittleren Ausgabetisch wird je Bild gebaut
def schreibfigur(u, art, zt, nah=True):
    """Runde 9 (Rueckmeldung: „Arme starr in der Luft“): sitzender Schreiber (Blick +x, Sitz 0,42 m, Tischkante bei x = 0,40, Platte auf zt). Die Linke liegt auf dem Blatt,
    die Rechte fuehrt den Bleistift Zeile fuer Zeile; der Kopf ist gesenkt, etwa alle 9 s blickt er kurz auf. u = s."""
    _s = lambda a_, b_, x_: (lambda q: q * q * (3 - 2 * q))(min(1.0, max(0.0, (x_ - a_) / (b_ - a_))))
    w = (u + art * 1.7) % 9.0; auf = _s(7.0, 7.6, w) * (1 - _s(8.2, 8.8, w)); us = u - 1.5 * auf                                   # beim Aufblicken ruht die Hand
    zl = (us * 0.30 + art * 0.37) % 1.0; nz = int(us * 0.30 + art * 0.37) % 4; hx = 0.60 - 0.035 * nz + 0.004 * math.sin(us * 9.0); hy = -0.02 - 0.20 * zl + 0.005 * math.sin(us * 13.0)
    f = landser(None, rucksack=False, nah=nah, art=art, sit=True, seat=0.42, nod=0.40 - 0.34 * auf, lean=0.15 - 0.07 * auf, turn=0.30 * auf, reach=((0.52, 0.17, zt + 0.045), (hx - 0.035, hy - 0.03, zt + 0.085)))
    st = Geo(); h = np.asarray(f.hands[1], float); I.limb(st, tuple(h + np.array((-0.03, -0.01, 0.07))), (hx, hy, zt + 0.004), 0.006, 0.003, (0.78, 0.62, 0.20), 5); I.add(f, st, np.eye(4)); return f
def landser(gewehr=None, rucksack=True, wenzl=False, nah=True, muetze=True, art=None, bart=None, **kw):
    kw.setdefault("h", 1.74); kw.setdefault("shoes", (0.30, 0.20, 0.12))
    if gewehr == "schulter" and (kw.get("reach") is None or kw["reach"][0] is None) and kw.get("halt") is None and I.GANG2:   # Runde 10: auch wenn nur die RECHTE Hand etwas tut, haelt die linke den Kolben (vorher hing das Gewehr frei, Arme gingen hindurch)
        sc_ = kw["h"] / 1.75; kw.setdefault("halt", ((0.215 * sc_, 0.17 * sc_, 0.105 * sc_), None))     # linke Hand traegt den Kolben („Gewehr ueber“)
    if nah and art is None: _art[0] += 1; art = _art[0]
    if nah and I.KOPF2: kw["kopf_art"] = art                                                                               # der Kopf wird gleich mit dem Gesicht dieses Mannes geformt (kopf.py)
    g = front.soldat(muetze=False, wenzl=wenzl, nah=None if nah else False, **kw)
    if nah: gesicht(g, art, bart, haar=front.WENZL_HAAR if wenzl else kw.get("hair", (0.20, 0.15, 0.10)), wenzl=wenzl)
    return ausruestung(g, gewehr, rucksack, muetze)

def franzose(nah=True, **kw):
    """Franzoesischer Gefangener 1914: dunkelblauer Mantel (Capote) mit zurueckgeknoepften Schoessen, krapprote Hose, rotes Kaeppi mit blauem Bund."""
    kw.setdefault("h", 1.70); kw.setdefault("coat", (0.17, 0.20, 0.34)); kw.setdefault("legs", (0.62, 0.17, 0.14)); kw.setdefault("shoes", (0.10, 0.08, 0.07)); kw.setdefault("style", "kurz"); kw.setdefault("skirt", 0)
    g = I.figur(**kw); g = gesicht(g) if nah else front.augen(g, False, nah=False); hr = g.hr; sc = g.s; m = Geo(); m.revolve([(hr * 1.0, hr * 0.40), (hr * 0.98, hr * 0.62)], 20, (0.15, 0.18, 0.32)); m.revolve([(hr * 0.98, hr * 0.62), (hr * 0.90, hr * 1.12), (0.004, hr * 1.14)], 20, (0.66, 0.15, 0.13))
    m.box((hr * 0.72, -hr * 0.6, hr * 0.37), (hr * 1.42, hr * 0.6, hr * 0.42), (0.10, 0.10, 0.11)); I.add(g, m, g.Hd); d = Geo()
    for sd in (1, -1):
        for z in (0.16, 0.26, 0.36, 0.46): d.sphere((0.135 * sc, sd * 0.07 * sc, z * sc), 0.012 * sc, front.MESSING, 0.1, 6, 4)
    I.add(g, d, g.T); return g

def pfarrer_ev(**kw):
    """Evangelischer Divisionspfarrer (Oscar Daumiller predigte, belegt): schwarzer Talar, weisses Beffchen, Barett."""
    kw.setdefault("h", 1.78); g = gesicht(I.figur(coat=(0.07, 0.07, 0.08), legs=(0.06, 0.06, 0.07), skirt=1, long_hair=False, style="kurz", hair=(0.30, 0.24, 0.18), **kw)); sc = g.s; hr = g.hr; d = Geo()
    for sd in (1, -1): d.box((0.125 * sc, sd * 0.004 * sc if sd > 0 else -0.034 * sc, 0.47 * sc), (0.142 * sc, 0.034 * sc if sd > 0 else -0.004 * sc, 0.56 * sc), (0.96, 0.96, 0.94))
    I.add(g, d, g.T); m = Geo(); m.revolve([(hr * 1.0, hr * 0.45), (hr * 1.22, hr * 0.80), (hr * 1.18, hr * 0.92), (0.004, hr * 0.98)], 8, (0.06, 0.06, 0.07)); I.add(g, m, g.Hd); return g

PFADE = [[(AUSG[0] + 6, AUSG[1] - 14), (AUSG[0] + 22, AUSG[1] - 4), (AUSG[0] + 60, AUSG[1] + 6)], [(AUSG[0] + 6, AUSG[1] + 14), (AUSG[0] + 20, AUSG[1] + 6), (AUSG[0] + 40, AUSG[1] - 20)], [(AUSG[0] + 5, AUSG[1] - 16), (AUSG[0] + 9, AUSG[1]), (AUSG[0] + 5, AUSG[1] + 16)], [(-170, 560), (-110, 480), (-45, 425)], [(-40, 160), (30, 95), (96, 26)], [(-45, -118), (-18, -150), (12, -168)], [(424, -400), (470, -540), (522, -690)], [(330, -215), (312, -196), (300, -184)],
         [(226, -150), (240, -190), (250, -222)], [(-45, 30), (-10, 36), (28, 48)], [(214, -372), (236, -372)], [(214, -593), (236, -560)], [(-30, -62), (-12, -30), (-4, -8)], [(424, -260), (700, -230), (1100, -300)], [(380, -560), (420, -800), (600, -1100)]]

def _netz(g, XX, YY, C, z):
    P = np.stack([XX, YY, np.full_like(XX, z)], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
def grund(g, x0, y0, x1, y1, st, z):
    """Boden als EINE Flaeche mit weichen Uebergaengen (keine Farbkanten): Heide -> Lagerrasen -> Wiese am Turm -> zertretener Exerzierplatz; Trampelpfade."""
    X = np.arange(x0, x1 + st, st); Y = np.arange(y0, y1 + st, st); XX, YY = np.meshgrid(X, Y); _netz(g, XX, YY, grundfarbe(XX, YY), z)
def feinboden(g, x0, y0, x1, y1, z, kahl=(), laub=(), st=0.5, G0=(-420.0, -1760.0, 3.0)):
    """Feiner Boden ueber dem groben (Nahbereich einer Einstellung): gleiche Grundfarbe, am Rand weich in den groben Boden auslaufend (keine Kante),
    innen feine Rasenstruktur, trockene Flecken, kahl getretene Stellen (kahl = [(x, y, Radius)]) und Fall-Laub unter Baeumen (laub = [(x, y, Radius)])."""
    Rn = front._rausch; X = np.arange(x0, x1 + st, st); Y = np.arange(y0, y1 + st, st); XX, YY = np.meshgrid(X, Y)
    gx_ = np.arange(G0[0] + math.floor((x0 - G0[0]) / G0[2]) * G0[2], x1 + 2 * G0[2], G0[2]); gy_ = np.arange(G0[1] + math.floor((y0 - G0[1]) / G0[2]) * G0[2], y1 + 2 * G0[2], G0[2]); GX, GY = np.meshgrid(gx_, gy_); GC = grundfarbe(GX, GY)
    u = (XX - gx_[0]) / G0[2]; v = (YY - gy_[0]) / G0[2]; i = np.clip(np.floor(u).astype(int), 0, len(gx_) - 2); j = np.clip(np.floor(v).astype(int), 0, len(gy_) - 2); u = (u - i)[..., None]; v = (v - j)[..., None]
    grob = GC[j, i] * (1 - u) * (1 - v) + GC[j, i + 1] * u * (1 - v) + GC[j + 1, i] * (1 - u) * v + GC[j + 1, i + 1] * u * v
    n1 = Rn(XX, YY, 1.3, 81); n2 = Rn(XX + 40, YY - 70, 0.55, 82); n3 = Rn(XX - 90, YY + 15, 4.5, 83); n4 = Rn(XX + 300, YY + 300, 11.0, 84)
    C = grob * (1.0 + 0.20 * (n1 - 0.5) + 0.16 * (n2 - 0.5))[..., None]
    m = (np.clip((n3 - 0.56) * 4.0, 0, 1) * 0.55)[..., None]; C = C * (1 - m) + np.array((0.47, 0.44, 0.26)) * (0.92 + 0.16 * n2)[..., None] * m                 # trockene, strohige Flecken
    m = (np.clip((n4 - 0.50) * 3.5, 0, 1) * 0.40)[..., None]; C = C * (1 - m) + np.array((0.30, 0.36, 0.19)) * (0.92 + 0.16 * n1)[..., None] * m                 # sattere Rasenstellen
    K = np.zeros(XX.shape)
    for (kx, ky, kr) in kahl: K = np.maximum(K, np.clip(1.25 - np.hypot(XX - kx, YY - ky) / kr, 0, 1))
    K = np.clip(K * (0.55 + 0.9 * n1) + 0.25 * (n3 - 0.5) * (K > 0), 0, 1); K = (K * K * (3 - 2 * K) * 0.85)[..., None]; C = C * (1 - K) + np.array((0.50, 0.45, 0.33)) * (0.90 + 0.2 * n2)[..., None] * K   # kahl getreten: heller Kiessand
    for (kx, ky, kr) in laub:
        d = np.hypot(XX - kx, YY - ky) / kr; m = (np.clip(1.15 - d, 0, 1) * (Rn(XX + kx, YY + ky, 0.5, 85) > 0.42) * 0.75)[..., None]; C = C * (1 - m) + np.array((0.62, 0.47, 0.17)) * (0.8 + 0.4 * n2)[..., None] * m
    f = np.minimum(np.minimum(XX - x0, x1 - XX), np.minimum(YY - y0, y1 - YY)) / 14.0; f = np.clip(f, 0, 1); f = (f * f * (3 - 2 * f))[..., None]; _netz(g, XX, YY, grob * (1 - f) + C * f, z)
def grundfarbe(XX, YY):
    Rn = front._rausch
    a = Rn(XX, YY, 38.0, 11); b = Rn(XX + 500, YY - 200, 7.0, 12); c = Rn(XX - 300, YY + 900, 1.9, 13); gro = Rn(XX + 77, YY + 31, 160.0, 14)
    C = np.array((0.36, 0.34, 0.20))[None, None] * (1.0 + 0.22 * (a - 0.5) + 0.15 * (b - 0.5) + 0.11 * (c - 0.5))[..., None]
    m = np.clip((Rn(XX + 77, YY + 31, 55.0, 14) - 0.48) * 5.0, 0, 1)[..., None]; C = C * (1 - m) + np.array((0.44, 0.38, 0.22)) * (0.9 + 0.2 * b)[..., None] * m
    m = np.clip((Rn(XX - 410, YY + 260, 140.0, 15) - 0.55) * 4.0, 0, 1)[..., None]; C = C * (1 - m) + np.array((0.29, 0.31, 0.18)) * (0.9 + 0.2 * b)[..., None] * m
    wx = XX + 34 * (Rn(XX, YY, 70.0, 71) - 0.5) + 8 * (b - 0.5); wy = YY + 34 * (Rn(XX + 900, YY, 70.0, 72) - 0.5) + 8 * (c - 0.5)
    def sb(q, rand):
        d = np.minimum(np.minimum(wx - q[0], q[2] - wx), np.minimum(wy - q[1], q[3] - wy)); u = np.clip(d / rand + 0.5, 0, 1); return (u * u * (3 - 2 * u))[..., None]
    f = lambda col: np.asarray(col)[None, None] * (1.0 + 0.16 * (a - 0.5) + 0.14 * (b - 0.5) + 0.10 * (c - 0.5))[..., None]
    m = sb((CHAUS + 6, -1525, 226, 905), 50.0) * 0.75; C = C * (1 - m) + f((0.355, 0.36, 0.215)) * m                                       # Lagerrasen: nur wenig gruener als die Heide
    m = sb(WIESE, 44.0) * (0.45 + 0.25 * gro)[..., None]; C = C * (1 - m) + f((0.33, 0.38, 0.20)) * m                                       # Wiese am Turm: gedaempft, laeuft aus
    m = sb(EX, 26.0) * (0.50 + 0.5 * Rn(XX, YY, 24.0, 73))[..., None]; C = C * (1 - m) + f((0.43, 0.39, 0.28)) * m                           # Exerzierplatz, fleckig zertreten
    m = sb((AUSG[0] + 1, AUSG[1] - 22, AUSG[0] + 17, AUSG[1] + 22), 9.0) * (0.45 + 0.5 * Rn(XX, YY, 6.0, 74))[..., None]; C = C * (1 - m) + f((0.46, 0.41, 0.30)) * m                 # zertreten an den Ausgabetischen
    D = np.full(XX.shape, 1e9)
    for P in PFADE:
        for (p, q) in zip(P[:-1], P[1:]):
            px, py = q[0] - p[0], q[1] - p[1]; L2 = px * px + py * py; u = np.clip(((XX - p[0]) * px + (YY - p[1]) * py) / L2, 0, 1); D = np.minimum(D, np.hypot(XX - p[0] - u * px, YY - p[1] - u * py))
    m = (np.clip(1.0 - (D + 3.0 * (b - 0.5)) / 3.6, 0, 1) * 0.6)[..., None]; C = C * (1 - m) + f((0.47, 0.42, 0.31)) * m
    return C

DORF = (-2440.0, 180.0, -1540.0, 1090.0)                                       # Graben: hier ist der Flurboden fein gerastert
PAL = np.array(((0.47, 0.43, 0.27), (0.33, 0.27, 0.20), (0.36, 0.40, 0.23), (0.34, 0.38, 0.21), (0.41, 0.38, 0.24), (0.30, 0.35, 0.21), (0.44, 0.40, 0.25), (0.35, 0.37, 0.22)))   # Stoppel, Sturzacker, Wintersaat, Wiese, Brache, Rueben, Stoppel, Wiese
ACKER = np.array((1.0, 1.0, 0.6, 0.0, 0.3, 0.8, 1.0, 0.0))                     # wie stark Ackerbeete (Bifaenge) zu sehen sind
def _hash(a, b, c=0): return np.abs(np.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453) % 1.0
def flurfarbe(XX, YY, fein, hoefe=()):
    """Streifenflur als stetige Funktion (keine harten Kanten): Gewanne mit Streifen laengs oder quer, Grasraine dazwischen, Ackerbeete, Flecken; um die Hoefe
    zertretene Erde und Obstwiese. Aufteilung ANGENOMMEN (ortsueblich), keine Flurkarte."""
    Rn = front._rausch; a = Rn(XX, YY, 45.0, 21); b = Rn(XX + 300, YY - 700, 9.0, 22); c = Rn(XX - 800, YY + 150, 2.6, 23)
    wx = XX + 9.0 * (Rn(XX, YY, 90.0, 24) - 0.5) + 1.6 * (b - 0.5); wy = YY + 9.0 * (Rn(XX + 400, YY, 90.0, 25) - 0.5) + 1.6 * (c - 0.5)
    bi = np.floor(wx / 330.0); bj = np.floor(wy / 250.0); quer = _hash(bi, bj, 1) < 0.5; w = 16.0 + 26.0 * _hash(bi, bj, 2)
    q = np.where(quer, wx, wy); si = np.floor(q / w); fr = q / w - si; d = np.minimum(fr, 1 - fr) * w; k = (_hash(bi * 3 + 1, bj * 5 + 2, si) * len(PAL)).astype(int) % len(PAL)
    hell = 0.93 + 0.14 * _hash(si, bi + bj * 7, 5); C = PAL[k] * hell[..., None]; ak = ACKER[k]
    if fein: C = C * (1.0 + 0.075 * ak * np.sin(q * (2 * math.pi / 5.5)))[..., None]                                             # Ackerbeete
    C = C * (1.0 + 0.20 * (a - 0.5) + 0.16 * (b - 0.5) + 0.12 * (c - 0.5))[..., None]
    rain = np.array((0.33, 0.35, 0.20)) * (0.92 + 0.2 * b)[..., None]; u = np.clip(d / 2.6, 0, 1); m = (u * u * (3 - 2 * u))[..., None]; C = rain * (1 - m) + C * m
    fx = wx / 330.0 - bi; fy = wy / 250.0 - bj; dg = np.minimum(np.minimum(fx, 1 - fx) * 330.0, np.minimum(fy, 1 - fy) * 250.0); u = np.clip(dg / 4.5, 0, 1); m = (u * u * (3 - 2 * u))[..., None]
    C = (np.array((0.40, 0.37, 0.25)) * (0.9 + 0.2 * c)[..., None]) * (1 - m) * 0.6 + rain * (1 - m) * 0.4 + C * m                                # Feldweg/Rain zwischen den Gewannen
    if len(hoefe):
        D = np.full(XX.shape, 1e9)
        for h in hoefe: D = np.minimum(D, np.hypot(XX - h[2], YY - h[3]))
        D = D + 7.0 * (a - 0.5) + 3.0 * (b - 0.5); u = np.clip((46.0 - D) / 22.0, 0, 1); m = (u * u * (3 - 2 * u))[..., None]; C = C * (1 - m) + (np.array((0.34, 0.37, 0.21)) * (0.9 + 0.2 * b + 0.1 * c)[..., None]) * m   # Obstwiese ums Dorf
        u = np.clip((21.0 - D) / 9.0, 0, 1); m = (u * u * (3 - 2 * u) * 0.9)[..., None]; C = C * (1 - m) + (np.array((0.41, 0.37, 0.28)) * (0.88 + 0.2 * b + 0.14 * c)[..., None]) * m    # Hofraum
    return C
def flurnetz(g, x0, y0, x1, y1, st, z, fein, hoefe=(), aus=None):
    X = np.linspace(x0, x1, int(round((x1 - x0) / st)) + 1); Y = np.linspace(y0, y1, int(round((y1 - y0) / st)) + 1); XX, YY = np.meshgrid(X, Y); C = flurfarbe(XX, YY, fein, hoefe)
    P = np.stack([XX, YY, np.full_like(XX, z)], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    if aus is not None: mx = Q[:, :, 0].mean(1); my = Q[:, :, 1].mean(1); ok = ~((mx > aus[0]) & (mx < aus[2]) & (my > aus[1]) & (my < aus[3])); Q, CQ = Q[ok], CQ[ok]
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))

ZUEGE = [(250.0, -545.0, 160.0, 60.0, 0.0), (256.0, -300.0, 150.0, 62.0, 0.37), (262.0, -462.0, 120.0, 56.0, 0.62), (270.0, -388.0, 130.0, 50.0, 0.2)]   # exerzierende Zuege: Rechteckbahn x0, y0, w, h, Phase

class Lechfeld:
    NP = 16
    def __init__(self, R, seed=14):
        self.R = R; r = self.r = np.random.default_rng(seed); g = Geo(); B = heimat.boden; osm = json.load(open(D)); G = 3900.0
        L_ = lambda pts: [lager(p[0], p[1]) for p in pts]
        heide = (0.36, 0.34, 0.20); B(g, -G, -G, G, G, heide, 80.0, 0.0, r, 0.06, col2=(0.42, 0.37, 0.22), col3=(0.27, 0.30, 0.18))
        grund(g, -420.0, -1760.0, 1260.0, 1000.0, 3.0, 0.05)                                                                       # EIN durchgehender Boden: Heide, Lagerrasen, Wiese, Exerzierplatz gehen weich ineinander ueber
        # ---- Aecker und Wiesen westlich der Bahn und suedlich des Lagers (Streifenflur; die Heide oestlich blieb unbebaut)
        fc = np.array(((0.46, 0.42, 0.26), (0.35, 0.30, 0.21), (0.33, 0.39, 0.21), (0.39, 0.40, 0.23), (0.42, 0.38, 0.24), (0.37, 0.33, 0.22))); fc = fc * 0.55 + fc.mean(0) * 0.45
        def flur(x0, x1, y0, y1):
            y = y0
            while y < y1:
                h_ = r.uniform(28, 75); x = x0
                while x < x1 - 40: w_ = r.uniform(160, 420); B(g, x, y, min(x + w_, x1), min(y + h_, y1), fc[int(r.integers(6))] * r.uniform(0.9, 1.08), 200.0, 0.03, r, 0.03); x += w_
                y += h_
        flurnetz(g, -G, -G, BAHN - 34, G, 14.0, 0.03, False, aus=(DORF[0] + 1, DORF[1] + 1, DORF[2] - 1, DORF[3] - 1)); flur(CHAUS + 30, 1250, -G, -1800)
        kies = (0.62, 0.59, 0.52); nass = (0.38, 0.36, 0.33); erdw = (0.50, 0.45, 0.36); self.wege = []
        def weg(x0, y0, x1, y1, b=6.0, c=kies):
            if abs(x1 - x0) < abs(y1 - y0): B(g, x0 - b / 2, min(y0, y1), x0 + b / 2, max(y0, y1), c, 2.0, 0.16, r, 0.05, col2=nass)
            else: B(g, min(x0, x1), y0 - b / 2, max(x0, x1), y0 + b / 2, c, 2.0, 0.16, r, 0.05, col2=nass)
            self.wege.append((x0, y0, x1, y1, b))
        weg(CHAUS, -1774, CHAUS, G, 8.0); weg(STR, -1560, STR, 930, 5.0); weg(MSTR, BF[1] - 10, MSTR, MARSCH_Y, 8.0)                    # Chaussee, Lagerstrasse am Turm, Mittlere Lagerstrasse
        weg(CHAUS, MARSCH_Y, EX[0], MARSCH_Y, 7.0); weg(EX[0], MARSCH_Y, 2450, MARSCH_Y, 9.0, erdw); weg(STR, BF[1] - 10, BF[2] + 14, BF[1] - 10, 6.0); weg(BF[2] + 11, BF[1] - 10, BF[2] + 11, MARSCH_Y, 6.0, erdw)
        for xx in (40.0, 120.0): weg(xx, 175, xx, 900, 6.0)
        for yy in (175.0, 420.0, 660.0, 900.0): weg(CHAUS, yy, 150, yy, 6.0)
        weg(CHAUS, -62, STR, -62, 6.0); weg(BAHN + 12, 579, STR, 579, 7.0); weg(STR, 12, 0, 12, 4.0)
        tr = L_(osm["bahn"]["hauptgleis_Bobingen_Kaufering"][0]); sued = [p for p in tr if p[1] < -1770 and p[1] > -G - 300]; sued = [(BAHN, -1774.0)] + sorted(sued, key=lambda p: -p[1])
        band(g, sued, 3.6, (0.34, 0.31, 0.29), 0.14, r); band(g, [(p[0] + 55, p[1]) for p in sued], 8.0, kies, 0.16, r)                  # Bahn und Chaussee suedlich des Lagers (Bahnlinie aus OSM)
        band(g, [(BAHN - 12, 566), (-700, 590), (-1400, 600), (-1980, 627), (-2283, 700)], 6.0, kies, 0.15, r); band(g, [(-85, -2390), (-337, -2400), (-1200, -2480), (-2035, -2575)], 6.0, kies, 0.15, r)        # nach Graben; Klosterlechfeld–Untermeitingen
        band(g, [(-30, -2673), (600, -2640), (1400, -2500), (1992, -2412), (2500, -2380)], 5.0, erdw, 0.15, r)                              # Schwabstadl (Pulvermagazine, Lechbruecke)
        # ---- Lech 1914: unregulierter Wildfluss, breites Kiesbett mit Armen, Auwald (Mittellinie aus OSM, Lauf damals anders)
        le = [p for p in L_(osm["gewaesser"]["lech_mittellinie"][0]) if abs(p[1]) < G + 400]; le = sorted(le, key=lambda p: p[1]); LE = np.array(le)
        band(g, le, 900.0, (0.25, 0.30, 0.18), 0.04, r, 120.0); band(g, le, 330.0, (0.66, 0.64, 0.58), 0.07, r, 80.0)
        for k_, (off, bb) in enumerate(((-70.0, 46.0), (60.0, 34.0), (10.0, 22.0))): band(g, [(p[0] + off + 55 * math.sin(p[1] * 0.004 + k_ * 2.1), p[1]) for p in le], bb, (0.40, 0.50, 0.55), 0.10 + 0.01 * k_, None, 70.0)
        for i in range(1300):
            j = int(r.integers(len(LE) - 1)); p = LE[j] + (LE[j + 1] - LE[j]) * r.random(); baum(g, p[0] + float(r.choice([-1, 1])) * r.uniform(190, 450), p[1] + r.uniform(-30, 30), r, "klein", 1.5)
        # ---- Pfuetzen (hell: spiegeln den Himmel), Platzstruktur, ausgetretene Marschbahnen
        for i in range(340):
            if i < 150: x, y = STR + r.uniform(-1.8, 1.8), r.uniform(-1500, 900)
            elif i < 200: x, y = MSTR + r.uniform(-3.2, 3.2), r.uniform(BF[1], BF[3])
            elif i < 290: x, y = r.uniform(EX[0], 1700), MARSCH_Y + r.uniform(-3.6, 3.6)
            else: x, y = r.uniform(EX[0] + 5, EX[2] - 5), r.uniform(EX[1] + 5, EX[3] - 5)
            a = r.uniform(0.4, 1.5); b = a * r.uniform(0.35, 0.7); n = 10; an = r.uniform(0, 3.1); Pp = [(x + math.cos(t_) * a * math.cos(an) - math.sin(t_) * b * math.sin(an), y + math.cos(t_) * a * math.sin(an) + math.sin(t_) * b * math.cos(an), 0.22) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]
            g.tris([[(x, y, 0.22), Pp[k], Pp[(k + 1) % n]] for k in range(n)], (0.45, 0.48, 0.52))
        for i in range(5000):
            x, y = r.uniform(EX[0] + 2, EX[2] - 2), r.uniform(EX[1] + 2, EX[3] - 2); a = r.uniform(0.25, 0.8); c = np.array(((0.38, 0.39, 0.24), (0.49, 0.45, 0.35), (0.38, 0.34, 0.25), (0.41, 0.40, 0.26))[int(r.integers(4))]) * r.uniform(0.94, 1.06); n = 6; an = r.uniform(0, 6.3)
            Pp = [(x + math.cos(t_ + an) * a * (0.6 + 0.4 * math.cos(2 * t_)), y + math.sin(t_ + an) * a * 0.7, 0.19) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]; g.tris([[(x, y, 0.19), Pp[k], Pp[(k + 1) % n]] for k in range(n)], c)
        for (x0, y0, w_, h_, ph) in ZUEGE:
            for (u0, v0, u1, v1) in ((x0 - 2, y0 - 2, x0 + w_ + 2, y0 + 2), (x0 - 2, y0 + h_ - 2, x0 + w_ + 2, y0 + h_ + 2), (x0 - 2, y0, x0 + 2, y0 + h_), (x0 + w_ - 2, y0, x0 + w_ + 2, y0 + h_)): B(g, u0, v0, u1, v1, (0.33, 0.29, 0.22), 2.0, 0.24, r, 0.08)
        for i in range(16):                                                                                                    # Fahrspuren in der Heide: vom Lager nach Osten, leicht geschwungen
            y0 = r.uniform(-1700, 900)
            if -820 < y0 < -540 or abs(y0 - MARSCH_Y) < 70: continue
            ph = r.uniform(0, 6.3); dy = r.uniform(-0.25, 0.25); band(g, [(x, y0 + dy * (x - 440) + 45 * math.sin(x * 0.004 + ph)) for x in np.arange(440.0, 2400.0, 70.0)], 3.2, (0.30, 0.27, 0.19), 0.08, r)
        # ---- Barackenfeld: zwei Spalten beiderseits der Mittleren Lagerstrasse, Reihenabstand 17 m, alle 13 Reihen eine Quergasse
        self.baracken = []; self.kamin_b = []; Lb = (BF[2] - BF[0]) / 2 - 10.0
        for k, yy in enumerate(np.arange(BF[3] - 8.0, BF[1] + 6.0, -17.0)):
            if k % 13 == 12: weg(BF[0], yy, BF[2], yy, 6.0); continue
            for cx in (BF[0] + Lb / 2, BF[2] - Lb / 2): bauten.baracke(g, cx, yy, r, L=Lb, nr=len(self.baracken) + 1, rauch=self.kamin_b, seite=1 if cx < MSTR else -1); self.baracken.append((cx, yy))
            if k % 2 == 0:
                for sd in (-1, 1): baum(g, MSTR + sd * 6.6, yy + 8.5, r, "klein", 1.25)
        # ---- Wasserturm (steht noch; runder Ziegelschaft, auskragender Behaelter mit hellem Band, flacher Abschluss), Maschinenhaus, Schornstein
        zie = np.array((0.52, 0.31, 0.24)); self.turm = (0.0, 0.0, 37.0)
        g.revolve([(4.9, 0.0), (4.2, 25.0), (4.4, 26.2), (6.2, 28.0), (6.2, 35.0), (5.8, 35.5), (0.0, 37.0)], 24, zie); g.revolve([(6.26, 29.6), (6.26, 30.4)], 24, (0.80, 0.76, 0.68)); g.revolve([(4.75, 8.0), (4.75, 8.6)], 24, (0.80, 0.76, 0.68)); g.revolve([(4.45, 17.0), (4.45, 17.5)], 24, (0.80, 0.76, 0.68))
        for a_ in range(8):
            for zz in (4.0, 12.5, 21.0): c_, s_ = math.cos(a_ * math.pi / 4), math.sin(a_ * math.pi / 4); rr = 4.85 - zz * 0.028; g.box((c_ * rr - 0.35, s_ * rr - 0.35, zz), (c_ * rr + 0.35, s_ * rr + 0.35, zz + 1.5), (0.10, 0.11, 0.14))
        heimat.bau(g, -17.0, 2.0, 12.0, 25.0, 6.5, 90.0, (0.80, 0.72, 0.60), (0.33, 0.22, 0.19), stock=1, achsen=6, r=r); g.revolve([(1.5, 0.0), (0.9, 30.0), (1.05, 30.6), (0.0, 30.6)], 12, zie * 0.92, center=(-23.0, -9.0, 0)); self.schlot = (-23.0, -9.0, 30.6)
        # ---- Kaserne (dreigeschossig, 17 Achsen, quer), Lazarett westlich der Bahn (Ziegel, steht noch), Massivbau-Viertel (Einzelbauten ANGENOMMEN)
        putz = np.array((0.84, 0.80, 0.70)); dach = (0.36, 0.24, 0.20)
        heimat.bau(g, -99.0, -32.0, 15.0, 52.0, 13.8, 90.0, tuple(putz), dach, stock=3, achsen=17, r=r); heimat.bau(g, -239.0, -60.0, 21.0, 26.0, 10.5, 0.0, (0.60, 0.37, 0.28), (0.30, 0.22, 0.20), stock=2, achsen=6, r=r)
        self.massiv = [(-100.0, 62.0, 34.0, 3), (-100.0, 122.0, 30.0, 2)]
        for cx in (-100.0, -3.0, 80.0):
            yy = 200.0
            while yy < 870:
                d_ = r.uniform(26, 44)
                if r.random() < 0.93 and min(abs(yy + d_ / 2 - q) for q in (420.0, 660.0, 579.0 if cx < -50 else 9e9)) > d_ / 2 + 8: self.massiv.append((cx + r.uniform(-4, 4), yy + d_ / 2, d_, int(r.integers(2, 4))))
                yy += d_ + r.uniform(11, 19)
        for (bx, by, bd, st) in self.massiv:
            heimat.bau(g, bx, by, 14.0, bd, 4.2 * st + 1.0, 0.0, tuple(putz * r.uniform(0.92, 1.05)), dach if r.random() < 0.7 else (0.30, 0.30, 0.33), stock=st, achsen=max(4, int(bd / 4.5)), r=r)
            bauten.massiv_zier(g, bx, by, 14.0, bd, 4.2 * st + 1.0, r); g.box((bx - 17, by - bd / 2 - 7, 0.0), (bx + 17, by - bd / 2 - 6, 1.2), (0.22, 0.30, 0.18)); g.box((bx + 16, by - bd / 2 - 7, 0.0), (bx + 17, by + bd / 2 + 6, 1.2), (0.22, 0.30, 0.18))                         # Hecken, Gartenbaeume
            for k in range(3): baum(g, bx + r.uniform(11, 15) * float(r.choice([-1, 1])), by + r.uniform(-bd / 2, bd / 2), r, "laub", 0.8)
        for k in range(9):                                                                                                     # Wagenschuppen/Staelle am Ostrand (ANGENOMMEN)
            y0 = 250.0 + k * 44.0; g.box((160.0, y0, 0.0), (172.0, y0 + 34.0, 3.4), (0.52, 0.44, 0.34)); g.quads([[(159.4, y0 - 0.4, 3.3), (166.0, y0 - 0.4, 5.0), (166.0, y0 + 34.4, 5.0), (159.4, y0 + 34.4, 3.3)], [(172.6, y0 + 34.4, 3.3), (166.0, y0 + 34.4, 5.0), (166.0, y0 - 0.4, 5.0), (172.6, y0 - 0.4, 3.3)]], (0.28, 0.28, 0.30))
            for j in range(7): g.box((159.95, y0 + 2.0 + j * 4.6, 0.0), (160.0, y0 + 4.2 + j * 4.6, 2.5), (0.26, 0.19, 0.13))
        # ---- Bahn (schnurgerade) und Bahnhof LAGER-LECHFELD: Empfangsgebaeude oestlich am Gleis (Sichtziegel, zweigeschossig), Bahnsteigdach, Gueterschuppen
        for k, gx in enumerate((BAHN - 9, BAHN - 4.5, BAHN, BAHN + 4.5, BAHN + 9)):
            y0_, y1_ = (-1774, G) if k == 2 else (380, 790); B(g, gx - 1.7, y0_, gx + 1.7, y1_, (0.34, 0.31, 0.29), 3.0, 0.14, r, 0.05)
            for sd in (-0.72, 0.72): g.box((gx + sd - 0.05, y0_, 0.14), (gx + sd + 0.05, y1_, 0.30), (0.20, 0.20, 0.22))
        bx = BAHN + 18.0; heimat.bau(g, bx, 579.0, 12.0, 25.0, 8.6, 0.0, (0.60, 0.36, 0.27), (0.30, 0.24, 0.22), stock=2, achsen=6, r=r); g.box((BAHN + 10.8, 545, 0.0), (bx - 6, 613, 0.5), (0.52, 0.50, 0.46)); g.box((BAHN + 10.6, 560, 3.6), (bx - 6, 598, 3.8), (0.30, 0.28, 0.27))
        for yy in (562.0, 579.0, 596.0): I.limb(g, (BAHN + 11.2, yy, 0.5), (BAHN + 11.2, yy, 3.6), 0.07, 0.07, (0.25, 0.25, 0.27), 5)
        heimat.schrift(g, "LAGER-LECHFELD", 1.2, (bx - 6.06, 579.0, 5.6), (0, -1, 0), (0, 0, 1), (0.94, 0.92, 0.86)); heimat.schrift(g, "LAGER-LECHFELD", 1.2, (bx + 6.06, 579.0, 5.6), (0, 1, 0), (0, 0, 1), (0.94, 0.92, 0.86))
        g.box((bx - 5, 618, 0.0), (bx + 5, 644, 4.2), (0.50, 0.40, 0.30)); g.box((bx - 5.5, 617.5, 4.2), (bx + 5.5, 644.5, 4.6), (0.27, 0.26, 0.27)); self.bahnhof = (bx, 579.0, 8.6)
        self.zug_y0 = 400.0
        for k in range(16):                                                                                                    # abgestellte gedeckte Gueterwagen (fuer den 21.10.)
            y0 = self.zug_y0 + k * 9.6; g.box((BAHN + 3.2, y0, 0.9), (BAHN + 5.9, y0 + 8.6, 3.5), (0.42, 0.24, 0.18)); g.box((BAHN + 3.1, y0 - 0.1, 3.5), (BAHN + 6.0, y0 + 8.7, 3.75), (0.25, 0.25, 0.27)); g.box((BAHN + 5.88, y0 + 3.2, 1.0), (BAHN + 5.95, y0 + 5.4, 3.2), (0.33, 0.19, 0.14))
            for wy in (1.6, 7.0): I.limb(g, (BAHN + 3.3, y0 + wy, 0.75), (BAHN + 5.8, y0 + wy, 0.75), 0.45, 0.45, (0.15, 0.15, 0.16), 10)
        # ---- Baeume: dichte Allee an der Chaussee, gepfaehlte Baeumchen an der Lagerstrasse (Postkarte 1914), Windschutz-Waldstreifen von 1898 (16 Jahre alt)
        for yy in np.arange(-1760.0, 2600.0, 11.0):
            for sd in (-1, 1): baum(g, CHAUS + sd * 7.0, yy + r.uniform(-1.5, 1.5), r, "klein", 1.35)
        for yy in np.arange(-1500.0, 920.0, 10.0):
            for sd in (-1, 1):
                if abs(yy - MARSCH_Y) > 6 and abs(yy + 62) > 5 and abs(yy - 579) > 6: baum(g, STR + sd * 4.6, yy, r, "jung")
        for i in range(1250): baum(g, r.uniform(-29, 5), r.uniform(BF[1], BF[3] - 4), r, "klein" if r.random() < 0.8 else "fichte", 0.9 if r.random() < 0.8 else 0.6)
        for i in range(260): baum(g, r.uniform(-140, 420), 925 + r.uniform(0, 34), r, "klein", 0.9)
        for i in range(34):                                                                                                    # wenige Kieferngruppen: die Heide war baumlos
            cx, cy = r.uniform(500, 2300), r.uniform(-3200, 3200)
            if FEUER[0] - 60 < cx < ZIEL_X + 80 and abs(cy - FEUER[1] - 30) < 110 or abs(cy - MARSCH_Y) < 40: continue
            for k in range(int(r.integers(2, 8))): baum(g, cx + r.normal(0, 16), cy + r.normal(0, 16), r, "fichte" if r.random() < 0.7 else "klein")
        for i in range(90):                                                                                                    # Feldgehoelze und Obstbaeume in der Flur
            cx, cy = r.uniform(-G, BAHN - 60), r.uniform(-G, G)
            for k in range(int(r.integers(2, 9))): baum(g, cx + r.normal(0, 30), cy + r.normal(0, 6), r, "klein", 1.2)
        for i in range(3000):                                                                                                  # Heide: Bueschel und Wacholder
            x, y = r.uniform(215, 1700), r.uniform(-1700, 950)
            if EX[0] - 4 < x < EX[2] + 4 and EX[1] - 4 < y < EX[3] + 4 or abs(y - MARSCH_Y) < 6 or FEUER[0] - 20 < x < ZIEL_X + 36 and abs(y - FEUER[1] - 28) < 46 or abs(x - UNT[0]) < 22 and abs(y - UNT[1]) < 20 or x < BF[2] + 16 and y < BF[3]: continue
            g.sphere((x, y, 0.1), r.uniform(0.4, 1.1), np.array(((0.44, 0.38, 0.20), (0.30, 0.32, 0.18), (0.48, 0.34, 0.26))[int(r.integers(3))]) * r.uniform(0.8, 1.15), 0.0, 5, 3)
        # ---- Orte (Lage aus OSM): Graben, Klosterlechfeld mit Wallfahrtskirche, Untermeitingen, Schwabstadl, Siedlung am Bahnhof
        for (dx, dy, n, sx_, sy_) in ((-520.0, -2440.0, 46, 110.0, 90.0), (-2035.0, -2575.0, 50, 150.0, 110.0), (1992.0, -2412.0, 8, 50.0, 40.0), (-262.0, 590.0, 14, 18.0, 90.0)):
            for i in range(n):
                x, y = dx + r.normal(0, sx_), dy + r.normal(0, sy_)
                if x > BAHN - 22 and x < CHAUS + 14 or abs(x + 337) < 70 and abs(y + 2395) < 75: continue
                hw_, hd_, hh_, ha_, hc_, hr_ = r.uniform(8, 11), r.uniform(12, 18), r.uniform(4.5, 6.5), r.uniform(0, 180), tuple(np.array((0.86, 0.82, 0.72)) * r.uniform(0.85, 1.05)), tuple(np.array((0.50, 0.27, 0.20)) * r.uniform(0.8, 1.1))
                if _drei.LOOK:
                    import reise as _reise; _reise.haus(g, x, y, hw_, hd_, hh_, ha_, hc_, hr_)                                   # Runde 7c: Haeuser der Orte mit Fenstern, Laeden, Tuer, Sockel, Kamin (vorher kahle Kaesten)
                else: ort.haus(g, x, y, 0.0, hw_, hd_, hh_, ha_, hc_, hr_, fenster=False)
            for k in range(n // 2 + 6): baum(g, dx + r.normal(0, sx_ * 1.2), dy + r.normal(0, sy_ * 1.2), r, "klein", 1.3) if not (BAHN - 22 < dx < CHAUS + 14) else None
        wallfahrtskirche(g, -337.0, -2376.0)
        # ---- Graben (Quartier des Regiments, BELEGT: Privatquartiere bei den Bauern): Strassendorf, Hoefe giebelstaendig, Stadel dahinter (Aussehen ANGENOMMEN)
        self.graben = (-1980.0, 627.0); band(g, [(-1981, 250), (-1981, 627), (-1981, 1010)], 7.0, kies, 0.16, r, 30.0); band(g, [(-1640, 612), (-1980, 627), (-2283, 700)], 7.0, kies, 0.17, r, 30.0); self.hoefe = []; self.kamine = []; self.obst = []
        for (ax_, ay_, bx_, by_) in ((-1981.0, 262.0, -1981.0, 600.0), (-1981.0, 654.0, -1981.0, 1000.0), (-1660.0, 613.0, -1955.0, 626.0), (-2005.0, 632.0, -2240.0, 690.0)):
            n_ = int(math.hypot(bx_ - ax_, by_ - ay_) / 37.0); ang = math.degrees(math.atan2(by_ - ay_, bx_ - ax_))
            for i in range(n_):
                for sd in (-1, 1):
                    if r.random() < 0.12: continue
                    u = (i + 0.5) / n_; px, py = ax_ + (bx_ - ax_) * u, ay_ + (by_ - ay_) * u; nx, ny = -math.sin(math.radians(ang)) * sd, math.cos(math.radians(ang)) * sd; 
                    hf, O_, (hw, hd) = bauten.bauernhof(r); th = math.atan2(-nx, ny); hx, hy = px + nx * (8.6 + hd / 2), py + ny * (8.6 + hd / 2); bauten.setzen(g, hf, hx, hy, th); tx_, ty_ = O_["tuer"]; self.hoefe.append((px + nx * 2.7, py + ny * 2.7, hx, hy, hx + tx_ * math.cos(th) - ty_ * math.sin(th), hy + tx_ * math.sin(th) + ty_ * math.cos(th), th))
                    for (kx_, ky_, kz_) in O_["kamin"]: self.kamine.append((hx + kx_ * math.cos(th) - ky_ * math.sin(th), hy + kx_ * math.sin(th) + ky_ * math.cos(th), kz_))
        flurnetz(g, DORF[0], DORF[1], DORF[2], DORF[3], 2.0, 0.03, True, hoefe=self.hoefe)                                      # feiner Flurboden um Graben, Hofraeume weich eingeblendet
        # ---- Kleinteiliges in der Flur um Graben (alles ANGENOMMEN, ortsueblich im Oktober): Mistbreiten auf Stoppelfeldern, Hecken und Straeucher an den Rainen, Obstbaeume, Feldkreuz
        Hc = np.array([(h[2], h[3]) for h in self.hoefe]); seg = [((-1981, 250), (-1981, 1010)), ((-1640, 612), (-1980, 627)), ((-1980, 627), (-2283, 700))]
        def frei(x, y, ab=27.0):
            if np.min(np.hypot(Hc[:, 0] - x, Hc[:, 1] - y)) < ab: return False
            for (p, q) in seg:
                px, py = q[0] - p[0], q[1] - p[1]; u = min(1.0, max(0.0, ((x - p[0]) * px + (y - p[1]) * py) / (px * px + py * py)))
                if math.hypot(x - p[0] - u * px, y - p[1] - u * py) < 7.0: return False
            return True
        def art(x, y):
            bi, bj = math.floor(x / 330.0), math.floor(y / 250.0); quer = _hash(bi, bj, 1) < 0.5; w = 16.0 + 26.0 * _hash(bi, bj, 2); q = x if quer else y; si = math.floor(q / w)
            return int(_hash(bi * 3 + 1, bj * 5 + 2, si) * len(PAL)) % len(PAL), quer, w, si, (q / w - si) * w
        for x in np.arange(DORF[0] + 6, DORF[2] - 6, 7.0):                                                                     # Mistbreiten: Haufen in Reihen auf einem Teil der Stoppelaecker
            for y in np.arange(DORF[1] + 6, DORF[3] - 6, 7.0):
                k, quer, w, si, d = art(x, y)
                if k in (0, 6) and _hash(si, k, 9) < 0.45 and 3.0 < d < w - 3.0 and frei(x, y): xx, yy = x + r.uniform(-0.8, 0.8), y + r.uniform(-0.8, 0.8); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, np.array((0.24, 0.19, 0.13)) * r.uniform(0.85, 1.1), 0.0, 6, 4); I.add(g, m_, I.tr(xx, yy, 0.05) @ I.sc(0.75, 0.75, 0.38))
        for i in range(2600):                                                                                                  # Straeucher und Hecken an Rainen und Gewanngrenzen
            x, y = r.uniform(DORF[0], DORF[2]), r.uniform(DORF[1], DORF[3]); k, quer, w, si, d = art(x, y); fx = (x / 330.0) % 1.0 * 330.0; fy = (y / 250.0) % 1.0 * 250.0; dg = min(fx, 330 - fx, fy, 250 - fy)
            if not frei(x, y, 24.0): continue
            if dg < 2.5 and _hash(math.floor(x / 330.0) + math.floor(y / 60.0), math.floor(y / 250.0) + math.floor(x / 60.0), 4) < 0.55:
                c = np.array(((0.26, 0.33, 0.17), (0.38, 0.36, 0.16), (0.45, 0.30, 0.14), (0.22, 0.30, 0.18))[int(r.integers(4))]) * r.uniform(0.85, 1.1); rr = r.uniform(0.8, 1.9); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, c, 0.0, 6, 4); I.add(g, m_, I.tr(x, y, rr * 0.55) @ I.sc(rr, rr, rr * 0.75))
                if r.random() < 0.08: baum(g, x, y, r, "laub", r.uniform(0.7, 1.1))
            elif min(d, w - d) < 1.2 and r.random() < 0.10: rr = r.uniform(0.5, 1.1); m_ = Geo(); m_.sphere((0, 0, 0), 1.0, np.array((0.29, 0.33, 0.18)) * r.uniform(0.85, 1.1), 0.0, 6, 4); I.add(g, m_, I.tr(x, y, rr * 0.5) @ I.sc(rr, rr, rr * 0.7))
        for i in range(260):                                                                                                   # Obstwiesen hinter den Hoefen
            h_ = self.hoefe[int(r.integers(len(self.hoefe)))]; x, y = h_[2] + r.normal(0, 26), h_[3] + r.normal(0, 26)
            if frei(x, y, 19.0) and DORF[0] < x < DORF[2] and DORF[1] < y < DORF[3]: bauten.obstbaum(g, x, y, r, aepfel=r.random() < 0.5); self.obst.append((x, y))
        fk_ = (-1981.0 - 6.5, 232.0); g.box((fk_[0] - 0.5, fk_[1] - 0.5, 0.0), (fk_[0] + 0.5, fk_[1] + 0.5, 0.7), (0.60, 0.58, 0.54)); g.box((fk_[0] - 0.09, fk_[1] - 0.09, 0.7), (fk_[0] + 0.09, fk_[1] + 0.09, 3.6), (0.26, 0.19, 0.12)); g.box((fk_[0] - 0.75, fk_[1] - 0.08, 2.7), (fk_[0] + 0.75, fk_[1] + 0.08, 2.88), (0.26, 0.19, 0.12)); self.feldkreuz = fk_
        for sd in (-1, 1): baum(g, fk_[0] + sd * 2.6, fk_[1] - 0.8, r, "laub", 0.9)
        # ---- Gefangenenlager (BELEGT: am 12.10. marschierte das Regiment „durch das Franzosenlager am Lechfeld“; Lage im Barackenfeld, Zaun ANGENOMMEN)
        self.zaun = []; yz0, yz1 = BF[1] - 5.0, BF[3] - 8.0 - 12 * 17.0 - 7.0
        for (x0, x1) in ((BF[0] - 3.0, MSTR - 9.0), (MSTR + 9.0, BF[2] + 3.0)):
            self.zaun.append((x0, yz0, x1, yz1))
            for (u0, v0, u1, v1) in ((x0, yz0, x1, yz0), (x1, yz0, x1, yz1), (x1, yz1, x0, yz1), (x0, yz1, x0, yz0)):
                n_ = int(math.hypot(u1 - u0, v1 - v0) / 4.0)
                for i in range(n_): px, py = u0 + (u1 - u0) * i / n_, v0 + (v1 - v0) * i / n_; g.box((px - 0.08, py - 0.08, 0.0), (px + 0.08, py + 0.08, 2.5), (0.36, 0.28, 0.19))
                for zz in (1.0, 1.7, 2.4): g.box((min(u0, u1) - 0.035, min(v0, v1) - 0.035, zz), (max(u0, u1) + 0.035, max(v0, v1) + 0.035, zz + 0.06), (0.26, 0.24, 0.22))
        for (kx, ky) in ((-2283.0, 727.0), (-2216.0, -2512.0)): ort.haus(g, kx + 14, ky, 0.0, 11.0, 26.0, 9.0, 90.0, (0.90, 0.87, 0.78), (0.50, 0.27, 0.20), fenster=False); g.box((kx - 3.5, ky - 3.5, 0.0), (kx + 3.5, ky + 3.5, 24.0), (0.90, 0.87, 0.78)); g.revolve([(4.6, 24.0), (0.0, 36.0)], 4, (0.42, 0.24, 0.20), center=(kx, ky, 0))
        for k in range(2): g.box((1960.0 + k * 70, -2330.0, 0.0), (1990.0 + k * 70, -2318.0, 4.0), (0.62, 0.58, 0.50)); g.box((1954.0 + k * 70, -2336.0, 0.0), (1996.0 + k * 70, -2334.0, 3.0), (0.36, 0.33, 0.21))                      # Pulvermagazine mit Wall
        # ---- Exerzierplatz: Fahnenmast, Latrinen-/Geraeteschuppen am Rand, Gewehrstaender
        I.limb(g, (EX[0] + 6, EX[3] - 12.0, 0), (EX[0] + 6, EX[3] - 12.0, 16.0), 0.14, 0.07, (0.88, 0.88, 0.85), 8)
        for k_ in range(6):
            for j_ in range(10): g.box((EX[0] + 6.1 + j_ * 0.45, EX[3] - 12.03, 12.6 + k_ * 0.5), (EX[0] + 6.55 + j_ * 0.45, EX[3] - 11.97, 13.1 + k_ * 0.5), (0.93, 0.94, 0.96) if (k_ + j_) % 2 else (0.32, 0.55, 0.85))
        # ---- Schiessbahnen (ANGENOMMEN): 8 Bahnen nach Osten, 300 m; Feuerlinie mit Pritschen, Seitenwaelle, Anzeigerdeckung, hoher Kugelfang
        fx, fy = FEUER; self.bahnen = [fy + 8.0 * k for k in range(8)]; erd = np.array((0.36, 0.33, 0.21))
        B(g, fx - 16, fy - 10, ZIEL_X + 4, fy + 66, (0.40, 0.40, 0.24), 3.0, 0.09, r, 0.05)
        for sd in (fy - 12.0, fy + 68.0): g.quads([[(fx + 20, sd - 4, 0.1), (ZIEL_X + 22, sd - 4, 0.1), (ZIEL_X + 22, sd, 4.0), (fx + 20, sd, 4.0)], [(ZIEL_X + 22, sd + 4, 0.1), (fx + 20, sd + 4, 0.1), (fx + 20, sd, 4.0), (ZIEL_X + 22, sd, 4.0)]], erd)
        g.quads([[(ZIEL_X + 10, fy - 16, 0.1), (ZIEL_X + 10, fy + 72, 0.1), (ZIEL_X + 22, fy + 72, 9.0), (ZIEL_X + 22, fy - 16, 9.0)][::-1], [(ZIEL_X + 34, fy + 72, 0.1), (ZIEL_X + 34, fy - 16, 0.1), (ZIEL_X + 22, fy - 16, 9.0), (ZIEL_X + 22, fy + 72, 9.0)][::-1]], erd); g.box((ZIEL_X + 16, fy - 16, 0.1), (ZIEL_X + 28, fy + 72, 5.0), erd)
        g.box((ZIEL_X - 6, fy - 8, 0.0), (ZIEL_X - 4.6, fy + 64, 2.2), (0.52, 0.50, 0.46)); g.quads([[(ZIEL_X - 12, fy - 8, 0.1), (ZIEL_X - 12, fy + 64, 0.1), (ZIEL_X - 6, fy + 64, 2.2), (ZIEL_X - 6, fy - 8, 2.2)][::-1]], erd)       # Anzeigerdeckung
        self.scheiben = []
        for by in self.bahnen:
            g.box((ZIEL_X - 3.0, by - 0.9, 2.3), (ZIEL_X - 2.9, by + 0.9, 4.1), (0.93, 0.91, 0.84)); self.scheiben.append((ZIEL_X - 3.0, by, 3.2))
            for rr, cc in ((0.7, (0.1, 0.1, 0.1)), (0.42, (0.93, 0.91, 0.84)), (0.2, (0.1, 0.1, 0.1))):
                Pp = [(ZIEL_X - 3.06 - 0.02 * (0.8 - rr), by + math.cos(t_) * rr, 3.2 + math.sin(t_) * rr) for t_ in np.linspace(0, 2 * math.pi, 14, endpoint=False)]; g.tris([[(ZIEL_X - 3.06 - 0.02 * (0.8 - rr), by, 3.2), Pp[(j + 1) % 14], Pp[j]] for j in range(14)], cc)
            g.box((fx - 0.4, by - 0.6, 0.1), (fx + 1.9, by + 0.6, 0.24), (0.46, 0.37, 0.24))
            for xx in (100, 200): g.box((fx + xx - 0.1, by - 3.9, 0.1), (fx + xx + 0.1, by - 3.5, 0.9), (0.9, 0.9, 0.86))
        g.box((fx - 14, fy + 20, 0.0), (fx - 8, fy + 34, 2.8), (0.42, 0.34, 0.24)); g.box((fx - 14.4, fy + 19.6, 2.8), (fx - 7.6, fy + 34.4, 3.1), (0.26, 0.26, 0.28))                                                         # Munitions-/Schreiberschuppen
        # ---- Feldaltar auf der Wiese vor dem Wasserturm (Ort ANGENOMMEN): Podest mit drei Stufen, Tisch mit weissem Tuch, hohes Kreuz, Kerzen, Birkenstaemmchen
        ax, ay = ALTAR; al = Geo()
        for k in range(3): al.box((-5.0 + k * 0.5, -2.0 + k * 0.5, 0.1), (5.0 - k * 0.5, 4.0 - k * 0.3, 0.3 + k * 0.22), (0.50, 0.42, 0.30))
        al.box((-1.7, 1.6, 0.74), (1.7, 2.9, 1.80), (0.95, 0.94, 0.90)); al.box((-0.12, 3.0, 0.74), (0.12, 3.24, 6.4), (0.30, 0.22, 0.14)); al.box((-1.3, 3.0, 5.0), (1.3, 3.24, 5.26), (0.30, 0.22, 0.14))
        for sd in (-1.2, 1.2): I.limb(al, (sd, 2.2, 1.80), (sd, 2.2, 2.4), 0.05, 0.04, (0.93, 0.9, 0.84), 6); al.sphere((sd, 2.2, 2.5), 0.09, (1.0, 0.76, 0.36), 1.6, 6, 4)
        for sd in (-6.5, 6.5):
            for yy in (0.0, 3.5): I.limb(al, (sd, yy, 0), (sd, yy, 5.5), 0.07, 0.05, (0.90, 0.89, 0.86), 6); al.sphere((sd, yy, 6.4), 1.4, (0.55, 0.46, 0.18), 0.0, 6, 4)                                   # Birkenstaemmchen als Schmuck
        I.limb(al, (-9.0, 1.0, 0), (-9.0, 1.0, 9.0), 0.08, 0.05, (0.88, 0.88, 0.85), 6)
        for k_ in range(5):
            for j_ in range(8): al.box((-8.9 + j_ * 0.4, 0.97, 6.6 + k_ * 0.45), (-8.5 + j_ * 0.4, 1.03, 7.05 + k_ * 0.45), (0.93, 0.94, 0.96) if (k_ + j_) % 2 else (0.32, 0.55, 0.85))
        pf = pfarrer_ev(arms=((1.5, 0.6), (1.5, 0.6)), spread=0.45); I.put(al, pf, 0.0, 0.4, 0.74, -math.pi / 2)
        for k_, fx_ in enumerate((-4.2, -3.4, -2.6, 2.6, 3.4, 4.2)):                                                                # Fahnenweihe 18.10. (belegt: sechs neue Fahnen fuer die Brigade)
            I.limb(al, (fx_, -0.6, 0.52), (fx_, -0.6, 3.5), 0.03, 0.03, (0.30, 0.22, 0.14), 5); al.box((fx_ - 0.02, -0.6, 2.3), (fx_ + 0.02, 0.55, 3.4), (0.90, 0.91, 0.94)); al.box((fx_ - 0.025, -0.25, 2.65), (fx_ + 0.025, 0.2, 3.05), (0.32, 0.55, 0.85)); I.put(al, landser(None, rucksack=False, nah=False), fx_, -1.0, 0.52, -math.pi / 2)
        for j in range(10): I.put(al, landser(None, rucksack=False, nah=False, h=1.78, arms=((0.3, 1.4), (0.3, 1.4))), -12.0 - (j % 5) * 1.2, -3.0 - (j // 5) * 1.3, 0.0, -math.pi / 2)                                             # Offiziere
        for j in range(18): I.put(al, landser(None, rucksack=False, nah=False, arms=((1.2, 1.5), (1.2, 1.5))), 11.0 + (j % 6) * 1.2, -3.0 - (j // 6) * 1.3, 0.0, -math.pi / 2)                                              # Regimentsmusik
        # Strick-Gruppe vor der 2. Kompanie (belegt: EINE Kompanie, je drei Mann eine fertige Schlinge; welche Kompanie, ist unbekannt)
        for j, (dx_, arme) in enumerate(((-1.0, ((0.2, 0.3), (0.2, 0.3))), (0.0, ((1.05, 0.9), (1.05, 0.9))), (1.0, ((0.2, 0.3), (0.6, 0.8))))): I.put(al, landser(None, rucksack=False, turn=(0.5, 0.0, -0.5)[j], nod=0.25 if j != 1 else 0.3, arms=arme), 10.0 + dx_, -28.4, 0.0, math.pi / 2)
        seil = (0.72, 0.62, 0.40); cx_, cy_, cz_ = 10.0, -28.0, 1.12
        for k_ in range(12): a0, a1 = k_ * math.pi / 6, (k_ + 1) * math.pi / 6; I.limb(al, (cx_ + 0.10 * math.cos(a0), cy_, cz_ - 0.16 + 0.10 * math.sin(a0)), (cx_ + 0.10 * math.cos(a1), cy_, cz_ - 0.16 + 0.10 * math.sin(a1)), 0.012, 0.012, seil, 5)
        I.limb(al, (cx_, cy_, cz_ - 0.06), (cx_, cy_, cz_ + 0.04), 0.02, 0.02, seil, 6); I.limb(al, (cx_, cy_, cz_ + 0.04), (cx_ + 0.14, cy_ - 0.02, cz_ + 0.02), 0.012, 0.012, seil, 5); I.limb(al, (cx_ + 0.14, cy_ - 0.02, cz_ + 0.02), (cx_ + 0.20, cy_ - 0.03, cz_ - 0.55), 0.012, 0.012, seil, 5)
        ga = Geo(); I.add(ga, al, I.tr(ax, ay, 0) @ I.rz(math.pi)); self.m_altar = R.mesh(ga); self.pfarrer = (ax, ay - 0.4, 0.74); self.strick = (ax - 10.0, ay + 28.4, 0.0)
        # ---- Unterricht (belegt ist nur DASS ueber den Feind gelehrt wurde): Tafelgestell, Offizier, sitzende Kompanie
        ux, uy = UNT; g.box((ux + 10.0, uy - 2.6, 1.0), (ux + 10.1, uy + 2.6, 3.4), (0.10, 0.12, 0.11)); g.box((ux + 10.05, uy - 2.75, 0.9), (ux + 10.16, uy + 2.75, 3.5), (0.40, 0.28, 0.16))
        for sd in (-2.4, 2.4): I.limb(g, (ux + 10.2, uy + sd, 0.0), (ux + 10.2, uy + sd, 3.4), 0.07, 0.07, (0.36, 0.26, 0.16), 6)
        heimat.schrift(g, "Der Feind", 0.95, (ux + 9.97, uy, 2.1), (0, -1, 0), (0, 0, 1), (0.95, 0.25, 0.20), 0.7, font="LiberationSerif-Bold.ttf"); self.tafel = (ux + 10.0, uy, 2.3)
        I.put(g, landser(None, rucksack=False, h=1.80, arms=((0.1, 0.2), (1.9, 0.3))), ux + 8.6, uy + 3.8, 0.0, math.pi * 0.75)
        # ---- Gewehrausgabe an der Lagerstrasse suedlich des Turms (Ort und Ablauf ANGENOMMEN; belegt ist nur: Gewehr 98 drei Tage vor der Abfahrt)
        gx, gy = AUSG; self.ausgabe = (gx + 8.0, gy, 1.0)
        for k in range(3): wagen(g, STR + 1.7, gy - 19.0 + k * 13.0, math.pi / 2, r)                                           # Wagen am Strassenrand (nicht in der Baumreihe)
        def gewehr_geo():
            w = Geo(); w.box((-0.62, -0.025, -0.03), (0.0, 0.025, 0.05), (0.30, 0.19, 0.11)); w.box((-0.2, -0.02, 0.0), (0.62, 0.02, 0.045), (0.32, 0.21, 0.12)); w.box((0.05, -0.011, 0.045), (0.64, 0.011, 0.068), (0.10, 0.10, 0.11)); return w
        def kiste(x_, y_, an, offen):
            k_ = Geo(); c_ = np.array((0.47, 0.38, 0.22)) * r.uniform(0.9, 1.1); k_.box((-0.72, -0.24, 0.0), (0.72, 0.24, 0.30), c_); k_.box((-0.74, -0.26, 0.10), (-0.70, 0.26, 0.16), c_ * 0.6); k_.box((0.70, -0.26, 0.10), (0.74, 0.26, 0.16), c_ * 0.6)
            if offen:
                k_.box((-0.68, -0.20, 0.30), (0.68, 0.20, 0.31), (0.16, 0.13, 0.10))
                for q in range(3): I.add(k_, gewehr_geo(), I.tr(0.0, -0.12 + q * 0.12, 0.33))
                k_.box((-0.72, 0.30, 0.0), (0.72, 0.36, 0.48), c_ * 0.92)                                                              # Deckel angelehnt
            else: k_.box((-0.74, -0.26, 0.30), (0.74, 0.26, 0.335), c_ * 0.9)
            I.add(g, k_, I.tr(x_, y_, 0.0) @ I.rz(an))
        self.tische = []
        for k in range(3):
            y0 = gy - 13.0 + k * 13.0; self.tische.append((gx + 7.5, y0))
            g.box((gx + 7.1, y0 - 1.1, 0.80), (gx + 7.9, y0 + 1.1, 0.85), (0.46, 0.36, 0.22))                                              # Tisch: Platte auf Boecken
            for yy in (y0 - 0.9, y0 + 0.9):
                for xx in (gx + 7.18, gx + 7.82): I.limb(g, (xx, yy, 0.0), (xx, yy, 0.80), 0.03, 0.03, (0.36, 0.27, 0.16), 4)
            for q in range(3): I.add(g, gewehr_geo(), I.tr(gx + 7.5, y0 - 0.75 + q * 0.16, 0.87) @ I.rz(math.pi / 2 + 0.04 * q))
            for q in range(5): kiste(gx + 3.4 + (q % 2) * 1.7 + r.uniform(-0.1, 0.1), y0 - 2.2 + (q // 2) * 0.9, math.pi / 2 * (q % 2) + r.uniform(-0.1, 0.1), q in (1, 2))
            kiste(gx + 6.0, y0 + 1.9, 0.2, True)
            sx_, sy_ = gx + 6.6, y0 - 2.6; g.box((sx_ - 0.35, sy_ - 0.45, 0.70), (sx_ + 0.35, sy_ + 0.45, 0.74), (0.46, 0.36, 0.22)); g.box((sx_ - 0.2, sy_ - 0.3, 0.74), (sx_ + 0.2, sy_ + 0.3, 0.76), (0.93, 0.91, 0.84))   # Schreiber mit Liste
            for yy in (sy_ - 0.4, sy_ + 0.4): I.limb(g, (sx_, yy, 0), (sx_, yy, 0.70), 0.03, 0.03, (0.36, 0.27, 0.16), 4)
            g.box((sx_ - 1.0, sy_ - 0.25, 0.0), (sx_ - 0.5, sy_ + 0.25, 0.42), (0.47, 0.38, 0.22))
            if drei.LOOK and SCHREIBER_DYN and k == 1: self.schreiber_ort = (sx_ - 0.75, sy_, 0.0, 0.76)                          # Runde 9: der Schreiber am mittleren Tisch schreibt wirklich (je Bild gebaut, e_nah.schreiber)
            elif drei.LOOK: I.put(g, schreibfigur(1.3 + 2.7 * k, 351 + k, 0.76, False), sx_ - 0.75, sy_, 0.0, 0.0)                 # die anderen: in der Schreibhaltung eingefroren (Haende auf dem Blatt statt starr in der Luft)
            else: I.put(g, landser(None, rucksack=False, nah=False, sit=True, seat=0.42, nod=0.3, arms=((1.0, 1.0), (1.0, 1.0))), sx_ - 0.75, sy_, 0.0, 0.0)
            if k != 1:                                                                                                         # an den Nachbartischen dieselbe Handlung, in einem anderen Augenblick eingefroren (Haende sitzen am Gewehr)
                import momente; mo = momente.Momente.__new__(momente.Momente); mo.LF = sys.modules[__name__]; mo.gew = momente.gewehr98(); I.add(g, mo.ausgabe(9.0 if k == 0 else 10.6, leute=(20 + k, 30 + k, False)), I.tr(gx + 7.5, y0, 0.0))   # Runde 10: ruhiger Augenblick NACH der Uebergabe (mitten im Reichen eingefroren wirkte unsauber)
        self.aus_fig = []
        kahl = [(gx + 8.0, gy - 13.0 + k * 13.0, 5.0) for k in range(3)] + [(gx + 13.0, gy - 13.0 + k * 13.0, 3.2) for k in range(3)] + [(STR + 4.0, gy - 19.0 + k * 13.0, 3.5) for k in range(3)]
        def sack(x_, y_):                                                                                                      # abgelegter Rucksack: rund, mit Klappe und gerolltem Mantel
            s_ = Geo(); s_.sphere((0, 0, 0), 1.0, np.array((0.47, 0.46, 0.36)) * r.uniform(0.9, 1.08), 0.0, 8, 5); I.add(g, s_, I.tr(x_, y_, 0.15) @ I.rz(r.uniform(0, 3.1)) @ I.sc(0.24, 0.19, 0.17))
            a_ = r.uniform(0, 3.1); I.limb(g, (x_ - 0.2 * math.cos(a_), y_ - 0.2 * math.sin(a_), 0.31), (x_ + 0.2 * math.cos(a_), y_ + 0.2 * math.sin(a_), 0.31), 0.055, 0.055, (0.40, 0.42, 0.40), 6)
        def pyramide(x_, y_):                                                                                                  # Gewehrpyramide: drei Gewehre, Muendungen zusammen
            for k in range(3): a_ = k * 2.094 + 0.4; I.limb(g, (x_ + 0.42 * math.cos(a_), y_ + 0.42 * math.sin(a_), 0.0), (x_ - 0.03 * math.cos(a_), y_ - 0.03 * math.sin(a_), 1.20), 0.028, 0.014, (0.30, 0.19, 0.11), 5)
        # die wartende Kompanie: lockere Gruppen (stehen, reden, sitzen auf dem Rucksack), Rucksaecke abgelegt; wer sein Gewehr hat, besieht es
        for q in range(26):
            cx_, cy_ = gx + r.uniform(17, 52), gy + r.uniform(-27, 27); n_ = int(r.integers(3, 8))
            for m in range(n_):
                a_ = 2 * math.pi * m / n_ + r.uniform(-0.3, 0.3); rr = r.uniform(0.9, 1.4); px_, py_ = cx_ + rr * math.cos(a_), cy_ + rr * math.sin(a_); sitzt = r.random() < 0.25; hat = q % 3 == 0
                if sitzt: sack(px_, py_)
                f = landser("fuss" if (hat and not sitzt and r.random() < 0.5) else None, rucksack=not sitzt and r.random() < 0.4, nah=False, h=r.uniform(1.64, 1.82), sit=sitzt, seat=0.30, legs_fwd=0.36, turn=r.uniform(-0.5, 0.5), nod=r.uniform(-0.05, 0.2),
                            arms=((r.uniform(0.0, 0.9), r.uniform(0.2, 1.3)), (r.uniform(0.0, 0.9), r.uniform(0.2, 1.3))))
                I.put(g, f, px_, py_, 0.0, a_ + math.pi + r.uniform(-0.3, 0.3)); self.aus_fig.append((px_, py_))
            if r.random() < 0.6:
                for m in range(int(r.integers(3, 7))): sack(cx_ + r.uniform(1.8, 3.0), cy_ + r.uniform(-1.2, 1.2))
            kahl.append((cx_, cy_, 2.6))
            if q % 3 == 0: pyramide(cx_ - 2.4, cy_ + r.uniform(-1.0, 1.0)); pyramide(cx_ - 2.4, cy_ + 2.2)
        feinboden(g, gx - 40.0, gy - 75.0, gx + 96.0, gy + 75.0, 0.09, kahl=kahl, laub=[(STR + sd * 4.6, yy, 2.6) for yy in np.arange(-1500.0, 920.0, 10.0) if abs(yy - gy) < 78 for sd in (-1, 1)])
        for sd in (-1, 1): band(g, [(STR + sd * 0.72, -1560), (STR + sd * 0.72, 930)], 0.34, (0.50, 0.47, 0.41), 0.19, r, 40.0)        # Fahrspuren auf der Lagerstrasse
        self.wenzl = (gx + 8.4, gy, 0.0)
        wagen(g, EX[0] + 40, EX[3] - 14, 0.3, r, "plane"); wagen(g, EX[2] - 30, EX[1] + 18, 2.8, r, "plane"); wagen(g, MSTR + 2.0, -600.0, math.pi / 2, r, "plane"); wagen(g, STR + 6.0, 300.0, math.pi / 2, r, "plane")
        fk = Geo(); fk.box((-1.2, -0.7, 0.7), (1.0, 0.7, 1.6), (0.30, 0.32, 0.30)); I.limb(fk, (-0.6, 0, 1.6), (-0.6, 0, 3.0), 0.13, 0.11, (0.16, 0.16, 0.17), 8)                                                             # Feldkuechen am Platzrand
        for sy_ in (-0.9, 0.84): I.limb(fk, (0.0, sy_, 0.6), (0.0, sy_ + 0.06, 0.6), 0.6, 0.6, (0.2, 0.15, 0.1), 12)
        self.kuechen = [(EX[0] + 14 + k * 9.0, EX[3] - 8.0, 3.0) for k in range(4)]
        for p in self.kuechen: I.put(g, fk, p[0], p[1], 0.0, 0.0)
        # ---- Nahgruppen fuer die kleinen Lupen (stehen wirklich im Modell, an ihrem Ort)
        fy_ = self.zaun[1][3] - 35.5; self.franz_p = (MSTR + 11.6, fy_, 0.0)                                                     # Gefangene am Zaun, Posten davor
        for j in range(9): I.put(g, franzose(h=r.uniform(1.62, 1.76), turn=r.uniform(-0.5, 0.5), nod=r.uniform(-0.1, 0.2), arms=((r.uniform(0.0, 0.5), r.uniform(0.2, 1.2)), (r.uniform(0.0, 0.5), r.uniform(0.2, 1.2)))), MSTR + 10.2 + (j % 2) * 1.1 + r.uniform(-0.2, 0.2), fy_ - 2.6 + j * 0.62, 0.0, math.pi + r.uniform(-0.3, 0.3))
        I.put(g, landser("fuss", h=1.78), MSTR + 7.4, fy_ + 2.2, 0.0, math.pi * 0.5)
        h_ = min([q for q in self.hoefe if math.cos(q[6]) * -0.58 + math.sin(q[6]) * -0.81 > 0.45], key=lambda q: abs(q[0] + 1985) + abs(q[1] - 560)); self.hof_p = (h_[4] + math.cos(h_[6]) * 1.3, h_[5] + math.sin(h_[6]) * 1.3, 0.0); wk = h_[6] + math.pi          # Hof in Graben: Baeuerin an der Haustuer, drei Mann im Hof
        self.hof_wk = wk                                                                                                         # die Gruppe selbst kommt bewegt aus momente.py
        kp = self.kuechen[1]; self.kueche_p = (kp[0], kp[1] - 2.2, 0.0)                                                          # Feldkueche: Koch mit Kelle, Schlange mit Kochgeschirr
        I.put(g, landser(None, rucksack=False, muetze=True, arms=((1.3, 0.5), (0.3, 0.4))), kp[0] + 0.2, kp[1] - 1.2, 0.0, -math.pi / 2)
        for j in range(7): I.put(g, landser(None, rucksack=False, arms=((1.0, 1.0), (0.2, 0.3)), nod=0.1), kp[0] + 0.3 + (j % 2) * 0.1, kp[1] - 2.6 - j * 0.85, 0.0, math.pi / 2)
        import leben; leben.statisch(g, self, r)
        self.m_welt = R.mesh(g)
        # ---- Kulissen am Horizont (ohne Licht): Auwald am Lech, Alpenkette im Sueden
        k = Geo(); heimat.kamm(k, (0, 0), 3800.0, 0, 360, lambda az: 16.0 + 30.0 * float(front._rausch(np.array(az * 16.0), np.array(0.0), 23.0, 41)) + 46.0 * max(0.0, 1 - ((az - 95.0) / 75.0) ** 2), (0.40, 0.44, 0.44), col_oben=(0.34, 0.39, 0.40), n=360)
        SA = 180.0 - ACHSE; alp = lambda az: max(0.0, 1 - ((az - SA) / 80.0) ** 2) * (90.0 + 150.0 * float(front._rausch(np.array(az * 40.0), np.array(0.0), 130.0, 42)) + 34.0 * float(front._rausch(np.array(az * 40.0), np.array(7.0), 31.0, 43)) + 9.0 * float(front._rausch(np.array(az * 40.0), np.array(3.0), 9.0, 44)))
        ka = Geo(); heimat.kamm(ka, (0, 0), 4000.0, SA - 85, SA + 85, alp, (0.40, 0.47, 0.60), col_oben=(0.70, 0.76, 0.85), n=720); self.m_kul = R.mesh(k); self.m_alpen = R.mesh(ka); self.m_decke = R.mesh(heimat.wolken(7, 80, 0.30, 1.5))
        self.m_rauch = R.dampf(0.81); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.5), 3.0, 8, 6); self.m_blitz = R.mesh(fl)
        la = Geo(); la.sphere((0, 0, 0), 0.5, (1.0, 0.78, 0.40), 4.0, 8, 6); self.m_laterne = R.mesh(la)
        gl = Geo(); gl.quads(bauten.GLUT, (1.0, 0.74, 0.36), 1.6); self.m_glut = R.mesh(gl); self._mengen(); self.leben = leben.Leben(self); import momente; self.momente = momente.Momente(self)

    # ------------------------------------------------------------------------------------------------ Menschen
    def _mengen(self):
        R, r = self.R, self.r; NP = self.NP; self.sk = []; rv = np.random.default_rng(5); self.var_g = rv.uniform(0.93, 1.06, (6000, 1)); self.var_t = rv.uniform(0.90, 1.10, (6000, 1)) * rv.uniform(0.97, 1.03, (6000, 3))                         # sk = Orte aller stehenden Figuren fuer den Schattenkoerper
        def rot(geo, ang): return heimat.gedreht(geo, ang)
        # Marschkolonnen: Kompanie = 4 breit x 60; Richtungen Ost (+x), West (-x), Sued (-y)
        self.m_gang = {}; self.m_gang0 = {}; self.kol_gewehr = True
        for nm, ang in (("o", 0.0), ("w", math.pi), ("s", -math.pi / 2), ("n", math.pi / 2)):
            self.m_gang[nm] = [R.mesh(rot(mann(k / NP), ang), instances=np.zeros((1500, 7), np.float32)) for k in range(NP)]
            self.m_gang0[nm] = [R.mesh(rot(mann(k / NP, gewehr=False), ang), instances=np.zeros((1500, 7), np.float32)) for k in range(NP)]   # ohne Gewehr: vor der Gewehrausgabe (W.kol_gewehr = False)
        self.kol = np.array([(-a * 1.3 + r.uniform(-0.06, 0.06), (b - 1.5) * 0.95 + r.uniform(-0.05, 0.05), r.uniform(0.95, 1.04)) for a in range(60) for b in range(4)])
        # Feldgottesdienst: offenes Viereck, drei Seiten, Blick zum Altar; je Seite 4 Kompanien nebeneinander, 10 Glieder tief
        ax, ay = ALTAR; S = {"n": [], "o": [], "w": []}; self.komp = []
        for b in range(72):
            for a in range(14): S["n"].append((ax - 39.0 + b * 1.1 + r.uniform(-0.07, 0.07), ay + 30.0 + a * 1.15 + r.uniform(-0.07, 0.07), b // 18))
        for b in range(50):
            for a in range(14):
                S["o"].append((ax - 44.0 - a * 1.15 + r.uniform(-0.07, 0.07), ay - 28.0 + b * 1.1 + r.uniform(-0.07, 0.07), 4 + b // 17)); S["w"].append((ax + 44.0 + a * 1.15 + r.uniform(-0.07, 0.07), ay - 28.0 + b * 1.1 + r.uniform(-0.07, 0.07), 7 + b // 17))
        self.viereck = {}
        for nm, ang in (("n", -math.pi / 2), ("o", 0.0), ("w", math.pi)):
            P = np.array(S[nm]); self.viereck[nm] = (R.mesh(rot(mann(None, muetze=False, gepaeck=False, gewehr=False), ang), instances=np.zeros((len(P), 7), np.float32)), P)
        # Unterricht: eine Kompanie sitzt im Halbrund vor der Tafel
        ux, uy = UNT; P = [(ux + 10.0 - (6.0 + a * 1.15) * math.cos(w_) + r.uniform(-0.15, 0.15), uy + (6.0 + a * 1.15) * math.sin(w_) + r.uniform(-0.15, 0.15)) for a in range(8) for w_ in np.linspace(-1.15, 1.15, int((6.0 + a * 1.15) * 2.3 / 0.85))]; gu = Geo()
        for (x_, y_) in P:                                                                                              # sie STEHEN im Halbrund (Rueckmeldung: die Sitzenden sahen aus, als saessen sie in der Luft); manche mit verschraenkten Armen
            ar = ((0.5, 1.2), (0.5, 1.2)) if r.random() < 0.25 else None; kw = {} if ar is None else dict(arms=ar)
            I.put(gu, landser(None, rucksack=False, nah=False, h=r.uniform(1.64, 1.82), turn=r.uniform(-0.25, 0.25), nod=r.uniform(-0.08, 0.12), **kw), x_, y_, 0.0, math.atan2(uy - y_, ux + 10.0 - x_) + r.uniform(-0.1, 0.1))
        self.m_unt = R.mesh(gu); self.sitzer = np.array(P)
        # Gewehrausgabe: drei Schlangen (in Zweierreihe) quer ueber die Hauptstrasse zu den Tischen; dahinter angetretene Zuege mit Gewehr
        gx, gy = AUSG; Q = []; W = []
        for k in range(3):
            y0 = gy - 13.0 + k * 13.0
            for i in range(2, 16): Q.append((gx + 8.6 + (i // 2) * 1.05 + r.uniform(-0.15, 0.15), y0 - 0.45 + (i % 2) * 0.9 + r.uniform(-0.12, 0.12) + 0.35 * math.sin(i * 0.5 + k)))
            for i in range(36): W.append((gx + 76.0 + (i % 12) * 1.2 + r.uniform(-0.05, 0.05), y0 * 1.6 - gy * 0.6 - 2.0 + (i // 12) * 1.3))
        self.schlange = (R.mesh(rot(mann(None, gepaeck=False, gewehr=False), math.pi), instances=np.zeros((len(Q), 7), np.float32)), np.array(Q)); self.fertig = (R.mesh(rot(mann(None, gepaeck=False, gewehr=True), math.pi), instances=np.zeros((len(W), 7), np.float32)), np.array(W))
        # Schiessbahn: 8 liegende Schuetzen, je Bahn 6 Wartende dahinter; Aufsicht und Schreiber
        fx, fy = FEUER; self.schuetzen = [(fx + 0.6, by) for by in self.bahnen]; L = np.array(self.schuetzen); Wt = [(fx - 7.0 - a * 1.3, by - 0.6 + (a % 2) * 1.2) for by in self.bahnen for a in range(6)] + [(fx - 3.0, fy - 4.0), (fx - 3.0, fy + 28.0), (fx - 3.0, fy + 60.0), (fx - 9.5, fy + 18.0)]
        self.lieger = (R.mesh(mann(liegt=True), instances=np.zeros((len(L), 7), np.float32)), L); self.warter = (R.mesh(mann(None, gepaeck=False), instances=np.zeros((len(Wt), 7), np.float32)), np.array(Wt))
        # Exerzierende Zuege auf dem Platz (gehen im Viereck), Posten, Einzelne im Lager
        self.zuege = ZUEGE
        E = [(STR + r.uniform(-1.8, 1.8), r.uniform(-700, 880)) for _ in range(40)] + [(MSTR + r.uniform(-3.4, 3.4), r.uniform(BF[1], BF[3])) for _ in range(70)] + [(float(r.choice([40.0, 120.0])) + r.uniform(-2, 2), r.uniform(180, 890)) for _ in range(30)] + [(BAHN + 12.5 + r.uniform(0, 4), r.uniform(548, 610)) for _ in range(14)] + [(r.uniform(CHAUS, 150), float(r.choice([175.0, 420.0, 660.0, 579.0])) + r.uniform(-2, 2)) for _ in range(24)]
        self.einzel = (R.mesh(mann(None, gepaeck=False, gewehr=False), instances=np.zeros((len(E), 7), np.float32)), np.array(E))
        # Franzoesische Gefangene (dunkelblauer Mantel, krapprote Hose, rotes Kaeppi) hinter dem Zaun an der Mittleren Lagerstrasse; Landsturm-Posten davor
        Fz = {1: [], -1: []}
        for i in range(760):
            sd = 1 if i % 2 else -1; yy = self.zaun[0][3] - abs(r.normal(0, 260)) if i < 560 else r.uniform(self.zaun[0][1] + 5, self.zaun[0][3] - 5)
            if yy < self.zaun[0][1] + 4 or min(abs(yy - by) for _, by in self.baracken) < 5.2: continue
            Fz[sd].append((MSTR + sd * (9.8 + abs(r.normal(0, 5.0)) if i < 560 else r.uniform(12, 95)), yy))
        self.franz = [(R.mesh(rot(mann(None, col=(0.17, 0.20, 0.34), hose=(0.62, 0.17, 0.14), hut=(0.66, 0.15, 0.13), gepaeck=False, gewehr=False), 0.0 if sd < 0 else math.pi), instances=np.zeros((len(Fz[sd]), 7), np.float32)), np.array(Fz[sd])) for sd in (1, -1)]
        Po = [(MSTR + sd * 7.6, yy) for yy in np.arange(self.zaun[0][3] - 20, self.zaun[0][1], -60.0) for sd in (-1, 1)]; self.posten = (R.mesh(mann(None, gepaeck=False), instances=np.zeros((len(Po), 7), np.float32)), np.array(Po))
        Gr = [(h[0] + r.uniform(-1.5, 1.5), h[1] + r.uniform(-1.5, 1.5)) for h in self.hoefe for _ in range(int(r.integers(0, 4)))]; E = E + Gr
        sk = [(p[0], p[1]) for p in S["n"] + S["o"] + S["w"]] + W + Wt + E + Po + Fz[1] + Fz[-1]
        self.m_sk = R.mesh(heimat.schattenkoerper(sk[len(S['n']) + len(S['o']) + len(S['w']):], 1.7)); self.m_skm = R.mesh(heimat.schattenkoerper(sk, 1.7))

    def licht(self, nacht=0.0, stimmung="tag"):
        """Licht je Szene. "tag": grauer Oktober nach Regen, tiefe blasse Sonne aus Suedwest unter der Wolkendecke. "regen": geschlossene Decke, kein Schlagschatten,
        Dunst (Anmarsch 10.-12.10., belegt: stroemender Regen). "abend": Sonne tief im Westen, warm, lange Schatten (Tageszeit des Feldgottesdienstes ANGENOMMEN).
        nacht 0..1 dunkelt ab; die Fenster (m_glut) leuchten dann warm."""
        k = 1.0 - 0.80 * nacht; self.stimmung = stimmung
        sd, sc, sk, gn, fo, ze, self.fogk, self.decke = {"tag": ((-0.50, -0.70, 0.50), (1.78, 1.38, 0.94), (0.40, 0.48, 0.64), (0.26, 0.26, 0.27), (0.70, 0.74, 0.80), (0.46, 0.53, 0.66), 1.0, 0.55),
            "regen": ((-0.35, -0.55, 0.76), (0.50, 0.52, 0.56), (0.62, 0.66, 0.72), (0.34, 0.35, 0.37), (0.62, 0.65, 0.69), (0.52, 0.55, 0.60), 2.6, 0.95),
            "abend": ((-0.86, -0.36, 0.17), (2.05, 1.12, 0.50), (0.40, 0.42, 0.60), (0.27, 0.24, 0.24), (0.84, 0.70, 0.60), (0.40, 0.46, 0.66), 1.3, 0.50)}[stimmung]
        self.R.env = dict(sunDir=sd, sunCol=tuple(c * k for c in sc), skyCol=tuple(c * (1 - 0.60 * nacht) for c in sk), gndCol=tuple(c * k for c in gn),
                          fogCol=tuple(c * (1.0 - 0.80 * nacht) for c in fo), zenith=tuple(c * (1.0 - 0.78 * nacht) for c in ze), stars=0.6 * nacht)
    def schatten(self, messe=False, center=(190.0, -260.0, 0.0), radius=800.0): self.R.sonne([self.m_welt, self.m_skm, self.m_altar] if messe else [self.m_welt, self.m_sk, self.m_unt], center=center, radius=radius, soft=3.0 if getattr(self, 'stimmung', 'tag') == 'regen' else 0.5, staerke=0.35 if getattr(self, 'stimmung', 'tag') == 'regen' else 1.0)

    def kolonnen(self, t):
        """Alle marschierenden Verbaende zur Zeit t: Liste (Richtung, x, y der Spitze). Ausmarsch nach Osten ueber den Heideweg, Rueckkehr, Zug auf der Hauptstrasse."""
        v = 1.45; L = []
        for k in range(5): L.append(("o", 250.0 + k * 150.0 + v * t, MARSCH_Y - 2.2))
        for k in range(2): L.append(("w", 1700.0 + k * 170.0 - v * t, MARSCH_Y + 2.2))
        L.append(("s", STR, 520.0 - v * t)); L.append(("n", MSTR, -900.0 + v * t)); L.append(("n", MSTR, -520.0 + v * t)); L.append(("n", -1981.0, 330.0 + v * t))
        return L

    def bild(self, cam, t=0.0, fog=0.00042, nacht=0.0, glut=None, dritte=0.0, rauch=True, messe=False, schuss=True, tk=None):
        """glut = (Gruppe, Staerke): Hervorhebung (Bernstein) fuer 'ausgabe' | 'unterricht' | 'viereck'; dritte 0..1: jeder dritte Mann EINER Kompanie leuchtet.
        tk = eigene Zeit nur fuer die Marschkolonnen (Vorgabe: t) – damit eine Szene die Weltzeit durchlaufen lassen und die Kolonnen trotzdem auf den Strassen halten kann."""
        tk = t if tk is None else tk
        R = self.R; I_ = R.instances; AMB = np.array((2.0, 1.4, 0.45))
        R.begin(cam, fog=fog * getattr(self, 'fogk', 1.0)); e = cam.eye; R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=getattr(self, 'decke', 0.55) * (1 - 0.9 * nacht), lit=0.0, depth_write=False)
        R.draw(self.m_alpen, lit=0.0, alpha=0.8 * (1 - 0.9 * nacht)); R.draw(self.m_kul, lit=0.0, alpha=1 - 0.85 * nacht); R.draw(self.m_welt)
        def exemplare(m, P, tint=None, z=0.0):
            n = len(P); T = (np.ones((n, 3)) if tint is None else tint) * self.var_t[:n]; R.draw(I_(m, np.concatenate([P[:, :2], np.full((n, 1), z), self.var_g[:n], T], 1)))        # jeder Mann etwas anders gross und getoent
        k = int(round(t * 30 * self.NP / 32.0)) % self.NP                                                                      # Schrittzyklus 32 Bilder
        je = {}
        for nm, x, y in self.kolonnen(tk):
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]; P = np.stack([x + c * self.kol[:, 0] - s * self.kol[:, 1], y + s * self.kol[:, 0] + c * self.kol[:, 1]], 1); je.setdefault(nm, []).append(P)
        for (x0, y0, w, h, ph) in (() if messe else self.zuege):                                                                                  # exerzierende Zuege: Rechteckbahn
            U = 2 * (w + h); d = (ph * U + 1.45 * t) % U; seg = ("o", x0 + d, y0) if d < w else ("n", x0 + w, y0 + d - w) if d < w + h else ("w", x0 + w - (d - w - h), y0 + h) if d < 2 * w + h else ("s", x0, y0 + h - (d - 2 * w - h))
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[seg[0]]; K = self.kol[:48]; je.setdefault(seg[0], []).append(np.stack([seg[1] + c * K[:, 0] - s * K[:, 1], seg[2] + s * K[:, 0] + c * K[:, 1]], 1))
        for nm, Ps in je.items():
            Pa = np.concatenate(Ps)[:1500]; G = (self.m_gang if self.kol_gewehr else self.m_gang0)[nm]
            if not drei.LOOK: exemplare(G[k], Pa); continue
            # Runde 7: nicht mehr alle im selben Bild des Schritts – drei Gruppen, je um ein, zwei Schrittbilder versetzt (Rekruten nach neun Stunden Marsch gehen nicht wie ein Uhrwerk; ANGENOMMEN)
            n = len(Pa); idx = (np.arange(n) * 7 + (np.arange(n) // 4) * 3) % 3
            for gi, dk in enumerate((0, 2, -1)):
                sel = idx == gi
                if sel.any(): T = self.var_t[:n][sel]; R.draw(I_(G[(k + dk) % self.NP], np.concatenate([Pa[sel, :2], np.zeros((int(sel.sum()), 1)), self.var_g[:n][sel], T], 1)))
        self.spitzen = self.kolonnen(tk)
        self.leben.zeichne(cam, t, nacht, self.spitzen); self.momente.zeichne(cam, t)
        if nacht > 0.02: R.draw(self.m_glut, alpha=min(1.0, nacht * 1.25), lit=0.0)
        gl = glut or (None, 0.0)
        for nm in ("n", "o", "w"):
            if not messe: break
            m, P = self.viereck[nm]; T = np.ones((len(P), 3))
            if gl[0] == "viereck": T = T * (1 - gl[1]) + AMB * gl[1]
            if dritte > 0:
                sel = (P[:, 2] == 1) & (np.arange(len(P)) % 3 == 0); T[sel] = T[sel] * (1 - dritte) + AMB * 1.25 * dritte
            exemplare(m, P, T)
        if not messe: R.draw(self.m_unt)
        else: R.draw(self.m_altar)
        m, P = self.fertig; exemplare(m, P, None if gl[0] != "ausgabe" else np.ones((len(P), 3)) * (1 - gl[1]) + AMB * gl[1])
        m, P = self.posten; exemplare(m, P)
        for m, P in self.franz: exemplare(m, P)
        m, P = self.lieger; exemplare(m, P, z=0.24); m, P = self.warter; exemplare(m, P); m, P = self.einzel; exemplare(m, P)
        if nacht > 0.01:
            for nm, x, y in self.spitzen:
                c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]
                for j in range(4): R.draw(self.m_laterne, I.place(x - c * (2 + j * 22.0) - s * 2.6, y - s * (2 + j * 22.0) + c * 2.6, 1.3), emis=nacht, lit=0.0)
        if rauch:
            for i, p in enumerate(self.kuechen + [self.schlot]):
                for j in range(7):
                    u = ((t * 0.16 + j / 7.0 + i * 0.13) % 1.0); R.draw(self.m_rauch, I.place(p[0] - 6.0 * u * u * 4, p[1] + 3.0 * u * u * 4, p[2] + 9.0 * u, 0.0, 0.5 + 2.6 * u), alpha=0.30 * (1 - u) * (1 - 0.7 * nacht), depth_write=False)
        if schuss and nacht < 0.5:
            for i, p in enumerate(self.schuetzen):
                d_ = (t + i * 1.37) % (4.1 + 0.45 * i)
                if d_ < 0.07: R.draw(self.m_blitz, I.place(p[0] + 1.6, p[1], 0.5, 0.0, 0.22), emis=1.0, lit=0.0)
                if d_ < 1.6: R.draw(self.m_rauch, I.place(p[0] + 1.8 + 0.5 * d_, p[1] + 0.6 * d_, 0.6 + 0.5 * d_, 0.0, 0.25 + 0.6 * d_), alpha=0.34 * (1 - d_ / 1.6), depth_write=False)
