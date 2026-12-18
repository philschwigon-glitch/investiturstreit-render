"""Block F · die Fahrt an die Front (Video 3:23,2–5:05,8; neue Sprecherdatei v2). Runde 3 nach dem Vergleich aller Fassungen: wieder die BEWEGTE Kamera
(durchgehende Fahrten durch Augpunkt-Schluessel, herm()), aber gemaechlich – mit den Einzelheiten, der Entflimmerung und dem Schreiber der ruhigen Fassung.
Regeln: (a) Lechfeld und Rhein: je EINE durchgehende Kamera, Ortswechsel dazwischen als Kartenflug (gemein.Kartenflug). (b) Alle weiteren Ortswechsel OHNE tiefen Zoom:
die Karte ruht leicht hineingezoomt (Ortsname, Strecke und das fahrende Zugsymbol gross im Bild, kartenblick()), dann wird der Ort weich eingeblendet (1,0 s) und am
Ende ebenso weich zur Karte zurueckgeblendet. (c) Innerhalb eines Orts Fahrt/Schwenk statt Schnitt; einzige weiche Blenden im Ort: Belgien (von aussen -> Blick aus
Wenzls Tuer) und Lille (Strasse -> Hof). (d) Bildaenderung (160x90 grau, 30 B/s) im Sekundenmittel <= 9, Einzelbild <= 12 (gemessen, siehe Bericht).
Zeiten im Video (neue Sprecherzeit; die Szene rechnet intern in den alten Zeiten = neu - 1,6 s ab 214,2 s, Abbildung ZEIT/alt()):
  203,2–211,0 Verladung bei Nacht, Lager Lechfeld: Fahrt hinab zur Rampe, die Maenner steigen stetig ein; das Maedchen reicht Wenzl den Apfel
  211,0–220,6 hinaus auf die Karte · 64 Tage bis Heiligabend als Band · Zugsymbol Lechfeld -> Ruedesheim · hinein an den Rhein
  220,6–242,1 Rhein: vom Strom an Wenzls Wagentuer (223,3–225,4 Halt, sie singen) · zuegig am Zug entlang zum aufgeschnittenen Abteil (225,4–229,1) · der Mann aus
              der 1. Kompanie schreibt (UNBENANNT; Halt bis 233,6) · langsam zurueck bis zum ganzen Wagen
  242,1–248,0 hinaus · Karte: Gegenzug kommt entgegen · 248,0–249,0 Blende nach Aachen · 249,0–258,8 EINE Fahrt: beide Zuege von oben, hinab in die Gasse
              zwischen den Zuegen, an Wenzls Tuer und der Luke der Gefangenen entlang
  258,8–265,2 Karte ueber die Grenze · 265,2–271,8 Belgien bei Nacht, fast farblos: dunkle Wagen, Gewehre in den Tueren, nur Zigarettenglut (glut());
              ab 267,9 Blick aus Wenzls Wagentuer auf das vorbeiziehende Land: gesprengte Bruecke, Lokwrack, frische Graeber
  271,8–279,2 Karte · 279,2–289,8 Loewen, EINE Fahrt: die ausgebrannte Bibliothek ueber dem Zug, dann ruhig hinueber und hinab an Wenzls Wagentuer (Mann mit Strick
              vor den Fensterhoehlen)
  289,8–291,9 Karte · 291,9–294,5 Lille, Rue Faidherbe: die Kolonne kommt vom Bahnhof durch die ausgebrannte Strasse (ankunft.py) · 294,5–305,8 Hof der Alten
              Boerse: von oben ueber die Schlafenden hinab zu Wenzl, der wach sitzt (299,0 ueber seine Schulter) · 300,4–303,6 langsam hinauf ueber den Nordfluegel:
              am Horizont unter der Wolkendecke kleines, weiches, unregelmaessiges Flackern (reise.Reise.flackern) · 305,5–305,8 Abblende
Der Zug ist ueberall derselbe (transport.py) und faehrt langsam (Rhein 3,5 m/s, Belgien 3,5, Loewen 2,5; vor Aachen Schritt). Orte aus reise.py, Umgebung aus umland.py.
QUELLEN Lille (nur Wikipedia, Dez. 2026; mehr in ankunft.py): en/de.wikipedia „Lille“ (Beschuss und Kapitulation 13.10.1914, Zerstoerung um den Bahnhof und im Zentrum),
„Gare de Lille-Flandres“ (alte Pariser Nordbahnhof-Front mit zusaetzlichem Geschoss und Uhr), „Vieille Bourse“ (1652/53, Julien Destree, 24 Haeuser um einen Hof mit
Galerien, Campanile), „Louis Marie Cordonnier“ (Handelskammer 1910–1921 -> der Belfried war 1914 nicht fertig), „Opera de Lille“ (1914 „not quite completed“),
„Column of the Goddess“ steht auf der Grand'Place (1842) – NICHT im Hof.
ANNAHMEN: Wagenfolge (transport.py); Streckenpunkte zwischen den belegten Stationen (w03_fahrt.WEG, geglaettet); der Ort „Belgien bei Nacht“ liegt zwischen Luettich und
Loewen; die Szenen an den Wagentueren (Singen, Gewehre, Zigaretten, Blick zu den Gefangenen), wer am Lechfeld Gaben reichte; Moewen/Nachen/Winkende am Rhein; in Lille
der Weg vom Bahnhof durch die Rue Faidherbe, Einzelheiten der Bahnhofsfront und der Ruinen, Bauhoehe und Geruest des Belfrieds, das Standbild in der Hofmitte, Zahl und
Lage der Schlafenden, dass Wenzl wach sitzt und nach Norden sieht (belegt sind nur die Nacht auf dem Pflaster des Boersenhofs und der Geschuetzdonner von Norden);
das Flackern ist lautlos gezeichnet (Wetterleuchten der fernen Front). Der Gegenzug als zweites Symbol auf der Karte und der roetliche Schein in den Fensterhoehlen von
Loewen (Erinnerung an den Brand im August) sind Sinnbilder.
Anschluss: e_lechfeld endet hell auf k_v[0] mit demselben Licht (203,2 s; deshalb hier KEINE Aufblende), g_befehl beginnt bei 305,8 s aus dem Schwarz (Abblende bleibt).
RUNDE 12 (Rueckmeldung Teil 1, 3:25–5:04): kein Zoom-Out aus dem Lechfeld und kein Kartenflug in den/aus dem Rhein mehr – die Karte wird weich ueber die Verladung
geblendet (209,4), der Zug faehrt auf der Karte ab dem Lechfeld, waehrend „64 days“ steht, und ist bei der Blende (214,4) schon am Rhein; Ausfahrt ebenso ueber die
eingeblendete Karte (242,0). Keine kleine Lagekarte mehr bei 3:25/3:45/4:13 (nur noch in Lille). Rhein in echtem Morgenlicht (morgen(): Sonne 7 Grad, orange,
kuehler Himmel, Pfirsich-Dunst). Schwellen 300 m lang, laufen weich in den Schotter aus (4:09). Mehr Einzelheiten aus strecke.py (Weinlese, Landsturm-Bahnschutz,
Waerterhaus/Schranke, Kartoffelernte mit Feuern, Biwak mit Lagerfeuern, Fluechtlinge, Feldgraeber – ANNAHMEN dort im Kopf). Lille-Flackern dezenter (reise.lille_bild)."""
import math, datetime
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, reise, innen as I, lechfeld as LF, verladen as VL, umland as UM, transport as TR, ankunft as AK, w03_fahrt as W3
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT
from w03_fahrt import auf, ROT, KHAKI, GRAU, HELL

K = KG.Karte1914
NAMEN = dict(lech="LECHFELD", rued="RÜDESHEIM", koeln="COLOGNE", aachen="AACHEN", luett="LIÈGE", loew="LOUVAIN", lille="LILLE")
ORTE = dict(W3.ST, belg=(5.20, 50.745))
#            von      nach      hinaus            hinein            Zug faehrt        ruhende Karte (lon, lat, Breite in Grad)
HOPS = (("lech", "rued", (209.4, 213.5), (213.5, 214.6) if drei.LOOK else (213.5, 219.0), (212.2, 215.0), (9.3, 49.2, 6.5)),       # Runde 12: Zug auf der Karte bei 214,1 in Ruedesheim (Blende 214,4)
        ("rued", "aachen", (240.5, 246.0), (246.0, 247.4), (243.5, 246.5), (7.0, 50.45, 4.2)),
        ("aachen", "belg", (257.2, 259.5), (259.5, 264.6), (258.6, 262.9), (5.65, 50.75, 2.6)), ("belg", "loew", (270.2, 272.5), (272.5, 278.6), (271.4, 276.6), (4.95, 50.80, 2.0)),
        ("loew", "lille", (288.2, 289.6), (289.6, 291.2), (288.7, 290.9), (3.9, 50.75, 3.6)))
#  Welt: Oeffnungsradius der Karte (m), Nordazimut (Norden im Bild oben), Nebel; KIPP: Sichtbreiten (m), zwischen denen der Kartenflug kippt (nur Lechfeld und Rhein fliegen noch)
WELT = dict(lech=(1500.0, -18.8, 0.0006), rued=(900.0, 0.0, 0.0006), aachen=(800.0, 0.0, 0.0011), belg=(420.0, 0.0, 0.0026), loew=(420.0, 0.0, 0.0030), lille=(420.0, 0.0, 0.0016))
KIPP = dict(lech=(3600.0, 40.0), rued=(2600.0, 240.0))
if drei.LOOK: KIPP = {}                                                                                     # Runde 12 (Nutzer): KEIN Kartenflug mehr aus dem Lechfeld und in den/aus dem Rhein – Karte und Ort werden weich eingeblendet
#  Einstellungen je Ort: (Name, Beginn der weichen Ueberblendung, Dauer). weg = durchgehende Kamerafahrt (Schluessel self.c), kein/kaus = Karte (leicht hineingezoomt, Zugsymbol faehrt)
SH = dict(lech=(("weg", -1e9, 0.0), ("kaus", 209.4, 1.0)) if drei.LOOK else (("weg", -1e9, 0.0),), rued=(("kein", -1e9, 0.0), ("weg", 214.4, 1.2), ("kaus", 242.0, 1.0)) if drei.LOOK else (("weg", -1e9, 0.0),), aachen=(("kein", -1e9, 0.0), ("weg", 246.4, 1.0), ("kaus", 257.2, 1.0)),
          belg=(("kein", -1e9, 0.0), ("nah", 263.6, 1.0), ("blick", 266.3, 0.6), ("kaus", 270.2, 1.0)), loew=(("kein", -1e9, 0.0), ("weg", 277.6, 1.0), ("kaus", 288.2, 1.0)),
          lille=(("kein", -1e9, 0.0), ("strasse", 290.3, 0.9), ("weg", 292.9, 0.9)))
#  Neue Sprecherdatei (v2): Stichworte liegen 1,6 s spaeter, in den ersten 10 s leicht anders. Die Szene rechnet weiter in den ALTEN Zeiten; ZEIT bildet neu -> alt ab (Sprechpausen).
ZEIT = ((202.46, 200.89), (207.64, 206.30), (211.10, 209.74), (214.17, 212.60), (400.0, 398.43))
def alt(tn):
    if tn <= 203.2 + 1e-9: return 201.6
    return max(201.6, float(np.interp(tn, [z[0] for z in ZEIT], [z[1] for z in ZEIT])))

def fahl(R, f):
    """Nachtfarben entsaettigen (f = verbleibende Saettigung): die Naechte werden nach Westen hin kaelter und fast farblos."""
    for k in ("sunCol", "skyCol", "gndCol"): c = R.env[k]; m = (c[0] + c[1] + c[2]) / 3.0; R.env[k] = tuple(m + (v - m) * f for v in c)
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
    name = "f_fahrt"; A0 = 203.2; DUR = 102.6; out = "f_fahrt.mp4"
    def __init__(self):
        super().__init__(); R = self.R
        if drei.LOOK: self.W.schw_lang = (150.0, 85.0, None)                                          # Runde 12 (Nutzer 4:09): Schwellen 300 m lang, laufen nach aussen weich in den Schotter aus
        import strecke; self.ST = strecke.Strecke(R)                                                   # Runde 12 (A6): Weinlese, Bahnschutz, Ernte, Biwak, Fluechtlinge, Graeber
        self.T = TR.Transport(R); self.L = LF.Lechfeld(R); self.V = VL.Verladen(self.L, self.T); self.U = {}; self.FW = {}; v = self.V; xt = v.xt
        self.k_v = [(201.6, (xt + 8.0, 500.0, 0.0, 250.0, 262.0, 42.0, 38.0))]; e = Cam(*[self.k_v[0][1][:3], *self.k_v[0][1][3:]]).eye       # Uebergabe aus e_lechfeld: diese Pose bleibt
        self.e0 = np.array(e, float); self.hop = {}
        for h in HOPS: self.hop[(h[0], "aus")] = h; self.hop[(h[1], "ein")] = h
        self.c = dict(                                                                                # Schluessel (Zeit, (Auge x, y, z, az, el, Abstand, Bildwinkel)); x relativ zum Zug, wo er faehrt
            lech=[(201.6, (e[0], e[1], e[2], 262.0, 42.0, 250.0, 38.0)), (204.6, (xt + 50.0, 499.0, 23.0, 268.0, 22.0, 55.0, 38.0)), (207.2, (xt + 10.5, 495.35, 1.75, 285.0, 5.0, 6.0, 36.0)), (209.2, (xt + 9.7, 495.5, 1.65, 287.0, 4.0, 5.1, 34.0)), (211.4, (xt + 9.3, 495.6, 1.68, 288.5, 4.0, 4.9, 34.0) if drei.LOOK else (xt + 50.0, 499.0, 23.0, 268.0, 22.0, 55.0, 38.0))],   # Runde 12: kein Zoom hinaus, die Karte blendet ueber
            rued=([(214.4, (36.5, -46.0, 9.0, -25.0, -3.0, 78.8, 50.0))] if drei.LOOK else []) + [(217.6, (40.0, -46.0, 9.0, -25.0, -3.0, 78.0, 50.0)), (219.2, (42.5, -46.0, 9.0, -25.0, -3.0, 77.0, 50.0)), (222.3, (55.3, -7.2, 2.7, -28.0, 3.0, 6.6, 40.0)),   # Ankunft: Denkmal, Ort, Zug und Fluss in EINEM Bild, solange der Sprecher das Denkmal nennt (Film 217,2-220,5)
                  (223.8, (54.9, -6.8, 2.7, -27.5, 3.0, 6.2, 40.0)), (225.4, (45.0, -10.0, 3.2, -22.0, 5.5, 10.0, 40.0)), (227.0, (36.3, -5.3, 2.76, -17.5, 6.3, 5.7, 37.0)), (228.4, (34.0, -3.95, 2.6, -16.0, 6.5, 4.45, 36.0)),
                  (232.0, (33.8, -3.85, 2.58, -15.0, 6.5, 4.3, 36.0)), (236.4, (35.3, -8.2, 3.3, -13.0, 7.0, 9.0, 36.0)), (239.2, (36.2, -12.5, 3.9, -9.0, 7.0, 13.0, 36.0)), (243.4, (42.0, -46.0, 7.0, -18.0, 4.0, 52.0, 42.0))],
            aachen=[(246.4, (-43.6, -14.2, 25.4, 78.0, 24.0, 60.0, 38.0)), (248.4, (-41.0, -13.4, 24.0, 79.0, 23.0, 57.0, 38.0)), (252.0, (-6.2, -2.9, 2.7, 93.0, 2.0, 7.0, 54.0)), (255.2, (-5.4, -2.8, 2.65, 95.0, 1.0, 6.5, 52.0)), (258.4, (-4.2, -2.4, 2.6, 108.0, 0.0, 5.0, 48.0))],
            loew=[(277.6, (0.0, -36.7, 11.85, 0.0, 6.0, 56.0, 38.0)), (281.6, (-0.4, -24.0, 10.6, 1.0, 5.0, 45.0, 38.0)), (283.0, (0.2, -22.5, 10.3, 1.5, 4.6, 43.0, 38.0)), (286.3, (12.5, -8.4, 3.0, 6.0, 3.0, 7.2, 38.0)), (289.3, (5.0, -8.4, 3.0, 6.0, 3.0, 7.2, 38.0))],
            lille=[(292.9, (3.0, -10.6, 9.0, 0.0, 38.0, 13.0, 38.0)), (295.4, (3.4, -9.2, 4.6, 0.0, 24.0, 8.5, 38.0)), (297.4, (3.85, -5.3, 1.55, -5.0, 4.0, 2.9, 42.0)), (298.8, (3.8, -5.5, 1.75, -4.0, -1.0, 3.6, 42.0)),
                   (300.6, (3.5, -7.4, 11.0, -1.5, 0.0, 30.0, 40.0)), (302.0, (3.2, -9.0, 20.5, 0.0, 0.5, 70.0, 38.0)), (303.9, (3.1, -9.6, 23.0, 0.0, 0.0, 80.0, 38.0))])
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
    def xb(t): return -28.0 - 3.5 * (t - 268.2)
    def xw(self, t): return 12.0 - self.T.tuer_s() - 2.5 * (t - 287.0)             # Loewen: Wenzls Wagentuer faehrt bei 285–289 s an den Fensterhoehlen vorbei
    def welt(self, t):
        for (von, nach, aus, ein, rs, kt) in HOPS:
            if t < aus[1]: return von
        return "lille"
    def pose(self, w, nm, t):
        """Belgien: zwei stehende Einstellungen relativ zum fahrenden Zug – von aussen auf die Wagentueren; dann aus Wenzls Wagentuer nach Sueden auf das vorbeiziehende dunkle Land."""
        dx, dz, _ = self.anker(w, t)
        if w == "lille": return (-2.7, -1.2 - 0.45 * (t - 290.3), 1.52, 6.5, -5.0, 14.0, 48.0)                 # Rue Faidherbe: Augenhoehe, die Kolonne kommt vom Bahnhof entgegen; Kamera weicht langsam zurueck
        if nm == "nah": return (dx - 1.5, -16.6, dz + 3.5, 12.0, 5.0, 17.0, 38.0)
        return (dx + 0.9, -0.75, dz + 2.95, 198.0, 9.0, 10.0, 58.0)
    def kartenblick(self, hop, t):
        """Karte fuer die Ortswechsel ohne Flug: ruhender Ausschnitt, der sehr langsam ein Stueck auf den Zielort zugeht (Ortsname, Strecke und Zugsymbol bleiben gross im Bild)."""
        von, nach, aus, ein, rs, kt = hop; z = self.ll_st[nach]; e = self.karten_ende(hop)
        if e is not None: k = (e - aus[0]) / (e + 1.0 - aus[0]); u = ease(k * ramp(t, aus[0], e)) / ease(k)      # Runde 15: der Ausschnitt geht bis in die Blende hinein weiter (am Ende nicht auf null abgebremst)
        else: u = ease(ramp(t, aus[1] if von == "rued" and not drei.LOOK else aus[0], ein[1]))
        return (kt[0] + (z[0] - kt[0]) * 0.55 * u, kt[1] + (z[1] - kt[1]) * 0.55 * u, kt[2] * (1.0 - 0.42 * u))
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
            else: self.U[art] = [UM.stadt(R, 11, licht=0.035, ton=0.55, satt=0.45)[0]] + UM.weite(R, 25, "stadt", (-420.0, -420.0, 420.0, 420.0))
        return self.U[art]

    # ------------------------------------------------------------------------------------------------ Morgenlicht am Rhein
    def morgen(self):
        """Runde 12 (Nutzer, 3:39 „morning light“): echtes fruehes Morgenlicht statt Mittagsdunst – Sonne knapp ueber den Huegeln im Osten (7 Grad),
        orange Streiflicht, kuehler blauer Schattenhimmel, pfirsichfarbener Dunst ueber dem Fluss."""
        import gemein; R = self.R; gemein.licht(R, sonne=(104.0, 7.0)); e = R.env
        e["sunCol"] = (1.42, 0.84, 0.46); e["skyCol"] = (0.36, 0.41, 0.56); e["gndCol"] = (0.24, 0.22, 0.22); e["fogCol"] = (0.96, 0.78, 0.60); e["zenith"] = (0.28, 0.42, 0.68); R.lights = []
    def zeichne(self, w, cam, t, nm=None):
        R, W, T = self.R, self.W, self.T; nb = WELT[w][2] * min(1.0, 300.0 / max(cam.dist, 1.0)); bloom, vig = 0.45, 0.35
        def sonne(an):
            if self._sonne != an:
                if an == "r":
                    W.rhein_schatten()
                    if drei.LOOK: R.sonne([W.m_rhein, self.ST.netz("rued", W)[0]], center=(140, 160, 40), radius=470.0, soft=0.5)     # Runde 12: die Leute am Hang werfen Schatten
                elif an == "v": self.L.schatten(False, center=(self.V.xt, 500.0, 0.0), radius=220.0)
                else: R.sonne(())
                self._sonne = an
        if w == "lech":
            Lw, V = self.L, self.V; tw = t - 204.6 + 9.0 * 40; nah = ramp(t, 202.2, 205.2)                                              # Apfel wechselt die Hand bei 208,0 s, die Zigaretten bei 209,0 s
            Lw.licht(0.80, "tag"); V.lichter(nah); sonne("v"); Lw.bild(cam, 300.0 + tw, nacht=0.80, fog=WELT[w][2] * min(1.0, 400.0 / max(cam.dist, 1.0)) * (1.0 - 0.67 * nah), tk=60.0 + (t - 165.0)); V.bild(tw, True); bloom, vig = 0.8, 0.45
        elif w == "rued":
            W.bauen("rhein"); U = self.um("rued"); W.rhein_licht(); self.morgen() if drei.LOOK else None; sonne("r"); xf = self.xr(t); R.lights = [((xf + T.abteil_s(), -0.5, 3.0), 3.6, (1.05, 0.92, 0.70))]
            W.rhein_welt(cam, t, T.m_dampf, nb)
            if drei.LOOK: self.ST.zeichne("rued", W, t)
            for m in U[:-1]: R.draw(m)
            U[-1].bild(cam, t); W.schwellen(cam, (0.0,)); T.bild(I.tr(xf, 0.0, 0.0), t, 3.5, "sing", cam, 0.5, schau=True)
        elif w == "aachen":
            W.bauen("aachen"); U = self.um("aachen"); W.aachen_licht(); sonne(None); W.aachen_welt(cam, t, self.xg(t), fog=nb)
            if drei.LOOK: self.ST.zeichne("aachen", W, t, T.m_dampf, 0.75)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0, W.YG)); T.bild(I.tr(self.xa(t), 0.0, 0.0), t, 1.1, "guck", cam, 0.5)
        elif w == "belg":
            W.bauen("belg"); U = self.um("belg"); W.nacht_licht(1.8); fahl(R, 0.45); sonne(None)
            if drei.LOOK: R.lights = self.ST.lichter("belg", W, t)
            W.belg_welt(cam, nb)
            if drei.LOOK: self.ST.zeichne("belg", W, t, T.m_dampf, 0.25)
            for m in U: R.draw(m)
            W.schwellen(cam, (0.0,), W.DAMM + 0.03, 0.8); T.bild(I.tr(self.xb(t), 0.0, W.DAMM), t, 3.5, "gewehr", cam, 0.07, rate=10.0, hell=0.30); bloom, vig = 0.6, 0.45
        elif w == "loew":
            W.bauen("loewen"); U = self.um("loew"); W.nacht_licht(2.3); fahl(R, 0.6); sonne(None); R.lights = self.ST.lichter("loew", W, t) if drei.LOOK else []; W.loewen_welt(cam, 0.08 * ramp(t, 281.6, 283.6) * (1 - ramp(t, 286.4, 288.4)), nb)
            for m in U: R.draw(m)
            if drei.LOOK: self.ST.zeichne("loew", W, t, T.m_dampf, 0.25)
            W.schwellen(cam, (0.0, -5.0), 0.0, 0.8); T.bild(I.tr(self.xw(t), 0.0, 0.0), t, 2.5, "guck", cam, 0.10, strick=True, hell=0.30); bloom, vig = 0.7, 0.45
        elif nm == "strasse":
            if not hasattr(self, "AK"): self.AK = AK.Ankunft(R)
            self.AK.licht(W); sonne(None); self.AK.bild(cam, t); bloom, vig = 0.8, 0.55
        else:
            W.bauen("lille"); U = self.um("lille"); W.lille_licht(); sonne(None); W.lille_bild(cam, t, schein=ramp(t, 299.0, 300.6))
            for m in U: R.draw(m)
            bloom, vig = 0.9, 0.5
        return bloom, vig

    # ------------------------------------------------------------------------------------------------ Karte: Strecke, Stationen, Zugsymbol
    def auf_strecke(self, u):
        return (float(np.interp(u, self.s_ll, self.P_ll[:, 0])), float(np.interp(u, self.s_ll, self.P_ll[:, 1])))
    @staticmethod
    def karten_ende(hop):
        """Runde 15 (Nutzer 3:37: „auf der Karte sieht es so aus, als wuerde er anhalten“): Lechfeld -> Ruedesheim faehrt der Zug auf der Karte bis zum ENDE der Blende
        in den Rhein (SH rued „weg“ 214,4 + 1,2 s) und kommt erst dann an; vorher hielt er bei 214,1 (alt) an und stand 1,5 s, bevor der Ort einblendete. None = wie bisher."""
        if drei.LOOK and hop[0] == "lech": e = SH["rued"][1]; return e[1] + e[2]
        return None
    def zug_u(self, t):
        u = self.u_st["lech"]
        for (von, nach, aus, ein, rs, kt) in HOPS:
            if drei.LOOK:                                                                                                                 # Runde 9 (Rueckmeldung „Zug steht auf der Karte“): der Zug faehrt die GANZE Kartenzeit durch (halb gleichmaessig, halb weich) und kommt erst beim Umschalten an
                e = self.karten_ende((von, nach, aus, ein, rs, kt))
                if t >= aus[0] and e is not None: v = ramp(t, aus[0], e); u = self.u_st[von] + (self.u_st[nach] - self.u_st[von]) * (0.6 * v + 0.4 * ease(0.8 * v) / ease(0.8))   # bis zur Ankunft in Fahrt (Endtempo ~0,8 des Mittels)
                elif t >= aus[0]: v = ramp(t, aus[0], ein[1] - 0.5); u = self.u_st[von] + (self.u_st[nach] - self.u_st[von]) * (0.6 * v + 0.4 * ease(v))
            elif t >= rs[0]: u = self.u_st[von] + (self.u_st[nach] - self.u_st[von]) * ease(ramp(t, rs[0], rs[1]))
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
        import lageplan; im = self._frame(t); tn = t + self.A0; f = lambda a, b: ramp(tn, a, a + 0.7) * (1 - ramp(tn, b - 0.7, b))     # Lageplan in der Ecke, nur solange ein ORT im Bild ist (dazwischen fuehrt die grosse Karte)
        P_ = (("lechfeld", 203.9, 210.6, "ro", "21 OCTOBER 1914"), ("ruedesheim", 221.6, 229.0, "lo", "OCTOBER 1914"), ("aachen", 249.8, 258.4, "ro", "OCTOBER 1914"), ("lille", 292.6, 300.0, "ro", "23 OCTOBER 1914"))
        if drei.LOOK: P_ = P_[3:]                                                                                 # Runde 12 (Nutzer 3:25, 3:45, 4:13): keine kleine Karte, wo der Zug faehrt bzw. die grosse Karte gerade zu sehen war
        for ort, a, b, ecke, unter in P_:
            if a < tn < b: im = lageplan.drauf(im, ort, f(a, b), tn, ecke, unter=unter)
        return im
    def _frame(self, t):
        tn = t + self.A0; t = alt(tn); w = self.welt(t); L = SH[w]; i = max(k for k, e in enumerate(L) if t >= e[1]); im = None; fade = 1 - ramp(tn, self.A0 + self.DUR - 0.3, self.A0 + self.DUR)
        if i > 0 and t < L[i][1] + L[i][2]: b = (t - L[i][1]) / L[i][2]; b = b * b * (3.0 - 2.0 * b); im = np.asarray(self.bild(w, L[i - 1][0], t, fade), np.float32) * (1.0 - b)   # weiche Ueberblendung
        neu = self.bild(w, L[i][0], t, fade)
        return neu if im is None else np.clip(im + np.asarray(neu, np.float32) * b + 0.5, 0, 255).astype(np.uint8)

    def bild(self, w, nm, t, fade=1.0):
        R, W, T = self.R, self.W, self.T; dx, dz, ort = self.anker(w, t); s = 1.0; hop = None; st = None; ka = 0.0; nur_karte = nm in ("kein", "kaus")
        if w != "lech": W.bauen(dict(rued="rhein", aachen="aachen", belg="belg", loew="loewen", lille="lille")[w])
        if nur_karte: hop = self.hop[(w, "ein" if nm == "kein" else "aus")]; st = self.kartenblick(hop, t); ka = 1.0; cam = Cam((0.0, 0.0, 0.0), 100.0, 0.0, 89.0, 38.0)
        elif nm == "weg":
            cu = unten(herm(self.c[w], t), dx, dz); ein_ = False
            for h in HOPS:                                                                                                                # Kartenflug nur noch Lechfeld -> Rhein -> Karte
                if h[0] == w and w in KIPP and t >= h[2][0]: uf = 1.0 - ramp(t, h[2][0], h[2][1]); hop = h
                if h[1] == w and w in KIPP and t < h[3][1]: uf = ramp(t, h[3][0], h[3][1]); hop = h; ein_ = True
            if hop is not None:
                b0 = hop[5][2] * 111320.0 * math.cos(math.radians(self.ll_st[w][1])); b1 = KG.breite_m(cu[1], cu[4]); s = verlauf(uf, min(0.8, max(0.3, math.log(b0 / (2.4 * WELT[w][0])) / math.log(b0 / b1))))
            if hop is None or s >= 1.0: cam = Cam(*cu); hop = None
            else:
                r, nord, _ = WELT[w]; kipp = KIPP[w]; az = cu[2]
                while az - nord > 180.0: az -= 360.0
                while az - nord < -180.0: az += 360.0
                cam, st, ka = KG.Kartenflug(self.ll_st[w], ort, hop[5][:2], hop[5][2], (cu[0], cu[1], az, cu[3], cu[4]), nord=nord, b_karte=(22.0 * r, 4.5 * r), b_kipp=(kipp[0], kipp[1] if ein_ else max(2.2 * b1, 30.0))).stand(s)
        else: cam = Cam(*unten(self.pose(w, nm, t)))
        zu = nur_karte or (st is not None and ka >= 0.999 and st[2] * 111320.0 * 0.64 > 2.2 * WELT[w][0])                                                  # die Karte deckt alles: die Welt muss nicht gezeichnet werden
        if zu: self.L.licht(0.8, "tag"); R.lights = []; R.begin(cam, fog=0.0); bloom, vig = 0.45, 0.35
        else: bloom, vig = self.zeichne(w, cam, t, nm)
        o = Overlay(cam)
        if st is not None: self.karte(o, t, hop, st, ka, cam, w, ort)
        frei = 1.0 if st is None else 1.0 - ramp(st[2] * 111320.0 * 0.64, 60.0, 400.0)                                                   # Schilder an Weltpunkten nur, wenn die Kamera unten ist
        if w == "lech":
            KG.tafel(o, "21 OCTOBER 1914", "EARLY HOURS · LECHFELD FREIGHT STATION", auf(t, 201.9, 206.0)); KG.tafel(o, "APPLES · CIGARETTES · CANDY", "GIFTS FOR THE JOURNEY", auf(t, 206.5, 209.9))
            wz = self.V.wenzl; KG.schild(o, (wz[0], wz[1], 1.32), "WENZL", auf(t, 206.4, 208.0) * frei, -90, -110, 26, AMBER)
        self.zeitleiste(o, t, auf(t, 210.0, 213.2, 0.4))
        if w == "rued":
            xf = self.xr(t); KG.tafel(o, "THE RHINE", "NEAR RÜDESHEIM · MORNING", auf(t, 215.6, 219.2)); KG.schild(o, W.r_denkmal, "NIEDERWALD MONUMENT", auf(t, 216.6, 219.7) * ramp(s, 0.93, 0.99), 90, -50, 26, TEXT)
            self.noten2(o, cam, t, xf, ramp(t, 220.3, 220.9) * (1 - ramp(t, 223.6, 224.4))); KG.tafel(o, "“DIE WACHT AM RHEIN”", "THE WHOLE TRAIN SINGS", auf(t, 220.9, 223.6, 0.3))
            KG.schild(o, (xf + T.tuer_s() - 0.2, -1.05, 2.50), "WENZL", auf(t, 221.5, 223.6) * frei, -90, -150, 26, AMBER)
            KG.tafel(o, "A MAN FROM THE 1ST COMPANY", "HE WRITES IT ALL DOWN", auf(t, 224.6, 231.6))
            if t >= 232.0: self.blaetter(o, t)
            KG.schild(o, (xf + T.abteil_s() - 0.86 * TR.AB / 2.5, -0.3, 2.62), "?", auf(t, 239.3, 241.5) * frei, 120, -60, 44, TEXT)
        elif w == "aachen":
            KG.tafel(o, "NEAR AACHEN", "JUST BEFORE THE BELGIAN BORDER", auf(t, 243.6, 247.2)); KG.tafel(o, "BRITISH PRISONERS OF WAR", "A FEW METERS AWAY · ON THE NEXT TRACK", auf(t, 247.6, 257.4), farbe=KHAKI)
            KG.schild(o, (self.xa(t) + T.tuer_s() - 0.2, -1.05, 2.50), "WENZL", auf(t, 252.6, 254.8) * (nm == "weg"), 70, -150, 26, AMBER); f2 = (1 - ramp(t, 250.4, 251.2)) * (nm == "weg")
            KG.schild(o, (self.xa(t) + T.tuer_s() + 22.0, 0.0, 4.0), "WENZL’S TRAIN", auf(t, 247.4, 251.2) * f2, -120, -70, 24, AMBER); KG.schild(o, (self.xa(t) + T.tuer_s() - 14.0, W.YG, 4.0), "PRISONERS’ TRAIN", auf(t, 247.4, 251.2) * f2, 120, 60, 24, KHAKI)
        elif w == "belg":
            KG.tafel(o, "LIGHTS OFF · RIFLES READY", "OCCUPIED BELGIUM · NIGHT", auf(t, 264.0, 267.6)); f2 = 1.0 * (nm == "blick"); self.glut(o, cam, t, 1.0 * (nm == "nah"))
            KG.schild(o, W.b_bruecke, "BLOWN BRIDGE", auf(t, 267.2, 270.0) * f2, 60, 70, 24, TEXT); KG.schild(o, W.b_lok, "WRECKED LOCOMOTIVE", auf(t, 267.8, 270.2) * f2, -60, 80, 24, TEXT); KG.schild(o, W.b_graeber, "FRESH GRAVES", auf(t, 268.6, 270.4) * f2, -70, -60, 24, TEXT)
        elif w == "loew":
            KG.tafel(o, "LOUVAIN", "AROUND MIDNIGHT", auf(t, 272.6, 277.2)); KG.schild(o, (W.w_bib[0], W.w_bib[1], 14.0), "UNIVERSITY LIBRARY", auf(t, 278.4, 281.0) * (nm == "weg"), 90, -70, 26, TEXT)
            KG.tafel(o, "BURNED · AUGUST 1914", "LOUVAIN UNIVERSITY LIBRARY", auf(t, 280.0, 285.2), farbe=ROT); KG.tafel(o, "ROPES IN THEIR PACKS", "PAST THE BURNED WINDOWS", auf(t, 285.7, 288.6), farbe=ROT)
        elif w == "lille":
            KG.tafel(o, "LILLE", "NORTHERN FRANCE · NIGHT OF 23 OCTOBER 1914", auf(t, 289.3, 292.7))
            if nm == "strasse": KG.schild(o, self.AK.wenzl(t), "WENZL", auf(t, 291.3, 292.8), -90, -90, 24, AMBER)
            KG.tafel(o, "THE FIRST NIGHT", "COURTYARD OF THE STOCK EXCHANGE · FREEZING COBBLESTONES", auf(t, 293.7, 297.6))
            KG.schild(o, W.i_wenzl, "WENZL", auf(t, 295.6, 297.9) * (nm == "weg"), 90, -90, 26, AMBER)
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=fade)

    def glut(self, o, cam, t, a):
        """Belgien: Licht aus – nur Zigarettenglut in den Wagentueren (kleine Punkte, die beim Zug an der Zigarette aufglimmen). ANNAHME."""
        if a <= 0.004: return
        for j in range(5):
            for k, (x, kind, art) in enumerate(TR.LAY[(j * 7) % 3 if j else 0]):
                if kind != "s" or (j + k) % 2: continue
                q = cam.px((self.xb(t) + TR.SG + j * TR.TG + x + 0.02, -1.62, reise.Reise.DAMM + 0.66 + 1.10))
                if q is None or q[2] <= 0: continue
                z = 0.35 + 0.65 * max(0.0, math.sin(t * 1.1 + j * 2.3 + k)) ** 4; r = float(np.clip(60.0 / q[2], 1.6, 5.0)); o.dot((q[0], q[1]), r * 3.2, (255, 120, 40), a * 0.16 * z); o.dot((q[0], q[1]), r, (255, 170, 80), a * z)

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
