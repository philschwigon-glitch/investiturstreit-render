"""Block F · die Fahrt an die Front (3:21,6–5:04,2), Runde „beste Qualitaet“: Mischung aus Vogelperspektive und ECHTER Naehe, so wenig Schnitte wie moeglich.
Jeder Ortswechsel laeuft ueber die Karte (gemein.Kartenflug + karte_legen): hinaus aus dem Ort – das Zugsymbol mit Rauchfahne faehrt die Strecke – langsam hinein,
bis der Kartenpunkt (Ring) auf dem echten fahrenden Zug liegt. An jedem Ort EINE durchgehende Kamerafahrt (keine Schnitte, keine Blenden, keine Lupen):
  201,6–209,4 Verladung bei Nacht, Lager Lechfeld: hinab in die Naheinstellung (Maedchen reicht Wenzl den Apfel 208,0; eine Frau dem Kameraden Zigaretten 209,0)
  209,4–219,5 hinaus (4,1 s) · 64 Tage bis Heiligabend als Band · Lechfeld -> Ruedesheim · hinein (6,0 s) an den Rhein: tiefe Kamera vom Strom, Denkmal ueber den Weinbergen
  219,5–240,5 Rhein: heran an die singenden Maenner in Wenzls Wagentuer – Fahrt am Zug entlang zum aufgeschnittenen Abteil: der Mann aus der 1. Kompanie schreibt (UNBENANNT)
  240,5–250,3 hinaus (4,0 s) · auf der Karte kommt der Gegenzug entgegen · hinein (5,6 s) vor Aachen; 250,3–257,7 hinab in die Gasse zwischen den Zuegen: Wagentuer gegenueber der Luke
  257,7–266,3 hinaus (4,0 s) · ueber die Grenze · hinein (4,6 s) nach Belgien bei Nacht: Gewehre in den Tueren, dann hinauf: gesprengte Bruecke, Lokwrack, frische Graeber
  270,4–280,0 hinaus (4,0 s) · hinein (5,6 s) nach Loewen: die ausgebrannte Bibliothek gross hinter dem Zug, hinauf an die Fensterhoehlen, hinab zum Mann mit dem Strick in der Wagentuer
  288,3–297,7 hinaus (4,0 s) · hinein (5,4 s) nach Lille: senkrecht hinab in den Arkadenhof der Boerse zu den Schlafenden; ab 299,4 hebt sich der Blick nach Norden (Wetterleuchten der Front)
Der Zug ist ueberall derselbe (transport.py). Orte aus reise.py, Umgebung und weiter Grund aus umland.py (weite, Rheinleben), Blaetter aus w03_fahrt.
Kamerafahrten: Schluessel (Augpunkt, Blick, Abstand) mit herm() ohne Ueberschwingen; beim Hinausflug ziehen die Schluessel erst aus der Naehe zurueck, waehrend der Kartenflug
schon beginnt. Flugverlauf verlauf(): Kartenteil und Landschaftsteil getrennt gewichtet (sonst durchfliegt man die Landschaft in unter einer Sekunde).
ANNAHMEN: Wagenfolge (transport.py); Streckenpunkte zwischen den belegten Stationen (w03_fahrt.WEG, geglaettet); der Ort „Belgien bei Nacht“ liegt auf der Strecke zwischen
Luettich und Loewen; die Szenen an den Wagentueren (Singen, Gewehre, Blick zu den Gefangenen), wer am Lechfeld Gaben reichte, Schlaflage in Lille, Moewen/Nachen/Winkende
am Rhein. Der Gegenzug als zweites Symbol auf der Karte und der roetliche Schein in den Fensterhoehlen (Erinnerung an den Brand im August) sind Sinnbilder.
Anschluss: e_lechfeld endet hell auf k_v[0] mit demselben Licht (201,6 s; deshalb hier KEINE Aufblende), g_befehl beginnt bei 304,2 s aus dem Schwarz (Abblende bleibt)."""
import math, datetime
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, reise, innen as I, lechfeld as LF, verladen as VL, umland as UM, transport as TR, w03_fahrt as W3
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT
from w03_fahrt import auf, ROT, KHAKI, GRAU, HELL

K = KG.Karte1914
NAMEN = dict(lech="LECHFELD", rued="RÜDESHEIM", koeln="COLOGNE", aachen="AACHEN", luett="LIÈGE", loew="LOUVAIN", lille="LILLE")
ORTE = dict(W3.ST, belg=(5.20, 50.745))
#            von      nach      hinaus            hinein            Zug faehrt        ruhende Karte (lon, lat, Breite in Grad)
HOPS = (("lech", "rued", (209.4, 213.5), (213.5, 219.5), (212.2, 215.0), (9.3, 49.2, 6.5)), ("rued", "aachen", (240.5, 244.5), (244.7, 250.3), (242.7, 245.6), (7.0, 50.45, 4.2)),
        ("aachen", "belg", (257.7, 261.7), (261.7, 266.3), (259.6, 262.6), (5.65, 50.75, 2.6)), ("belg", "loew", (270.4, 274.4), (274.4, 280.0), (272.2, 275.2), (4.95, 50.80, 2.0)),
        ("loew", "lille", (288.3, 292.3), (292.3, 297.7), (290.4, 293.2), (3.9, 50.75, 3.6)))
#  Welt: Oeffnungsradius der Karte (m), Nordazimut, Kippen der Kamera zwischen diesen Sichtbreiten (m), Nebel
WELT = dict(lech=(1500.0, -18.8, (3600.0, 40.0), 0.0006), rued=(900.0, 0.0, (2600.0, 240.0), 0.0006), aachen=(800.0, 0.0, (2400.0, 240.0), 0.0011), belg=(420.0, 0.0, (1300.0, 50.0), 0.0026),
            loew=(420.0, 0.0, (1300.0, 75.0), 0.0030), lille=(420.0, 0.0, (26.0, 14.0), 0.0016))

def herm(keys, t):
    """Kamerafahrt ohne Halt durch Schluessel (t, (ex, ey, ez, az, el, d, fov)): Augpunkt, Blickrichtung (el > 0 = nach unten), Abstand zum Gegenstand (logarithmisch)."""
    T = np.array([k[0] for k in keys], float); V = np.array([k[1] for k in keys], float); V[:, 5] = np.log(V[:, 5]); t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
    D = (V[1:] - V[:-1]) / (T[1:] - T[:-1])[:, None]; M = np.zeros_like(V); gl = D[:-1] * D[1:] > 0                                    # Steigungen ohne Ueberschwingen: wo eine Groesse umkehrt, ruht sie dort
    M[1:-1][gl] = (2.0 * D[:-1] * D[1:] / np.where(gl, D[:-1] + D[1:], 1.0))[gl]; h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - u2 * 2 + u) * h * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * h * M[i + 1]; v[5] = math.exp(v[5]); return v
def verlauf(u, sw, uw=0.42):
    """Flugverlauf 0..1 -> s (0 = Karte, 1 = unten), stetig differenzierbar, weich an beiden Enden: der Kartenteil (s bis sw) nimmt den Anteil uw der Zeit, der Teil
    ueber der sichtbaren Landschaft den Rest. (gemein.sanft allein durchfliegt die Landschaft in unter einer Sekunde, weil die Karte ueber 400 km breit ist.)"""
    u = min(1.0, max(0.0, u)); d1, d2 = sw / uw, (1.0 - sw) / (1.0 - uw); m = 2.0 * d1 * d2 / (d1 + d2)
    if u < uw: h, a, y0, y1, m0, m1 = uw, u / uw, 0.0, sw, 0.0, m
    else: h, a, y0, y1, m0, m1 = 1.0 - uw, (u - uw) / (1.0 - uw), sw, 1.0, m, 0.0
    return (2 * a ** 3 - 3 * a ** 2 + 1) * y0 + (a ** 3 - 2 * a ** 2 + a) * h * m0 + (-2 * a ** 3 + 3 * a ** 2) * y1 + (a ** 3 - a ** 2) * h * m1
def unten(v, dx=0.0, dz=0.0):
    """Augpunkt-Schluessel -> (Ziel, Abstand, az, el, fov) fuer Cam und Kartenflug."""
    b = KG.blick((v[0] + dx, v[1], v[2] + dz), v[3], v[4], v[5], v[6]); return (b[0], b[1], b[2]), b[3], b[4], b[5], b[6]

class Szene(W3.Szene):
    name = "f_fahrt"; A0 = 201.6; DUR = 102.6; out = "f_fahrt.mp4"
    def __init__(self):
        super().__init__(); R = self.R; self.T = TR.Transport(R); self.L = LF.Lechfeld(R); self.V = VL.Verladen(self.L, self.T); self.U = {}; self.FW = {}; v = self.V; xt = v.xt
        self.k_v = [(201.6, (xt + 8.0, 500.0, 0.0, 250.0, 262.0, 42.0, 38.0))]; e = Cam(*[self.k_v[0][1][:3], *self.k_v[0][1][3:]]).eye       # Uebergabe aus e_lechfeld: diese Pose bleibt
        self.c = dict(
            lech=[(201.6, (e[0], e[1], e[2], 262.0, 42.0, 250.0, 38.0)), (204.6, (xt + 50.0, 499.0, 23.0, 268.0, 22.0, 55.0, 38.0)), (207.2, (xt + 10.5, 495.35, 1.75, 285.0, 5.0, 6.0, 36.0)), (209.2, (xt + 9.7, 495.5, 1.65, 287.0, 4.0, 5.1, 34.0)), (211.4, (xt + 50.0, 499.0, 23.0, 268.0, 22.0, 55.0, 38.0))],
            rued=[(219.5, (40.0, -50.0, 0.6, -25.0, 0.5, 60.0, 46.0)), (221.9, (55.3, -7.2, 2.7, -28.0, 3.0, 6.6, 40.0)), (223.6, (54.8, -6.6, 2.7, -27.0, 3.0, 6.0, 40.0)), (225.2, (44.5, -8.2, 3.3, -25.0, 6.0, 8.5, 40.0)), (227.0, (34.0, -3.9, 3.0, -17.0, 12.0, 4.3, 36.0)),
                  (232.0, (33.6, -3.8, 2.9, -12.0, 11.0, 4.2, 36.0)), (236.2, (35.3, -8.2, 3.6, -13.0, 9.0, 9.0, 36.0)), (240.6, (36.2, -12.5, 4.2, -9.0, 8.0, 13.0, 36.0)), (242.4, (42.0, -46.0, 7.0, -18.0, 4.0, 52.0, 42.0))],
            aachen=[(250.3, (-43.6, -14.2, 25.4, 78.0, 24.0, 60.0, 38.0)), (252.8, (-6.2, -2.9, 2.7, 93.0, 2.0, 7.0, 54.0)), (255.2, (-5.4, -2.8, 2.65, 95.0, 1.0, 6.5, 52.0)), (257.8, (-4.2, -2.4, 2.6, 112.0, 0.0, 5.0, 48.0)), (258.8, (-8.0, -2.8, 7.5, 102.0, 12.0, 14.0, 46.0)), (260.2, (-36.0, -14.0, 25.0, 80.0, 24.0, 60.0, 38.0))],
            belg=[(266.3, (-1.5, -16.6, 3.5, 12.0, 5.0, 17.0, 38.0)), (268.4, (-40.0, -92.7, 50.0, 12.0, 30.0, 100.0, 38.0)), (270.6, (-52.0, -100.0, 62.0, 10.0, 34.0, 115.0, 38.0))],
            loew=[(280.0, (0.0, -36.7, 11.85, 0.0, 6.0, 56.0, 38.0)), (284.6, (-1.2, -10.0, 9.2, 2.0, 2.0, 34.0, 38.0)), (286.6, (12.4, -8.4, 3.0, 6.0, 3.0, 7.2, 38.0)), (288.5, (5.6, -8.8, 3.0, 4.0, 3.0, 7.6, 38.0)), (290.4, (2.0, -38.0, 12.0, 0.0, 6.0, 58.0, 38.0))],
            lille=[(297.7, (3.6, -8.7, 5.56, 0.0, 28.0, 11.0, 38.0)), (299.4, (4.0, -8.0, 4.8, 2.0, 24.0, 10.0, 38.0)), (301.3, (2.0, -8.8, 19.5, 0.0, 12.0, 40.0, 38.0)), (303.0, (0.0, -60.0, 31.0, 0.0, 8.5, 120.0, 38.0)), (304.4, (0.0, -108.7, 37.9, 0.0, 7.0, 180.0, 38.0))])
        # Strecke in Laenge/Breite (geglaettet) und die Stationen als Anteil der Bogenlaenge
        P = KG.glatt(np.array(W3.WEG), 5); s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]) * 0.64, np.diff(P[:, 1])))]); self.P_ll = P; self.s_ll = s / s[-1]; self.u_st = {}; self.ll_st = {}
        for k, p in ORTE.items(): i = int(np.argmin(np.hypot((P[:, 0] - p[0]) * 0.64, P[:, 1] - p[1]))); self.u_st[k] = float(self.s_ll[i]); self.ll_st[k] = (float(P[i, 0]), float(P[i, 1]))
        self.KF = {K.D: (GRAU, 0.85), K.B: (ROT, 0.30), K.F: (ROT, 0.30)}

    # ------------------------------------------------------------------------------------------------ Zuglauf (x der Lokspitze) und Orte
    @staticmethod
    def xr(t): return 228.0 - 6.0 * (t - 215.0)
    def xa(self, t): return -self.T.tuer_s() - 1.1 * (t - 254.0)                    # vor Aachen im Schritttempo; Wenzls Wagentuer bei x = 0 um 254 s
    def xg(self, t): return 50.8 + 0.8 * (t - 253.5)                                # Gefangenenzug nach Osten: eine Luke steht Wenzls Tuer bei 253,5 s gegenueber, die naechste bei 256,4 s
    @staticmethod
    def xb(t): return -28.0 - 15.0 * (t - 268.2)
    def xw(self, t): return 12.0 - self.T.tuer_s() - 5.0 * (t - 287.0)             # Loewen: Wenzls Wagentuer faehrt bei 285–289 s an den Fensterhoehlen vorbei
    def welt(self, t):
        for (von, nach, aus, ein, rs, kt) in HOPS:
            if t < aus[1]: return von
        return "lille"
    def anker(self, w, t):
        """(x-Versatz der Kameraschluessel, z-Versatz, Ort des Zugs fuer den Kartenpunkt)."""
        T = self.T
        if w == "lech": v = self.V; return 0.0, 0.0, (v.xt - 1.4, 560.0, 2.0)
        if w == "rued": x = self.xr(t); return x, 0.0, (x + 8.0, 0.0, 2.0)
        if w == "aachen": x = self.xa(t); return x + T.tuer_s(), 0.0, (x + 8.0, 0.0, 2.0)
        if w == "belg": x = self.xb(t); return x + T.tuer_s(), reise.Reise.DAMM, (x + 8.0, 0.0, reise.Reise.DAMM + 2.0)
        if w == "loew": return 0.0, 0.0, (self.xw(t) + 8.0, 0.0, 2.0)
        return 0.0, 0.0, (0.0, 0.0, 2.0)
    def um(self, art):
        if art not in self.U:
            R = self.R; D = reise.Reise
            if art == "rued": self.U[art] = UM.weite(R, 21, "rhein", (-1500.0, -700.0, 1500.0, 1000.0), hoehe=D.rhein_h, dz=-1.5) + [UM.Rheinleben(R, self.W)]
            elif art == "aachen": self.U[art] = list(UM.land(R, 7, -880, 880, 26.0)[:2]) + UM.weite(R, 22, "land", (-900.0, -700.0, 900.0, 700.0))
            elif art == "belg": self.U[art] = list(UM.land(R, 9, -420, 420, 22.0, kanal=0.0, nacht=True, ruinen=0.35, yg=(-290, 290))[:2]) + UM.weite(R, 23, "nacht", (-420.0, -300.0, 420.0, 300.0), dz=-1.4)
            elif art == "loew": self.U[art] = list(UM.land(R, 13, -420, 420, 16.0, nacht=True, ruinen=0.6, yg=(-290, 290), verbot=(-72.0, 135.0))[:2]) + UM.weite(R, 24, "nacht", (-420.0, -300.0, 420.0, 300.0))
            else: self.U[art] = [UM.stadt(R, 11)[0]] + UM.weite(R, 25, "stadt", (-420.0, -420.0, 420.0, 420.0))
        return self.U[art]

    # ------------------------------------------------------------------------------------------------ die Welt zeichnen
    def zeichne(self, w, cam, t):
        R, W, T = self.R, self.W, self.T; nb = WELT[w][3] * min(1.0, 300.0 / max(cam.dist, 1.0)); bloom, vig = 0.45, 0.35
        def sonne(an):
            if self._sonne != an:
                if an == "r": W.rhein_schatten()
                elif an == "v": self.L.schatten(False, center=(self.V.xt, 500.0, 0.0), radius=220.0)
                else: R.sonne(())
                self._sonne = an
        if w == "lech":
            Lw, V = self.L, self.V; tw = t - 204.6 + 9.0 * 40; nah = ramp(t, 202.2, 205.2)                                              # Apfel wechselt die Hand bei 208,0 s, die Zigaretten bei 209,0 s
            Lw.licht(0.80, "tag"); V.lichter(nah); sonne("v"); Lw.bild(cam, 300.0 + tw, nacht=0.80, fog=WELT[w][3] * min(1.0, 400.0 / max(cam.dist, 1.0)) * (1.0 - 0.67 * nah), tk=60.0 + (t - 165.0)); V.bild(tw, True); bloom, vig = 0.8, 0.45
        elif w == "rued":
            W.bauen("rhein"); U = self.um("rued"); W.rhein_licht(); sonne("r"); xf = self.xr(t); R.lights = [((xf + T.abteil_s(), -0.5, 3.0), 3.6, (1.05, 0.92, 0.70))]
            W.rhein_welt(cam, t, T.m_dampf, nb)
            for m in U[:-1]: R.draw(m)
            U[-1].bild(cam, t); W.schwellen(cam, (0.0,)); T.bild(I.tr(xf, 0.0, 0.0), t, 6.0, "sing", cam, 0.5, schau=True)
        elif w == "aachen":
            W.bauen("aachen"); U = self.um("aachen"); W.aachen_licht(); sonne(None); W.aachen_welt(cam, t, self.xg(t), fog=nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0, W.YG)); T.bild(I.tr(self.xa(t), 0.0, 0.0), t, 1.1, "guck", cam, 0.5)
        elif w == "belg":
            W.bauen("belg"); U = self.um("belg"); W.nacht_licht(2.2); sonne(None); W.belg_welt(cam, nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0,), W.DAMM, 0.8); T.bild(I.tr(self.xb(t), 0.0, W.DAMM), t, 15.0, "gewehr", cam, 0.07, rate=16.0, hell=0.30); bloom, vig = 0.6, 0.45
        elif w == "loew":
            W.bauen("loewen"); U = self.um("loew"); W.nacht_licht(2.3); sonne(None); W.loewen_welt(cam, 0.16 * ramp(t, 281.6, 283.6) * (1 - ramp(t, 286.4, 288.4)), nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0, -5.0), 0.0, 0.8); T.bild(I.tr(self.xw(t), 0.0, 0.0), t, 5.0, "guck", cam, 0.10, strick=True, hell=0.30); bloom, vig = 0.7, 0.45
        else:
            W.bauen("lille"); U = self.um("lille"); W.lille_licht(); sonne(None); W.lille_bild(cam, t, schein=ramp(t, 298.6, 300.2))
            for m in U: R.draw(m)
            bloom, vig = 0.9, 0.5
        return bloom, vig

    # ------------------------------------------------------------------------------------------------ Karte: Strecke, Stationen, Zugsymbol
    def auf_strecke(self, u):
        return (float(np.interp(u, self.s_ll, self.P_ll[:, 0])), float(np.interp(u, self.s_ll, self.P_ll[:, 1])))
    def zug_u(self, t):
        u = self.u_st["lech"]
        for (von, nach, aus, ein, rs, kt) in HOPS:
            if t >= rs[0]: u = self.u_st[von] + (self.u_st[nach] - self.u_st[von]) * ease(ramp(t, rs[0], rs[1]))
        return u
    def symbol(self, o, q, d, t, a, col=AMBER, gr=1.0):
        """Kleines Zugsymbol: Lok (Punkt mit weissem Rand), drei Wagen dahinter, Rauchfahne, die nach hinten oben abzieht. q = Ort, d = Fahrtrichtung im Bild."""
        if a <= 0.004: return
        d = np.asarray(d, float); d = d / max(1e-6, float(np.hypot(*d))); q = np.asarray(q, float)
        for k in range(4):
            ph = (t * 0.9 + k * 0.25) % 1.0; p = q - d * (6.0 + 30.0 * ph) * gr + np.array((0.0, -7.0 - 20.0 * ph)) * gr; o.dot(tuple(p), (3.0 + 7.0 * ph) * gr, (226, 228, 232), a * 0.55 * (1 - ph) * min(1.0, ph * 6))
        for k in (3, 2, 1): o.dot(tuple(q - d * 10.5 * k * gr), 4.2 * gr, tuple(int(c * 0.72) for c in col), a, outline=(20, 24, 32))
        o.dot(tuple(q), 15.0 * gr, col, a * 0.26); o.dot(tuple(q), 6.5 * gr, col, a, outline=(255, 255, 255))
    def karte(self, o, t, hop, st, ka, cam, w, ort):
        """Karte dieses Bilds (je Bild neu als Vektor gezeichnet): st = (lon0, lat0, Breite in Grad), ka = Deckkraft im Loch. Liefert die Gesamtdeckkraft."""
        von, nach, aus, ein, rs, kt = hop; r = WELT[w][0]; c = math.cos(math.radians(self.ll_st[w][1])); bm = st[2] * 111320.0 * c; A = ease(ramp(bm, 1.0 * r, 1.9 * r)); px = None
        if A > 0.004:
            im, px = self.K.bild(st[0], st[1], st[2], self.KF, fluesse=("Rhein", "Rhine", "Main", "Maas")); q = px(*self.ll_st[w]); KG.karte_legen(o, im, A, (q[0], q[1], r / bm * 1920.0, ka))
            u = self.zug_u(t); Q = np.array([px(*p) for p in self.P_ll]); al = A * ka; n = int(np.searchsorted(self.s_ll, u)); zq = px(*self.auf_strecke(u))
            KG.strich(o, Q, 1.0, (120, 132, 150), 2.0, al * 0.55, luecke=5.0)                                                         # die ganze Strecke gestrichelt, das Gefahrene bernsteinfarben
            if n >= 1: G = np.vstack([Q[:n], [zq]]); KG.strich(o, G, 1.0, AMBER, 9.0, al * 0.18); KG.strich(o, G, 1.0, AMBER, 3.6, al)
            weit = ramp(st[2], 0.10, 0.45)
            for (lo, la, s_, col, gr) in ((9.9, 50.9, "GERMANY", GRAU, 28), (4.75, 50.33, "BELGIUM", ROT, 24), (3.2, 49.9, "FRANCE", ROT, 26)):
                p = px(lo, la)
                if -200 < p[0] < 2120 and -100 < p[1] < 1180: W3.name(o, p, s_, col, al * 0.75 * weit, gr)
            p = px(7.42, 50.12); W3.name(o, p, "RHINE", (110, 150, 205), al * 0.9 * weit, 18, "r")
            for (lo, la, s_) in ((11.575, 48.137, "MUNICH"), (9.18, 48.78, "STUTTGART"), (8.68, 50.11, "FRANKFURT"), (4.35, 50.85, "BRUSSELS"), (4.40, 51.22, "ANTWERP"), (2.885, 50.851, "YPRES"), (2.35, 48.86, "PARIS")):
                p = px(lo, la)
                if -60 < p[0] < 1980 and -40 < p[1] < 1120: o.dot(p, 3.5, (150, 158, 172), al * 0.8 * weit); o.text((p[0] + 10, p[1] - 22), s_, "Inter-Medium.otf", 17, (150, 158, 172), al * 0.8 * weit, "l", 2.0)
            for k_, lab in NAMEN.items():
                p = px(*self.ll_st[k_]); ziel = k_ in (von, nach); da = self.u_st[k_] <= u + 1e-4
                if not (ziel or da) or not (-100 < p[0] < 2020 and -60 < p[1] < 1140): continue
                hell = k_ == nach or (k_ == von and u <= self.u_st[von] + 1e-4); a_ = al * (weit if not hell else 1.0); o.dot(p, 6 if hell else 4.5, AMBER if hell else HELL, a_, outline=(255, 255, 255) if hell else None)
                li = k_ in ("lille", "lech", "aachen"); o.text((p[0] + (-16 if li else 16), p[1] + (-40 if k_ in ("koeln", "loew", "lille", "rued") else 14)), lab, "Inter-Bold.otf", 28 if hell else 20, AMBER if hell else HELL, a_ * (1.0 if hell else 0.8), "r" if li else "l", 2.0)
            if nach == "belg":                                                                                                         # die Grenze: Beschriftung, wenn der Zug sie ueberquert
                p = px(5.72, 50.60); a_ = al * auf(t, 259.4, 263.6, 0.5); o.plate((p[0] - 150, p[1] + 26, p[0] + 150, p[1] + 74), a_ * 0.9, border=ROT); o.text((p[0], p[1] + 36), "OCCUPIED BELGIUM", "Inter-Bold.otf", 24, ROT, a_, "m", 2.0, shadow=False)
            if nach == "aachen":                                                                                                       # der Gegenzug kommt von Westen entgegen (Sinnbild)
                ug = self.u_st["aachen"] + 0.040 * (1 - ease(ramp(t, 243.4, 246.6))) + 0.004; g1, g0 = px(*self.auf_strecke(ug)), px(*self.auf_strecke(ug + 0.004)); self.symbol(o, g1, (g1[0] - g0[0], g1[1] - g0[1]), t + 0.4, al * ramp(t, 243.0, 243.8), KHAKI, 0.85)
            v0 = px(*self.auf_strecke(max(0.0, u - 0.004))); d = (zq[0] - v0[0], zq[1] - v0[1])
            if ka >= 0.5: self.symbol(o, zq, d, t, A * ramp(ka, 0.5, 0.9), gr=1.5)
        # der Kartenpunkt bleibt auf dem ECHTEN Zug liegen, bis man ihn erkennt: Ring, der sich zuzieht und vergeht
        a_ = (1 - ramp(ka, 0.5, 0.9)) * ramp(bm, 0.22 * r, 0.9 * r)
        if a_ > 0.004 and ort is not None:
            q = cam.px(ort)
            if q is not None:
                rr = 9.0 + 16.0 * ramp(bm, 0.22 * r, 1.6 * r); lay = o._layer(); dr = ImageDraw.Draw(lay); QS = drei.QS
                dr.ellipse(((q[0] - rr) * QS, (q[1] - rr) * QS, (q[0] + rr) * QS, (q[1] + rr) * QS), outline=(*AMBER, int(255 * a_)), width=int(3 * QS)); o.im.alpha_composite(lay); o.used = True
        return A

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        t = t + self.A0; R, W, T = self.R, self.W, self.T; w = self.welt(t); dx, dz, ort = self.anker(w, t); keys = self.c[w]; cu = unten(herm(keys, t), dx, dz); s = 1.0; hop = None; ein_ = False
        for h in HOPS:
            von, nach, aus, ein = h[:4]
            if von == w and t >= aus[0]: uf = 1.0 - ramp(t, aus[0], aus[1]); hop = h
            if nach == w and t < ein[1]: uf = ramp(t, ein[0], ein[1]); hop = h; ein_ = True
        if hop is not None:
            b0 = hop[5][2] * 111320.0 * math.cos(math.radians(self.ll_st[w][1])); b1 = KG.breite_m(cu[1], cu[4]); s = verlauf(uf, min(0.8, max(0.3, math.log(b0 / (2.4 * WELT[w][0])) / math.log(b0 / b1))))
        if w != "lech": W.bauen(dict(rued="rhein", aachen="aachen", belg="belg", loew="loewen", lille="lille")[w])
        if hop is None or s >= 1.0: cam = Cam(*cu); st = None; ka = 0.0; zu = False
        else:
            r, nord, kipp, _ = WELT[w]; az = cu[2]; b1 = KG.breite_m(cu[1], cu[4])
            while az - nord > 180.0: az -= 360.0
            while az - nord < -180.0: az += 360.0
            fl = KG.Kartenflug(self.ll_st[w], ort, hop[5][:2], hop[5][2], (cu[0], cu[1], az, cu[3], cu[4]), nord=nord, b_karte=(22.0 * r, 4.5 * r), b_kipp=(kipp[0], kipp[1] if ein_ else max(2.2 * b1, 30.0))); cam, st, ka = fl.stand(s)
            zu = ka >= 0.999 and st[2] * 111320.0 * 0.64 > 2.2 * r                                                                       # die Karte deckt alles: die Welt muss nicht gezeichnet werden
        if zu: self.L.licht(0.8, "tag"); R.lights = []; R.begin(cam, fog=0.0); bloom, vig = 0.45, 0.35
        else: bloom, vig = self.zeichne(w, cam, t)
        o = Overlay(cam)
        if st is not None: self.karte(o, t, hop, st, ka, cam, w, ort)
        frei = 1.0 if st is None else 1.0 - ramp(st[2] * 111320.0 * 0.64, 60.0, 400.0)                                                   # Schilder an Weltpunkten nur, wenn die Kamera unten ist
        if w == "lech":
            KG.tafel(o, "21 OCTOBER 1914", "EARLY HOURS · LECHFELD FREIGHT STATION", auf(t, 201.9, 206.0)); KG.tafel(o, "APPLES · CIGARETTES · CANDY", "GIFTS FOR THE JOURNEY", auf(t, 206.5, 209.9))
            wz = self.V.wenzl; KG.schild(o, (wz[0], wz[1], 1.78), "WENZL", auf(t, 206.4, 208.0) * frei, -70, -70, 26, AMBER)
        self.zeitleiste(o, t, auf(t, 210.0, 213.2, 0.4))
        if w == "rued":
            xf = self.xr(t); KG.tafel(o, "THE RHINE", "NEAR RÜDESHEIM · MORNING", auf(t, 215.6, 219.2)); KG.schild(o, W.r_denkmal, "NIEDERWALD MONUMENT", auf(t, 217.7, 220.4) * ramp(s, 0.93, 0.99), 90, -50, 26, TEXT)
            self.noten2(o, cam, t, xf, ramp(t, 220.3, 220.9) * (1 - ramp(t, 223.4, 224.2))); KG.tafel(o, "“DIE WACHT AM RHEIN”", "THE WHOLE TRAIN SINGS", auf(t, 220.9, 223.6, 0.3))
            KG.schild(o, (xf + T.tuer_s() - 0.2, -1.0, 3.05), "WENZL", auf(t, 221.3, 223.2) * frei, -70, -60, 26, AMBER)
            KG.tafel(o, "A MAN FROM THE 1ST COMPANY", "HE WRITES IT ALL DOWN", auf(t, 224.6, 231.6))
            if t >= 232.0: self.blaetter(o, t)
            KG.schild(o, (xf + T.abteil_s() - 0.86 * TR.AB / 2.5, -0.3, 2.62), "?", auf(t, 239.3, 241.5) * frei, 120, -60, 44, TEXT)
        elif w == "aachen":
            KG.tafel(o, "NEAR AACHEN", "JUST BEFORE THE BELGIAN BORDER", auf(t, 243.6, 247.2)); KG.tafel(o, "BRITISH PRISONERS OF WAR", "A FEW METERS AWAY · ON THE NEXT TRACK", auf(t, 247.6, 257.4), farbe=KHAKI)
            KG.schild(o, (self.xa(t) + T.tuer_s() - 0.2, -1.0, 3.05), "WENZL", auf(t, 252.6, 254.6) * frei, 60, -90, 26, AMBER); f2 = ramp(s, 0.9, 0.98) * (1 - ramp(t, 251.0, 251.6))
            KG.schild(o, (self.xa(t) + 60.0, 0.0, 4.0), "WENZL’S TRAIN", auf(t, 248.6, 251.6) * f2, -120, -70, 24, AMBER); KG.schild(o, (self.xg(t) - 60.0, W.YG, 4.0), "PRISONERS’ TRAIN", auf(t, 248.6, 251.6) * f2, 120, 60, 24, KHAKI)
        elif w == "belg":
            KG.tafel(o, "LIGHTS OFF · RIFLES READY", "OCCUPIED BELGIUM · NIGHT", auf(t, 264.0, 267.6)); f2 = frei * ramp(cam.dist, 40.0, 80.0)
            KG.schild(o, W.b_bruecke, "BLOWN BRIDGE", auf(t, 267.4, 270.3) * f2, 60, 70, 24, TEXT); KG.schild(o, W.b_lok, "WRECKED LOCOMOTIVE", auf(t, 268.2, 270.5) * f2, -60, 80, 24, TEXT); KG.schild(o, W.b_graeber, "FRESH GRAVES", auf(t, 269.2, 270.8) * f2, -70, -60, 24, TEXT)
        elif w == "loew":
            KG.tafel(o, "LOUVAIN", "AROUND MIDNIGHT", auf(t, 272.6, 277.2)); KG.schild(o, (W.w_bib[0], W.w_bib[1], 14.0), "UNIVERSITY LIBRARY", auf(t, 277.8, 280.4) * ramp(s, 0.9, 0.98), 90, -70, 26, TEXT)
            KG.tafel(o, "BURNED · AUGUST 1914", "LOUVAIN UNIVERSITY LIBRARY", auf(t, 280.0, 285.2), farbe=ROT); KG.tafel(o, "ROPES IN THEIR PACKS", "PAST THE BURNED WINDOWS", auf(t, 285.7, 288.6), farbe=ROT)
        elif w == "lille":
            KG.tafel(o, "LILLE", "NORTHERN FRANCE", auf(t, 290.9, 293.4)); KG.tafel(o, "THE FIRST NIGHT", "COURTYARD OF THE STOCK EXCHANGE · FREEZING COBBLESTONES", auf(t, 293.6, 299.0))
            KG.schild(o, W.i_wenzl, "WENZL", auf(t, 297.2, 299.2) * frei, 80, -80, 26, AMBER); KG.schild(o, (0.0, 1500.0, 70.0), "NORTH", auf(t, 301.7, 304.3), 0, -150, 26, TEXT, dot=False)
        fade = 1 - ramp(t, self.A0 + self.DUR - 0.3, self.A0 + self.DUR)                        # Anfang OHNE Aufblende: e_lechfeld endet hell auf demselben Bild
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=fade)

    def zeitleiste(self, o, t, za):
        """64 Tage bis Heiligabend als Band am oberen Bildrand (1 AUG–24 DEC, Stand 21 OCT) – der Flug hinaus auf die Karte bleibt darunter sichtbar."""
        if za <= 0.004: return
        o.plate((300, 56, 1620, 266), 0.90 * za); x0, x1, y = 820.0, 1540.0, 170.0; u = ease(ramp(t, 210.1, 211.5)); d0 = datetime.date(1914, 8, 1); n = (datetime.date(1914, 10, 21) - d0).days
        tage = int(round(145 - n * u)); xm = x0 + (x1 - x0) * (n / 145.0) * u; o.line([(x0, y), (x1, y)], (70, 84, 110), 5.0, za); o.line([(xm, y), (x1, y)], AMBER, 5.0, za)
        for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
            xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 10), (xx, y + 10)], HELL, 2.0, za); o.text((xx + 7, y + 18), nm, "Inter-Medium.otf", 18, HELL, za, "l", 2.0)
        o.dot((x1, y), 8, AMBER, za, outline=(255, 255, 255)); o.text((x1, y - 62), "CHRISTMAS EVE · 24 DEC", "Inter-Bold.otf", 20, AMBER, za, "r", 2.0)
        o.dot((xm, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((xm, y + 50), "21 OCTOBER", "Inter-Bold.otf", 20, AMBER, za * ramp(t, 211.3, 211.7), "m", 2.0)
        o.text((480, 84), f"{tage}", "Inter-Bold.otf", 104, AMBER, za, "m", 2.0); o.text((480, 208), "DAYS TO CHRISTMAS EVE", "Inter-Bold.otf", 24, TEXT, za, "m", 4.0)

    def noten2(self, o, cam, t, xf, a):
        """Noten steigen aus den Wagentueren (der ganze Zug singt): stetig steigend, weich ein und aus."""
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS
        for j in range(TR.NGW + 2):
            sx = self.T.tuer_s(j) if j < TR.NGW else TR.S0 + (j - TR.NGW) * TR.TP + 4.6
            for k in range(3):
                ph = (t * 0.40 + 0.37 * j + 0.33 * k) % 1.0; q = cam.px((xf + sx - 0.8 + 0.8 * k + 0.4 * math.sin(j * 1.3 + ph * 4.0), -1.9, 3.1 + 3.6 * ph))
                if q is None or not (-50 < q[0] < 1970): continue
                s = float(np.clip(18.0 / q[2], 0.30, 1.6)); al = int(235 * a * min(1.0, ph * 5) * (1 - ph) ** 0.8); x, y = q[0], q[1]; c = (*TEXT, al)
                d.ellipse(((x - 8 * s) * QS, (y - 6 * s) * QS, (x + 8 * s) * QS, (y + 6 * s) * QS), fill=c); d.line([((x + 7 * s) * QS, y * QS), ((x + 7 * s) * QS, (y - 30 * s) * QS)], fill=c, width=max(1, int(2.6 * s * QS)))
                d.line([((x + 7 * s) * QS, (y - 30 * s) * QS), ((x + 19 * s) * QS, (y - 21 * s) * QS)], fill=c, width=max(1, int(3.4 * s * QS)))
        o.im.alpha_composite(lay); o.used = True

if __name__ == "__main__":
    drei.run(Szene())
