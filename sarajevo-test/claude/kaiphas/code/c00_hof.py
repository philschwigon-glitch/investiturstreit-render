"""c00 – Der Weg hinauf und der Hof am Montagmorgen, vierte Fassung (Regie quellen/regie-0000-0127.md): Videozeit = Tonzeit + 9,0 s Vorlauf,
Szene 0:00–1:36,6 (Ton 0–87,6). PS1 (Suedtor -> Tal -> ueber die Koenigliche Halle -> Hof -> Kaiphas -> Posten) und PS4 sind je ein Zug ohne Schnitt.
Zeiten im Code = Sekunden der Aufnahme. Wortanfaenge aus quellen/worte.tsv (Spracherkennung, wortgenau):
# court 3.74 | packed 4.62 | pilgrims 6.80 | Egypt 9.48 | Syria 10.42 | Rome 11.44 | four 12.64 | Passover 13.78 | edge 15.42 | Caiaphas 19.72 |
# high priest 21.24 | looking up 27.38 | roofs 28.56 | all around 29.98 | soldiers 31.88 | armed 33.32 | Romans 34.54 | you can tell 36.04 | robes 38.62 |
# sacred vestments 40.14 | aren't kept 41.44 | locked 43.96 | Roman fortress 45.18 | seven 47.44 | festival 48.68 | collect 50.02 | after 51.14 |
# hands back 52.64 | belongs 55.56 | Rome 56.22 | takes 57.48 | taxes 57.86 | Rome decides 58.78 | high priest 60.12 | Rome decides 61.34 | dressed 63.16 |
# city 64.80 | Passover 68.28 | freed 71.76 | Egypt 73.70 | 100,000 74.92 | singing 77.98 | freedom 78.82 | soldiers 80.36 | above 83.68 | heads 84.20 |
# (naechster Satz 85.42)
Gewand: Kaiphas steht ueberall in weissem Leinen. Der Ornat wird nur als Gewand gezeigt, in der Kammer der Burg Antonia (kammer.py; Josephus,
Ant. 18,90-95; 15,403-409) – als Regel, nicht als "jetzt": an diesem Montag (4 Tage vor dem Fest) war er nach der 7-Tage-Frist schon herausgegeben;
die Leiste in Einstellung 6 zeigt das. Einrichtung der Kammer = ANNAHME, im Bild gekennzeichnet."""
import math, sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import kammer as KA
import lage as L
import tempel2 as T
import hof2 as H
from hof2 import cam_von
import berg as B
import menge, stadt2
import gestalt as G
from fahrt import Fahrt, cam_fest
from karte import Karte, ORTE
from woche import wochenstrahl

VOR = 0.0                                    # kein stummer Vorlauf mehr: der Ton beginnt bei 0:00, das Bild folgt dem Ton (Rueckmeldung 28)
A0, A1 = -VOR, 87.6
KX, KY = H.KAIPHAS
WECHSEL = (39.5, 45.0, 61.1, 63.95)   # Ortswechsel (Kammer, Burg, Kaiphas): weiche Blende durchs Dunkel bei durchlaufender Bewegung
WD = 0.45
DICHT = [(-96.0, -190.0, 9.0, 2.2), (-78.0, -168.0, 8.0, 2.0), (-56.0, -160.0, 7.0, 1.2)]   # Trauben, in die die Kamera bei "packed ... barely" eintaucht (Rueckmeldung 29, M3)
TOR = (-176.0, -914.0)                       # Suedtor bei Siloah: Lage und Gestalt ANNAHME (Torhaus als einfacher Durchgang)


def cam_weg(K, t):
    """K: [(zeit, auge, ziel, fov)] – weiche Fahrt."""
    if t <= K[0][0]: return cam_von(*K[0][1:])
    for a, b in zip(K, K[1:]):
        if a[0] <= t < b[0]:
            u = ease((t - a[0]) / (b[0] - a[0])); m = lambda p, q: tuple(mix(x, y, u) for x, y in zip(p, q))
            return cam_von(m(a[1], b[1]), m(a[2], b[2]), mix(a[3], b[3], u))
    return cam_von(*K[-1][1:])


def torhaus(z0):
    """Dunkler Torgang (8 m lang, 4,4 m breit), darueber ein Geschoss mit Bruestung."""
    g = Geo(); x, y = TOR; c = stadt2.KALK; d = tuple(v * 0.8 for v in c)
    for sx in (-1, 1): g.box((x + sx * 2.2 - (2.6 if sx < 0 else 0), y - 6, z0 - 8), (x + sx * 2.2 + (2.6 if sx > 0 else 0), y + 6, z0 + 9.5), c)
    g.box((x - 2.2, y - 6, z0 + 4.6), (x + 2.2, y + 6, z0 + 9.5), d)
    for sx in (-1, 1): g.box((x + sx * 4.2 - 0.6, y - 6, z0 + 9.5), (x + sx * 4.2 + 0.6, y + 6, z0 + 10.6), c)
    g.box((x - 4.8, y - 6, z0 + 9.5), (x + 4.8, y - 5.2, z0 + 10.6), c); g.box((x - 4.8, y + 5.2, z0 + 9.5), (x + 4.8, y + 6, z0 + 10.6), c)
    g.box((x - 2.2, y - 6, z0 - 8), (x + 2.2, y + 6, z0 - 0.02), (0.62, 0.57, 0.48))
    return g


def _tritt(s, o):
    """Hoehe einer Figur auf der Stufenstrasse: die hoechste Trittflaeche unter ihren Fuessen (Schrittweite vor und zurueck), ueber 24 cm
    weich angehoben - kein Fuss sinkt in eine Stufe (Rueckmeldung 27)."""
    s = np.asarray(s, float); M = lambda q: np.max([stadt2.strasse_ort(q + d, o)[2] for d in (-0.42, -0.28, -0.14, 0.0, 0.14, 0.28, 0.42)], 0)
    return np.mean([M(s + e) for e in (-0.12, -0.06, 0.0, 0.06, 0.12)], 0)


class Strassenvolk:
    """Pilger auf der Stufenstrasse: gut die Haelfte steigt hinauf (Gang wie in der Menge), der Rest steht in lockeren Gruppen am Rand.
    Die Mitte bleibt auf den ersten Metern als Gasse der Kamera frei. Reine Funktion der Zeit. Zahl und Aufstellung ANNAHME."""
    def __init__(self, R, s_a, s_b, n=330, seed=21):
        rng = np.random.default_rng(seed); self.R = R; self.sa, self.L = s_a, s_b - s_a; ng = int(n * 0.56); ns = n - ng
        self.g_s0 = rng.uniform(0, self.L, ng); self.g_v = rng.uniform(0.85, 1.2, ng) * np.where(rng.random(ng) < 0.85, 1, -1)
        self.g_o = rng.uniform(1.25, 3.5, ng) * rng.choice((-1, 1), ng); gs, go, gr_ = [], [], []
        while len(gs) < ns:
            k = int(rng.integers(2, 6)); s0 = rng.uniform(26.0, self.L); o0 = rng.uniform(2.5, 3.3) * rng.choice((-1, 1)); w = rng.uniform(0, 2 * math.pi, k) ; r = rng.uniform(0.45, 0.8, k)
            gs += list(s0 + r * np.cos(w + np.arange(k) * 2 * math.pi / k)); go += list(o0 + 0.6 * r * np.sin(w + np.arange(k) * 2 * math.pi / k)); gr_ += list(w + np.arange(k) * 2 * math.pi / k + math.pi)
        self.s_s = np.array(gs[:ns]) + s_a; self.s_o = np.array(go[:ns]); self.s_r = np.array(gr_[:ns]); N = n
        self.typ = rng.choice(7, N, p=[0.24, 0.17, 0.15, 0.07, 0.19, 0.10, 0.08]); frau = (self.typ == 4) | (self.typ == 5); kind = self.typ == 6
        self.tint = (np.where(frau[:, None], np.array(G.FARBEN + G.NATUR[:2])[rng.integers(len(G.FARBEN) + 2, size=N)], np.array(G.NATUR)[rng.integers(len(G.NATUR), size=N)]) * rng.uniform(0.90, 1.04, (N, 1))).astype(np.float32)
        self.gr = np.where(kind, rng.uniform(0.60, 0.78, N), np.where(frau, rng.uniform(0.97, 1.03, N), rng.uniform(0.95, 1.04, N))); self.kenn = np.arange(50001, 50001 + N, dtype=np.float32)
        self.schritt = self.gr[:ng] * (0.55 + 0.75 * np.abs(self.g_v)); self.ph0 = rng.uniform(0, 2 * math.pi, ng); self.ng = ng
        self.netze = [R.mesh(menge.netz(menge.TYPEN[k], 2), platz=int((self.typ == k).sum()) + 8) for k in range(7)]

    def setze(self, t):
        ng = self.ng; s = self.sa + (self.g_s0 + self.g_v * t) % self.L; o = np.sign(self.g_o) * np.minimum(np.abs(self.g_o), 1.55 + np.maximum(0.0, s - 16.0) * 0.3); x, y, _, w = stadt2.strasse_ort(s, o); z = _tritt(s, o); w = np.where(self.g_v > 0, w, w + math.pi)
        x2, y2, _, w2 = stadt2.strasse_ort(self.s_s, self.s_o); z2 = _tritt(self.s_s, self.s_o); n2 = len(x2)
        I = np.concatenate([np.stack([np.concatenate([x, x2]), np.concatenate([y, y2]), np.concatenate([z, z2]) + 0.005, self.gr], 1), self.tint,
                            np.stack([np.concatenate([w, self.s_r]), np.concatenate([(self.ph0 + 2 * math.pi * np.abs(self.g_v) * t / self.schritt) % (2 * math.pi), np.zeros(n2)]), np.concatenate([self.schritt / 4.0, np.zeros(n2)]), self.kenn], 1)], 1).astype(np.float32)
        return [self.R.instances(m, I[self.typ == k]) for k, m in enumerate(self.netze)]


class Reise:
    """Die ganze Kamerabewegung als Funktion der Videozeit (fuer die Menge: Gassen und Feinheit)."""
    def __init__(self, sz): self.sz = sz
    def cam(self, t):
        ta = t - VOR
        if self.sz.in_kammer(ta) or self.sz.karte(ta): return cam_fest((0, 0, 4000), (0, 0, 0), 38, 5.0, 9000)
        return self.sz.cam(ta)
    def auge(self, t): return np.asarray(self.cam(t).eye, float)


def _zug(t0, t1, pkt, v0=0.0, v1=0.0):
    """Stuetzpunkte (Auge, Ziel, Bildwinkel) so auf [t0, t1] legen, dass die Kamera weich beschleunigt und bremst: der Weg waechst nach einer
    kubischen Kurve (Anfangs- und Endtempo v0, v1 in m/s), keine Spruenge im Tempo. -> [(zeit, auge, ziel, bildwinkel)]"""
    E = np.array([p[0] for p in pkt], float); c = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]); T_ = t1 - t0; a, b = v0 * T_ / c[-1], v1 * T_ / c[-1]
    u = np.linspace(0, 1, 2001); w = (u ** 3 - 2 * u * u + u) * a + (3 * u * u - 2 * u ** 3) + (u ** 3 - u * u) * b; assert (np.diff(w) >= 0).all()
    return [(float(t0 + T_ * np.interp(ci / c[-1], w, u)), *p) for ci, p in zip(c, pkt)]


class Szene:
    name, out, DUR = "c00-hof", "probe-hof.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.h = h = H.Hof2(R, menge=40, laeufer=0); self.ka = KA.Kammer(R); R.look.update(belichtung=0.55, fogZ=-30.0)
        tx, ty, tz = h.tuerme[3]; self.turm = (tx, ty, tz)
        self.tor_z = float(stadt2.strasse_ort(np.array(1.0))[2]); self.tor = R.mesh(torhaus(self.tor_z))
        PP = np.array(h.posten_p); ost = PP[np.abs(PP[:, 3] - PP[np.argmax(PP[:, 0]), 3]) < 0.01]                  # Posten auf der Osthalle
        self.p_blick = ost[np.argmin(np.abs(ost[:, 1] - (KY + 30)))]; self.p_ende = ost[np.argmin(np.abs(ost[:, 1] - (KY + 8)))]
        self._bau_fahrten()
        # Weg der Gewaender: Suedostturm der Antonia -> Treppe -> Nordtor des inneren Bezirks -> Tempelhaus (Verlauf ANNAHME)
        n1 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR + T.SOREG_D + 6, 1.5); n2 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR - 2, T.Z_PRI + 1.5); n3 = T.rahmen(T.HAUS_O + 6, 10, T.Z_PRI + 1.5); n4 = T.rahmen(T.HAUS_O + 2, 0, T.Z_HAUS + 1.5)
        W = [(tx, ty, tz), (tx, L.NW[1] - 4, T.DACH + 1.5), (tx + 6, L.NW[1] - T.HT - 6, 1.5), n1, n2, n3, n4]; P = [np.array(W[0])]
        for a, b in zip(W, W[1:]): P += [np.array(a) + (np.array(b) - np.array(a)) * u for u in np.linspace(0, 1, 14)[1:]]
        self.weg = R.lines(np.array(P, np.float32)); self.weg_p = np.array(P)
        ZL = []                                                                          # rote Linie entlang der Dachkanten (Posten in der Totale)
        for k, d, z in (("W", T.HT, T.DACH + 1.2), ("N", T.HT, T.DACH + 1.2), ("O", T.HT, T.dach("O") + 1.2), ("S", T.KS[3], T.KH_S + 1.2)):
            a, b, u, n, lg = T._kante(k); ZL.append(np.array([(*(a + u * 16 + n * d), z), (*(a + u * (lg - 16) + n * d), z)], np.float32))
        self.dachlinie = R.lines(ZL)
        self.k1 = Karte((1236, 110, 1824, 470), 8.0, 42.0, 25.0, 46.0); self.k2 = Karte((440, 190, 1480, 800), 5.0, 43.0, 25.0, 47.5)
        self.sv = Strassenvolk(R, 0.5, stadt2.strasse_profil()[1][-1] - 1.0, n=620)
        self.tv = menge.Torwege(R)                                                       # Pilger vor der Suedmauer: durch die Hulda-Tore hinein und heraus
        self.reise = Reise(self); st = time.time()
        self.m = menge.Menge(R, fahrten=[(self.reise, 0.0, self.DUR)], meiden=[(KX, KY, 2.6)], ausweichen=[(KX, KY, 1.6, 4.6)], dicht=DICHT); fein = self.m.plane(self.reise, 0.0, self.DUR)
        print("Menge:", self.m.n, "gehen:", self.m.ng, "Feinheit:", fein, "Aufbau %.0f s" % (time.time() - st), flush=True)

    def _bau_fahrten(self):
        """PS1 und PS4 als je ein Zug ohne Schnitt (Zeiten = Tonzeit)."""
        x0, y0 = TOR; zs = stadt2.strasse_ort(np.array([0.0, 3.0, 11.0, 21.0]))[2]                                  # Trittflaeche unter der Kamera (Strasse beginnt 7 m vor der Tormitte)
        kd = np.array([math.cos(H.K_ANG), math.sin(H.K_ANG)]); vor = (KX + kd[0] * 9, KY + kd[1] * 9, 1.5)
        pb, pe = self.p_blick, self.p_ende; nz = (-150.0, -250.0, 0.0)
        rk = np.array([pe[0] - KX, pe[1] - KY]); rk /= np.linalg.norm(rk); qs = np.array([-rk[1], rk[0]]) * 1.05         # vom Posten gesehen: Kaiphas frei neben seiner Schulter; der Posten bleibt links im Bild
        e1 = (pe[0] + rk[0] * 2.6 + qs[0] * 1.2, pe[1] + rk[1] * 2.6 + qs[1] * 1.2, pe[2] + 1.9); e2 = (pe[0] + rk[0] * 2.3 + qs[0] * 1.1, pe[1] + rk[1] * 2.3 + qs[1] * 1.1, pe[2] + 1.85)
        def blick(e, az, nk): return (e[0] + 40 * math.cos(math.radians(az)) * math.cos(math.radians(nk)), e[1] + 40 * math.sin(math.radians(az)) * math.cos(math.radians(nk)), e[2] + 40 * math.sin(math.radians(nk)))
        def schwenk(t0, t1, augen, az0, nk, a=0.0, v0=0.0, erst=None, letzt=None):
            """Zug mit EINER stetigen Drehung des Blicks (Rueckmeldung 27): Richtung az0 -> Richtung zum Schlussziel, im Uhrzeigersinn, weich ein- und
            ausschwingend (a = Anfangstempo der Drehung als Anteil des Mittels); Neigung nach der Tabelle nk ueber die Dauer."""
            Z = _zug(t0, t1, [(e, e, f_) for e, f_ in augen], v0=v0); el = augen[-1][0]; az1 = math.degrees(math.atan2(letzt[1] - el[1], letzt[0] - el[0]))
            while az1 > az0: az1 -= 360.0
            out = []
            for k, (t_, e, _, f_) in enumerate(Z):
                u = (t_ - t0) / (t1 - t0); w = a * u * (1 - u) ** 2 + 3 * u * u - 2 * u ** 3
                out.append((t_, e, blick(e, az0 + (az1 - az0) * w, float(np.interp(u, np.linspace(0, 1, len(nk)), nk))), f_))
            if erst is not None: out[0] = (out[0][0], out[0][1], erst, out[0][3])
            out[-1] = (out[-1][0], out[-1][1], letzt, out[-1][3]); return out
        dach = [((pe[0] - 7.9, pe[1] + 12.3, pe[2] + 3.4), 40), ((pe[0] - 4.4, pe[1] + 9.3, pe[2] + 3.0), 40),       # auf Dachhoehe, hofseitig an der Reihe entlang nach Sueden, nie naeher als 3,3 m an einem Posten
                ((pe[0] - 1.5, pe[1] + 5.2, pe[2] + 2.4), 41), ((pe[0] + 0.9, pe[1] + 3.6, pe[2] + 2.1), 42)]         # mitten zwischen zwei Posten ueber die Linie
        a0 = (KX - 0.7, KY - 4.2, 2.05); z0_ = (pb[0], pb[1], pb[2] + 1.2)
        tx, ty, tz = self.turm
        self.ps1 = Fahrt([
            (0.0, (x0, y0 - 9.0, zs[0] + 1.65), (x0, y0 + 40, zs[3] + 2.0), 50),            # "Monday morning": vor dem Suedtor, im Strom der Pilger
            (1.0, (x0, y0 - 1.0, zs[1] + 1.68), (x0, y0 + 50, zs[3] + 2.6), 50),             # durch den Torgang (8 m/s)
            (1.8, (x0, y0 + 6.0, zs[2] + 2.0), (x0, y0 + 70, zs[3] + 5.0), 50),              # "temple ... Jerusalem": hinaus ins Licht, die Stufenstrasse vor uns
            (2.6, (x0, y0 + 16.0, zs[3] + 3.4), (x0 - 4, y0 + 115, zs[3] + 13.0), 50),
            (3.6, (-177, -866, -82.0), (-190, -640, -58), 48),                             # "court ... packed": hinauf, unter uns die volle Strasse
            (4.6, (-182, -812, -36.0), (-190, -520, -40), 46),
            (5.6, (-189, -738, 18.0), (-160, -380, -14), 44),
            (6.6, (-194, -652, 62.0), (-130, -290, -4), 43),                               # "pilgrims": hoch ueber dem Tal (rund 150 m), der Boden zieht ruhig vorbei
            (7.6, (-196, -562, 90.0), (-110, -250, 2), 42),
            (8.6, (-190, -470, 100.0), (-90, -215, 4), 42),
            (9.6, (-165, -385, 92.0), (-50, -170, 2), 43),                                 # "Egypt, Syria, Rome": der Hof oeffnet sich
            (10.6, (-122, -312, 70.0), (-10, -140, 0), 45),
            (11.8, (-72, -252, 46.0), (20, -135, 0), 47),                                  # ueber die Dachkante der Koeniglichen Halle (Mittelschiff 30,5 m hoch)
            (12.5, (-50, -224, 42.0), (40, -140, 0), 48),
            (13.1, (-28, -203, 28.0), (55, -155, 1), 48),                                  # "four days": hinab in den Hof, die Kamera bremst
            (13.8, (0, -192, 12.0), (72, -172, 2), 47),
            (14.6, (24, -190.5, 6.5), (KX, KY, 2), 44),
            (15.42, (46, -191.5, 4.0), (KX, KY, 1.6), 42),                                 # "edge": am Rand, vor der Koeniglichen Halle
            (17.4, (KX - 9.5, KY - 0.5, 2.6), (KX, KY, 1.5), 42),                          # die weisse Gestalt von hinten
            (20.2, (KX - 5.2, KY - 2.6, 1.9), vor, 40),
            (26.7, (KX - 1.2, KY - 5.0, 1.85), vor, 40),                                   # Bogen hinter ihm
            *[(26.7 + 2.6 * u, (KX - 1.2 + 0.5 * u, KY - 5.0 + 0.8 * u, 1.85 + 0.2 * u), tuple(np.array(vor) * (1 - w) + np.array((pb[0], pb[1], pb[2] + 1.2)) * w), 40 - 25 * w)
              for u in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875) for w in (0.5 * u * u * u * (u * (6 * u - 15) + 10) + 0.25 * u * u * (3 - u),)],   # "up"/"roofs": Blick und Bildwinkel schwingen weich ein und aus (Rueckmeldung 27)
            *schwenk(29.3, 35.0, [(a0, 15), ((KX + 4, KY + 5, 5.0), 26), ((KX + 11, KY + 12, 10.0), 34)] + dach + [(e1, 42)],      # EIN Zug hinauf aufs Dach, Tempo und Drehung weich
                     math.degrees(math.atan2(z0_[1] - a0[1], z0_[0] - a0[0])), (12, 11, 8, -4, -13, -21), erst=z0_, letzt=(KX, KY, 1.5))[1:],
            (36.0, e2, (KX, KY, 1.5), 42),
            (37.64, (pe[0] + 1.5, pe[1] + 4.5, pe[2] + 4.5), (KX - 20, KY + 30, 2.0), 42),   # "city": die Kamera loest sich vom Posten ...
            (38.62, (pe[0] - 40, pe[1] + 90, 40.0), (tx, ty, tz - 6), 16),                  # "robes": ... und findet den Suedostturm der Antonia
            (39.5, (pe[0] - 85, pe[1] + 230, 46.0), (tx, ty, tz - 8), 5.0)], near=0.3, far=9000.0)   # bis an die dunkle Oeffnung
        self.kam1 = Fahrt([                                                                # in der Kammer: ein Zug vom Gewand zur Tuer
            (39.5, (-0.1, 1.9, 1.48), (-1.9, -0.25, 1.10), 44),
            (41.4, (-1.5, 2.0, 1.58), (-1.5, -0.3, 1.08), 46),
            (42.8, (-2.9, 1.7, 1.72), (2.6, 0.3, 1.0), 50),
            (45.0, (-3.0, 1.45, 1.72), (2.6, 0.3, 1.0), 50)], near=0.1, far=200.0)
        tx, ty, tz = self.turm
        self.ps23 = Fahrt([                                                                # PS2/PS3: von der Burg hinauf zur Uebersicht und weiter in die Karte, ein Zug
            (45.0, (tx + 26, ty - 30, tz - 2.0), (tx, ty, tz - 8), 30),                    # "Roman fortress": rueckwaerts hinaus, die Burg an der Ecke des Hofs
            (47.4, (90, 60, 150.0), (tx - 50, ty - 30, 10), 40),
            (49.8, (170, -60, 280.0), (-50, 140, 0), 38),                                  # hohe Schraegsicht, langsame Umrundung
            (53.7, (200, -110, 305.0), (-50, 130, 0), 38),
            (57.2, (150, -220, 620.0), (-40, -20, 0), 38),                                 # Steigflug: das Modell geht in die Karte ueber
            (61.1, (130, -250, 700.0), (-40, -20, 0), 38)], near=2.0, far=12000.0)
        hx, hy, _ = T.rahmen((T.HAUS_W + T.HAUS_O) / 2, 0.0)
        self.ps4 = Fahrt([
            (63.95, (520, -420, 125.0), (hx + 20, hy, 16), 30),                            # von Suedosten ueber dem Kidrontal: Ostmauer, Goldfront in der Morgensonne (Rueckmeldung 22 b)
            (66.6, (410, -345, 104.0), (hx + 20, hy, 14), 32),
            (69.0, (255, -250, 62.0), (40, -150, 4), 38),
            (70.4, (128, -186, 24.0), (-20, -130, 2), 44),                                 # ueber das Dach der Osthalle
            (71.6, (70, -164, 8.0), (-70, -100, 6), 46),                                   # hinab in den Suedhof
            (72.8, (42, -152, 2.4), (-70, -70, 10), 46),                                   # in Kopfhoehe zwischen den Pilgern
            (74.9, (28, -147, 2.2), (-30, -40, 12), 46),
            (77.6, (26, -150, 7.5), blick((26, -150, 7.5), 55, 1), 44),                    # "100,000": die Masse wird sichtbar
            *schwenk(80.0, 85.2, [((52, -160, 6.5), 44), ((72, -170, 4.0), 45), ((pe[0] - 22, pe[1] + 9, 5.0), 46), ((pe[0] - 14, pe[1] + 11.5, 9.5), 43)] + dach + [(e1, 40)],
                     -10, (4, 8, 9, -3, -13, -21), a=0.6, v0=16.0, letzt=(KX, KY, 1.2)),
            (87.6, e2, (KX, KY, 1.2), 32)], near=0.3, far=9000.0)

    def teilbilder(self, t):
        """Zahl der Teilbilder fuer die Bewegungsunschaerfe: aus der Bildbewegung der Kamera (Schwenk und Fahrt gegen den Abstand zum Ziel und zum Boden)."""
        ta = A0 + t; a, b = self._roh(ta), self._roh(ta + 1.0 / FPS); ea, eb = np.array(a.eye, float), np.array(b.eye, float); da, db = np.array(a.target, float) - ea, np.array(b.target, float) - eb
        la, lb = np.linalg.norm(da), np.linalg.norm(db); w = math.acos(float(np.clip(np.dot(da, db) / (la * lb), -1, 1))); f_ = 1080.0 / math.radians(max(a.fov, 1.0))
        nah = max(3.0, min(la * 0.5, 9e9 if self.in_kammer(ta) else abs(ea[2] - max(stadt2._z(np.array([ea[0]]), np.array([ea[1]]))[0], 0.0 if abs(ea[0]) < 160 and abs(ea[1]) < 250 else -999)) + 2.0))
        px = (w + float(np.linalg.norm(eb - ea)) / nah) * f_
        return int(np.clip(math.ceil(0.5 * px / 4.0), 1, 6))

    def in_kammer(self, ta): return 39.5 <= ta < 45.0 or 61.1 <= ta < 63.95
    def karte(self, ta): return 55.0 <= ta < 61.1

    def _roh(self, t):
        if t < 39.5: return self.ps1.cam(t)
        if t < 45.0: return self.kam1.cam(t)
        if t < 61.1: return self.ps23.cam(t)
        if t < 63.95:      # wann er sich ankleiden darf: die verschlossene Kammer
            return cam_weg([(61.1, (1.5, 1.6, 1.55), (-1.9, -0.25, 1.12), 38), (63.95, (0.7, 1.3, 1.5), (-1.9, -0.25, 1.12), 38)], t)
        return self.ps4.cam(t)

    def cam(self, t):
        """An den fuenf unvermeidbaren Ortswechseln laeuft die Bewegung durch: Schub nach vorn ins Dunkel, aus dem Dunkel weiter nach vorn."""
        c = self._roh(t)
        for sn in WECHSEL:
            if sn - WD <= t < sn + WD:
                w = ((t - (sn - WD)) / WD) ** 2 if t < sn else -((1.0 - (t - sn) / WD) ** 2)
                f = c.target - c.eye; d = float(np.linalg.norm(f)); f = f / d; k = min(0.3 * d, 30.0) * w
                return cam_fest(c.eye + f * k, c.target + f * k, c.fov, c.near, c.far)
        return c

    def nahgrenze(self, t):
        """Nach frame(t): Nahgrenze fuer die zweite Rechnung, 40 % des kleinsten Abstands im Bild (hoechstens 20 m); None, wenn sich das nicht lohnt."""
        if self.in_kammer(A0 + t): return None
        d = self.R.min_tiefe(); n0 = self.cam(A0 + t).near
        return float(min(0.4 * d, 20.0)) if 0.4 * d > 2.0 * n0 else None

    def frame(self, t, nah=None):
        R, h = self.R, self.h; ta = A0 + t; cam = self.cam(ta); tx, ty, tz = self.turm; R.time = t; R.bild = int(round(t * FPS))
        kammer = self.in_kammer(ta)
        if nah and not kammer: cam.tiefe(nah, cam.far)
        o = Overlay(cam); fade = ramp(t, 0.0, 0.5) * (1.0 - 0.5 * ramp(ta, 86.9, 87.6)) * min([1.0] + [ease(min(1.0, abs(ta - sn) / WD)) for sn in WECHSEL])
        if kammer:
            if ta < 41.4: self.ka.draw(cam, ta, auf=1.0)
            elif ta < 50: self.ka.draw(cam, ta, auf=1.0 - ramp(ta, 43.55, 44.2), raus=ta - 41.3)
            else: self.ka.draw(cam, ta, auf=0.0)
            if ta < 41.4:
                T_ = self.ka.teile
                for key, name, tw, dx, dy in (("kopfbund", "TURBAN · GOLD PLATE", 39.95, 170, -50), ("schild", "BREASTPLATE · 12 STONES", 40.1, 190, -10), ("efod", "EPHOD", 40.5, 190, 50), ("saum", "ROBE · BELLS AND POMEGRANATES", 40.9, 200, -40)):
                    self.platte(o, tuple(T_[key]), name, pulse(ta, tw, 41.35, 0.25, 0.15), dx, dy, size=22)
            if ta < 50:
                o.text((96, 80), "INSIDE THE ANTONIA FORTRESS", "Inter-Bold.otf", 24, RED, pulse(ta, 39.8, 44.9, 0.3, 0.3), "l", 2.5)
                o.text((96, 1000), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, pulse(ta, 40.0, 44.9, 0.4, 0.3) * 0.8, "l", 0.3)
            fd = (1.0 - 0.15 * ramp(ta, 43.9, 44.4) if ta < 50 else 0.85) * fade
            im = R.end(o.im if o.used else None, bloom=0.2, thr=1.5, vig=0.5, fade=fd); self.ka.fertig(); return im
        blick = ramp(ta, 26.9, 27.9) if ta < 40 else (1.0 if ta > 64 else 0.0)
        gk = (pulse(ta, 19.7, 22.4, 0.3, 0.9) + pulse(ta, 36.0, 37.6, 0.3, 0.4) + pulse(ta, 85.0, 87.7, 0.5, 0.1)) * 0.20
        gp = pulse(ta, 31.85, 34.4, 0.35, 0.5) if ta < 40 else pulse(ta, 80.35, 83.6, 0.6, 0.6)
        ga = pulse(ta, 44.75, 53.5, 0.4, 0.5)
        dunkel = pulse(ta, 54.2, 61.2, 1.6, 0.05); hell = 1.0 - 0.6 * dunkel
        R.env.update(sunCol=tuple(c * hell * w for c, w in zip(H.TAG["sunCol"], (1.10, 1.0, 0.86))), skyCol=tuple(c * hell * 0.86 for c in H.TAG["skyCol"]), gndCol=tuple(c * hell for c in H.TAG["gndCol"])); R.lights = []
        R.hide = 0.0; h.setze_blick(blick); h._lf = []; h._tr = self.tv.setze(t)
        volk = self.m.setze(t, cam); h._st = [volk]; e = np.asarray(cam.eye, float); tal = e[1] <= -262; sv = self.sv.setze(t) if e[1] < -200 else []; fest = [h.berg, h.saeulen, h.fest, h.antonia, self.tor] + h.posten; kai = [h.kaiphas[h._k]]
        R.sonne(fest + h.innen_volk + volk + kai + sv + h.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=0.9)
        f = np.asarray(cam.target, float) - e; f[2] = 0; f /= max(np.linalg.norm(f), 1e-6); nah = e[2] < 60 and not tal
        if nah: R.sonne(fest + volk + kai, (e[0] + f[0] * 26.0, e[1] + f[1] * 26.0, 0.0), 40.0, size=4096, soft=0.16, stufe=1, tiefe=900.0)
        elif tal:
            ho = max(0.0, e[2] - float(B.hoehe(np.array([e[0]]), np.array([e[1]]))[0])); rad = float(np.clip(60.0 + ho * 2.2, 60.0, 420.0)); vor_ = min(rad * 0.7, 260.0)
            R.sonne([h.berg, self.tor, h.fest] + sv + h.stadt.schatten, (e[0] + f[0] * vor_, e[1] + f[1] * vor_, e[2] - ho), rad, size=8192, soft=0.12 + rad * 0.0012, stufe=1, tiefe=1500.0)
        else:
            zp = np.asarray(cam.target, float); rad = float(np.clip(np.linalg.norm(zp - e) * 0.55, 90.0, 300.0))
            R.sonne(fest + h.innen_volk + volk + kai + h.stadt.schatten, (zp[0], zp[1], 0.0), rad, size=8192, soft=0.10 + rad * 0.0012, stufe=1, tiefe=1500.0)   # gerichtete Morgenschatten auch von oben
        sd = np.asarray(H.TAG["sunDir"], float); bl = np.asarray(cam.target, float) - e; bl /= max(np.linalg.norm(bl), 1e-6); gegen = max(0.0, float(bl @ sd)) ** 3
        R.look.update(belichtung=0.55 * (1.0 - 0.28 * gegen))                                # ins Gegenlicht: abblenden statt ueberstrahlen
        R.begin(cam, fog=mix(0.0011, 0.00028, ramp(e[2], 25.0, 90.0)) if not tal else 0.00028)   # im Tal und in der Hoehe wenig Dunst
        h.draw(cam, t, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga * 0.3); R.draw(self.tor)
        for m in sv: R.draw(m, sway=1.0)
        if 49.0 <= ta < 53.55:
            hin = ramp(ta, 50.0, 51.1); rueck = ramp(ta, 52.2, 53.3); u_ = max(0.001, hin - rueck)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 49.95, 53.5, 0.2, 0.25), 2.2, to=u_, depth=False)
            self.licht_p = self.weg_p[min(len(self.weg_p) - 1, max(0, int(round(u_ * (len(self.weg_p) - 1)))))]
        if 44.0 < ta < 54.0 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)

        # ------------------------------------------------------------------------------------------ Schrift
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 0.4, 5.2, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT, pulse(ta, 1.2, 5.2, 0.5, 0.4) * 0.85, "l", 2.5)
        ka = pulse(ta, 9.2, 12.5, 0.12, 0.12)                                                        # Herkunft der Pilger
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, 8, 16)
            for ort, name, tw, dx, dy in (("alexandria", "EGYPT", 9.45, -14, 14), ("antiochia", "SYRIA", 10.4, 12, -22), ("rom", "ROME", 11.4, 12, -22)):
                k.bogen(o, ort, "jerusalem", ramp(ta, tw, tw + 0.8), ka, AMBER, 0.16 if ort != "antiochia" else -0.35, 3.0)
                p = k._p(*ORTE[ort]); o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", 18, TEXT, ka * ramp(ta, tw, tw + 0.3), "l" if dx > 0 else "r", 2.0)
        wochenstrahl(o, ta, 12.55, 18.4, 0.3, [(4.75, "PASSOVER", 13.75, AMBER)])
        wochenstrahl(o, ta, 66.9, 74.5, 0.3, [(4.75, "PASSOVER", 68.25, AMBER)])
        if 17.0 <= ta < 26.7:
            p = h.k_kopf + np.array([0, 0, 0.12])
            self.platte(o, tuple(p), "CAIAPHAS", pulse(ta, 19.7, 26.5, 0.35, 0.4), 150, -110, size=38, sub="HIGH PRIEST · AD 18 – 36/37")
        if 45.0 <= ta < 47.4: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 45.2, 47.3, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON")
        if 47.4 <= ta < 53.7:
            self.platte(o, (tx, ty, tz + 3), "ANTONIA", pulse(ta, 47.45, 53.5, 0.3, 0.3), -150, -40, RED)
            self.platte(o, T.rahmen(T.HAUS_O - 20, 0, T.Z_HAUS + T.HAUS_H), "TEMPLE", pulse(ta, 47.25, 53.5, 0.3, 0.3), 150, -40)
            if 49.95 < ta < 53.5 and hasattr(self, "licht_p"):
                q = cam.px(tuple(self.licht_p))
                if q:
                    for r_, al in ((22, 0.18), (14, 0.35), (8, 1.0)): o.dot((q[0], q[1]), r_, AMBER, al * pulse(ta, 49.95, 53.5, 0.2, 0.2))
            a = pulse(ta, 47.3, 53.5, 0.4, 0.4); x0, x1, y = 560, 1360, 930; xa, xb = 760, 1200; xf = 1100      # Leiste: wo liegen die Gewaender?
            o.plate((x0 - 60, y - 74, x1 + 60, y + 74), a * 0.88)
            o.line([(x0, y), (xa, y)], RED, 6.0, a); o.line([(xb, y), (x1, y)], (120, 132, 152), 2.0, a * 0.7); o.line([(xb, y), (x1, y)], RED, 6.0, a * ramp(ta, 52.6, 53.0))
            o.line([(xa, y), (mix(xa, xb, ramp(ta, 50.0, 51.2)), y)], AMBER, 6.0, a * ramp(ta, 49.95, 50.15))
            o.line([(xa, y - 14), (xa, y + 14)], TEXT, 3.0, a * ramp(ta, 47.4, 47.8)); o.text((xa, y + 24), "7 DAYS BEFORE", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 47.4, 47.8), "m", 2.0)
            o.line([(xf, y - 14), (xf, y + 14)], AMBER, 3.0, a * ramp(ta, 48.65, 49.05)); o.text((xf, y - 54), "FESTIVAL", "Inter-Bold.otf", 20, AMBER, a * ramp(ta, 48.65, 49.05), "m", 2.0)
            o.line([(xb, y - 14), (xb, y + 14)], TEXT, 3.0, a * ramp(ta, 51.1, 51.5)); o.text((xb, y + 24), "DAY AFTER", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 51.1, 51.5), "m", 2.0)
            o.text((x0 - 20, y - 54), "IN THE FORTRESS", "Inter-Bold.otf", 17, RED, a, "l", 1.5)
            xh = xa + (xf - xa) * 3.0 / 7.0; ah = a * ramp(ta, 50.4, 50.8)                                                  # dieser Montag: Tag 4 vor dem Fest – schon herausgegeben
            o.dot((xh, y), 7.0, TEXT, ah, outline=(4, 7, 14)); o.text((xh, y - 40), "THIS MONDAY", "Inter-Bold.otf", 15, TEXT, ah, "m", 1.5)
            o.text((1500, 1032), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, a * 0.6, "l", 0.3)
        if dunkel > 0 and ta > 55.2:                                                                                        # Karte Rom (rasch eingeblendet: kein halbtransparenter Kasten)
            k = self.k2; a = pulse(ta, 55.3, 61.15, 0.14, 0.05); k.zeichne(o, a)
            pj = k.punkt(o, "jerusalem", a, RED, 8.0); o.text((pj[0] - 16, pj[1] + 14), "JUDAEA", "InterDisplay-Bold.otf", 30, TEXT, a, "r", 3.0)
            o.text((pj[0] - 16, pj[1] + 52), "ROMAN PROVINCE SINCE AD 6", "Inter-SemiBold.otf", 18, TEXT_DIM, a, "r", 1.5)
            pr = k.punkt(o, "rom", a * ramp(ta, 56.2, 56.6), RED, 9.0); o.text((pr[0] + 16, pr[1] - 40), "ROME", "InterDisplay-Bold.otf", 34, RED, a * ramp(ta, 56.2, 56.6), "l", 3.0)
            k.bogen(o, "rom", "jerusalem", ramp(ta, 55.5, 56.5), a, RED, 0.14, 4.0)
            if ta > 57.4:
                A_, B_ = np.array(pj), np.array(pr); M_ = (A_ + B_) / 2 + np.array([0, -0.14 * np.linalg.norm(B_ - A_)])
                for i in range(9):
                    s = (ta - 57.4) * 0.75 - i * 0.09
                    if 0 < s < 1: q = (1 - s) ** 2 * A_ + 2 * s * (1 - s) * M_ + s * s * B_; o.dot(tuple(q), 6.0, AMBER, a, outline=(60, 40, 10))
        if ta > 59.9 and ta < 61.15:                                                                                        # wer Hoherpriester wird: Ernennung durch den Statthalter (Ant. 18,33-35)
            a = pulse(ta, 60.1, 61.15, 0.2, 0.05); pj = (1190, 330); o.plate((pj[0] - 250, pj[1] - 122, pj[0] + 250, pj[1] - 38), a * 0.92)
            o.text((pj[0], pj[1] - 112), "HIGH PRIEST · APPOINTED BY ROME'S GOVERNOR", "Inter-Bold.otf", 20, RED, a, "m", 1.5); o.text((pj[0], pj[1] - 76), "VALERIUS GRATUS · AD 18 · Josephus, Antiquities 18.35", "Inter-SemiBold.otf", 16, TEXT, a, "m", 0.8)
        ka = pulse(ta, 71.5, 74.6, 0.12, 0.12)                                                                                # Aegypten
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, -24, 16); u = ramp(ta, 71.75, 73.75)
            k.bogen(o, "memphis", "sinai", min(1.0, u * 2), ka, AMBER, -0.25, 3.0, punkte=True)
            if u > 0.5: k.bogen(o, "sinai", "jerusalem", (u - 0.5) * 2, ka, AMBER, -0.30, 3.0, punkte=True)
            p = k._p(31.0, 28.6); o.text((p[0] - 16, p[1] + 8), "EGYPT", "Inter-Bold.otf", 20, TEXT, ka * ramp(ta, 73.65, 73.95), "r", 2.0)
        a = pulse(ta, 74.9, 79.9, 0.3, 0.5)
        if a > 0:
            o.plate((84, 76, 600, 196), a * 0.88); o.text((106, 88), "≈ 100,000", "InterDisplay-Bold.otf", 58, TEXT, a, "l", 2.0)
            o.text((108, 158), "PILGRIMS · MODERN ESTIMATE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        o.note("Reconstruction", pulse(ta, 0.8, 5.2, 0.6, 0.6))
        return R.end(o.im if o.used else None, bloom=0.22, thr=1.5, vig=0.30, fade=fade)

    def platte(self, o, p3, s, alpha, dx, dy, col=TEXT, sub=None, size=26):
        """Benennung auf dunkler Platte mit Fuehrungslinie (lesbar auch vor hellem Stein)."""
        q = o.cam.px(p3)
        if alpha <= 0.004 or q is None: return
        x, y = q[0], q[1]; tx, ty = x + dx, y + dy; sg = 1 if dx >= 0 else -1; ox = tx + sg * 26
        f = font("Inter-Bold.otf", size); wd = (sum(f.getlength(ch) for ch in s) + 2.0 * QS * (len(s) - 1)) / QS
        if sub: wd = max(wd, font("Inter-SemiBold.otf", size * 0.66).getlength(sub) / QS + 1.0 * (len(sub) - 1))
        x0, x1 = (ox, ox + wd) if sg > 0 else (ox - wd, ox); y0 = ty - size * 0.62; y1 = y0 + size * (2.05 if sub else 1.22)
        o.line([(x, y), (tx, ty), (tx + sg * 12, ty)], (4, 7, 14), 5.0, alpha * 0.5); o.line([(x, y), (tx, ty), (tx + sg * 12, ty)], col, 2.2, alpha)
        o.dot((x, y), 5.5, col, alpha, outline=(4, 7, 14))
        o.plate((x0 - 14, y0 - 6, x1 + 14, y1 + 8), alpha * 0.92, (6, 10, 18), (120, 140, 175), 8)
        o.text((ox, y0), s, "Inter-Bold.otf", size, col, alpha, "l" if sg > 0 else "r", 2.0)
        if sub: o.text((ox, y0 + size * 1.2), sub, "Inter-SemiBold.otf", size * 0.66, (200, 210, 228), alpha, "l" if sg > 0 else "r", 1.0)




if __name__ == "__main__":
    run(Szene())
