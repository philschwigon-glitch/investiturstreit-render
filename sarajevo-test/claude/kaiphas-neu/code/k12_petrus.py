"""k12 – Petrus im Hof (15:14,2–16:11,0). Waehrend oben im Saal verhoert wird, kommt der eine, der gefolgt ist, durch das Tor in den Hof des
Hohepriesters, stellt sich ans Kohlenfeuer – und wird dreimal erkannt: von der Magd, von den Maennern am Feuer, von einem Verwandten des Knechts
mit dem Ohr. Dreimal streitet er ab. Der Hahn kraeht; oben auf der Galerie dreht Jesus sich um und sieht ihn an (nur Lukas). Petrus geht durch
das Tor hinaus und bricht draussen an der Mauer zusammen.
ANFANG: exakt K_11_12 (Hof, Feuer, Petrus am Tor, Nacht, keine Blende) – k11 endet dort. ENDE: exakt K_12_13 = (-420, -480, 70, 900, 250, 40, 36),
erste Daemmerung (Nachtanteil NACHT_ENDE), die blaue Marke steht noch am Tor des Hauses (k13: "the last blue dot has gone dark" 971,1–973,3).
Die Szene benutzt Haus, Hof, Feuer und Licht aus k11_verhoer (dieselben Netze, damit an der Grenze nichts springt).
ANNAHMEN: Lage und Form des Hauses angenommen (stadt.haus_kaiphas). Ablauf nach Markus 14,66–72 (Magd – er geht zum Torweg – die Umstehenden –
"du bist ein Galilaeer"), der Verwandte nach Johannes 18,26, der Blick Jesu nach Lukas 22,61. Dass Jesus dabei auf der Galerie vor dem Saal steht,
wo jeder im Hof steht, wie viele am Feuer sind und wo genau Petrus draussen niedersinkt, ist frei gestaltet. Der Hahn sitzt auf dem Schattendach.
python3 code/k12_petrus.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen
import k_gemein as KG
import k11_verhoer as K11

A0, A1 = 914.2, 971.0       # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json); "… and weeps" endet 970,5, der naechste Satz beginnt 971,1
NACHT0 = K11.NACHT; NACHT_ENDE = NACHT0 - 0.10          # erste Daemmerung: der Nachtanteil sinkt ab dem Hahnenschrei leicht
K_12_13 = (-420.0, -480.0, 70.0, 900.0, 250.0, 40.0, 36.0)
PI = math.pi
T_AB, T_DA = 967.4, 970.85   # Schlussfahrt hinaus: Beginn, Ankunft auf K_12_13 (danach ruht das Bild)
# ---- Zeiten (aufs Wort)
T_REIN = (915.6, 921.6)     # "has slipped in through the gate" 918,3–919,6
T_FEUER = (927.0, 930.4)    # "he goes and stands beside" 928,2–929,6
T_MAGD = (927.0, 931.0)     # "a servant girl looks at him for a long time" 930,3–932,8
T_N1 = 936.1                # "I don't know what you're talking about"
T_WEG = (938.0, 942.0)      # er weicht zum Torweg aus (Mk 14,68); "then the men around the fire" 938,4
T_N2 = 945.2                # nach "you talk like a Galilean" 944,1–945,6
T_VERW = (946.4, 948.0)     # "one of those steps forward" 946,2–947,6
T_N3 = 955.7                # "I do not know this man"
T_HAHN = (959.3, 960.7)     # "a rooster crows" 959,4–960,5
T_BLICK = (962.0, 963.3)    # "Jesus turned around and looked at him" 962,1–964,5
T_RAUS = (964.4, 968.5)     # "he goes out through the gate" 965,2–967,2; "breaks down and weeps" 968,5–970,5


def glatt_w(P, s, b=0.5):
    """Ort und (geglaettete) Richtung auf dem Linienzug P bei Bogenlaenge s."""
    q, _ = KG.auf_weg(P, s); a, _ = KG.auf_weg(P, s - b); c, _ = KG.auf_weg(P, s + b)
    return q, math.atan2(c[1] - a[1], c[0] - a[0])

def _wickel(a): return (a + PI) % (2 * PI) - PI
def mix(a, b, u): return a + (b - a) * u
def mixa(A, B, u): return tuple(tuple(mix(x, y, u) for x, y in zip(p, q)) for p, q in zip(A, B))


def hahn(u=0.0):
    """Hahn (Blick nach +x, Fuesse auf z = 0, ~0,45 m hoch). u = 0..1: er reckt den Hals und kraeht (Schnabel offen, Kopf im Nacken)."""
    g = Geo(); I = innen; E = KG._ell
    rot = (0.80, 0.12, 0.08); braun = (0.55, 0.30, 0.14); dunkel = (0.10, 0.13, 0.12); gelb = (0.85, 0.66, 0.22); gold = (0.80, 0.52, 0.18)
    E(g, braun, I.tr(0.0, 0, 0.24) @ I.ry(-0.25) @ I.sc(0.15, 0.095, 0.105))                         # Rumpf
    E(g, gold, I.tr(0.07, 0, 0.29) @ I.ry(-0.9 - 0.3 * u) @ I.sc(0.10, 0.075, 0.07))                 # Brust / Halsbehang
    hx, hz = 0.13 + 0.02 * u, 0.40 + 0.06 * u                                                         # Kopf
    I.limb(g, (0.09, 0, 0.30), (hx, 0, hz), 0.055, 0.035, gold, 10)
    E(g, gold, I.tr(hx, 0, hz) @ I.sc(0.042, 0.036, 0.040))
    k = -0.15 - 0.75 * u                                                                               # Schnabel: zeigt beim Kraehen nach oben
    d = (math.cos(k), -math.sin(k)); I.limb(g, (hx + 0.03 * d[0], 0, hz + 0.03 * d[1]), (hx + 0.085 * d[0], 0, hz + 0.085 * d[1] + 0.012 * u), 0.014, 0.002, gelb, 6)
    if u > 0.05: I.limb(g, (hx + 0.03 * d[0], 0, hz + 0.03 * d[1] - 0.008), (hx + 0.075 * d[0] + 0.012 * u, 0, hz + 0.075 * d[1] - 0.03 * u), 0.011, 0.002, gelb, 6)
    for i, (dx, r_) in enumerate(((-0.02, 0.016), (0.0, 0.021), (0.022, 0.017))): g.sphere((hx + dx, 0, hz + 0.042 + 0.006 * (i == 1)), r_, rot, 0.0, 6, 4)   # Kamm
    g.sphere((hx + 0.03, 0, hz - 0.045), 0.017, rot, 0.0, 6, 4)                                        # Kehllappen
    for i, (w, l, c_) in enumerate(((1.25, 0.20, dunkel), (0.95, 0.24, (0.12, 0.22, 0.18)), (0.65, 0.22, dunkel), (0.35, 0.17, braun))):              # Schwanzfedern
        E(g, c_, I.tr(-0.12 - 0.5 * l * math.cos(w), 0.012 * (i - 1.5), 0.27 + 0.5 * l * math.sin(w)) @ I.ry(w) @ I.sc(l * 0.5, 0.012, 0.035))
    E(g, (0.42, 0.22, 0.10), I.tr(-0.02, 0.085, 0.25) @ I.ry(-0.2) @ I.sc(0.10, 0.02, 0.06)); E(g, (0.42, 0.22, 0.10), I.tr(-0.02, -0.085, 0.25) @ I.ry(-0.2) @ I.sc(0.10, 0.02, 0.06))   # Fluegel
    for sy in (-0.04, 0.04):
        I.limb(g, (0.0, sy, 0.16), (0.01, sy, 0.0), 0.011, 0.008, gelb, 6); I.limb(g, (0.01, sy, 0.006), (0.06, sy, 0.004), 0.007, 0.003, gelb, 5)
    return g


class Akteur:
    """Figur mit Wegen (Geher) und Standposen. gaenge = [(t0, t1, [(x', y'), …])] im Rahmen des Hauses."""
    def __init__(self, sz, fn, start, gaenge, schritt=1.4, ang0=0.0, n=12):
        self.sz = sz; self.fn = fn; self.start = start; self.ang0 = ang0; self.cache = {}
        self.G = [(t0, t1, np.array(L, float), float(np.sum(np.linalg.norm(np.diff(np.array(L, float), axis=0), axis=1)))) for (t0, t1, L) in gaenge]
        self.geher = KG.Geher(sz.W, lambda ph: fn(walk=ph), n=n, schritt=schritt) if gaenge else None
    def lage(self, ta):
        """(x', y', ang', geht, strecke)"""
        pos = self.start; ang = self.ang0; acc = 0.0
        for (t0, t1, L, ln) in self.G:
            if ta >= t1: pos = tuple(L[-1]); ang = math.atan2(L[-1][1] - L[-2][1], L[-1][0] - L[-2][0]); acc += ln
            elif ta > t0:
                u = ramp(ta, t0, t1); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5; q, w = glatt_w(L, u * ln); return (float(q[0]), float(q[1]), w, True, acc + u * ln)
            else: break
        return (pos[0], pos[1], ang, False, acc)
    def netz(self, **kw):
        key = tuple(sorted((k, tuple(tuple(round(float(c), 2) for c in p) if p is not None else None for p in v) if isinstance(v, tuple) else (round(float(v), 2) if isinstance(v, float) else v)) for k, v in kw.items()))
        m = self.cache.get(key)
        if m is None: m = self.cache[key] = self.sz.R.mesh(self.fn(**kw))
        return m


def q05(v): return round(float(v) / 0.025) * 0.025
def q10(u): return round(float(u) * 40) / 40.0                                            # Runde 6: doppelt so fein (40 Stufen)


class Szene:
    name = "k12"; DUR = A1 - A0; out = "k12_petrus.mp4"

    def __init__(self):
        self.K = K = K11.Szene(); self.W = Wt = K.W; self.R = R = Wt.R; self.Rk = Rk = K.Rk; self.F = F = K.F; self.OG = F + 4.7
        self.dg = math.degrees(stadt.KAIPHAS_DREH)
        PF = lambda **kw: KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)
        self.pt_h = (25.6, 1.25)                                                                    # wie k11: draussen am Torpfosten
        self.B = B = (10.2, -0.9); self.S1 = S1 = (1.93, -0.52); self.ENDE = (24.85, -3.75)
        self.petrus = Akteur(self, PF, self.pt_h, [(T_REIN[0], T_REIN[1], [self.pt_h, (23.6, 0.25), (19.0, 0.0), (14.0, 0.0), (8.0, -1.2)]),
                                                    (T_FEUER[0], T_FEUER[1], [(8.0, -1.2), (4.4, -1.0), S1]),
                                                    (T_WEG[0], T_WEG[1], [S1, (3.0, -0.9), (5.0, -0.95), B]),
                                                    (T_RAUS[0], T_RAUS[1], [B, (13.4, -0.15), (19.0, 0.0), (23.9, 0.0), (25.75, -1.3), self.ENDE])], schritt=1.5, ang0=PI - 0.5, n=14)
        self.magd = Akteur(self, lambda **kw: KG.pilger_figur(1, 1.62, frau=True, **kw), (6.0, -10.6), [(T_MAGD[0], T_MAGD[1], [(6.0, -10.6), (5.7, -7.6), (3.9, -4.0), (2.9, -2.3)])], schritt=1.2, ang0=PI / 2)
        self.d1 = Akteur(self, lambda **kw: KG.pilger_figur(0, 1.70, **kw), (0.0, 10.6), [(916.4, 920.4, [(0.0, 10.6), (0.6, 7.5), (2.6, 4.2), (3.2, 2.5)]), (939.0, 941.6, [(3.2, 2.5), (5.2, 1.5), (7.4, 0.5)])], ang0=-PI / 2)
        self.d2 = Akteur(self, lambda **kw: KG.pilger_figur(3, 1.74, **kw), (-6.0, -10.6), [(917.0, 921.6, [(-6.0, -10.6), (-5.4, -7.8), (-1.5, -5.0), (0.5, -3.4)]), (939.3, 942.4, [(0.5, -3.4), (3.3, -4.0), (5.4, -3.3), (6.9, -2.6)])], ang0=PI / 2)
        self.d3 = Akteur(self, lambda **kw: KG.pilger_figur(4, 1.72, **kw), (8.0, 10.6), [(917.6, 921.8, [(8.0, 10.6), (7.4, 8.0), (3.6, 5.2), (1.6, 3.9)]), (939.8, 942.8, [(1.6, 3.9), (4.0, 2.9), (5.9, 1.9)]), (T_VERW[0], T_VERW[1], [(5.9, 1.9), (7.4, 1.5), (8.5, 0.15)])], ang0=-PI / 2 - 0.3)
        hb = ((0.20, 0.05, 0.93), (0.20, -0.05, 0.93))                                              # gebundene Haende
        self.jesus = Akteur(self, lambda **kw: KG.jesus_figur(reach=hb, **kw), (6.0, 10.5), [(958.6, 961.2, [(6.0, 10.5), (6.0, 9.2), (6.0, 7.85)]), (965.6, 975.0, [(6.0, 7.85), (4.5, 8.5), (-9.0, 8.5)])], schritt=1.2, ang0=-PI / 2)
        def wache(**kw):
            f = KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), **kw)
            return f
        self.w1 = Akteur(self, wache, (6.9, 11.4), [(958.9, 961.4, [(6.9, 11.4), (7.0, 9.4), (7.15, 8.2)]), (965.6, 975.0, [(7.15, 8.2), (5.8, 8.9), (-7.8, 8.9)])], schritt=1.3, ang0=-PI / 2)
        self.w2 = Akteur(self, wache, (5.1, 11.4), [(958.4, 960.9, [(5.1, 11.4), (5.0, 9.4), (4.85, 8.2)]), (965.6, 975.0, [(4.85, 8.2), (3.2, 8.6), (-10.2, 8.6)])], schritt=1.3, ang0=-PI / 2)
        self.hahn_p = (11.5, 6.92, K.zk + 9.0); self.m_hahn = [R.mesh(hahn(i / 20.0)) for i in range(21)]
        self.p_b = KG.Punkte(Wt, 2); self._hk = {}
        self._kamera()

    # -------------------------------------------------------------------------------------------- Orte
    def w(self, x, y, z=0.0):
        p = self.Rk.P(x, y); return (float(p[0]), float(p[1]), self.F + z)

    def _kamera(self):
        K = self.K; k0 = K.K_11_12; dg = self.dg
        def h(t, x, y, z, d, az, el, fov=36): p = self.w(x, y, z); return (t, (p[0], p[1], p[2], d, az - dg, el, fov))
        self.keys = [(A0, tuple(k0)), h(915.9, 18.0, 0.0, 1.2, 38.0, 322, 46),                     # erst zum Tor hinueber: dort steht er noch draussen
                     h(918.2, 12.0, 0.0, 1.2, 32.0, 345, 50), h(921.6, 7.5, -1.0, 1.2, 24.0, 385, 55), h(925.0, 6.0, -0.9, 1.3, 15.0, 425, 28),
                     h(929.0, 3.2, -0.8, 1.3, 11.5, 440, 24), h(932.5, 2.5, -1.3, 1.35, 8.4, 436, 22), h(937.5, 2.7, -1.3, 1.35, 8.8, 434, 22),
                     h(942.0, 8.5, -1.0, 1.3, 11.0, 428, 20), h(946.0, 8.8, -0.6, 1.3, 8.6, 395, 15), h(952.0, 9.3, -0.4, 1.4, 6.8, 370, 12),
                     h(957.5, 9.4, 0.3, 1.6, 8.6, 352, 9, 38), h(959.6, 8.2, 3.0, 2.7, 12.0, 340, -4, 44), h(963.3, 7.6, 3.2, 2.7, 12.0, 332, -4, 44),
                     h(965.5, 8.0, 2.4, 2.6, 16.0, 328, 42, 40), h(966.5, 15.0, -0.5, 2.0, 28.0, 308, 47, 38),   # erst im Hof ueber die Daecher steigen, dann hinaus (nicht durch die Fluegel)
                     h(T_AB, 22.0, -2.2, 1.5, 42.0, 292, 50),
                     h(T_AB + 1.1, 23.0, -2.4, 1.5, 47.0, 280, 52)]

    def kamera(self, ta):
        """Bis T_AB die Fahrt; danach zieht die Kamera weich hinaus, bremst ab und RUHT ab T_DA exakt auf K_12_13 (k13 beginnt dort)."""
        if ta <= T_AB: return KG.fahrt(self.keys, ta)
        if ta >= T_DA: return drei.Cam(K_12_13[:3], K_12_13[3], K_12_13[4], K_12_13[5], K_12_13[6])
        a = np.array(self.keys[-2][1], float); b = np.array(K_12_13, float); x = (ta - T_AB) / (T_DA - T_AB)
        u = 0.3 * (1.0 - (1.0 - x) ** 3) + 0.7 * x * x * x * (x * (6.0 * x - 15.0) + 10.0)       # faehrt ohne Halt weiter, bremst weich ab
        v = a + (b - a) * u; v[3] = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * u); return drei.Cam(v[:3], v[3], v[4], v[5], v[6])

    def nacht(self, ta): return NACHT0 + (NACHT_ENDE - NACHT0) * ease(ramp(ta, 959.0, 970.5))

    # -------------------------------------------------------------------------------------------- Darsteller: Liste (Netz, x', y', z, ang', hell)
    def _petrus(self, ta):
        A = self.petrus; x, y, ang, geht, s = A.lage(ta); B = self.B
        if geht: return ("geher", A, x, y, 0.0, ang, s)
        def schuettel(t0, t1, f=1.7, a=0.32): return a * math.sin(2 * PI * f * (ta - t0)) * pulse(ta, t0, t1, 0.2, 0.3)
        haengt = ((0.05, 0.15), (0.05, 0.15)); kalt = ((0.55, 2.2), (0.50, 2.3)); warm = ((1.05, 0.55), (1.05, 0.55)); abwehr = ((1.30, 1.55), (1.30, 1.55)); schwur = ((0.75, 2.2), (1.75, 1.15))
        if ta < T_REIN[0] + 0.01:                                                                    # wie am Ende von k11, dreht sich zum Tor
            u = ease(ramp(ta, A0 + 0.05, T_REIN[0])); return (A.netz(lean=0.06, nod=-0.02, turn=q05(-0.3 * (1 - u))), x, y, 0.0, mix(PI - 0.5, PI + 0.42, u))
        if ta < T_FEUER[0] + 0.01:                                                                   # steht im Schatten, friert, sieht sich um
            u = q10(ease(ramp(ta, T_REIN[1], T_REIN[1] + 0.8))); t_ = 0.45 * math.sin((ta - 921.0) * 0.9) * ramp(ta, 921.6, 923.0)
            return (A.netz(arms=mixa(haengt, kalt, u), lean=0.07, nod=0.05, turn=q05(t_)), x, y, 0.0, ang)
        if ta < T_WEG[0] + 0.01:                                                                     # am Feuer
            u = q10(ease(ramp(ta, T_FEUER[1], T_FEUER[1] + 0.8))); ud = ease(ramp(ta, 934.3, 935.9)); ua = q10(ease(ramp(ta, 936.0, 936.5)) * (1 - ease(ramp(ta, 937.6, 938.0))))
            arme = mixa(mixa(haengt, warm, u), abwehr, ua); tn = 0.75 * ease(ramp(ta, 932.6, 934.6)) * (1 - 0.6 * ud) + schuettel(936.1, 937.7)
            return (A.netz(arms=arme, lean=0.06 - 0.10 * ua, nod=q05(0.08 * (1 - ud)), turn=q05(tn), spread=0.0) if False else A.netz(arms=arme, lean=q05(0.06 - 0.10 * ua), nod=q05(0.08 * (1 - ud)), turn=q05(tn)), x, y, 0.0, ang + 0.95 * ud)
        if ta < T_RAUS[0] + 0.01:                                                                    # im Torweg (Mk 14,68)
            ud = ease(ramp(ta, 943.0, 944.4)); a_ = ang - PI * ud                                    # er dreht sich zu den Rufern um (Gesicht zur Kamera)
            u2 = q10(ease(ramp(ta, 944.5, 945.0)) * (1 - ease(ramp(ta, 946.4, 947.0)))); u3 = q10(ease(ramp(ta, 953.2, 953.9)) * (1 - ease(ramp(ta, 957.7, 958.3))))
            arme = mixa(mixa(haengt, abwehr, u2), schwur, u3)
            uh = ease(ramp(ta, 958.9, 959.8)); uj = ease(ramp(ta, 961.2, 962.2)); us = ease(ramp(ta, 963.5, 964.3))   # Hahn – Blick hinauf – er senkt den Kopf
            tn = schuettel(944.7, 946.2) + schuettel(954.2, 957.3, 1.9, 0.28) - 0.80 * uh * (1 - uj) - 0.45 * uj
            nd = 0.10 * (1 - ud) - 0.36 * uh * (1 - us) + 0.30 * us
            return (A.netz(arms=arme, lean=q05(-0.05 * max(u2, u3) + 0.10 * us), nod=q05(nd), turn=q05(tn)), x, y, 0.0, a_ - 0.70 * uh)
        # draussen an der Mauer: er sinkt auf die Knie, das Gesicht in den Haenden
        u = ramp(ta, T_RAUS[1], T_RAUS[1] + 1.4); a_ = mix(ang, -PI / 2 + 0.1, ease(ramp(ta, T_RAUS[1], T_RAUS[1] + 0.6))); wg = 0.04 * math.sin((ta - 969.0) * 4.2)
        def weint(**kw):                                                                             # die Haende vor dem Gesicht (Ort des Kopfes aus der Pose)
            key = tuple(sorted(kw.items())); r = self._hk.get(key)
            if r is None: hd = np.asarray(A.fn(**kw).head, float); r = self._hk[key] = ((float(hd[0]) + 0.115, 0.065, float(hd[2]) - 0.01), (float(hd[0]) + 0.115, -0.065, float(hd[2]) - 0.01))
            return A.netz(reach=r, **kw)
        if u >= 1.0: m = weint(kniend="fersen", lean=q05(0.34 + wg), nod=0.50)
        else:                                                                                        # Runde 6: stufenlos – das Netz des Stehenden geht Punkt fuer Punkt in das des Knienden ueber (gleicher Aufbau)
            i = int(round(ease(u) * 32)); m = self._hk.get(("morph", i))
            if m is None:
                if "d0" not in self._hk:
                    weint(kniend="fersen", lean=0.34, nod=0.50); r = self._hk[tuple(sorted(dict(kniend="fersen", lean=0.34, nod=0.50).items()))]
                    self._hk["d0"] = A.fn(lean=0.10, nod=0.12, arms=((0.3, 0.9), (0.3, 0.9))).data(); self._hk["d1"] = A.fn(reach=r, kniend="fersen", lean=0.34, nod=0.50).data()
                d0, d1 = self._hk["d0"], self._hk["d1"]
                if d0.shape != d1.shape: m = A.netz(lean=0.10, nod=0.12, arms=((0.3, 0.9), (0.3, 0.9))) if i < 16 else weint(kniend="fersen", lean=0.34, nod=0.50)
                else:
                    w = i / 32.0; d = d0 * (1 - w) + d1 * w; n = d[:, 3:6]; d[:, 3:6] = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); m = self.R.mesh(d.astype(np.float32))
                self._hk[("morph", i)] = m
        return (m, x, y, 0.0, a_)

    def _steh(self, A, ta, ziel, t_dreh, kw):
        """Stehender Nebendarsteller: dreht sich ab t_dreh zu ziel (x', y')."""
        x, y, ang, geht, s = A.lage(ta)
        if geht: return ("geher", A, x, y, 0.0, ang, s)
        if ziel is not None:
            u = ease(ramp(ta, t_dreh, t_dreh + 0.9)); ang = ang + _wickel(math.atan2(ziel[1] - y, ziel[0] - x) - ang) * u
        return (A.netz(**kw), x, y, 0.0, ang)

    def darsteller(self, ta):
        out = []; px, py = self.petrus.lage(ta)[:2]; hand = ((1.05, 0.55), (1.05, 0.55)); haengt = ((0.05, 0.15), (0.05, 0.15))
        out.append((self._petrus(ta), 1.75 + 0.3 * ramp(ta, 938.0, 941.0) - 0.75 * ramp(ta, 966.6, 968.2)))
        # die Magd: kommt aus der Tuer des Suedfluegels, mustert ihn lange, zeigt auf ihn
        if ta >= T_MAGD[0]:
            uz = q10(ease(ramp(ta, 933.3, 933.9)) * (1 - ease(ramp(ta, 937.2, 938.2)))); ul = q10(ease(ramp(ta, 931.0, 932.0)) * (1 - ease(ramp(ta, 938.0, 939.0))))
            kw = dict(lean=q05(0.14 * ul), nod=q05(-0.06 * ul))
            if uz > 0: kw["reach"] = (None, (0.30 + 0.34 * uz, -0.16, 1.00 + 0.30 * uz))
            out.append((self._steh(self.magd, ta, (px, py), 930.9 if ta < 938 else 938.2, kw), 1.5))
        # zwei Maenner vom Feuer: drehen sich um, gehen ihm nach, "du bist doch einer von ihnen – du redest wie ein Galilaeer"
        u1 = q10(ease(ramp(ta, 941.1, 941.6)) * (1 - ease(ramp(ta, 943.4, 944.2)))); kw = dict(arms=hand if ta < 938.6 else haengt, nod=0.06 if ta < 938.6 else 0.0)
        if u1 > 0: kw = dict(reach=(None, (0.30 + 0.34 * u1, -0.14, 1.05 + 0.33 * u1)), lean=0.06)
        if ta >= 916.4: out.append((self._steh(self.d1, ta, (px, py) if ta > 938.5 else (0.0, 0.0), (938.5 if ta < 939.0 else 941.6) if ta > 938.5 else 920.4, kw), 1.45))
        u2 = q10(ease(ramp(ta, 942.5, 943.1)) * (1 - ease(ramp(ta, 945.6, 946.4)))); kw = dict(arms=hand if ta < 938.9 else haengt, nod=0.06 if ta < 938.9 else 0.0)
        if u2 > 0: kw = dict(arms=mixa(haengt, ((1.15, 1.0), (1.25, 0.8)), u2), lean=0.08, spread=0.0) if False else dict(arms=mixa(haengt, ((1.15, 1.0), (1.25, 0.8)), u2), lean=0.08)
        if ta >= 917.0: out.append((self._steh(self.d2, ta, (px, py) if ta > 938.8 else (0.0, 0.0), (938.8 if ta < 939.3 else 942.4) if ta > 938.8 else 921.6, kw), 1.45))
        # der Verwandte (Joh 18,26): tritt vor, zeigt auf ihn
        u3 = q10(ease(ramp(ta, 950.2, 950.9)) * (1 - ease(ramp(ta, 953.6, 954.6)))); kw = dict(arms=hand if ta < 939.3 else haengt, nod=0.06 if ta < 939.3 else 0.0)
        if u3 > 0: kw = dict(reach=((0.28, 0.16, 1.18), (0.30 + 0.36 * u3, -0.12, 1.05 + 0.36 * u3)), lean=0.10)
        if ta >= 917.6: out.append((self._steh(self.d3, ta, (px, py) if ta > 939.2 else (0.0, 0.0), (939.2 if ta < 939.8 else (942.8 if ta < T_VERW[0] else T_VERW[1])) if ta > 939.2 else 921.8, kw), 1.45))
        # oben auf der Galerie: Jesus wird aus dem Saal gefuehrt, dreht sich um und sieht hinab (Lk 22,61)
        if ta >= 958.4:
            OGh = 4.7
            for A_, sp in ((self.w1, 0.24), (self.w2, -0.24)):
                l = A_.lage(ta)
                if l[3]: out.append((("geher", A_, l[0], l[1], OGh, l[2], l[4]), 1.5))
                elif ta >= 958.4: out.append(((A_.netz(arms=((0.05, 0.2), (0.05, 0.2)), turn=q05(sp * 2.2 * ease(ramp(ta, 961.6, 962.6)))), l[0], l[1], OGh, l[2]), 1.5))
            l = self.jesus.lage(ta)
            if l[3]: out.append((("geher", self.jesus, l[0], l[1], OGh, l[2], l[4]), 2.6))
            elif ta >= 958.6:
                ud = ease(ramp(ta, T_BLICK[0] - 0.2, T_BLICK[1])); zw = math.atan2(py - l[1], px - l[0]); a_ = l[2] + _wickel(zw - l[2]) * 0.75 * ud
                out.append(((self.jesus.netz(turn=q05(_wickel(zw - a_) * ud), nod=q05(0.30 * ud)), l[0], l[1], OGh, a_), 2.6))
        return out

    def zeichne(self, ta, hell, D=None, faktor=1.0):
        R = self.R; D = D if D is not None else self.darsteller(ta); st = stadt.KAIPHAS_DREH
        for (e, hf) in D:
            hell(hf * faktor)
            if e[0] == "geher":
                _, A, x, y, z, ang, s = e; p = self.w(x, y, z); A.geher.draw(p[0], p[1], p[2], ang + st, s)
            else:
                m, x, y, z, ang = e; p = self.w(x, y, z); R.draw(m, M=innen.place(p[0], p[1], p[2], ang + st))
        uk = ease(ramp(ta, T_HAHN[0], T_HAHN[0] + 0.3)) * (1 - ease(ramp(ta, T_HAHN[1] - 0.3, T_HAHN[1]))); hp = self.Rk.P(*self.hahn_p[:2])
        if ta < 934.0: hell(1.0); return                                                           # der Hahn kommt, solange das Dach nicht im Bild ist
        hell(2.2 * faktor); R.draw(self.m_hahn[int(round(uk * 20))], M=innen.place(float(hp[0]), float(hp[1]), self.hahn_p[2], st - PI / 2 - 0.35)); hell(1.0)

    def petrus_ort(self, ta, hoch=0.0):
        x, y = self.petrus.lage(ta)[:2]; return self.w(x, y, hoch)

    # -------------------------------------------------------------------------------------------- Bilder
    def lichter(self, ta):
        """Feuerschein (wie k11) und ab dem Rueckzug ein kuehles Mondlicht im Torweg (weich eingeblendet), damit man die Gesichter dort lesen kann."""
        u = ease(ramp(ta, 937.0, 941.0)) * (1 - ease(ramp(ta, 966.5, 969.5))); L = [self.K.feuerlicht(ta)]
        if u > 0: L.append((self.w(10.5, -2.5, 6.5), 17.0, (0.15 * u, 0.18 * u, 0.26 * u)))
        return L

    def grund(self, cam, ta, t):
        """Nachtstadt, Haus, Hof und Feuer: K11.Szene.bild(offen=False) selbst (damit an der Grenze nichts springt) – nur der Nachtanteil und
        die zusaetzlichen Lichter werden beim Aufruf von Welt.bild eingesetzt."""
        R = self.R; K = self.K; Wt = self.W; orig = Wt.bild; n = self.nacht(ta); mehr = self.lichter(ta)[1:]
        def wb(*a, **k): R.lights = list(R.lights) + mehr; k["nacht"] = n; return orig(*a, **k)
        Wt.bild = wb
        try: return K.bild(cam, ta, t, False)
        finally: del Wt.bild

    def bild_haupt(self, cam, ta, t):
        R = self.R; K = self.K; Wt = self.W; hell = self.grund(cam, ta, t)
        self.zeichne(ta, hell)
        q = self.petrus_ort(ta, 2.5); d = float(np.linalg.norm(cam.eye - np.array(q))); gr = float(np.clip(0.34 * d / 46.0, 0.07, 0.34)) if d < 60 else float(np.clip(d / 190.0, 0.34, 7.5))
        R.ctx.depth_func = "1"; self.p_b.draw([q], gr, KG.BLAU, emis=0.75, alpha=0.5); R.ctx.depth_func = "<"; self.p_b.draw([q], gr, KG.BLAU, emis=1.1)
        Wt.schluss(cam, t, 0.25)
        a = R.end(None, bloom=0.6, thr=0.95, vig=0.38); R.lights = []; R.shadow(None); return a

    def lupenbild(self, lc, ta, t, fuell=(0.33, 0.39, 0.55), nacht=0.58, faktor=1.25):
        """Lupe = Hauptbild: dieselben Darsteller am selben Ort, nur aus der Naehe (Haus, Hof und Feuer wie im Hauptbild)."""
        R = self.R; K = self.K; e_ = lc.eye; R.lights = [((float(e_[0]), float(e_[1]), float(e_[2]) + 3.0), 30.0, fuell)] + self.lichter(ta)[:1]
        def extra(hell):
            hell(1.0); R.stein = 1.0; R.draw(K.m_haus); R.draw(K.m_deckel); R.stein = 0.0; K.hof_zeichnen(ta, hell); self.zeichne(ta, hell, faktor=faktor)
        L = self.W.lupenbild(lc, t, extra=extra, nacht=nacht, volk=False, kaiphas=False, wege=False, himmel_=True); R.lights = []; return L

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta); st = self.dg
        aH = pulse(ta, 958.6, 961.0, 0.5, 0.5); aJ = pulse(ta, 961.5, 964.5, 0.5, 0.5); aW = pulse(ta, 967.3, 970.8, 0.5, 0.45)
        LH = LJ = LW = None
        if aH > 0:
            hp = self.Rk.P(*self.hahn_p[:2]); LH = self.lupenbild(KG.lupencam((float(hp[0]), float(hp[1]), self.hahn_p[2]), 350 - st, -4.0, 2.6, 0.26, 22), ta, t, faktor=1.3)
        if aJ > 0:
            l = self.jesus.lage(ta); p = self.w(l[0], l[1], 4.7); LJ = self.lupenbild(KG.lupencam(p, 325 - st, -9.0, 3.7, 1.42, 22), ta, t, faktor=0.75)
        if aW > 0:
            p = self.petrus_ort(ta); LW = self.lupenbild(KG.lupencam(p, 338 - st - 12 * ramp(ta, 967.3, 971.0), 9.0, 5.6, 0.75, 26), ta, t, faktor=0.7, fuell=(0.22, 0.26, 0.38))
        arr = self.bild_haupt(cam, ta, t)
        o = Overlay(cam); kopf = lambda h=1.75: self.petrus_ort(ta, h)
        KG.schild(o, kopf(1.95), "PETER", pulse(ta, 923.9, 928.6, 0.4, 0.5), dx=80, dy=-90, size=30, fill=KG.BLAU_T)
        # der Zaehler: drei Mal
        n = 3 if ta >= T_N3 else (2 if ta >= T_N2 else (1 if ta >= T_N1 else 0)); az_ = ramp(ta, T_N1 - 0.1, T_N1 + 0.3) * (1 - ramp(ta, 961.0, 962.0))
        if az_ > 0:
            x0, y0 = 70, 916; o.plate((x0, y0, x0 + 300, y0 + 108), 0.85 * az_); o.text((x0 + 26, y0 + 12), "DENIALS", "Inter-Bold.otf", 22, TEXT_DIM, az_, "l", 2.5, shadow=False)
            for i in range(3):
                an = [T_N1, T_N2, T_N3][i]; f = ramp(ta, an, an + 0.35); cx = x0 + 52 + i * 62; cy = y0 + 70
                o.dot((cx, cy), 17, (30, 40, 58), az_, outline=(90, 110, 140))
                if f > 0: o.dot((cx, cy), 17 * (0.6 + 0.4 * f), KG.BLAU_T, az_ * f)
            o.text((x0 + 232, y0 + 50), "%d / 3" % n, "Inter-Bold.otf", 30, AMBER, az_, "m", 1.0, shadow=False)
        KG.quelle(o, "MARK 14:66–72 · JOHN 18:26", pulse(ta, 931.0, 960.6, 0.5, 0.4))
        KG.quelle(o, "LUKE 22:61", pulse(ta, 961.2, 964.8, 0.3, 0.4))
        if LH is not None:
            hp = self.Rk.P(*self.hahn_p[:2]); KG.lupe(o, LH, (1560, 330), 150, anker=cam.px((float(hp[0]), float(hp[1]), self.hahn_p[2] + 0.3)), ein=aH)
        if LJ is not None:
            l = self.jesus.lage(ta); KG.lupe(o, LJ, (420, 360), 170, anker=cam.px(self.w(l[0], l[1], 4.7 + 1.6)), ein=aJ, col=KG.BLAU_T)
            qa = cam.px(self.w(l[0], l[1], 4.7 + 1.62)); qb = cam.px(kopf(1.62)); ab = pulse(ta, 962.3, 964.3, 0.5, 0.4) * 0.55            # der Blick
            if qa and qb: KG.strich(o, [(mix(qa[0], qb[0], u), mix(qa[1], qb[1], u)) for u in np.linspace(0.04, 0.95, 24)], ramp(ta, 962.3, 963.1), KG.BLAU_T, 2.0, ab, luecke=0.5)
        if LW is not None: KG.lupe(o, LW, (1400, 580), 210, anker=cam.px(kopf(0.8)), ein=aW, col=KG.BLAU_T)
        KG.uhr(o, 5, 1.0, zusatz="1 A.M." if ta < 938.0 else ("NIGHT" if ta < 958.2 else "COCKCROW"))
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k11 endet auf K_11_12, k13 beginnt auf K_12_13


if __name__ == "__main__": run(Szene())
