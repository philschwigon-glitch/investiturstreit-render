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
import math, sys, os, time, copy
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
from fahrt import Fahrt, cam_fest, Gimbal
from karte import Karte, ORTE, Vollkarte
from woche import wochenstrahl

VOR = 0.0                                    # kein stummer Vorlauf mehr: der Ton beginnt bei 0:00, das Bild folgt dem Ton (Rueckmeldung 28)
A0, A1 = -VOR, 87.6
KX, KY = H.KAIPHAS
WECHSEL = (39.9, 44.3, 61.1, 63.95)   # Ortswechsel (Kammer, Burg, Kaiphas): weiche Blende durchs Dunkel bei durchlaufender Bewegung
WD = 0.45                                    # Vorschub der Kamera um einen Wechsel
WD_IN, WD_AUS = 0.25, 0.7                    # Blende: rasch ins Dunkel, langsam heraus (Rueckmeldung 29, M5)
DX = 90.0                                    # Einflug und Tauchstelle 90 m weiter oestlich (Rueckmeldung 32: weniger Weg bis zu Kaiphas statt schnellerem Flug)
DICHT = [(-96.0 + DX, -190.0, 9.0, 2.2), (-78.0 + DX, -168.0, 8.0, 2.0), (-56.0 + DX, -160.0, 7.0, 1.2)]   # Trauben, in die die Kamera bei "packed ... barely" eintaucht (Rueckmeldung 29, M3)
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


SONNE_AZ = [float(x) for x in os.environ.get("SONNE_AZ", "55,15,85,225,225,85,225,250").split(",")]   # Grad von Nord ueber Ost, je Einstellung aus _zuege (Testfahrt: 85)


def sonne_az(az):
    """Sonnenrichtung der Testfahrt (15 Grad hoch), um die Hochachse auf den Azimut az gedreht."""
    s0 = np.asarray(H.TAG["sunDir"], float); r = float(np.linalg.norm(s0[:2])); a = math.radians(az); o = np.array(L.OST); n = np.array(L.NORD)
    v = (n * math.cos(a) + o * math.sin(a)) * r; return np.array([v[0], v[1], s0[2]])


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
        # Herkunft der Pilger (Rueckmeldung 29 S3, 30 K1): Bernstein-Boegen im Himmel aus der Himmelsrichtung des Landes, sie landen im Hof
        # Speerschatten (Rueckmeldung 29 M7, 30): nur fuer den Schattenwurf verlaengerte Speere der Posten auf der Osthalle (im Bild nicht gezeichnet).
        # Stilisierung: mit echten 2,2-m-Speeren reicht der Schatten kaum ueber den Dachschatten hinaus; so liegen die Linien ueber der Menge.
        gs = Geo()
        for px_, py_, pz_, _ in h.posten_p:
            if px_ > 105 and -218 < py_ < -105:
                gs.box((px_ - 0.05, py_ + 0.30, pz_ + 1.0), (px_ + 0.05, py_ + 0.40, pz_ + 5.0), (0.2, 0.2, 0.2)); gs.box((px_ - 0.03, py_ + 0.22, pz_ + 5.0), (px_ + 0.03, py_ + 0.48, pz_ + 5.7), (0.2, 0.2, 0.2))
        self.speer_s = R.mesh(gs)
        self.bogen = {}
        for name, ri, Lp in (("EGYPT", (-0.85, -0.53), (8.0, -122.0)), ("SYRIA", (0.10, 0.995), (40.0, -108.0)), ("ROME", (-0.93, 0.37), (70.0, -128.0))):
            s_ = np.linspace(0.0, 1.0, 120); S0 = np.array(Lp) + np.array(ri) * 1500.0
            P_ = np.stack([S0[0] + (Lp[0] - S0[0]) * s_, S0[1] + (Lp[1] - S0[1]) * s_, 0.6 + 4 * 420.0 * s_ * (1 - s_)], 1).astype(np.float32)
            self.bogen[name] = (R.lines(P_), (Lp[0], Lp[1], 2.4))
        self.k1 = Karte((1236, 110, 1824, 470), 8.0, 42.0, 25.0, 46.0); self.vk = Vollkarte()
        self.sv = Strassenvolk(R, 0.5, stadt2.strasse_profil()[1][-1] - 1.0, n=620)
        self.tv = menge.Torwege(R)                                                       # Pilger vor der Suedmauer: durch die Hulda-Tore hinein und heraus
        self.reise = Reise(self); st = time.time()
        self.m = menge.Menge(R, fahrten=[(self.reise, 0.0, self.DUR)], meiden=[(KX, KY, 4.2)], ausweichen=[(KX, KY, 1.9, 5.6)], dicht=DICHT, anteil=0.9)   # Rueckmeldung 33, Q2: auf dem Hof laufen alle, die das Wegenetz traegt (75 %); der Rest sind Trauben an Staenden, Lehrkreise, Opfernde mit Leerlaufbewegung
        fein = self.m.plane(self.reise, 0.0, self.DUR)
        print("Menge:", self.m.n, "gehen:", self.m.ng, "Feinheit:", fein, "Aufbau %.0f s" % (time.time() - st), flush=True)

    @classmethod
    def nur_kamera(cls):
        """Nur die Kamerabahn (ohne Menge) - fuer werkzeug/dreh.py."""
        z = cls.__new__(cls); R = Renderer(); h = H.Hof2(R, menge=40, laeufer=0); z.turm = tuple(h.tuerme[3])
        PP = np.array(h.posten_p); ost = PP[np.abs(PP[:, 3] - PP[np.argmax(PP[:, 0]), 3]) < 0.01]
        z.p_blick = ost[np.argmin(np.abs(ost[:, 1] - (KY + 30)))]; z.p_ende = ost[np.argmin(np.abs(ost[:, 1] - (KY + 8)))]; z._bau_fahrten(); return z

    def _bau_fahrten(self):
        _e = [-100.0, -357.0, 72.0, -15.0, -235.0, 8.0]; _p0 = np.array(_e[:3]); _z0 = np.array(_e[3:6]); _p3 = np.array((-144 + DX, -233, 47.0)); _z3 = np.array((-80 + DX, -150, 0.0))
        def _lp(u, a_, b_): return tuple(a_ + (b_ - a_) * u)
        EINSTIEG = [(-1.0, _lp(-0.22, _p0, _p3), tuple(_z0), 58), (0.0, tuple(_p0), tuple(_z0), 58), (2.15, _lp(0.5, _p0, _p3), _lp(0.45, _z0, _z3), 53)]
        """PS1 und PS4 als je ein Zug ohne Schnitt (Zeiten = Tonzeit)."""
        x0, y0 = TOR; zs = stadt2.strasse_ort(np.array([0.0, 3.0, 11.0, 21.0]))[2]                                  # Trittflaeche unter der Kamera (Strasse beginnt 7 m vor der Tormitte)
        kd = np.array([math.cos(H.K_ANG), math.sin(H.K_ANG)]); vor = (KX + kd[0] * 9, KY + kd[1] * 9, 1.5)
        pb, pe = self.p_blick, self.p_ende; nz = (-150.0, -250.0, 0.0)
        rk = np.array([pe[0] - KX, pe[1] - KY]); rk /= np.linalg.norm(rk); qs = np.array([-rk[1], rk[0]]) * 1.05         # vom Posten gesehen: Kaiphas frei neben seiner Schulter; der Posten bleibt links im Bild
        e1 = (pe[0] + rk[0] * 2.6 + qs[0] * 1.2, pe[1] + rk[1] * 2.6 + qs[1] * 1.2, pe[2] + 1.9); e2 = (pe[0] + rk[0] * 2.3 + qs[0] * 1.1, pe[1] + rk[1] * 2.3 + qs[1] * 1.1, pe[2] + 1.85)
        def blick(e, az, nk): return (e[0] + 40 * math.cos(math.radians(az)) * math.cos(math.radians(nk)), e[1] + 40 * math.sin(math.radians(az)) * math.cos(math.radians(nk)), e[2] + 40 * math.sin(math.radians(nk)))
        def schwenk(t0, t1, augen, az0, nk, a=0.0, v0=0.0, erst=None, letzt=None, uhr=True):
            """Zug mit EINER stetigen Drehung des Blicks (Rueckmeldung 27): Richtung az0 -> Richtung zum Schlussziel, im Uhrzeigersinn, weich ein- und
            ausschwingend (a = Anfangstempo der Drehung als Anteil des Mittels); Neigung nach der Tabelle nk ueber die Dauer."""
            Z = _zug(t0, t1, [(e, e, f_) for e, f_ in augen], v0=v0); el = augen[-1][0]; az1 = math.degrees(math.atan2(letzt[1] - el[1], letzt[0] - el[0]))
            while uhr and az1 > az0: az1 -= 360.0
            while not uhr and az1 < az0: az1 += 360.0
            out = []
            for k, (t_, e, _, f_) in enumerate(Z):
                u = (t_ - t0) / (t1 - t0); w = a * u * (1 - u) ** 2 + 3 * u * u - 2 * u ** 3
                out.append((t_, e, blick(e, az0 + (az1 - az0) * w, float(np.interp(u, np.linspace(0, 1, len(nk)), nk))), f_))
            if erst is not None: out[0] = (out[0][0], out[0][1], erst, out[0][3])
            out[-1] = (out[-1][0], out[-1][1], letzt, out[-1][3]); return out
        dach = [((pe[0] - 9.3, pe[1] + 10.0, pe[2] + 3.2), 40), ((pe[0] - 4.8, pe[1] + 7.5, pe[2] + 2.9), 40),       # auf Dachhoehe, hofseitig an der Reihe entlang nach Sueden, nie naeher als 3,3 m an einem Posten
                ((pe[0] - 1.5, pe[1] + 5.2, pe[2] + 2.4), 41), ((pe[0] + 0.9, pe[1] + 3.6, pe[2] + 2.1), 42)]         # mitten zwischen zwei Posten ueber die Linie
        a0 = (KX - 0.7, KY - 4.2, 2.05); z0_ = (pb[0], pb[1], pb[2] + 1.2)
        tx, ty, tz = self.turm
        K = (KX, KY)
        def um(w, r, z): return (KX + r * math.cos(math.radians(w)), KY + r * math.sin(math.radians(w)), z)   # Punkt um Kaiphas (Winkel von Osten, gegen den Uhrzeigersinn)
        kz = lambda z: (KX, KY, z)
        # Abflug vom Posten zur Antonia (Rueckmeldung 29, M5): eine Sekunde mehr (35,4-39,9), hoch ueber dem Osthof statt knapp am Heiligtum vorbei,
        # EIN Zug mit weichem Tempo; der Blick dreht stetig von Kaiphas zur Burg (unter 30 Grad/s), erst dann zieht der Bildwinkel zu.
        # Flug zur Antonia (Rueckmeldung 31, P6): aus der Fahrt an der Postenreihe heraus nach Norden, bis vor das Fenster im Suedostturm;
        # der Bildwinkel zieht erst am Schluss zu, das dunkle Fenster fuellt das Bild, innen geht derselbe Flug durch die Tuer weiter.
        # Rueckmeldung 32: nicht mehr 450 m in sieben Sekunden. Die Fahrt an der Postenreihe laeuft ruhig nach Norden weiter (hoechstens 15 m/s) und
        # blendet bei 36,1 s weich in den Anflug auf das Fenster im Suedostturm ueber (hoch ueber dem Nordhof, unter 30 m/s, weich gebremst).
        ab0 = (96.0, -178.0, 11.8); ab_z0 = (113.4, -150.0, 11.6); fen = np.array((tx, ty - 8.0, tz - 8.0)); an = np.array((-40.0, 118.0, 0.0)); an /= np.linalg.norm(an)
        ab_e = [tuple(fen - an * s_ + np.array((0, 0, h_))) for s_, h_ in ((150.0, 11.0), (125.0, 9.5), (100.0, 7.5), (75.0, 5.0), (50.0, 2.6), (26.0, 0.8))]
        zt = fen; fe = 12.0; abflug = []
        for t_, e_, _, _ in _zug(35.1, 39.9, [(e_, e_, 0) for e_ in ab_e], v0=27.0, v1=17.0):
            abflug.append((t_, e_, tuple(zt), math.exp(mix(math.log(34.0), math.log(fe), ease(min(1.0, max(0.0, (t_ - 37.7) / 2.2)))))))
        abflug[-1] = (39.9, ab_e[-1], tuple(zt), fe)
        hoch = []; hb = np.array((KX - 1.0, KY - 4.3, 1.85)); ha = np.array(a0); dk_ = np.array(kz(0.5)) - hb; dk_ /= np.linalg.norm(dk_); dp_ = np.array(z0_) - ha; dp_ /= np.linalg.norm(dp_); om = math.acos(float(dk_ @ dp_))
        for u in np.linspace(0, 1, 9)[1:]:
            w = u * u * u * (u * (6 * u - 15) + 10); e_ = hb * (1 - u) + ha * u; d_ = (math.sin((1 - w) * om) * dk_ + math.sin(w * om) * dp_) / math.sin(om)
            hoch.append((26.7 + 2.6 * u, tuple(e_), tuple(e_ + d_ * 14.0), 36 - 14 * w))
        self.ps1 = Fahrt([
            # Einstieg ohne Vorlauf (Rueckmeldung 29, M1; Rueckmeldung 34): Bild 1 ist schon im Flug, weit zurueck und hoch - Suedmauer mit beiden Hulda-Toren, Suedtreppe, die ganze Koenigliche Halle
            # Rueckmeldung 33, Q3: der Steigflug zur Dachkante 40 % kuerzer und entsprechend langsamer (um 12 statt 20 m/s), ruhiger Einstieg
            *EINSTIEG,
            (4.5, (-144 + DX, -233, 47.0), (-80 + DX, -150, 0), 48),                       # "court": ueber die Dachkante, der Hof oeffnet sich
            (5.65, (-127 + DX, -212, 32.0), (-98 + DX, -165, 1), 50),                        # "packed ... barely": im ruhigen Bogen hinab auf das Gedraenge zu
            (6.95, (-113 + DX, -198, 13.0), (-84 + DX, -170, 1.5), 50),                       # Blick nach links vom Dachrand weg: keine Posten gross im Bild vor "roofs"
            (7.95, (-103 + DX, -190.5, 4.8), (-66 + DX, -172, 1.6), 50),                     # "pilgrims": in Kopfhoehe, jetzt langsam (unter 5 m/s)
            (9.0, (-97 + DX, -187.0, 2.6), (-50 + DX, -165, 1.8), 50),
            (10.2, (-91 + DX, -183, 3.6), (22, -120, 5), 49),                               # steigt, Blick nach Nordosten: dort landen die Boegen (Herkunft der Pilger)
            (11.6, (10, -181.5, 9.0), (40, -115, 5), 47),
            (13.0, (28, -186.5, 12.5), (62, -150, 3), 46),                                    # "four days": ruhiger Bogen zum Suedostrand (um 13 m/s)
            (14.4, (48, -193, 12.5), (80, -165, 2), 45),
            (15.42, (63, -196.5, 9.5), (84, -180, 1), 43),                                 # "edge": am Rand, er steht rechts im Bild
            (16.6, (74, -198.5, 5.0), (KX - 1, KY + 4, 1), 40),
            # Rueckmeldung 32: Ankunft von Suedwesten, der Blick dreht nur noch in EINE Richtung weiter (kein Gegenschwenk mehr bei 18 s)
            (18.2, um(215, 6.0, 2.25), kz(0.75), 38),                                       # "stands a man": die weisse Gestalt im Schatten, der Strom zieht vor und hinter ihm vorbei
            (20.2, um(225, 5.4, 2.1), kz(0.8), 38),                                        # langsamer Bogen um ihn in Kopfhoehe: die Menge wischt durch den Vordergrund
            (23.4, um(240, 5.2, 1.95), kz(0.6), 36),
            (25.6, um(250, 4.6, 1.88), kz(0.5), 36),
            (26.7, (KX - 1.0, KY - 4.3, 1.85), kz(0.5), 36),                               # hinter seiner Schulter
            # "up"/"roofs": der Blick hebt sich zum Posten (Richtung weich von ihm zum Dach gedreht, Bildwinkel zieht zu), dann steigt die Kamera und
            # gleitet hofseitig an der Postenreihe entlang nach Norden (Rueckmeldung 31, P4: keine Kehrtwende mehr aufs Dach, alles unter 15 Grad/s)
            *hoch,
            (31.0, (KX + 3.0, KY + 1.0, 5.2), (113.6, -160.0, 11.6), 28),
            (33.0, ab0, ab_z0, 36),
            (34.6, (97.0, -161.0, 13.2), (112.5, -118.0, 12.0), 36),                       # weiter an der Reihe entlang nach Norden, bis die Blende uebernimmt
            (36.7, (97.5, -131.0, 16.5), (111.0, -80.0, 12.0), 36)], near=0.3, far=9000.0, frei=(True, True))
        self.ps1b = Fahrt(abflug, near=0.3, far=9000.0, frei=(True, True))                                    # Anflug auf das Fenster der Antonia, bis an die dunkle Oeffnung
        self.kam1 = Fahrt([                                                                # in der Kammer: ein Zug vom Gewand zur Tuer
            # Rueckmeldung 31, P6: der Flug geht innen weiter - durch den Gang am Burghauptmann vorbei, durch die Tuer, und setzt vor dem Gewand
            # auf. Kein Schwenk; bei "locked" faellt hinter der Kamera die Tuer zu, das Sonnenlicht auf dem Gewand erlischt.
            (39.9, (9.0, 0.15, 2.15), (-1.9, -0.25, 1.30), 46),
            (40.7, (5.6, 0.25, 1.85), (-1.9, -0.25, 1.28), 46),
            (41.5, (2.6, 0.40, 1.68), (-1.9, -0.25, 1.22), 45),
            (42.6, (0.75, 0.35, 1.48), (-1.9, -0.25, 1.16), 44),
            (44.3, (0.45, 0.30, 1.42), (-1.9, -0.25, 1.14), 43)], near=0.1, far=200.0)       # gelandet: Kopfbund bis Saum im Bild
        tx, ty, tz = self.turm
        # PS2/PS3 (Rueckmeldung 32): rueckwaerts ruhig aus der Burg (unter 20 m/s), weiche Blende bei 47,3 s in die hohe Schraegsicht, die nur noch
        # langsam weiterzieht (unter 25 m/s); die Karte blendet sich darueber ein - kein Steigflug mit 100 m/s mehr.
        self.ps2a = Fahrt([
            (44.3, (tx + 20, ty - 23, tz - 2.5), (tx, ty, tz - 8), 30),
            (45.18, (tx + 30, ty - 35, tz - 1.0), (tx, ty, tz - 8), 31),                    # "Roman fortress": rueckwaerts hinaus, die Burg an der Ecke des Hofs
            (46.5, (tx + 46, ty - 54, tz + 4.0), (tx - 6, ty - 6, tz - 10), 33),
            (47.9, (tx + 62, ty - 73, tz + 11.0), (tx - 14, ty - 14, tz - 12), 35)], near=2.0, far=12000.0, frei=(True, True))
        self.ps23 = Fahrt([
            (45.8, (143, -20, 256.0), (-50, 140, 0), 38),
            (46.8, (150, -30, 262.0), (-50, 140, 0), 38),
            (49.8, (170, -60, 280.0), (-50, 140, 0), 38),                                  # hohe Schraegsicht, langsame Umrundung
            (53.0, (192, -98, 298.0), (-50, 135, 0), 38),
            (55.5, (212, -134, 322.0), (-48, 120, 0), 38),                                 # das Modell geht in die Karte ueber (die Karte blendet sich bildfuellend ein)
            (61.1, (212, -134, 322.0), (-48, 120, 0), 38)], near=2.0, far=12000.0, frei=(True, False))
        hx, hy, _ = T.rahmen((T.HAUS_W + T.HAUS_O) / 2, 0.0)
        # PS4 (Rueckmeldung 32): die Totale von Suedosten zieht nur noch langsam heran (um 28 m/s in 100 m Hoehe); bei 69,2 s weiche Blende in den
        # ruhigen Sinkflug ueber dem Suedosthof (unter 16 m/s) statt 550 m Sturzflug.
        self.ps4a = Fahrt([
            (63.95, (478, -390, 113.0), (hx + 20, hy, 16), 30),                            # von Suedosten ueber dem Kidrontal: Ostmauer, Goldfront in der Morgensonne (Rueckmeldung 22 b)
            (66.6, (414, -348, 104.0), (hx + 20, hy, 14), 31),
            (69.9, (332, -296, 92.0), (hx + 20, hy, 12), 32)], near=0.3, far=9000.0, frei=(True, True))
        self.ps4 = Fahrt([
            (67.4, (118, -183, 21.0), (-15, -132, 2), 44),                                 # (vor der Blende: nur damit der Zug schon im Tempo beginnt)
            (68.6, (104, -178, 17.5), (-20, -130, 2), 44),                                 # ueber dem Suedosthof, vom Dach der Osthalle her
            (70.4, (86, -170, 12.0), (-45, -115, 4), 45),
            (72.0, (68, -162, 6.5), (-70, -90, 7), 46),                                    # "freed": hinab zu den Pilgern
            (73.5, (52, -155, 3.2), (-65, -68, 10), 46),
            (74.9, (42, -152, 2.3), (-40, -60, 12), 46),                                   # in Kopfhoehe zwischen den Pilgern
            # "100,000": die Masse wird sichtbar; dann fliegt die Kamera RUECKWAERTS nach Osten aufs Dach, der Blick bleibt ueber dem Hof und
            # dreht nur noch langsam nach Sueden, bis der Posten im Vordergrund steht und Kaiphas unter ihm (Rueckmeldung 31, P4: statt 320 Grad Schwenk)
            *schwenk(76.5, 84.0, [((40, -155, 7.5), 44), ((56, -162, 8.4), 45), ((74, -170, 9.4), 45), ((88, -177, 11.0), 44), ((97, -178.2, 12.8), 43)] + dach + [(e1, 40)],
                     124, (-2, -7, -11, -13, -15, -19, -21), a=0.3, v0=3.0, letzt=(KX, KY, 1.2), uhr=False),
            (87.6, e2, (KX, KY, 1.0), 23)], near=0.3, far=9000.0, frei=(True, False))                      # Schlussbild: lange Brennweite, Kaiphas lesbar (Rueckmeldung 29 M8)

    JITTER = True                                    # mehrere Abtastungen je Bild mit versetztem Pixelraster (drei.bild, Rueckmeldung 32)
    VERSCHLUSS = 0.65                                # Belichtung als Anteil der Bilddauer (0,5 = 180 Grad); etwas laenger, damit feine Reihen nicht springen

    def _bildweg(self, ta):
        """Geschaetzte Verschiebung des Bildes je Bild in Bildpunkten (1080p) aus der Kamerabahn; 0 an Schnitten, in der Karte."""
        if self.karte(ta) or any(abs(ta - sn) < 1.0 / 30 for sn in WECHSEL): return 0.0
        a, b = self.cam(max(A0, ta - 1.0 / 60)), self.cam(min(A1, ta + 1.0 / 60)); da = np.asarray(a.target) - np.asarray(a.eye); db = np.asarray(b.target) - np.asarray(b.eye)
        w = math.acos(float(np.clip(da @ db / np.linalg.norm(da) / np.linalg.norm(db), -1, 1))); v = float(np.linalg.norm(np.asarray(b.eye) - np.asarray(a.eye)))
        d = min(max(4.0, 2.5 * abs(float(a.eye[2]))), max(4.0, float(np.linalg.norm(da))))                      # Abstand der Dinge, die das Bild fuellen (grob: Hoehe ueber dem Hof, hoechstens der Blickpunkt)
        return (w + v / d) / math.radians(a.fov) * 1080.0

    def teilbilder(self, t):
        """Bewegungsunschaerfe (Rueckmeldung 29 N1, 30 K4, 31 P1-P4): Die eigentliche Unschaerfe rechnet der Renderer je Bildpunkt entlang der
        Kamerabewegung (drei.MB_FS, durchgehende Spur). Teilbilder braucht es dafuer nicht mehr (sie verdoppelten Schilder an Weltpunkten
        und erzeugten Mehrfachbilder, die weiter flimmerten). Reine Funktion von t."""
        return 1

    def in_kammer(self, ta): return WECHSEL[0] <= ta < WECHSEL[1] or 61.1 <= ta < 63.95
    def karte(self, ta): return 55.4 <= ta < 61.1

    def _zuege(self):
        """Die durchgehenden Einstellungen: (Anfang, Ende, Kamera(t), Nahgrenze, Ferngrenze). Wo zwei sich ueberlappen, wird weich ueberblendet
        (Rueckmeldung 32: Ueberblendschnitt statt Fernflug); wo sie aneinanderstossen, liegt ein Ortswechsel durchs Dunkel (WECHSEL)."""
        if not hasattr(self, "_zg"):
            k2 = lambda t: cam_weg([(61.1, (1.5, 1.6, 1.55), (-1.9, -0.25, 1.12), 38), (63.95, (0.7, 1.3, 1.5), (-1.9, -0.25, 1.12), 38)], t)   # wann er sich ankleiden darf: die verschlossene Kammer
            self._zg = [(0.0, 36.6, self.ps1.cam, 0.3, 9000.0), (35.6, WECHSEL[0], self.ps1b.cam, 0.3, 9000.0), (WECHSEL[0], WECHSEL[1], self.kam1.cam, 0.1, 200.0),
                        (WECHSEL[1], 47.8, self.ps2a.cam, 2.0, 12000.0), (46.8, 61.1, self.ps23.cam, 2.0, 12000.0), (61.1, 63.95, k2, None, None),
                        (63.95, 69.8, self.ps4a.cam, 0.3, 9000.0), (68.6, A1, self.ps4.cam, 0.3, 9000.0)]
            # Rueckmeldung 31, P4: Blick wie an einem Gimbal nachgefuehrt, hoechstens 15 Grad/s, je durchgehender Einstellung
            self._gimbal = [Gimbal(f, a_, b_, near=nah, far=fern) if nah and os.environ.get("GIMBAL", "1") != "0" else None for a_, b_, f, nah, fern in self._zg]
        return self._zg

    def _wahl(self, t):
        """Nummer der Einstellung zur Zeit t; in einer Ueberblendung nach self._zweig (0 = die alte laeuft weiter, 1 = die neue), sonst Wechsel in der Mitte."""
        Z = self._zuege(); t = min(max(t, 0.0), A1 - 1e-6); k = [i for i, z in enumerate(Z) if z[0] <= t < z[1]]
        if len(k) == 1: return k[0]
        zw = getattr(self, "_zweig", None)
        return k[1] if (zw == 1 or (zw is None and t >= 0.5 * (Z[k[1]][0] + Z[k[0]][1]))) else k[0]

    def blende(self, t):
        """None oder der Anteil (0..1) der neuen Einstellung in einer Ueberblendung zur Zeit t (drei.bild rechnet dann beide Bilder und mischt)."""
        Z = self._zuege(); ta = A0 + t; k = [i for i, z in enumerate(Z) if z[0] <= ta < z[1]]
        return ease((ta - Z[k[1]][0]) / (Z[k[0]][1] - Z[k[1]][0])) if len(k) == 2 else None

    def _roh(self, t):
        i = self._wahl(t); g = self._gimbal[i]
        return g.cam(t) if g is not None else self._zg[i][2](t)

    def cam(self, t):
        """An den fuenf unvermeidbaren Ortswechseln laeuft die Bewegung durch: Schub nach vorn ins Dunkel, aus dem Dunkel weiter nach vorn."""
        c = self._roh(t)
        if not self.in_kammer(t): return c          # Rueckmeldung 33, Q5: aussen kein Schub mehr - die Fahrten laufen an den Wechseln schon bzw. weiter (freie Enden), sonst ruckt es
        for sn in WECHSEL:
            if sn - WD <= t < sn + WD:
                w = ((t - (sn - WD)) / WD) ** 2 if t < sn else -((1.0 - (t - sn) / WD) ** 2)
                f = c.target - c.eye; d = float(np.linalg.norm(f)); f = f / d; k = min(0.3 * d, 9.0) * w      # hoechstens 9 m Schub (unter 45 m/s)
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
        tb = getattr(self, "_tb", None); hb = 0.5 * self.VERSCHLUSS / FPS / max(1, int(self.teilbilder(t if tb is None else tb))); R.mb = None   # halbe Belichtung je (Teil-)Bild
        if os.environ.get("MB", "1") != "0" and self._bildweg(ta) > 0 and not any(ta - hb < sn <= ta + hb for sn in WECHSEL + (55.4, 61.1)) and A0 <= ta - hb and ta + hb <= A1:
            R.mb = (self.cam(ta - hb).VP, self.cam(ta + hb).VP)
        vx, vy = getattr(self, "versatz", (0.0, 0.0))
        cam_o = copy.copy(cam)                         # Einblendungen haengen an der UNVERSETZTEN Kamera (Rueckmeldung 33): sonst sitzt ein Schild je Abtastung woanders und zittert
        if vx or vy: cam.P = cam.P.copy(); cam.P[0, 2] += 2.0 * vx / 1920.0; cam.P[1, 2] += 2.0 * vy / 1080.0; cam.VP = cam.P @ cam.V
        o = Overlay(cam_o); fade = mix(0.75, 1.0, ease(ramp(t, 0.0, 0.6))) * (1.0 - 0.12 * ramp(ta, 86.94, 87.6)) * min([1.0] + [ease(min(1.0, (sn - ta) / WD_IN if ta < sn else (ta - sn) / (WD_AUS if k_ < 3 else 0.9))) for k_, sn in enumerate(WECHSEL) if k_ != 2])
        if kammer:
            if ta < 50: self.ka.draw(cam, ta, auf=1.0 - ramp(ta, 43.4, 43.96), wache=True)
            else: self.ka.draw(cam, ta, auf=0.16, licht=ramp(ta, 63.16, 63.26) * (1.0 + 0.7 * pulse(ta, 63.16, 63.5, 0.1, 0.5)))   # Schlag 3: die Lampe wird auf dressed entzuendet (Ant. 18,93)
            if ta < 41.5:
                T_ = self.ka.teile
                for key, name, tw, dx, dy in (("schild", "BREASTPLATE · 12 STONES", 40.3, 190, -30), ("saum", "ROBE · BELLS AND POMEGRANATES", 40.8, 200, -40)):
                    self.platte(o, tuple(T_[key]), name, pulse(ta, tw, 41.45, 0.25, 0.15), dx, dy, size=30)
            if ta < 50:
                o.text((96, 80), "INSIDE THE ANTONIA FORTRESS", "Inter-Bold.otf", 34, RED, pulse(ta, 40.2, 44.2, 0.3, 0.2), "l", 2.5)
                o.text((96, 1000), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, pulse(ta, 40.4, 44.2, 0.4, 0.2) * 0.8, "l", 0.3)
            fd = fade
            im = R.end(o.im if o.used else None, bloom=0.2, thr=1.5, vig=0.5, fade=fd); self.ka.fertig(); return im
        blick = ramp(ta, 26.9, 27.9) if ta < 40 else (1.0 if ta > 64 else 0.0)
        gk = (pulse(ta, 19.7, 22.4, 0.3, 0.9) + pulse(ta, 36.0, 37.6, 0.3, 0.4)) * 0.20 + pulse(ta, 85.0, 87.7, 0.5, 0.1) * 0.5
        gp = pulse(ta, 31.85, 34.4, 0.35, 0.5) if ta < 40 else pulse(ta, 80.35, 83.6, 0.6, 0.6)
        ga = pulse(ta, 44.75, 53.5, 0.4, 0.5)
        dunkel = 0.0; hell = 1.0
        # Rueckmeldung 34: Sonnen-Azimut je durchgehender Einstellung (nur der Azimut; Hoehe, Farbe, Staerke wie Testfahrt 2), damit die Menge im Gegenlicht steht
        sd = sonne_az(SONNE_AZ[self._wahl(ta)]); R.env["sunDir"] = tuple(sd)
        R.env.update(sunCol=tuple(c * hell * w for c, w in zip(H.TAG["sunCol"], (1.10, 1.0, 0.86))), skyCol=tuple(c * hell * 0.86 for c in H.TAG["skyCol"]), gndCol=tuple(c * hell for c in H.TAG["gndCol"])); R.lights = []
        R.singen = pulse(ta, 69.6, 80.6, 1.0, 1.0) * (1.0 + 0.9 * ramp(ta, 77.98, 78.5))                                  # Singen: die Gruppen wiegen im Takt, bei "singing" staerker
        R.hide = 0.0; h.setze_blick(blick); h._lf = []; h._tr = self.tv.setze(t)
        volk = self.m.setze(t, cam); h._st = [volk]; e = np.asarray(cam.eye, float); sv = self.sv.setze(t) if ta < 8.0 or e[1] < -200 else []; fest = [h.berg, h.saeulen, h.fest, h.antonia, self.tor] + h.posten; kai = [h.kaiphas[h._k]]
        alle = fest + h.innen_volk + volk + kai + sv + h._tr + h.stadt.schatten + [self.speer_s]
        if self._wahl(ta) == 6:                                                              # Rueckmeldung 35: Totale - Schatten heller und warm statt blaugrau
            wa = [float(x) for x in os.environ.get("TOT_AMB", "1.25,1.05,0.80,1.5").split(",")]
            R.env.update(skyCol=tuple(c * hell * 0.86 * w for c, w in zip(H.TAG["skyCol"], wa[:3])), gndCol=tuple(c * hell * wa[3] for c in H.TAG["gndCol"]))
        R.sonne(alle, (-60, -40, 0), 520.0, size=8192, soft=0.9)
        # Nahe Schattenkarte STETIG gefuehrt (Rueckmeldung 29, M2 c): Mitte vor der Kamera, Radius waechst mit der Hoehe ueber Grund - kein Umschalten
        # zwischen Tal, Hof und Luftbild mehr (das sprang bei 0:18 mitsamt dem Dunst).
        f = np.asarray(cam.target, float) - e; dxy = float(np.linalg.norm(f[:2])); f[2] = 0; f /= max(np.linalg.norm(f), 1e-6)
        wi = ramp(165.0 - abs(e[0]), -20.0, 20.0) * ramp(255.0 - abs(e[1]), -20.0, 20.0); ho = max(0.0, e[2] - mix(float(B.hoehe(np.array([e[0]]), np.array([e[1]]))[0]), 0.0, wi))   # Hoehe ueber Grund (ueber dem Berg: ueber dem Hof)
        tal_w = ramp(e[1], -300.0, -230.0)                                                   # 0 = draussen ueber dem Tal, 1 = ueber dem Berg
        rad = float(np.clip(40.0 + 1.0 * max(0.0, ho - 8.0), 40.0, 300.0)); vor_ = min(dxy, rad * 0.65)
        R.sonne(alle, (e[0] + f[0] * vor_, e[1] + f[1] * vor_, min(e[2] - ho, 0.0)), rad, size=8192, soft=(0.10 + rad * 0.0012) * (1.0 - 0.75 * pulse(ta, 79.4, 84.8, 1.0, 0.8)), stufe=1, tiefe=1500.0)   # 80-84 s: harte Kanten fuer die Speerschatten
        bl = np.asarray(cam.target, float) - e; bl /= max(np.linalg.norm(bl), 1e-6); gegen = max(0.0, float(bl @ sd)) ** 3
        ende = ease(ramp(ta, 86.94, 87.6)); frei = pulse(ta, 78.82, 80.3, 0.5, 0.9)                                   # "end": kuehl und entsaettigt; "freedom": das Licht bricht durch
        R.look.update(belichtung=0.55 * (1.0 - 0.28 * gegen) * (1.0 + 0.12 * frei), saett=1.0 - 0.6 * ende, kuehl=ende, vol=0.5 + 1.0 * frei)                                # ins Gegenlicht: abblenden statt ueberstrahlen
        dunst = mix(0.00028, mix(0.0011, 0.00028, ramp(e[2], 25.0, 90.0)), tal_w)
        if self._wahl(ta) == 6: dunst = float(os.environ.get("TOT_FOG", 0.0011))                # Rueckmeldung 35: Totale mit dem Dunst der Testfahrt 2 (golden zur Sonne hin)
        R.begin(cam, fog=dunst)       # im Tal und in der Hoehe wenig Dunst, stetig ueberblendet
        h.draw(cam, t, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga * 0.3); R.draw(self.tor)
        for m in sv: R.draw(m, sway=1.0)
        if 49.0 <= ta < 53.55:
            hin = ramp(ta, 50.0, 51.1); rueck = ramp(ta, 52.2, 53.3); u_ = max(0.001, hin - rueck)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 49.95, 53.5, 0.2, 0.25), 2.2, to=u_, depth=False)
            self.licht_p = self.weg_p[min(len(self.weg_p) - 1, max(0, int(round(u_ * (len(self.weg_p) - 1)))))]
        if 44.0 < ta < 54.0 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)
        for name, tw in (("EGYPT", 9.48), ("SYRIA", 10.42), ("ROME", 11.44)):
            if 8.6 < ta < 12.9: R.line(self.bogen[name][0], AMBER, 4.0, pulse(ta, tw - 0.75, 12.6, 0.15, 0.3), 2.4, to=max(0.001, ramp(ta, tw - 0.75, tw)), depth=True)
        if 72.6 < ta < 75.0: R.line(self.bogen["EGYPT"][0], AMBER, 4.0, pulse(ta, 73.3, 74.7, 0.4, 0.5), 2.6, depth=True)   # "Egypt": derselbe Bogen glueht am Suedwesthimmel auf

        # ------------------------------------------------------------------------------------------ Schrift
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 0.4, 5.2, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT, pulse(ta, 1.2, 5.2, 0.5, 0.4) * 0.85, "l", 2.5)
        for name, tw, dx, dy in (("EGYPT", 9.48, -150, -120), ("SYRIA", 10.42, 130, -150), ("ROME", 11.44, 150, -90)):      # Herkunft der Pilger: der Bogen landet auf dem Wort
            self.platte(o, self.bogen[name][1], name, pulse(ta, tw, 12.6, 0.2, 0.3), dx, dy, AMBER, size=34)
        wochenstrahl(o, ta, 12.5, 14.6, 0.3, [(4.75, "PASSOVER", 13.6, AMBER)], y=975, x0=500, x1=1420, blende=0.35)   # kurz und tief (Rueckmeldung 30 K2); die zweite Leiste entfaellt
        if 17.0 <= ta < 26.7:
            p = h.k_kopf + np.array([0, 0, 0.12])
            self.platte(o, tuple(p), "CAIAPHAS", pulse(ta, 19.7, 23.6, 0.35, 0.4), 150, -110, size=38, sub="HIGH PRIEST · AD 18 – 36/37")
        if 45.0 <= ta < 47.4: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 45.2, 46.85, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON")
        if 47.4 <= ta < 53.7:
            self.platte(o, (tx, ty, tz + 3), "ANTONIA", pulse(ta, 47.45, 53.5, 0.3, 0.3), -150, -40, RED)
            self.platte(o, T.rahmen(T.HAUS_O - 20, 0, T.Z_HAUS + T.HAUS_H), "TEMPLE", pulse(ta, 47.25, 53.5, 0.3, 0.3), 150, -40)
            if 49.95 < ta < 53.5 and hasattr(self, "licht_p"):
                q = cam_o.px(tuple(self.licht_p))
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
        a = ramp(ta, 54.75, 55.45) if ta < 61.1 else 0.0                                                                    # Modell -> Karte, bildfuellend (Rueckmeldung 29 M6)
        if a > 0:
            vk = self.vk; JER, ROM, CAE = (35.235, 31.778), (12.485, 41.893), (34.89, 32.50); lg = lambda x0, x1, w: math.exp(mix(math.log(x0), math.log(x1), w))
            w1 = ease(ramp(ta, 54.85, 56.4)); w2 = ease(ramp(ta, 58.95, 59.85))
            br = lg(lg(2.2, 34.0, w1), 3.4, w2); cx = mix(mix(35.235, 24.5, w1), 35.0, w2); cy = mix(mix(31.778, 36.4, w1), 32.12, w2); vk.setze(cx, cy, br)
            pv = ramp(ta, 55.56, 55.76); vk.zeichne(o, a, pv * (0.75 + 0.25 * pulse(ta, 55.56, 56.4, 0.15, 0.6)))
            pj = vk._p(*JER); weit = a * (1.0 - ramp(ta, 58.9, 59.3)); aj = a * (1.0 - ramp(ta, 55.5, 55.9)); o.dot(pj, 10.0, TEXT, aj, outline=(4, 7, 14)); o.text((pj[0] + 22, pj[1] - 22), "JERUSALEM", "InterDisplay-Bold.otf", 44, TEXT, aj, "l", 3.0)                                                         # was nur in der weiten Karte steht
            o.text((pj[0] - 46, pj[1] - 34), "IUDAEA", "InterDisplay-Bold.otf", 56, RED, weit * pv, "r", 4.0); o.text((pj[0] - 46, pj[1] + 36), "ROMAN PROVINCE SINCE AD 6", "Inter-SemiBold.otf", 30, TEXT, weit * pv, "r", 2.0)
            ar = weit * ramp(ta, 56.5, 56.8); pr = vk._p(*ROM); o.dot(pr, 11.0, RED, ar, outline=(4, 7, 14)); o.text((pr[0] + 22, pr[1] - 30), "ROME", "InterDisplay-Bold.otf", 56, RED, ar, "l", 4.0)
            fb = vk.bogen(o, JER, ROM, ramp(ta, 56.6, 57.4), weit * ramp(ta, 56.5, 56.7), RED, 0.16, 5.0)
            # Schlag 1, "taxes" (57,86): ein Denar faellt auf Judaea, Muenzen ziehen auf dem Bogen nach Rom
            GOLD, GRAND = (226, 190, 104), (120, 88, 30); wf = ramp(ta, 57.86, 58.26) ** 2
            if ta >= 57.86 and weit > 0:
                rr = mix(120.0, 30.0, wf); py = mix(pj[1] - 330.0, pj[1], wf); ad = weit * ramp(ta, 57.86, 57.94) * (1.0 - ramp(ta, 58.26, 58.5))
                o.dot((pj[0], py), rr, GOLD, ad, outline=GRAND); o.dot((pj[0], py), rr * 0.78, (236, 204, 124), ad, outline=GRAND)
                st = ramp(ta, 58.26, 58.7); o.dot(pj, 30.0 + 70.0 * st, GOLD, weit * 0.5 * (1.0 - st) * (ta >= 58.26))
                for i in range(8):
                    s_ = (ta - 58.26) * 1.5 - i * 0.11
                    if 0 < s_ < 1: o.dot(fb(s_), 15.0, GOLD, weit * min(1.0, (1 - s_) * 6), outline=GRAND)
            # Schlag 2, "high priest" (60,12): der Statthalter in Caesarea setzt den Hohenpriester in Jerusalem ein (Ant. 18,33-35)
            nah = a * ramp(ta, 59.6, 59.9)
            if nah > 0:
                pc = vk._p(*CAE); o.dot(pc, 11.0, RED, nah, outline=(4, 7, 14)); o.text((pc[0] - 24, pc[1] - 26), "CAESAREA", "InterDisplay-Bold.otf", 44, RED, nah, "r", 3.0)
                o.dot(pj, 11.0, TEXT, nah, outline=(4, 7, 14)); o.text((pj[0] + 24, pj[1] + 4), "JERUSALEM", "InterDisplay-Bold.otf", 44, TEXT, nah, "l", 3.0)
                vk.bogen(o, CAE, JER, ramp(ta, 60.12, 60.5), nah * (ta >= 60.12), RED, -0.22, 7.0)
                ag = nah * ramp(ta, 60.12, 60.3); o.plate((1060, 250, 1840, 400), ag * 0.9)
                o.text((1090, 268), "VALERIUS GRATUS · AD 18", "InterDisplay-Bold.otf", 50, RED, ag, "l", 2.0); o.text((1092, 340), "ROMAN GOVERNOR · Josephus, Antiquities 18.33–35", "Inter-SemiBold.otf", 24, TEXT, ag, "l", 0.8)
        a = pulse(ta, 74.9, 79.9, 0.3, 0.5)
        if a > 0:
            fw = np.asarray(cam.target, float) - e; fw[2] = 0; fw /= max(np.linalg.norm(fw), 1e-6); q = cam_o.px((e[0] + fw[0] * 150.0, e[1] + fw[1] * 150.0, 46.0))
            if q:
                q = (q[0], min(max(q[1], 210.0), 760.0))                                    # bleibt im Bild, wenn die Kamera sich neigt
                o.text((q[0], q[1] - 70), "≈ 100,000", "InterDisplay-Bold.otf", 96, TEXT, a, "m", 3.0)
                o.text((q[0], q[1] + 44), "PILGRIMS · MODERN ESTIMATE", "Inter-SemiBold.otf", 30, TEXT, a * 0.9, "m", 3.0)
        a = pulse(ta, 33.3, 35.1, 0.25, 0.3)
        if a > 0:
            o.plate((84, 900, 640, 1010), a * 0.88); o.text((106, 912), "ROMAN AUXILIARIES", "InterDisplay-Bold.otf", 40, RED, a, "l", 2.5)
            o.text((108, 968), "Josephus, War 2.224", "Inter-Medium.otf", 22, TEXT_DIM, a, "l", 0.5)
        o.note("Reconstruction", pulse(ta, 0.3, 4.0, 0.4, 0.5))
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
