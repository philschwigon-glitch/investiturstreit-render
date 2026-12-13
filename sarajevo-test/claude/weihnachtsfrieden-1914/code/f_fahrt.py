"""Block F · die Fahrt an die Front (3:21,6–5:04,2). Fassung nach der Rueckmeldung „Kamerafuehrung – dem Zuschauer wird schlecht“: RUHIGE Kamera.
Regeln dieser Datei: (a) die Kamera steht oder gleitet sehr langsam, solange etwas gezeigt wird; (b) je Einstellung hoechstens EINE Bewegung, geradlinig entlang der
Blickachse, lang ausrollend (roll()); kein Schwenken, kein Kippen, keine Boegen; (c) Kartenfluege senkrecht mit Norden oben (gemein.Kartenflug mit el 89, az = Nord):
hinein bis in die Draufsicht auf den Ort, dort stehen; (d) zwischen der Draufsicht und den stehenden Naheinstellungen desselben Orts liegt eine weiche Ueberblendung
(0,6 s, vom Auftraggeber erlaubt, wo ein ruhiger Flug in der Zeit nicht moeglich ist); Ortswechsel nur ueber die Karte (Zugsymbol faehrt die Strecke).
  201,6–205,7 Verladung bei Nacht, Lager Lechfeld: gerade Fahrt aus der Uebergabe-Einstellung hinab zur Rampe · 205,7–209,5 Naheinstellung: das Maedchen reicht Wenzl den
              Apfel (208,0), eine Frau dem Kameraden Zigaretten (209,0)
  209,5–218,5 Draufsicht, senkrecht hinaus · 64 Tage bis Heiligabend als Band · Lechfeld -> Ruedesheim · senkrecht hinein ueber Strom, Ufer und Zug
  218,7–240,4 Rhein: stehende tiefe Kamera vom Strom (Denkmal, Schlepper) · 221,1 Wenzls Wagentuer, die Maenner singen · 224,3 das aufgeschnittene Abteil: der Mann aus der
              1. Kompanie schreibt (UNBENANNT); ab 232,4 langsam gerade zurueck bis zum ganzen Wagen
  240,4–251,4 hinaus · auf der Karte kommt der Gegenzug entgegen · hinein vor Aachen: beide Zuege von oben · 251,4–257,0 stehend in der Gasse zwischen den Zuegen (Luke)
  257,0–265,0 hinaus · ueber die Grenze · hinein nach Belgien bei Nacht · 265,0 Gewehre in den Tueren · 267,4 Draufsicht: gesprengte Bruecke, Lokwrack, frische Graeber
  270,4–279,0 hinaus · hinein nach Loewen: die ausgebrannte Bibliothek von oben · 279,0 frontal hinter dem Zug, langsam heran · 285,4 der Mann mit dem Strick in der Wagentuer
  288,2–299,8 hinaus · hinein nach Lille: senkrecht in den Arkadenhof der Boerse zu den Schlafenden · 299,8 stehender Blick ueber die Daecher nach Norden (Wetterleuchten)
Der Zug ist ueberall derselbe (transport.py) und faehrt langsam (Rhein 3,5 m/s, Belgien 5, Loewen 2,5; vor Aachen Schritt). Orte aus reise.py, Umgebung aus umland.py.
Flugverlauf verlauf(): Kartenteil und Landschaftsteil getrennt gewichtet (sonst durchfliegt man die Landschaft in unter einer Sekunde).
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
HOPS = (("lech", "rued", (209.5, 213.5), (213.5, 218.5), (212.2, 215.0), (9.3, 49.2, 6.5)), ("rued", "aachen", (240.4, 244.6), (244.7, 249.3), (242.7, 245.6), (7.0, 50.45, 4.2)),
        ("aachen", "belg", (257.0, 261.0), (261.0, 265.0), (259.6, 262.6), (5.65, 50.75, 2.6)), ("belg", "loew", (270.4, 274.4), (274.4, 278.8), (272.2, 275.2), (4.95, 50.80, 2.0)),
        ("loew", "lille", (288.2, 292.3), (292.3, 296.4), (290.4, 293.2), (3.9, 50.75, 3.6)))
#  Welt: Oeffnungsradius der Karte (m), Nordazimut (Norden im Bild oben), Nebel
WELT = dict(lech=(1500.0, -18.8, 0.0006), rued=(900.0, 0.0, 0.0006), aachen=(800.0, 0.0, 0.0011), belg=(420.0, 0.0, 0.0026), loew=(420.0, 0.0, 0.0030), lille=(420.0, 0.0, 0.0016))
#  Einstellungen je Ort: (Name, Beginn der weichen Ueberblendung, Dauer). „ein“/„aus“ = senkrechter Kartenflug (Norden oben, kein Kippen, kein Drehen) samt Draufsicht.
SH = dict(lech=(("an", -1e9, 0.0), ("nah", 205.7, 0.6), ("aus", 209.5, 0.6)), rued=(("ein", -1e9, 0.0), ("strom", 218.7, 0.6), ("tuer", 221.1, 0.6), ("abteil", 224.3, 0.6), ("aus", 240.4, 0.6)),
          aachen=(("ein", -1e9, 0.0), ("gasse", 251.4, 0.6), ("aus", 257.0, 0.6)), belg=(("ein", -1e9, 0.0), ("nah", 265.0, 0.6), ("aus", 267.4, 0.6)),
          loew=(("ein", -1e9, 0.0), ("bib", 279.0, 0.6), ("tuer", 285.4, 0.6), ("aus", 288.2, 0.6)), lille=(("ein", -1e9, 0.0), ("nord", 299.8, 0.6)))

def roll(u):
    """0..1 -> 0..1: weich anfahren, sehr lang ausrollen (groesste Geschwindigkeit nach einem Drittel der Zeit)."""
    u = min(1.0, max(0.0, u)); return 1.0 - (1.0 - u) ** 3 * (1.0 + 3.0 * u)
def richtung(az, el):
    a, e = math.radians(az), math.radians(el); return np.array((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)))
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
        self.e0 = np.array(e, float); self.hop = {}
        for h in HOPS: self.hop[(h[0], "aus")] = h; self.hop[(h[1], "ein")] = h
        ts = self.T.tuer_s(); self.td = {("lech", "aus"): (xt + 8.0, 505.0, 0.0, 150.0), ("rued", "ein"): (self.xr(218.5) + 48.0, -22.0, 0.0, 150.0), ("rued", "aus"): (self.xr(241.0) + 48.0, -22.0, 0.0, 150.0),
                   ("aachen", "ein"): (self.xa(250.0) + ts + 5.0, -2.8, 0.0, 100.0), ("aachen", "aus"): (self.xa(257.5) + ts + 5.0, -2.8, 0.0, 100.0), ("belg", "ein"): (22.0, -6.0, 0.0, 80.0), ("belg", "aus"): (-28.0, -8.0, 0.0, 95.0),
                   ("loew", "ein"): (0.0, 12.0, 0.0, 75.0), ("loew", "aus"): (0.0, 12.0, 0.0, 75.0), ("lille", "ein"): (3.5, -3.5, 0.0, 17.0)}
        # Strecke in Laenge/Breite (geglaettet) und die Stationen als Anteil der Bogenlaenge
        P = KG.glatt(np.array(W3.WEG), 5); s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]) * 0.64, np.diff(P[:, 1])))]); self.P_ll = P; self.s_ll = s / s[-1]; self.u_st = {}; self.ll_st = {}
        for k, p in ORTE.items(): i = int(np.argmin(np.hypot((P[:, 0] - p[0]) * 0.64, P[:, 1] - p[1]))); self.u_st[k] = float(self.s_ll[i]); self.ll_st[k] = (float(P[i, 0]), float(P[i, 1]))
        self.KF = {K.D: (GRAU, 0.85), K.B: (ROT, 0.30), K.F: (ROT, 0.30)}

    # ------------------------------------------------------------------------------------------------ Zuglauf (x der Lokspitze) und Orte
    @staticmethod
    def xr(t): return 150.0 - 3.5 * (t - 228.0)
    def xa(self, t): return -self.T.tuer_s() - 1.1 * (t - 254.0)                    # vor Aachen im Schritttempo; Wenzls Wagentuer bei x = 0 um 254 s
    def xg(self, t): return 50.8 + 0.8 * (t - 253.5)                                # Gefangenenzug nach Osten: eine Luke steht Wenzls Tuer bei 253,5 s gegenueber, die naechste bei 256,4 s
    @staticmethod
    def xb(t): return -28.0 - 5.0 * (t - 268.2)
    def xw(self, t): return 12.0 - self.T.tuer_s() - 2.5 * (t - 287.0)             # Loewen: Wenzls Wagentuer faehrt bei 285–289 s an den Fensterhoehlen vorbei
    def welt(self, t):
        for (von, nach, aus, ein, rs, kt) in HOPS:
            if t < aus[1]: return von
        return "lille"
    def pose(self, w, nm, t):
        """Stehende bzw. sehr langsam gleitende Einstellung -> (Auge x, y, z, az, el, Abstand, Bildwinkel). Je Einstellung hoechstens EINE Bewegung, geradlinig entlang der
        Blickachse (Blickrichtung fest); neben dem fahrenden Zug steht die Kamera relativ zum Zug."""
        dx, dz, _ = self.anker(w, t); T = self.T
        def achse(e0, az, el, weg, d0, fov): e = np.asarray(e0, float) + richtung(az, el) * weg; return (e[0], e[1], e[2], az, el, d0 - weg, fov)
        if w == "lech":
            if nm == "an":
                wz = self.V.wenzl; u = roll(ramp(t, 202.0, 205.6)); e1 = np.array((wz[0], wz[1], 1.2)) - richtung(262.0, 42.0) * 17.0; e = self.e0 + (e1 - self.e0) * u
                return (e[0], e[1], e[2], 262.0, 42.0, math.exp(math.log(250.0) + (math.log(17.0) - math.log(250.0)) * u), 38.0)
            return achse((self.V.xt + 10.5, 495.35, 1.75), 285.0, 5.0, 0.5 * ease(ramp(t, 206.0, 209.8)), 6.0, 36.0)
        if w == "rued":
            if nm == "strom": return (dx + 40.0, -50.0, 0.6, -25.0, 0.5, 60.0, 46.0)
            if nm == "tuer": return (dx + 55.0, -7.0, 2.7, -27.0, 3.0, 6.3, 40.0)
            return achse((dx + 33.8, -3.85, 2.58), -15.0, 6.5, -0.4 + 0.4 * ease(ramp(t, 224.8, 231.5)) - 8.2 * roll(ramp(t, 232.4, 239.2)), 4.3, 36.0)
        if w == "aachen": return (dx - 5.6, -2.85, 2.65, 96.0, 1.5, 6.5, 52.0)
        if w == "belg": return (dx - 1.5, -16.6, dz + 3.5, 12.0, 5.0, 17.0, 38.0)
        if w == "loew":
            if nm == "bib": return achse((0.0, -36.7, 11.85), 0.0, 6.0, 18.0 * roll(ramp(t, 279.6, 285.8)), 56.0, 38.0)
            return (self.xw(t) + T.tuer_s() - 1.5, -8.4, 3.0, 6.0, 3.0, 7.2, 38.0)
        return (0.0, -108.7, 37.9, 0.0, 7.0, 180.0, 38.0)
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
        R, W, T = self.R, self.W, self.T; nb = WELT[w][2] * min(1.0, 300.0 / max(cam.dist, 1.0)); bloom, vig = 0.45, 0.35
        def sonne(an):
            if self._sonne != an:
                if an == "r": W.rhein_schatten()
                elif an == "v": self.L.schatten(False, center=(self.V.xt, 500.0, 0.0), radius=220.0)
                else: R.sonne(())
                self._sonne = an
        if w == "lech":
            Lw, V = self.L, self.V; tw = t - 204.6 + 9.0 * 40; nah = ramp(t, 202.2, 205.2)                                              # Apfel wechselt die Hand bei 208,0 s, die Zigaretten bei 209,0 s
            Lw.licht(0.80, "tag"); V.lichter(nah); sonne("v"); Lw.bild(cam, 300.0 + tw, nacht=0.80, fog=WELT[w][2] * min(1.0, 400.0 / max(cam.dist, 1.0)) * (1.0 - 0.67 * nah), tk=60.0 + (t - 165.0)); V.bild(tw, True); bloom, vig = 0.8, 0.45
        elif w == "rued":
            W.bauen("rhein"); U = self.um("rued"); W.rhein_licht(); sonne("r"); xf = self.xr(t); R.lights = [((xf + T.abteil_s(), -0.5, 3.0), 3.6, (1.05, 0.92, 0.70))]
            W.rhein_welt(cam, t, T.m_dampf, nb)
            for m in U[:-1]: R.draw(m)
            U[-1].bild(cam, t); W.schwellen(cam, (0.0,)); T.bild(I.tr(xf, 0.0, 0.0), t, 3.5, "sing", cam, 0.5, schau=True)
        elif w == "aachen":
            W.bauen("aachen"); U = self.um("aachen"); W.aachen_licht(); sonne(None); W.aachen_welt(cam, t, self.xg(t), fog=nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0, W.YG)); T.bild(I.tr(self.xa(t), 0.0, 0.0), t, 1.1, "guck", cam, 0.5)
        elif w == "belg":
            W.bauen("belg"); U = self.um("belg"); W.nacht_licht(2.2); sonne(None); W.belg_welt(cam, nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0,), W.DAMM + 0.03, 0.8); T.bild(I.tr(self.xb(t), 0.0, W.DAMM), t, 5.0, "gewehr", cam, 0.07, rate=10.0, hell=0.30); bloom, vig = 0.6, 0.45
        elif w == "loew":
            W.bauen("loewen"); U = self.um("loew"); W.nacht_licht(2.3); sonne(None); W.loewen_welt(cam, 0.08 * ramp(t, 281.6, 283.6) * (1 - ramp(t, 286.4, 288.4)), nb)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0, -5.0), 0.0, 0.8); T.bild(I.tr(self.xw(t), 0.0, 0.0), t, 2.5, "guck", cam, 0.10, strick=True, hell=0.30); bloom, vig = 0.7, 0.45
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
    @staticmethod
    def gestrichelt(o, P, col, breite, alpha, luecke):
        """Wie gemein.strich(..., luecke=) – dieselben Striche an denselben Stellen –, aber nur die Striche im Bild und alle auf EINER Ebene. (gemein.strich legt je Strich
        eine bildgrosse Ebene an; tief im Kartenzoom ist die Strecke ueber eine Million Bildpunkte lang = zehntausende Ebenen je Bild: das war die Renderzeit.)"""
        if alpha <= 0.004: return
        P = np.asarray(P, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); e = s[-1]
        u0 = np.arange(0.0, e, luecke * 2.4); u1 = np.minimum(e, u0 + luecke * 1.4); x0, y0, x1, y1 = (np.interp(u, s, P[:, k]) for u in (u0, u1) for k in (0, 1))
        k = (np.maximum(x0, x1) > -20) & (np.minimum(x0, x1) < drei.W + 20) & (np.maximum(y0, y1) > -20) & (np.minimum(y0, y1) < drei.H + 20)
        if not k.any(): return
        QS = drei.QS; lay = o._layer(); d = ImageDraw.Draw(lay); f = (*col, int(255 * alpha)); wd = max(1, int(round(breite * QS)))
        for a0, b0, a1, b1 in zip(x0[k], y0[k], x1[k], y1[k]): d.line([(float(a0) * QS, float(b0) * QS), (float(a1) * QS, float(b1) * QS)], fill=f, width=wd)
        o.im.alpha_composite(lay); o.used = True
    def karte(self, o, t, hop, st, ka, cam, w, ort):
        """Karte dieses Bilds (je Bild neu als Vektor gezeichnet): st = (lon0, lat0, Breite in Grad), ka = Deckkraft im Loch. Liefert die Gesamtdeckkraft."""
        von, nach, aus, ein, rs, kt = hop; r = WELT[w][0]; c = math.cos(math.radians(self.ll_st[w][1])); bm = st[2] * 111320.0 * c; A = ease(ramp(bm, 1.0 * r, 1.9 * r)); px = None
        if A > 0.004:
            im, px = self.K.bild(st[0], st[1], st[2], self.KF, fluesse=("Rhein", "Rhine", "Main", "Maas")); q = px(*self.ll_st[w]); KG.karte_legen(o, im, A, (q[0], q[1], r / bm * 1920.0, ka))
            u = self.zug_u(t); Q = np.array([px(*p) for p in self.P_ll]); al = A * ka; n = int(np.searchsorted(self.s_ll, u)); zq = px(*self.auf_strecke(u))
            self.gestrichelt(o, Q, (120, 132, 150), 2.0, al * 0.55, 5.0)                                                         # die ganze Strecke gestrichelt, das Gefahrene bernsteinfarben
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
        t = t + self.A0; w = self.welt(t); L = SH[w]; i = max(k for k, e in enumerate(L) if t >= e[1]); im = None
        if i > 0 and t < L[i][1] + L[i][2]: b = (t - L[i][1]) / L[i][2]; b = b * b * (3.0 - 2.0 * b); im = np.asarray(self.bild(w, L[i - 1][0], t), np.float32) * (1.0 - b)   # weiche Ueberblendung zweier ruhiger Einstellungen
        neu = self.bild(w, L[i][0], t)
        return neu if im is None else np.clip(im + np.asarray(neu, np.float32) * b + 0.5, 0, 255).astype(np.uint8)

    def bild(self, w, nm, t):
        R, W, T = self.R, self.W, self.T; dx, dz, ort = self.anker(w, t); s = 1.0; hop = None; st = None; ka = 0.0
        if w != "lech": W.bauen(dict(rued="rhein", aachen="aachen", belg="belg", loew="loewen", lille="lille")[w])
        if nm in ("ein", "aus"):
            hop = self.hop[(w, nm)]; c = self.td[(w, nm)]; r, nord, _ = WELT[w]; o3 = (c[0], c[1], c[2]); d = c[3]
            if nm == "ein": uf = ramp(t, hop[3][0], hop[3][1]); d = d * (1.0 - 0.07 * ease(ramp(t, hop[3][1], hop[3][1] + 3.5)))                # nach der Landung: sehr langsam weiter hinab
            else: uf = 1.0 - ramp(t, hop[2][0], hop[2][1])
            b0 = hop[5][2] * 111320.0 * math.cos(math.radians(self.ll_st[w][1])); b1 = KG.breite_m(c[3], 38.0); s = verlauf(uf, min(0.8, max(0.3, math.log(b0 / (2.4 * r)) / math.log(b0 / b1))))
            if s >= 1.0: cam = Cam(o3, d, nord, 89.0, 38.0)
            else: cam, st, ka = KG.Kartenflug(self.ll_st[w], o3, hop[5][:2], hop[5][2], (o3, c[3], nord, 89.0, 38.0), nord=nord, b_karte=(22.0 * r, 4.5 * r), b_kipp=(3.0 * b1, 1.5 * b1)).stand(s)
        else: cam = Cam(*unten(self.pose(w, nm, t)))
        zu = st is not None and ka >= 0.999 and st[2] * 111320.0 * 0.64 > 2.2 * WELT[w][0]                                                  # die Karte deckt alles: die Welt muss nicht gezeichnet werden
        if zu: self.L.licht(0.8, "tag"); R.lights = []; R.begin(cam, fog=0.0); bloom, vig = 0.45, 0.35
        else: bloom, vig = self.zeichne(w, cam, t)
        o = Overlay(cam)
        if st is not None: self.karte(o, t, hop, st, ka, cam, w, ort)
        frei = 1.0 if st is None else 1.0 - ramp(st[2] * 111320.0 * 0.64, 60.0, 400.0)                                                   # Schilder an Weltpunkten nur, wenn die Kamera unten ist
        if w == "lech":
            KG.tafel(o, "21 OCTOBER 1914", "EARLY HOURS · LECHFELD FREIGHT STATION", auf(t, 201.9, 206.0)); KG.tafel(o, "APPLES · CIGARETTES · CANDY", "GIFTS FOR THE JOURNEY", auf(t, 206.5, 209.9))
            wz = self.V.wenzl; KG.schild(o, (wz[0], wz[1], 1.78), "WENZL", auf(t, 206.4, 208.0) * (nm == "nah"), -70, -70, 26, AMBER)
        self.zeitleiste(o, t, auf(t, 210.0, 213.2, 0.4))
        if w == "rued":
            xf = self.xr(t); KG.tafel(o, "THE RHINE", "NEAR RÜDESHEIM · MORNING", auf(t, 215.6, 219.2)); KG.schild(o, W.r_denkmal, "NIEDERWALD MONUMENT", auf(t, 218.9, 220.8) * (nm == "strom"), 90, -50, 26, TEXT)
            self.noten2(o, cam, t, xf, ramp(t, 219.6, 220.4) * (1 - ramp(t, 223.4, 224.2)) * (nm in ("strom", "tuer"))); KG.tafel(o, "“DIE WACHT AM RHEIN”", "THE WHOLE TRAIN SINGS", auf(t, 220.9, 223.6, 0.3))
            KG.schild(o, (xf + T.tuer_s() - 0.2, -1.0, 3.05), "WENZL", auf(t, 221.5, 223.4) * (nm == "tuer"), -70, -60, 26, AMBER)
            KG.tafel(o, "A MAN FROM THE 1ST COMPANY", "HE WRITES IT ALL DOWN", auf(t, 224.6, 231.6))
            if t >= 232.0: self.blaetter(o, t)
            KG.schild(o, (xf + T.abteil_s() - 0.86 * TR.AB / 2.5, -0.3, 2.62), "?", auf(t, 239.3, 241.5) * (nm == "abteil"), 120, -60, 44, TEXT)
        elif w == "aachen":
            KG.tafel(o, "NEAR AACHEN", "JUST BEFORE THE BELGIAN BORDER", auf(t, 243.6, 247.2)); KG.tafel(o, "BRITISH PRISONERS OF WAR", "A FEW METERS AWAY · ON THE NEXT TRACK", auf(t, 247.6, 257.4), farbe=KHAKI)
            KG.schild(o, (self.xa(t) + T.tuer_s() - 0.2, -1.0, 3.05), "WENZL", auf(t, 252.6, 254.6) * (nm == "gasse"), 60, -90, 26, AMBER); f2 = ramp(s, 0.9, 0.98) * (1 - ramp(t, 250.8, 251.4)) * (nm == "ein")
            KG.schild(o, (self.xa(t) + T.tuer_s() + 22.0, 0.0, 4.0), "WENZL’S TRAIN", auf(t, 248.6, 251.6) * f2, -120, -70, 24, AMBER); KG.schild(o, (self.xa(t) + T.tuer_s() - 14.0, W.YG, 4.0), "PRISONERS’ TRAIN", auf(t, 248.6, 251.6) * f2, 120, 60, 24, KHAKI)
        elif w == "belg":
            KG.tafel(o, "LIGHTS OFF · RIFLES READY", "OCCUPIED BELGIUM · NIGHT", auf(t, 264.0, 267.6)); f2 = frei * (nm == "aus")
            KG.schild(o, W.b_bruecke, "BLOWN BRIDGE", auf(t, 268.0, 270.4) * f2, 60, 70, 24, TEXT); KG.schild(o, W.b_lok, "WRECKED LOCOMOTIVE", auf(t, 268.6, 270.6) * f2, -60, 80, 24, TEXT); KG.schild(o, W.b_graeber, "FRESH GRAVES", auf(t, 269.2, 270.8) * f2, -70, -60, 24, TEXT)
        elif w == "loew":
            KG.tafel(o, "LOUVAIN", "AROUND MIDNIGHT", auf(t, 272.6, 277.2)); KG.schild(o, (W.w_bib[0], W.w_bib[1], 14.0), "UNIVERSITY LIBRARY", auf(t, 278.2, 280.8) * ramp(s, 0.9, 0.98) * (nm in ("ein", "bib")), 90, -70, 26, TEXT)
            KG.tafel(o, "BURNED · AUGUST 1914", "LOUVAIN UNIVERSITY LIBRARY", auf(t, 280.0, 285.2), farbe=ROT); KG.tafel(o, "ROPES IN THEIR PACKS", "PAST THE BURNED WINDOWS", auf(t, 285.7, 288.6), farbe=ROT)
        elif w == "lille":
            KG.tafel(o, "LILLE", "NORTHERN FRANCE", auf(t, 290.9, 293.4)); KG.tafel(o, "THE FIRST NIGHT", "COURTYARD OF THE STOCK EXCHANGE · FREEZING COBBLESTONES", auf(t, 293.6, 299.0))
            KG.schild(o, W.i_wenzl, "WENZL", auf(t, 297.2, 299.2) * frei * (nm == "ein"), 80, -80, 26, AMBER); KG.schild(o, (0.0, 1500.0, 70.0), "NORTH", auf(t, 301.7, 304.3) * (nm == "nord"), 0, -150, 26, TEXT, dot=False)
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
