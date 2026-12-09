"""Mitten im Grenzstreifen (15:23-16:33 der Aufnahme): die Familie steht 180 m vor dem letzten Zaun, vor ihr die Minen,
hinter ihr Tuerme, Signalzaun und Sperrgebiet; der Weg zurueck – geduckt, im Dunkeln, Suchscheinwerfer, Streife.
Nutzt das schematische Grenzmodell aus c04 (draw3d reiht es endlos aneinander; nicht massstaeblich).
Standort (Rueckmeldung 5, geprueft): Ueberliefert ist die Landung rund 180 m vor der Grenze, im 500 m breiten Schutzstreifen,
"at the edge of the heavily mined border zone" (en.wikipedia "East Germany balloon escape", dort nach J. Dornberg, Popular
Mechanics 2/1980); danach neun Stunden bis aus dem Schutzstreifen, dann 5 km Sperrgebiet. Das Transkript sagt dasselbe:
Minen und letzter Zaun (180 m) VOR ihnen, Tuerme und Signaldraht HINTER ihnen. Im Modell also: hinter Signalzaun und
Turmlinie, vor Hundelauf, Spurenstreifen und Minen – 180 Modellmeter vor dem letzten Zaun. Wie es am Landeplatz wirklich
aussah, ist nicht belegt: Weg, Haltungen, Scheinwerfer, Streife und der Wald sind Sinnbilder (im Bild gekennzeichnet).
Rueckmeldung 7 (Block 2 + Block 5): Die Grenzanlage ist eine kahle Schneise durch geschlossenen Fichtenwald (beide Seiten, bis in den
Dunst, dazwischen Wiesen; siehe _wald()); die Familie steht in einer Bucht am Waldrand. Blick nach Sueden: die Kamera hebt sich ueber die Wipfel, erst dann
sieht man Minen und letzten Zaun. Begegnung mit der Streife: die vier liegen flach hinter einem bewachsenen Feldrain, die Posten gehen
vorbei, die Handlampe streift den Rain; erst danach hebt der Vater den Kopf ("by one account" – inszeniert, so gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
from d_gemein import blende, heap, tree_geo
from c04_grenze import TREE, KY, XE, XW, patches, Grenze, X_ZONE0, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_SAND, X_MINE0, X_MINE1, X_LAST, YW

A0, A1 = 923.3, 993.0
C_AHEAD, C_BEHIND, C_BACK, C_MINE, C_WIRE, C_NEAR, C_GLOW = 935.0, 946.7, 960.5, 972.4, 974.8, 979.8, 986.3
CUTS = (C_AHEAD, C_BEHIND, C_BACK, C_WIRE, C_NEAR, C_GLOW)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
FX, FY = X_LAST + 180.0, 200.0                   # Standort der Familie im Modell: 180 m vor dem letzten Zaun = zwischen Hundelauf (225) und Turmlinie (262); in y zwischen zwei Tuermen
V_SN = 0.7                                       # Schleichtempo auf dem Rueckweg (m/s)
TAFF = (0.62, 0.30, 0.22)
SX, SY = 309.8, 136.0                             # Versteck (Sinnbild): Kamm eines bewachsenen Feldrains knapp ausserhalb des Signalzauns; die Familie liegt dahinter (+x)
GX = SX - 4.3                                     # Weg der Streife (x), wenige Meter vor dem Versteck
GY0 = 105.0                                       # Schlusseinstellung (Posten sehen das Gluehen): 22 m neben dem Turm bei y=120, damit er als Turm im Bild steht, nicht als Quader vor der Kamera
T_PAST = 985.2                                    # die Streife ist vorbei: erst jetzt hebt der Vater den Kopf
WX0, WX1 = 204.0, 252.0                           # Wald im Schutzstreifen (Sinnbild): zwischen Kolonnenweg und Turmlinie, wo keine Hundelaufanlage steht
TW2 = (X_TOWER, 400.0, 12.3)
TW = (X_TOWER, 120.0, 12.3)                      # Scheinwerfer des naechsten Turms
GEIST_A, GEIST_C, GEIST_G = 0.30, (0.40, 0.56, 0.72, 0.9), (0.045, 0.065, 0.095)   # Scheinbaeume: Deckkraft, Toenung, Eigenlicht
UNI = dict(coat=(0.36, 0.40, 0.32), legs=(0.30, 0.34, 0.28), hair=(0.20, 0.20, 0.18))

def look(eye, tgt, fov=38.0):
    """Kamera aus Augpunkt und Ziel -> Schluessel fuer campath."""
    e, t = np.asarray(eye, float), np.asarray(tgt, float); d = t - e; L = float(np.linalg.norm(d))
    return (t[0], t[1], t[2], L, math.degrees(math.atan2(d[0], d[1])), -math.degrees(math.asin(d[2] / L)), fov)

def guard(**kw):
    """Grenzposten (allgemeines Modell): Uniform, Muetze, Gewehr auf dem Ruecken."""
    a = dict(UNI); a.update(kw); f = I.figur(1.78, **a); hands = f.hands; hx, hy, hz = f.head
    f.revolve([(0.128, 0.0), (0.14, 0.05), (0.0, 0.075)], 12, (0.30, 0.34, 0.27), center=(hx - 0.01, hy, hz + 0.085))
    I.limb(f, (-0.15, -0.12, 0.80), (-0.11, 0.13, 1.66), 0.02, 0.02, (0.10, 0.10, 0.11), 6)
    f.hands = hands; return f

class Drinnen:
    name, out, DUR = "c12-drinnen", "probe-drinnen.mp4", A1 - A0
    LAY = (("peter", 0.9, 0.0), ("frank", 0.0, -0.85), ("doris", -0.35, 0.55), ("andreas", -0.75, 1.2))   # Vater vorn, aelterer Sohn rechts, Mutter mit dem juengeren dahinter
    # Rueckmeldung 6, Punkt 27 (Koerpersprache der Angst): im Stehen dicht beieinander, leicht gebeugt; die Mutter steht hinter dem Juengeren, beide Haende auf seinen Schultern
    LAY_S = (("peter", 0.70, 0.0), ("frank", 0.12, -0.52), ("doris", -0.14, 0.50), ("andreas", 0.24, 0.50))
    N_LEB, T_LEB = 24, 6.0                           # Mikrobewegung: Koepfe drehen sich langsam (sie sehen sich um), Rumpf wiegt minimal

    def __init__(self):
        self.g = g = Grenze(); self.R = R = g.R; LAY = self.LAY
        self.TL = [np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * YW], [0, 0, 1, 0], [0, 0, 0, 1.0]]) for k in (-1, 1)]
        def grp(poses, lay=LAY):
            m = Geo()
            for (key, x, y), kw in zip(lay, poses): I.put(m, I.cast(key, **kw), x, y)
            return R.mesh(m)
        N = self.N_LEB; sw = lambda i, ph=0.0: math.sin(2 * math.pi * (i / N + ph)); sh = 1.36 * 0.815                                  # Schulterhoehe des Juengeren
        self.stand = [grp((dict(lean=0.10 + 0.012 * sw(i), turn=0.25 + 0.45 * sw(i, 0.1), arms=((0.22, 0.5), (0.18, 0.4))),
                           dict(lean=0.12 + 0.012 * sw(i, 0.3), nod=0.1, turn=-0.45 + 0.30 * sw(i, 0.55), arms=((0.25, 0.9), (0.3, 1.0))),
                           dict(lean=0.10, nod=0.28 + 0.05 * sw(i, 0.7), reach=((0.36, 0.125, sh + 0.045), (0.36, -0.125, sh + 0.045))),
                           dict(nod=0.22 + 0.05 * sw(i, 0.4), turn=0.2 * sw(i, 0.85), arms=((0.12, 0.55), (0.12, 0.55)))), self.LAY_S) for i in range(N)]
        # Rueckweg: jeder schleicht mit eigenem Gehzyklus (Phase aus dem Weg: Fuesse rutschen nicht)
        self.sneak = {}
        for key, _, _ in LAY:
            zy, gs = I.gangphasen(key, 12, "schleichen", lean=0.34, nod=-0.25); self.sneak[key] = (zy, [R.mesh(f) for f in gs])
        self.wire = grp((dict(step=0.5, lean=0.50, nod=-0.35, arms=((1.15, 0.25), (0.2, 0.6))), dict(step=-0.3, lean=0.6, nod=-0.4, turn=-0.9, arms=((0.3, 0.7), (0.4, 0.6))),
                         dict(step=0.2, lean=0.45, nod=-0.3, arms=((0.6, 1.0), (0.6, 1.0))), dict(step=-0.2, lean=0.45, nod=-0.2, turn=-0.5)))
        # Streife: zwei Posten im Gehzyklus, der vordere haelt die Handlampe ruhig vor sich; zwei am Turm, einer zeigt zum Himmel
        self.pat_zy = I.zyklus(None, "walk", 1.78); self.patrol = []; lamp = (0.36, -0.20, 1.12)
        for i in range(24):
            m = Geo(); a = guard(walk=i / 24, reach=(None, lamp)); self.torch = np.asarray(a.hands[1], float).copy()
            I.put(m, a, 0, 0); I.put(m, guard(walk=(i / 24 + 0.37) % 1.0), -1.5, 0.8); self.patrol.append(R.mesh(m))
        m = Geo(); I.put(m, guard(arms=((0.1, 0.2), (2.35, 0.1)), nod=-0.45), 0, 0); I.put(m, guard(nod=-0.5, arms=((0.3, 1.2), (0.1, 0.2))), -0.3, 1.3, 0, -0.15); self.watch = R.mesh(m)
        c = Geo().revolve([(0.0, 0.0), (1.0, 1.0)], 20, (1.0, 0.95, 0.76), 0.0, smooth=False); m = Geo(); I.add(m, c, I.ry(math.pi / 2)); self.cone_m = R.mesh(m)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((4, 7), np.float32))
        rng = np.random.default_rng(12); self.maybe_p = np.concatenate([rng.uniform(-4.5, 4.5, (14, 2)), rng.uniform(0, 6.28, (14, 1)), rng.uniform(1.5, 3.2, (14, 1))], 1)
        self.maybe = R.mesh(Geo().revolve([(0.0, 0.04), (1.0, 0.04)], 14, (1, 1, 1), 1.0, smooth=False), np.zeros((14, 7), np.float32))
        self.l180 = R.lines([np.array([[x, FY, 0.25] for x in np.linspace(FX - 2.5, X_LAST, 90)], np.float32)])
        # Landeplatz (Sinnbild): die zusammengefallene Huelle und junger Wald auf der Nordostseite – "they come down in a forest"
        st = [tuple(np.array(TAFF) * a * np.array(b)) for a, b in ((0.86, (1, 1, 1)), (1.0, (1, 1, 1)), (0.86, (1, 1.25, 1)), (1.0, (1, 1.25, 1)))]
        self.HP = (FX + 2.0, FY + 12.5); self.heap = R.mesh(heap(12.0, 7.5, 1.3, stripes=st)); inst = []
        # Wald (Rueckmeldung 7, Block 5 – "viel mehr Wald, realistischer"): siehe _wald(). Der Grenzstreifen ist eine kahle Schneise durch
        # geschlossenen Fichtenwald; dazwischen Wiesen mit unregelmaessigen Raendern. Nicht belegt – Sinnbild.
        self._wald()
        self.TM = lambda k: np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * YW], [0, 0, 1, 0], [0, 0, 0, 1.0]])
        # Versteck (Rueckmeldung 7, 8:58): ein niedriger, bewachsener Feldrain; dahinter liegen die vier flach am Boden, die Kinder zwischen den
        # Eltern, je ein Arm ueber dem Kind. Die Streife geht davor vorbei, die Handlampe streift den Rain. Alles Sinnbild ("by one account").
        g = Geo(); r4 = np.random.default_rng(31)
        ys = np.linspace(-46, 46, 185); xs = np.linspace(-2.6, 2.6, 21); Xb, Yb = np.meshgrid(xs, ys)
        hb = (0.50 + 0.09 * np.sin(Yb * 0.45) + 0.05 * np.sin(Yb * 1.3 + 1.0)) * np.clip((46 - np.abs(Yb)) / 12.0, 0, 1) ** 0.7
        self.rain_x = lambda y: SX + 0.5 * math.sin((y - SY) * 0.12)
        Pb = np.stack([Xb + SX + 0.5 * np.sin(Yb * 0.12), Yb + SY, hb * np.exp(-(Xb / 0.85) ** 2) - 0.03], -1)
        cb = np.array((0.20, 0.27, 0.19)) * (1 + 0.16 * r4.normal(0, 1, (len(ys) - 1, len(xs) - 1, 1))); I.gitter(g, Pb, cb.astype(np.float32), wrap=False, out=(SX, SY, -50.0))
        def busch(x, y, z, rx, ry_, rz_, col=(0.085, 0.17, 0.115)):
            for k in range(3):
                c = tuple(np.array(col) * r4.uniform(0.8, 1.25)); I.add(g, Geo().sphere((0, 0, 0), 1.0, c, 0.0, 10, 7), I.tr(x + r4.uniform(-0.3, 0.3) * rx, y + r4.uniform(-0.45, 0.45) * ry_, z + rz_ * r4.uniform(0.45, 0.7)) @ I.sc(rx * r4.uniform(0.6, 1.0), ry_ * r4.uniform(0.6, 1.0), rz_ * r4.uniform(0.6, 1.0)))
        y = -44.0
        while y < 44.0:
            y += r4.uniform(0.9, 2.2); dy = y - 0.1
            if abs(dy) < 4.6: continue                                                        # vor der Familie: eigene, dichte Hecke (unten)
            xx = self.rain_x(SY + y) + r4.uniform(-0.35, 0.25); busch(xx, SY + y, 0.22, r4.uniform(0.4, 0.7), r4.uniform(0.5, 0.9), r4.uniform(0.40, 0.95))
            if abs(dy) > 6.0 and r4.uniform() < 0.22: I.put(g, tree_geo(), xx + 0.3, SY + y + 0.4, 0.2, 0, r4.uniform(3.0, 6.5))
        # Nacharbeit: durchgehender Sichtschutz ZWISCHEN Streifenweg und Familie – dichtes Gebuesch auf dem Rain, Oberkante rund 1,3 m (Augenhoehe der
        # Posten 1,65 m in 4,3 m Abstand: die Sichtlinie ueber die Kante trifft den Boden erst ~15 m dahinter; die Liegenden bleiben verdeckt)
        y = -4.7
        while y < 4.9:
            busch(self.rain_x(SY + y) + 0.32 + r4.uniform(-0.12, 0.12), SY + y, 0.20, r4.uniform(0.42, 0.52), r4.uniform(0.50, 0.62), r4.uniform(0.74, 0.86), col=(0.070, 0.145, 0.098)); y += r4.uniform(0.40, 0.52)
        self.F_Y = dict(peter=0.88, frank=0.33, andreas=-0.17, doris=-0.72)                   # Lage der Koepfe in y (ab SY): Eltern aussen, Kinder dazwischen, eng beieinander
        n = 0
        while n < 420:                                                                        # Gras auf dem Rain und davor/dahinter (nichts unter den Liegenden, nichts auf dem Weg der Streife)
            y = SY + r4.uniform(-9.0, 9.0); x = self.rain_x(y) + r4.uniform(-3.0, 6.5); dx = x - self.rain_x(y)
            if (0.75 < dx < 3.3 and abs(y - SY - 0.1) < 1.55) or abs(x - GX - 0.4) < 1.3: continue
            n += 1; z0 = float(np.interp(y - SY, ys, 0.50 + 0.09 * np.sin(ys * 0.45) + 0.05 * np.sin(ys * 1.3 + 1.0))) * math.exp(-(dx / 0.85) ** 2) - 0.03
            s_ = r4.uniform(0.12, 0.30) * (1.5 if abs(dx) < 0.8 else 1.0); gc = np.array((0.12, 0.23, 0.14)) * r4.uniform(0.8, 1.25)
            for _ in range(int(r4.integers(5, 9))):
                a = r4.uniform(0, 6.283); t_ = r4.uniform(0.15, 0.6); hh = s_ * r4.uniform(0.55, 1.0); b0 = (x + 0.02 * math.cos(a), y + 0.02 * math.sin(a), z0)
                I.limb(g, b0, (b0[0] + hh * t_ * math.cos(a), b0[1] + hh * t_ * math.sin(a), z0 + hh), 0.009, 0.0015, tuple(gc * r4.uniform(0.85, 1.15)), 4)
        self.rain = R.mesh(g)
        def liegt(m, key, x_kopf, y, yaw=0.0, **kw):                                          # flach auf dem Bauch, Kopf nach -x (zum Rain): stehende Figur um 90 Grad nach vorn gekippt; yaw dreht um den Kopf
            f = I.cast(key, **kw); s_ = I.CAST[key]["h"] / 1.75; q = Geo(); I.add(q, f, I.tr(0, 0, 0.145 * s_) @ I.ry(math.pi / 2)); hh = float(f.head[2])
            I.put(m, q, x_kopf + hh * math.cos(yaw), y + hh * math.sin(yaw), 0.0, math.pi + yaw)
        hz = lambda key: float(I.cast(key).head[2])
        xk = SX + 1.16; FYh = self.F_Y; self.lieg = []
        m = Geo()
        liegt(m, "frank", xk + 0.42, SY + FYh["frank"], yaw=0.16, nod=0.10, turn=0.9, reach=((0.08, 0.20, hz("frank") - 0.10), (0.08, -0.20, hz("frank") - 0.06)))
        liegt(m, "andreas", xk + 0.58, SY + FYh["andreas"], yaw=-0.14, nod=0.08, turn=-1.0, reach=((0.06, 0.17, hz("andreas") - 0.08), (0.06, -0.17, hz("andreas") - 0.05)))
        liegt(m, "doris", xk + 0.06, SY + FYh["doris"], yaw=-0.50, nod=0.10, turn=-0.75, reach=((0.085, 0.22, hz("doris") - 0.10), (-0.127, -0.52, hz("doris") - 0.40)))     # rechter Arm ueber dem Juengeren
        self.lieg3 = R.mesh(m); NP = 15
        for i in range(NP):                                                                   # der Vater: reglos, Blick knapp ueber den Rain; danach hebt er langsam den Kopf und sieht der Streife nach
            u = i / (NP - 1.0); u = u * u * (3 - 2 * u); m = Geo()
            liegt(m, "peter", xk - 0.02, SY + FYh["peter"], yaw=0.46, nod=0.06 - 0.62 * u, turn=0.85 * u, reach=((-0.156, 0.50, hz("peter") - 0.42), (0.095, -0.22, hz("peter") - 0.09)))   # linker Arm ueber dem Aelteren
            self.lieg.append(R.mesh(m))
        # Kleinzeug im gerodeten Streifen (Rueckmeldung 6, Punkt 33: leere Boeden): Grasbueschel und Steine beiderseits des Wegs – der Weg der Familie
        # (Band um FY), die Turmlinie und der Platz der Huelle bleiben frei, damit nichts durch Fuesse oder Bauteile geht
        g = Geo(); r3 = np.random.default_rng(78); n = 0
        while n < 640:
            x, y = r3.uniform(FX - 7.0, X_SIG - 1.2), FY + r3.uniform(-9.0, 6.5)
            if abs(y - FY - 0.15) < 1.75 or abs(x - X_TOWER) < 2.5 or ((x - self.HP[0]) / 8.0) ** 2 + ((y - self.HP[1]) / 5.5) ** 2 < 1.0: continue
            n += 1
            if n % 5 == 0:
                rx = r3.uniform(0.03, 0.08); c = np.array((0.25, 0.25, 0.24)) * r3.uniform(0.75, 1.15)
                I.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c), 0.0, 9, 6), I.tr(x, y, 0.2 * rx) @ I.rz(r3.uniform(0, 3.14)) @ I.sc(rx, rx * r3.uniform(0.6, 0.9), rx * r3.uniform(0.4, 0.6))); continue
            s_ = r3.uniform(0.10, 0.24); gc = np.array((0.13, 0.25, 0.15)) * r3.uniform(0.8, 1.25)
            for _ in range(int(r3.integers(5, 9))):
                a = r3.uniform(0, 6.283); t_ = r3.uniform(0.15, 0.6); hh = s_ * r3.uniform(0.55, 1.0); b0 = (x + 0.02 * math.cos(a), y + 0.02 * math.sin(a), 0.0)
                I.limb(g, b0, (b0[0] + hh * t_ * math.cos(a), b0[1] + hh * t_ * math.sin(a), hh), 0.009, 0.0015, tuple(gc * r3.uniform(0.85, 1.15)), 4)
        self.klein = R.mesh(g)

    def _wald(self):
        """Wald beiderseits der Grenzanlage (Sinnbild; so sah die Grenze im Schiefergebirge/Frankenwald aus: Fichtenforst, die Anlage als
        kahle Schneise hindurchgeschlagen). Alles in y periodisch (Abschnitt 2 x YW wird aneinandergereiht -> laeuft bis in den Dunst).
        - Schneise der Sperranlagen (letzter Zaun bis Kolonnenweg, x 60-200): kein Baum.
        - Zwischen Kolonnenweg und Turmlinie ein Waldstreifen mit geschwungenen Raendern; an den Hundelaufanlagen weicht der Rand zurueck.
        - Zweite Schneise fuer Turmlinie und Signalzaun, darin einzelne Gehoelzinseln; oestlich davon geschlossener Wald bis zum Horizont:
          die Felder des Sperrgebiets aus c04 sind bis auf unregelmaessige Wiesen (rund ein Sechstel der Flaeche) aufgeforstet.
        - Westseite: der gerade Waldrand aus c04 bekommt einen unregelmaessigen Saum bis nahe an die Grenzlinie.
        - Waldrand: niedrigere, breitere Baeume, Straeucher, davor einzelner Jungwuchs; im Bestand hoehere, schlanke Fichten.
        Sichtachsen sind fest freigelassen (nichts wird je ausgeblendet): Landestelle mit Bucht, Wiese zur Turmlinie (Blick der Familie
        nach Norden, Blick der Kamera aus der Luft auf die Familie), Weg zum Signalzaun, Rain mit Streifenweg, Posten am Turm."""
        R = self.R; rng = np.random.default_rng(2012); P2 = 2 * YW; dq = np.array(self.g.dog_y); tw_y = np.array(self.g.tower_y)
        s = lambda y, n, ph: np.sin(n * KY * y + ph); sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
        per = lambda y, q: np.min(np.abs((y[:, None] - q[None, :] + YW) % P2 - YW), 1)          # Abstand in y zur naechsten Wiederholung von q
        def tiefe(x, y):
            """> 0: im Wald (ungefaehr Meter bis zum Rand), < 0: draussen (Meter bis zum Rand)."""
            base = 207 + 4 * s(y, 3, .4) + 2.5 * s(y, 7, 1.9) + 1.5 * s(y, 13, .7) + 1.0 * s(y, 29, 2.2)
            W = base + (234.5 + 1.5 * s(y, 17, 1.0) - base) * (1 - sm((per(y, dq) - 52) / 18))                # Westrand des Waldstreifens (Bucht um jede Hundelaufanlage)
            EA = np.minimum(250 + 4 * s(y, 2, 1.1) + 3 * s(y, 5, 2.5) + 2 * s(y, 11, .3) + 1.5 * s(y, 23, 1.0), 255.0)   # Ostrand (Turmlinie bleibt frei)
            ES = 316 + 4 * s(y, 2, 2.0) + 3 * s(y, 6, .5) + 2 * s(y, 14, 1.4) + 1.0 * s(y, 31, .2)                     # Waldrand oestlich des Signalzauns
            ES = ES + (np.maximum(ES, 321.5) - ES) * (1 - sm((np.abs(y - SY) - 48) / 14))                           # hinter dem Versteck etwas weiter zurueck
            WW = -9 - 7 * (1 + 0.6 * s(y, 3, 1.7) + 0.4 * s(y, 8, .2)) - 2 * s(y, 19, .9)                            # Saum auf der Westseite
            n2 = s(y, 9, 0.3) * np.sin(x * 0.21 + 1.0) + 0.6 * s(y, 21, 2.0) + 0.5 * np.sin(x * 0.33 + y * 5 * KY)
            insel = np.minimum(np.minimum(x - 271.5, 292.0 - x), (n2 - 0.55) * 14.0)                                 # Gehoelzinseln zwischen Turmlinie und Signalzaun
            insel = np.where((per(y, tw_y) < 26) | ((y > 70) & (y < 232)), -99.0, insel)                             # nicht an den Tuermen, nicht im Blickfeld der Familie
            d = np.maximum(np.maximum(np.minimum(x - W, EA - x), x - ES), np.maximum(WW - x, insel))
            pt = patches(x, y)
            c = np.where(x > 322, (pt + 0.70) * 55.0, 99.0)                                                         # Wiesen im Sperrgebiet (Kerne der Felder aus c04)
            c = np.minimum(c, np.where(x > 300, (np.sqrt(((x - 450) / 104.0) ** 2 + (y / 108.0) ** 2) - 1.0 - 0.10 * pt - 0.08 * np.sin(x * 0.045 + y * 0.06)) * 100.0, 99.0))   # Dorf mit seiner Flur (kleiner als die Rodung in c04)
            c = np.minimum(c, np.where((x > 330) & (x < 706), np.abs(y + 7.0) - 5.5, 99.0))                          # Strasse ins Dorf
            c = np.minimum(c, np.maximum(np.maximum(226 + 0.10 * (192 - y) + 2.5 * np.sin(y * 0.3) - x, y - (192 + 2.0 * np.sin(x * 0.5))), 84 + 4 * np.sin(x * 0.2) - y))   # Wiese zur Turmlinie
            c = np.minimum(c, np.maximum(np.maximum(FX - 7.0 + 1.5 * np.sin(y * 0.6) - x, y - (FY + 18.0 + 1.5 * np.sin(x * 0.5))), FY - 12.0 - y))                  # Bucht: Landestelle, Weg hinaus
            return np.minimum(d, c), pt
        def frei(x, y):
            """Hier steht gar nichts, auch kein Jungwuchs: Anlagen, Wege der Figuren, Standorte der Kamera."""
            f = (x > -5.0) & (x < 199.5)
            f |= (np.abs(x - X_TOWER) < 6.0) | (np.abs(x - X_SIG) < 5.0)
            f |= (np.abs(x - X_DOG - 1.0) < 6.5) & (per(y, dq) < 54)
            f |= (np.abs(y - FY) < 4.0) & (x > FX - 9.0) & (x < X_SIG + 4.0)                                         # Weg der Familie zum Signalzaun
            f |= (np.abs(y - FY - 3.0) < 15.0) & (x > 286.0) & (x < 314.0)                                          # Einstellung am Signaldraht
            f |= (np.abs(y - SY) < 54.0) & (x > 295.0) & (x < SX + 9.5)                                             # Streifenweg, Rain, Versteck
            f |= ((x - self.HP[0]) / 9.5) ** 2 + ((y - self.HP[1]) / 7.0) ** 2 < 1.0                                # Huelle
            f |= np.hypot(x - (X_TOWER - 8.0), y - (GY0 - 8.0)) < 16.0                                              # Posten am Turm, Kamera davor
            f |= np.hypot(x - FX, y - FY) < 5.0
            f |= (np.abs(x - FX - 1.0) < 5.5) & (y > FY - 24.0) & (y < FY)                                        # Blick aus der Luft (von Sueden, flach) auf die Familie
            f |= (np.abs(x - FX + 5.0) < 6.0) & (np.abs(y - FY - 4.5) < 7.5)                                      # Kamera hinter der Familie (Blick nach Norden)
            ax, ay, bx, by = 300.0, 175.0, 440.0, 30.0; u = np.clip(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            f |= np.hypot(x - ax - u * (bx - ax), y - ay - u * (by - ay)) < 9.0                                   # Blick von der Landestelle auf das Dorf im Sperrgebiet
            return f
        def streu(x0, x1, rho):
            n = int((x1 - x0) * P2 * rho); return rng.uniform(x0, x1, n), rng.uniform(-YW, YW, n)
        tint = lambda n, v0=0.74, v1=1.22: rng.uniform(v0, v1, (n, 1)) * np.stack([rng.uniform(0.82, 1.28, n), np.ones(n), rng.uniform(0.82, 1.15, n)], 1)
        X, Y, H, K, T = [], [], [], [], []                                         # K: 0 Fichte, 1 schlanke Fichte, 2 breite/junge Fichte, 3 Laubgehoelz
        def setze(x, y, h, k, t=None):
            X.append(x); Y.append(y); H.append(h); K.append(k); T.append(tint(len(x)) if t is None else t)
        # (1) Waldstreifen, Inseln, Rand oestlich des Signalzauns, Saum im Westen: dicht, gemischt
        for x0, x1, rho in ((-32.0, -5.0, 0.05), (199.5, 348.0, 0.062)):
            x, y = streu(x0, x1, rho); d, pt = tiefe(x, y); u = rng.uniform(0, 1, len(x)); ok = ~frei(x, y)
            if x0 > 0: ok &= u < np.where(x < 318, 1.0, 1.0 - 0.35 * sm((x - 318) / 30.0)) + (d <= 0)                 # nach Osten etwas lichter (geht in die Dichte von c04 ueber)
            drin = ok & (d > 0); x_, y_, d_ = x[drin], y[drin], d[drin]; n = len(x_); rand = 1 - sm(d_ / 11.0)
            nah = np.hypot(x_ - FX, y_ - FY) < 62.0                                                                  # um die Landestelle juengerer Bestand: die Kamera sieht darueber bis zum letzten Zaun
            hmax = np.where(x_ > 300, 13.0 + 6.0 * sm((x_ - 316) / 30.0), np.where(x_ < 0, 15.0, 13.5)); hmin = np.where(x_ > 300, 9.0 + 2.0 * sm((x_ - 316) / 30.0), 7.5)
            h = rng.uniform(hmin, hmax); h = np.where(nah & (x_ < 300), rng.uniform(5.5, 9.5, n), h) * (1 - 0.42 * rand * rng.uniform(0.3, 1.0, n))
            v = rng.uniform(0, 1, n); k = np.where(v < 0.30 + 0.25 * (1 - rand), 1, 0); k = np.where(v > 1 - 0.34 * rand, 2, k); k = np.where(v > 1 - 0.13 * rand, 3, k)
            jung = rng.uniform(0, 1, n) < 0.10; h = np.where(jung, rng.uniform(1.8, 4.5, n), h); k = np.where(jung, 2, k)   # Unterwuchs
            h = np.where(k == 3, np.minimum(h * 0.7, rng.uniform(3.0, 7.5, n)), h); setze(x_, y_, h, k)
            vor = ok & (d <= 0) & (d > -9.0) & (rng.uniform(0, 1, len(x)) < 0.26 * np.exp(d / 3.2)); n = int(vor.sum())    # Jungwuchs und Straeucher vor dem Rand
            setze(x[vor], y[vor], rng.uniform(1.2, 4.2, n), np.where(rng.uniform(0, 1, n) < 0.4, 3, 2))
        # (2) Sperrgebiet: die Felder aus c04 aufforsten (gleiche Baeume, gleiche Dichte wie dort -> kein Muster), Wiesen bleiben
        x, y = streu(345.0, 1150.0, 0.024); d, pt = tiefe(x, y); m = (d > 0) & ~frei(x, y) & ((pt < 0.15) | (((x - 445) / 150.0) ** 2 + (y / 125.0) ** 2 < 1.0 + 0.25 * pt)); x, y, d = x[m], y[m], d[m]; n = len(x)
        h = rng.uniform(11, 19, n) * (1 - 0.40 * (1 - sm(d / 13.0)) * rng.uniform(0.3, 1.0, n)); v = rng.uniform(0, 1, n)
        setze(x, y, h, np.where(v < 0.30, 1, np.where(v > 0.93, 2, 0)), rng.uniform(0.75, 1.25, (n, 1)) * np.stack([rng.uniform(0.9, 1.1, n), np.ones(n), rng.uniform(0.9, 1.15, n)], 1))
        # (3) Beimischung im ganzen nahen Wald (auch zwischen den Baeumen aus c04): Unterwuchs, schlanke Fichten, am Wiesenrand Laubgehoelz
        x, y = streu(322.0, 820.0, 0.020); d, pt = tiefe(x, y); u = rng.uniform(0, 1, len(x))
        m = (d > -6.0) & ~frei(x, y) & (u < (1.0 - 0.8 * sm((x - 345) / 440.0)) * np.where(d > 0, 1.0, 0.5 * np.exp(d / 3.0))); x, y, d = x[m], y[m], d[m]; n = len(x)
        v = rng.uniform(0, 1, n); aussen = d <= 4.0
        k = np.where(aussen, np.where(v < 0.45, 3, 2), np.where(v < 0.45, 1, 2)); h = np.where(k == 1, rng.uniform(12, 20, n), rng.uniform(2.0, 6.5, n)); setze(x, y, h, k)
        # (3b) vor dem letzten Zaun (zwischen Zaun und Grenzlinie): niedriges Gestruepp in Flecken – nie so hoch, dass es Zaun oder Grenzlinie verdeckt
        x, y = streu(6.0, 53.0, 0.05); n2 = s(y, 6, 1.0) * np.sin(x * 0.11) + 0.7 * s(y, 15, 0.4) + 0.5 * np.sin(x * 0.23 + y * 11 * KY)
        m = rng.uniform(0, 1, len(x)) < 0.9 * sm((n2 - 0.1) / 0.9) + 0.04; x, y = x[m], y[m]; n = len(x)
        setze(x, y, np.minimum(rng.uniform(0.7, 3.6, n), 0.07 * x + 0.5), np.where(rng.uniform(0, 1, n) < 0.55, 3, 2))
        # (3b2) Vorgelagertes Hoheitsgebiet (zwischen letztem Zaun und Grenzlinie): wurde selten gepflegt und wuchs zu – einzelne junge Birken und
        # Fichten in Gruppen (Annahme, nicht belegt). Abstand zum Zaun, damit er frei steht.
        x, y = streu(4.0, 50.0, 0.012); n2 = s(y, 4, 2.1) * np.sin(x * 0.13 + 1.2) + 0.7 * s(y, 10, 0.9)
        m = rng.uniform(0, 1, len(x)) < 0.75 * sm((n2 - 0.15) / 0.8) + 0.05; x, y = x[m], y[m]; n = len(x)
        setze(x, y, rng.uniform(3.5, 8.0, n) * (0.6 + 0.4 * sm((50.0 - x) / 20.0)), np.where(rng.uniform(0, 1, n) < 0.5, 3, np.where(rng.uniform(0, 1, n) < 0.5, 1, 0)))
        # (3c) Geruempel der Rodung (Rueckmeldung 7, Block 8 – historisch genauer): Das Sicht- und Schussfeld war abgeholzt, aber keine Wiese.
        # Wirklich kahl (gepfluegt/gespritzt) waren nur Kontrollstreifen, Kolonnenweg und der Minenstreifen zwischen den Zaeunen. Dazwischen:
        # Baumstuempfe, Stockausschlag, niedriges Gebuesch, vereinzelt Jungfichten – alles unter Zaunhoehe. (Die Breite der Schneise ist im
        # Modell gedehnt, "not to scale".) Stuempfe = Art 4.
        for x0, x1 in ((64.0, 103.5), (135.5, 171.0)):
            x, y = streu(x0, x1, 0.045); n2 = s(y, 5, 0.6) * np.sin(x * 0.17 + 0.4) + 0.6 * s(y, 12, 1.9) + 0.5 * np.sin(x * 0.29 + y * 9 * KY)
            m = rng.uniform(0, 1, len(x)) < 0.35 + 0.55 * sm((n2 + 0.2) / 1.0); x, y = x[m], y[m]; n = len(x); v = rng.uniform(0, 1, n)
            k = np.where(v < 0.42, 4, np.where(v < 0.80, 3, 2)); h = np.where(k == 4, rng.uniform(0.25, 0.6, n), np.where(k == 3, rng.uniform(0.6, 2.0, n), rng.uniform(0.8, 2.4, n)))
            setze(x, y, h, k)
        X, Y, H, K, T = (np.concatenate(a) for a in (X, Y, H, K, T)); I_ = np.concatenate([np.stack([X, Y, np.zeros_like(X), H], 1), T], 1).astype(np.float32)
        col = np.array(TREE); st = (0.16, 0.13, 0.11); geos = []
        geos.append(tree_geo())
        g1 = Geo(); g1.revolve([(0.022, 0.0), (0.018, 0.34)], 5, st, smooth=False)                                    # schlanke Fichte: langer Stamm, drei Etagen
        g1.revolve([(0.165, 0.30), (0.075, 0.54), (0.0, 0.60)], 7, tuple(col * 0.94), smooth=False); g1.revolve([(0.13, 0.50), (0.055, 0.74), (0.0, 0.80)], 7, tuple(col * 1.02), smooth=False)
        g1.revolve([(0.09, 0.70), (0.0, 1.0)], 7, tuple(col * 1.12), smooth=False); geos.append(g1)
        g2 = Geo(); g2.revolve([(0.03, 0.0), (0.03, 0.10)], 5, st, smooth=False)                                      # breite, bis unten beastete Fichte (Waldrand, Jungwuchs)
        g2.revolve([(0.31, 0.07), (0.13, 0.46), (0.0, 0.56)], 7, tuple(col * 1.04), smooth=False); g2.revolve([(0.20, 0.42), (0.0, 1.0)], 7, tuple(col * 1.16), smooth=False); geos.append(g2)
        g3 = Geo(); g3.revolve([(0.022, 0.0), (0.016, 0.30)], 5, (0.20, 0.18, 0.15), smooth=False); lc = (0.095, 0.165, 0.105); rk = np.random.default_rng(5)   # Laubgehoelz (Birke, Eberesche, Hasel): lockere Krone aus mehreren Ballen bis fast zum Boden
        for cx, cy, cz, rr, rz_ in ((0.0, 0.0, 0.50, 0.21, 0.30), (0.10, 0.06, 0.36, 0.17, 0.20), (-0.11, 0.05, 0.40, 0.16, 0.22), (0.02, -0.12, 0.34, 0.15, 0.18), (-0.03, 0.03, 0.74, 0.15, 0.24), (0.07, -0.04, 0.64, 0.14, 0.20)):
            I.add(g3, Geo().sphere((0, 0, 0), 1.0, tuple(c * rk.uniform(0.85, 1.18) for c in lc), 0.0, 7, 5), I.tr(cx, cy, cz) @ I.sc(rr, rr, rz_))
        geos.append(g3)
        g4 = Geo(); g4.revolve([(0.42, 0.0), (0.34, 0.9), (0.30, 1.0), (0.0, 1.0)], 7, (0.24, 0.20, 0.16), smooth=False); geos.append(g4)   # Baumstumpf
        self.forst = [R.mesh(geos[k], I_[K == k]) for k in range(5)]; self.n_wald = len(I_)
        tl = Geo(); tl.revolve([(0.23, 0.16), (0.0, 1.0)], 4, tuple(c * 1.04 for c in TREE), smooth=False)            # ferne Kacheln: einfacher Kegel (wie c04)
        gross = I_[I_[:, 3] > 5.0]; self.forst_lo = R.mesh(tl, gross); duenn = gross[::3].copy(); duenn[:, 3] *= 1.25; self.forst_ff = R.mesh(tl, duenn)
        # (4) Weitsicht nach Osten (x > 1150): auch dort Wald statt Feldmuster, einfache Kegel wie die fernen Baeume aus c04
        x, y = streu(1150.0, XE, 0.0226); pt = patches(x, y); m = (pt < 0.15) & (pt > -0.70 + 0.2 * rng.uniform(-1, 1, len(x))); x, y = x[m], y[m]; n = len(x)
        self.forst_x = R.mesh(tl, np.stack([x, y, np.zeros(n), rng.uniform(11, 19, n), rng.uniform(0.7, 1.2, n), rng.uniform(0.75, 1.25, n), rng.uniform(0.7, 1.3, n)], 1).astype(np.float32))
        # Aufwuchs auf der Wiese suedlich der Landestelle: junge Baeume, lichter werdend (niedrig: die Kamera sieht aus der Luft darueber auf die Familie)
        r2 = np.random.default_rng(12); ja = []
        while len(ja) < 46:
            x, y = r2.uniform(229.0, 252.0), FY - 10.0 - 58.0 * r2.uniform() ** 1.6
            if (abs(x - FX - 1.0) < 5.5 and y > FY - 18.0) or (x - self.HP[0]) ** 2 + (y - self.HP[1]) ** 2 < 64.0: continue
            ja.append([x, y, 0.0, r2.uniform(1.6, 3.6), *(r2.uniform(0.8, 1.15) * np.array([r2.uniform(0.9, 1.1), 1, r2.uniform(0.9, 1.15)]))])
        self.jung = R.mesh(tree_geo(), np.array(ja, np.float32))
        # Scheinbaeume (Rueckmeldung 7, Block 6): wo der Wald nur fuer die Sicht ausgespart ist (Wiesen, Bucht, Sichtachsen oestlich des
        # Kolonnenwegs), stehen durchsichtige Baeume – "hier steht eigentlich Wald". Die Sperranlagen selbst (letzter Zaun bis Kolonnenweg)
        # waren wirklich kahl und bleiben es. Nichts auf Bauteilen, Wegen der Figuren, Huelle, Versteck.
        rg = np.random.default_rng(77); n = int((372.0 - 199.5) * P2 * 0.024); x, y = rg.uniform(199.5, 372.0, n), rg.uniform(-YW, YW, n); d, pt = tiefe(x, y)
        hart = (np.abs(x - X_TOWER) < 4.0) | (np.abs(x - X_SIG) < 3.2) | ((np.abs(x - X_DOG - 1.0) < 6.5) & (per(y, dq) < 54))
        hart |= (np.abs(y - FY) < 3.0) & (x > FX - 9.0) & (x < X_SIG + 4.0)
        hart |= ((x - self.HP[0]) / 10.0) ** 2 + ((y - self.HP[1]) / 7.5) ** 2 < 1.0
        hart |= (np.abs(y - SY) < 50.0) & (x > GX - 3.0) & (x < SX + 5.5)
        hart |= (np.hypot(x - FX, y - FY) < 4.0) | (np.hypot(x - (X_TOWER - 3.0), y - GY0) < 5.0)
        hart |= (x > 322) & (np.sqrt(((x - 450) / 104.0) ** 2 + (y / 108.0) ** 2) < 1.05)                              # Dorf und Flur: wirklich offen
        m = ((d <= 0) | frei(x, y)) & ~hart; x, y = x[m], y[m]; n = len(x); kk = rg.uniform(0, 1, n) < 0.4
        self.geist_I = [np.stack([x[q], y[q], np.zeros(q.sum()), rg.uniform(7.0, 13.5, q.sum()), *(np.ones(q.sum()),) * 3], 1).astype(np.float32) for q in (~kk, kk)]
        self.geist = [R.mesh(geos[k], self.geist_I[k]) for k in (0, 1)]

    def fam(self, ta):
        """Ort der Familie auf dem Rueckweg (Sinnbild)."""
        if ta < C_BACK: return FX
        if ta < C_WIRE: return FX + 6.0 + V_SN * (ta - C_BACK)
        if ta < C_NEAR: return X_SIG - 3.6
        return SX + 2.2

    def spot(self, ta):
        """Bodenpunkt des Suchscheinwerfers."""
        if ta < C_BACK: return np.array([FX + 28 + 26 * math.sin(ta * 0.35), 150 + 22 * math.sin(ta * 0.23 + 1), 0.0])
        if ta < C_WIRE:
            u = (ta - C_BACK) / (C_MINE - C_BACK); px = self.fam(ta); return np.array([px - 11 + 4 * math.sin(u * 3), FY + 26 - 34 * u, 0.0])
        if ta < C_NEAR: return np.array([262 + 26 * math.sin(ta * 0.5), 185 + 12 * math.sin(ta * 0.31), 0.0])
        return np.array([280 + 13 * math.sin(ta * 0.33), 132 + 24 * math.sin(ta * 0.21 + 0.5), 0.0])                      # waehrend sie im Versteck liegen: der Turm sucht den Streifen hinter der Streife ab

    def streife(self, ta):
        """Streife am Versteck: (y des vorderen Postens, Zielpunkt der Handlampe, Anteil des Schwenks zum Rain)."""
        gy = SY + 5.0 - 1.38 * (ta - 980.0); w = pulse(ta, 980.5, 983.3, 0.5, 0.6); u = ramp(ta, 981.0, 983.9)
        vor = np.array([GX - 0.3, gy - 6.0, 0.0]); rain = np.array([SX + 0.30, gy - 2.6, 1.78])                    # Kegel streift die OBERKANTE der Hecke
        return gy, vor * (1 - w) + rain * w, w

    def cam(self, ta):
        px = self.fam(ta); p0, p1, p2, p3 = (self.fam(c) for c in (C_BACK, C_MINE - 1e-3, C_MINE, C_WIRE - 1e-3)); pa, pb = self.fam(968.4), self.fam(973.2)
        K = [(A0, (215, FY + 30, 4, 470, 0, 19)), (930.5, (196, FY + 16, 3, 270, -4, 17)), (C_AHEAD, (194, FY + 14, 3, 248, -7, 16)),
             # Blick nach Sueden: aus Augenhoehe hinter ihnen (Wald vor ihnen), dann hebt sich die Kamera ruhig ueber die Wipfel – Minen und letzter Zaun kommen ins Bild
             (C_AHEAD, look((FX + 4.6, FY + 1.2, 1.9), (FX - 30, FY - 1, 1.7))), (938.4, look((FX + 5.6, FY + 1.5, 2.6), (FX - 40, FY - 1.5, 1.4))), (942.6, look((FX + 10.5, FY + 2.2, 16.5), (FX - 78, FY - 2, 0.0))), (C_BEHIND, look((FX + 11.5, FY + 2.4, 20.0), (FX - 84, FY - 2, 0.0))),
             (C_BEHIND, look((FX - 5.4, FY + 2.6, 1.9), (FX + 26, FY - 40, 2.5))), (950.6, look((FX - 5.4, FY + 3.4, 2.6), (X_TOWER + 8, 132, 6.0))),
             (953.6, look((FX - 4.6, FY + 6, 5.0), (X_SIG + 10, FY - 46, 1.0))), (C_BACK, look((FX + 14, FY + 22, 24.0), (X_ZONE1 + 120, FY - 150, 0.0))),
             # ein Zug statt Schnitt (Rueckmeldung 7, Block 6: 8:45-8:47): die Kamera faehrt seitlich vor ihnen her und senkt sich zu den Minen
             (C_BACK, look((p0 + 6.4, FY - 3.4, 1.25), (p0 + 1.0, FY + 0.4, 1.05))), (968.4, look((pa + 7.3, FY - 4.3, 1.36), (pa + 1.3, FY + 0.7, 1.0))),
             (973.2, look((pb + 7.6, FY - 2.3, 0.5), (pb + 0.4, FY + 0.2, 0.85))), (C_WIRE, look((p3 + 7.6, FY - 2.6, 0.45), (p3 + 0.4, FY + 0.2, 0.85))),
             (C_WIRE, look((X_SIG + 9.0, FY + 9.0, 1.6), (X_SIG - 3, FY - 2.2, 1.3), 21)), (C_NEAR, look((X_SIG + 7.6, FY + 10.4, 1.8), (X_SIG - 3, FY - 3.0, 1.3), 21)),
             # Versteck: tief hinter den Liegenden, Blick ueber den Rain auf den Weg der Streife; fast unbewegt
             # Versteck: Kamera auf der Seite der Familie, leicht erhoeht – vorn die Liegenden im Dunkeln, dahinter ueber der Hecke die Posten
             (C_NEAR, look((SX + 7.4, SY + 3.3, 3.25), (SX - 1.0, SY - 0.1, 0.45))), (C_GLOW, look((SX + 7.0, SY + 2.8, 3.35), (SX - 1.0, SY - 0.5, 0.45))),
             (C_GLOW, look((X_TOWER - 10, GY0 - 13, 1.5), (X_TOWER + 4, GY0 + 1, 4.6))), (A1, look((X_TOWER - 9, GY0 - 11.5, 1.5), (X_TOWER + 5, GY0 + 2.5, 5.4)))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cone(self, a, b, r, alpha):
        a, b = np.asarray(a, float), np.asarray(b, float); v = b - a; L = float(np.linalg.norm(v)); x = v / L
        y = np.cross((0, 0, 1.0) if abs(x[2]) < 0.9 else (1.0, 0, 0), x); y /= np.linalg.norm(y); z = np.cross(x, y)
        M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x * L, y * r, z * r, a
        self.R.draw(self.cone_m, M, alpha=alpha, lit=0)

    def weich(self, a, b, r, alpha):
        """Suchscheinwerfer mit weichem Rand (Rueckmeldung 6): vier ineinanderliegende Kegel, aussen schwach, zur Achse hin dichter – keine harte Kante."""
        for rf, af in ((1.0, 0.14), (0.76, 0.20), (0.54, 0.28), (0.34, 0.38)): self.cone(a, b, r * rf, alpha * af)

    def frame(self, t):
        return blende(self, t, A0, CUTS)

    def bild(self, ta):
        R, g = self.R, self.g; t = ta - A0; cam = self.cam(ta); o = Overlay(cam); X, Y = 96, 92
        def head(s, a, col=TEXT_DIM, size=24):                                         # nur Benennungen (Datum, Blickrichtung), klein
            o.text((X, Y), s, "Inter-Bold.otf", size, col, a, "l", 3.0)
        fade = min(ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1))
        P = lambda a, b, fi=0.3, fo=0.8: pulse(ta, a, b, fi, fo)
        px = self.fam(ta); S = self.spot(ta); near = ta >= C_AHEAD
        # Licht: Suchscheinwerfer am Boden, schwaches Mondlicht bei der Familie, Handlampe der Streife
        sl = 1.0 if ta < C_NEAR else 0.6 if ta >= C_GLOW else 0.38
        L = [((S[0], S[1], 5.0), 34.0, tuple(c * 1.7 * sl for c in (1.0, 0.95, 0.78))), ((px + 1.5, FY - 2.5, 3.2), 11.0, (0.40, 0.48, 0.68) if near else (0.30, 0.36, 0.52)) if not (C_NEAR <= ta < C_GLOW) else ((SX + 3.6, SY + 1.5, 2.2), 7.5, (0.13, 0.17, 0.27))]
        gy, lt, lw = self.streife(ta)                                                  # Streife geht vor dem Rain vorbei; die Handlampe streift ihn
        if C_NEAR <= ta < C_GLOW: L.append(((lt[0] - 2.2 * lw - 0.6 * (1 - lw), lt[1] + 0.5, lt[2] * lw + 1.1 * (1 - lw) + 0.1), 6.5 - 3.3 * lw, (1.5, 1.32, 0.95)))   # am Rain: Licht nur auf der Postenseite der Hecke (Reichweite endet vor den Liegenden)
        if ta >= C_GLOW: L.append(((X_TOWER - 5.5, GY0 - 2.5, 2.6), 13.0, (1.0, 0.88, 0.66)))
        if C_BEHIND <= ta < C_BACK: L.append(((445.0, 0.0, 14.0), 120.0, tuple(c * (0.25 + 0.75 * P(952.8, C_BACK)) for c in (0.95, 0.72, 0.45))))
        b0 = R.begin
        def begin(c, **kw):                                                            # draw3d setzt eigene Lichter: hier ersetzen
            R.lights = L
            if near: R.env.update(sunCol=(0.50, 0.60, 0.84), skyCol=(0.17, 0.21, 0.32))
            b0(c, **kw)
        R.begin = begin
        try: g.draw3d(400.0 + t, cam, path=False)
        finally: del R.begin
        def again(mesh, k, col=AM):
            if k <= 0.01: return
            R.tiles = self.TL; R.ctx.depth_func = "<="; R.draw(mesh, glow=tuple(c * k for c in col)); R.ctx.depth_func = "<"; R.tiles = []
        # Hervorhebungen am Modell (im Takt des Sprechers)
        mines = max(P(930.7, 933.2), P(943.6, 946.6))
        if mines > 0.01:
            R.tiles = self.TL; R.draw(g.mine_mesh, emis=3.0 * mines * (0.8 + 0.2 * math.sin(ta * 5)), tint=(0.9, 0.2, 0.15, 0.0)); R.tiles = []; again(g.p_mid, 0.5 * mines, RD)
        again(g.towers, 0.5 * max(P(933.2, 934.9), P(950.4, 952.0), P(976.8, 979.6)))
        again(g.p_last, 0.6 * P(938.8, 943.5)); again(g.p_sig, 0.5 * P(952.0, 953.2))
        wv = max(P(952.0, 953.4), P(974.8, 979.7))
        if wv > 0.01: R.tiles = self.TL; R.line(g.alarm_wire, AMBER, 2.4, wv, 3.0 + 1.5 * math.sin(ta * 9), depth=False); R.tiles = []
        again(g.village, 0.35 * P(952.8, 958.0))
        if C_AHEAD <= ta < C_BEHIND: R.line(self.l180, AMBER, 3.0, P(938.8, C_BEHIND), 2.0, to=ramp(ta, 938.8, 941.4), dash=4.0, depth=False)
        # Landeplatz: Huelle und junger Wald (nur solange man dort ist)
        weit = ta < C_AHEAD or C_BEHIND - 3.0 < ta < C_BACK                             # Weitsicht: Waldstuecke bis in den Dunst (vereinfacht), sonst nur die naechsten Abschnitte
        R.tiles = [self.TM(-1), self.TM(1)]
        for m in self.forst: R.draw(m)
        R.tiles = []; R.draw(self.jung); R.draw(g.trees_s)                              # c04 laesst den Wald suedlich der Kamera im mittleren Abschnitt weg; hier steht er (die Kamera ist nie dort unten)
        for k in range(2, 13 if weit else 5):
            for sg in (-1, 1): R.draw(self.forst_lo if k < 5 else self.forst_ff, self.TM(sg * k))
        if weit:
            for k in range(-3, 4): R.draw(self.forst_x, self.TM(k))
        if True: R.draw(self.heap, I.place(self.HP[0], self.HP[1], 0.0, 0.35))
        if near and ta < C_WIRE: R.draw(self.klein)
        if ta >= C_NEAR - 0.5: R.draw(self.rain)                                       # bleibt bis zum Schluss stehen (sprang sonst 0,5 s nach dem Schnitt weg)
        # Familie (weiche Bodenschatten, damit sie auf dem Boden stehen)
        hl = lambda *ab: tuple(c * 0.24 * max(P(a, b) for a, b in ab) for c in AM)
        if ta < C_GLOW:
            rot = math.pi if ta < C_BEHIND else 0.0; cr, sr = math.cos(rot), math.sin(rot)
            if ta < C_NEAR: I.schatten(R, cam, [(px + x * cr - y * sr, FY + x * sr + y * cr, 0.0, 0.40 if key != "andreas" else 0.30) for key, x, y in (self.LAY_S if ta < C_BACK else self.LAY)], 0.45)
        st = self.stand[int(t / self.T_LEB * self.N_LEB) % self.N_LEB]
        if ta < C_BEHIND: R.draw(st, I.place(FX, FY, 0, math.pi), glow=hl((926.9, 930.7), (935.1, 938.6)))
        elif ta < C_BACK: R.draw(st, I.place(FX, FY, 0, 0.0), glow=hl((946.8, 948.6)))
        elif ta < C_WIRE:
            weg = V_SN * (ta - C_BACK) + 3.0
            for i, (key, x, y) in enumerate(self.LAY):
                zy, ms = self.sneak[key]; R.draw(ms[int((weg / zy + 0.31 * i) * 12) % 12], I.place(px + x, FY + y, 0, 0.0), glow=hl((966.0, 969.4)) if key in ("frank", "andreas") else (0, 0, 0))
        elif ta < C_NEAR: R.draw(self.wire, I.place(px, FY, 0, 0.0))
        elif ta < C_GLOW:                                                              # im Versteck: reglos, bis die Streife vorbei ist; dann hebt der Vater den Kopf
            R.draw(self.lieg3, glow=(0.03, 0.035, 0.05)); R.draw(self.lieg[int(round(ramp(ta, T_PAST + 0.1, T_PAST + 1.0) * (len(self.lieg) - 1)))], glow=(0.03, 0.035, 0.05))
        if C_MINE - 0.3 <= ta < C_WIRE:                                                # wo liegt eine Mine? rote Flecken flackern auf (niemand weiss es)
            q = self.maybe_p; a = np.clip(np.sin(ta * q[:, 3] + q[:, 2]), 0, 1) ** 2 * P(C_MINE, C_WIRE, 0.3, 0.3)
            D = np.stack([px + 1.6 + q[:, 0], FY + q[:, 1], np.full(14, 0.10), 0.24 * (a > 0.25), a * 1.0, a * 0.16, a * 0.10], 1).astype(np.float32)
            R.draw(R.instances(self.maybe, D), emis=2.6, lit=0)
        if C_NEAR <= ta < C_GLOW:                                                      # Streife mit Handlampe
            M = I.place(GX, gy, 0, -math.pi / 2); I.schatten(R, cam, [(GX, gy, 0.0, 0.40), (GX + 0.8, gy + 1.5, 0.0, 0.40)], 0.4)
            R.draw(self.patrol[int((SY + 30.0 - gy) / self.pat_zy * 24) % 24], M)
            h = (M @ np.append(self.torch, 1.0))[:3]; self.weich(h, lt + 0.85 * lw * (lt - h), 0.95 - 0.10 * lw, 0.26 - 0.10 * lw)   # am Rain laeuft der Kegel ueber die Heckenkante hinaus – knapp ueber die Liegenden hinweg
        if ta >= C_GLOW:
            R.draw(self.watch, I.place(X_TOWER - 3.0, GY0, 0, 0.75))
            a = pulse(ta, 986.6, 992.6, 1.2, 1.6) * (0.8 + 0.2 * math.sin(ta * 9) * math.sin(ta * 3.1))
            R.draw(R.instances(self.mark, np.array([[X_TOWER + 560, 660, 330.0, 9.0, 1.0, 0.60, 0.22]], np.float32)), emis=3.2 * a, lit=0, alpha=0.999 * min(1, a) + 0.0005)
        # Suchscheinwerfer: Lichtkegel vom Turm, Lampe
        if near and ta < C_GLOW:
            tw = TW2 if C_BACK <= ta < C_WIRE else TW                                 # auf dem Rueckweg leuchtet der Turm noerdlich von ihnen
            if not (C_BACK <= ta < C_WIRE): self.weich(tw, S, 4.6, (0.085 if ta < C_BEHIND else 0.06 if ta < C_NEAR else 0.05))   # nah an der Kamera nur der Lichtfleck am Boden; schmaler und mit weichem Rand
            R.draw(R.instances(self.mark, np.array([[*tw, 0.45, 1.0, 0.95, 0.8]], np.float32)), emis=4.0, lit=0)
        # Scheinbaeume: durchsichtig, ganz zuletzt. Erst nur Tiefe, dann Farbe – so liegt je Bildpunkt nur EINE Schicht (kein Aufsummieren zu Nebel);
        # nichts direkt vor der Linse
        e = np.asarray(cam.eye, float)
        for gi, gm in zip(self.geist_I, self.geist):
            q = gi[(np.hypot(gi[:, 0] - e[0], gi[:, 1] - e[1]) > 0.33 * gi[:, 3] + 9.0) | (e[2] > gi[:, 3] + 2.0)]; gq = R.instances(gm, q)
            R.tiles = [self.TM(k) for k in ((-4, -3, -2, -1, 1, 2, 3, 4) if weit else (-1, 1))]
            R.draw(gq, depth_only=True)
            R.ctx.depth_func = "<="; R.draw(gq, alpha=GEIST_A, tint=GEIST_C, glow=GEIST_G); R.ctx.depth_func = "<"; R.tiles = []
        # Schrift: nur Benennungen (Datum, Blickrichtung, Bauteile, Zahlen) – alles andere zeigt das Modell
        if ta < C_AHEAD:
            head("4 JULY 1979 · NIGHT", P(A0 + 0.6, 929.0, 0.4, 0.6))
            o.tag((FX, FY, 2.0), "THE FAMILY", P(926.9, C_AHEAD - 0.4), 80, -110, 24, AMBER)
            o.tag((0, FY - 60, 1.0), "THE BORDER", P(A0 + 0.6, C_AHEAD - 0.4), -70, -120, 22, RED)
            o.tag(((X_MINE0 + X_MINE1) / 2, FY - 40, 1.0), "MINES", P(930.7, C_AHEAD - 0.4), -60, 90, 22, RED)
            o.tag((X_TOWER, 120, 12.5), "WATCHTOWERS", P(933.2, C_AHEAD - 0.4), 70, -60, 22, TEXT)
        elif ta < C_BEHIND:
            head("LOOKING SOUTH", P(C_AHEAD + 0.4, C_BEHIND - 0.4, 0.4, 0.4))
            o.tag((X_LAST, FY - 14, 3.2), "THE LAST FENCE", P(938.8, C_BEHIND - 0.4), -70, -80, 24, AMBER, sub="180 m")
            o.tag((-30, FY + 40, 14.0), "WEST GERMANY", P(941.6, C_BEHIND - 0.4), 60, -70, 24, (150, 195, 255))
            o.tag(((X_MINE0 + X_MINE1) / 2, FY - 30, 0.4), "MINES", P(943.6, C_BEHIND - 0.4), -110, 70, 24, RED)
        elif ta < C_BACK:
            head("LOOKING NORTH", P(C_BEHIND + 0.4, 952.6, 0.4, 0.4))
            o.tag((X_TOWER, 120, 12.5), "WATCHTOWERS", P(950.4, 956.0), 60, -60, 22, TEXT)
            o.tag((X_SIG, FY - 34, 2.0), "ALARM WIRE", P(952.0, 957.6), -80, -90, 22, AMBER)
            o.tag((X_ZONE1 + 110, 30, 7), "RESTRICTED ZONE · 5 KM", P(952.8, C_BACK - 0.4), -120, -110, 24, TEXT)
        elif C_WIRE <= ta < C_NEAR:
            o.tag((X_SIG, FY + 3.0, 1.9), "ALARM WIRE", P(C_WIRE + 0.3, C_NEAR - 0.3), 70, -80, 22, AMBER)
        # Fussnote kurz halten (die lange Fassung lief rechts aus dem Bild)
        o.note("Staged after one account · hiding place, hedge and the patrol's path are illustrative · schematic border model, not to scale" if C_NEAR <= ta < C_GLOW else
               "Schematic border model, not to scale · position as told (180 m from the last fence) · layout at the landing site not documented: woods, route and patrol are illustrative", P(A0 + 0.6, A1 - 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Drinnen())
