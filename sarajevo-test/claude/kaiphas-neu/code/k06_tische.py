"""k06 – Die Tische (7:34,1–8:51,6). Drehbuch Nr. 17–19: der Weg zum Altar beginnt an den Staenden; Jesus geht zu den Staenden, wirft
die Tische um (im grossen Bild und in der Lupe); Kaiphas schaut hinauf zu den Soldaten; die Menge greift nicht an – sie sammelt sich um ihn.
3. Runde (quellen/rueckmeldung-3.md): Lupe folgt ihm 470,7-492,2 (roter Kopf, er GEHT, greift, hebt); Haendler und Kunden reagieren (erschrecken,
fliehen durch die Gasse am Pferch, sammeln Muenzen); die Zwoelf bleiben hinter ihm im freien Streifen; Kaiphas an der Treppenecke (Lupe: Blick zu
Jesus, dann hinauf); am Ende KEIN Schnitt – die Kamera faehrt zu Kaiphas (self.KE), dort beginnt k07.
4. Runde (quellen/rueckmeldung-4.md): die Lupe bei 8:45 zeigt DIESELBE Menge wie das grosse Bild (dieselben Orte, als Figuren, sie draengen
heran, er spricht); die Menge sammelt sich genau in die Aufstellung, mit der k07 beginnt (Formel von dort uebernommen – kein Sprung am Schnitt);
kein hartes Umschalten der Menge mehr (menge_a); Schafe, Rinder, Tauben aus der Grundlage – in Lupe und grossem Bild dieselben; Kaiphas-Lupe
erst von vorn-seitlich (er hebt den Kopf), dann ueber die Schulter; Schlussanflug von aussen (Hofseite), nicht an der Mauer entlang.
6. Runde (quellen/rueckmeldung-6.md): die Tempelreinigung (471-494) spielt jetzt im GROSSEN Bild – die Kamera faehrt nah an die Tische (nahcam, von
Osten) und folgt ihm; die Lupe entfaellt. Alle 29 Personen werden je Bild neu gebaut (darsteller: Haltungs-Spuren, gleitend gemischt, Schritt aus der
Weglaenge); Tische mit Beinen, Kaefige aus Staeben, einer wird gerettet, Tauben fliegen auf / landen, Geissel aus Stricken (Joh 2,15), Marktvolk und
Menge ringsum als Figuren (drehen sich um), Pferch-Tiere als KG.schaf/KG.rind. Fern <-> nah wird ueber die Entfernung gefuehrt (Anteil an), nie geschaltet.
Schlusskamera ruht ab 531,25 auf self.KE. Braucht jetzt rund 5,5 GB je Prozess.
python3 code/k06_tische.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]          (t = Sekunden der Aufnahme - 454,1)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt, innen
from stadt import HOF, SW, SO, kante, kisten
import k_gemein as KG, blase
import k03_einsatz as K3                                               # Marktvolk (Runde 5): Kaeufer zwischen Staenden und Pferchen, dieselben wie in k03/k05

A0, A1 = 454.1, 531.6        # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27); HOLZ = (0.46, 0.33, 0.21)
TY = 48.9                    # Reihe der eigenen Tische (Abstand von der Suedmauer, m): freier Streifen zwischen Kaefigen (x 133-136, 164-167) und Pferch (ab y 53)
T1 = (475.4, 1.85); T2 = (480.8, 1.25)                                    # Tisch 1 / 2: er packt an (t0) – der Tisch schlaegt auf (t0 + du). "grabs" 475,2 · "throws it over" 476,9-477,8 · "the next one" 481,2-481,9
# 8. Runde (Rueckmeldung: "ruckartiger, echter"): kein gleichmaessig weiches Kippen mehr. Er packt die Kante und hebt sie an (KP_HEB), holt kurz aus
# (KP_AUS vor dem Aufschlag sackt die Kante zurueck, er nimmt den Oberkoerper zurueck), dann der Stoss: in KP_STOSS s von 1 auf 90 Grad, sofort schnell
# und immer schneller; der Tisch schlaegt auf, springt zweimal kurz zurueck, rutscht eine Handbreit und dreht sich dabei etwas. Die Kamera bleibt, wie sie war.
KP_HEB, KP_AUS, KP_STOSS = 0.30, 0.56, 0.40
SAZ = float(os.environ.get("SAZ", 22))
NAZ, NEL, NDIST = float(os.environ.get("NAZ", 291)), float(os.environ.get("NEL", 24)), float(os.environ.get("NDIST", 13.5))   # 6. Runde: Hauptkamera nah an den Tischen (Blickrichtung, Neigung, Abstand)
LAZ, LEL, LDIST, LFOV = float(os.environ.get("LAZ", 294)), float(os.environ.get("LEL", 24)), float(os.environ.get("LDIST", 10.0)), float(os.environ.get("LFOV", 34))   # Lupenkamera an den Tischen

def _ausruf(d, P, linie, s):
    linie([P(0, -0.62), P(0, 0.12)]); x, y = P(0, 0.52); r = s * 0.11; d.ellipse((x - r, y - r, x + r, y + r), fill=blase.TINTE)

def _muenzen(d, P, linie, s):
    for (x, y, r) in ((-0.38, 0.22, 0.26), (0.30, 0.30, 0.22), (0.0, -0.30, 0.30)):
        cx, cy = P(x, y); d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), outline=blase.TINTE, width=max(2, int(s * 0.12)))

def stueck(keys, t):
    """Stueckweise Bewegung mit weichem An- und Abbremsen: keys = [(zeit, wert), …]."""
    T = [k[0] for k in keys]
    if t <= T[0]: return np.asarray(keys[0][1], float)
    if t >= T[-1]: return np.asarray(keys[-1][1], float)
    i = int(np.searchsorted(T, t, "right") - 1); a, b = np.asarray(keys[i][1], float), np.asarray(keys[i + 1][1], float)
    return a + (b - a) * ease((t - T[i]) / (T[i + 1] - T[i]))

def von(eye, tgt, fov=36.0):
    """Schluesselbild (Ziel, Abstand, az, el, fov) aus Augpunkt und Ziel."""
    d = np.asarray(tgt, float) - np.asarray(eye, float); L = float(np.linalg.norm(d))
    return (*tgt, L, math.degrees(math.atan2(d[0], d[1])) % 360, math.degrees(math.asin(-d[2] / L)), fov)

class Szene:
    name = "k06"; DUR = A1 - A0; out = "k06_tische.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; S = Wt.S; G = S.G; T = Wt.T; kp = self.kp = Wt.kp
        Rs, Ls = kante(SW, SO); self.Rs = Rs; self.ang = Rs.a
        F = self.F = lambda x, y, z=0.0: np.array([*Rs.P(x, y), HOF + z])
        self.au = np.array([kp[0], kp[1], kp[2] + 1.72])
        # ---- Weg der Familie rueckwaerts: Altar <- Osttor des inneren Bezirks <- Hof <- Staende
        aussen = [F(152, 61, 0.6), F(176, 96, 0.6), np.array([*T.P(180, -62), HOF + 0.6]), np.array([*T.P(180, 0), HOF + 0.6]), np.array([*T.P(166, 0), HOF + 3.4])]
        self.l_aus = R.lines(KG.weg(aussen, 2.0)[0]); self.l_inn = R.lines(KG.weg([aussen[-1], np.array([*T.P(120, 0), HOF + 4.0]), np.array(Wt.altar) + (0, 0, 1.0)], 2.0)[0])
        self.gabel = aussen[2]
        self.l_blick = R.lines(np.linspace(self.au, np.array([*Wt.jp[:2], HOF + 2.6]), 40))
        # ---- "take their cut": Boegen von den Staenden zu den Haeusern der Priesterfamilien in der Oberstadt
        self.haus = [np.array([*p, float(G.h(*p)) + 9.0]) for p in (stadt.HANNAS, stadt.KAIPHAS)]
        self.bg = [KG.bogen(F(x, 44, 3.0), h, 110 + 40 * k, 60) for x in (70, 215) for k, h in enumerate(self.haus)]
        self.l_bg = [R.lines(b) for b in self.bg]; self.p_mz = KG.Punkte(Wt, 64); self._bgl = {}
        # ---- Schranke (Soreg): 0,4 m dick – aus der Hoehe schmaler als ein Bildpunkt, sie flimmerte als gestrichelte dunkle Linie (Rueckmeldung 5, 504 s).
        # Eine geglaettete Linie fester Breite auf ihrer Krone haelt sie ruhig (nur aus der Ferne gezeichnet).
        def _st(a_, b_, mitten):
            p_ = a_; out = []
            for m_ in sorted(mitten): out.append((p_, m_ - 2.0)); p_ = m_ + 2.0
            return out + [(p_, b_)]
        sg = [[(u0, y_), (u1, y_)] for (u0, u1) in _st(-36, 172, stadt.SOREG_X) for y_ in (-54.8, 54.8)] + [[(-35.8, -55), (-35.8, 55)]] + [[(171.8, u0), (171.8, u1)] for (u0, u1) in _st(-55, 55, (0.0,))]
        self.l_soreg = R.lines([np.array([[*T.P(*q), HOF + 0.92] for q in seg]) for seg in sg])
        # oberste Setzstufe am Rand der Terrasse (y = -46,25 / x = 163,25, 3 m ueber dem Hof): dieselbe Sache – steil von oben nur ein Bruchteil eines Bildpunkts
        self.l_rand = R.lines([np.array([[*T.P(*q), HOF + 2.9] for q in seg]) for seg in ([(-27.0, -46.45), (163.45, -46.45)], [(163.45, -46.45), (163.45, -4.0)])])
        # ---- eigene Tische (kippbar), Hocker, Kaefige
        # 6. Runde: aus der Naehe gesehen – Tisch mit Beinen und Zarge (kein Klotz), Muenzstapel, Schale, Waage; Hocker mit Beinen; Kaefig aus Staeben
        HD = tuple(c * 0.7 for c in HOLZ); g = Geo(); g.box((-0.95, -0.42, 0.74), (0.95, 0.42, 0.80), HOLZ)
        for sx in (-0.86, 0.80):
            for sy in (-0.36, 0.30): g.box((sx, sy, 0.0), (sx + 0.07, sy + 0.07, 0.74), HD)
        g.box((-0.86, -0.36, 0.62), (0.87, -0.33, 0.74), HD); g.box((-0.86, 0.34, 0.62), (0.87, 0.37, 0.74), HD); g.box((-0.86, -0.36, 0.62), (-0.83, 0.37, 0.74), HD); g.box((0.84, -0.36, 0.62), (0.87, 0.37, 0.74), HD)
        g.box((-0.84, -0.02, 0.22), (0.85, 0.02, 0.27), HD); self.m_tisch = R.mesh(g)
        g = Geo(); GELD = (0.92, 0.80, 0.45); rg = np.random.default_rng(3)
        for k in range(9):                                                   # Muenzstapel
            cx, cy, hh = rg.uniform(-0.75, 0.05), rg.uniform(-0.28, 0.25), rg.uniform(0.02, 0.09); g.box((cx - 0.028, cy - 0.028, 0.80), (cx + 0.028, cy + 0.028, 0.80 + hh), GELD, 0.5)
        g.box((0.30, -0.16, 0.80), (0.62, 0.14, 0.815), (0.50, 0.38, 0.26)); g.box((0.34, -0.12, 0.815), (0.58, 0.10, 0.84), GELD, 0.5)                      # flache Holzschale voll Muenzen
        g.box((0.74, -0.02, 0.80), (0.77, 0.02, 1.08), (0.42, 0.36, 0.28)); g.box((0.62, -0.012, 1.06), (0.89, 0.012, 1.08), (0.42, 0.36, 0.28))          # kleine Waage
        for wx in (0.64, 0.87): g.box((wx - 0.05, -0.05, 0.92), (wx + 0.05, 0.05, 0.93), (0.62, 0.52, 0.30)); g.box((wx - 0.003, -0.003, 0.93), (wx + 0.003, 0.003, 1.06), (0.3, 0.26, 0.2))
        self.m_geld = R.mesh(g)
        g = Geo(); g.box((-0.16, -0.15, -0.0), (0.16, 0.15, 0.03), (0.50, 0.38, 0.26)); self.m_schale = R.mesh(g)                                             # 8. Runde: die Schale fliegt mit
        self.tx = [156.4, 153.2, 141.2, 138.4]                                # Tisch 1 und 2 kippen, 3 und 4 bleiben stehen
        HH = tuple(c * 1.15 for c in HOLZ); g = Geo(); g.box((-0.19, -0.19, 0.16), (0.19, 0.19, 0.21), HH)
        for sx in (-0.17, 0.12):
            for sy in (-0.17, 0.12): g.box((sx, sy, -0.21), (sx + 0.05, sy + 0.05, 0.16), tuple(c * 0.8 for c in HH))
        self.m_hocker = R.mesh(g)
        self.hocker = [(148.6, 49.7, 482.75), (146.9, 49.7, 483.3)]          # x, y, Zeit des Tritts
        def kaefig_geo(voll):                                                 # Weidenkaefig: Boden, Deckel, Staebe ringsum; voll = eine Taube sitzt darin
            KH = tuple(c * 1.25 for c in HOLZ); g = Geo(); g.box((-0.32, -0.26, -0.20), (0.32, 0.26, -0.17), KH); g.box((-0.32, -0.26, 0.17), (0.32, 0.26, 0.20), KH)
            for sx in np.linspace(-0.31, 0.29, 7):
                for sy in (-0.26, 0.24): g.box((sx, sy, -0.17), (sx + 0.02, sy + 0.02, 0.17), KH)
            for sy in np.linspace(-0.18, 0.16, 3):
                for sx in (-0.32, 0.30): g.box((sx, sy, -0.17), (sx + 0.02, sy + 0.02, 0.17), KH)
            if voll: innen.add(g, KG.taube(col=(0.93, 0.93, 0.91)), innen.tr(-0.05, 0.0, -0.17))
            return g
        self.m_kaefig = R.mesh(kaefig_geo(True)); self.m_kaefig0 = R.mesh(kaefig_geo(False))
        g = Geo(); g.box((-0.5, -0.5, 0.0), (0.5, 0.5, 1.0), (0.66, 0.55, 0.36)); self.m_stab = R.mesh(g)
        self.kaefig = [(147.3, 0), (147.3, 1), (146.45, 0), (146.45, 1), (145.6, 0), (144.75, 0)]                # der letzte wird gerettet: Haendler 4 packt ihn und laeuft damit davon
        r = np.random.default_rng(6)
        self.kf = [(483.9 + 0.2 * i + 0.1 * r.random(), 0.95 + 0.5 * lv + 0.3 * r.random(), r.uniform(-0.25, 0.25)) for i, (x, lv) in enumerate(self.kaefig)]
        # ---- Muenzen (springen ueber das Pflaster) und Tauben (fliegen auf)
        nm = 150; self.mz = []
        for (t0, du), x in zip((T1, T2), self.tx[:2]):
            self.mz.append(dict(t=t0 + du - 0.55 * KP_STOSS + r.uniform(0, 0.22, nm), p=np.stack([x + r.uniform(-0.9, 0.9, nm), np.full(nm, TY - 0.55) - r.uniform(0, 0.3, nm)], 1),
                                v=np.stack([r.normal(0, 1.7, nm), -r.uniform(0.8, 5.4, nm) * np.where(r.random(nm) < 0.12, -0.5, 1.0)], 1), vz=r.uniform(0.6, 3.6, nm), g=r.uniform(0.09, 0.13, nm)))
        self.p_mzn = KG.Punkte(Wt, 2 * nm)
        nt = 26; self.tb = dict(p=np.stack([r.uniform(144.6, 147.5, nt), np.full(nt, TY - 0.6)], 1), t=484.3 + r.uniform(0, 1.9, nt), v=np.stack([r.normal(0, 2.0, nt), r.uniform(1.0, 4.5, nt), r.uniform(2.6, 4.6, nt)], 1))
        for i in range(5): self.tb["p"][i] = (self.kaefig[i][0], TY - 0.35 * self.kf[i][1]); self.tb["t"][i] = self.kf[i][0] + 0.3          # aus den fallenden Kaefigen
        self.tb_land = np.arange(nt) % 4 == 3                                 # jede vierte flattert nur kurz auf, landet auf dem Pflaster und trippelt davon
        self.tb["v"][self.tb_land] = np.stack([r.normal(0, 1.2, int(self.tb_land.sum())), r.uniform(1.6, 3.2, int(self.tb_land.sum())), r.uniform(2.4, 3.4, int(self.tb_land.sum()))], 1)
        self.m_tb = [R.mesh(KG.taube(flug=k / 6, col=(0.93, 0.93, 0.91))) for k in range(6)]; self.m_tbw = [R.mesh(KG.taube(walk=k / 6, col=(0.93, 0.93, 0.91))) for k in range(6)]
        # ---- Schafe und Rinder (Grundlage: KG.schaf / KG.rind, in Lupe UND grossem Bild dieselben): laufen vor ihm her aus dem Streifen in den Hof
        na = 19; rind = np.arange(na) < 3
        self.tier = dict(a=np.stack([r.uniform(133.5, 140.5, na), r.uniform(52.0, 53.3, na)], 1), b=np.stack([r.uniform(117.0, 133.5, na), r.uniform(54.5, 61.5, na)], 1), t=487.0 + r.uniform(0, 1.1, na),
                         d=r.uniform(2.4, 3.4, na), rind=rind, w=np.where(rind, self.ang + math.pi * r.integers(0, 2, na) + r.normal(0, 0.12, na), r.uniform(0, 6.283, na)))   # Rinder stehen laengs (nicht in die Kunden an den Tischen)
        for _ in range(40):                                                   # Start- und Zielplaetze: keine zwei Tiere ineinander
            for key, dmin in (("a", 1.15), ("b", 1.5)):
                q = self.tier[key]; dd = q[:, None] - q[None]; L = np.hypot(dd[..., 0], dd[..., 1]) + np.eye(na) * 9; sh = (dd / L[..., None] * np.maximum(0, dmin + 0.5 * (rind[:, None] | rind[None]) - L)[..., None] * 0.5).sum(1)
                q += sh; q[:, 1] = np.clip(q[:, 1], 52.0 if key == "a" else 54.0, 53.4 if key == "a" else 61.5)
                if key == "a": q[:, 0] = np.clip(q[:, 0], 132.5, 140.6)
        wol = [(0.90, 0.87, 0.79), (0.84, 0.80, 0.70), (0.93, 0.91, 0.85)]; rc = [(0.50, 0.34, 0.22), (0.40, 0.27, 0.18)]
        self.m_schaf = [[R.mesh(KG.schaf(walk=k / 8, wolle=c)) for k in range(8)] + [R.mesh(KG.schaf(wolle=c))] for c in wol]
        self.m_rind = [[R.mesh(KG.rind(walk=k / 8, col=c)) for k in range(8)] + [R.mesh(KG.rind(col=c))] for c in rc]
        # ---- Personen: Jesus, die Zwoelf, Kunden, Haendler. Alle Wege in Mauerkoordinaten (x entlang der Suedmauer, y Abstand von ihr);
        #      frei bleiben: Tische (y 48,5-49,3), Kaefige x 133-136 und 164-167, Pferch x 145-154 / y 53-60, Rinder x 155-161 / y 55-58,5.
        self.Jc = F(Ls / 2, 100.0); JcS = (Ls / 2, 100.0)                    # wo er im Hof steht und spricht (= W.jp; k07 schliesst hier an)
        c_, s_ = math.cos(Rs.a), math.sin(Rs.a); S_ = lambda p: ((p[0] - SW[0]) * c_ + (p[1] - SW[1]) * s_, -(p[0] - SW[0]) * s_ + (p[1] - SW[1]) * c_)
        j0 = S_(T.P(178, -72))
        self.jl = [(466.2, 471.3, [j0, (164.5, 63.0), (164.0, 54.0), (159.4, 50.9)]), (474.3, 475.1, [(159.4, 50.9), (156.4, 49.85)]), (478.0, 480.5, [(156.4, 49.85), (153.2, 49.85)]),
                   (482.3, 483.8, [(153.2, 49.85), (149.5, 50.45), (147.6, 50.4), (146.3, 49.85)]), (486.1, 490.4, [(146.3, 49.85), (144.3, 51.2), (142.0, 52.4)]),
                   (494.1, 498.6, [(142.0, 52.4), (141.8, 58.0), JcS])]
        self.zl = self.jl[:4] + [(495.0, 499.8, [(146.3, 49.85), (140.5, 50.6), (138.5, 53.5), (138.0, 61.0), JcS])]                       # die Zwoelf bleiben stehen, als er die Tiere treibt
        self.blick_k = ([465.5, 471.3, 474.3, 475.0, 477.9, 478.6, 480.4, 482.2, 482.7, 483.8, 486.0, 487.0, 490.5, 494.0, 498.0], [-110, -150, -150, -90, -90, -180, -90, -90, -180, -100, -100, -200, -210, -270, -300])
        self.zoff = np.stack([r.uniform(2.3, 4.0, 12), r.uniform(0.0, 2.0, 12)], 1)
        zo = np.stack([np.linspace(1.9, 5.6, 12)[r.permutation(12)], r.uniform(0.2, 3.3, 12)], 1)      # 6. Runde: lockerer (aus der Naehe standen sie ineinander) – mindestens 0,85 m Abstand
        for _ in range(200):
            dd = zo[:, None] - zo[None]; L = np.hypot(dd[..., 0], dd[..., 1]) + np.eye(12) * 9; zo += (dd / L[..., None] * np.maximum(0, 0.85 - L)[..., None] * 0.5).sum(1); zo[:, 0] = np.clip(zo[:, 0], 1.8, 6.2); zo[:, 1] = np.clip(zo[:, 1], 0.15, 3.5)
        self.zoff = zo; self.zlag = 0.15 + 0.07 * np.arange(12)
        self.zoff2 = np.stack([r.uniform(-2.4, 2.4, 12), r.uniform(1.3, 2.7, 12)], 1)                                         # im Hof stehen sie wieder dicht bei ihm
        # Kunden: (Platz, [Schreck: Zeit, wohin], Flucht: Zeit, Weg, m/s). Sie fliehen durch die Luecke westlich des Pferchs (x 144) an den Rand des Hofs und schauen von dort zu.
        gasse = lambda x0, y0, ziel, dx=0.0: [(x0, y0), (144.0 + dx, 51.0), (143.95 + dx, 53.4), (143.95 + dx, 60.6), ziel]      # dx = eigene Spur, damit niemand durch den anderen laeuft
        self.kd = [((155.6, 49.85), (474.5, (155.1, 51.6)), (478.1, [(155.1, 51.6), (154.6, 52.6), (154.6, 60.6), (153.4, 62.0)], 2.6)),
                   ((152.4, 49.85), None, (478.9, gasse(152.4, 50.5, (146.2, 62.3), -0.45), 3.4)), ((154.0, 49.85), None, (479.5, gasse(154.0, 50.5, (148.6, 61.9), 0.45), 3.4)),
                   ((150.4, 51.5), None, (478.5, gasse(150.4, 51.5, (145.2, 63.7), -0.15), 3.0)), ((149.5, 52.3), None, (479.2, gasse(149.5, 52.3, (147.6, 63.6), 0.2), 3.0)),
                   ((145.6, 49.9), (481.3, (145.3, 50.8)), (482.0, gasse(145.3, 50.8, (150.7, 62.1), -0.3), 3.4)), ((147.7, 49.9), (481.2, (147.6, 50.9)), (482.1, gasse(147.6, 50.9, (152.2, 63.3), -0.05), 3.4)),
                   ((141.9, 49.85), (483.9, (142.4, 50.6)), (484.5, gasse(142.4, 50.6, (143.6, 63.1), 0.4), 3.2)), ((140.6, 49.85), (484.0, (140.7, 50.6)), (484.9, gasse(140.7, 50.6, (139.8, 62.2), -0.4), 3.2)),
                   ((138.6, 49.85), (484.1, (138.7, 50.6)), (485.3, gasse(138.7, 50.6, (137.4, 63.2), 0.0), 3.2))]
        # Haendler: hinter ihren Tischen (Suedseite). (Platz, Schreck, Flucht, Haltung am Ende)
        self.hd = [((156.4, 47.85), (T1[0] + 0.25, (156.9, 46.9)), (478.4, [(156.9, 46.9), (158.4, 47.0)], 1.2), "bueck"),
                   ((153.2, 47.85), (T2[0] + 0.2, (153.0, 46.9)), (482.4, [(153.0, 46.9), (150.0, 46.2), (131.5, 46.2)], 3.4), "steh"),
                   ((146.9, 47.85), (484.0, (148.5, 47.15)), None, "arme"),
                   ((145.3, 47.85), (484.0, (144.9, 48.22)), (485.0, [(144.9, 48.22), (143.4, 46.9), (129.6, 47.3)], 3.0), "trag"),
                   ((141.2, 47.85), (487.6, (141.0, 47.2)), (489.4, [(141.0, 47.2), (133.0, 46.4), (127.4, 46.3)], 2.8), "steh"),
                   ((138.4, 47.85), (487.9, (138.2, 47.7)), (489.9, [(138.2, 47.7), (131.0, 47.9), (125.6, 47.7)], 2.8), "steh")]
        self._bahnen()
        # ---- Figuren fuer die Lupe (Holzspielzeug): Jesus in Stufen des Zorns, gehend, greifend; Pilger stehend, gehend, erschrocken
        JF = lambda **kw: R.mesh(KG.jesus_figur(**kw))
        self.m_js = [JF(zorn=z) for z in (0.0, 0.3, 0.6, 0.9)]
        self.g_j0 = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph), n=10); self.g_j9 = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph, zorn=0.9), n=10)
        self.m_jgreif = JF(zorn=0.9, reach=((0.44, 0.30, 0.82), (0.44, -0.30, 0.82)), lean=0.30); self.m_jhoch = JF(zorn=0.9, reach=((0.52, 0.30, 1.42), (0.52, -0.30, 1.42)), lean=0.10)
        self.m_jfeg = JF(zorn=0.9, reach=((0.50, 0.42, 0.95), (0.30, -0.55, 1.20)), lean=0.22); self.m_jruf = JF(zorn=0.9, arms=((2.5, 0.25), (0.25, 0.2)), nod=-0.15)
        def mit_strick(ph):                                                   # Joh 2,15: eine Geissel aus Stricken – nur ein duenner Strich in der rechten Hand
            g = KG.jesus_figur(walk=ph, zorn=0.9); h = np.asarray(g.hands[1]); st = Geo(); st.box((-0.011, -0.011, -0.62), (0.011, 0.011, 0.0), (0.50, 0.40, 0.26))
            innen.add(g, st, innen.tr(h[0], h[1], h[2]) @ innen.ry(-0.45)); return g
        self.g_jt = KG.Geher(Wt, mit_strick, n=10)
        self.m_jrede = JF(zorn=0.0, arms=((1.2, 0.5), (0.9, 0.7)))
        self.m_jspr = [JF(zorn=0.0, arms=((1.15 + 0.45 * math.sin(6.283 * k / 24), 0.55 + 0.25 * math.cos(6.283 * k / 24)), (0.85 + 0.40 * math.sin(6.283 * k / 24 + 2.1), 0.70)),
                          turn=0.38 * math.sin(6.283 * k / 24 + 0.6), nod=0.05 * math.sin(12.566 * k / 24)) for k in range(24)]   # er spricht: Arme und Kopf bewegen sich (24 Stufen)
        pal = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55)]; self.pal = np.array(pal)
        bart = (0.22, 0.17, 0.13); PF = lambda i, **kw: KG.gewandfigur(1.66 + 0.02 * i, pal[i], kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=bart, **kw)
        self.PF = PF; self._spuren()
        self.m_steh = [R.mesh(PF(i)) for i in range(4)]; self.m_arme = [R.mesh(PF(i, arms=((2.75, 0.45), (2.6, 0.55)), lean=-0.10)) for i in range(4)]
        self.m_bueck = [R.mesh(PF(i, lean=0.85, nod=0.3, reach=((0.62, 0.16, 0.12), (0.55, -0.20, 0.30)))) for i in range(4)]
        self.g_p = [KG.Geher(Wt, (lambda ph, i=i: PF(i, **({} if ph is None else dict(walk=ph)))), n=8, schritt=1.9) for i in range(4)]
        FR = lambda i, **kw: KG.pilger_figur(4 + i, h=1.64, frau=True, **kw)                                              # in der Menge auch Frauen
        self.g_m = self.g_p + [KG.Geher(Wt, (lambda ph, i=i: FR(i, **({} if ph is None else dict(walk=ph)))), n=8, schritt=1.7) for i in range(2)]
        self.m_hoer = [[self.m_steh[i], R.mesh(PF(i, nod=-0.10, turn=0.25)), R.mesh(PF(i, nod=-0.08, turn=-0.25, lean=0.06))] for i in range(4)] + [[R.mesh(FR(i)), R.mesh(FR(i, nod=-0.10, turn=0.2)), R.mesh(FR(i, turn=-0.2))] for i in range(2)]
        self.p_blau = KG.Punkte(Wt, 13, figur=True); self.p_hd = KG.Punkte(Wt, len(self.hd) + len(self.kd), figur=True)
        # ---- die Menge am Rand: kommt naeher (477-486), schreckt zurueck (491), macht ihm Platz, sammelt sich um ihn (erste ab 499, alle ab 519,7).
        #      ZIEL ist genau die Aufstellung, mit der k07 beginnt (dieselbe Formel wie k07_abend.py, Zeilen "Menge um ihn": Zufallsfolge 71,
        #      Scheibe 4-34 m um Jesus, Farben, Groessen, Lichter) – am Schnitt 531,6 springt nichts. Aendert k07 seine Menge, hier nachziehen.
        J = self.Jc; r7 = np.random.default_rng(71); n9 = 9000; rad = 4.0 + 66.0 * np.sqrt(np.arange(n9) / n9); w9 = r7.uniform(0, 6.283, n9)
        x = J[0] + rad * np.cos(w9); y = J[1] + rad * np.sin(w9); ys = -(x - SW[0]) * Rs.s + (y - SW[1]) * Rs.c; xl = x * T.c + y * T.s; yl = -x * T.s + y * T.c
        ok = (ys > 64) & ~((xl > -42) & (xl < 180) & (np.abs(yl) < 60)) & stadt.inpoly(x, y, stadt.PLATT) & (stadt.dist_linie(x, y, np.concatenate([stadt.PLATT, stadt.PLATT[:1]])) > 19)
        pal6 = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); mc = pal6[r7.integers(0, 6, int(ok.sum()))]
        mr = rad[ok]; k7 = mr < 33.97; self.gz = np.stack([x[ok][k7], y[ok][k7]], 1); mr = mr[k7]; self.g_c = mc[k7]; self.g_end = np.clip((34.0 - mr) / 3.0, 0, 1)
        # dazu ein dichter innerer Ring (3,4-9 m, 130 Menschen), der zu ihm draengt – k07 kennt ihn nicht, darum loest er sich im Schlussanflug wieder auf (g_end = 0)
        ni = 130; ri_ = np.sqrt(r.uniform(3.4 ** 2, 9.0 ** 2, ni)); wi = r.uniform(0, 6.283, ni); o_ = np.argsort(np.concatenate([mr, ri_]), kind="stable")
        self.gz = np.concatenate([self.gz, np.stack([J[0] + ri_ * np.cos(wi), J[1] + ri_ * np.sin(wi)], 1)])[o_]; self.g_c = np.concatenate([self.g_c, pal6[r.integers(0, 6, ni)]])[o_]
        self.g_end = np.concatenate([self.g_end, np.zeros(ni)])[o_]; mr = np.concatenate([mr, ri_])[o_]; n = len(mr); self.g_r = mr
        # gelockerte Aufstellung fuer die Lupe (niemand steht im anderen, niemand in den Zwoelf); erst im Schlussanflug (529,8-531,3) ruecken alle die letzten Zentimeter auf die k07-Plaetze
        from scipy.spatial import cKDTree
        z12 = np.stack(Rs.P(JcS[0] + self.zoff2[:, 0], JcS[1] + self.zoff2[:, 1]), 1); gt = self.gz.copy(); inn = mr < 21.0
        sv = S.volk[np.hypot(S.volk[:, 0] - J[0], S.volk[:, 1] - J[1]) < 23.0][:, :2]; z12 = np.concatenate([z12, sv])        # auch nicht in den stehenden Pilgern
        for _ in range(90):
            q = gt[inn]; tr = cKDTree(q); pr = tr.query_pairs(0.70, output_type="ndarray"); sh = np.zeros_like(q)
            if len(pr):
                dq = q[pr[:, 0]] - q[pr[:, 1]]; L = np.maximum(np.hypot(dq[:, 0], dq[:, 1]), 1e-4); m_ = (dq / L[:, None]) * ((0.70 - L) * 0.5)[:, None]; np.add.at(sh, pr[:, 0], m_); np.add.at(sh, pr[:, 1], -m_)
            dz = q[:, None] - z12[None]; Lz = np.maximum(np.hypot(dz[..., 0], dz[..., 1]), 1e-4); sh += (dz / Lz[..., None] * np.maximum(0, 0.78 - Lz)[..., None] * 0.6).sum(1)
            dj_ = q - J[:2]; Lj = np.maximum(np.hypot(dj_[:, 0], dj_[:, 1]), 1e-4); sh += dj_ / Lj[:, None] * np.maximum(0, 3.6 - Lj)[:, None]; gt[inn] = q + sh
        self.gt = gt
        # woher sie kommen: Plaetze im Hof (neben den stehenden Pilgern), bis rund doppelt so weit weg; Zuordnung nach Richtung und Abstand – die Wege kreuzen sich nicht
        v = S.volk + r.uniform(0.45, 0.9, S.volk.shape) * r.choice([-1, 1], S.volk.shape); ysv = -(v[:, 0] - SW[0]) * Rs.s + (v[:, 1] - SW[1]) * Rs.c; d = np.hypot(v[:, 0] - J[0], v[:, 1] - J[1])
        for Rh in (62.0, 75.0, 90.0, 105.0, 400.0):
            k = np.where((ysv > 63.0) & (d < Rh) & (d > 3.8))[0]
            if len(k) >= n: break
        k = r.choice(k, n, replace=False); gh = v[k]; KA = 40; oh = np.argsort(np.arctan2(gh[:, 1] - J[1], gh[:, 0] - J[0])); ot = np.argsort(np.arctan2(gt[:, 1] - J[1], gt[:, 0] - J[0])); self.gh = np.zeros((n, 2))
        for c_ in range(KA):
            ih = oh[c_ * n // KA:(c_ + 1) * n // KA]; it = ot[c_ * n // KA:(c_ + 1) * n // KA]
            self.gh[it[np.argsort(mr[it])]] = gh[ih[np.argsort(np.hypot(gh[ih, 0] - J[0], gh[ih, 1] - J[1]))]]
        rk = self.g_rk = np.clip((mr - 4.0) / 30.0, 0, 1); self.g_s = 519.7 + 2.4 * rk; self.g_d = 1.6 + np.minimum(np.hypot(*(self.gt - self.gh).T), 40.0) / 7.0
        fl = F(137.5, 60.0)[:2]; df = np.hypot(self.gh[:, 0] - fl[0], self.gh[:, 1] - fl[1]); self.g_fl = (self.gh - fl) / np.maximum(df, 1e-6)[:, None] * (np.clip(1 - df / 24.0, 0, 1) * 9.0)[:, None]
        self.g_ft = 490.8 + r.uniform(0, 0.8, n)
        nh = F(149.5, 56.0)[:2]; dn = np.hypot(self.gh[:, 0] - nh[0], self.gh[:, 1] - nh[1]); gy = -(self.gh[:, 0] - SW[0]) * Rs.s + (self.gh[:, 1] - SW[1]) * Rs.c           # Neugier: zum Rand hin
        zug = np.minimum(np.clip(1 - dn / 36.0, 0, 1) * 7.0, np.maximum(gy - 63.6, 0.0) * 1.6); self.g_nah = (nh - self.gh) / np.maximum(dn, 1e-6)[:, None] * zug[:, None]; self.g_nt = 477.2 + dn / 9.0 + r.uniform(0, 1.5, n)
        self.g_var = r.integers(0, 6, n); self.g_pose = r.integers(0, 3, n); self.g_dw = r.normal(0, 0.18, n)
        self.p_g = KG.Punkte(Wt, n, figur=True); self.p_gl = KG.Punkte(Wt, n)
        self.rand = None
        cap = []; mesh0 = R.mesh
        def mesh_cap(geo, *a_, **k_): cap.append(geo); return mesh0(geo, *a_, **k_)
        R.mesh = mesh_cap
        try: self.nahm = self._nahm(cap)
        finally: del R.mesh
        self._tiere_nah(cap)

        # ---- Kaiphas an der Treppenecke: Blick zu Jesus, dann hinauf zu den Soldaten auf der Koenigshalle hinter ihm
        dj = (self.Jc[:2] - np.array(kp[:2])); self.dj = dj = dj / np.linalg.norm(dj); self.az_j = math.degrees(math.atan2(dj[0], dj[1]))
        d_ = S.sold[:, :2] - np.array(kp[:2]); w_ = np.degrees(np.arctan2(d_[:, 0], d_[:, 1])); dw = np.abs((w_ - self.az_j + 180) % 360 - 180); far = np.hypot(d_[:, 0], d_[:, 1])
        self.sold_k = int(np.argmin(dw + np.where(far > 110, 0, 99))); sd = S.sold[self.sold_k]; self.sold_lab = (float(sd[0]), float(sd[1]), float(sd[2]) + 2.0)
        k2 = lambda q, z: np.array([q[0], q[1], z]); kq = np.array(kp[:2])
        so = np.array([-dj[1], dj[0]]); eyeV = k2(kq - dj * 30 + so * 34, kp[2] + 36.0); self.KV1 = von(eyeV, k2(kq + dj * 24, HOF + 2.0)); self.KV2 = von(eyeV + (0, 0, 4.0), 0.55 * k2(kq + dj * 45, HOF + 2.0) + 0.45 * np.array(self.sold_lab))
        self.KE = (kp[0], kp[1], kp[2] + 1.25, 6.8, Wt.kp_az - 28 + 360, 6.0, 38.0)                                              # Schlusskamera = Anfang von k07 (mit dem Hauptfaden abgestimmt)
        a_ = math.radians(Wt.kp_az); self.vorn = Wt.menge_um((kp[0] + 14 * math.sin(a_), kp[1] + 14 * math.cos(a_)), r_nah=24.0, r_frei=0.0, blick=Wt.jp, n_max=150)
        self.m_kpn = {}; self.um_k = Wt.menge_um((kp[0] + 6 * math.sin(a_), kp[1] + 6 * math.cos(a_)), r_nah=30.0, r_frei=0.0, blick=Wt.jp, n_max=260)   # Kaiphas-Lupe von vorn: auch neben und hinter ihm Figuren statt Kloetze
        # Lupe "die Menge um ihn": die stehenden Pilger nah bei ihm als Figuren (dieselben Plaetze wie die Kloetze im grossen Bild), dazu die Herandraengenden (self.menge)
        self.kreis = Wt.menge_um(tuple(self.Jc[:2]), r_nah=15.0, r_frei=3.0, n_max=400)
        self.E1 = self.au + np.array([15.0, 60.0, 150.0]); self.K5 = von(self.E1, self.Jc + (0, 0, 2)); self.K6 = (*(self.Jc + (0, 0, 2)), 300, 215, 57, 36)
        blase.EXTRA.setdefault("ausruf", _ausruf); blase.EXTRA.setdefault("muenzen", _muenzen)

    # ---------------------------------------------------------------------------------------------------
        self._markt()
    def _nahm(self, cap):
        Wt = self.W; F = self.F
        return Wt.menge_um(tuple(F(133.0, 68.0)[:2]), r_nah=32.0, r_frei=0.0, blick=tuple(F(150.0, 50.0)[:2]), n_max=240, rand=8.0,                # 6. Runde: Kamera nah an den Tischen – die Pilger ringsum als Figuren
                                frei=tuple((*F(x_, y_)[:2], 7.5) for x_ in np.arange(92.0, 180.1, 7.0) for y_ in (50.0, 58.0)))

    def _tiere_nah(self, cap):
        """Die Schafe und Rinder des Stadtmodells (Pferche neben den Tischen) sind Kloetze im Netz der Hofmenge. Fuer die Nahsicht werden die im
        Umkreis herausgeloest: als Kloetze schrumpfen sie beim Heranfahren, an ihrer Stelle wachsen KG.schaf / KG.rind (dieselben Orte)."""
        Wt = self.W; R = self.R; self.tn = None
        if not cap or isinstance(cap[0], Geo): return
        rec = []; t0 = stadt.tiere
        def t_rec(g, cx, cy, Z, ang, gross, *a_, **k_):
            n0 = len(g.data()); t0(g, cx, cy, Z, ang, gross, *a_, **k_); cx = np.atleast_1d(cx); rec.append((n0, len(g.data()), cx, np.atleast_1d(cy), np.broadcast_to(np.asarray(ang, float), cx.shape), float(gross)))
        stadt.tiere = t_rec
        try: gm = Geo(); stadt.markt(gm)
        finally: stadt.tiere = t0
        Dm = gm.data(); nM = len(Dm); arr = np.asarray(cap[0])
        if len(arr) < nM or not np.allclose(arr[-nM:, :3], Dm[:, :3], atol=1e-3): return
        from scipy.spatial import cKDTree
        mi = self.F(138.0, 52.0)[:2]; weg = np.zeros(len(arr), bool); T = []; off = len(arr) - nM
        for (n0, n1, cx, cy, ang, gross) in rec:
            nah = np.hypot(cx - mi[0], cy - mi[1]) < 56.0
            if not nah.any(): continue
            k = cKDTree(np.stack([cx, cy], 1)).query(Dm[n0:n1, :2])[1]; weg[off + n0:off + n1] = nah[k]; T += [(cx[i], cy[i], ang[i], gross > 1.5) for i in np.where(nah)[0]]
        if not weg.any(): return
        alt = self.nahm; neu = KG._Menge((R.mesh(arr[~weg]), alt[1], alt[2])); neu.klotz = alt.klotz; self.nahm = neu; self.m_tierk = R.mesh(arr[weg]); self.tn = T

    def _markt(self):
        """Marktvolk aus k03 (steht still, ein Netz). Bis zur Stadt-Totale (462,6) vollstaendig wie am Ende von k05; danach ohne alle, die dort stehen,
        wo k06 seine eigenen Figuren, Tische und Tiere bewegt (kein Doppel, niemand steht in Tieren oder im Fluchtweg)."""
        Wt = self.W; R = self.R; self.markt = K3.Marktvolk(Wt); v = self.markt.xy; zone = []
        for ta in np.arange(463.0, 531.7, 1.0): zone.append(np.asarray(self.ort(ta)[0])[:, :2])
        tr_ = self.tier
        for u in np.linspace(0, 1, 9): q = tr_["a"] + (tr_["b"] - tr_["a"]) * u; zone.append(np.stack(self.Rs.P(q[:, 0], q[:, 1]), 1))
        zone.append(np.array([self.F(x, TY, 0.0)[:2] for x in self.tx])); zone = np.concatenate(zone)
        d = np.sqrt(((v[:, None, :] - zone[None, ::2, :]) ** 2).sum(-1)).min(1); fl = np.array([self.F(x, y, 0)[:2] for x in np.arange(120.0, 160.1, 2.0) for y in np.arange(46.0, 64.1, 2.0)])
        d2 = np.sqrt(((v[:, None, :] - fl[None]) ** 2).sum(-1)).min(1); ok = (d > 3.2) & (d2 > 1.6); self.markt_n = (len(v), int(ok.sum()))
        self.markt_xy = v
        # 6. Runde: wer naeher als 48 m an den Tischen steht, wird beim Heranfahren zur Figur (dreht sich um, als es laut wird). Das Klotz-Netz wird dafuer
        # in "fern" und "nah" geteilt.
        mi = self.F(138.0, 52.0)[:2]; q = v[ok]; dn = np.hypot(q[:, 0] - mi[0], q[:, 1] - mi[1]); nh = dn < 52.0
        g = Geo(); stadt.figuren(g, q[~nh, 0], q[~nh, 1], np.full(int((~nh).sum()), HOF), np.random.default_rng(32)); self.m_markt2 = R.mesh(g)
        g = Geo(); stadt.figuren(g, q[nh, 0], q[nh, 1], np.full(int(nh.sum()), HOF), np.random.default_rng(34)); self.m_markt2n = R.mesh(g); rr = np.random.default_rng(33); n_ = int(nh.sum()); t1 = self.F(self.tx[0], TY)[:2]
        art = self.markt.art[ok][nh]; self.mk = dict(p=q[nh], c=rr.integers(0, 6, n_), pose=rr.integers(0, 3, n_), w0=np.where(art < 2, self.ang - math.pi / 2 + rr.normal(0, 0.3, n_), rr.uniform(0, 6.283, n_)),
                                                    t=476.4 + np.hypot(q[nh, 0] - t1[0], q[nh, 1] - t1[1]) / 14.0 + rr.uniform(0, 0.9, n_), dw=rr.normal(0, 0.15, n_))

    def _bahnen(self):
        """Alle Personen auf einem Zeitraster (0,05 s): Ort (Welt), Weglaenge (fuer den Schritt), Tempo, Laufrichtung."""
        tg = self.tg = np.arange(460.0, 533.0, 0.05); Rs = self.Rs
        def lauf(legs, ta):
            if ta <= legs[0][0]: return np.array(legs[0][2][0], float)
            for (t0, t1, P) in legs[::-1]:
                if ta >= t0: P = np.array(P, float); L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); return KG.auf_weg(P, L * ease(min(1.0, (ta - t0) / (t1 - t0))))[0][:2]
        def person(platz, schreck, flucht, ta):
            p = np.array(platz, float)
            if schreck is not None and ta > schreck[0]: p = p + (np.array(schreck[1]) - p) * ease(min(1.0, (ta - schreck[0]) / 0.5))
            if flucht is not None and ta > flucht[0]:
                P = np.array(flucht[1], float); L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); u = min(1.0, (ta - flucht[0]) / (L / flucht[2] * 1.25)); p = KG.auf_weg(P, L * (u * u * (3 - 2 * u)))[0][:2]
            return p
        J = np.array([lauf(self.jl, t) for t in tg]); Z = []
        for i in range(12):
            w = np.array([ease(ramp(t - self.zlag[i], 495.0, 499.8)) for t in tg])[:, None]
            Z.append(np.array([lauf(self.zl, t - self.zlag[i]) for t in tg]) + self.zoff[i] * (1 - w) + self.zoff2[i] * w)
        K = [np.array([person(a, b, c, t) for t in tg]) for (a, b, c) in self.kd]; H = [np.array([person(a, b, c, t) for t in tg]) for (a, b, c, _) in self.hd]
        self.bS = np.stack([J] + Z + K + H)                                    # (Personen, Zeit, 2) in Mauerkoordinaten
        px, py = Rs.P(self.bS[..., 0], self.bS[..., 1]); self.bW = np.stack([px, py], -1); d = np.diff(self.bW, axis=1); sp = np.linalg.norm(d, axis=2) / 0.05
        self.bL = np.concatenate([np.zeros((len(self.bW), 1)), np.cumsum(sp * 0.05, axis=1)], 1); k = np.ones(9) / 9
        dv = np.stack([np.stack([np.convolve(np.concatenate([d[i, :, j], d[i, -1:, j]]), k, "same") for j in range(2)], -1) for i in range(len(d))]); self.bV = np.linalg.norm(dv, axis=2) / 0.05; self.bA = np.arctan2(dv[..., 1], dv[..., 0])
        self.iz = slice(1, 13); self.ik = slice(13, 13 + len(self.kd)); self.ih = slice(13 + len(self.kd), 13 + len(self.kd) + len(self.hd))

    def ort(self, ta, sl=slice(None)):
        """(Ort, Weglaenge, Tempo, Laufrichtung) der Personen sl zur Zeit ta."""
        u = float(np.clip((ta - self.tg[0]) / 0.05, 0, len(self.tg) - 1.001)); i = int(u); f = u - i
        return self.bW[sl, i] * (1 - f) + self.bW[sl, i + 1] * f, self.bL[sl, i] * (1 - f) + self.bL[sl, i + 1] * f, self.bV[sl, i], self.bA[sl, i]

    def bg_ort(self, b, v):
        """Punkt auf dem Bogen b beim Anteil v (0..1) der Bogenlaenge, linear zwischen den Stuetzpunkten."""
        k = id(b)
        if k not in self._bgl: L = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(b, axis=0), axis=1))]); self._bgl[k] = L / L[-1]
        L = self._bgl[k]; return np.array([np.interp(v, L, b[:, i]) for i in range(3)])
    def jesus(self, ta): return self.ort(ta, slice(0, 1))[0][0]
    def richtung(self, ta): return self.ang + math.radians(float(np.interp(ta, *self.blick_k)))
    def zwoelf(self, ta): return self.ort(ta, self.iz)[0]

    def kipp(self, ta, t0, du):
        """Kippwinkel (8. Runde, ruckartig): Kante anheben (3,5 Grad) – halten – kurz ausholen (zurueck auf 1 Grad) – Stoss (KP_STOSS s bis 90 Grad,
        beginnt mit voller Geschwindigkeit und wird schneller) – Aufschlag bei t0 + du – zwei kurze Ruecksprunge (5 und 1,5 Grad)."""
        tau = ta - t0; tI = du
        if tau <= 0: return 0.0
        if tau < tI - KP_STOSS:
            th = 3.5 * ease(min(1.0, tau / KP_HEB)); return math.radians(th - 2.5 * ease(ramp(tau, tI - KP_AUS, tI - KP_STOSS - 0.02)))
        if tau < tI: s_ = (tau - (tI - KP_STOSS)) / KP_STOSS; return math.radians(1.0 + 89.0 * (0.30 * s_ + 0.70 * s_ ** 2.4))
        x = tau - tI; return math.pi / 2 - math.radians(10.0) * math.exp(-5.5 * x) * abs(math.sin(math.pi * x / 0.24))

    def rutsch(self, ta, t0, du, i):
        """Nach dem Aufschlag: der Tisch rutscht 14 cm weiter (von ihm weg) und dreht sich um ein paar Grad – (Weg in m, Drehung im Bogenmass)."""
        x = ta - (t0 + du)
        if x <= 0: return 0.0, math.radians((4.0, -3.0)[i % 2]) * max(0.0, 1.0 + x / KP_STOSS) ** 2
        k = 1.0 - math.exp(-x / 0.13); return 0.14 * k, math.radians((4.0, -3.0)[i % 2] + (5.0, -4.0)[i % 2] * k)

    def muenzen(self, ta):
        out = []
        for m in self.mz:
            tau = ta - m["t"]; k = tau > 0
            if not k.any(): continue
            tau = tau[k]; vz = m["vz"][k].copy(); z0 = np.full(len(tau), 0.82); z = np.zeros(len(tau)); rest = tau.copy()
            for _ in range(5):                                               # Wurf, dann Spruenge mit halber Kraft
                tf = (vz + np.sqrt(vz ** 2 + 19.6 * z0)) / 9.8; fl = rest < tf; z = np.where(fl & (rest >= 0), z0 + vz * rest - 4.9 * rest ** 2, z)
                rest = np.where(fl, -1.0, rest - tf); vz = 0.45 * np.sqrt(vz ** 2 + 19.6 * z0); z0 = np.zeros(len(tau))
            zc = (m["g"][k] * 613.0) % 1.0; tc = 0.45 + 1.5 * zc ** 2                                                        # 8. Runde: die meisten bleiben bald liegen, einige rollen lange nach (im Bogen)
            w_ = (1 - np.exp(-tau / tc)); d = m["v"][k] * (0.9 * (0.75 + 0.5 * zc) * w_)[:, None]; quer = (zc - 0.5) * 1.6 * w_ ** 2 * (zc > 0.55)
            fx = m["p"][k, 0] + d[:, 0] + quer * np.sign(m["v"][k, 1]); fy = m["p"][k, 1] + d[:, 1]; lim = 46.45 + 0.9 * ((m["g"][k] * 977.0) % 1.0); fy = np.where(fy < lim, lim + (lim - fy) * 0.3, fy)   # prallen an den Staenden ab (vorher lagen sie dort in einer Linie)
            px, py = self.Rs.P(fx, fy); out.append(np.stack([px, py, HOF + 0.05 + np.maximum(z, 0), m["g"][k]], 1))
        return np.concatenate(out) if out else np.zeros((0, 4))

    def zeug(self, ta, hell, lupe=False, a=0.0):
        """Tische, Geld, Hocker, Kaefige, Muenzen, Tauben, Tiere – im grossen Bild und in der Lupe gleich."""
        R = self.R; F = self.F; ng = a; a = self.ang
        for i, x in enumerate(self.tx):
            th = self.kipp(ta, *((T1, T2)[i])) if i < 2 else 0.0; ru, dr = self.rutsch(ta, *((T1, T2)[i]), i) if i < 2 else (0.0, 0.0); p = F(x, TY - ru, 0.05)
            M = innen.place(p[0], p[1], p[2], a) @ innen.tr(0, -0.42, 0) @ innen.rz(dr) @ innen.rx(th) @ innen.tr(0, 0.42, 0); R.draw(self.m_tisch, M=M)
            if th < 0.35: R.draw(self.m_geld, M=M)
            elif i < 2:                                                      # die Holzschale fliegt im Bogen davon, schlaegt auf, huepft einmal und rutscht aus (dreht sich dabei)
                t0_, du_ = (T1, T2)[i]; tl = t0_ + du_ - 0.75 * KP_STOSS; x_ = ta - tl; vy, vz, z0 = -3.4, 2.3, 1.05
                if x_ > 0:
                    tf = (vz + math.sqrt(vz * vz + 19.6 * z0)) / 9.8
                    if x_ < tf: z = z0 + vz * x_ - 4.9 * x_ * x_; y = vy * x_
                    else:
                        x2 = x_ - tf; v2 = 0.32 * math.sqrt(vz * vz + 19.6 * z0); t2 = 2 * v2 / 9.8; z = max(0.0, v2 * x2 - 4.9 * x2 * x2) if x2 < t2 else 0.0
                        y = vy * tf + 0.55 * vy * 0.35 * (1.0 - math.exp(-x2 / 0.35))
                    q = F(x + 0.46 + (0.5, -0.4)[i] * min(x_, 1.2), TY - 0.42 + y, 0.05 + z + 0.02)
                    R.draw(self.m_schale, M=innen.place(q[0], q[1], q[2], a + 5.0 * min(x_, tf + 0.5)) @ innen.rx(7.0 * min(x_, tf) if x_ < tf + 0.02 else 0.0))
        for x, y, t0 in self.hocker:
            x_ = float(np.clip((ta - t0) / 0.85, 0.0, 1.0)); u = 1.0 - (1.0 - x_) ** 2.6                                    # 8. Runde: weggefegt – sofort volle Fahrt, dann ausrutschen
            hop = 0.30 * math.sin(math.pi * min(1.0, x_ / 0.42)) if x_ < 0.42 else 0.09 * math.sin(math.pi * min(1.0, (x_ - 0.42) / 0.26)) if x_ < 0.68 else 0.0
            ku = min(1.0, x_ / 0.42); p = F(x - 1.2 * u, y + 1.6 * u, 0.24 - 0.03 * ku + hop); R.draw(self.m_hocker, M=innen.place(p[0], p[1], p[2], self.ang + 1.1 * u) @ innen.rx(-math.pi / 2 * ku))
        for k, ((x, lv), (t0, weit, dx)) in enumerate(zip(self.kaefig, self.kf)):
            if k == 5:                                                       # der gerettete Kaefig: bleibt stehen, bis Haendler 4 ihn packt (484,35-484,9), dann in dessen Haenden
                p = F(x, TY, 0.25); g_ = ease(ramp(ta, 484.4, 484.95)); q = self._trag if (g_ > 0 and getattr(self, "_trag", None) is not None) else None
                if q is None: q = (self.ort(ta, slice(self.ih.start + 3, self.ih.start + 4))[0][0].tolist() + [HOF + 0.95], a) if g_ > 0 else (p, a)     # fern: am Ort des Haendlers
                pq = np.asarray(p) + (np.asarray(q[0]) - np.asarray(p)) * g_; R.draw(self.m_kaefig, M=innen.place(pq[0], pq[1], pq[2], a + ((q[1] - a + math.pi) % (2 * math.pi) - math.pi) * g_)); continue
            u = min(1.0, max(0.0, (ta - t0) / 0.85)); zi = 0.25 + 0.42 * lv; zf = 0.25 if lv else 0.31; th = (math.pi if lv else math.pi / 2) * u
            p = F(x + dx * u, TY - weit * u ** 0.8, zi + (zf - zi) * u ** 2 + 0.22 * math.sin(math.pi * u) * (1 - u)); R.draw(self.m_kaefig if (k < 5 and ta < self.tb["t"][k]) else self.m_kaefig0, M=innen.place(p[0], p[1], p[2], a) @ innen.rx(th))
        mz = self.muenzen(ta)
        if len(mz): self.p_mzn.draw(mz[:, :3], mz[:, 3] * (0.6 if lupe else 1.5 - 1.0 * ng), (1.0, 0.84, 0.42), emis=0.25 if lupe else 1.0 - 0.7 * ng)
        tau = ta - self.tb["t"]; gr = 1.0 if lupe else 2.6 - 1.3 * ng         # Tauben (KG.taube): fliegen aus den Kaefigen auf, im Bogen davon; fern groesser gezeichnet, damit man sie sieht
        for i in np.where((tau > 0) & (tau < 9.0))[0]:
            tt = tau[i]; vx, vy, vz = self.tb["v"][i]
            if self.tb_land[i]:                                              # kurzer Bogen, landet, trippelt weiter
                T_ = 1.5; u = min(tt / T_, 1.0); q = self.tb["p"][i] + np.array([vx, vy]) * (T_ * u + 0.28 * max(0.0, tt - T_)); px, py = self.Rs.P(q[0], q[1]); w = self.ang + math.atan2(vy, vx)
                f = min(1.0, tt / 0.25) * (1 - ramp(tt, 8.0, 9.0)) * gr; z = 0.7 * (1 - u) + 4.0 * vz * 0.25 * u * (1 - u)
                m = self.m_tb[int((tt * 5.0 + i * 0.37) % 1.0 * 6) % 6] if (u < 1.0) else self.m_tbw[int((tt * 2.6 + i * 0.37) % 1.0 * 6) % 6]
                R.draw(m, M=innen.place(px, py, HOF + 0.03 + z, w) @ innen.sc(f, f, f)); continue
            if tt > 4.5: continue
            q = self.tb["p"][i] + np.array([vx, vy]) * tt + np.array([math.sin(tt * 3 + i) * 0.4, 0.0]); px, py = self.Rs.P(q[0], q[1])
            w = self.ang + math.atan2(vy, vx + 1.2 * math.cos(tt * 3 + i)); f = min(1.0, tt / 0.25) * (1 - ramp(tt, 3.7, 4.5)) * gr
            R.draw(self.m_tb[int((tt * 5.0 + i * 0.37) % 1.0 * 6) % 6], M=innen.place(px, py, HOF + 0.8 + vz * tt, w) @ innen.sc(f, f, f))
        tr_ = self.tier; u = np.clip((ta - tr_["t"]) / tr_["d"], 0, 1); u = 1 - (1 - u) ** 2.2; q = tr_["a"] + (tr_["b"] - tr_["a"]) * u[:, None]; px, py = self.Rs.P(q[:, 0], q[:, 1])
        w0 = self.ang + np.arctan2(tr_["b"][:, 1] - tr_["a"][:, 1], tr_["b"][:, 0] - tr_["a"][:, 0]); weit = np.hypot(*(tr_["b"] - tr_["a"]).T)
        for i in range(len(u)):                                               # Schafe und Rinder (KG.schaf / KG.rind): scheuen auf, laufen vor ihm weg, bleiben im Hof stehen
            dr = ease(ramp(ta, tr_["t"][i] - 0.5, tr_["t"][i])); w = tr_["w"][i] + ((w0[i] - tr_["w"][i] + math.pi) % (2 * math.pi) - math.pi) * dr; lf = 0 < u[i] < 0.985
            M_ = (self.m_rind[i % 2] if tr_["rind"][i] else self.m_schaf[i % 3]); R.draw(M_[int((u[i] * weit[i] / (1.5 if tr_["rind"][i] else 0.85)) % 1.0 * 8) % 8 if lf else 8], M=innen.place(px[i], py[i], HOF + 0.03, w))

    # ---------------------------------------------------------------- 6. Runde: Darsteller mit stufenlosen Haltungen (jedes Bild neu gebaut)
    def _spuren(self):
        """Haltungs-Spuren aller 29 Personen: Schluesselhaltungen ueber der Zeit (Haende im Koerpersystem: x vorn, y links, z hoch; Neigung, Nicken,
        Kopfdrehung, 'halt' = Haltung auch im Gehen behalten). Dazwischen wird gleitend gemischt – keine Posenspruenge."""
        N = (0.09, 0.24, 0.76, 0.09, -0.24, 0.76, 0.0, 0.0, 0.0, 0.0)
        def P_(l=None, r=None, lean=0.0, nod=0.0, turn=0.0, halt=1.0): return (*(l or N[0:3]), *(r or N[3:6]), lean, nod, turn, halt)
        def kante(ta_, t0, du, lean, nod=0.15):                              # Haende an der Tischkante zur Zeit ta_ (sie folgen ihr, solange die Arme reichen)
            th = self.kipp(ta_, t0, du); y = 0.84 * math.cos(th) - 0.80 * math.sin(th); z = 0.84 * math.sin(th) + 0.80 * math.cos(th)
            x = min(49.85 - (TY - 0.42 + y), 0.82); return P_((x + 0.02, 0.32, z + 0.02), (x + 0.02, -0.32, z + 0.02), lean=lean, nod=nod)
        G = P_((0.50, 0.32, 0.84), (0.50, -0.32, 0.84), lean=0.30, nod=0.18); SH = P_((0.70, 0.30, 1.32), (0.70, -0.30, 1.32), lean=0.40, nod=0.05)
        K = [(460.0, N), (471.2, N), (472.3, P_(turn=0.55, halt=0)), (473.3, P_(turn=-0.55, halt=0)), (474.2, N), (474.9, N)]
        for n_, (t0, du) in enumerate((T1, T2)):                              # 8. Runde: packen – anheben – AUSHOLEN (Oberkoerper zurueck) – STOSS (Arme schnellen vor und hoch) – nachfedern
            tI = t0 + du; ts = tI - KP_STOSS
            K += [(t0 - 0.14, G)] + [(t_, kante(t_, t0, du, 0.30)) for t_ in (t0, t0 + 0.15, t0 + KP_HEB)] + [(tI - KP_AUS - 0.05, kante(tI - KP_AUS - 0.05, t0, du, 0.34)),
                  (ts - 0.02, kante(ts - 0.02, t0, du, 0.12, nod=0.02)),                                                   # ausgeholt: Haende an der Kante, Oberkoerper zurueckgenommen
                  (ts + 0.10, kante(ts + 0.10, t0, du, 0.46)), (ts + 0.19, kante(ts + 0.19, t0, du, 0.60)),                # Stoss: er wirft sich hinein
                  (ts + 0.28, P_((0.80, 0.30, 1.30), (0.80, -0.30, 1.30), lean=0.62, nod=0.02)), (tI - 0.02, P_((0.74, 0.31, 1.46), (0.74, -0.31, 1.46), lean=0.50, nod=-0.05)),   # Arme schnellen durch, der Tisch ist weg
                  (tI + 0.14, P_((0.52, 0.33, 1.20), (0.52, -0.33, 1.20), lean=0.20, nod=0.0)), (tI + 0.30, P_((0.44, 0.31, 1.02), (0.44, -0.31, 1.02), lean=0.26, nod=0.08)),      # faengt sich: zurueck, wieder vor
                  (tI + (0.75, 0.42)[n_], N)]
            if n_ == 0: K += [(479.9, N)]
        WI = P_((0.35, 0.30, 0.95), (0.12, -0.52, 1.05), lean=0.12, turn=0.15); SW = P_((0.30, 0.34, 0.95), (0.58, 0.08, 0.72), lean=0.30, nod=0.2)      # ausholen / fegen (Hocker)
        K += [(482.42, WI), (482.66, WI), (482.78, SW), (482.94, SW), (483.10, WI), (483.22, WI), (483.33, SW), (483.48, SW), (483.62, P_((0.40, 0.33, 0.75), (0.40, -0.33, 0.75), lean=0.30, nod=0.2)),
              (483.9, P_((0.50, 0.35, 0.62), (0.50, -0.35, 0.62), lean=0.45, nod=0.25)), (484.25, P_((0.72, 0.30, 0.78), (0.72, -0.30, 0.78), lean=0.50, nod=0.15)),   # die Kaefige: packen, stossen
              (484.6, P_((0.38, 0.33, 0.72), (0.38, -0.33, 0.72), lean=0.32, nod=0.2)), (484.95, P_((0.72, 0.28, 0.80), (0.72, -0.28, 0.80), lean=0.48)), (485.5, N), (485.9, N)]
        UP = P_((0.30, 0.28, 1.00), (0.10, -0.38, 1.78), lean=0.04); DN = P_((0.32, 0.28, 1.00), (0.62, -0.22, 1.05), lean=0.22, nod=0.1)             # Geissel aus Stricken: ausholen / schlagen (in die Luft, hinter den Tieren)
        for t_ in (486.3, 487.4, 488.5, 489.6): K += [(t_, UP), (t_ + 0.45, DN)]
        K += [(490.6, P_(r=(0.30, -0.30, 0.95))), (491.1, P_((0.25, 0.32, 1.80), (0.22, -0.30, 0.92), nod=-0.12)), (493.8, P_((0.25, 0.32, 1.80), (0.22, -0.30, 0.92), nod=-0.12)), (494.4, N), (498.7, N),
              (499.3, P_((0.45, 0.38, 1.25), (0.45, -0.38, 1.15))), (540.0, P_((0.45, 0.38, 1.25), (0.45, -0.38, 1.15)))]
        sp = [K]
        ST = P_((0.26, 0.16, 1.30), (0.26, -0.16, 1.30), lean=-0.05); ZG = P_(r=(0.62, -0.12, 1.38)); KO = P_((0.14, 0.17, 1.60), (0.14, -0.17, 1.60), nod=0.1)   # staunen / zeigen / Haende ueber dem Kopf
        KL = P_((0.30, 0.55, 1.05), (0.30, -0.55, 1.05), nod=-0.05); AR = P_((0.22, 0.36, 1.58), (0.22, -0.36, 1.58), lean=-0.10, nod=-0.05); SC = P_((0.28, 0.30, 1.32), (0.28, -0.30, 1.32), lean=-0.12)
        HB = P_((0.40, 0.20, 0.70), (0.40, -0.20, 0.70), lean=0.45, nod=0.2); B1 = P_((0.62, 0.16, 0.12), (0.55, -0.20, 0.30), lean=0.85, nod=0.3); B2 = P_((0.52, 0.22, 0.30), (0.64, -0.14, 0.12), lean=0.85, nod=0.3)
        for i in range(12):                                                  # die Zwoelf: schauen zu, einige fahren zusammen, drehen den Kopf zum Nachbarn, zeigen auf die Tiere
            K = [(460.0, N)]
            if i % 3 == 0: K += [(476.6 + 0.05 * i, N), (477.0 + 0.05 * i, ST), (478.6, ST), (479.3, N), (481.9, N), (482.3 + 0.04 * i, ST), (483.6, ST), (484.3, N)]
            elif i % 4 == 1: K += [(477.4, N), (477.9, P_(turn=0.6, halt=0)), (479.0, P_(turn=0.6, halt=0)), (479.6, N), (484.6, N), (485.1, P_(turn=-0.5, halt=0)), (486.0, P_(turn=-0.5, halt=0)), (486.6, N)]
            elif i % 4 == 3: K += [(487.4, N), (488.0, ZG), (489.6, ZG), (490.3, N)]
            sp.append(K + [(540.0, N)])
        KF = P_(r=(0.42, -0.12, 0.98), lean=0.08, nod=0.2)                    # Kunde: Hand mit der Muenze ueber dem Tisch
        for i, (pl, sch, fl) in enumerate(self.kd):
            ts = sch[0] if sch else fl[0]; Pf = np.array(fl[1], float); an = fl[0] + np.linalg.norm(np.diff(Pf, axis=0), axis=1).sum() / fl[2] * 1.25; k0 = KF if pl[1] < 50.2 else N
            K = [(460.0, k0), (ts - 0.05, k0), (ts + 0.3, SC)] + ([(fl[0], SC)] if fl[0] > ts + 0.35 else []) + [(max(fl[0], ts + 0.3) + 0.55, N), (an, N), (an + 0.7, (ZG, KO, N, ST)[i % 4]), (540.0, (ZG, KO, N, ST)[i % 4])]
            sp.append(K)
        CO = P_((0.42, 0.16, 0.92), (0.42, -0.16, 0.92), lean=0.15, nod=0.25)  # Haendler: zaehlt Muenzen auf dem Tisch
        self.an_h = []
        for i, (pl, sch, fl, ende) in enumerate(self.hd):
            an = None if fl is None else fl[0] + np.linalg.norm(np.diff(np.array(fl[1], float), axis=0), axis=1).sum() / fl[2] * 1.25; self.an_h.append(an)
            K = [(460.0, CO), (sch[0] - 0.2, CO)]
            if ende == "trag": K += [(sch[0] + 0.4, P_((0.55, 0.20, 0.50), (0.55, -0.20, 0.50), lean=0.55, nod=0.2)), (484.95, P_((0.40, 0.18, 1.02), (0.40, -0.18, 1.02))), (540.0, P_((0.40, 0.18, 1.02), (0.40, -0.18, 1.02)))]
            elif ende == "arme": K += [(sch[0] + 0.15, AR), (485.4, AR), (486.0, KO), (488.6, KO), (489.4, KL), (540.0, KL)]
            elif ende == "bueck":                                            # sammelt Muenzen: bueckt sich, richtet sich halb auf, bueckt sich wieder
                K += [(sch[0] + 0.15, AR), (fl[0], AR), (fl[0] + 0.5, HB), (an, HB)]
                for c in range(12): K += [(an + 1.9 * c + 0.5, (B1, B2)[c % 2]), (an + 1.9 * c + 1.2, (B1, B2)[c % 2]), (an + 1.9 * c + 1.7, HB)]
                K += [(540.0, HB)]
            else: K += [(sch[0] + 0.15, AR), (fl[0], AR), (fl[0] + 0.5, N), (an, N), (an + 0.7, (KO, KL)[i % 2]), (540.0, (KO, KL)[i % 2])]
            sp.append(K)
        self.sp = []
        for K in sp:
            K = sorted(K, key=lambda k: k[0]); T = np.array([k[0] for k in K]); T = np.maximum.accumulate(T + 1e-4 * np.arange(len(T))); self.sp.append((T, np.array([k[1] for k in K], float)))
        # Haende im Gehen (Armschwung) je Figurentyp und Phase: damit mischt die Haltung gleitend in den Schritt
        fn = [lambda **kw: KG.jesus_figur(**kw)] + [(lambda i=i, **kw: self.PF(i, **kw)) for i in range(4)]; self.fn = fn
        self.wh = [np.array([np.array(f(walk=k / 16).hands) for k in range(16)]) for f in fn]

    def haltung(self, n, ta):
        T, V = self.sp[n]; k = 1.0 - 0.72 * pulse(ta, 475.0, 485.6, 0.5, 0.5) if n == 0 else 1.0     # 8. Runde: beim Umwerfen wird seine Haltung kaum noch geglaettet (Rucke bleiben Rucke)
        ts = ta + k * np.array([-0.14, -0.07, 0.0, 0.07, 0.14]); return np.array([np.interp(ts, T, V[:, j]).mean() for j in range(V.shape[1])])

    @staticmethod
    def _wmix(a, b, w): return a + ((b - a + math.pi) % (2 * math.pi) - math.pi) * w

    def darsteller(self, ta, a):
        """Baut fuer dieses Bild alle 29 Personen (Jesus, die Zwoelf, 10 Kunden, 6 Haendler) als Figuren: Ort und Richtung aus den Bahnen,
        Haltung aus den Spuren, Schritt aus der Weglaenge. Gibt [(Netz, M)] zurueck; merkt sich Geissel und getragenen Kaefig."""
        R = self.R
        for m in getattr(self, "_tmp", []):                                  # Netze des vorigen Bilds freigeben
            vbo = R._vbo.pop(id(m[0]), None); m[0].release()
            if vbo is not None: vbo.release()
        self._tmp = []; self._akt = []; self._strick = None; self._trag = None
        if a <= 0.01: return
        P, Lw, V, A = self.ort(ta); u_ = float(np.clip((ta - self.tg[0]) / 0.05, 0, len(self.tg) - 1.001)); i_ = int(u_); V = self.bV[:, i_] * (1 - (u_ - i_)) + self.bV[:, i_ + 1] * (u_ - i_)
        j = P[0]; Z = HOF + 0.03; nk = len(self.kd); S_ = None if a > 0.995 else innen.sc(1, 1, a)
        for n in range(len(P)):
            h = self.haltung(n, ta); zu = math.atan2(j[1] - P[n, 1], j[0] - P[n, 0]); wg = float(np.clip((V[n] - 0.15) / 0.5, 0, 1)); wg = wg * wg * (3 - 2 * wg); wy = wg; kw = {}
            if n == 0: typ = 0; yaw0 = self.richtung(ta); sch = 1.4; kw = dict(zorn=0.6 * ramp(ta, 471.6, 474.2) * (1 - 0.8 * ease(ramp(ta, 494.5, 498.6))))
            else:
                typ = 1 + (n * 3 + 1) % 4; sch = 1.9; yaw0 = zu
                if 13 <= n < 13 + nk:
                    pl, sc_, fl = self.kd[n - 13]; ts = sc_[0] if sc_ else fl[0]; yaw0 = self._wmix(self.ang - math.pi / 2 if pl[1] < 50.2 else self.ang + 2.6, zu, ease(ramp(ta, ts - 0.15, ts + 0.35)))
                    wy = wg * ease(ramp(ta, fl[0], fl[0] + 0.45))            # beim Zurueckschrecken geht er rueckwaerts (Blick bleibt bei Jesus), erst auf der Flucht dreht er sich um
                elif n >= 13 + nk:
                    k = n - 13 - nk; pl, sc_, fl, ende = self.hd[k]; an = self.an_h[k]
                    yaw0 = self._wmix(self.ang + math.pi / 2, zu, 0.0 if ende == "trag" else ease(ramp(ta, sc_[0] - 1.2, sc_[0] - 0.5)))
                    if ende == "bueck": yaw0 = self._wmix(yaw0, self.ang + math.pi * 1.08 + 0.5 * math.sin(0.55 * (ta - an)), ease(ramp(ta, an - 0.3, an + 0.5)))
                    elif an is not None: yaw0 = self._wmix(yaw0, zu, ease(ramp(ta, an - 0.2, an + 0.6)))
                    wy = wg * (ease(ramp(ta, fl[0], fl[0] + 0.45)) if fl is not None else 0.0)
                    if ta < sc_[0] - 0.2: h[0] += 0.05 * math.sin(3.1 * ta + n); h[3] += 0.05 * math.sin(2.3 * ta + 2 * n)       # zaehlt Muenzen
            ph = (Lw[n] / sch) % 1.0; phn = round(ph * 2) / 2; ph = (phn + (ph - phn) * wg) % 1.0                                 # beim Anhalten laeuft der Schritt in die Standphase aus
            wh = self.wh[typ]; f_ = ph * 16; k0 = int(f_) % 16; hw = wh[k0] * (1 - (f_ - int(f_))) + wh[(k0 + 1) % 16] * (f_ - int(f_))
            wp = 1.0 - wg * (1.0 - float(np.clip(h[9], 0, 1)))               # Gewicht der Haltung gegen den Armschwung
            l = hw[0] * (1 - wp) + h[0:3] * wp; r_ = hw[1] * (1 - wp) + h[3:6] * wp
            g = self.fn[typ](reach=(tuple(l), tuple(r_)), lean=float(h[6]) * (1 - 0.5 * wg), nod=float(h[7]) + (0.02 * math.sin(1.3 * ta + n) if n else 0.0), turn=float(h[8]), **({"walk": ph} if wg > 0.02 else {}), **kw)
            yaw = self._wmix(yaw0, A[n], wy); M = innen.place(P[n, 0], P[n, 1], Z, yaw); m = R.mesh(g); self._tmp.append(m); self._akt.append((m, M if S_ is None else M @ S_))
            if n == 0: self._strick = (M, np.array(g.hands[1], float))
            if n >= 13 + nk and self.hd[n - 13 - nk][3] == "trag":
                c = M @ np.array([*(0.5 * (np.array(g.hands[0]) + np.array(g.hands[1])) + (0.10, 0.0, 0.0)), 1.0]); self._trag = (c[:3], yaw)

    def figuren(self, ta, lupe, camdist=85.0, a=0.0):
        """Die 29 Personen: nah (Anteil a) als Figuren aus darsteller(), fern als Klotzfiguren und blaue Marke; dazwischen wachsen/schrumpfen sie."""
        R = self.R; P = self.ort(ta)[0]; j = P[0]; Z = HOF + 0.03
        for m, M in getattr(self, "_akt", []): R.draw(m, M=M)
        if a > 0.01 and self._strick is not None:                            # Joh 2,15: Geissel aus Stricken in der rechten Hand – drei duenne Stricke, die der Hand nachschwingen
            f = ease(ramp(ta, 485.6, 486.2)) * (1 - ease(ramp(ta, 493.6, 494.4))) * a
            if f > 0.01:
                M, h = self._strick; hv = (self.haltung(0, ta)[3:6] - self.haltung(0, ta - 0.16)[3:6]) / 0.16
                for k in range(3):
                    d = np.array([-0.30 * hv[0] + 0.10, -0.30 * hv[1] + 0.05 * (k - 1), -0.30 * hv[2] - 1.0]); d /= np.linalg.norm(d); e1 = np.cross(d, (0.0, 1.0, 0.03)); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
                    B = np.eye(4); B[:3, 0] = e1 * 0.022; B[:3, 1] = e2 * 0.022; B[:3, 2] = d * (0.72 + 0.06 * k) * f; B[:3, 3] = h + (0.0, 0.012 * (k - 1), -0.03); R.draw(self.m_stab, M=M @ B)
        b = (1.0 - a) * ramp(ta, 464.6, 465.4)
        if b <= 0.01: return
        Pz = np.concatenate([P, np.full((len(P), 1), Z)], 1); gr = np.concatenate([[1.3], np.full(12, 1.12)]) * b
        self.p_blau.draw(Pz[:13], gr, np.concatenate([[[0.30, 0.52, 1.0]], np.tile([[0.50, 0.66, 0.95]], (12, 1))]), emis=1.0)
        s = float(np.clip(camdist / 75.0, 0.5, 3.2)) * b; self.W.marke((j[0], j[1], HOF + 2.5 + 0.6 * s), s, KG.BLAU, emis=0.3)
        self.p_hd.draw(Pz[13:], 1.12 * b, self.pal[[(i * 3 + 1) % 4 for i in range(13, len(P))]])

    def menge_orte(self, ta):
        """Orte der Menge (n, 2), Anteil des Sammelns u, Groessenfaktor."""
        fl = np.array([ease((ta - t) / 1.6) for t in self.g_ft])[:, None]; u = np.clip((ta - self.g_s) / self.g_d, 0, 1); u = u * u * (3 - 2 * u)
        v0 = np.clip((ta - 499.0 - 14.0 * self.g_rk) / 3.0, 0, 1) * (self.g_rk < 0.22); u = np.maximum(u, 0.45 * v0 * v0 * (3 - 2 * v0))             # die Naechsten ruecken schon bei seinem Ruf heran
        nah = np.clip((ta - self.g_nt) / 4.0, 0, 1); nah = (nah * nah * (3 - 2 * nah))[:, None]
        h = self.gh + self.g_nah * nah * (1 - 0.6 * fl) + self.g_fl * fl; P = h + (self.gt - h) * u[:, None]
        if 493.5 < ta < 520.0:                                               # sie machen ihm Platz, wenn er durch die Menge geht
            j = self.jesus(ta); dq = P - j; dn = np.maximum(np.hypot(dq[:, 0], dq[:, 1]), 1e-6); P = P + dq / dn[:, None] * np.maximum(0.0, 3.4 - dn)[:, None] * (1 - ramp(ta, 518.0, 520.0))
        e = ease(ramp(ta, 529.8, 531.3)); P = P + (self.gz - self.gt) * e    # Schlussanflug: auf die Plaetze und Groessen, mit denen k07 beginnt
        return P, u, (1.0 + (self.g_end - 1.0) * e) * ease(ramp(ta, 461.4, 464.6))   # am Anfang gibt es sie noch nicht (Bild wie Ende k05); sie wachsen in der Stadt-Totale (Kamera 1 km weit weg)

    def menge(self, ta, lupe=False, nah=None):
        """Die Menge, die sich um ihn sammelt. Grosses Bild: Klotzfiguren + Lichter. Lupe: DIESELBEN Orte – nah bei ihm als Figuren (gehen heran, stehen,
        schauen zu ihm), weiter weg als Kloetze; der Wechsel ist weich (Band 12-14 m)."""
        P, u, gro = self.menge_orte(ta); Z = HOF + 0.02; R = self.R; Pz = np.concatenate([P, np.full((len(P), 1), Z)], 1)
        if nah is not None and nah[0] > 0.01:                                # 6. Runde: Kamera nah an den Tischen – die Neugierigen am Rand als Figuren (dieselben Orte), Blick zu ihm
            an, mi, rad, bl = nah; d = np.hypot(P[:, 0] - mi[0], P[:, 1] - mi[1]); f = np.clip((rad - d) / 4.0, 0, 1) * an * (gro > 0.5)
        else: f = np.zeros(len(P)); bl = self.Jc
        if not lupe:
            self.p_g.draw(Pz, 1.12 * gro * (1 - f), self.g_c); self._mfig(ta, P, f, bl)
            e = ease(ramp(ta, 529.8, 531.3)); li = np.where(np.arange(len(u)) % 2 == 0, 1.0, e) * (u > 0.97)      # Lichter: erst jeder Zweite, am Schluss alle (wie k07)
            k = li > 0.01
            if k.any(): L = Pz[k].copy(); L[:, 2] = HOF + 2.05; self.p_gl.draw(L, 0.26 * (gro * li)[k], BERN, emis=0.35 - 0.1575 * e)
            return
        d = np.hypot(P[:, 0] - self.Jc[0], P[:, 1] - self.Jc[1]); f = np.clip((14.0 - d) / 2.0, 0, 1); self.p_g.draw(Pz, 1.12 * gro * (1 - f), self.g_c); self._mfig(ta, P, f, self.Jc)

    def _mfig(self, ta, P, f, bl):
        R = self.R; k = np.where(f > 0.02)[0]
        if not len(k): return
        P0 = self.menge_orte(ta - 0.1)[0]; V = (P - P0) / 0.1; sp = np.hypot(V[:, 0], V[:, 1])
        for i in k:
            c = int(self.g_var[i]); S_ = None if f[i] > 0.99 else innen.sc(1, 1, float(f[i])); zu = math.atan2(bl[1] - P[i, 1], bl[0] - P[i, 0]) + self.g_dw[i]
            if sp[i] > 0.45: w = self._wmix(zu, math.atan2(V[i, 1], V[i, 0]), float(np.clip((sp[i] - 0.45) / 0.5, 0, 1))); m = self.g_m[c]; m = m.m[int((np.hypot(*(P[i] - self.gh[i])) / m.schritt) % 1.0 * m.n) % m.n]
            else: w = zu; m = self.m_hoer[c][int(self.g_pose[i])]
            M = innen.place(P[i, 0], P[i, 1], HOF + 0.03, w); R.draw(m, M=M if S_ is None else M @ S_)

    def nahcam(self, ta):
        """6. Runde: die Kamera steht nah an den Tischen (wie vorher nur die Lupe) und folgt ihm weich: von Osten gesehen (wie die Lupe der 3. Runde): er arbeitet sich nach Westen vor,
        die Tiere laufen vor ihm her von uns weg; rechts der Hof mit der Menge, links die Staende."""
        i0 = int(np.clip((ta - self.tg[0]) / 0.05, 0, len(self.tg) - 1)); f = self.bS[0, max(0, i0 - 30):i0 + 31].mean(0); pt = ease(ramp(ta, 485.6, 488.0))
        p = self.F(f[0] - 0.8 - 2.6 * pt, f[1] + 2.2 + 1.2 * pt, 1.0); return (*p, NDIST + 5.0 * pt, NAZ - 7 * ramp(ta, 474.0, 492.0), NEL, 36)

    def kamera(self, ta):
        F = self.F; S1 = F(154.5, 50.0, 1.0); Jz = self.Jc + (0, 0, 2); m = F(146.5, 50.6, 1.0)
        keys = [(454.1, (70, -80, 40, 430, 268, 40, 36)), (459.8, (60, -92, 40, 455, 266, 40, 36)), (463.4, (-130, -240, 40, 1080, 258, 36, 35)), (465.3, (-124, -234, 40, 1050, 257, 36, 35)),
                (468.4, (*F(158.0, 54.0, 1.0), 230, 266, 34, 36)), (471.3, (*self.nahcam(471.3)[:3], 46, 280, 30, 36))] + [(t_, self.nahcam(t_)) for t_ in np.arange(474.0, 492.6, 1.5)] + [
                (495.2, (*F(140.0, 60.0, 1.0), 60, 268, 34, 36)), (497.9, (*(0.5 * (m + Jz)), 150, 242, 40, 36)), (500.8, self.K5)]
        kv = list(self.KV1); kv[3] *= 0.93
        k2_ = [(500.8, self.K5), (504.6, self.KV1), (507.4, tuple(kv)), (512.2, self.KV2), (519.5, self.K6)]   # ueber Kaiphas' Ecke (von Suedosten): sein Blick zu Jesus, dann hinauf zu den Daechern
        az_ = math.radians(self.KE[4]); li = (-math.cos(az_), math.sin(az_))     # Schlussanflug: steil von oben in den Gang vor der Treppe, das Ziel erst links neben Kaiphas (Hofseite) – die hohe Mauer des inneren Bezirks bleibt am Rand
        k3 = [(519.5, self.K6), (524.6, (*Jz, 280, 219, 57, 36)), (528.0, (self.kp[0] + 7 * li[0], self.kp[1] + 7 * li[1], self.kp[2] + 2.0, 72, self.KE[4] + 6, 54, 37)), (529.75, (self.kp[0] + 4.5 * li[0], self.kp[1] + 4.5 * li[1], self.kp[2] + 1.5, 17, self.KE[4] + 3, 31, 38)), (531.25, self.KE)]   # (6. Runde: sie steht schon 0,3 s vor dem Ende still) ueber die Menge – und ohne Schnitt zu Kaiphas an die Treppenkante
        def stetig(keys, az=None):
            K = []
            for t_, v in keys:
                v = list(v)
                if az is not None: v[4] = az + ((v[4] - az + 180) % 360 - 180)
                az = v[4]; K.append((t_, tuple(v)))
            return K
        if ta < 500.8: return KG.fahrt(stetig(keys), ta)
        if ta < 519.5: return campath(stetig(k2_), ta)
        return KG.fahrt(stetig(k3), ta)


    T_MARKT_AUS = 528.6
    def frame(self, t):
        R = self.R; Wt = self.W; S = Wt.S; ta = A0 + t; kp = self.kp; F = self.F
        # Zeit der bewegten Hofgaenger/Pilger: am Anfang wie am Ende von k05 (dort Szenenzeit 127,8), am Ende wie am Anfang von k07 (0) – an beiden
        # Schnitten steht jeder Klotz, wo er im Nachbarbild steht (sie gehen dazwischen 1,65-mal so schnell; Kloetze haben keine Blickrichtung)
        tw = (A0 - 326.3) * (1.0 - t / self.DUR)
        cam = self.kamera(ta); sold = ramp(ta, 506.6, 507.4) * (1 - 0.5 * ramp(ta, 514.0, 519.0)) * (1 - ramp(ta, 525.5, 529.0))      # am Schluss ohne rotes Leuchten (k07 beginnt so)
        # Kaiphas' Kopf: erst zu Jesus, bei "he's looking up" (505,0) hinauf zu den Daechern
        Wt.kp_az = self.az_j; nodK = -0.05 - 0.55 * ease(ramp(ta, 504.5, 505.5)) + 0.55 * ease(ramp(ta, 513.0, 515.0)); Wt.kp_kopf = (round(nodK / 0.05) * 0.05, 0.0)     # am Schluss wieder -0.05 (wie k07)
        aV = ease(ramp(ta, 525.2, 528.2))                                      # die Figuren vor Kaiphas wachsen im Anflug (kein hartes Umschalten)
        # Lupen: Jesus an den Tischen (470,7-492,2) · Kaiphas (501,4-507,0) · ein Soldat auf dem Dach (507,3-512,3) · die Menge um ihn (521,6-526,6)
        aL1 = 0.0; aLK = pulse(ta, 501.4, 507.0, 0.4, 0.4); aL2 = pulse(ta, 507.3, 512.3, 0.4, 0.5); aL3 = pulse(ta, 521.0, 526.9, 0.5, 0.5); L1 = LK = L2 = L3 = None
        if aLK > 0:                                                           # erst von vorn-seitlich: man sieht sein Gesicht, er hebt den Kopf (504,5-505,5); dann schwenkt die Lupe ueber seine Schulter – wohin er schaut
            sw = ease(ramp(ta, 505.3, 506.9)); nk = round(nodK / 0.025) * 0.025
            if nk not in self.m_kpn: self.m_kpn[nk] = R.mesh(KG.kaiphas_figur(nod=nk))
            def extraK(hell): hell(2.1 - 0.5 * sw); R.draw(self.m_kpn[nk], M=Wt.kp_M()); hell(1.0)
            LK = Wt.kaiphas_lupe(tw, seite=58 + 4 * ramp(ta, 501.4, 505.3) + 88 * sw, el=5 + 3 * sw, dist=5.6 + 2.8 * sw, hell=False, extra=extraK, menge=self.um_k)
        if aL2 > 0:
            sd = S.sold[self.sold_k]; d_ = sd[:2] - np.array(kp[:2]); az_ = math.degrees(math.atan2(d_[0], d_[1]))
            L2 = Wt.lupenbild(KG.lupencam(sd, az_ + SAZ - 8 * ramp(ta, 507.3, 512.3), -4.0, 6.6, 1.15), tw, sold=0.25, nah=Wt.soldaten_nah(self.sold_k), ohne_klotz=True)
        if aL3 > 0:                                                           # die Menge um ihn: dieselben Menschen an denselben Orten wie im grossen Bild, als Figuren; er spricht
            def extra3(hell):
                hell(1.2); self.menge(ta, lupe=True)
                hell(1.5); R.draw(self.m_jspr[int(ta * 7.0) % 24], M=innen.place(self.Jc[0], self.Jc[1], HOF + 0.03, 0.25 + 0.3 * math.sin(0.8 * ta))); hell(1.2); z = self.zwoelf(ta)
                for i in range(12): R.draw(self.m_hoer[i % 4][i % 3], M=innen.place(z[i, 0], z[i, 1], HOF + 0.03, math.atan2(self.Jc[1] - z[i, 1], self.Jc[0] - z[i, 0])))
            L3 = Wt.lupenbild(KG.lupencam(self.Jc, 284 - 12 * ramp(ta, 521.0, 526.9), 15.0, 11.5 - 1.0 * ramp(ta, 521.0, 526.9), 1.15, 34), tw, extra=extra3, menge=self.kreis, vk=0.8)
        # 6. Runde: Anteil "nah" – die Kamera ist an den Tischen; Kloetze schrumpfen, Figuren wachsen (ueber die Entfernung gefuehrt, nie geschaltet)
        tm = self.F(146.0, 50.0, 1.0); an = KG.nah_anteil(cam, tm, 75.0, 150.0) if 466.0 < ta < 501.0 else 0.0; an = an * an * (3 - 2 * an); self.darsteller(ta, an); nahe = an > 0.0
        hell = Wt.bild(cam, tw, sold=sold, menge=self.nahm if nahe else self.vorn, menge_a=an if nahe else aV, kaiphas=1.0 + 0.5 * ramp(ta, 527.0, 530.5))                # kein hartes Umschalten: die Figuren vor Kaiphas wachsen weich (menge_a)
        hell(1.0)
        # Marktvolk: bis 462,6 ganz (wie k05), dann ohne die Leute im Spielfeld der Szene; ab 528,6 ist der Markt nicht mehr im Bild (k07 zeichnet ihn nicht)
        if ta < 462.6: self.markt.draw(hell, 1.0, 1.0, 0.0)
        elif ta < self.T_MARKT_AUS:                                           # schrumpft 525,6-528,6 weg, solange die Kamera weit oben ist (Kloetze von wenigen Bildpunkten)
            f = 1.0 - ease(ramp(ta, self.T_MARKT_AUS - 3.0, self.T_MARKT_AUS)); R.draw(self.m_markt2, M=innen.tr(0, 0, HOF) @ innen.sc(1, 1, max(f, 0.001)) @ innen.tr(0, 0, -HOF))
            if f * (1 - an) > 0.004: R.draw(self.m_markt2n, M=innen.tr(0, 0, HOF) @ innen.sc(1, 1, f * (1 - an)) @ innen.tr(0, 0, -HOF))
            if an > 0.01:                                                    # die Kaeufer ringsum als Figuren: erst ihrem Stand zugewandt, dann drehen sie sich nach dem Laerm um
                mk = self.mk; j_ = self.jesus(ta); hell(1.25)
                for i in range(len(mk["p"])):
                    q = mk["p"][i]; w = self._wmix(mk["w0"][i], math.atan2(j_[1] - q[1], j_[0] - q[0]) + mk["dw"][i], ease(ramp(ta, mk["t"][i], mk["t"][i] + 0.8)))
                    R.draw(self.m_hoer[mk["c"][i]][mk["pose"][i]], M=innen.place(q[0], q[1], HOF + 0.03, w) @ innen.sc(1, 1, an))
                hell(1.0)
            if nahe and self.tn:                                             # Schafe und Rinder der Pferche: Kloetze schrumpfen, Tiere wachsen
                if an < 0.996: R.draw(self.m_tierk, M=Wt._zs(1 - an))
                if an > 0.01:
                    hell(1.2)
                    for i, (x_, y_, w_, rd) in enumerate(self.tn): R.draw((self.m_rind[i % 2] if rd else self.m_schaf[i % 3])[8], M=innen.place(x_, y_, HOF + 0.03, w_) @ innen.sc(1, 1, an))
                    hell(1.0)
        hell(1.0)
        if ta >= 462.6: hell(1.0 + 0.25 * an); self.zeug(ta, hell, a=an); hell(1.0)   # eigene Tische, Kaefige, Tiere: erst in der Stadt-Totale (1 km entfernt) dazu – am Schnitt von k05 her aendert sich nichts
        hell(1.0 + 0.3 * an); self.menge(ta, nah=(an, self.F(135.0, 62.0)[:2], 48.0, self.jesus(ta))); hell(1.0 + 0.4 * an); self.figuren(ta, False, float(np.linalg.norm(cam.eye - np.array([*self.jesus(ta), HOF]))), a=an); hell(1.0)
        aS = ramp(float(np.linalg.norm(cam.eye - np.array(kp))), 45.0, 75.0)
        if aS > 0: R.line(self.l_rand, (1.0, 0.0, 0.0) if os.environ.get("DBG") else (0.25, 0.24, 0.27), 2.2, 0.8 * aS, emis=1.0, depth=False if os.environ.get("DBG") else "vorn", vor=0.004)
        if aS > 0: R.line(self.l_soreg, (1.0, 0.0, 0.0) if os.environ.get("DBG") else (0.34, 0.32, 0.33), 2.0, 0.85 * aS, emis=1.0, depth=False if os.environ.get("DBG") else "vorn", vor=0.004)
        # Weg zum Altar: leuchtet vom Altar her rueckwaerts auf (454,4-456,6); bei "doesn't go inward" noch einmal blass
        a = max(pulse(ta, 454.3, 460.4, 0.3, 0.8), 0.45 * pulse(ta, 465.3, 470.2, 0.4, 0.8)); u = ramp(ta, 454.4, 456.6)
        if a > 0:
            R.line(self.l_inn, BERN, 3.2, a, emis=2.2, frm=1 - min(1.0, u / 0.35), depth=False); R.line(self.l_aus, BERN, 3.2, a, emis=2.2, frm=1 - max(0.0, (u - 0.35) / 0.65), depth=False)
        a = pulse(ta, 460.2, 465.2, 0.3, 0.6)                                 # "... take their cut" (463): die Boegen sind bei 462,9 angekommen
        if a > 0:
            to = ramp(ta, 460.3, 462.9); P = []
            for b, l in zip(self.bg, self.l_bg):
                R.line(l, BERN, 2.6, a * 0.9, emis=2.2, to=to, depth="vorn", vor=0.02)
                for k in range(12):
                    v = (k / 12 + 0.22 * (ta - 460.3)) % 1.0
                    if v < to: P.append(self.bg_ort(b, v))                 # stetig entlang der Bogenlaenge (vorher: Sprung von Stuetzpunkt zu Stuetzpunkt = Ruckeln)
            if P: self.p_mz.draw(np.array(P), cam.dist / 230.0, BERN, emis=0.5 * a)
            for h in self.haus: Wt.marke(h, cam.dist / 110.0 * ramp(ta, 462.2, 462.9), BERN, emis=0.6 * a)
        # Kaiphas: Ring um seinen Platz und die Blicklinie zu Jesus (freie Sicht von der Treppenecke; mit Tiefentest gezeichnet)
        a = pulse(ta, 501.0, 512.6, 0.5, 0.8)
        if a > 0: R.line(Wt.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        a = pulse(ta, 502.2, 505.4, 0.4, 0.6)
        if a > 0: R.line(self.l_blick, BERN, 2.4, a * 0.85, emis=2.0, to=ramp(ta, 502.2, 503.4), depth="vorn", vor=0.01)
        hell(1.0); Wt.schluss(cam, A0 - 326.3 + t)                             # Altarrauch laeuft von k05 her weiter

        o = Overlay(cam)
        o.tag(np.array(Wt.altar) + (0, 0, 3), "THE ALTAR", pulse(ta, 454.5, 459.6, 0.4, 0.6), dx=70, dy=-90, size=26)
        KG.schild(o, F(150, 44, 4), "THE STALLS", pulse(ta, 456.2, 465.0, 0.35, 0.6), dx=-90, dy=70 if ta < 461 else 150, size=30, fill=AMBER)
        KG.schild(o, self.haus[0], "THE HIGH-PRIESTLY FAMILIES", pulse(ta, 462.6, 465.2, 0.3, 0.5), dx=-60, dy=-110, size=28, fill=AMBER, sub="their houses in the Upper City")
        P = self.ort(ta)[0]; j = P[0]; jp = (j[0], j[1], HOF + 2.2); nk = len(self.kd); kopf = lambda i: (P[i, 0], P[i, 1], HOF + 2.3)
        KG.schild(o, jp, "JESUS", pulse(ta, 465.5, 468.2, 0.4, 0.5), dx=90, dy=-90, size=30, fill=KG.BLAU_T, sub="and the twelve", dot=False)
        # Sprechblasen im grossen Bild (Symbole statt Worte): Haendler, Kunden, Pilger, sein Ruf
        blase.wechsel(o, cam, ta, [(476.6, 478.6, kopf(13 + nk), "ausruf", "r"), (477.4, 479.6, kopf(14), "frage", "l"), (478.9, 481.6, kopf(13 + nk), "muenzen", "r"),
                                   (482.2, 484.0, kopf(14 + nk), "ausruf", "r"), (484.4, 486.6, kopf(15 + nk), "nein", "r"), (485.6, 488.0, kopf(20), "frage", "l"),
                                   (491.6, 493.8, (*F(136.0, 66.0)[:2], HOF + 2.3), "ausruf", "l"), (492.2, 494.4, (*F(152.0, 65.0)[:2], HOF + 2.3), "frage", "r"),
                                   (494.6, 500.6, jp, "ruf", "r")], gross=0.8)
        KG.schild(o, jp, "JESUS OF NAZARETH", pulse(ta, 471.4, 474.4, 0.4, 0.5), dx=110, dy=-80, size=28, fill=KG.BLAU_T, dot=False)
        a = pulse(ta, 496.6, 502.1, 0.3, 0.5)                                 # sein Ruf (Quellentext): "house of prayer" 496,7 · "den of thieves" 499,0
        if a > 0:
            o.plate((70, 868, 1010, 1024), 0.85 * a); o.text((96, 886), "“MY HOUSE SHALL BE CALLED A HOUSE OF PRAYER", "Inter-Bold.otf", 30, TEXT, a, "l", 1.2, shadow=False)
            o.text((96, 934), "BUT YOU HAVE MADE IT A DEN OF ROBBERS.”", "Inter-Bold.otf", 30, AMBER, a * ramp(ta, 499.0, 499.4), "l", 1.2, shadow=False); o.text((98, 986), "MARK 11:17", "Inter-Medium.otf", 19, TEXT_DIM, a, "l", 1.5, shadow=False)
        kopfk = (kp[0], kp[1], kp[2] + 1.9)
        if LK is not None: KG.lupe(o, LK, (1470, 410), 200, o.cam.px(kopfk), aLK, AMBER, "CAIAPHAS", "on the steps of the inner courts", seite="u")
        if L2 is not None: KG.lupe(o, L2, (420, 330), 190, o.cam.px(self.sold_lab), aL2, RED, "ROMAN SOLDIERS", "on the colonnade roofs", seite="u")
        KG.schild(o, (self.Jc[0], self.Jc[1], HOF + 3), "JESUS", pulse(ta, 502.6, 506.6, 0.4, 0.4), dx=-150, dy=-120, size=26, fill=KG.BLAU_T, dot=False)
        KG.schild(o, (self.Jc[0], self.Jc[1], HOF + 3), "JESUS", pulse(ta, 518.6, 521.4, 0.5, 0.5), dx=150, dy=-170, size=28, fill=KG.BLAU_T, dot=False)
        if L3 is not None: KG.lupe(o, L3, (350, 640), 245, o.cam.px((self.Jc[0], self.Jc[1], HOF + 2.2)), aL3, KG.BLAU_T, "THE CROWD", None, seite="u")
        KG.tafel(o, "MARK 11:18", "“the whole crowd was spellbound by his teaching”", pulse(ta, 527.3, 531.3, 0.4, 0.4), gross=30)
        sp4 = pulse(ta, 512.4, 517.4, 0.5, 0.8)                               # 6. Runde: die Frist kurz ins Bild ("Caiaphas thinks ... the city's history"): vier Tage bis zum Fest
        KG.uhr(o, 1, 1.0, marke=(5, "PASSOVER", 1.0), spanne=(1, 5, "4 DAYS", sp4, ramp(ta, 512.4, 513.4)), rot=sp4)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=1.0)      # keine Blenden: k05 endet auf der Anfangskamera (70, -80, 40, 430, 268, 40, 36), k07 uebernimmt die Schlusskamera (self.KE)

if __name__ == "__main__": run(Szene())
