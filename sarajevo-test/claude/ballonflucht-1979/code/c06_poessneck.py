"""Poessneck und die zwei Familien (7:26-8:50 der Aufnahme).
Teil 1: beginnt OHNE Aufblende auf der hohen Deutschlandkarte mit gluehender Grenzlinie (Anschluss an das Schlussbild von c05,
        Rueckmeldung 6 Punkt 39), von dort ins Umland von Poessneck (Nachbarstaedte, Strassen, Grenze durchgehend), Blick nach Sueden.
        "as far out of reach as the moon": die Karte blendet weich in ein ruhiges Bild von Erde (gluehender Grenzpunkt) und Mond
        und weich zurueck auf die Stadt – ohne Zahlen, ohne Riss (Rueckmeldung 7: Vergleich, keine Rechnung; nichts Hastiges).
Teil 2: zurueck in die Stadt, zwei Haeuser von oben beleuchtet (willkuerlich gewaehlt), auf eines zu; das Haus blendet weich
        in das Zimmer ueber (gleiche Blickrichtung, die Waende loesen sich auf).
Teil 3: Wohnzimmer – die vier Erwachsenen am Tisch, die Kinder im Raum; dort werden alle vorgestellt (aufleuchten, Name am Kopf).
        Kein nacherzaehlender Text: die zwei Maenner stecken die Koepfe zusammen; bei "we want out" fast still (einer hebt leicht die
        Unterarme, einer nickt einmal); Zeitstrahl der Mauer mit 7 March 1978.
Teil 4: von aussen – das Haus unter Nachbarn ("if a neighbor overhears"): Nachbarhaeuser faerben sich rot, das Licht geht aus."""
import math, sys, os, json
import moderngl
import numpy as np
import mapbox_earcut as earcut
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
from prep import proj
from umland import Umland
import innen as I, orte
import zeit as Z
from PIL import Image, ImageDraw
import a_heim
from a_heim import Heim, label, blende, AM, ADULTS, KIDS, sitzend

A0, A1 = 445.9, 529.6
CUT = 476.6                                    # Mitte der Ueberblendung Haus -> Wohnzimmer
OUT = 525.9                                    # Mitte der Ueberblendung Wohnzimmer -> draussen
XF = 0.45                                      # halbe Dauer der Ueberblendungen
KCUT, KXF = 456.7, 0.5                         # Karte: weiche Ueberblendung Stadt -> Blick nach Sueden (Mitte, halbe Dauer)
ZCUTS, ZXF = (487.3, 492.9, 496.5), 0.45       # Wohnzimmer: weiche Ueberblendungen zwischen den vier Einstellungen (Mitte, halbe Dauer)
PN = orte.PN
NEAR = (-3600.0, 4800.0, 19900.0, 27100.0)     # feines Gelaende (25 m)
HANG = {"s": 0.35, "w": -0.6}                  # Drehung der zwei Haeuser
# Erde und Mond ("…as far out of reach as the moon", Sprecher 470,83–473,12). Rueckmeldung 7: kein Riss mehr (zu hastig) und keine
# Kilometerzahlen (der Satz ist ein Vergleich, keine Rechnung) – die Karte blendet weich in das Bild von Erde und Mond und weich zurueck.
M_EIN0, M_EIN1, M_AUS0, M_AUS1 = 470.75, 471.65, 473.10, 474.00     # Ueberblendung hinein (Beginn, Ende) / heraus (Beginn, Ende)
RE, RM = 6371.0, 1737.0                         # Erde, Mond (km) – Groessen massstaeblich
GRENZE_LL = (11.59, 50.40)                      # der Grenzpunkt suedlich von Poessneck (Laenge, Breite)
MOND_AB = 21000.0                               # Abstand Erde–Mond im Bild (km) – NICHT massstaeblich (waere 384.400)

# Wohnzimmer: Haltungen am Tisch (Beginn, Name, Dauer des weichen Wechsels) und die wenigen einzelnen Gesten
PLAN = [(0.0, "alltag", 0.0), (500.4, "leise", 2.0), (508.0, "rede", 2.2), (520.2, "alltag", 2.6)]
GEST = {("rede", "guenter"): lambda ta: a_heim.glocke(ta, 509.3, 512.5, 0.7), ("rede", "peter"): lambda ta: a_heim.glocke(ta, 514.5, 516.9, 0.1),
        ("rede", "petra"): lambda ta: 0.7 * a_heim.glocke(ta, 517.6, 519.6, 0.0)}

# ------------------------------------------------------------------------------------------------ Mikrobewegungen (Punkt 27)
def plus(kw, d):
    """Haltung kw um kleine Abweichungen d (lean, nod, turn) ergaenzen."""
    k = dict(kw)
    for n, v in d.items(): k[n] = k.get(n, 0.0) + v
    return k

class Leben:
    """Ganz dezente Mikrobewegungen fuer sitzende/stehende Figuren (Atmen = leichtes Wiegen des Rumpfs, Nicken, Kopfdrehen).
    Jede Figur hat ihr eigenes Netz; je Bild wird nur ihr Eckenpuffer neu geschrieben (innen.cast kostet ~13 ms, die Zahl der
    Ecken bleibt gleich) – kein neues Netz, kein Vorrat an Phasen. Haende mit reach= bleiben an ihrem Ort (Tisch, Schoss).
        L = Leben(R); L.add(netz, lambda d: Geo der Figur mit plus(kw, d)); je Bild VOR Licht/Schatten: L.update(ta, [netze])
    Perioden und Phasen sind je Figur verschieden (nichts schwingt im Gleichtakt). Rueckmeldung 7 ("Gesten zu wild", gilt ueberall):
    Ausschlaege gegenueber frueher etwa halbiert (Kopfdrehen hoechstens ~2,5 Grad, Nicken ~1,2 Grad), langsame Perioden 8–14 s.
    regie: None oder funktion(key, x, y, a, ta) -> Haltung; damit fuehrt eine Szene die Erwachsenen am Tisch weich von einer
    Haltung in die naechste (a_heim.verlauf) – siehe heim_leben()."""
    def __init__(self, R): self.R = R; self.it = {}; self.ta = 0.0; self.regie = None

    def add(self, mesh, bau, stark=1.0):
        self.it[id(mesh[0])] = (mesh, bau, stark, len(self.it)); return mesh

    def update(self, ta, meshes, ruhe=1.0):
        w = 2 * math.pi; self.ta = ta
        for m in meshes:
            it = self.it.get(id(m[0]))
            if it is None: continue
            mesh, bau, k, i = it; ph = i * 2.399; k *= ruhe; T = 4.3 + 0.37 * (i % 5); T2 = 8.3 + 0.9 * ((3 * i) % 5); T3 = 10.1 + 1.1 * ((2 * i) % 5)
            d = dict(lean=k * 0.008 * math.sin(w * ta / T + ph),
                     nod=k * (0.016 * math.sin(w * ta / T2 + 1.7 * ph) + 0.006 * math.sin(w * ta / T + ph + 0.6)),
                     turn=k * (0.034 * math.sin(w * ta / T3 + 2.3 * ph) + 0.010 * math.sin(w * ta / (T + 1.9) + ph)))
            data = bau(d).data(); vbo = self.R._vbo.get(id(mesh[0]))
            if vbo is not None and data.nbytes == vbo.size: vbo.write(data.tobytes())

def heim_leben(R, hm, poses):
    """Leben fuer die Figuren aus a_heim.Heim (gleiche Haltungen wie dort). Ist L.regie gesetzt, bestimmt sie die Haltung der
    Erwachsenen (weiche Wechsel, einzelne kleine Gesten); sonst gilt die feste Haltung des Netzes."""
    L = Leben(R)
    for ps in poses:
        for key in ADULTS:
            if (ps, key) not in hm.fig: continue
            x, y, a = hm.platz[key]; kw = dict(sit=True, **a_heim.pose(ps, key, x, y, a))
            def bau(d, key=key, x=x, y=y, a=a, kw=kw):
                k = dict(sit=True, **L.regie(key, x, y, a, L.ta)) if L.regie else kw
                return sitzend(key, x, y, a, **plus(k, d))[0]
            L.add(hm.fig[(ps, key)], bau, 0.8)
    for key, (x, y, a, z, kw) in hm.kinder.items():
        L.add(hm.fig[key], lambda d, key=key, x=x, y=y, a=a, z=z, kw=kw: sitzend(key, x, y, a, z=z, **plus(kw, d))[0], dict(frank=0.9, baby=1.3, andreas=1.0, sohn=1.1)[key])
    return L

# ------------------------------------------------------------------------------------------------ Erde und Mond (Punkt 19)
def kugel(n_lon, n_lat, farbe, r=1.0, emi=0.0):
    """Kugel in geografischen Koordinaten (x = Laenge 0 am Aequator, z = Nordpol); farbe = (n_lat + 1, n_lon + 1, 3) je ECKE
    (Zeile 0 = Nordpol) – die Farben laufen weich ueber die Flaechen (keine Kloetzchen an den Kuesten)."""
    lam = np.radians(np.linspace(-180, 180, n_lon + 1)); phi = np.radians(np.linspace(90, -90, n_lat + 1))
    P = np.stack([np.cos(phi)[:, None] * np.cos(lam)[None], np.cos(phi)[:, None] * np.sin(lam)[None], np.repeat(np.sin(phi)[:, None], n_lon + 1, 1)], -1)
    q = lambda A: np.stack([A[:-1, :-1], A[1:, :-1], A[1:, 1:], A[:-1, 1:]], 2).reshape(-1, 4, 3)
    Q = q(P); C = q(np.asarray(farbe, np.float32)); t = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
    return Geo().tris(t(Q) * r, t(C), emi, t(Q).copy())

def erde(n_lon=480, n_lat=240):
    """Erde mit Landflaechen (Natural Earth 1:110 Mio., gemeinfrei; data/erde-land.json), gedeckt wie die Karte."""
    k = 4; im = Image.new("L", (n_lon * k, n_lat * k), 0); d = ImageDraw.Draw(im); px = lambda ring: [((lo + 180.0) * n_lon * k / 360.0, (90.0 - la) * n_lat * k / 180.0) for lo, la in ring]
    for poly in json.load(open(os.path.join(ROOT, "data", "erde-land.json"))):
        d.polygon(px(poly[0]), fill=255)
        for loch in poly[1:]: d.polygon(px(loch), fill=0)
    a = np.asarray(im.resize((n_lon + 1, n_lat + 1), Image.LANCZOS), np.float32) / 255.0; a[:, -1] = a[:, 0]
    a = np.clip((a - 0.25) / 0.5, 0, 1)[..., None]                                          # Kueste: schmaler, weicher Uebergang
    lat = np.abs(np.linspace(90, -90, n_lat + 1))[:, None, None]; eis = np.clip((lat - 66.0) / 8.0, 0, 1)
    land = np.array((0.20, 0.27, 0.22)) * (1 - eis) + np.array((0.62, 0.66, 0.72)) * eis; meer = np.array((0.035, 0.085, 0.21))
    return kugel(n_lon, n_lat, meer * (1 - a) + land * a, RE, 0.10)

def mondkugel(n_lon=96, n_lat=48):
    """Mond: helles Grau mit ein paar weichen dunkleren Flecken (Sinnbild, keine Karte)."""
    lam = np.radians(np.linspace(-180, 180, n_lon + 1))[None]; phi = np.radians(np.linspace(90, -90, n_lat + 1))[:, None]
    N = np.stack([np.cos(phi) * np.cos(lam), np.cos(phi) * np.sin(lam), np.sin(phi) * np.ones_like(lam)], -1); C = np.full((n_lat + 1, n_lon + 1, 3), 0.66, np.float32) * np.array((1.0, 0.99, 0.95), np.float32)
    rng = np.random.default_rng(4)
    for _ in range(9):
        v = rng.normal(0, 1, 3); v /= np.linalg.norm(v); r = rng.uniform(0.14, 0.36); C *= (1 - 0.20 * np.clip((r - np.arccos(np.clip(N @ v, -1, 1))) / 0.16, 0, 1))[..., None]
    return kugel(n_lon, n_lat, C, RM, 0.06)

def houses(w, rings, hgt=7.5, roof=(0.30, 0.25, 0.25), wall=(0.36, 0.36, 0.40)):
    """Wie welt.houses, aber fuer eine Auswahl von Grundrissen (projizierte Ringe)."""
    g = Geo()
    for x, y in rings:
        z = float(w.height(x.mean(), y.mean())[0]); v = np.stack([x, y], 1).astype(np.float64)
        try: tri = earcut.triangulate_float64(v, np.array([len(v)], np.uint32))
        except Exception: continue
        if len(tri) < 3: continue
        g.tris(np.concatenate([v[tri], np.full((len(tri), 1), z + hgt)], 1).reshape(-1, 3, 3), roof)
        a = np.concatenate([v, np.full((len(v), 1), z - 2.0)], 1); b = a.copy(); b[:, 2] = z + hgt
        g.quads(np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1), wall)
    return g

class Poessneck:
    name, out, DUR = "c06-poessneck", "probe-poessneck.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt("poessneck"); px, py = PN[0], PN[1]; self.hp = float(w.height(px, py)[0])
        # feines Gelaende: Wald nur dort, wo OSM-Daten vorliegen, zum Rand der Daten weich ausgeblendet (kein Viereck)
        x0, x1, y0, y1 = NEAR
        a = w.terrain(x0, x1, y0, y1, 25.0, forest=True).data(); b = w.terrain(x0, x1, y0, y1, 25.0, forest=False).data()
        ax0, ay0, ax1, ay1 = w.AREAS["poessneck"]; X, Y = a[:, 0], a[:, 1]; s = lambda u: np.clip(u / 900.0, 0, 1) ** 2 * (3 - 2 * np.clip(u / 900.0, 0, 1))
        k = (s(X - ax0) * s(ax1 - X) * s(Y - ay0) * s(ay1 - Y))[:, None]; a[:, 6:9] = b[:, 6:9] * (1 - k) + a[:, 6:9] * k
        self.t_near = R.mesh(a)
        self.U = U = Umland(R, w, hole=(x0 + 30, x1 - 30, y0 + 30, y1 - 30))        # Strassen (auch die der Stadt) kommen aus umland
        # Haeuser (OSM heute): Rest / grosse Hallen ("a few factories") / Nachbarn des ersten Hauses; die zwei Grundrisse an den Hauspunkten entfallen
        rest, fab, nb = [], [], []; self.H = {}
        for k_, P in (("s", orte.HAUS_S), ("w", orte.HAUS_W)): self.H[k_] = (P[0], P[1], float(w.height(P[0], P[1])[0]))
        for ring in w.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]]); cx, cy = x.mean(), y.mean()
            ar = 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y)))
            ds = math.hypot(cx - orte.HAUS_S[0], cy - orte.HAUS_S[1]); dw = math.hypot(cx - orte.HAUS_W[0], cy - orte.HAUS_W[1])
            if ds < 13.0 or dw < 12.0: continue
            (fab if ar > 2500 else nb if ds < 95.0 else rest).append((x, y, ds))
        self.houses, self.fab = R.mesh(houses(w, [h[:2] for h in rest])), R.mesh(houses(w, [h[:2] for h in fab], 11.0))
        nb.sort(key=lambda h: h[2]); self.nb = [R.mesh(houses(w, [h[:2]])) for h in nb]                  # Nachbarn einzeln: faerben sich nacheinander
        self.fab_pt = max(((x.mean(), y.mean()) for x, y, _ in fab), key=lambda p: -math.hypot(p[0] - px, p[1] - py)); print("Hallen:", len(fab), "Nachbarn:", len(nb), flush=True)
        self.home = {}
        for det in (False, True):                                                 # fern ohne Sprossen/Sockel (flimmert sonst), nah mit allem
            g = Geo()
            for k_ in "sw":
                x, y, z = self.H[k_]; I.put(g, I.house(lit=((0, 0), (2, 0), (1, 1)), detail=det), x, y, z - 0.3, HANG[k_], 1.25)
            self.home[det] = R.mesh(g)
        g = Geo()                                                                 # Lichtkegel von oben
        for k_ in "sw":
            x, y, z = self.H[k_]; g.revolve([(46.0, 0.0), (5.0, 330.0)], 24, (1.0, 0.80, 0.45), 1.0, center=(x, y, z + 1.0))
        self.cones = R.mesh(g)
        # Luftlinie Poessneck -> Grenze genau nach Sueden
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.dist_km = float(py - self.bp[1]) / 1000.0; print("Poessneck -> Grenze (Sueden): %.1f km" % self.dist_km, flush=True)
        ys = np.linspace(py - 500, self.bp[1], 160); xs = np.full(160, px)
        self.way = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.heim = Heim(R, poses=("alltag", "leise", "rede")); self.leben = heim_leben(R, self.heim, ("alltag", "leise", "rede"))
        # Erde und Mond fuer den Riss nach draussen (eigener Durchgang, Einheit km)
        self.erde = R.mesh(erde()); self.mondm = R.mesh(mondkugel()); lo, la = math.radians(GRENZE_LL[0]), math.radians(GRENZE_LL[1])
        self.gp = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)]) * RE
        self.gdot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1.0, 0.10, 0.06), 1.0, 16, 10))

    # ------------------------------------------------------------------------------------------------ Kameras
    def _haus(self, d, el=22.0, dz=3.0):
        """Kamera auf das erste Haus aus derselben Richtung wie die Zimmerkamera (Zimmer und Haus sind um HANG['s'] gedreht)."""
        sx, sy, sz = self.H["s"]; return (sx, sy, sz + dz, d, -38.0 + math.degrees(HANG["s"]) * 0.0 + 360.0, el)

    def cam_karte(self, ta, teil=None):
        """Kartenkamera. teil 0 = Anflug auf die Stadt, teil 1 = Blick nach Sueden zur Grenze; dazwischen wird bei KCUT weich
        ueberblendet ("now look south") statt in 3,4 s um 134 Grad herumzuschwenken (Rueckmeldung 7: nichts Hastiges)."""
        px, py, hp = PN[0], PN[1], self.hp; sx, sy, sz = self.H["s"]; mx, my = (sx + self.H["w"][0]) / 2, (sy + self.H["w"][1]) / 2
        if ta >= (CUT + OUT) / 2:
            K = [(OUT - XF, self._haus(24.0)), (527.4, (sx, sy, sz + 4, 100, 330, 30)), (A1, (sx, sy, sz + 4, 135, 338, 34))]
        elif (ta < KCUT if teil is None else teil == 0):
            K = [(A0, (self.bp[0], self.bp[1], 0, 45e3, 0, 88)), (A0 + 1.7, (-40e3, 60e3, 0, 1000e3, 0, 86)),                    # Anschluss an c05: weiter steigen, von der Grenze bis ueber Deutschland
                 (451.5, (px, py, hp, 9000, 12, 40)), (458.0, (px, py, hp, 4300, 46, 30))]                                         # "let's zoom in … to a small town called Poessneck"
        else:
            K = [(455.4, (px, py - 5400, hp, 24000, 177, 26.5)), (460.0, (px, py - 6000, hp, 26000, 178, 26)), (467.4, (px, py - 15000, hp, 46000, 184, 34)),
                 (M_EIN1 + 0.1, (px, py - 15600, hp, 47200, 185.2, 35.2)),                                                         # ruhig weiter, waehrend Erde und Mond einblenden
                 (M_EIN1 + 0.1, (mx, my, hp, 2620, 339.5, 52.5)),                                                                  # Wechsel des Kartenbilds im Verborgenen (Erde/Mond decken voll)
                 (473.5, (mx, my, hp, 2560, 338.5, 52)), (CUT - XF, self._haus(34.0)), (CUT + XF, self._haus(24.0))]               # EINE weiche Fahrt auf das Haus (frueher zwei Stuecke mit Halt dazwischen); am Haus angekommen, bevor das Zimmer einblendet
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cam_zimmer(self, ta, seg=None):
        """Vier ruhige Einstellungen im Zimmer; dazwischen weiche Ueberblendungen (ZCUTS) statt der frueheren schnellen Schwenks um
        den Tisch (bis 56 Grad/s – Rueckmeldung 7: nichts Hastiges, niemandem soll schlecht werden). Alle Kameras stehen suedlich
        des Tisches: Peter bleibt links, Guenter rechts (kein Achsensprung)."""
        seg = sum(ta >= c for c in ZCUTS) if seg is None else seg
        K = ([(CUT - XF, (2.8, 2.2, 1.2, 12.0, -38, 22)), (478.6, (3.4, 1.9, 1.05, 6.4, -44, 16)), (482.4, (3.5, 1.95, 1.05, 5.6, -50, 14)), (484.6, (3.5, 1.95, 1.05, 5.5, -50, 14)),
              (487.8, (2.8, 1.8, 0.95, 6.7, -46, 17))],                                                            # 0: Peter, Doris, dann zurueck auf Frank und Andreas
             [(486.8, (4.4, 1.9, 1.05, 5.5, 35, 14)), (493.4, (4.4, 2.0, 1.05, 4.9, 26, 13))],                    # 1: Guenter und Petra
             [(492.4, (1.7, 1.4, 0.7, 5.5, -43, 22)), (497.0, (1.4, 1.4, 0.75, 4.6, -52, 19))],                   # 2: ihre zwei Soehne
             [(496.0, (4.05, 1.75, 1.05, 5.3, 3, 10)), (500.6, (4.05, 1.75, 1.05, 4.7, -6, 9)), (507.4, (4.05, 1.7, 1.08, 3.5, -4, 7)),       # 3: die zwei Maenner, dann alle acht
              (510.0, (4.0, 1.9, 1.12, 4.7, -20, 15)), (513.0, (4.0, 1.9, 1.12, 4.3, -30, 14)), (517.4, (3.4, 2.0, 1.0, 7.0, -46, 21)), (520.4, (2.9, 2.0, 1.0, 8.6, -42, 23)),
              (523.6, (3.1, 2.1, 1.0, 8.2, -37, 23)), (OUT + XF, (2.8, 2.2, 1.2, 12.0, -38, 22))])[seg]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cam(self, ta):
        return self.cam_zimmer(ta) if CUT <= ta < OUT else self.cam_karte(ta)

    # ------------------------------------------------------------------------------------------------ Erde – Mond
    def raum_a(self, ta):
        """Anteil des Erdbilds an der Ueberblendung (0 = Karte, 1 = Erde)."""
        return ramp(ta, M_EIN0, M_EIN1) * (1 - ramp(ta, M_AUS0, M_AUS1))

    def raum(self, ta):
        """'…as far out of reach as the moon': Erde (mit dem winzigen gluehenden Grenzpunkt) und Mond stehen ruhig im Bild, die Kamera
        zieht nur ganz langsam zurueck. Kein Text, keine Zahlen – ein Vergleich, keine Rechnung. Groessen von Erde und Mond
        massstaeblich, ihr Abstand nicht (Fusszeile)."""
        R = self.R
        lo, la = math.radians(GRENZE_LL[0]), math.radians(36.0); n = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
        az, el = 270.0 - GRENZE_LL[0], 36.0; c0 = Cam((0, 0, 0), 1.0, az, el); s_, u_ = c0.V[0, :3], c0.V[1, :3]                 # Bildachsen rechts / oben
        D = 34000.0 * (0.90 + 0.10 * ease((ta - M_EIN0) / (M_AUS1 - M_EIN0)))                                                    # ganz langsames Zurueckziehen (10 % in 3 s)
        mitte = s_ * (MOND_AB * 0.47) + u_ * 900.0; mond = s_ * MOND_AB + u_ * 2600.0
        cam = Cam(mitte, D, az, el); o = Overlay(cam)
        R.env.update(sunDir=tuple(n * 0.55 - s_ * 0.62 + u_ * 0.56), sunCol=(1.05, 1.0, 0.92), skyCol=(0.10, 0.13, 0.20), gndCol=(0.05, 0.07, 0.12), stars=0.0, fogCol=(0.012, 0.018, 0.036), zenith=(0.012, 0.018, 0.036))
        R.shadow(None); R.hide = 0.0; R.lights = []
        R.begin(cam, fog=0.0, sky=1.0)
        R.draw(self.erde, glow=(0.012, 0.030, 0.070)); R.draw(self.mondm, I.tr(*mond), glow=(0.02, 0.02, 0.02))
        rp = cam.dist * 0.0034                                                                                                   # der Grenzpunkt: winzig, glueht ruhig
        R.draw(self.gdot, I.tr(*(self.gp * 1.004)) @ I.sc(rp, rp, rp), lit=0, emis=3.4)
        o.note("Earth and Moon: sizes to scale, distance not to scale · land outlines: Natural Earth", pulse(ta, M_EIN0 + 0.3, M_AUS1 - 0.3, 0.5, 0.5))
        return R.end(o.im if o.used else None, bloom=1.25, thr=0.8, vig=0.45)

    # ------------------------------------------------------------------------------------------------ Karte / Stadt
    def karte(self, ta, cam, fade=1.0, aussen=False):
        R, U = self.R, self.U; o = Overlay(cam); d = cam.dist; ld = math.log10(max(d, 1.0)); far = ramp(ld, 4.85, 5.45)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        R.shadow(None); R.hide = 0.0
        hl = max(pulse(ta, 473.7, CUT + 1, 0.6, 0.4), 1.0 if aussen else 0.0)                 # die zwei Haeuser
        aus = ramp(ta, 528.5, 529.1) if aussen else 0.0                                       # "it's over": das Licht geht aus
        R.lights = [((self.H[k][0], self.H[k][1], self.H[k][2] + 26.0), 90.0, tuple(c * 2.2 * hl * (1 - 0.85 * aus) for c in orte.WARM)) for k in "sw"] if hl > 0 else []
        R.begin(cam, sky=1.0 - far)
        U.ground(); R.draw(self.t_near)
        na = 1 - ramp(ld, 4.25, 4.6)                                                         # Stadtmodell nur in der Nahsicht
        if na > 0:
            tw = pulse(ta, 449.0, 458.0, 1.0, 1.5) if not aussen else 0.0
            gl = tuple((0.10 + 0.30 * tw) * c for c in (1.0, 0.78, 0.46)); kalt = tuple(c * 0.05 for c in (1.0, 0.78, 0.46))
            R.draw(self.houses, alpha=na, glow=gl if not aussen else kalt)
            fg = pulse(ta, 452.5, 455.0, 0.4, 1.0) if not aussen else 0.0
            R.draw(self.fab, alpha=na, glow=tuple(max(g_, 0.75 * fg * c) for g_, c in zip(gl, AM)) if not aussen else (0, 0, 0))
            for i, m in enumerate(self.nb):                                                   # Nachbarn: nacheinander rot, die naechsten zuerst (ruhig, kein Pulsieren)
                rd = ramp(ta, 526.3 + 1.5 * i / len(self.nb), 527.1 + 1.5 * i / len(self.nb)) if aussen else 0.0
                R.draw(m, alpha=na, glow=tuple(mix(a_, b_, rd) for a_, b_ in zip(gl if not aussen else kalt, (0.46, 0.09, 0.06))))
        U.draw(cam, ta=ta, border=1.0, lights=0)                                               # die Grenze glueht von Anfang an (Anschluss an c05)
        if na > 0 and (hl > 0 or aussen):
            R.draw(self.home[d < (45.0 if aussen else 75.0)], glow=tuple(c * (0.25 + 0.35 * hl) * (1 - 0.8 * aus) for c in AM), emis=1.0 - 0.9 * aus)
            if not aussen: R.draw(self.cones, lit=0, alpha=0.13 * hl * ramp(d, 700, 1800), depth_write=False)
        wy = ramp(ta, 459.6, 462.4) * (1 - ramp(ta, 470.0, 471.0))
        if wy > 0 and not aussen: R.line(self.way, AMBER, 3.6, 1 - ramp(ta, 470.0, 471.0), 2.0, to=ramp(ta, 459.6, 462.4), dash=700.0, depth=False)
        if aussen:
            o.note("Houses chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors) · red glow is symbolic", pulse(ta, OUT + 0.4, A1 - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # Schrift: nur Benennungen (Ort, Zahl)
        o.text((96, 92), "EAST GERMANY", "InterDisplay-Bold.otf", 56, TEXT, pulse(ta, A0 + 0.3, 448.4), "l", 1.0)
        o.text((96, 162), "THE SOUTH", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, A0 + 0.3, 448.4), "l", 3.0)
        la = ramp(ld, 4.9, 5.2) * pulse(ta, A0 + 0.3, 449.4, 0.5, 0.5)
        if la > 0: U.labels(o, cam, a=la, skip=("Pößneck",))
        o.tag((PN[0], PN[1], self.hp + 40), "PÖSSNECK", pulse(ta, 448.8, 471.2), 130, -110, 34, sub="20,000 people" if ta > 451.2 else None)
        if 452.0 < ta < 456.4: o.tag((self.fab_pt[0], self.fab_pt[1], self.hp + 20), "FACTORIES", pulse(ta, 452.6, 456.0), -120, 90, 20, AMBER)
        o.tag(tuple(self.bp), "THE BORDER", pulse(ta, 457.6, 471.0), -170, 70, 32, RED)
        mid = cam.px((PN[0], (PN[1] + self.bp[1]) / 2, 500)); a = pulse(ta, 460.0, 468.6)
        if mid:
            o.text((mid[0] + 26, mid[1] - 30), "ABOUT 35 KM", "InterDisplay-Bold.otf", 40, AMBER, a, "l", 1.0)
            o.text((mid[0] + 28, mid[1] + 22), "20 MILES", "Inter-SemiBold.otf", 20, TEXT, a * ramp(ta, 462.2, 462.9), "l", 2.5)
        q = cam.px((self.bp[0] + 6000, self.bp[1] - 22000, 550))
        if q:
            o.text((q[0], q[1]), "BAVARIA", "Inter-Bold.otf", 32, (150, 195, 255), pulse(ta, 465.0, 471.0), "m", 5.0)
            o.text((q[0], q[1] + 44), "WEST GERMANY", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, 467.6, 471.0), "m", 4.0)
        nt = "Terrain: Mapzen terrain tiles · roads, forest: © OpenStreetMap contributors / Natural Earth (today's map) · straight-line distance to the border about %d km" % round(self.dist_km)
        if ta < 468.2: o.note(nt, pulse(ta, 449.5, 468.2))
        elif ta > 473.4: o.note("The two houses are chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors)", pulse(ta, 473.6, CUT + XF))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    # ------------------------------------------------------------------------------------------------ Wohnzimmer
    def zimmer(self, ta, cam, fade=1.0):
        R, hm = self.R, self.heim; o = Overlay(cam)
        cold = ramp(ta, 520.1, 522.6)                                                         # "from that evening on they're criminals": das Licht wird kuehl
        # Haltungen der vier am Tisch: weiche Wechsel (kein Sprung), bei "we want out" fast still – Guenter hebt einmal leicht die
        # Unterarme ("we want out", 508,2–511,7), Peter nickt einmal langsam ("…and they decide: we're going", 514,6–516,9), Petra nickt
        # kaum merklich bei "all eight of us" (Rueckmeldung 7: Gesten dezent, nie im Gleichtakt)
        self.leben.regie = lambda key, x, y, a, t_: a_heim.verlauf(PLAN, key, x, y, a, t_, GEST)
        self.leben.update(ta, [hm._mesh("alltag", k) for k in ADULTS] + [hm.fig[k] for k in KIDS])
        hm.begin(cam, "alltag", cold=cold)
        G = lambda a, b, k=0.42: pulse(ta, a, b, 0.35, 0.9) * k
        men = max(G(496.3, 500.6), G(500.6, 507.9, 0.26)); four = G(513.0, 517.0, 0.30); all8 = G(517.0, 520.0, 0.40)
        kind = G(523.7, OUT, 0.42)                                                            # "if a child says something at school"
        gl = dict(peter=G(476.9, 482.1), doris=G(482.2, 485.2), frank=G(485.2, 487.0, 0.5), andreas=G(485.8, 487.2, 0.5), guenter=G(487.2, 490.6), petra=G(490.8, 492.6),
                  sohn=G(492.8, 496.2, 0.5), baby=max(G(492.8, 494.2, 0.3), G(494.2, 496.3, 0.55)))
        for k in gl: gl[k] = max(gl[k], all8, men if k in ("peter", "guenter") else 0.0, four if k in ("peter", "doris", "guenter", "petra") else 0.0, kind if k in ("frank", "andreas") else 0.0)
        hm.draw(gl)
        # Namen am Kopf, im Takt des Sprechers – sonst kein Text
        P = lambda a, b: pulse(ta, a, b, 0.35, 0.5); r = lambda a: ramp(ta, a, a + 0.4)
        label(o, cam, hm.head("peter"), [("PETER STRELZYK", 26, TEXT, 1), ("mid-30s", 18, TEXT_DIM, r(477.2)), ("electrician", 18, TEXT_DIM, r(478.6)), ("former air force aircraft mechanic", 18, TEXT_DIM, r(479.6))], P(477.0, 484.9))
        label(o, cam, hm.head("doris"), [("DORIS", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(482.4, 485.6), dy=30, dx=120)
        label(o, cam, hm.head("frank"), [("FRANK", 22, TEXT, 1)], P(485.3, 487.2))
        label(o, cam, hm.head("andreas"), [("ANDREAS", 22, TEXT, 1)], P(485.9, 487.2), dy=60, dx=-95)
        label(o, cam, hm.head("guenter"), [("GÜNTER WETZEL", 26, TEXT, 1), ("early 20s", 18, TEXT_DIM, r(488.0)), ("bricklayer", 18, TEXT_DIM, r(489.5))], P(487.4, 493.0))
        label(o, cam, hm.head("petra"), [("PETRA", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(490.9, 493.0), dy=110, dx=150)
        label(o, cam, hm.head("peter", "leise"), [("PETER", 22, TEXT, 1)], P(497.0, 500.2)); label(o, cam, hm.head("guenter", "leise"), [("GÜNTER", 22, TEXT, 1)], P(497.0, 500.2))
        # Zeitstrahl der Mauer (wie c05): wann sie gebaut wurde, wann sie aufgeht (das weiss der Zuschauer seit c05) – und wo dazwischen dieser Abend liegt
        Z.zeitstrahl(o, ta, 510.2, 519.9, [Z.M("mauer", 510.5), Z.M("mauerfall", 510.9, TEXT_DIM)], jetzt=(Z.D["idee"], Z.TXT["idee"]), jetzt_sub="THE DECISION: WE'RE GOING", von=1958.0, bis=1993.0)
        o.picture("a-schule", ta, 523.8, OUT - 0.2, "r", 560, 230)
        o.note("Staged scene: interior and figures are generic models – not the real rooms or people; seating, clothing and who sat where are assumed", pulse(ta, CUT + 0.5, 509.8) + pulse(ta, 520.4, OUT - 0.3))
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        return self.bild(t)

    def bild(self, t):
        ta = t + A0; fade = 1 - ramp(ta, A1 - 0.5, A1)                                        # kein Aufblenden: schliesst an das Schlussbild von c05 an
        s = self.raum_a(ta)
        if s >= 0.999: return self.raum(ta)
        if s > 0.001: return blende(self.karte(ta, self.cam_karte(ta)), self.raum(ta), s)
        if abs(ta - KCUT) < KXF: return blende(self.karte(ta, self.cam_karte(ta, 0)), self.karte(ta, self.cam_karte(ta, 1)), ease(ramp(ta, KCUT - KXF, KCUT + KXF)))
        if ta <= CUT - XF: return self.karte(ta, self.cam_karte(ta), fade)
        if ta < CUT + XF: return blende(self.karte(ta, self.cam_karte(ta)), self.zimmer(ta, self.cam_zimmer(ta)), ease(ramp(ta, CUT - XF, CUT + XF)))
        if ta <= OUT - XF:
            for i, c in enumerate(ZCUTS):
                if abs(ta - c) < ZXF: return blende(self.zimmer(ta, self.cam_zimmer(ta, i), fade), self.zimmer(ta, self.cam_zimmer(ta, i + 1), fade), ease(ramp(ta, c - ZXF, c + ZXF)))
            return self.zimmer(ta, self.cam_zimmer(ta), fade)
        if ta < OUT + XF: return blende(self.zimmer(ta, self.cam_zimmer(ta)), self.karte(ta, self.cam_karte(ta), aussen=True), ease(ramp(ta, OUT - XF, OUT + XF)))
        return self.karte(ta, self.cam_karte(ta), fade, aussen=True)

if __name__ == "__main__":
    run(Poessneck())
