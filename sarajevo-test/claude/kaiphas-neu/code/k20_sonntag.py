"""k20 – Sonntag: das leere Grab, die Zeugenliste, Petrus vor dem Rat (24:24,8–25:54,6).
"There's just one thing he hasn't reckoned with." Frueh am Sonntag gehen die Frauen zum Grab – der Stein ist weg, das Grab leer (so berichten
es die Evangelien; im Bild als Bericht gekennzeichnet, ohne Effekte: offene Oeffnung, leere Bank, Leinentuecher). Die Anhaenger sagen, er sei
ihnen erschienen. Das Grab bekommt den offenen Ring (= nicht belegbar). Belegbar ist nur, wie frueh die Behauptung ist: Brief um 55 mit der
Zeugenliste (1 Kor 15,3–7). Sieben Wochen spaeter (Wochenfest) stehen die Maenner aus dem Oelgarten oeffentlich im Tempelhof; Kaiphas laesst
sie festnehmen, und Petrus steht vor ihm und dem Rat (Apg 4): "We cannot stop speaking about what we have seen." Schluss: Kaiphas hoert den
Namen in seinem Tempel jeden Tag – die blauen Lichter im Hof werden mehr.
ANFANG: exakt K_19_20 (Grab mit Stein davor, Nacht kurz vor der Daemmerung, keine Blende). ENDE: exakt K_20_21 = (0, 0, 40, 2600, 270, 38, 36),
Tag, Sonne (150, 50), keine Blende.
5. RUNDE: Die Felsstufe am Grab ist weg (das Stadtmodell hat jetzt die gehauene Front); der Stein wechselt bei 1469,0 auf 'offen', waehrend das
Grab ausserhalb des Bildes ist. Fahrt in Abschnitten mit echten Halten (Szene.abschn). Im Tempelhof stehen ueberall, wo die Kamera nah ist,
FIGUREN statt Kloetze (Szene._nahmenge: jeder am Ort seines Klotzes; dazu ~190 eigene Zuhoerer dicht um die Zwoelf); die Gasse der Tempelwache
oeffnet sich erst, wenn sie kommt (Szene.hof_figuren). ZWOELF Apostel an Pfingsten (Apg 2,14, mit Matthias; am Ostersonntag im Obergemach elf); festgenommen werden Petrus und Johannes
(Apg 4,1–3). Festnahme im Bild bis 1523,3, Ankunft am Haus des Hohepriesters 1528,4; im Saal vier ruhige Einstellungen mit weicher Ueberblendung.
Die Grabwache (nur Mt 27,62–66) wird nicht gezeigt.
ANNAHMEN: Lage von Golgatha und Grab nach der Grabeskirche (stadt.golgatha); Form des Grabs (Kammer mit Bank), Rollstein als aufrechte Scheibe
und sein Platz neben der Oeffnung frei gestaltet. Drei Frauen nach Markus 16,1 (der Sprecher sagt nur "the women"); ihr Weg durch den Garten,
die Salbgefaesse in den Haenden und dass eine sich hineinbeugt, sind gestaltet. Ort der Zwoelf im Tempel: der aeussere Hof ("that same court";
Apg 3,11/5,12 nennt die Halle Salomos). Die Tempelwache nimmt sie fest (Apg 4,1–3). Ort der Ratssitzung nicht ueberliefert: gezeigt ist ein
Saal im Haus des Hohepriesters (im Bild: "location assumed"); Zahl und Sitzordnung der Ratsmitglieder frei. Sonnenaufgang im Bild etwas weiter
suedlich als im April wirklich (damit er ueber der Stadt steht).
python3 code/k20_sonntag.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import Rahmen
import innen, blase
import k_gemein as KG

A0, A1 = 1464.75, 1554.4    # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "… this year too" endet 1464,7; k21 beginnt bei 1554,4
# ---- ANFANGSBILD (massgeblich fuer das Ende von k19): Kamera K_19_20 = (GOLGATHA.x-40, GOLGATHA.y+16, G.h+2, 70, 250, 24, 36); Stein ZU (Szene.stein_ort(False))
START_SONNE = (100.0, -3.0)          # W.bild(sonne=START_SONNE): Vordaemmerung, Licht kommt flach von Osten
START_HELL = 4.2                     # danach sunCol, skyCol, gndCol der Umgebung mal START_HELL * START_TON (siehe Szene.aussen)
START_TON = (0.80, 0.95, 1.22)       # kuehles Blaugrau; blendet 1468,0–1473,5 auf 1 (Sonnenaufgang)
PI = math.pi
K_19_20_OHNE_Z = (stadt.GOLGATHA[0] - 40.0, stadt.GOLGATHA[1] + 16.0, 70.0, 250.0, 24.0, 36.0)
K_20_21 = (0.0, 0.0, 40.0, 2600.0, 270.0, 38.0, 36.0)
SONNE_ENDE = (150.0, 50.0)
FELS = (0.72, 0.67, 0.57)
# ---- Zeiten (aufs Wort)
T_GEH = (A0 + 0.4, 1474.6)     # "early on Sunday the women go to the tomb" 1469,35–1471,9
T_BEUG = 1475.0              # "the stone is gone" 1473,8 · "the tomb is empty" 1475,2–1476,3
T_LAUF = (1477.1, 1481.6)    # sie laufen zurueck; "his followers say he has appeared to them alive" 1477,1–1481,2
T_RING = 1482.0              # "this is the one point no excavation and no Roman writer can confirm" 1481,6–1486,7
T_BRIEF = (1490.4, 1503.6)   # "how early the claim was made" · "a letter from around the year 55" 1494,0 · "Peter is on it" 1498,7 · "500" 1500,3–1502,8
T_7W = 1507.9                # "seven weeks later at the next great festival" 1507,9–1510,4
T_HOF = 1510.7               # "the men from the olive grove are back in the city … standing in the temple" –1519,7
T_FEST = (1513.8, 1521.6)    # 5. Runde: die Wache geht ab 1513,8 durch die Gasse der Menge (2 m/s) und ist beim Wort da; Bild bleibt bis 1523,3 # "Caiaphas has them arrested" 1520,6–1522,0
T_REIN = (1528.3, 1529.3)    # 5. Runde (Wunsch): erst ruhig hinueber, Ankunft im Saal 1528–1530 ('it's Peter' 1529,5) # Ueberblendung in den Saal: "a Galilean is standing in front of him and his council" 1525,2
T_PETER = 1529.5             # "it's Peter"
T_DREI = 1531.2              # "swore three times to a servant girl down in the courtyard" 1530,7–1536,5
T_NICHTS = 1537.2            # "this time he denies nothing"
T_VERBOT = 1540.0            # "they forbid him ever to speak in that name again" –1542,7
T_ANTW = 1544.3              # "we cannot stop speaking about what we have seen" 1544,33–1547,2
T_RAUS = (1547.35, 1548.25)  # zurueck in den Tempelhof: "Caiaphas wanted to get rid of a name" 1547,3–1550,3; "now he hears it … every day" 1551,0–1554,3
ZITAT = [(1544.33, "WE"), (1544.52, "CANNOT"), (1545.04, "STOP"), (1545.46, "SPEAKING"), (1546.01, "ABOUT"), (1546.30, "WHAT"), (1546.50, "WE"), (1546.65, "HAVE"), (1546.76, "SEEN")]


def sonne(ta):
    """Sonnenstand (az, el) der Szene. ANFANG = START_SONNE (Vordaemmerung).
    Aufgang 1469–1472, Vormittag am Wochenfest (118, 44), am Schluss SONNE_ENDE."""
    E = [(A0, START_SONNE[1]), (1468.4, -1.2), (1469.4, 0.0), (1471.0, 2.6), (1473.4, 5.2), (1477.0, 8.0), (1482.0, 11.0), (1490.0, 16.0), (1503.5, 44.0), (1548.0, 44.0), (1551.5, 50.0), (A1, 50.0)]
    Z = [(A0, 100.0), (1490.0, 104.0), (1503.5, 118.0), (1548.0, 118.0), (1551.5, 150.0), (A1, 150.0)]
    f = lambda L: float(np.interp(ta, [k[0] for k in L], [k[1] for k in L]))
    return (f(Z), f(E))

def mix(a, b, u): return a + (b - a) * u
def mixa(A, B, u): return tuple(tuple(mix(x, y, u) for x, y in zip(p, q)) for p, q in zip(A, B))
def q05(v): return round(float(v) / 0.0125) * 0.0125                                # 6. Runde: Posen in feinen Stufen (vorher 0,05 bzw. 0,1 – sichtbar ruckweise)
def q10(u): return round(float(u) * 40) / 40.0
def _wickel(a): return (a + PI) % (2 * PI) - PI

def rollstein(r=0.80, d=0.30):
    """Rollstein: aufrechte Steinscheibe (Achse x, steht auf z = 0, Mitte bei (0, 0, r)). Platz ZU/AUF siehe Szene.stein_ort()."""
    g = Geo(); c = Geo(); c.revolve([(1e-3, -d / 2), (r * 0.94, -d / 2), (r, -d / 2 + 0.05), (r, d / 2 - 0.05), (r * 0.94, d / 2), (1e-3, d / 2)], 28, tuple(x * 1.04 for x in FELS))
    innen.add(g, c, innen.tr(0, 0, r) @ innen.ry(PI / 2)); return g

def frau(i, **kw):
    """Die drei Frauen (Mk 16,1): gedeckte Farben, Kopftuch."""
    return KG.pilger_figur((1, 3, 4)[i], (1.62, 1.58, 1.64)[i], frau=True, **kw)

def frau_mit_gefaess(i, ph):
    f = frau(i, walk=ph, haltend=True); h = np.asarray(f.halt, float); innen.put(f, innen.krug(0.20, (0.62, 0.44, 0.30)), float(h[0]), float(h[1]), float(h[2]) - 0.07); return f

def petrus(**kw):                                                                # wie in k12_petrus (PF): blaugraues Gewand, blauer Mantel
    return KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)
def johannes(**kw): return KG.gewandfigur(1.70, (0.52, 0.58, 0.68), bart=(0.20, 0.15, 0.11), ueberwurf=(0.30, 0.40, 0.60), sandalen=(0.30, 0.2, 0.13), **kw)
def juenger(i, **kw): return KG.gewandfigur(1.70 + 0.03 * (i % 3), ((0.50, 0.55, 0.66), (0.42, 0.50, 0.66), (0.56, 0.60, 0.70))[i % 3], bart=(0.22, 0.17, 0.13), mantel=((0.30, 0.38, 0.58), None, (0.26, 0.34, 0.52))[i % 3], **kw)
def wache(**kw): return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), **kw)
def ratsherr(i, **kw):
    c = ((0.90, 0.88, 0.82), (0.80, 0.74, 0.62), (0.70, 0.66, 0.72))[i % 3]
    return KG.gewandfigur(1.70, c, kopf=((0.94, 0.92, 0.86), (0.70, 0.62, 0.50), (0.88, 0.86, 0.90))[i % 3], kopfart=("turban", "bund", "tuch")[i % 3], bart=((0.55, 0.53, 0.50), (0.30, 0.25, 0.20), (0.72, 0.70, 0.68))[i % 3],
                          ueberwurf=((0.50, 0.30, 0.22), None, (0.36, 0.30, 0.50))[i % 3], sandalen=(0.30, 0.2, 0.13), **kw)


class Szene:
    name = "k20"; DUR = A1 - A0; out = "k20_sonntag.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; G = Wt.G; HOF = Wt.HOF
        # ---------------- Grab
        gx, gy = stadt.GOLGATHA; self.TG = TG = (gx - 40.0, gy + 16.0); self.zg = zg = float(G.h(*TG)); self.T2 = T2 = Rahmen(TG, 0.3)
        self.m_stein = R.mesh(rollstein())
        g = Geo()
        for i, (xo, yo) in enumerate(((1.25, 1.15), (1.05, 1.75), (1.45, 1.6))): innen.put(g, innen.krug(0.20, (0.62, 0.44, 0.30)), *T2.P(xo + 0.35, yo - 3.6), zg)
        self.m_kruege = R.mesh(g)
        # Weg der Frauen: vom Gennath-Tor durch den Garten, von Sueden in den Streifen vor der Felswand
        P = [stadt.GENNATH, (-452, -136), (-492, -70), T2.P(24.0, -34.0), T2.P(19.5, -16.5), T2.P(6.0, -15.0), T2.P(3.2, -12.5), T2.P(2.8, -6.0), T2.P(2.0, -1.9)]
        self.wegF = np.array([(float(x), float(y)) for x, y in P]); self.LF = float(np.sum(np.linalg.norm(np.diff(self.wegF, axis=0), axis=1)))
        self.gF = [KG.Geher(Wt, (lambda ph, i=i: frau_mit_gefaess(i, ph)), n=10, schritt=1.25, steh=frau(i, haltend=True)) for i in range(3)]
        def lauf(i, ph):
            try: return frau(i, walk=ph, tempo="fast")
            except Exception: return frau(i, walk=ph)
        self.gL = [KG.Geher(Wt, (lambda ph, i=i: lauf(i, ph)), n=10, schritt=1.9) for i in range(3)]
        self.mF = {}                                                              # Standposen am Grab
        self.endF = [T2.P(1.25, -0.25), T2.P(2.25, -1.3), T2.P(2.6, 0.7)]         # wo sie am Grab stehen
        self.p_b = KG.Punkte(Wt, 420); self.p_f = KG.Punkte(Wt, 16, figur=True)
        cx, cy = stadt.COENACULUM; r = np.random.default_rng(5); self.elf = np.array([(cx + r.uniform(-9, 9), cy + r.uniform(-7, 7), float(G.h(cx, cy)) + 9.0) for _ in range(11)])
        # ---------------- Tempelhof
        self.PA = PA = (float(Wt.jp[0]), float(Wt.jp[1])); kp = Wt.kp; self.azK = math.degrees(math.atan2(PA[0] - kp[0], PA[1] - kp[1])) % 360.0
        self.m_pet = {}; self.m_kl = {}; self.m_joh = R.mesh(johannes(arms=((0.1, 0.2), (0.5, 1.6)))); self.m_jue = [R.mesh(juenger(i, arms=((0.05, 0.15), (0.05, 0.15)) if i != 1 else ((0.4, 1.5), (0.4, 1.5)))) for i in range(3)]
        self.aP = math.radians(90.0 - (self.azK + 35.0 + 180.0))                 # Petrus schaut zur Kamera der Naheinstellung
        a0 = self.aP + PI; self.zw = [(PA[0] + rr * math.cos(a0 + w), PA[1] + rr * math.sin(a0 + w), i) for i, (w, rr) in enumerate(((-1.25, 2.2), (-0.85, 3.3), (-0.5, 2.5), (-0.15, 3.5), (0.2, 2.6), (0.55, 3.4), (0.9, 2.4), (1.25, 3.2), (-1.6, 3.4), (1.62, 2.5)))]   # ZWOELF an Pfingsten (Nutzer, 11.12.: quellentreu) – Petrus, Johannes und zehn weitere: Judas fehlt, Matthias ist nachgewaehlt (Apg 1,26; 2,14 'Petrus mit den Elf')
        self.pJ = (PA[0] + 1.0 * math.cos(self.aP + 1.9), PA[1] + 1.0 * math.sin(self.aP + 1.9))
        self.gW = KG.Geher(Wt, lambda ph: wache(walk=ph), n=10, schritt=1.45, steh=wache(arms=((0.3, 1.0), (0.3, 1.0))))
        # 5. Runde: die Wache kommt von der Seite durch eine Gasse (15 m, 2 m/s) statt in 2 s ueber 30 m; je drei treten zu Petrus und zu Johannes
        an = self.aP + PI / 2; ca, sa = math.cos(an), math.sin(an); cp, sp_ = math.cos(self.aP), math.sin(self.aP)
        self.wS = [(PA[0] + (15.0 + 1.5 * (i // 2)) * ca + (0.75 if i % 2 else -0.75) * cp, PA[1] + (15.0 + 1.5 * (i // 2)) * sa + (0.75 if i % 2 else -0.75) * sp_) for i in range(6)]
        self.wZ = [(PA[0] + rr * math.cos(self.aP + w), PA[1] + rr * math.sin(self.aP + w)) for w, rr in ((1.15, 0.95), (2.1, 1.0), (1.57, 2.1), (2.35, 2.15), (0.75, 1.9), (2.9, 1.9))]
        # Zuhoerer dicht um die Zwoelf (Apg 2–4: 'das Volk lief zusammen'): eigene Figuren, 4,3–11 m, ihm zugewandt; vorn dicht (1/m²), nach aussen
        # duenner bis zur Dichte der Hofmenge (0,3/m²) – kein leerer Ring mehr; hinter den Zwoelf nur wenige. Die Hofmenge selbst: _nahmenge().
        r = np.random.default_rng(2020); Z = []; zwp = [(PA[0], PA[1]), self.pJ] + [(x, y) for (x, y, i) in self.zw] + list(self.wZ)
        for _ in range(9000):
            if len(Z) >= 190: break
            w = r.uniform(-PI, PI); rr = math.sqrt(r.uniform(4.3 ** 2, 11.0 ** 2)); vorn = abs(w) < 2.25
            if r.random() > (1.0 - 0.7 * (rr - 4.3) / 6.7 if vorn else (0.3 if rr > 6.5 else 0.0)): continue
            x = PA[0] + rr * math.cos(self.aP + w); y = PA[1] + rr * math.sin(self.aP + w)
            if any(math.hypot(x - a, y - b) < 0.62 for a, b, *_ in Z) or any(math.hypot(x - a, y - b) < 1.0 for a, b in zwp): continue
            Z.append((x, y, math.atan2(PA[1] - y, PA[0] - x) + r.normal(0, 0.18), int(r.integers(0, 14))))
        typ = [KG.pilger_figur(i % 6, h=1.60 + 0.02 * i, frau=(i % 4 == 1), kind=(i == 11), nod=(-0.06, 0.0, 0.05)[i % 3],
                               arms=(((0.05, 0.2), (0.05, 0.2)), ((0.3, 1.1), (0.3, 1.1)), ((0.05, 0.2), (0.9, 1.5)))[i % 3]) for i in range(14)]
        self.m_typ = [R.mesh(t) for t in typ]; self.Z0 = Z; self.gas = (ca, sa, cp, sp_)
        v = np.asarray(Wt.S.volk, float); d = np.hypot(v[:, 0] - PA[0], v[:, 1] - PA[1]); k = np.argsort(d + np.random.default_rng(9).uniform(0, 420, len(v)))[:400]
        self.blauV = np.stack([v[k, 0], v[k, 1], np.full(len(k), HOF + 2.45)], 1)
        self._innen(); self._grabkammer(); self._kamera(); self._nahmenge(); self._dots = None

    # -------------------------------------------------------------------------------------------- Hofmenge als Figuren
    def _sicht(self, cam, x, y, dmax):
        """Anteil 0..1: im Blickkegel der Kamera (40 Grad um die Blickachse, weiter als jede Bildecke) und naeher als dmax (aussen weich)."""
        e = np.asarray(cam.eye, float); f = np.asarray(cam.target, float) - e; f /= np.linalg.norm(f); d = np.stack([x - e[0], y - e[1], np.full(len(x), self.W.HOF + 1.0 - e[2])], 1)
        n = np.linalg.norm(d, axis=1); c = (d @ f) / np.maximum(n, 1e-6); return np.where(c > math.cos(math.radians(40.0)), np.clip((dmax - n) / (0.2 * dmax), 0, 1), 0.0)

    def _nahmenge(self):
        """5. Runde (Nachbesserung): ueberall, wo die Kamera der Hofmenge nah kommt (Kaiphas 1508–1511 und 1546–1551, Flug hinueber, Prediger
        1514–1523), stehen statt der Kloetze Figuren – jeder am Ort SEINES Klotzes (W._volkdaten), je Figur ein Zeichenaufruf mit einem von 14
        Netzen (kein grosses Netz: Speicher). Auswahl: alle, die in einer dieser Einstellungen im Blickkegel und naeher als ~75 m sind; der Rand
        laeuft zufaellig aus. Die Hofgaenger (bewegte Kloetze) werden im selben Bereich je Bild ausgeblendet (aussen weich)."""
        Wt = self.W; v = np.asarray(Wt.S.volk, float); PA = self.PA; HOF = Wt.HOF; vd = Wt._volkdaten(); x, y = v[:, 0], v[:, 1]
        self.t_nah = [(tt, 78.0) for tt in np.arange(1508.4, 1523.4, 0.3)] + [(tt, 84.0) for tt in np.arange(1546.5, 1550.6, 0.3)]
        a = np.zeros(len(v))
        for tt, dm in self.t_nah: a = np.maximum(a, self._sicht(self.kamera(float(tt)), x, y, dm))
        dA = np.hypot(x - PA[0], y - PA[1]); a = np.maximum(a, np.clip((42.0 - dA) / 6.0, 0, 1)); nah = (np.random.default_rng(31).random(len(v)) < a)
        weg = nah.copy(); nah &= dA > 11.0                                                              # innen stehen die eigenen Zuhoerer (Z0); die Kloetze dort entfallen
        if not vd: self.menge = Wt.menge_um((PA[0], PA[1], HOF), r_nah=30.0, r_frei=11.0, blick=PA, n_max=150, rand=8.0); self.F = [(x_, y_, w_, i_) for (x_, y_, w_, i_) in self.Z0]; return
        D, P = vd; w_ = np.zeros(len(v) + 1, bool); w_[:len(v)] = weg | (dA <= 11.0); self.menge = KG._Menge((self.W.R.mesh(D[~w_[P]]), None, (PA[0], PA[1], -50.0)))
        r = np.random.default_rng(32); idx = np.where(nah)[0]; zu = np.arctan2(PA[1] - y[idx], PA[0] - x[idx]); tm = np.arctan2(-y[idx], -x[idx]) + r.normal(0, 1.0, len(idx))   # fern von Petrus: zum Heiligtum hin, locker
        u = np.clip((dA[idx] - 20.0) / 14.0, 0, 1) * (r.random(len(idx)) < 0.85); w = np.where(u > 0.5, tm, zu + r.normal(0, 0.3, len(idx)))
        self.F = list(self.Z0) + [(float(x[i]), float(y[i]), float(w[k]), int(r.integers(0, 14))) for k, i in enumerate(idx)]
        print("k20: %d Hoffiguren (%d eigene Zuhoerer)" % (len(self.F), len(self.Z0)), flush=True)

    def hof_figuren(self, ta):
        """Zeichnet die Figuren der Hofmenge. Die Gasse der Wache oeffnet sich erst, wenn sie kommt: wer naeher als 1,7 m an ihrer Linie steht,
        weicht 5 m vor dem ersten Mann weich zur Seite (bis 1,9 m von der Mitte) und bleibt dort. Wo die Wache vorher wartet (14,5–19,5 m), ist frei."""
        R = self.R; PA = self.PA; HOF = self.W.HOF; ca, sa, cp, sp_ = self.gas; kopf = 16.5 - 2.05 * (ta - T_FEST[0])
        for (x, y, w, i) in self.F:
            al = (x - PA[0]) * ca + (y - PA[1]) * sa; la = (x - PA[0]) * cp + (y - PA[1]) * sp_
            if 1.2 < al < 19.5 and abs(la) < 1.9:
                u = 1.0 if al >= 14.5 else ease(float(np.clip((al - kopf + 5.0) / 3.0, 0, 1))); d = (1.9 - abs(la)) * u * (1.0 if la >= 0 else -1.0); x += d * cp; y += d * sp_
            R.draw(self.m_typ[i], M=innen.place(x, y, HOF, w))

    # -------------------------------------------------------------------------------------------- Grab
    def stein_ort(self, offen):
        """Platz des Rollsteins: ZU vor der Oeffnung, AUF zur Seite gerollt (nach Sueden an die Felswand). Fuer den Abgleich mit k19."""
        x, y = self.T2.P(0.40, 0.0 if not offen else -1.85); return (float(x), float(y), self.zg, 0.3)

    def _grabkammer(self):
        """Schnittbild der Grabkammer (fuer die Lupe): Felskammer mit Bank, darauf die Leinentuecher; Licht faellt durch die niedrige Oeffnung."""
        R = self.R; g = Geo(); f = FELS; dk = tuple(c * 0.86 for c in f)
        innen._kasten(g, (-0.3, -0.3, -0.3), (2.9, 2.7, 0.0), tuple(c * 0.8 for c in f))                          # Boden
        innen._kasten(g, (-0.3, 2.4, 0.0), (2.9, 2.7, 2.0), f); innen._kasten(g, (-0.3, -0.3, 0.0), (0.0, 2.7, 2.0), dk)   # Nord, West
        innen._kasten(g, (2.6, -0.3, 0.0), (2.9, 0.75, 2.0), dk); innen._kasten(g, (2.6, 1.65, 0.0), (2.9, 2.7, 2.0), dk); innen._kasten(g, (2.6, 0.75, 1.15), (2.9, 1.65, 2.0), dk)   # Ost mit Oeffnung
        innen._kasten(g, (-0.3, -0.3, 1.9), (2.9, 2.7, 2.2), tuple(c * 0.7 for c in f))                           # Decke
        innen.rbox(g, (0.0, 1.55, 0.0), (2.2, 2.4, 0.55), tuple(c * 1.02 for c in f), 0.03)                       # Bank an der Nordwand
        lw = (0.93, 0.91, 0.84)
        innen.add(g, innen.cloth(1.25, 0.5, lw, amp=0.035, seed=4, nx=22, ny=10), innen.tr(1.05, 1.98, 0.57))     # Leinentuecher, zusammengesunken
        innen.rbox(g, (0.28, 1.82, 0.55), (0.56, 2.14, 0.64), tuple(c * 0.97 for c in lw), 0.04)                  # das Tuch vom Kopf, fuer sich zusammengelegt (Joh 20,7)
        self.m_kammer = R.mesh(g)

    def kammerbild(self, ta):
        R = self.R; cam = drei.Cam((1.15, 1.75, 0.62), 3.05, 350 + 3 * math.sin((ta - 1475) * 0.3), 17, 40)
        R.lights = [((2.45, 1.2, 0.95), 7.5, (1.25, 1.12, 0.92)), ((1.2, 0.5, 1.6), 5.0, (0.20, 0.22, 0.28))]
        R.shadow(R.lights[0][0], [self.m_kammer], soft=0.08)
        R.env = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.05, 0.05, 0.06), skyCol=(0.11, 0.11, 0.12), gndCol=(0.06, 0.055, 0.05), stars=0.0, fogCol=(0.78, 0.74, 0.66), zenith=(0.60, 0.68, 0.82))
        R.hide = 0.0; R.begin(cam, fog=0.0, innen=True); R.draw(self.m_kammer)
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0); R.lights = []; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def frauen(self, ta):
        """Liste (art, i, x, y, ang, strecke|pose) der drei Frauen."""
        out = []; T2 = self.T2
        for i in range(3):
            lag = (0.0, 2.3, 3.4)[i]; seit = (0.0, 0.7, -0.7)[i]
            if ta < T_GEH[1] + 0.25 * i:
                u = ramp(ta, T_GEH[0] - 0.4, T_GEH[1] + 0.25 * i); u = 0.5 * u + 0.5 * (ta - (T_GEH[0] - 0.4)) / (T_GEH[1] + 0.25 * i - T_GEH[0] + 0.4); u = float(np.clip(u, 0, 1))
                s0 = self.LF - 21.0 - lag; s1 = self.LF - (0.0, 1.6, 2.4)[i]; s = mix(s0, s1, u); q, w = KG.auf_weg(self.wegF, s); a, _ = KG.auf_weg(self.wegF, s - 0.6); b, _ = KG.auf_weg(self.wegF, s + 0.6); w = math.atan2(b[1] - a[1], b[0] - a[0])
                e = self.endF[i]; v = ramp(s, s1 - 3.0, s1); x = mix(q[0] - seit * math.sin(w), e[0], v); y = mix(q[1] + seit * math.cos(w), e[1], v)
                out.append(("geh", i, x, y, w, s)); continue
            e = self.endF[i]; zu = math.atan2(self.TG[1] - e[1], self.TG[0] - e[0])                 # sie stehen vor der Oeffnung
            if ta < T_LAUF[0] + 0.3 * i: out.append(("steh", i, e[0], e[1], zu, ta)); continue
            u = (ta - T_LAUF[0] - 0.3 * i) / 4.6; s = self.LF - 2.0 - 3.6 * (ta - T_LAUF[0] - 0.3 * i) * min(1.0, 0.35 + u * 3); q, _ = KG.auf_weg(self.wegF, s); a, _ = KG.auf_weg(self.wegF, s + 0.6); b, _ = KG.auf_weg(self.wegF, s - 0.6)
            w = math.atan2(b[1] - a[1], b[0] - a[0]); v = ramp(self.LF - 2.0 - s, 0.0, 3.0); out.append(("lauf", i, mix(e[0], q[0] - seit * math.sin(w), v), mix(e[1], q[1] + seit * math.cos(w), v), w, self.LF - s))
        return out

    def _fpose(self, i, ta):
        """Standpose am Grab: die erste beugt sich in die Oeffnung, die anderen fahren zurueck (Haende vor dem Mund / erhoben)."""
        ub = q10(ease(ramp(ta, T_BEUG, T_BEUG + 0.9)) * (1 - ease(ramp(ta, T_LAUF[0] - 0.9, T_LAUF[0] - 0.1)))); us = q10(ease(ramp(ta, T_BEUG - 0.6, T_BEUG + 0.2)))
        if i == 0: key = (0, ub); kw = dict(lean=0.55 * ub, nod=0.2 * ub, arms=mixa(((0.5, 1.5), (0.5, 1.5)), ((1.0, 0.6), (0.9, 0.5)), ub))
        elif i == 1: key = (1, us); kw = dict(lean=-0.05 * us, arms=mixa(((0.5, 1.5), (0.5, 1.5)), ((0.75, 2.35), (0.75, 2.35)), us))
        else: key = (2, us); kw = dict(lean=-0.04 * us, turn=q05(0.4 * us), arms=mixa(((0.5, 1.5), (0.5, 1.5)), ((1.5, 1.2), (0.4, 1.0)), us))
        m = self.mF.get(key)
        if m is None: m = self.mF[key] = self.R.mesh(frau(i, **kw))
        return m

    def zeichne_grab(self, ta, hell, f=1.0, cam=None):
        R = self.R; zg = self.zg; auf = ta >= 1469.0                                                  # der Stein liegt zur Seite, sobald die Kamera vom Grab weg war
        hell(1.0 * f); x, y, z, a = self.stein_ort(auf); R.draw(self.m_stein, M=innen.place(x, y, z, a))
        marken = []
        for (art, i, x, y, w, s) in self.frauen(ta):
            z = float(self.W.G.h(x, y)); hell((1.5, 1.35, 1.45)[i] * f)
            if art == "geh": self.gF[i].draw(x, y, z, w, s); marken.append((x, y, z + 2.15))
            elif art == "lauf": self.gL[i].draw(x, y, z, w, s)
            else: R.draw(self._fpose(i, ta), M=innen.place(x, y, z, w))
        if ta >= T_GEH[1] + 0.3: hell(1.3 * f); R.draw(self.m_kruege)                                 # die Gefaesse stehen abgestellt vor der Felswand
        am = 1.0 - ramp(ta, 1472.6, 1473.8)
        if marken and am > 0 and cam is not None:                                                     # blaue Lichter ueber den Frauen, solange sie klein im Bild sind
            d = float(np.linalg.norm(cam.eye - np.array(marken[0]))); gr = float(np.clip(d / 110.0, 0.10, 1.0))
            R.ctx.depth_func = "1"; self.p_b.draw(marken, gr, KG.BLAU, emis=0.7, alpha=0.4 * am); R.ctx.depth_func = "<"; self.p_b.draw(marken, gr, KG.BLAU, emis=1.1, alpha=am)
        hell(1.0)

    # -------------------------------------------------------------------------------------------- Saal
    def _innen(self):
        """Saal (wie k08/k11 im Haus des Hohepriesters; Ort der Sitzung angenommen): Steinboden, Nischen, Saeulen, Baenke mit Polstern, Fenster."""
        R = self.R; I = innen; RW, RD, RH = 13.0, 8.5, 4.8; self.RW, self.RD = RW, RD
        g = I.raum(RW, RD, RH, offen=(), tuer=("e", RD / 2, 1.3, 2.3, 0.0), fenster=[("s", 2.6, 1.0, 2.5, 3.7), ("s", 6.5, 1.0, 2.5, 3.7), ("s", 10.4, 1.0, 2.5, 3.7), ("w", 2.0, 0.8, 2.7, 3.7), ("w", 6.5, 0.8, 2.7, 3.7)],
                   nischen=[("n", 3.0, 0.6, 1.3, 2.0), ("n", 6.5, 0.6, 1.3, 2.0), ("n", 10.0, 0.6, 1.3, 2.0)], decke="holz")
        for (x, y, z) in g.nischen: I.put(g, I.oellampe(brennt=False), x, y, z)
        for x in (3.6, 9.4):
            for y in (1.55, RD - 1.55): I.put(g, I.saeule(RH - 0.25, 0.21), x, y, 0.0)
        pol = (0.50, 0.17, 0.15)
        for y0, y1 in ((0.05, 0.62), (RD - 0.62, RD - 0.05)):                                         # Baenke an den Laengswaenden
            I.rbox(g, (4.3, y0, 0.0), (11.4, y1, 0.40), I.STEIN, 0.02); I.rbox(g, (4.35, y0 + 0.03, 0.40), (11.35, y1 - 0.03, 0.47), pol, 0.025)
        I.rbox(g, (0.55, RD / 2 - 1.5, 0.0), (2.45, RD / 2 + 1.5, 0.16), tuple(c * 0.95 for c in I.STEIN), 0.02)   # Podest
        I.rbox(g, (0.95, RD / 2 - 0.42, 0.16), (1.75, RD / 2 + 0.42, 0.56), I.WOOD_D, 0.03); I.rbox(g, (0.98, RD / 2 - 0.38, 0.56), (1.72, RD / 2 + 0.38, 0.63), (0.42, 0.22, 0.50), 0.03)   # Sitz des Hohepriesters
        I.rbox(g, (0.86, RD / 2 - 0.46, 0.16), (0.98, RD / 2 + 0.46, 1.55), I.WOOD_D, 0.03)
        I.add(g, I.rug(4.6, 2.6, (0.50, 0.22, 0.16)), I.tr(6.2, RD / 2, 0.0))
        for x, y in ((2.6, 0.9), (2.6, RD - 0.9)): I.put(g, I.lampenstaender(1.5, brennt=False), x, y, 0.0)
        I.put(g, I.krug(0.75), 12.2, 0.8, 0.0); I.put(g, I.krug(0.62), 12.3, RD - 0.8, 0.0)
        self.m_saal = R.mesh(g)
        # Rat: je sechs auf den Baenken, drei Typen, Kopf zum Angeklagten gedreht
        self.px, self.py = 6.5, RD / 2; self.rat = []; ms = {}
        for j, x in enumerate((4.9, 6.1, 7.3, 8.5, 9.7, 10.9)):
            for side in (0, 1):
                y = 0.40 if side == 0 else RD - 0.40; f = PI / 2 if side == 0 else -PI / 2; tn = q05(float(np.clip(_wickel(math.atan2(self.py - y, self.px - x) - f), -1.0, 1.0)) * 0.8); typ = (j + side) % 3
                key = (typ, tn)
                if key not in ms: ms[key] = R.mesh(ratsherr(typ, sitz=0.47, turn=tn))
                self.rat.append((ms[key], I.place(x, y, 0.0, f)))
        self.m_kai = {}; self.m_pin = {}; self.m_jin = R.mesh(johannes(arms=((0.05, 0.15), (0.05, 0.15))))
        self.m_win = R.mesh(wache(arms=((0.3, 1.0), (0.3, 1.0))))

    def kai_innen(self, ta):
        uv = q10(ease(ramp(ta, T_VERBOT - 0.1, T_VERBOT + 0.7)) * (1 - ease(ramp(ta, 1542.6, 1543.5)))); ur = q10(ease(ramp(ta, 1545.6, 1547.0)))
        key = (uv, ur); m = self.m_kai.get(key)
        if m is None:
            kw = dict(sitz=0.47, nod=q05(-0.12 + 0.30 * ur - 0.05 * uv), turn=q05(-0.45 * ur), guertel=(0.42, 0.22, 0.50))
            if uv > 0: kw["reach"] = (None, (0.30 + 0.30 * uv, -0.22, 0.95 + 0.38 * uv))
            elif ur > 0: kw["reach"] = (None, (0.16 + 0.04 * ur, -0.04, 0.80 + 0.33 * ur))
            m = self.m_kai[key] = self.R.mesh(KG.kaiphas_figur(**kw))
        return m

    def pet_innen(self, ta):
        us = q10(ease(ramp(ta, T_ANTW - 0.5, T_ANTW + 0.5)) * (1 - 0.5 * ease(ramp(ta, 1547.0, 1547.6)))); un = q10(ease(ramp(ta, T_NICHTS - 0.2, T_NICHTS + 0.6)) * (1 - ease(ramp(ta, T_VERBOT + 2.0, T_ANTW - 0.4))))
        key = (us, un); m = self.m_pin.get(key)
        if m is None:
            arme = mixa(mixa(((0.05, 0.15), (0.05, 0.15)), ((0.25, 0.9), (0.25, 0.9)), un), ((1.10, 1.0), (1.30, 0.75)), us)
            m = self.m_pin[key] = self.R.mesh(petrus(arms=arme, nod=q05(-0.10 * max(us, un)), lean=q05(-0.03 * un)))
        return m

    def cam_innen(self, ta):
        """5. Runde: vier ruhige Einstellungen statt einer Fahrt mit Reissschwenks (Schuss/Gegenschuss), dazwischen 0,6 s weiche Ueberblendung.
        Gibt [(Kamera, Gewicht), …] zurueck (ein oder zwei Eintraege)."""
        px, py = self.px, self.py; F = lambda a, b, t0, t1: KG.fahrt([(t0, a), (t1, b)], ta)
        E = [(T_REIN[0] - 0.4, 1530.9, (6.0, py, 1.30, 7.4, 250, 14, 40), (5.8, py, 1.30, 7.1, 248, 13.5, 40)),                   # Saal: Petrus von hinten, Kaiphas auf dem Sitz
             (1530.9, 1539.9, (px - 0.1, py + 0.15, 1.45, 4.3, 66, 7, 36), (px - 0.1, py + 0.2, 1.45, 3.8, 58, 6.5, 36)),          # Petrus von vorn ("it's Peter … denies nothing")
             (1539.9, 1543.7, (2.1, py + 0.1, 1.20, 4.4, 243, 8, 36), (2.0, py + 0.1, 1.20, 4.1, 240, 8, 36)),                     # Kaiphas ("they forbid him")
             (1543.7, T_RAUS[1] + 0.2, (px - 0.1, py + 0.25, 1.45, 4.6, 60, 7, 36), (px - 0.1, py + 0.25, 1.45, 4.2, 54, 6.5, 36))]  # Petrus und Johannes: die Antwort
        out = []
        for i, (t0, t1, a, b) in enumerate(E):
            w = (1.0 if i == 0 else ease(ramp(ta, t0 - 0.3, t0 + 0.3))) * (1.0 if i == len(E) - 1 else 1.0 - ease(ramp(ta, t1 - 0.3, t1 + 0.3)))
            if w > 0.002: out.append((F(a, b, t0 - 0.3, t1 + 0.3), w))
        return out

    def innenbild(self, ta):
        C = self.cam_innen(ta); a, cam = self._innenbild(ta, C[0][0])
        if len(C) > 1:
            b, cam_b = self._innenbild(ta, C[1][0]); w = C[1][1] / (C[0][1] + C[1][1]); a = a.astype(np.float32) * (1 - w) + b.astype(np.float32) * w
            if w > 0.5: cam = cam_b
        return a, cam

    def _innenbild(self, ta, cam):
        R = self.R; I = innen; RD = self.RD
        F = [(self.kai_innen(ta), I.place(1.42, RD / 2, 0.16, 0.0), 1.0), (self.pet_innen(ta), I.place(self.px, self.py, 0.0, PI), 1.0), (self.m_jin, I.place(self.px + 0.75, self.py + 0.95, 0.0, PI - 0.15), 1.0),
             (self.m_win, I.place(11.7, RD / 2 - 1.3, 0.0, PI), 1.0), (self.m_win, I.place(11.7, RD / 2 + 1.3, 0.0, PI), 1.0)]
        R.lights = [((6.5, 1.3, 3.9), 17.0, (1.05, 0.98, 0.84)), ((2.8, 6.6, 3.6), 13.0, (0.46, 0.42, 0.36)), ((10.2, 6.4, 3.4), 13.0, (0.42, 0.38, 0.33)), ((3.4, self.py, 2.6), 8.0, (0.30, 0.27, 0.22))]
        R.shadow(R.lights[0][0], [self.m_saal] + [(m, M) for m, M, _ in F] + self.rat, soft=0.07)
        R.env = dict(sunDir=(0.2, -0.6, 0.75), sunCol=(0.10, 0.10, 0.09), skyCol=(0.22, 0.22, 0.23), gndCol=(0.13, 0.115, 0.10), stars=0.0, fogCol=(0.70, 0.76, 0.86), zenith=(0.50, 0.62, 0.84))
        R.hide = 0.0; R.begin(cam, fog=0.0, innen=True); R.draw(self.m_saal)
        for m, M in self.rat: R.draw(m, M=M)
        for k, (m, M, _) in enumerate(F): R.draw(m, M=M, glow=tuple(c * (0.045 if k in (1, 2) else 0.0) for c in KG.BLAU))
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.36); R.lights = []; R.shadow(None)
        return a, cam

    # -------------------------------------------------------------------------------------------- Kamera aussen
    def _kamera(self):
        T2 = self.T2; zg = self.zg; G = self.W.G; HOF = self.W.HOF; kp = self.W.kp; PA = self.PA; azK = self.azK
        k0 = (self.TG[0], self.TG[1], zg + 2.0, 70.0, 250.0, 24.0, 36.0); self.K_19_20 = k0
        def g(t, p, hz, d, az, el, fov=36): return (t, (float(p[0]), float(p[1]), float(G.h(p[0], p[1])) + hz, d, az, el, fov))
        fp = lambda ta_: [(f[2], f[3]) for f in self.frauen(ta_)][1]
        KS = stadt.KAIPHAS_SAAL; zK = float(G.h(KS[0], KS[1])); azH = azK + 64 + math.degrees(_wickel(math.radians(200.0 - azK - 64))); azH2 = azK + 50 + math.degrees(_wickel(math.radians(200.0 - azK - 50))); azD = 185.0 + 0.6 * math.degrees(_wickel(math.radians(azK - 185.0))); azK = 185.0 + math.degrees(_wickel(math.radians(azK - 185.0)))
        vor = lambda m: (kp[0] + m * math.sin(math.radians(azK)), kp[1] + m * math.cos(math.radians(azK)))
        # 5. Runde: wenige, lange Einstellungen. (1) die Frauen kommen · (2) am Grab, die Kamera steht fast (1474,6–1477,6) · (3) EIN Zurueckfahren auf
        # den Garten (Ring) · (4) weiter hinaus ueber die Stadt (Brief) · (5) EINE Fahrt hinunter zu Kaiphas · (6) hinueber zu Petrus, langsamer Bogen,
        # die Festnahme im selben Bild bis 1523,3 · (7) ruhig hinueber zum Haus des Hohepriesters, Ankunft 1528,3
        self.keys1 = [(A0, k0), g(1468.4, fp(1468.6), 1.2, 18.0, 240, 14.0), g(1471.0, fp(1471.2), 1.2, 16.5, 240, 13.0), g(1474.6, T2.P(1.5, -0.8), 1.0, 12.5, 240, 13.0), g(1477.6, T2.P(1.5, -0.9), 1.0, 12.0, 243, 12.5),
                      g(1482.2, self.TG, 1.0, 120.0, 215, 38), g(1490.0, self.TG, 1.0, 140.0, 204, 41),
                      g(1497.0, self.TG, 0.0, 560.0, 192, 47), (1503.4, (-300.0, -150.0, 40.0, 1100.0, 185.0, 50.0, 36.0)),
                      (1506.6, (*vor(30.0), HOF + 4.0, 300.0, azD, 40.0, 36.0)), (1509.4, (*vor(7.0), HOF + 3.0, 56.0, azK, 40.0, 36.0)), (1511.0, (*vor(7.0), HOF + 3.0, 55.0, azK + 2, 40.0, 36.0)),
                      (1514.4, (PA[0], PA[1], HOF + 1.4, 28.0, azK + 35, 33.0, 36.0)), (1523.3, (PA[0], PA[1], HOF + 1.4, 26.5, azK + 50, 33.0, 36.0)),
                      (1526.0, ((PA[0] + KS[0]) / 2, (PA[1] + KS[1]) / 2, HOF, 480.0, (azK + 50 + azH2) / 2, 42.0, 36.0)), (1528.4, (KS[0], KS[1], zK + 6.0, 60.0, azH2, 30.0, 36.0)), (1529.6, (KS[0], KS[1], zK + 6.0, 56.0, azH2 - 0.6, 30.0, 36.0))]
        # KG.fahrt haelt nur am ersten und letzten Schluesselbild einer Liste an; damit die Kamera an den Halten wirklich ruht (und davor nicht
        # 'Schwung holt'), ist die Fahrt an den Halten in Abschnitte geteilt
        Ts = [k[0] for k in self.keys1]; cut = [0, Ts.index(1477.6), Ts.index(1511.0), Ts.index(1514.4), Ts.index(1523.3), len(Ts) - 1]
        self.abschn = [self.keys1[a:b + 1] for a, b in zip(cut[:-1], cut[1:])]
        self.kL1 = (*vor(7.0), HOF + 3.0, 55.0, azK, 40.0, 36.0); self.kL2 = (*vor(45.0), HOF + 3.0, 150.0, azK + 5, 42.0, 36.0)
        self.keys2 = [(1546.5, self.kL1), (1548.4, self.kL1), (1551.2, self.kL2)]

    def kamera(self, ta):
        if ta < 1530.0:
            for L in self.abschn:
                if ta <= L[-1][0]: return KG.fahrt(L, ta)
            return KG.fahrt(self.abschn[-1], ta)
        if ta <= 1551.2: return KG.fahrt(self.keys2, ta)
        a = np.array(self.kL2, float); b = np.array(K_20_21, float); b[4] = a[4] + _wickel(math.radians(b[4] - a[4])) * 180 / PI; u = (ta - 1551.2) / (A1 - 1551.2); u = min(1.0, max(0.0, u)); u = u * u * (3.0 - 2.0 * u)
        v = a + (b - a) * u; v[3] = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * u); return drei.Cam(v[:3], v[3], v[4], v[5], v[6])

    # -------------------------------------------------------------------------------------------- Tempelhof
    def pet_hof(self, ta):
        w = 0.5 + 0.5 * math.sin((ta - 1513.0) * 2.1); u = q10(ease(ramp(ta, 1512.6, 1513.6)) * (1 - ease(ramp(ta, 1521.4, 1522.4)))); k = (u, q10(w) if u > 0 else 0.0); m = self.m_pet.get(k)
        if m is None:
            arme = mixa(((0.05, 0.15), (0.05, 0.15)), ((1.0 + 0.5 * k[1], 1.2), (1.9 - 0.5 * k[1], 0.5)), u); m = self.m_pet[k] = self.R.mesh(petrus(arms=arme, nod=-0.08, turn=q05(0.35 * (k[1] - 0.5) * u)))
        return m

    def zeichne_hof(self, ta, cam, hell, blau=1.0):
        R = self.R; HOF = self.W.HOF; PA = self.PA; d = float(np.linalg.norm(cam.eye - np.array([PA[0], PA[1], HOF])))
        nah = 1.0 - ramp(d, 120.0, 260.0)
        if nah > 0.01 and T_HOF - 8.0 <= ta <= T_REIN[1] + 0.2:
            hell(1.35); R.draw(self.pet_hof(ta), M=innen.place(PA[0], PA[1], HOF, self.aP)); hell(1.25); R.draw(self.m_joh, M=innen.place(self.pJ[0], self.pJ[1], HOF, self.aP - 0.25))
            for (x, y, i) in self.zw: R.draw(self.m_jue[i % 3], M=innen.place(x, y, HOF, self.aP + 0.5 * math.sin(i * 2.3)))
            if True:                                                                                  # die Tempelwache wartet am Rand (15–18 m) und kommt ab T_FEST[0] (Apg 4,1–3: festgenommen werden Petrus und Johannes)
                hell(1.15)
                for i in range(6):
                    a = np.array(self.wS[i]); b = np.array(self.wZ[i]); L = float(np.linalg.norm(b - a)); s_ = float(np.clip(2.05 * (ta - T_FEST[0] - 0.12 * i), 0.0, L)); u = s_ / L
                    q = a + (b - a) * u; w = math.atan2(b[1] - a[1], b[0] - a[0]) if u < 0.999 else math.atan2((PA[1] if i % 2 == 0 else self.pJ[1]) - q[1], (PA[0] if i % 2 == 0 else self.pJ[0]) - q[0])
                    self.gW.draw(float(q[0]), float(q[1]), HOF, w, s_, stehend=u >= 0.999 or s_ <= 0.0)
            hell(1.0)
        # blaue Marken: die Zwoelf – nah klein ueber den Koepfen, fern groesser
        if blau > 0.01 and ta >= T_HOF - 1.2:
            P = [(PA[0], PA[1], HOF + 2.5), (self.pJ[0], self.pJ[1], HOF + 2.5)] + [(x, y, HOF + 2.5) for (x, y, i) in self.zw]; ein = np.array([ramp(ta, T_HOF - 1.0 + 0.12 * i, T_HOF - 0.4 + 0.12 * i) for i in range(len(P))])
            gr = float(np.clip(d / 130.0, 0.20, 7.0)) * (1.0 - 0.45 * nah); R.ctx.depth_func = "1"; self.p_b.draw(P, gr * ein, KG.BLAU, emis=0.8, alpha=0.45 * blau); R.ctx.depth_func = "<"; self.p_b.draw(P, gr * ein, KG.BLAU, emis=1.15, alpha=blau)

    # -------------------------------------------------------------------------------------------- Bilder
    KL = ((1508.6, 1512.0), (1548.0, 1552.0))                                                         # Lupe auf Kaiphas (6. Runde: er ist im steilen Hauptbild sehr klein)
    def kai_lupe_a(self, ta): return max(pulse(ta, *self.KL[0], 0.5, 0.5), pulse(ta, *self.KL[1], 0.5, 0.5))

    def kai_lupe(self, ta, t):
        """Lupenbild: Kaiphas an seinem Platz (derselbe Ort wie im Hauptbild), dieselbe Hofmenge als Figuren. 1509: er schaut ueber den Hof zu den
        Predigern hinueber; 1548–1552: von vorn – er hoert hin (Kopf zu ihnen gedreht), dann senkt er den Kopf, die Hand am Bart. Vor aussen()."""
        Wt = self.W; R = self.R; kp = Wt.kp; PA = self.PA; zwei = ta > 1530.0; Wt.kp_az = self.azK
        tp = float(np.clip(_wickel(math.atan2(PA[1] - kp[1], PA[0] - kp[0]) - math.radians(90.0 - self.azK)), -0.75, 0.75))
        if not zwei: key = (0, q10(ease(ramp(ta, 1509.2, 1510.4)))); kw = dict(nod=q05(-0.05 - 0.07 * key[1]), turn=q05(tp * key[1]))
        else:
            u = q10(ease(ramp(ta, 1550.6, 1551.6))); h = q10(ease(ramp(ta, 1549.4, 1550.6))); key = (1, u, h)
            kw = dict(nod=q05(-0.06 + 0.20 * u), turn=q05(tp * (1.0 - 0.55 * u)))
            if h > 0: kw["reach"] = (None, (0.10 + 0.07 * h, -0.20 + 0.15 * h, 0.86 + 0.52 * h))
        m = self.m_kl.get(key)
        if m is None: m = self.m_kl[key] = R.mesh(KG.kaiphas_figur(**kw))
        if not zwei: lc = KG.lupencam(kp, self.azK + 180 + 118 - 6.0 * ramp(ta, 1508.6, 1512.0), 11.0, 8.6, 1.05, 30.0)
        else: lc = KG.lupencam(kp, self.azK + 180 + 42 + 5.0 * ramp(ta, 1548.0, 1552.0), 8.0, 7.4, 1.08, 30.0)
        hg = Wt.hofgang
        def hofgang(t_): H_ = hg(t_); H_[:, 3] *= 0.0; return H_
        Wt.hofgang = hofgang; M = Wt.kp_M()
        def extra(hell): hell(1.12); self.hof_figuren(ta); hell(1.6); R.draw(m, M=M); hell(1.0)
        F0 = self.F; fx = np.array([f[0] for f in F0]); fy = np.array([f[1] for f in F0]); ok = self._sicht(lc, fx, fy, 1e5) > 0; self.F = [f for f, o_ in zip(F0, ok) if o_]   # nur die im Blickkegel der Lupe (Rechenzeit)
        try: return Wt.lupenbild(lc, t, extra=extra, sonne=sonne(ta), menge=self.menge, menge_a=1.0, kaiphas=False)
        finally: del Wt.hofgang; self.F = F0

    def aussen(self, ta, t):
        R = self.R; Wt = self.W; cam = self.kamera(ta); so = sonne(ta); HOF = Wt.HOF
        dk = 1.0 - 0.50 * pulse(ta, T_BRIEF[0] - 0.4, T_BRIEF[1] + 0.2, 1.2, 1.4)
        im_hof = ta >= T_HOF - 8.0 and float(np.linalg.norm(np.asarray(cam.eye, float) - np.array([self.PA[0], self.PA[1], HOF]))) < 520.0; ma = 0.0   # Tausch Klotz <-> Figur nur aus > 500 m
        if im_hof: ma = 1.0                                                                           # 5. Runde: kein Umwandeln Klotz -> Figur im Bild; der Tausch geschieht bei 1502,7 aus 1 km Hoehe
        Wt.kp_az = self.azK; Wt.kp_kopf = (-0.05, 0.0)
        ua = 1.0 - ease(ramp(ta, 1468.0, 1473.5))
        if ua > 0:                                                                                    # Vordaemmerung lesbar: Umgebungslicht anheben und kuehl toenen
            beg = R.begin
            def begin(*a_, **k_):
                for key in ("sunCol", "skyCol", "gndCol"): R.env[key] = tuple(v * (1.0 + (START_HELL * c - 1.0) * ua) for v, c in zip(R.env[key], START_TON))
                return beg(*a_, **k_)
            R.begin = begin
        hg = Wt.hofgang; dPA = float(np.linalg.norm(np.asarray(cam.eye, float) - np.array([self.PA[0], self.PA[1], HOF]))); gang = float(ramp(dPA, 520.0, 700.0)) if ta >= T_HOF - 8.0 else 1.0
        if gang < 1.0:                                                                                # 6. Runde: die Hofgaenger (bewegte Kloetze) schrumpften je nach Kameralage am Rand des Blickkegels –
            def hofgang(t_):                                                                          # im Flug ueber die Menge 'versanken' sie im Boden. Jetzt: solange die Kamera im Hof ist, gibt es KEINE
                H_ = hg(t_); H_[:, 3] *= (np.random.default_rng(77).random(len(H_)) < gang); return H_                                              # Hofgaenger; sie fallen einzeln (zufaellig, ganz – kein Schrumpfen) weg, waehrend die Kamera 520–700 m entfernt ist
            Wt.hofgang = hofgang
        hell = Wt.bild(cam, t, dk=dk, sonne=so, menge=self.menge if im_hof else None, menge_a=ma, kaiphas=1.5 if ta > 1500 else True, wege=float(ramp(ta, 1474.0, 1486.0)) if ta < 1486.0 else True,
                       leer=0.75 * (1.0 - ramp(ta, 1484.0, 1500.0)))
        if gang < 1.0: del Wt.hofgang
        if im_hof: hell(1.12); self.hof_figuren(ta); hell(1.0)
        if ua > 0: del R.begin
        if ta < 1492.0: self.zeichne_grab(ta, hell, cam=cam)
        # die Elf (blau): "he has appeared to them" – ihre Lichter gehen in der Stadt wieder an
        ue = ramp(ta, 1478.6, 1480.2) * (1.0 - ramp(ta, 1501.5, 1503.4))
        if ue > 0:
            d = float(np.linalg.norm(cam.eye - self.elf[0])); gr = float(np.clip(d / 130.0, 0.4, 7.0)); ein = np.array([ramp(ta, 1478.6 + 0.12 * i, 1479.3 + 0.12 * i) for i in range(11)])
            R.ctx.depth_func = "1"; self.p_b.draw(self.elf, gr * ein, KG.BLAU, emis=0.8, alpha=0.5 * ue); R.ctx.depth_func = "<"; self.p_b.draw(self.elf, gr * ein, KG.BLAU, emis=1.15, alpha=ue)
        if ta > T_HOF - 8.0 and ta < 1530.0: self.zeichne_hof(ta, cam, hell)
        if ta > 1546.0:                                                                               # "now he hears it in his own temple every day": aus zwoelf werden viele
            d = float(np.linalg.norm(cam.eye - np.array([self.PA[0], self.PA[1], HOF]))); n = int(11 + 389 * ease(ramp(ta, 1549.0, 1553.6))); gr = float(np.clip(d / 150.0, 0.30, 2.4)); af = 1.0 - ramp(ta, 1553.3, A1 - 0.15)
            ein = np.clip((11 + 389 * ease(ramp(ta, 1549.0, 1553.6))) - np.arange(n), 0, 1); R.ctx.depth_func = "1"; self.p_b.draw(self.blauV[:n], gr * ein, KG.BLAU, emis=0.5, alpha=0.25 * af); R.ctx.depth_func = "<"; self.p_b.draw(self.blauV[:n], gr * ein, KG.BLAU, emis=0.85, alpha=af)
        Wt.schluss(cam, t, 0.32)
        a = R.end(None, bloom=0.5, thr=0.95, vig=0.36); return a, cam

    def _punkte500(self):
        if self._dots is None:
            k = KG._Kachel(612, 124)
            for i in range(500): k.dot((7 + (i % 50) * 12.2, 7 + (i // 50) * 12.2), 3.6, KG.BLAU_T, 1.0)
            self._dots = k.im
        return self._dots

    def schrift(self, o, cam, ta, innen_a):
        T2 = self.T2; zg = self.zg; aus = 1.0 - innen_a
        # ---- Uhr / Kalender
        au = 1.0 - ramp(ta, 1489.6, 1490.6)
        KG.uhr(o, 7, au, zusatz="BEFORE DAWN" if ta < 1469.2 else ("SUNRISE" if ta < 1477.0 else "MORNING"))
        a7 = ramp(ta, T_7W - 0.3, T_7W + 0.2) * (1.0 - ramp(ta, 1546.5, 1547.5))
        if a7 > 0:
            x1 = 1920 - 44; x0 = x1 - 470; y0 = 42; o.plate((x0, y0, x1, y0 + 112), 0.88 * a7)
            for i in range(7):
                f = ramp(ta, T_7W + 0.2 * i, T_7W + 0.2 * i + 0.3); bx = x0 + 24 + i * 61
                o.plate((bx, y0 + 16, bx + 52, y0 + 46), 0.9 * a7, fill=(22, 30, 46), border=(70, 86, 112), radius=4)
                if f > 0: o.plate((bx + 3, y0 + 19, bx + 3 + 46 * f, y0 + 43), a7 * f, fill=AMBER, border=AMBER, radius=3)
            o.text((x0 + 24, y0 + 56), "7 WEEKS LATER", "Inter-Bold.otf", 22, AMBER, a7, "l", 1.5, shadow=False)
            o.text((x0 + 24, y0 + 84), "SHAVUOT · THE FEAST OF WEEKS (PENTECOST)", "Inter-Medium.otf", 15, TEXT_DIM, a7 * ramp(ta, 1509.2, 1509.8), "l", 0.8, shadow=False)
        # ---- Grab
        fr = self.frauen(ta); p0 = (fr[0][2], fr[0][3], float(self.W.G.h(fr[0][2], fr[0][3])) + 1.9)
        KG.schild(o, p0, "THE WOMEN", pulse(ta, 1469.6, 1473.4, 0.4, 0.5) * aus, dx=-150, dy=-110, size=28, fill=TEXT, sub="Mark 16:1–8")
        pg = (*T2.P(0.3, 0.0), zg + 1.5)
        KG.quelle(o, "AS THE GOSPELS REPORT · MARK 16 · JOHN 20", pulse(ta, 1472.6, 1481.4, 0.5, 0.5))
        # der offene Ring: nicht belegbar
        ar = ramp(ta, T_RING, T_RING + 1.2) * (1.0 - ramp(ta, 1494.0, 1496.0))
        if ar > 0:
            n = 72; ang = np.linspace(0, 2 * PI, n + 1); rr = 11.0; Q = [cam.px((self.TG[0] + rr * math.cos(a), self.TG[1] + rr * math.sin(a), zg + 0.6)) for a in ang]
            def ring(d, P):
                for i in range(n):
                    if i % 3 == 2 or Q[i] is None or Q[i + 1] is None: continue                       # offen: gestrichelt
                    d.line([P(Q[i][0], Q[i][1]), P(Q[i + 1][0], Q[i + 1][1])], fill=(*AMBER, int(255 * ar)), width=max(1, int(round(3.0 * P.k))))
            V = [q for q in Q if q is not None]
            if len(V) > 4:
                xs = [q[0] for q in V]; ys = [q[1] for q in V]
                if max(xs) - min(xs) < 2400 and max(ys) - min(ys) < 1600: blase.fein(o, min(xs) - 6, min(ys) - 6, max(xs) + 6, max(ys) + 6, ring, ss=3)
            KG.schild(o, (self.TG[0], self.TG[1], zg + 3.0), "THE EMPTY TOMB", ar * ramp(ta, T_RING + 0.6, T_RING + 1.4), dx=120, dy=-120, size=30, fill=AMBER, sub="reported · cannot be verified")
        # ---- der Brief (≈ AD 55) und die Liste der Zeugen
        ab = pulse(ta, T_BRIEF[0], T_BRIEF[1], 0.6, 0.6)
        if ab > 0:
            x0, y0 = 70, 884; o.plate((x0, y0, x0 + 640, y0 + 140), 0.86 * ab); xa, xb = x0 + 70, x0 + 560; yy = y0 + 84; u = ramp(ta, 1491.4, 1493.6)
            o.text((x0 + 26, y0 + 14), "HOW EARLY IS THE CLAIM?", "Inter-Bold.otf", 19, TEXT_DIM, ab, "l", 2.0, shadow=False)
            o.line([(xa, yy), (xb, yy)], TEXT_DIM, 1.5, 0.5 * ab); o.line([(xa, yy), (xa + (xb - xa) * u, yy)], AMBER, 4.0, ab)
            o.dot((xa, yy), 7, TEXT, ab); o.text((xa, yy + 16), "≈ AD 30", "Inter-Bold.otf", 20, TEXT, ab, "m", 1.0, shadow=False)
            a55 = ramp(ta, 1493.9, 1494.5); o.dot((xb, yy), 8, AMBER, ab * a55); o.text((xb, yy + 16), "≈ AD 55", "Inter-Bold.otf", 20, AMBER, ab * a55, "m", 1.0, shadow=False)
            o.text(((xa + xb) / 2, yy - 34), "≈ 25 YEARS", "Inter-Medium.otf", 17, TEXT_DIM, ab * a55, "m", 1.0, shadow=False)
            al = ab * ramp(ta, 1493.8, 1494.6)
            if al > 0:
                X0, Y0, X1 = 1150, 230, 1850; o.plate((X0, Y0, X1, Y0 + 560), 0.90 * al, fill=(16, 20, 30))
                o.text((X0 + 36, Y0 + 26), "A LETTER · ≈ AD 55", "Inter-Bold.otf", 30, AMBER, al, "l", 2.0, shadow=False)
                o.text((X0 + 38, Y0 + 70), "PAUL TO THE CHURCH IN CORINTH · 1 CORINTHIANS 15:3–7", "Inter-Medium.otf", 16, TEXT_DIM, al, "l", 1.0, shadow=False)
                o.line([(X0 + 36, Y0 + 104), (X1 - 36, Y0 + 104)], TEXT_DIM, 1.2, 0.5 * al)
                aw = al * ramp(ta, 1495.6, 1496.2); o.text((X0 + 38, Y0 + 122), "“… HE APPEARED TO”", "Inter-Medium.otf", 19, TEXT_DIM, aw, "l", 2.0, shadow=False)
                hp = ramp(ta, 1498.6, 1499.2); h5 = ramp(ta, 1500.2, 1500.8)
                Z = [("CEPHAS (PETER)", hp, KG.BLAU_T), ("THE TWELVE", 0.0, None), ("MORE THAN 500 AT ONCE", h5, KG.BLAU_T), ("JAMES", 0.0, None), ("ALL THE APOSTLES", 0.0, None)]; y = Y0 + 162
                for i, (s, h_, col) in enumerate(Z):
                    c = KG._mix(TEXT_DIM, col, h_) if col else TEXT_DIM; o.text((X0 + 60, y), s, "Inter-Bold.otf", 27 if h_ > 0.5 else 25, c, aw * ramp(ta, 1496.3 + 0.15 * i, 1496.8 + 0.15 * i), "l", 1.5, shadow=False)
                    if col: o.dot((X0 + 42, y + 15), 5.5, col, aw * h_)
                    y += 46
                    if i == 2:
                        a5 = aw * ramp(ta, 1501.6, 1501.95)
                        if a5 > 0: blase.einsetzen(o, self._punkte500(), X0 + 60, y + 2, a5)
                        y += 136
        KG.quelle(o, "1 CORINTHIANS 15:3–7 · WRITTEN ≈ AD 55", pulse(ta, 1494.2, T_BRIEF[1], 0.5, 0.5))
        # ---- Tempelhof
        KG.quelle(o, "ACTS 2–4", pulse(ta, 1509.5, 1526.0, 0.5, 0.5) * aus)
        HOF = self.W.HOF; PA = self.PA
        KG.schild(o, (PA[0], PA[1], HOF + 2.9), "PETER AND THE OTHERS", pulse(ta, 1513.0, 1517.6, 0.5, 0.5) * aus, dx=110, dy=-150, size=28, fill=KG.BLAU_T)
        KG.schild(o, (PA[0], PA[1], HOF + 2.9), "ARRESTED", pulse(ta, 1520.6, 1523.8, 0.4, 0.5) * aus, dx=110, dy=-150, size=28, fill=TEXT, sub="Peter and John · Acts 4:1–3")
        KG.schild(o, (*stadt.KAIPHAS_SAAL[:2], float(self.W.G.h(*stadt.KAIPHAS_SAAL[:2])) + 9.0), "BEFORE THE COUNCIL", pulse(ta, 1526.6, 1528.7, 0.4, 0.3) * aus, dx=-330, dy=90, size=28, fill=AMBER, sub="location assumed · Acts 4:5–7")

    def schrift_innen(self, o, cam, ta, a):
        px, py = self.px, self.py
        KG.schild(o, (px, py, 1.95), "PETER", pulse(ta, T_PETER, 1536.4, 0.35, 0.5) * a, dx=90, dy=-90, size=30, fill=KG.BLAU_T, )
        # der Zaehler aus der Nacht im Hof (wie k12): drei Mal – und heute keinmal
        az_ = pulse(ta, T_DREI - 0.3, T_VERBOT - 0.2, 0.4, 0.5) * a
        if az_ > 0:
            x0, y0 = 70, 868; o.plate((x0, y0, x0 + 520, y0 + 156), 0.86 * az_); o.text((x0 + 26, y0 + 12), "THAT NIGHT · IN THE COURTYARD", "Inter-Bold.otf", 17, TEXT_DIM, az_, "l", 2.0, shadow=False)
            for i in range(3):
                f = ramp(ta, 1531.7 + 0.3 * i, 1532.0 + 0.3 * i); cx = x0 + 48 + i * 50; cy = y0 + 62; o.dot((cx, cy), 15, (30, 40, 58), az_, outline=(90, 110, 140))
                if f > 0: o.dot((cx, cy), 15 * (0.6 + 0.4 * f), KG.BLAU_T, az_ * f)
            o.text((x0 + 210, y0 + 44), "DENIED 3 ×", "Inter-Bold.otf", 26, TEXT, az_ * ramp(ta, 1531.9, 1532.6), "l", 1.0, shadow=False)
            an = az_ * ramp(ta, T_NICHTS, T_NICHTS + 0.5); o.line([(x0 + 26, y0 + 96), (x0 + 494, y0 + 96)], TEXT_DIM, 1.0, 0.5 * az_)
            o.text((x0 + 26, y0 + 108), "TODAY · BEFORE THE COUNCIL", "Inter-Bold.otf", 17, TEXT_DIM, an, "l", 2.0, shadow=False); o.text((x0 + 420, y0 + 103), "0 ×", "Inter-Bold.otf", 26, AMBER, an, "l", 1.0, shadow=False)
        KG.quelle(o, "ACTS 4:5–21", pulse(ta, T_REIN[1], 1547.2, 0.5, 0.4) * a)
        # das Zitat, Wort fuer Wort
        aq = pulse(ta, T_ANTW - 0.15, 1548.0, 0.3, 0.6) * a
        if aq > 0:
            x0, y0, x1 = 70, 892, 1250; o.plate((x0, y0, x1, y0 + 118), 0.88 * aq); f1 = drei.font("Inter-Bold.otf", 34); x = x0 + 30.0; QS = drei.QS
            o.text((x, y0 + 16), "“", "Inter-Bold.otf", 34, KG.BLAU_T, aq, "l", 1.0, shadow=False); x += 22
            for i, (tw, s) in enumerate(ZITAT):
                aw = ramp(ta, tw - 0.08, tw + 0.14); w = (sum(f1.getlength(ch) for ch in s) + 1.2 * QS * (len(s) - 1)) / QS
                if x + w > x1 - 30: x = x0 + 52.0; y0 += 0
                o.text((x, y0 + 16), s + ("”" if i == len(ZITAT) - 1 else ""), "Inter-Bold.otf", 34, TEXT, aq * aw, "l", 1.2, shadow=False); x += w + 13
            o.text((x0 + 54, y0 + 74), "PETER AND JOHN · ACTS 4:20", "Inter-Medium.otf", 19, KG.BLAU_T, aq * ramp(ta, 1546.8, 1547.3), "l", 1.5, shadow=False)

    def frame(self, t):
        ta = A0 + t; R = self.R
        ai = ramp(ta, *T_REIN) * (1.0 - ramp(ta, *T_RAUS)); ai = float(np.clip((ta - T_REIN[0]) / (T_REIN[1] - T_REIN[0]), 0, 1)) * (1.0 - float(np.clip((ta - T_RAUS[0]) / (T_RAUS[1] - T_RAUS[0]), 0, 1))); ai = ai * ai * (3 - 2 * ai)
        aK = pulse(ta, 1475.3, 1478.3, 0.5, 0.5); LK = self.kammerbild(ta) if aK > 0 else None
        aS = 0.0; LS = None                                                                       # 5. Runde: Lupe 'SUNRISE' entfaellt (lag ueber dem Schild der Frauen; das Licht zeigt es)
        if aS > 0:                                                                                    # ruhiger Blick nach Osten: die Sonne geht ueber dem Oelberg auf
            LS = self.W.lupenbild(drei.Cam((500.0, 0.0, 95.0), 1500.0, 97.0, 3.0, 30.0), t, sonne=sonne(ta), wege=False, kaiphas=False)
        arr_i = cam_i = None
        if ai > 0: arr_i, cam_i = self.innenbild(ta)
        aKp = self.kai_lupe_a(ta) if ai < 0.5 else 0.0; LKp = self.kai_lupe(ta, t) if aKp > 0 else None
        if ai < 1:
            arr, cam = self.aussen(ta, t)
            if arr_i is not None: arr = arr.astype(np.float32) * (1 - ai) + arr_i.astype(np.float32) * ai
        else: arr, cam = arr_i, cam_i
        o = Overlay(cam if ai < 0.5 else cam_i)
        if ai < 1 and ai < 0.5: self.schrift(o, cam, ta, ai * 2)
        elif ai < 1: pass
        if ai >= 0.5: self.schrift_innen(o, cam_i, ta, (ai - 0.5) * 2)
        if LS is not None: KG.lupe(o, LS, (300, 330), 200, anker=None, ein=aS, titel="SUNRISE", unter=None, seite="u")
        if LKp is not None:
            kp = self.W.kp; pg = cam.px((kp[0], kp[1], kp[2] + 1.3)); KG.lupe(o, LKp, (1545, 640), 210, anker=None if pg is None else (pg[0], pg[1]), col=AMBER, titel="CAIAPHAS", unter=None, seite="u", ein=aKp)
        if LK is not None:
            pg = cam.px((*self.T2.P(0.3, 0.0), self.zg + 0.7)); KG.lupe(o, LK, (1470, 400), 215, anker=None if pg is None else (pg[0], pg[1]), ein=aK, titel="INSIDE THE TOMB", unter="as reported · John 20:5–7", seite="u")
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k19 endet auf K_19_20, k21 beginnt auf K_20_21


if __name__ == "__main__": run(Szene())
