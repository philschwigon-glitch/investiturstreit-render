"""Block E: Lechfeld (152,0–201,6 s der Aufnahme). Zweite Fassung: KEIN Schnitt – eine Kamera, die aus der Karte ins Lager taucht und dort im Uhrzeigersinn
von Ort zu Ort fliegt, jedes Mal aus der Vogelperspektive hinunter in eine echte Naheinstellung. Zeiten = Sekunden der Aufnahme (quellen/transkript.srt). ta = t + A0.
  152,0        Uebergabe aus c_aufbruch: ruhende Bayernkarte mit MUNICH (karten.bayern(K, o, 1.0, route=0, lech=0)), bildgleich
  152,0–153,6  die Strecke Muenchen -> Lechfeld zeichnet sich; 153,3–160,2 Kartenflug hinab an die Marschkolonne im Regen (Mittlere Lagerstrasse, Franzosenlager), nah 160,2–160,9
  160,9–164,9  Kartenflug hinaus in die Nacht auf die Umgebungskarte: 40-km-Runde (Weg NICHT belegt – als Massstab beschriftet); unter der deckenden Karte (165,0) wechselt die Welt zum Tag
  165,3–170,6  Kartenflug hinab und weiter an den Ausgabetisch: der Feldwebel reicht Wenzl das Gewehr 98 (nah 170,6–171,6)
  171,6–174,4  Flug zum Unterricht „Der Feind“ (bis 176,6); von der Tafel loest sich das rote Zeichen und setzt sich oben links fest
  176,6–179,6  Flug ueber das offene Viereck zum Feldaltar, die Sonne sinkt; der Divisionspfarrer hebt bei „holy war“ die Hand (bis 181,6)
  181,6–185,0  Flug zur Strickausgabe: der Unteroffizier reicht den Strick mit der fertigen Schlinge hinueber; jeder dritte Mann traegt einen am Koppel (bis 188,3)
  188,3–194,4  die Kamera wandert um die Gruppe hinter das Glied: der Offizier erzaehlt; ueber den Koepfen das GERUECHT als gezeichnetes Gedankenbild (189,5–201,3)
  194,4–201,6  Aufstieg in die Daemmerung und Flug zum Bahnhof; letztes Bild = erste Kamera und Nachtlicht von f_fahrt (k_v[0], Lw.licht(0.80, "tag"))
Kamera: Einstellungen mit gleichmaessiger Drift, dazwischen Fluege (Ort weich, Blickrichtung trapezfoermig); gemessen (ohne Weltaufbau: Szene.bahnen()) hoechstens ~19 Grad/s,
und zwar nur beim Kippen der Kartenfluege in grosser Hoehe; im Lager selbst <= 17 Grad/s.
BELEGT / ANGENOMMEN: siehe e_nah.py und lechfeld.py. Zusaetzlich ANGENOMMEN: Reihenfolge und Tageszeiten der Ereignisse in EINER durchgehenden Fahrt (sie lagen an
verschiedenen Tagen), das Bild des Geruechts (Treppengiebelhaus, Schuetzen in den Fenstern – so wurde es den Leuten ERZAEHLT, deshalb als Gedankenbild gezeichnet).
Das rote Zeichen (Feindbild) waechst je Stufe: 2 Unterricht 174,6 · 3 „holy war“ 180,3 · 4 „anybody“ 199,9.
Kartenflug im Lagerraster: nord = -18,8 (Modell-Nord liegt 18,8 Grad OESTLICH von geographisch Nord; an Bahn und Lech geprueft)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, lechfeld as LF, karten, heimat, e_nah, innen as I, verladen as VL, transport as TR
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED

def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def trap(u, a=0.25):
    """0..1 -> 0..1 mit weichem Anfahren und Abbremsen und gleichmaessiger Mitte (Spitzentempo nur 1,33-fach)."""
    u = min(1.0, max(0.0, u))
    return u * u / (2 * a * (1 - a)) if u < a else 1.0 - (1.0 - u) ** 2 / (2 * a * (1 - a)) if u > 1 - a else (u - a / 2) / (1 - a)
KREIDE = (232, 232, 222); FG_T = KG.FELDGRAU_T; NORD = -18.8
TLL = (10.8445593, 48.1780114)                                                                       # Wasserturm = Ursprung des Lagerrasters
def ll(x, y): return (TLL[0] + x * 1000.0 / 74229.9, TLL[1] + y * 1000.0 / 111195.0)                 # km oestlich / noerdlich des Lagers -> Laenge, Breite
REG = (*ll(2.2, -4.4), 0.62)                                                                          # Umgebungskarte der Nacht: Mitte, Breite in Grad Laenge
KIPP = [(154.6, 158.4), (160.9, 164.9), (165.3, 168.3)]                                                        # Zeitfenster, in denen die Kamera der Kartenfluege kippt
RK, BK = 1500.0, (33000.0, 6750.0)                                                                    # Oeffnung der Karte ueber dem Lager (m), Sichtbreiten fuer die Deckkraft im Loch

def flug(ort_ll, ort, karte, unten, s, k):
    """Kartenflug wie gemein.Kartenflug.stand (gleicher Mittelpunkt und gleiche Sichtbreite von Karte und Welt), aber das Kippen der Kamera (k = 0 senkrecht mit Norden
    oben .. 1 = Pose `unten`) gibt der Aufrufer nach der ZEIT vor – so verteilt es sich ueber Sekunden statt ueber wenige Bilder. -> (Cam, (lon0, lat0, Breite Grad), Deckkraft im Loch)"""
    c = math.cos(math.radians(ort_ll[1])); b0 = karte[2] * 111320.0 * c; zt, dist, az, el, fov = unten; b1 = KG.breite_m(dist, fov); s = min(1.0, max(0.0, s)); b = math.exp(math.log(b0) + (math.log(b1) - math.log(b0)) * s); f = (b / b0) * (1.0 - s)
    lon0 = ort_ll[0] + (karte[0] - ort_ll[0]) * f; lat0 = ort_ll[1] + (karte[1] - ort_ll[1]) * f; ost = (lon0 - ort_ll[0]) * 111320.0 * c; nrd = (lat0 - ort_ll[1]) * 111320.0; a = math.radians(NORD)
    oben = np.asarray(ort, float) + np.array((ost * math.cos(a) + nrd * math.sin(a), -ost * math.sin(a) + nrd * math.cos(a), 0.0)); ziel = oben + (np.asarray(zt, float) - oben) * k
    ka = (math.log(b) - math.log(BK[1])) / (math.log(BK[0]) - math.log(BK[1])); ka = min(1.0, max(0.0, ka)); ka = ka * ka * (3 - 2 * ka)
    return Cam(tuple(ziel), KG.dist_m(b, fov), NORD + (az - NORD) * k, 89.0 + (el - 89.0) * k, fov), (lon0, lat0, b / (111320.0 * c)), ka

def feind(o, stufe, puls, alpha=1.0, ort=None, gr=1.0):
    """Das Feindbild-Zeichen oben links: gesichtslose Bueste im Ring, je Stufe kraeftiger (Ring dicker, Fuellung dichter, Marken). ort/gr: Lage und Groesse (Vorgabe: oben links)."""
    if alpha <= 0.004 or stufe <= 0: return
    cx, cy = ort or (132.0, 128.0); s = (1.0 + 0.28 * puls) * gr; r = 46.0 * s; a = alpha * (0.55 + 0.11 * stufe)
    o.dot((cx, cy), r + 10, (10, 15, 25), 0.55 * alpha); n = 48; P = [(cx + r * math.cos(k * 2 * math.pi / n), cy + r * math.sin(k * 2 * math.pi / n)) for k in range(n + 1)]; o.line(P, RED, 2.0 + 1.6 * stufe, a)
    o.dot((cx, cy - 12 * s), 12.5 * s, RED, a * (0.35 + 0.16 * stufe)); B = [(cx - 25 * s, cy + 27 * s), (cx - 21 * s, cy + 9 * s), (cx - 9 * s, cy + 3 * s), (cx + 9 * s, cy + 3 * s), (cx + 21 * s, cy + 9 * s), (cx + 25 * s, cy + 27 * s)]
    for k in range(6): o.line([B[0], B[1], B[2], B[3], B[4], B[5]], RED, 3.0 + 9.0 * (k / 5.0) * (0.3 + 0.17 * stufe), a * 0.5)
    for k in range(4): o.dot((cx + (-27 + k * 18) * gr, cy + r + 20 * gr), 5.0 * gr, RED if k < stufe else (70, 80, 100), alpha * (0.95 if k < stufe else 0.6))

# ---------------------------------------------------------------------------------------------------- gezeichnete Ebene: Umgebungskarte, Gedankenbild
ORTE = (("LAGER LECHFELD", 0.0, 0.0, 1), ("AUGSBURG", 3.3, 20.6, 0), ("KÖNIGSBRUNN", 2.6, 9.5, 0), ("SCHWABMÜNCHEN", -7.1, -0.6, 0), ("KLOSTERLECHFELD", -1.9, -3.1, 0), ("KAUFERING", 1.1, -10.6, 0), ("LANDSBERG", 1.1, -15.0, 0))
LECH = ((2.0, -19.0), (1.9, -15.0), (2.4, -10.5), (3.6, -5.0), (4.6, 0.0), (5.0, 6.0), (5.4, 13.0), (5.2, 20.0), (4.6, 24.0))
RUNDE = ((0.0, 0.0), (-1.9, -3.1), (1.1, -10.6), (1.1, -15.0), (-7.1, -0.6), (0.0, 0.0))                 # 39,8 km – ein MASSSTAB, kein belegter Weg

class Blatt:
    """Kleine Zeichenflaeche (logische Pixel) fuer das Gedankenbild: Gruppen von Formen werden deckend gezeichnet und mit EINER Deckkraft aufgelegt."""
    def __init__(self, w, h): self.q = drei.QS; self.im = Image.new("RGBA", (int(w * self.q), int(h * self.q)), (0, 0, 0, 0)); self.lay = None
    def neu(self): self.lay = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); return ImageDraw.Draw(self.lay)
    def ab(self, a=1.0):
        if a <= 0.004: return
        if a < 0.996: self.lay.putalpha(self.lay.getchannel("A").point(lambda v: int(v * a)))
        self.im.alpha_composite(self.lay)

def flach(d, q, x, y, h, art, col, kipp=0.0, uni=0.0, unicol=None):
    """Flache Figur (Scherenschnitt) mit Fusspunkt (x, y): art = "mann" | "frau" | "kind" | "alt" | "maedchen" | "soldat"; uni 0..1 = Muetze und Gewehr (Uniform) dazu."""
    c, s_ = math.cos(kipp), math.sin(kipp); uc = unicol or col
    def P(u, v): return ((x + (u * c + v * s_) * h) * q, (y + (u * s_ - v * c) * h) * q)
    def pg(L, cc=col): d.polygon([P(*p) for p in L], fill=cc)
    def kr(u, v, r, cc=col): p = P(u, v); d.ellipse((p[0] - r * h * q, p[1] - r * h * q, p[0] + r * h * q, p[1] + r * h * q), fill=cc)
    rock = art in ("frau", "maedchen"); kr(0.0, 0.90, 0.078)
    pg([(-0.035, 0.84), (0.035, 0.84), (0.035, 0.78), (-0.035, 0.78)])                                             # Hals
    if rock: pg([(-0.13, 0.80), (0.13, 0.80), (0.11, 0.56), (0.25, 0.07), (-0.25, 0.07), (-0.11, 0.56)]); pg([(-0.10, 0.07), (-0.03, 0.07), (-0.03, 0.0), (-0.12, 0.0)]); pg([(0.10, 0.07), (0.03, 0.07), (0.03, 0.0), (0.12, 0.0)])
    else: pg([(-0.15, 0.80), (0.15, 0.80), (0.16, 0.38), (-0.16, 0.38)]); pg([(-0.155, 0.40), (-0.02, 0.40), (-0.03, 0.0), (-0.15, 0.0)]); pg([(0.155, 0.40), (0.02, 0.40), (0.03, 0.0), (0.15, 0.0)])
    pg([(-0.15, 0.80), (-0.215, 0.76), (-0.245, 0.44), (-0.185, 0.44), (-0.16, 0.66)]); pg([(0.15, 0.80), (0.215, 0.76), (0.245, 0.44), (0.185, 0.44), (0.16, 0.66)])
    if art == "alt": pg([(0.215, 0.47), (0.245, 0.47), (0.275, 0.0), (0.25, 0.0)]); pg([(-0.13, 0.955), (0.13, 0.955), (0.13, 0.975), (-0.13, 0.975)]); pg([(-0.075, 0.97), (0.075, 0.97), (0.065, 1.03), (-0.065, 1.03)])   # Stock, Hut
    if art == "mann" and uni < 0.5: pg([(-0.14, 0.955), (0.14, 0.955), (0.14, 0.975), (-0.14, 0.975)]); pg([(-0.08, 0.97), (0.08, 0.97), (0.07, 1.06), (-0.07, 1.06)])                                                   # Hut mit Krempe
    if rock: kr(0.0, 0.985, 0.042)                                                                                 # Dutt
    if art == "kind": pg([(-0.08, 0.955), (0.10, 0.955), (0.07, 1.0), (-0.07, 1.0)])                                 # Schirmmuetze
    if uni >= 0.5 or art == "soldat":
        pg([(-0.088, 0.945), (0.088, 0.945), (0.098, 1.035), (-0.098, 1.035)], uc); pg([(0.205, 0.26), (0.235, 0.26), (0.315, 1.12), (0.295, 1.12)], uc)                                                               # Muetze, Gewehr

class Szene:
    name = "e_lechfeld"; A0 = 152.0; DUR = 49.6; out = "e_lechfeld.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = LF.Lechfeld(R); self.N = N = e_nah.Nah(W); self.K = KG.Karte1914(); self.T = TR.Transport(R); self.V = V = VL.Verladen(W, self.T)
        W.momente.aus.add("ausgabe")                                                                              # die Gewehrausgabe zeichnet diese Szene selbst (mit Schatten)
        r = np.random.default_rng(3); self.regen = np.stack([r.uniform(-300, 2020, 520), r.uniform(0, 1300, 520), r.uniform(0.5, 1.0, 520)], 1)
        self.bahnen(); ax, ay = LF.ALTAR; S = e_nah.st_ort; L = lambda x, y: tuple((N.M_lehr @ np.array((x, y, 0.0, 1.0)))[:2])
        self.traeger = [(*S(e_nah.RP), 0, 0, True)] + [g_ for g_ in N.glied if g_[4] and g_[2] == 0 and g_[3] <= 18]; self.koepfe = [(*S((121.0, 20.0 - 0.86 * k)), 1.80) for k in (2, 4, 6)]
        self.pruef = [(ax - 39, ay + 30), (ax + 39, ay + 30), (ax, ay + 38), (ax - 52, ay - 28), (ax - 52, ay + 26), (ax + 52, ay - 28), (ax + 52, ay + 26), (ax, ay), e_nah.LEHR, L(-9.0, 0.0), S((121.0, 20.0)), S((121.5, -2.0)), S((110.5, 6.0)), self.tisch]
    def bahnen(self):
        """Die Kameratabellen, nur aus festen Orten berechnet – so laesst sich die Fahrt ohne Weltaufbau messen."""
        gx, gy = LF.AUSG[0] + 8.0 - 0.5, LF.AUSG[1]; self.tisch = (gx, gy); ax, ay = LF.ALTAR; S = e_nah.st_ort; ML = I.place(e_nah.LEHR[0], e_nah.LEHR[1], 0.0, e_nah.LEHR_W); xt = LF.BAHN + 5.95
        lt = tuple((ML @ np.array((-2.4, -0.8, 0.0, 1.0)))[:2]); DS = -math.degrees(e_nah.STRICK_W)
        # Einstellungen: (Zeit a, Pose a, Zeit b, Pose b), Pose = (Ziel x, y, z, Abstand, Azimut, Hoehenwinkel, Bildwinkel); dazwischen gleichmaessige Drift, auch ueber a/b hinaus
        # Fluege dazwischen: (von, bis, Hoehe dazu, Hoehenwinkel dazu, seitlicher Bogen (x, y))
        # Flug 176,6–179,6 fuehrt OESTLICH am Wasserturm vorbei (westlich stehen Maschinenhaus und Schornstein); Abstaende aller Fluege je Bild gemessen (Kameraort gegen alle Dreiecke der Welt): >= 3 m ausserhalb der Naheinstellungen
        M = LF.MSTR; y = lambda t: -446.0 + 1.45 * (t - 152.0)                                                      # Regen: die Kamera geht mit der Kolonne (1,45 m/s)
        self.S1 = [(155.0, (M, y(155.0), 0.0, 420.0, -17.0, 50.0, 36.0), 157.4, (M, y(157.4), 0.0, 400.0, -16.0, 50.0, 36.0)),
                   (160.2, (M, y(160.2), 0.5, 46.0, -3.0, 31.0, 36.0), 160.9, (M, y(160.9), 0.5, 46.0, -2.6, 31.0, 36.0)),
                   (163.8, (M, y(163.8), 0.0, 420.0, -3.0, 31.0, 36.0), 164.6, (M, y(164.6), 0.0, 420.0, -3.0, 31.0, 36.0))]
        self.F1 = [(157.4, 160.2, 0.0, 0.0, (0.0, 0.0)), (160.9, 163.8, 0.0, 0.0, (0.0, 0.0))]
        self.S = [(166.0, (gx, gy, 0.5, 175.0, -17.0, 45.0, 36.0), 167.9, (gx, gy, 0.5, 165.0, -16.0, 45.0, 36.0)),
                  (170.6, (gx - 0.1, gy, 1.22, 4.5, -8.0, 12.0, 34.0), 171.6, (gx - 0.1, gy, 1.22, 4.2, -2.0, 12.0, 34.0)),
                  (174.4, (lt[0], lt[1], 1.65, 12.5, 28.0, 9.0, 36.0), 176.6, (lt[0], lt[1], 1.65, 10.8, 38.0, 8.0, 36.0)),
                  (179.6, (ax, ay - 0.1, 2.32, 6.6, 70.0, 4.0, 34.0), 181.6, (ax, ay - 0.1, 2.32, 5.9, 79.0, 4.0, 34.0)),
                  (185.0, (*S((120.4, 20.0)), 1.15, 5.6, 150.0 + DS, 12.0, 34.0), 188.6, (*S((120.4, 20.0)), 1.15, 5.0, 161.0 + DS, 10.0, 34.0)),
                  (190.0, (*S((120.2, 18.4)), 1.50, 5.6, 174.0 + DS, 8.0, 35.0), 194.4, (*S((119.4, 15.6)), 1.60, 8.2, 222.0 + DS, 11.0, 38.0)),
                  (201.0, (xt + 8.0, 500.0, 0.0, 250.0, 262.0, 42.0, 38.0), 201.6, (xt + 8.0, 500.0, 0.0, 250.0, 262.0, 42.0, 38.0))]
        self.F = [(167.9, 170.6, 0.0, 0.0, (0.0, 0.0)), (171.6, 174.4, 9.0, 5.0, (0.0, 0.0)), (176.6, 179.6, 9.0, 2.0, (17.0, 0.0, 2)), (181.6, 185.0, 12.0, 5.0, (0.0, -13.0, 1)), (188.3, 190.3, 0.0, 0.0, (0.0, 0.0)), (194.4, 201.6, 30.0, 0.0, (0.0, 0.0))]

    # ------------------------------------------------------------------------------------------------ Kamera
    @staticmethod
    def _auge(p): c = Cam(p[:3], p[3], p[4], p[5], p[6]); return np.array([c.eye[0], c.eye[1], c.eye[2], math.log(p[3]), p[4], p[5], p[6]])
    def bahn(self, t):
        """Die Fahrt der Kamera (ohne Karte): Regen (bis 165 s) bzw. die durchgehende Fahrt im Lager. -> (Ziel, Abstand, Azimut, Hoehenwinkel, Bildwinkel)"""
        SS, FF = (self.S1, self.F1) if t < 165.0 else (self.S, self.F); i = 0; e = None
        def pose(i, t):
            ta, pa, tb, pb = SS[i]; t = tb + 0.7 * (1 - math.exp(-(t - tb) / 0.7)) if t > tb else ta - 0.7 * (1 - math.exp(-(ta - t) / 0.7)) if t < ta else t   # ausserhalb des Fensters laeuft die Drift weich aus
            k = (t - ta) / (tb - ta); return tuple(a + (b - a) * k for a, b in zip(pa, pb))
        for j, (t0, t1, hb, eb, off) in enumerate(FF):
            if t >= t1: i = j + 1; continue
            if t > t0:
                w = trap((t - t0) / (t1 - t0)); wp = w * w * (3 - 2 * w); b = math.sin(math.pi * wp); A, B = self._auge(pose(j, t)), self._auge(pose(j + 1, t)); e = A * (1 - w) + B * w
                e[:3] = A[:3] * (1 - wp) + B[:3] * wp                                                               # der ORT laeuft weicher aus als die Blickrichtung: kein Heranschiessen auf den letzten Metern
                bs = math.sqrt(max(0.0, b)) if len(off) > 2 and wp < 0.5 else b                                                  # off[2]: der Bogen (1) bzw. Bogen und Hoehe (2) setzen frueh ein (um/ueber ein Hindernis am Start)
                e[0] += off[0] * bs; e[1] += off[1] * bs; e[2] += hb * (bs if len(off) > 2 and off[2] == 2 else b); e[5] += eb * math.sin(math.pi * w)
            break
        if e is None: e = self._auge(pose(i, t))
        v = KG.blick(e[:3], e[4], e[5], math.exp(e[3]), e[6]); return v[:3], v[3], v[4], v[5], v[6]
    def kamera(self, t):
        """-> (Cam, Kartenstand oder None, Deckkraft im Loch, Karte "bay" | "reg")."""
        U = self.bahn(t)
        if t < 158.4: cam, st, ka = flug(karten.LECHFELD, (LF.MSTR, -330.0, 0.0), karten.BAYERN, U, KG.sanft(ramp(t, 153.3, 158.4)), trap((t - KIPP[0][0]) / (KIPP[0][1] - KIPP[0][0]), 0.2)); return cam, st, ka, "bay"
        if 160.9 < t < 165.0: cam, st, ka = flug(TLL, (0.0, 0.0, 0.0), REG, U, KG.sanft(1.0 - ramp(t, 161.6, 164.9)), 1.0 - trap((t - KIPP[1][0]) / (KIPP[1][1] - KIPP[1][0]), 0.2)); return cam, st, ka, "reg"
        if 165.0 <= t < 168.8: cam, st, ka = flug(TLL, (0.0, 0.0, 0.0), REG, U, KG.sanft(ramp(t, 165.3, 168.8)), trap((t - KIPP[2][0]) / (KIPP[2][1] - KIPP[2][0]), 0.2)); return cam, st, ka, "reg"
        return Cam(*U), None, 0.0, None
    def sichtbar(self, cam):
        for p in self.pruef:
            q = cam.px((p[0], p[1], 1.0))
            if q is not None and -500.0 < q[0] < 2420.0 and -400.0 < q[1] < 1480.0: return True
        return False

    # ------------------------------------------------------------------------------------------------ Licht und Welt
    def licht2(self, t):
        """Tag (Gewehre, Unterricht) -> Abend (Altar, Stricke) -> Daemmerung -> Nacht wie in f_fahrt. Nichts schaltet hart: die Abendsonne geht bis 196,6 s auf null,
        erst dann wechselt die Lichtrichtung (Mond), und das Nachtlicht kommt auf. Liefert nacht (0..0,8)."""
        W = self.W; n = 0.80 * sm(192.5, 199.6, t)
        def env(sti): W.licht(n, sti); return dict(W.R.env), W.fogk, W.decke
        def blend(A, B, k): return ({q: (A[0][q] * (1 - k) + B[0][q] * k if np.isscalar(A[0][q]) else tuple(np.asarray(A[0][q], float) * (1 - k) + np.asarray(B[0][q], float) * k)) for q in A[0]}, A[1] * (1 - k) + B[1] * k, A[2] * (1 - k) + B[2] * k)
        if t < 176.6: W.licht(0.0, "tag"); return 0.0
        if t >= 199.6: W.licht(0.80, "tag"); return 0.80
        if t < 179.6: E = blend(env("tag"), env("abend"), sm(176.6, 179.6, t))
        elif t < 192.5: W.licht(n, "abend"); return n
        else:
            a, b = env("abend"), env("tag"); E = blend(a, b, sm(192.5, 199.6, t))
            if t < 196.6: E[0]["sunDir"] = a[0]["sunDir"]; E[0]["sunCol"] = tuple(c * (1 - sm(193.2, 196.6, t)) for c in a[0]["sunCol"])
            else: E[0]["sunDir"] = b[0]["sunDir"]; E[0]["sunCol"] = tuple(c * sm(196.6, 199.6, t) for c in b[0]["sunCol"])
        W.R.env = E[0]; W.fogk, W.decke = E[1], E[2]; return n
    def welt1(self, t, cam, zu, na):
        R, W = self.R, self.W; W.licht(na, "regen"); W.fogk = 1.0; R.lights = []
        if zu: R.begin(cam, fog=0.0); return
        R.sonne([W.m_welt, W.m_sk, W.m_unt], center=(cam.target[0], cam.target[1], 0.0), radius=max(300.0, cam.dist * 1.5), soft=3.0, staerke=0.35)
        W.bild(cam, 84.0 + (t - 152.0), fog=0.00042 * min(1.0, 260.0 / max(cam.dist, 1.0)), nacht=na)
    def welt2(self, t, cam, zu):
        R, W, N, V = self.R, self.W, self.N, self.V; n = self.licht2(t); tw = t + 455.4; w5 = trap((t - self.F[-1][0]) / (self.F[-1][1] - self.F[-1][0])); lf = sm(0.25, 0.80, n)
        R.lights = [(p, 13.0, (2.3 * lf, 1.65 * lf, 0.9 * lf)) for p in V.lampen] if lf > 0.004 else []
        if zu: R.begin(cam, fog=0.0); return 0.45, 0.35
        e = cam.eye; an = t < 195.0 or self.sichtbar(cam); dyn = []
        if an and math.hypot(e[0] - 40.0, e[1] + 20.0) < 700.0:
            dyn = [N.netz("a", N.ausgabe(t - 166.3)), N.netz("l", N.lehrer(t - 170.0)), N.netz("p", N.pfarrer(t - 177.4)), N.netz("s", N.strickgabe(t - 184.9)), N.netz("o", N.offizier(t - 188.9))]
            sk = N.netz("m", heimat.schattenkoerper(W.leben.menschen(tw), 1.7))
        else: sk = None
        c0 = np.array((cam.target[0], cam.target[1], 0.0)); c1 = np.array((V.xt, 500.0, 0.0)); r0 = min(900.0, max(45.0, 1.6 * cam.dist))
        R.sonne([W.m_welt, W.m_skm if an else W.m_sk, W.m_unt] + ([N.m_lehr_fest, N.m_lehr, N.m_altar, N.m_komp] if an else []) + dyn + ([sk] if sk is not None else []), center=tuple(c0 * (1 - w5) + c1 * w5), radius=r0 * (1 - w5) + 220.0 * w5, soft=0.5, staerke=1.0)
        W.bild(cam, tw, fog=(0.00042 + 0.00018 * w5) * min(1.0, 400.0 / max(cam.dist, 1.0)), nacht=n, tk=60.0 + (t - 165.0))
        if an:
            for nm in ("n", "o", "w"): m, P = W.viereck[nm]; k = len(P); R.draw(R.instances(m, np.concatenate([P[:, :2], np.zeros((k, 1)), W.var_g[:k], W.var_t[:k]], 1)))
            for m in (N.m_boden, N.m_lehr_fest, N.m_lehr, N.m_altar, N.m_komp): R.draw(m)
            for m in dyn: R.draw(m)
        V.bild(t - 204.6 + 360.0, True); return 0.45 + 0.35 * w5, 0.35 + 0.10 * w5

    # ------------------------------------------------------------------------------------------------ gezeichnete Ebene
    def regnen(self, o, t, a):
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.regen
        y = (P[:, 1] + t * 1900.0 * P[:, 2]) % 1300.0 - 110.0; x = P[:, 0] + (y - 500.0) * 0.16
        for xx, yy, k in zip(x, y, P[:, 2]): L = 70.0 * k; d.line([(xx * QS, yy * QS), ((xx + L * 0.16) * QS, (yy + L) * QS)], fill=(205, 212, 224, int(78 * a * k)), width=max(1, int(1.6 * QS * k)))
        o.im.alpha_composite(lay); o.used = True
    def karte(self, o, t, st, ka, art):
        """Karte dieses Bilds (als Vektor neu gezeichnet). -> (Sichtbreite in m, Gesamtdeckkraft)"""
        c = math.cos(math.radians(TLL[1])); bm = st[2] * 111320.0 * c; A = ease(ramp(bm, RK, 1.9 * RK))
        if A <= 0.004: return bm, 0.0
        if art == "bay":
            im, px = karten.bayern_bild(self.K, *st); q = px(*karten.LECHFELD); KG.karte_legen(o, im, A, (q[0], q[1], RK / bm * 1920.0, ka)); al = A * ka
            m = px(*karten.MUENCHEN); KG.weg(o, [m, q], ease(ramp(t, 152.0, 153.6)), AMBER, al, 3.5); o.dot(m, 7, AMBER, al, outline=(255, 255, 255)); o.text((m[0] + 16, m[1] - 40), "MUNICH", "Inter-Bold.otf", 26, AMBER, al, "l", 2.5)
            le = al * ramp(t, 153.2, 153.8); o.dot(q, 7, AMBER, le, outline=(255, 255, 255)); o.text((q[0] - 16, q[1] - 40), "LECHFELD", "Inter-Bold.otf", 26, AMBER, le, "r", 2.5)
        else:
            im, px = karten.bayern_bild(self.K, *st); q = px(*TLL); KG.karte_legen(o, im, A, (q[0], q[1], RK / bm * 1920.0, ka)); al = A * ka; P = lambda x, y: px(*ll(x, y)); weit = ramp(bm, 9000.0, 22000.0)
            o.line([P(*p) for p in LECH], (96, 132, 176), 6.0, 0.8 * al); p = P(5.9, 4.0); o.text((p[0] + 12, p[1]), "LECH", "Inter-Bold.otf", 20, (96, 132, 176), 0.9 * al * weit)
            for nm, x, y, haupt in ORTE:
                p = P(x, y); a_ = al * (1.0 if haupt else weit)
                if -300 < p[0] < 2220 and -200 < p[1] < 1280: o.dot(p, 9 if haupt else 6, AMBER if haupt else TEXT_DIM, a_, outline=(255, 255, 255) if haupt else None); li = x < -3; gr = 24 if haupt else 19; o.text((p[0] + (-16 if li else 16), p[1] - gr * 0.62), nm, "Inter-Bold.otf", gr, AMBER if haupt else TEXT_DIM, a_, "r" if li else "l", 1.0)
            ru = al * ramp(t, 163.0, 163.4) * (1 - ramp(t, 165.3, 166.1)); u = ease(ramp(t, 163.3, 165.0))
            if ru > 0.004: KG.weg(o, [P(*p) for p in RUNDE], u, AMBER, ru, 4.0); o.text((1330, 380), "%d KM" % round(40 * u), "Inter-Bold.otf", 96, TEXT, ru); o.text((1336, 492), "ONE NIGHT MARCH", "Inter-Bold.otf", 26, AMBER, ru, "l", 1.5); o.text((1336, 530), "ROUTE NOT RECORDED · SHOWN FOR SCALE", "Inter-Bold.otf", 17, TEXT_DIM, ru, "l", 1.0)
        return bm, A * ka
    def gedanke(self, o, t, cam):
        """Das Geruecht als Gedankenbild ueber den Koepfen der Zuhoerer (188,9–201,3): flach gezeichnet, Rot = Feindbild. Es wird den Leuten ERZAEHLT – deshalb kein Modell."""
        al = ramp(t, 189.5, 190.2) * (1 - ramp(t, 200.7, 201.3))
        if al <= 0.004: return
        X0, Y0, BW, BH = 600.0, 56.0, 900.0, 506.0; B = Blatt(BW, BH); q = B.q; RD = lambda L: [(x * q, y * q) for x, y in L]
        d = B.neu(); d.rounded_rectangle((0, 0, BW * q - 1, BH * q - 1), 26 * q, fill=(11, 16, 28, 238)); n = 64
        for k in range(n):                                                                                         # gestrichelter Rand = gedacht, nicht gesehen
            if k % 2: continue
            a0, a1 = k / n, (k + 0.62) / n; Pk = []
            for a_ in np.linspace(a0, a1, 6):
                s_ = a_ * 2 * (BW + BH - 16); x_, y_ = (8 + s_, 8) if s_ < BW - 16 else (BW - 8, 8 + s_ - (BW - 16)) if s_ < BW + BH - 32 else (BW - 8 - (s_ - (BW + BH - 32)), BH - 8) if s_ < 2 * BW + BH - 48 else (8, BH - 8 - (s_ - (2 * BW + BH - 48)))
                Pk.append((x_, y_))
            d.line(RD(Pk), fill=(*AMBER, 150), width=int(2.4 * q))
        B.ab(1.0)
        hs = ramp(t, 189.6, 190.3) * (1 - ramp(t, 195.6, 196.2)); GY = 452.0; ZF = 1.2                             # ---- Teil 1: Haus in Belgien, Schuesse aus den Fenstern
        if hs > 0.004:
            TX = lambda x: ((x - 470.0) * ZF + 470.0) * q; TY = lambda y: ((y - GY) * ZF + GY) * q; TP = lambda L: [(TX(x), TY(y)) for x, y in L]; lw = lambda b: max(1, int(b * q * ZF))
            def recht(d, x0, y0, x1, y1, **kw): d.rectangle((TX(x0), TY(y0), TX(x1), TY(y1)), **kw)
            def rund(d, x, y, r, **kw): d.ellipse((TX(x - r), TY(y - r), TX(x + r), TY(y + r)), **kw)
            d = B.neu(); wand, rand, dunkel = (46, 55, 74), (128, 140, 160), (17, 22, 34)
            for (x0_, x1_, h_, sp) in ((92, 196, 150, 56), (200, 304, 186, 62), (646, 752, 170, 56), (756, 848, 140, 50)):       # Nachbarhaeuser als Schemen
                d.polygon(TP([(x0_, GY), (x0_, GY - h_), ((x0_ + x1_) / 2, GY - h_ - sp), (x1_, GY - h_), (x1_, GY)]), fill=(26, 32, 47))
            x0_, x1_, y1_ = 310.0, 640.0, 202.0; G = [(x0_, GY), (x0_, y1_)]
            for i in range(1, 5): G += [(x0_ + 33 * i, y1_ - 27 * (i - 1)), (x0_ + 33 * i, y1_ - 27 * i)]
            G += [(x1_ - 33 * 4, y1_ - 27 * 4)]
            for i in range(4, 0, -1): G += [(x1_ - 33 * i, y1_ - 27 * (i - 1)), (x1_ - 33 * (i - 1), y1_ - 27 * (i - 1))]
            G += [(x1_, GY)]; d.polygon(TP(G), fill=wand); d.line(TP(G), fill=rand, width=lw(2.2)); d.line([(24 * q, GY * q), ((BW - 24) * q, GY * q)], fill=rand, width=lw(2.2))
            F = [(346.0 + i * 96.0, 228.0 + j * 104.0) for j in range(2) for i in range(3)]; rund(d, 475, 137, 13, fill=dunkel, outline=rand, width=lw(2))
            for k, (fx, fy) in enumerate(F):
                if k == 4: recht(d, fx - 2, fy + 28, fx + 62, GY, fill=dunkel, outline=rand, width=lw(2)); continue
                recht(d, fx, fy, fx + 60, fy + 78, fill=dunkel, outline=rand, width=lw(2)); d.line(TP([(fx + 30, fy), (fx + 30, fy + 78)]), fill=(70, 80, 100), width=lw(1.5))
            B.ab(hs)
            SCH = (0, 2, 3); a_ = hs * ramp(t, 190.4, 191.0)                                                       # „civilians shoot“: rote Schemen in drei Fenstern
            if a_ > 0.004:
                d = B.neu()
                for k in SCH: fx, fy = F[k]; rund(d, fx + 30, fy + 34, 12, fill=RED); d.polygon(TP([(fx + 8, fy + 77), (fx + 14, fy + 52), (fx + 46, fy + 52), (fx + 52, fy + 77)]), fill=RED); d.line(TP([(fx + 34, fy + 62), (fx - 16, fy + 84)]), fill=RED, width=lw(4))
                B.ab(a_)
            so = hs * ramp(t, 190.9, 191.5); fall = ease(ramp(t, 192.6, 193.3))                                      # „German soldiers“ auf der Strasse; einer faellt
            if so > 0.004:
                d = B.neu()
                for k in range(3): flach(d, q, 112.0 + k * 70.0 + (14.0 * fall if k == 2 else 0.0), GY - (5.0 if k == 2 else 0.0) * fall, 150.0, "soldat", FG_T, kipp=(1.35 * fall if k == 2 else 0.0))
                B.ab(so)
            d = B.neu(); gez = False                                                                               # Muendungsfeuer flackert (191,4–195,4)
            for k in SCH:
                fx, fy = F[k]; bl = max(0.0, math.sin((t - 191.2) * 8.0 + k * 2.3)) ** 5 * ramp(t, 191.4, 191.6) * (1 - ramp(t, 195.0, 195.5))
                if bl > 0.05:
                    gez = True; cx, cy = fx - 22.0, fy + 87.0
                    for w_ in range(8): an = w_ * math.pi / 4 + 0.3; rr = (30.0 if w_ % 2 else 17.0) * (0.6 + 0.4 * bl); d.line(TP([(cx, cy), (cx + rr * math.cos(an), cy + rr * math.sin(an))]), fill=(*AMBER, int(255 * bl)), width=lw(3.4))
                    rund(d, cx, cy, 7, fill=(255, 244, 214, int(255 * bl))); d.line(TP([(cx - 8, cy + 4), (cx - 150, cy + 84)]), fill=(*AMBER, int(120 * bl)), width=lw(1.8))
            if gez: B.ab(hs)
            o_ = hs
            if o_ > 0.004: d = B.neu(); d.text((34 * q, 24 * q), "B E L G I U M", font=drei.font("Inter-Bold.otf", 22), fill=TEXT_DIM); B.ab(o_)
            sa = hs * ramp(t, 193.6, 194.2)                                                                        # „that's what the ropes are for“: die Schlinge davor (Bernstein = Hervorhebung)
            if sa > 0.004:
                d = B.neu(); cx = 796.0; zu_ = ease(ramp(t, 193.6, 194.6)); d.line(RD([(cx, 0), (cx, 0 + 190 * zu_)]), fill=AMBER, width=int(6 * q))
                if zu_ > 0.6:
                    for k in range(6): d.line(RD([(cx - 13, 186 + k * 12), (cx + 13, 181 + k * 12)]), fill=AMBER, width=int(6 * q))
                    d.ellipse(((cx - 56) * q, 254 * q, (cx + 56) * q, 410 * q), outline=AMBER, width=int(6 * q))
                B.ab(sa)
        rs = ramp(t, 196.0, 196.6)                                                                                 # ---- Teil 2: „doesn't even wear a uniform … he could be anybody“
        if rs > 0.004:
            AR = ("mann", "frau", "alt", "kind", "maedchen", "mann", "frau"); uni = 1 - ease(ramp(t, 197.0, 198.3)); FY = 430.0; HS = {"kind": 150.0, "maedchen": 176.0, "frau": 222.0, "alt": 226.0}
            for k, art in enumerate(AR):
                x = 450.0 + (k - 3) * 112.0 + (0 if k == 3 else 0); rot = ease(ramp(t, 199.7 + 0.08 * abs(k - 3), 200.15 + 0.08 * abs(k - 3))); col = tuple(int(a * (1 - rot) + b * rot) for a, b in zip(KREIDE, RED))
                if k == 3:                                                                                         # in der Mitte: der Feind in Uniform (rot) – die Uniform verschwindet, ein Zivilist bleibt
                    if uni > 0.004: d = B.neu(); flach(d, q, x, FY, 236.0, "soldat", RED); B.ab(rs * uni)
                    if uni < 0.996: d = B.neu(); flach(d, q, x, FY, 236.0, "mann", col); B.ab(rs * (1 - uni))
                else:
                    a_ = rs * ramp(t, 198.2 + 0.12 * abs(k - 3), 198.7 + 0.12 * abs(k - 3))
                    if a_ > 0.004: d = B.neu(); flach(d, q, x, FY, HS.get(art, 236.0), art, col); B.ab(a_)
            d = B.neu(); d.line(RD([(60, FY), (BW - 60, FY)]), fill=(128, 140, 160), width=int(2.2 * q)); B.ab(rs)
            f = drei.font("Inter-Bold.otf", 24); a1 = rs * ramp(t, 196.4, 197.0) * (1 - ramp(t, 199.5, 199.9)); a2 = rs * ramp(t, 199.8, 200.2)
            for a_, s_, cc in ((a1, "NO UNIFORM", TEXT_DIM), (a2, "ANYBODY", RED)):
                if a_ > 0.004: d = B.neu(); wd = f.getlength(s_) + 4 * q * (len(s_) - 1); xx = BW * q / 2 - wd / 2
                else: continue
                for ch in s_: d.text((xx, 452 * q), ch, font=f, fill=cc); xx += f.getlength(ch) + 4 * q
                B.ab(a_)
        mk = Image.new("L", B.im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, BW * q - 1, BH * q - 1), 26 * q, fill=255); B.im.putalpha(Image.fromarray((np.minimum(np.asarray(B.im.getchannel("A")), np.asarray(mk)) * al).astype(np.uint8)))
        ta = al * (1 - ramp(t, 194.9, 195.6))                                                                      # Gedankenblasen zu den Koepfen der Zuhoerer
        if ta > 0.004:
            for kp in self.koepfe:
                p = cam.px(kp)
                if p is None or not (0 < p[0] < 1920 and 0 < p[1] < 1080): continue
                a_ = (X0 + min(BW - 60, max(60, p[0] - X0)), Y0 + BH)
                for i, r_ in enumerate((20.0, 14.0, 9.0)): u = 0.16 + 0.27 * i; o.dot((a_[0] + (p[0] - a_[0]) * u, a_[1] + (p[1] - 16 - a_[1]) * u), r_, (20, 27, 44), 0.95 * ta, outline=AMBER)
        o.im.alpha_composite(B.im, (int(X0 * q), int(Y0 * q))); o.used = True
    def zeichnung(self, o, t, cam, st, ka, art, na):
        N, W = self.N, self.W; A = 0.0; bm = 0.0
        if st is not None: bm, A = self.karte(o, t, st, ka, art)
        frei = 1.0 if st is None else 1.0 - ramp(bm, 60.0, 400.0)
        if t < 165.0:
            hoch = 1.0 if st is None else 1.0 - ramp(bm, 500.0, 2400.0); self.regnen(o, t, hoch * (1.0 - 0.6 * na / 0.85)); KG.tafel(o, "LECHFELD", "TRAINING GROUND · OCTOBER 1914", auf(t, 153.0, 156.6))
            a = auf(t, 158.4, 161.6)
            if a > 0: m = 390 + (1020 - 390) * ease(ramp(t, 158.7, 160.8)); KG.tafel(o, "%02d:%02d" % (int(m) // 60, int(m) % 60 // 5 * 5), "ON THE MARCH SINCE 06:30", a, breite=360)
            fp = W.franz_p; KG.schild(o, (fp[0], fp[1], 2.2), "PRISONERS OF WAR", auf(t, 157.6, 160.8) * frei, 80, -80, 24, TEXT, sub="FRENCH · HELD IN THE CAMP")
            return
        KG.tafel(o, "3 DAYS", "BEFORE THEY LEAVE", auf(t, 167.9, 171.3)); KG.schild(o, (self.tisch[0] + 0.62, self.tisch[1], 1.80), "WENZL", auf(t, 170.3, 171.7) * frei, 90, -80, 26, AMBER, sub="GEWEHR 98")
        pf = N.pfarrer_ort; KG.schild(o, (pf[0], pf[1], pf[2] + 1.86), "DIVISIONAL CHAPLAIN", auf(t, 179.4, 181.6), -90, -70, 26, TEXT, sub="PROTESTANT · FIELD SERVICE"); KG.tafel(o, "“HOLY WAR”", "FROM THE FIELD SERMON", auf(t, 180.3, 182.4, 0.3), farbe=KG.ROT_T)
        a = auf(t, 185.0, 188.9)
        if a > 0.004:
            KG.tafel(o, "1 NOOSE FOR EVERY 3 MEN", "RECORDED FOR ONE COMPANY", a); KG.quelle(o, "DIARY OF AN OFFICER OF THE REGIMENT, OCTOBER 1914", a); lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; gez = False
            for j, (x, y, gl, k, hat) in enumerate(self.traeger):
                a_ = a * ramp(t, 185.8 + 0.22 * j, 186.2 + 0.22 * j) if k > 0 else a * ramp(t, 188.0, 188.4); p = cam.px((x, y, 0.78)); p2 = cam.px((x, y, 1.13))
                if a_ > 0.004 and p is not None and p2 is not None and 0 < p[0] < 1920: r_ = max(9.0, abs(p[1] - p2[1]) * 0.62); d.ellipse(((p[0] - r_) * QS, (p[1] - r_ * 1.25) * QS, (p[0] + r_) * QS, (p[1] + r_ * 1.25) * QS), outline=(*AMBER, int(235 * a_)), width=max(2, int(2.6 * QS))); gez = True
            if gez: o.im.alpha_composite(lay); o.used = True
        KG.tafel(o, "THE RUMOUR", "WHAT THE RECRUITS ARE TOLD", auf(t, 189.3, 200.6)); self.gedanke(o, t, cam)
        # das Feindbild-Zeichen: loest sich von der Tafel „Der Feind“ und setzt sich oben links fest
        stf = 2 if t < 180.3 else 3 if t < 199.9 else 4; t0 = {2: 175.6, 3: 180.3, 4: 199.9}[stf]; al = ramp(t, 174.5, 174.9) * (1 - ramp(t, 200.9, 201.4))
        if al > 0.004:
            ein = sm(174.8, 175.8, t); bp = cam.px(tuple((N.M_lehr @ np.array((-0.05, 0.0, 2.45, 1.0)))[:3])) if ein < 1.0 else None; bp = (bp[0], bp[1]) if bp is not None else (132.0, 128.0)
            feind(o, stf, max(0.0, 1 - (t - t0) / 0.6) if t >= t0 else 0.0, al, (bp[0] + (132.0 - bp[0]) * ein, bp[1] + (128.0 - bp[1]) * ein), 1.5 - 0.5 * ein)
            o.text((132, 226), {2: "LESSON", 3: "+ HOLY WAR", 4: "+ ANYBODY"}[stf], "Inter-Bold.otf", 23, TEXT_DIM if stf == 2 else RED, al * ein, "m", 3.0)
            a = al * auf(t, 175.6, 179.6, 0.4); o.text((204, 100), "THE ENEMY", "Inter-Bold.otf", 28, RED, a, "l", 3.0); o.text((206, 140), "WHAT THE MEN ARE TAUGHT TO SEE", "Inter-Medium.otf", 18, TEXT_DIM, a, "l", 1.0)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        t = t + self.A0; R = self.R; cam, st, ka, art = self.kamera(t); c = math.cos(math.radians(TLL[1])); zu = st is not None and ka >= 0.999 and st[2] * 111320.0 * c > 2.2 * RK; na = 0.0
        if t < 165.0: na = 0.85 * ease(ramp(t, 161.2, 163.2)); self.welt1(t, cam, zu, na); bloom, vig = 0.45, 0.35
        else: bloom, vig = self.welt2(t, cam, zu)
        o = Overlay(cam); self.zeichnung(o, t, cam, st, ka, art, na)
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=1.0)

if __name__ == "__main__":
    drei.run(Szene())
