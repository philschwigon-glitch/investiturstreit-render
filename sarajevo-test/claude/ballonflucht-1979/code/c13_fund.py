"""Der Weg zurueck und der Fund (16:33-17:45 der Aufnahme): neun Stunden fuer 5,5 km, 14 km zu Fuss zum Auto, Heimfahrt,
der Morgen in Poessneck von oben (Krankmeldung im Betrieb und in der Schule als Anruf-Boegen; Betrieb und Schule sind angenommene
Gebaeude); der Ballon bleibt im Wald liegen, 20. Juli: ein Jaeger findet ihn und meldet es, die Stasi sucht im ganzen Land;
Peter geht durch die Stadt zu Guenter; 35 km nach Sueden.
Landeplatz, Parkplatz und Wege sind nur ungefaehr eingetragen (Strassen: OSM heute); Wald, Haeuser, Zimmer und Figuren sind
allgemeine Modelle; die zwei Haeuser in Poessneck sind willkuerlich gewaehlt. Alles im Bild so gekennzeichnet."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte, umland
import zeit as Z
import welt, blase
from prep import proj
from d_gemein import osm_houses, Karte, look, tree_geo, officer, coat_man, hat, heap, cone_mesh, cone_M, blende, waldboden

A0, A1 = 993.0, 1064.6
C_DRIVE, C_MAP2, C_HEAP, C_COPS, C_KNOW, C_GO, C_DOOR, C_ROOM, C_IF, C_ROOM2, C_35 = 1004.0, 1006.0, 1012.3, 1028.0, 1031.4, 1039.5, 1043.4, 1045.4, 1049.2, 1054.0, 1057.2
CUTS = (C_DRIVE, C_MAP2, C_HEAP, C_COPS, C_KNOW, C_GO, C_DOOR, C_ROOM, C_IF, C_ROOM2, C_35)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
SU = (1.0, 0.40, 0.64)                          # Fahndung (Suchkreise): wie in c14 – gestrichelt, kuehles Rosenrot, NICHT das Rot der Grenzlinie (Regel: eine rote Grenzlinie)
NL, T_LEB = 24, 4.8                             # Mikrobewegung (Rueckmeldung 6, Punkt 27): 24 Haltungen je Atemzug
NAH_VOR = float(os.environ.get('VOR', 0.40))        # Stelle der Nahsicht auf der Heimfahrt (Anteil der Strecke)
TAFF = (0.62, 0.30, 0.22)                       # Taft (Farbe angenommen, wie in c10)
NIGHT_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
DAWN_ENV = dict(sunDir=(0.75, 0.25, 0.42), sunCol=(1.05, 0.86, 0.70), skyCol=(0.38, 0.40, 0.48), gndCol=(0.07, 0.07, 0.09), fogCol=(0.16, 0.15, 0.19), zenith=(0.04, 0.06, 0.13), stars=0.0)
DAY_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.86, 0.84, 0.76), skyCol=(0.38, 0.42, 0.47), gndCol=(0.07, 0.08, 0.08), fogCol=(0.10, 0.13, 0.17), zenith=(0.05, 0.08, 0.14), stars=0.0)
IN_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
envmix = lambda a, b, u: {k: (tuple(mix(x, y, u) for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else mix(a[k], b[k], u)) for k in a}

class Fund:
    name, out, DUR = "c13-fund", "probe-fund.mp4", A1 - A0

    def __init__(self):
        self.K = K = Karte(); self.R = R = K.R; self.U = U = K.U; rng = np.random.default_rng(51); px, py = orte.PN[0], orte.PN[1]
        # Landestelle wie in c11: der Grenzpunkt suedlich des dort gezeigten Startplatzes, 180 m davor (Angabe der Familie; kein belegter Punkt)
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0]) + 1e9 * (B[:, 1] > 0))); self.land = np.array([B[i][0], B[i][1] + 180.0])
        # Weg zu Fuss (Rueckmeldung 7: keine Strassen, keine Umwege): ueberliefert sind nur die Laengen – 5,5 km in neun Stunden aus dem
        # Sperrgebiet, dann 14 km bis zum Wagen. Gezeichnet wird EINE ruhige, leicht geschwungene Linie querfeldein nach Norden mit genau
        # diesen Laengen (Verlauf und Abstellplatz angenommen, steht im Bild). Der Abstellplatz liegt auf dem naechsten Strassenpunkt.
        def fuss(ziel=None, lang=19500.0):
            sb = np.linspace(0, 21000.0, 1400); kx = 330.0 * np.sin(sb / 2500.0 + 0.5) * np.clip(sb / 1500.0, 0, 1) + 130.0 * np.sin(sb / 870.0 + 2.0) * np.clip(sb / 800.0, 0, 1)
            P = np.stack([self.land[0] + 0.018 * sb + kx, self.land[1] + sb], 1); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
            u = np.linspace(0, lang, 520); P = np.stack([np.interp(u, d, P[:, 0]), np.interp(u, d, P[:, 1])], 1)
            if ziel is not None: P += (np.asarray(ziel[:2]) - P[-1]) * (np.clip((u - (lang - 3000.0)) / 3000.0, 0, 1) ** 2 * (3 - 2 * np.clip((u - (lang - 3000.0)) / 3000.0, 0, 1)))[:, None]
            return P, np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        P0, _ = fuss(); Rt = U.route(P0[-1], orte.HAUS_S); best = None
        for lang in np.arange(18300.0, 20300.0, 25.0):                                # Laenge so waehlen, dass der Weg nach dem Einschwenken auf den Abstellplatz 5,5 + 14 km misst
            P, d = fuss(Rt[0], lang)
            if best is None or abs(d[-1] - 19500.0) < abs(best[1][-1] - 19500.0): best = (P, d)
        P, d = best; j = int(np.searchsorted(d, 5500.0))
        self.w1, self.w2, self.dr = K.on(P[:j + 1], 25.0), K.on(P[j:], 25.0), K.on(Rt, 0.13); self.car_p = self.dr[0]; tg = tree_geo()
        self.L_w1, self.L_w2 = R.lines(self.w1), R.lines(self.w2)
        print("Fussweg %.2f + %.2f km (Luftlinie Landestelle-Wagen %.1f km), Fahrt %.1f km" % (d[j] / 1000, (d[-1] - d[j]) / 1000, math.hypot(*(P[-1] - P[0])) / 1000, umland.length(self.dr) / 1000), flush=True)
        # Heimfahrt (Regel F): der Wagen ist schon unterwegs, faehrt auf der Strasse (nah, echtes Tempo). Baeume bleiben stehen: feste Sichtschneise statt R.hide
        self.nah = umland.Fahrt(U, None, None, t0=C_DRIVE, t1=C_MAP2 + 0.5, vor=NAH_VOR, kmh=60, L=Rt, people=4); self.beam = R.mesh(I.beams())
        self.nah.sichtfrei(camfn=self.cam_nah)
        self.tw = K.on(U.route(orte.HAUS_S, orte.HAUS_W, step=6.0), 3.0); self.L_tw = R.lines(self.tw)
        # ---- der Morgen von oben: Betrieb und Schule (NICHT belegt – zwei grosse Gebaeude der heutigen Karte, willkuerlich gewaehlt, im Bild "assumed")
        w = K.w; hs = K.H["s"]; cand = []
        for ring in w.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([q[0] for q in ring[:-1]], [q[1] for q in ring[:-1]]); ar = 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))); cx, cy = float(x.mean()), float(y.mean())
            cand.append((ar, cx, cy, x, y))
        def waehle(r0, r1, a0, a1, kein=None):
            ok = [c for c in cand if r0 < math.hypot(c[1] - hs[0], c[2] - hs[1]) < r1 and a0 < c[0] < a1 and (kein is None or abs((math.atan2(c[2] - hs[1], c[1] - hs[0]) - kein + math.pi) % (2 * math.pi) - math.pi) > 1.2)]
            return max(ok, key=lambda c: c[0])
        self.ziele = []
        wk = waehle(450.0, 1100.0, 1500.0, 1e9); wa = math.atan2(wk[2] - hs[1], wk[1] - hs[0]); sk = waehle(280.0, 900.0, 500.0, 2600.0, wa)
        for key, (ar, cx, cy, x, y) in (("WORK", wk), ("SCHOOL", sk)):
            z = float(w.height(cx, cy)[0]); xx, yy = cx + (x - cx) * 1.03, cy + (y - cy) * 1.03                 # Leuchtkopie: etwas groesser und hoeher als das Haus der Karte (keine deckungsgleichen Flaechen)
            m = R.mesh(osm_houses(w, [(xx, yy)], hgt=8.3, roof=(0.42, 0.36, 0.30), wall=(0.52, 0.50, 0.46)))
            a = np.array([hs[0], hs[1], hs[2] + 9.0]); b = np.array([cx, cy, z + 10.0]); u = np.linspace(0, 1, 60)[:, None]; arc = a + (b - a) * u; arc[:, 2] += 0.30 * float(np.linalg.norm(b - a)) * 4 * u[:, 0] * (1 - u[:, 0])
            self.ziele.append(dict(name=key, p=(cx, cy, z + 10.0), mesh=m, arc=arc, line=R.lines(arc.astype(np.float32))))
        print("Betrieb (angenommen) %.0f m2, %.0f m vom Haus; Schule (angenommen) %.0f m2, %.0f m" % (wk[0], math.hypot(wk[1] - hs[0], wk[2] - hs[1]), sk[0], math.hypot(sk[1] - hs[0], sk[2] - hs[1])), flush=True)
        mx = np.mean([hs[:2]] + [q["p"][:2] for q in self.ziele], 0); self.morgen = (float(mx[0]), float(mx[1]), float(hs[2])); self.morgen_r = max(math.hypot(q["p"][0] - mx[0], q["p"][1] - mx[1]) for q in self.ziele + [dict(p=hs)])
        C = []
        for r in (25e3, 60e3, 110e3, 170e3, 250e3):
            a = np.linspace(0, 2 * math.pi, 241); x = self.land[0] + r * np.cos(a); y = self.land[1] + r * np.sin(a); C.append(np.stack([x, y, K.w.height(x, y) + 400.0], 1))
        self.circ = [R.lines(c) for c in C]
        ys = np.linspace(py - 500, K.bp[1], 160); xs = np.full(160, px); self.L_south = R.lines(np.stack([xs, ys, K.w.height(xs, ys) + 60.0], 1))
        self.cone = R.mesh(cone_mesh())
        # ---- Wald mit dem liegengebliebenen Ballon (Buehne um den Ursprung, eben)
        g = waldboden()                                                               # EINE Flaeche mit Tonwerten (die alten Flecken lagen deckungsgleich: Flimmern)
        for _ in range(90):                                                           # Stubben und Buesche
            a, r = rng.uniform(0, 6.28), rng.uniform(10, 24); x, y = r * math.cos(a), r * math.sin(a)
            if rng.uniform() < 0.4: g.revolve([(0.22, 0.0), (0.18, rng.uniform(0.25, 0.5))], 8, (0.30, 0.22, 0.15), center=(x, y, 0), cap=True)
            else: I.add(g, Geo().sphere((0, 0, 0), 1.0, (0.10, 0.20, 0.13), 0.0, 12, 8), I.tr(x, y, 0.22) @ I.sc(rng.uniform(0.5, 1.0), rng.uniform(0.5, 1.0), rng.uniform(0.35, 0.6)))
        st = [tuple(np.array(TAFF) * a * np.array(b)) for a, b in ((0.86, (1, 1, 1)), (1.0, (1, 1, 1)), (0.86, (1, 1.25, 1)), (1.0, (1, 1.25, 1)))]
        self.heap = R.mesh(heap(stripes=st)); pf = Geo(); I.add(pf, mo.platform(), I.tr(8.6, -1.6, 0) @ I.rz(0.4) @ I.ry(0.10)); I.add(pf, I.gas_bottle(), I.tr(9.6, 0.4, 0.16) @ I.rz(1.1) @ I.ry(math.pi / 2)); I.add(g, pf); self.wood = R.mesh(g)
        inst = []
        for _ in range(2600):
            a, r = rng.uniform(0, 2 * math.pi), 17 + 190 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            if math.hypot(x + 19.0, y + 5.5) < 5.5 or (-27.0 < x < -8.0 and abs(y + 5.5 - 0.1 * (x + 19.0)) < 3.2): continue      # Wagen der Uniformierten und seine Zufahrt: kein Baum im Blech
            inst.append([x, y, 0, rng.uniform(13, 21), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        # Rueckmeldung 7: Baeume duerfen nie verschwinden – statt R.hide werden die Baeume, die einer der Kameras dieser Einstellungen im Weg
        # stuenden, EINMAL weggelassen (feste Schneise); alle anderen bleiben, wo sie sind
        self.gan = dict(mitte=(2.5, 1.9, 1.0))                                        # (vorlaeufig, fuer cam(); wird unten vollstaendig gesetzt)
        inst = np.array(inst, np.float32); cams = welt.sichtachsen(self.cam, C_HEAP, C_KNOW - 0.01, 0.1)
        inst = inst[welt.freihalten(inst, cams, radius=9.0, kopf=40.0, ueber=6.0)]; self.trees = R.mesh(tg, inst)
        def hunter(**kw):
            f = I.figur(1.78, coat=(0.22, 0.32, 0.22), legs=(0.26, 0.22, 0.16), hair=(0.4, 0.4, 0.38), **kw); f = hat(f, (0.20, 0.27, 0.18))
            I.limb(f, (-0.14, -0.14, 0.75), (-0.10, -0.10, 1.85), 0.022, 0.016, (0.16, 0.12, 0.09), 6); return f
        self.hz = I.zyklus(None, "walk", 1.78); self.hunter = [R.mesh(hunter(walk=i / 12)) for i in range(12)]
        self.hunter_stop = R.mesh(hunter(arms=((0.5, 1.2), (0.25, 0.5)), nod=0.3, lean=0.1))
        g = Geo(); self.torch = []
        def putf(f, x, y, ang, hand=None):
            M = I.place(x, y, 0, ang); I.add(g, f, M)
            if hand is not None: self.torch.append((M @ np.append(f.hands[hand], 1.0))[:3])
        aim = lambda x, y, tx, ty: math.atan2(ty - y, tx - x)
        putf(officer(kneel=True, lean=0.45, nod=0.2, arms=((1.0, 0.4), (1.1, 0.3))), -3.2, -5.3, aim(-3.2, -5.3, -2.0, -2.5))
        putf(officer(arms=((0.2, 0.3), (0.95, 0.5)), nod=0.25), -6.3, -5.6, aim(-6.3, -5.6, -3, -1.5), 1); putf(officer(arms=((0.9, 0.5), (0.2, 0.3)), nod=0.3, lean=0.1), -0.6, -6.4, aim(-0.6, -6.4, -1.5, -2), 0)
        putf(coat_man(arms=((0.75, 1.3), (0.8, 1.2)), nod=0.35), -8.0, -8.0, aim(-8.0, -8.0, -3, -3)); g.box((-7.72, -7.78, 1.16), (-7.52, -7.60, 1.19), (0.9, 0.88, 0.8), 0.3)
        I.put(g, I.car((0.30, 0.34, 0.28), people=0), -19.0, -5.5, 0, 0.1); self.cops = R.mesh(g); self.car_M = I.place(-19.0, -5.5, 0, 0.1)
        sw = lambda i, ph=0.0: math.sin(2 * math.pi * (i / NL + ph))
        # ---- vor Guenters Haustuer (allgemeines Haus, Front nach -y)
        g = Geo(); g.quads([[(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)]], (0.12, 0.15, 0.14)); g.quads([[(-80, -16.5, 0.01), (80, -16.5, 0.01), (80, -10.5, 0.01), (-80, -10.5, 0.01)]], (0.20, 0.20, 0.22))
        g.quads([[(-0.8, -10.5, 0.02), (0.8, -10.5, 0.02), (0.8, -5.1, 0.02), (-0.8, -5.1, 0.02)]], (0.34, 0.32, 0.29)); I.put(g, I.house(lit=((0, 0), (2, 1))), 0, 0, 0, 0, 1.25)
        for x in np.arange(-13, 13.1, 1.3):                                           # Gartenzaun
            if abs(x) > 1.1: g.box((x - 0.04, -10.3, 0), (x + 0.04, -10.22, 0.95), (0.42, 0.36, 0.28))
        for x0, x1 in ((-13, -1.1), (1.1, 13)): g.box((x0, -10.29, 0.60), (x1, -10.25, 0.68), (0.42, 0.36, 0.28))
        for x, sc_ in ((-19, 1.15), (20, 1.3), (-38, 1.2), (41, 1.1)): I.put(g, I.house(col=(0.44, 0.42, 0.38), lit=()), x, 1.5, 0, 0, sc_)
        for x, y, s_ in ((-8, -3, 7), (9.5, -2, 9), (-11, 6, 12), (13, 7, 11)): I.put(g, tree_geo(), x, y, 0, 0, s_)
        g.revolve([(0.07, 0.0), (0.05, 4.6)], 8, (0.3, 0.3, 0.32), center=(5.5, -10.9, 0)); g.sphere((5.5, -10.9, 4.75), 0.22, (1.0, 0.85, 0.55), 3.0, 8, 6)
        g.box((-0.60, -5.13, 0.0), (0.60, -5.08, 2.60), (0.9, 0.68, 0.42), 0.35); self.street = R.mesh(g)                   # offene, erleuchtete Tuer
        g = Geo(); I.put(g, I.cast("guenter", arms=((0.1, 0.2), (0.7, 0.9))), -0.1, -5.45, 0, -math.pi / 2); self.visit = R.mesh(g)
        self.pz, gs = I.gangphasen("peter", 12, "walk"); self.peter_w = [R.mesh(f) for f in gs]
        g = Geo(); I.put(g, coat_man(arms=((0.2, 0.3), (1.7, 0.4))), -0.25, -6.0, 0, math.pi / 2); I.put(g, coat_man((0.30, 0.31, 0.34), arms=((0.2, 0.4), (0.2, 0.4))), 0.75, -7.0, 0, math.pi / 2 - 0.2)
        I.put(g, I.car((0.22, 0.24, 0.27), people=1), -5.0, -12.6, 0, 0.0); self.knock = R.mesh(g); self.knock_M = I.place(-5.0, -12.6, 0, 0.0)
        # ---- Guenters Wohnzimmer (allgemeines Zimmer; anders als das der ersten Familie)
        w_, d_ = 5.0, 4.0; g = I.room(w_, d_, wall=(0.50, 0.56, 0.50), pattern=(0.40, 0.47, 0.40), window=("n", 3.7, 1.2), door=("w", 3.1))
        I.put(g, I.rug(2.6, 1.9, (0.30, 0.34, 0.44)), 2.6, 1.8); I.put(g, I.table(1.3, 0.85, 0.75, I.WOOD_L, cloth=(0.78, 0.74, 0.58)), 2.6, 1.8, 0, math.pi / 2)
        I.put(g, I.chair(), 1.95, 1.8, 0, 0.0); I.put(g, I.chair(), 3.25, 1.8, 0, math.pi); I.put(g, I.lamp_ceiling(col=(0.95, 0.80, 0.42)), 2.6, 1.8); I.put(g, I.wall_unit(2.2, 1.7, tv=False), 1.5, d_ - 0.02, 0, -math.pi / 2)
        I.put(g, I.stove(), 4.6, 3.5, 0, math.pi); I.put(g, I.bottle(), 2.55, 1.55, 0.76); I.put(g, I.plate_set(), 2.75, 2.1, 0.76)
        self.groom = R.mesh(g); self.gfig = []
        for i in range(2 * NL):                                                       # 0..NL-1: das Gespraech; NL..: "quitting doesn't protect him anymore" – Guenter sinkt in sich zusammen, Petra tritt naeher (Koerpersprache, Punkt 27)
            k = float(i >= NL); g = Geo()
            I.put(g, I.cast("guenter", sit=True, reach=((0.33, 0.13, 0.80), (0.24, -0.11, 0.69)), lean=0.06 + 0.014 * sw(i) + 0.12 * k, nod=0.2 + 0.04 * sw(i, 0.3) + 0.22 * k), 2.01, 1.8, 0, 0.0)
            I.put(g, I.cast("peter", sit=True, reach=((0.40, 0.15, 0.80), (0.36, -0.13, 0.80)), lean=0.22 + 0.014 * sw(i, 0.5), nod=0.05 + 0.04 * sw(i, 0.8)), 3.19, 1.8, 0, math.pi)
            I.put(g, I.cast("petra", arms=((0.5, 1.6), (0.6, 1.5)), lean=0.05 * k, nod=0.2 + 0.04 * sw(i, 0.6) + 0.1 * k, turn=-0.3 + 0.08 * sw(i, 0.15)), 0.75 + 0.35 * k, 2.85 - 0.25 * k, 0, -0.5); self.gfig.append(R.mesh(g))
        g = Geo(); I.put(g, I.table(1.1, 0.6, 0.72, I.WOOD_D), 0.5, 1.0, 0, math.pi / 2); I.put(g, I.sewing_machine(), 0.5, 1.0, 0.72, 0.0); I.put(g, I.cloth(1.5, 0.5, TAFF, 0.03, 4), 0.42, 0.25, 0.723, math.pi / 2)
        self.machine = R.mesh(g); self.gan = dict(mitte=(2.5, 1.9, 1.0), lampe=(2.6, 1.8, 1.75), groesse=(5.0, 4.0), guenter=(2.05, 1.8, 1.35), maschine=(0.5, 1.0, 0.95))

    # ------------------------------------------------------------------------------------------------ Hilfen
    def walk(self, ta):
        """Lichtpunkt der Familie: (Ort, Anteil Weg 1, Anteil Weg 2)."""
        u1, u2 = ramp(ta, 993.4, 999.2), ramp(ta, 999.5, 1003.7)
        S = self.w1 if u2 <= 0 else self.w2; p, _ = umland.along(S, (u1 if u2 <= 0 else u2) * umland.length(S)); return p, u1, u2

    def cam(self, ta):
        K = self.K; px, py, hp = orte.PN[0], orte.PN[1], K.hp; L = self.land; hs, hw = K.H["s"], K.H["w"]
        if ta < C_DRIVE:                                                              # der ganze Fussweg kommt ruhig ins Bild (ein Zug, kein Schwenk)
            zl = K.z(L[0], L[1]); a = self.w1[-1]; b = self.w2[int(len(self.w2) * 0.42)]
            return campath([(A0, (L[0], L[1] + 2100, zl, 6800, 4, 32)), (999.3, (a[0], a[1] + 400, zl, 13500, 2, 38)), (C_DRIVE, (b[0], b[1] + 300, zl, 30000, 0, 46))], ta)
        if ta < C_MAP2: return self.cam_nah(ta)
        if ta < C_HEAP:                                                               # der Morgen von oben: fast stehendes Bild (kein Zoom, kein Schwenk – Rueckmeldung 7: "da wird einem eher schlecht")
            u = ramp(ta, C_MAP2 - 0.5, C_HEAP); mx = self.morgen
            return Cam((mx[0], mx[1] + 60.0, mx[2]), mix(3.9, 3.6, u) * max(self.morgen_r, 420.0), 3.0 - 2.0 * u, 52.0, 36)
        ga = self.gan
        Kk = [(C_HEAP, look((23, -17, 5.5), (0, 0, 1.0))), (1018.5, look((17, -18, 3.4), (0, 0, 1.0))), (1021.7, look((15, -19, 2.8), (2, 0, 1.0))), (1026.5, look((18, -14, 2.2), (6, -1.5, 1.2))), (C_COPS, look((17, -12, 2.0), (6, -1.5, 1.2))),
              (C_COPS, look((-9.0, -15.5, 2.6), (0.5, -3, 1.0))), (C_KNOW, look((-7.5, -15.5, 2.3), (0.8, -3, 1.0))),
              (C_KNOW, (L[0], L[1] + 4000, 500, 30000, 0, 46)), (C_GO, (60000, 150000, 0, 780000, 0, 68)),                      # EIN ruhiger Zug hinaus (vorher zwei Abschnitte mit Tempowechsel)
              (C_GO, ((hs[0] + hw[0]) / 2, (hs[1] + hw[1]) / 2 - 40, hs[2], 2150, 18, 48)), (C_DOOR, ((hs[0] + hw[0]) / 2 + 30, (hs[1] + hw[1]) / 2 - 10, hw[2], 1900, 22, 46)),   # beide Haeuser in EINEM ruhigen Bild (vorher Flug von Haus zu Haus)
              (C_DOOR, look((4.2, -12.6, 1.75), (0, -5.6, 1.55))), (C_ROOM, look((3.3, -11.0, 1.7), (0, -5.6, 1.5))),
              (C_ROOM, (*ga["mitte"], 6.8, -26, 19)), (C_IF, (*ga["mitte"], 6.0, -44, 16)),
              (C_IF, look((5.0, -12.2, 1.8), (0.0, -6.4, 1.5))), (C_ROOM2, look((4.2, -11.4, 1.75), (0.1, -6.4, 1.45))),
              (C_ROOM2, (2.5, 1.8, 1.15, 6.2, -50, 13)), (C_35, (2.4, 1.8, 1.15, 5.4, -62, 11)),
              (C_35, (px, py - 3500, hp, 13000, 178, 34)), (A1, (px, py - 15000, hp, 50000, 182, 37))]                         # ruhiger Zug nach Sueden (vorher Zoom um das 13-Fache in 3 s)
        return campath(Kk, ta)

    def cam_nah(self, ta):
        return self.nah.cam(ta, dist=mix(46.0, 54.0, ramp(ta, C_DRIVE, C_MAP2)), el=15.0, seite=28.0)

    def karte(self, cam, ta, env=NIGHT_ENV, homes=(0.0, 0.0), **kw):
        R = self.R; R.env.update(env); R.hide = 0.0; R.lights = []; R.begin(cam); self.K.ground(); self.K.town(cam, 0.22, homes); self.U.draw(cam, ta=ta, **kw)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        return blende(self, t, A0, CUTS)

    def bild(self, ta):
        R, K, U = self.R, self.K, self.U; t = ta - A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, col=TEXT_DIM, size=24):                                         # nur Benennungen (Ort, Zahl), klein
            o.text((X, Y), s, "Inter-Bold.otf", size, col, a, "l", 3.0)
        fade = min(ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1))
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        end = lambda bloom=1.0, thr=0.85: R.end(o.im if o.used else None, bloom=bloom, thr=thr, fade=fade)
        px, py = orte.PN[0], orte.PN[1]; L3 = (self.land[0], self.land[1], K.z(*self.land) + 30.0)

        if ta < C_DRIVE:                                                              # ---- zu Fuss: aus dem Sperrgebiet, dann 14 km zum Auto
            dawn = ramp(ta, 998.0, C_DRIVE); p, u1, u2 = self.walk(ta); self.karte(cam, ta, envmix(NIGHT_ENV, DAWN_ENV, 0.6 * dawn))
            R.line(self.L_w1, AMBER, 3.4, 1.0, 1.9, to=u1, dash=130.0, depth=False)                # gestrichelt = angenommener Weg querfeldein (nicht rot: rot ist nur die Grenzlinie)
            if u2 > 0: R.line(self.L_w2, AMBER, 3.4, 0.9, 1.7, to=u2, dash=130.0, depth=False)
            cp = self.car_p; K.dots([[L3[0], L3[1], L3[2], d / 150.0, 1.0, 0.35, 0.25], [p[0], p[1], p[2] + 10, d / 105.0, 1.0, 0.85, 0.5], [cp[0], cp[1], cp[2] + 30, d / 150.0 * ramp(ta, 1001.6, 1002.4), 1.0, 0.95, 0.8]])
            U.labels(o, cam, 0.9, big=("Pößneck",))
            o.tag(L3, "LANDING SITE", P(A0 + 0.5, 999.0), 120, 70, 22, RED, sub="180 m from the border")
            h = int(9 * u1 + 0.001); e1 = self.w1[-1]
            if u2 <= 0: o.tag((p[0], p[1], p[2] + 10), "%d HOUR%s" % (h, "" if h == 1 else "S"), P(A0 + 0.8, 999.4) * (h >= 1), -90, -60, 30, AMBER, sub="5.5 km" if ta > 996.1 else None)
            else:
                o.tag((e1[0], e1[1], e1[2] + 10), "9 HOURS", 0.75 * P(999.3, C_DRIVE - 0.3), -90, 40, 22, AMBER, sub="5.5 km")
                o.tag((p[0], p[1], p[2] + 10), "14 KM ON FOOT", P(999.5, C_DRIVE - 0.3), -90, -60, 28, AMBER)
            o.tag((cp[0], cp[1], cp[2] + 30), "THE CAR", P(1001.8, C_DRIVE - 0.3), 90, -50, 26, TEXT)
            o.note("Only the distances are reported (5.5 km, then 14 km) · landing site, route on foot and parking place are assumed · towns: today's map", P(A0 + 0.6, C_DRIVE - 0.4, 0.4, 0.4))
            return end()
        if ta < C_MAP2:                                                               # ---- Heimfahrt, nah: der Wagen ist laengst unterwegs, Morgengrauen
            R.env.update(envmix(NIGHT_ENV, DAWN_ENV, 0.8)); R.hide = 0.0; R.lights = [self.nah.licht(ta, 0.8)]   # Baeume: feste Sichtschneise (self.nah.sichtfrei), nichts schrumpft mehr
            R.begin(cam); U.ground(); U.draw(cam, ta=ta); self.nah.draw(cam, ta); R.hide = 0.0
            o.note("Car and trailer: generic models · route and parking place approximate · roads, villages, forest: today's map (© OpenStreetMap contributors) · houses and trees schematic", P(C_DRIVE + 0.4, C_MAP2 - 0.3, 0.4, 0.3))
            return end()
        if ta < C_HEAP:                                                               # ---- der Morgen von oben: zu Hause; Krankmeldung im Betrieb und in der Schule (Anruf-Boegen)
            hs = K.H["s"]; self.karte(cam, ta, envmix(DAWN_ENV, DAY_ENV, 0.6), homes=(ramp(ta, C_MAP2 - 0.2, C_MAP2 + 0.5), 0.0)); bl = []
            for q, t0 in zip(self.ziele, (1006.7, 1008.1)):
                gl = pulse(ta, t0 + 0.5, C_HEAP, 0.5, 0.4) * (0.55 + 0.45 * pulse(ta, t0 + 0.5, t0 + 2.2, 0.5, 1.0))               # das Gebaeude leuchtet auf und glimmt nach
                R.draw(q["mesh"], glow=tuple(0.55 * gl * c for c in AM), emis=1.0 + 0.8 * gl)
                u = ramp(ta, t0, t0 + 0.9); R.line(q["line"], AMBER, 3.0, 0.85 * pulse(ta, t0, C_HEAP - 0.3, 0.2, 0.4), 1.8, to=u, depth=False)
                if u >= 1:                                                            # das Gespraech laeuft: ein Lichtpunkt wandert auf dem Bogen hin und her
                    v = 0.5 - 0.5 * math.cos((ta - t0 - 0.9) * 2.4); k = v * (len(q["arc"]) - 1); i = min(int(k), len(q["arc"]) - 2); pt = q["arc"][i] + (q["arc"][i + 1] - q["arc"][i]) * (k - i)
                    bl.append([pt[0], pt[1], pt[2], d / 270.0, 1.0, 0.85, 0.5])
                o.tag(q["p"], q["name"], P(t0 + 0.6, C_HEAP - 0.3), 80 if q["p"][0] > hs[0] else -80, -64, 24, AMBER, sub="location assumed")
                blase.zeichne(o, cam, (q["p"][0], q["p"][1], q["p"][2] + 26.0), "haken", pulse(ta, t0 + 1.7, t0 + 3.5, 0.25, 0.3), seite="r" if q["p"][0] > hs[0] else "l", gross=0.9)
            K.dots(bl)
            blase.zeichne(o, cam, (hs[0], hs[1], hs[2] + 34.0), "telefon", pulse(ta, 1006.5, 1010.4, 0.25, 0.3), seite="l", gross=1.0)
            o.tag((hs[0], hs[1], hs[2] + 12), "HOME", P(C_MAP2 + 0.3, C_HEAP - 0.3), -20, 76, 22, TEXT)
            head("PÖSSNECK · THE SAME MORNING", P(C_MAP2 + 0.3, C_HEAP - 0.4))
            o.note("Pößneck: street layout and buildings from today's map · home, workplace and school are picked at random – not the real addresses · how they called in sick is not documented", P(C_MAP2 + 0.4, C_HEAP - 0.4, 0.4, 0.4))
            return end()
        if ta < C_KNOW:                                                               # ---- der Ballon bleibt im Wald liegen; Jaeger; Uniformierte
            cops = ta >= C_COPS; day = ramp(ta, 1021.6, 1022.8) if not cops else 0.0
            lapse = pulse(ta, 1018.7, 1021.6, 0.2, 0.2) * (0.5 - 0.5 * math.cos((ta - 1018.7) / 2.9 * 2 * math.pi * 4))        # Tage vergehen (vier Wechsel als Sinnbild)
            R.env.update(envmix(NIGHT_ENV, DAY_ENV, max(day, 0.85 * lapse))); R.env["sunDir"] = (0.3, -0.6, 0.74)
            if cops: R.lights = [((-3.0, -2.6, 1.6), 7.0, (0.8, 0.68, 0.46)), ((-1.4, -2.4, 1.5), 6.0, (0.7, 0.6, 0.42)), ((-11.0, -4.7, 1.5), 18.0, (0.55, 0.5, 0.4))]
            else: R.lights = [((2, -5, 8.0), 34.0, tuple((0.55 + 0.3 * day) * q for q in (0.85, 0.95, 1.1)))]
            R.hide = 0.0; R.begin(cam, fog=0.004); R.draw(self.wood); R.draw(self.trees); SH = []      # Baeume: feste Schneisen (siehe __init__), nichts wird mehr ausgeblendet
            R.draw(self.heap, glow=G(1014.1, 1018.4, 0.16))
            hu = ramp(ta, 1021.8, 1026.2)
            if not cops and hu > 0:
                x, y = mix(31.0, 10.8, hu), mix(-10.0, -3.4, hu); M = I.place(x, y, 0, math.atan2(6.6, -20.2)); weg = math.hypot(20.2, 6.6) * hu
                I.schatten(R, cam, [(x, y, 0.0, 0.40)], 0.5)
                R.draw(self.hunter_stop if hu >= 1 else self.hunter[int(weg / self.hz * 12) % 12], M, glow=G(1021.8, 1027.8, 0.3))
            if cops:
                I.schatten(R, cam, [(-3.2, -5.3, 0, 0.45), (-6.3, -5.6, 0, 0.4), (-0.6, -6.4, 0, 0.4), (-8.0, -8.0, 0, 0.4), (-19.0, -5.5, 0, 2.4, 1.1, 0.1)], 0.5)
                R.draw(self.cops); R.draw(self.beam, self.car_M, alpha=0.11, lit=0)
                for h_, tgt in zip(self.torch, ((-3.0, -2.4, 0.9), (-1.4, -2.2, 0.8))): R.draw(self.cone, cone_M(h_, tgt, 0.75), alpha=0.13, lit=0)
            else:
                head("180 M FROM THE BORDER", P(1014.1, 1018.2, 0.4, 0.5))
            Z.zeitstrahl(o, ta, 1018.5, C_KNOW - 0.3, [Z.M("flug2", 1018.6, sub="180 M SHORT", kurz=True), Z.M("fund", 1021.8, AMBER, sub="BALLOON FOUND", kurz=True)], von=Z.FENSTER["sommer"][0], bis=Z.FENSTER["sommer"][1],
                         jetzt=(Z.D["flug2"], Z.D["fund"], 1018.8, 1021.7), spannen=[(Z.D["flug2"], Z.D["fund"], "MORE THAN TWO WEEKS", 1019.2)])
            o.note("Symbolic scene: forest, heap of fabric, vehicle and figures are generic models – not the real place or people", P(C_HEAP + 0.6, C_KNOW - 0.4, 0.4, 0.4))
            return end()
        if ta < C_GO:                                                                 # ---- die Suche: Kreise ueber das ganze Land
            self.karte(cam, ta, tint=0.2)
            for i, c in enumerate(self.circ):
                t0 = C_KNOW + 0.7 + 1.25 * i; a = pulse(ta, t0, C_GO, 0.6, 0.4); R.line(c, SU, 2.8, 0.9 * a, 1.4, to=ramp(ta, t0, t0 + 1.6), dash=d / 60.0, depth=False)
            K.dots([[L3[0], L3[1], L3[2], d / 110.0, 1.0, 0.35, 0.25]]); U.labels(o, cam, 0.85)
            o.tag(L3, "THE BALLOON", P(C_KNOW + 0.5, 1036.0), 110, 60, 22, RED, sub="found 20 July 1979")
            o.note("Circles are symbolic – a search that could start anywhere · towns and roads: today's map", P(C_KNOW + 0.6, C_GO - 0.4, 0.4, 0.4))
            return end()
        if ta < C_DOOR:                                                               # ---- Peter geht durch die Stadt zu Guenter
            u = ramp(ta, C_GO + 0.3, C_DOOR - 0.2); self.karte(cam, ta, homes=(1.0 - 0.5 * u, 0.4 + 0.6 * u))
            R.line(self.L_tw, AMBER, 3.2, 1.0, 1.9, to=u, dash=14.0, depth=False); p, _ = umland.along(self.tw, u * umland.length(self.tw)); K.dots([[p[0], p[1], p[2] + 2, d / 95.0, 1.0, 0.85, 0.5]])
            hs, hw = K.H["s"], K.H["w"]
            o.tag((hs[0], hs[1], hs[2] + 12), "PETER'S HOUSE", P(C_GO + 0.3, C_DOOR - 0.3), -70, -70, 24, TEXT); o.tag((hw[0], hw[1], hw[2] + 12), "GÜNTER'S HOUSE", P(C_GO + 1.4, C_DOOR - 0.3), 70, -70, 24, AMBER)
            o.note("Pößneck: street layout and buildings from today's map · the two houses are chosen at random – not the real addresses", P(C_GO + 0.4, C_DOOR - 0.4, 0.4, 0.4))
            return end()
        if ta < C_ROOM or C_IF <= ta < C_ROOM2:                                       # ---- an der Haustuer / wer als Naechster klingeln koennte
            iff = ta >= C_IF; R.env.update(NIGHT_ENV); R.hide = 0.0
            R.lights = [((0.6, -7.4, 2.4), 8.0, (0.75, 0.6, 0.42)), ((5.5, -10.9, 4.4), 13.0, (0.9, 0.78, 0.55)), ((3.0, -12.6, 1.0), 12.0, (1.0, 0.9, 0.7) if iff else (0, 0, 0))]
            R.begin(cam, fog=0.004); R.draw(self.street)
            if iff:
                R.draw(self.knock, glow=tuple(c * (0.16 + 0.05 * math.sin(ta * 4)) for c in RD)); R.draw(self.beam, self.knock_M, alpha=0.12, lit=0)
                o.note("Imagined scene · house, car and figures are generic models – not the real address or people", P(C_IF + 0.4, C_ROOM2 - 0.4, 0.4, 0.4))
            else:
                y = min(-9.9 + 1.4 * (ta - C_DOOR), -7.1); I.schatten(R, cam, [(0.2, y, 0.02, 0.40), (-0.1, -5.45, 0.02, 0.38)], 0.45)
                R.draw(self.visit); R.draw(self.peter_w[int((y + 9.9 + 2.0) / self.pz * 12) % 12], I.place(0.2, y, 0, math.pi / 2)); o.note("House and figures are generic models – not the real address or people", P(C_DOOR + 0.3, C_ROOM - 0.3, 0.3, 0.3))
            return end()
        if ta < C_35:                                                                 # ---- in Guenters Wohnzimmer
            ga = self.gan; R.env.update(IN_ENV); R.hide = 0.0; gf = self.gfig[int((ta - C_ROOM) / T_LEB * NL) % NL + (NL if ta >= C_ROOM2 else 0)]; orte.licht(R, ga, [self.groom, self.machine, gf]); R.lights = R.lights[:3] + [((0.9, 0.6, 1.5), 3.5, tuple(0.8 * P(1047.0, C_IF) * c for c in orte.WARM))]
            R.begin(cam, fog=0.0, innen=True); R.draw(self.groom); R.draw(gf); R.draw(self.machine, glow=G(1047.0, C_IF, 0.3))
            if ta < C_IF:
                for key, pt, dx in (("PETER", (3.19, 1.8, 1.55), 60), ("GÜNTER", (2.01, 1.8, 1.52), -60)): o.tag(pt, key, P(C_ROOM + 0.5, C_IF - 0.3), dx, -80, 22, TEXT, dot=False)
                o.tag((0.5, 1.0, 1.05), "THE SEWING MACHINE", P(1047.0, C_IF - 0.3), -40, -90, 20, AMBER)
            R.shadow(None)
            o.note("Interior and figures are generic models – not the real rooms or people", P(C_ROOM + 0.4, C_35 - 0.4, 0.4, 0.4))
            return end()
        # ---------------------------------------------------------------- 35 km nach Sueden
        self.karte(cam, ta, homes=(1.0, 1.0)); R.line(self.L_south, AMBER, 3.6, 1.0, 2.0, to=ramp(ta, 1060.6, 1063.4), dash=900.0, depth=False)
        U.labels(o, cam, 0.85 * ramp(d, 3000, 9000), big=("Pößneck",))
        bp = K.bp; mid = cam.px((px, (py + bp[1]) / 2, 500))
        if mid: o.text((mid[0] + 26, mid[1] - 30), "35 KM SOUTH", "InterDisplay-Bold.otf", 44, AMBER, P(1061.4, A1), "l", 1.0)
        o.tag((bp[0], bp[1], bp[2] + 40), "THE BORDER", P(1060.8, A1), -170, 70, 28, RED)
        q = cam.px((bp[0] + 6000, bp[1] - 20000, 550))
        if q: o.text((q[0], q[1]), "THE WEST", "Inter-Bold.otf", 30, (150, 195, 255), P(1062.4, A1), "m", 5.0)
        o.note("Straight-line distance to the border is about %d km · towns and roads: today's map · houses chosen at random – not the real addresses" % round(K.dist_km), P(C_35 + 0.6, A1 - 0.3, 0.4, 0.3))
        return end(1.0, 0.75)

if __name__ == "__main__":
    run(Fund())
