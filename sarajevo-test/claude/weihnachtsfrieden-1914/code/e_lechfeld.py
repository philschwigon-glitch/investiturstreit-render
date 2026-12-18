"""Block E: Lechfeld (152,0–203,2 s der NEUEN Sprecherdatei; ab 165 s neu eingesprochen, ein Satz zu den Stricken ergaenzt). Die Kamera STEHT, solange gesprochen und
gezeigt wird. Vier Einstellungen, dazwischen drei weiche Ueberblendungen (BLENDEN, je 0,5 s, nur zwischen stehenden Bildern); in einer Einstellung nur einzelne, gerade,
langsam an- und ausrollende Fahrten mit fester Blickrichtung – nie zwei Bewegungsarten zugleich. Zeiten = Sekunden der Aufnahme (Sprechpausen gemessen). ta = t + A0.
  0  152,0–165,5  Uebergabe aus c_aufbruch: ruhende Bayernkarte (bildgleich), das Zugsymbol faehrt Muenchen -> Lechfeld (karten.zug_muenchen_lechfeld, Ankunft 154,6);
                  153,2–158,4 Kartenflug SENKRECHT (Norden oben, kein Kippen) auf die Marschkolonne im Regen (Mittlere Lagerstrasse); kurz halten; 158,8–164,4 langsam kippen
                  (89 -> 58 Grad, sonst nichts); es wird Nacht; die 40-km-Runde erscheint als eingeblendete Umgebungskarte (Weg NICHT belegt – als Massstab beschriftet).
  1  165,0–176,4  Gewehrausgabe NAH, Kamera steht (bis 169,2): der Feldwebel reicht Wenzl das Gewehr 98; 169,2–173,6 gerade Fahrt zurueck und hinauf ueber den Ausgabeplatz;
                  173,7–175,9 gerade Fahrt nach vorn auf den Unterricht zu (Tafel „Der Feind“, der Lehrende zeigt mit dem Stock und gestikuliert); das rote Zeichen loest sich
  2  175,9–203,05 Feldgottesdienst am Abend: die Kamera steht hinter dem Altar, der Divisionspfarrer spricht von ihr weg ZU den Fahnen (die Traeger halten die Stangen) und
                  dem angetretenen Viereck, hebt bei „holy war“ die Hand (bis 181,0); 181,0–185,8 gerade Fahrt zurueck und zur Seite: im Vordergrund die Strickausgabe, NAH
                  (bis 189,0): WENZL bekommt die fertige Schlinge, hebt sie vor sich und besieht sie; 189,0–191,1 gerade Fahrt zurueck und hinauf; die Kamera steht, der
                  Offizier erzaehlt; ueber den Koepfen (Wenzl und Nebenleute) das GERUECHT als gezeichnetes Gedankenbild: Haus in Belgien (189,3–197,5; waehrend des neuen Satzes
                  192,9–197,1 haengt die Schlinge gross davor), dann „no uniform … anybody“ (197,6–202,6)
  3  202,55–203,2 Bahnhof bei Nacht = erste Kamera und Nachtlicht von f_fahrt (k_v[0], Lw.licht(0.80, "tag")); Weltzeit wie dort (t - 1,6)
Kamera messen ohne Weltaufbau: Szene.bahnen(), Szene.kamera(t, teil), teile(t).
BELEGT / ANGENOMMEN: siehe e_nah.py und lechfeld.py. Zusaetzlich ANGENOMMEN: Reihenfolge und Tageszeiten der Ereignisse (sie lagen an verschiedenen Tagen), die Lage der
Schauplaetze zueinander, dass WENZL unter den Empfaengern der Stricke war (belegt ist nur: eine Kompanie des Regiments), das Bild des Geruechts (Treppengiebelhaus,
Schuetzen in den Fenstern – so wurde es den Leuten ERZAEHLT, deshalb als Gedankenbild gezeichnet).
Das rote Zeichen (Feindbild) waechst je Stufe: 2 Unterricht 174,0 · 3 „holy war“ 179,5 · 4 „anybody“ 201,5.
Kartenflug im Lagerraster: nord = -18,8 (Modell-Nord liegt 18,8 Grad OESTLICH von geographisch Nord; an Bahn und Lech geprueft)."""
import math, os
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
ZOOM, KIPP = (153.2, 158.4), (158.8, 164.4)                                                           # Kartenflug: erst senkrecht hinein, dann (nach kurzem Halt) langsam kippen
POV = (167.7, 168.3)                                                                                 # bis hier Blick ueber Wenzls Schulter (Gewehrausgabe), dann Blende in die Seitenansicht
AUSGABE0 = 163.2                                                                                     # Ablaufbeginn der Gewehrausgabe (u = t - AUSGABE0; Pruefer-Runde: 0,8 s frueher, damit Wenzl im RUHIGEN Schulterblick zufasst
                                                                                                     # (166,2–167,0, zu „the rifles they're supposed to fight with“) und der Feldwebel vor der Blende POV loslaesst; Kolben bleibt >= 8 cm ueber der Platte)
BLENDEN = [(165.0, 165.5), (175.9, 176.4), (202.55, 203.05)]                                          # weiche Ueberblendungen zwischen den vier Einstellungen (nur zwischen stehenden Bildern)
def lin(t, a, b): return min(1.0, max(0.0, (t - a) / (b - a)))
def teile(t):
    """Welche Einstellungen das Bild zur Zeit t zeigt: [(Nummer, Gewicht)]."""
    for i, (a, b) in enumerate(BLENDEN):
        if t <= a: return [(i, 1.0)]
        if t < b: w = sm(a, b, t); return [(i, 1.0 - w), (i + 1, w)]
    return [(len(BLENDEN), 1.0)]
EXAKT = True
RK, BK = 1500.0, (33000.0, 6750.0)                                                                    # Oeffnung der Karte ueber dem Lager (m), Sichtbreiten fuer die Deckkraft im Loch

def flug(ort_ll, ort, karte, unten, s, k):
    """Kartenflug wie gemein.Kartenflug.stand (gleicher Mittelpunkt und gleiche Sichtbreite von Karte und Welt), aber das Kippen der Kamera (k = 0 senkrecht mit Norden
    oben .. 1 = Pose `unten`) gibt der Aufrufer nach der ZEIT vor – so verteilt es sich ueber Sekunden statt ueber wenige Bilder. -> (Cam, (lon0, lat0, Breite Grad), Deckkraft im Loch)"""
    c = math.cos(math.radians(ort_ll[1])); b0 = karte[2] * 111320.0 * c; zt, dist, az, el, fov = unten; b1 = KG.breite_m(dist, fov); s = min(1.0, max(0.0, s)); b = math.exp(math.log(b0) + (math.log(b1) - math.log(b0)) * s); f = (b / b0) * (1.0 - s)
    lon0 = ort_ll[0] + (karte[0] - ort_ll[0]) * f; lat0 = ort_ll[1] + (karte[1] - ort_ll[1]) * f; ost = (lon0 - ort_ll[0]) * 111320.0 * c; nrd = (lat0 - ort_ll[1]) * 111320.0; a = math.radians(NORD)
    oben = np.asarray(ort, float) + np.array((ost * math.cos(a) + nrd * math.sin(a), -ost * math.sin(a) + nrd * math.cos(a), 0.0)); ziel = oben + (np.asarray(zt, float) - oben) * k
    ka = (math.log(b) - math.log(BK[1])) / (math.log(BK[0]) - math.log(BK[1])); ka = min(1.0, max(0.0, ka)); ka = ka * ka * (3 - 2 * ka)
    return Cam(tuple(ziel), KG.dist_m(b, fov), NORD + (az - NORD) * k, 89.0 + (el - 89.0) * k, fov), (tuple(karte) if s <= 0.0 and EXAKT else (lon0, lat0, b / (111320.0 * c))), ka   # s = 0: genau die ruhende Karte (Uebergabe)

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
    name = "e_lechfeld"; A0 = 152.0; DUR = 51.2; out = "e_lechfeld.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); LF.SCHREIBER_DYN = True; self.W = W = LF.Lechfeld(R); self.N = N = e_nah.Nah(W); self.K = KG.Karte1914(); self.T = TR.Transport(R); self.V = V = VL.Verladen(W, self.T)
        W.momente.aus.add("ausgabe")                                                                              # die Gewehrausgabe zeichnet diese Szene selbst (mit Schatten)
        r = np.random.default_rng(3); self.regen = np.stack([r.uniform(-300, 2020, 520), r.uniform(0, 1300, 520), r.uniform(0.5, 1.0, 520)], 1)
        self.bahnen(); S = e_nah.st_ort
        self.traeger = [(*S(e_nah.RP), 0, 0, True)] + [g_ for g_ in N.glied if g_[4] and g_[2] == 0]; self.koepfe = [(*S((121.0, 20.0 - 0.86 * k)), 1.80 if k else 1.74) for k in (0, 1, 2)]   # Wenzl und seine Nebenleute
    def bahnen(self):
        """Die Kamera, nur aus festen Orten berechnet – so laesst sie sich ohne Weltaufbau messen. Je Einstellung eine Liste von HALTEN (von, bis, Pose); zwischen zwei Halten
        laeuft EINE gerade Bewegung (trap: lange weich an- und ausrollend; optional 4. Wert = Exponent). Pose = (Auge x, y, z, Azimut, Hoehenwinkel, Bildwinkel, Abstand zum Gegenstand).
        Einstellung 1 und 2 aendern zwischen den Halten nur den Ort des Auges (Fahrt), nie die Blickrichtung."""
        gx, gy = LF.AUSG[0] + 8.0 - 0.5, LF.AUSG[1]; self.tisch = (gx, gy); ax, ay = LF.ALTAR; M = LF.MSTR; a = math.radians(NORD); dy = -452.0 + 330.0
        # Regen: die Kamera steht ueber der Kolonne (Ziel fest), 122 m suedlich des Kartenpunkts LECHFELD -> dessen Laenge/Breite fuer den Kartenflug
        self.regen_ziel = (M, -452.0, 0.0); self.regen_ll = (karten.LECHFELD[0] - dy * math.sin(a) / (111320.0 * math.cos(math.radians(karten.LECHFELD[1]))), karten.LECHFELD[1] + dy * math.cos(a) / 111320.0)
        self.unten = (self.regen_ziel, 60.0, NORD, 58.0, 36.0)
        e = Cam((gx - 0.1, gy, 1.22), 4.4, -8.0, 12.0, 34.0).eye; P = lambda x, y, z, d, az=-38.0, el=10.0: (x, y, z, az, el, 34.0, d)
        self.H = {1: [(165.0, 168.4, P(e[0], e[1], e[2], 4.4, -8.0, 12.0)), (173.6, 173.7, P(-25.5, -104.5, 5.4, 50.0, -8.0, 12.0), 1.6), (175.9, 176.4, P(-22.6, -95.5, 5.2, 45.0, -8.0, 12.0), -1.3)],
                  2: [(175.9, 181.0, P(ax + 6.7, ay - 6.6, 4.3, 12.0)), (185.8, 189.0, P(ax + 22.76, ay - 9.28, 2.17, 5.0), -1.6), (191.1, 203.05, P(ax + 25.22, ay - 12.43, 4.17, 9.0))]}
        self.auf_licht = (ax + 24.0, ay - 9.5, 3.4)
        self.ende = ((LF.BAHN + 5.95 + 8.0, 500.0, 0.0), 250.0, 262.0, 42.0, 38.0)                                  # = f_fahrt k_v[0]
        self.sonne = {1: ((-26.0, -85.0, 0.0), 90.0), 2: ((ax + 8.0, ay - 6.0, 0.0), 85.0), 3: ((LF.BAHN + 5.95, 500.0, 0.0), 220.0)}   # Schattenbereich je Einstellung (fest: kein Wandern der Schattenkarte)

    # ------------------------------------------------------------------------------------------------ Kamera
    def pose(self, teil, t):
        H = self.H[teil]
        for i, h in enumerate(H):
            a, b, p = h[:3]
            if t >= a or i == 0: q = p; continue
            # h[3] > 1: die Fahrt beginnt langsamer, < -1: sie endet langsamer (nah am Gegenstand aendert sich das Bild je Meter am staerksten)
            b0, p0 = H[i - 1][1], H[i - 1][2]; w = trap((t - b0) / (a - b0), 0.4); ex = h[3] if len(h) > 3 else 1.0; w = w ** ex if ex > 0 else 1.0 - (1.0 - w) ** -ex; q = [x + (y - x) * w for x, y in zip(p0, p)]; q[6] = math.exp(math.log(p0[6]) + (math.log(p[6]) - math.log(p0[6])) * w)
            if teil == 1 and i == 1: q[2] = p0[2] + (p[2] - p0[2]) * (1.0 - (1.0 - w) ** 3.2)                 # Runde 7d: erst ueber die Koepfe steigen, dann zurueck – sonst laeuft die marschierende Gruppe gross durchs Bild (Hast 12)
            break
        return q
    def kamera(self, t, teil):
        """-> (Cam, Kartenstand oder None, Deckkraft im Loch)."""
        if teil == 0: return flug(self.regen_ll, self.regen_ziel, karten.BAYERN, self.unten, KG.sanft(lin(t, *ZOOM)), trap(lin(t, *KIPP), 0.35))
        if teil == 3:                                                                                               # derselbe Rechenweg wie in f_fahrt (Auge -> Blick), damit das Bild auf den Bildpunkt gleich ist
            z, d, az, el, fov = self.ende; v = KG.blick(Cam(z, d, az, el, fov).eye, az, el, math.exp(math.log(d)), fov); return Cam(v[:3], v[3], v[4], v[5], v[6]), None, 0.0
        if teil == 1 and getattr(self, "pov", False):                                                               # ueber Wenzls rechte Schulter auf den Feldwebel und das Gewehr; die Kamera steht (kriecht 12 cm naeher)
            gx, gy = self.tisch; k = sm(165.0, POV[1], t); e = np.array((gx + 0.5 + 0.62 + 0.95 - 0.12 * k, gy + 0.62, 1.74)); z = np.array((gx + 0.5 - 0.45, gy - 0.06, 1.24)); d = e - z; hz = math.hypot(d[0], d[1])
            v = KG.blick(tuple(e), math.degrees(math.atan2(-d[0], -d[1])), math.degrees(math.atan2(d[2], hz)), float(np.linalg.norm(d)), 40.0); return Cam(v[:3], v[3], v[4], v[5], v[6]), None, 0.0
        p = self.pose(teil, t); v = KG.blick(p[:3], p[3], p[4], p[6], p[5]); return Cam(v[:3], v[3], v[4], v[5], v[6]), None, 0.0

    # ------------------------------------------------------------------------------------------------ Licht und Welt
    def licht2(self, t, teil):
        """Einstellung 1: Tag. 2: Abend, ab 192,5 s Daemmerung (die Sonne bleibt, wird schwaecher; die Lampen gehen an). 3: Nacht wie in f_fahrt. Liefert nacht (0..0,8)."""
        W = self.W
        if teil == 1: W.licht(0.0, "tag"); return 0.0
        if teil == 3: W.licht(0.80, "tag"); return 0.80
        k = 0.6 * sm(194.0, 202.8, t); n = 0.80 * k
        if k <= 0.0: W.licht(0.0, "abend"); return 0.0
        def env(sti): W.licht(n, sti); return dict(W.R.env), W.fogk, W.decke
        a, b = env("abend"), env("tag"); E = {q: (a[0][q] * (1 - k) + b[0][q] * k if np.isscalar(a[0][q]) else tuple(np.asarray(a[0][q], float) * (1 - k) + np.asarray(b[0][q], float) * k)) for q in a[0]}
        E["sunDir"] = a[0]["sunDir"]; E["sunCol"] = tuple(c * (1 - k) for c in a[0]["sunCol"]); W.R.env = E; W.fogk, W.decke = a[1] * (1 - k) + b[1] * k, a[2] * (1 - k) + b[2] * k; return n
    def welt1(self, t, cam, zu, na):
        R, W = self.R, self.W; W.licht(na, "regen"); W.fogk = 1.0; R.lights = []
        if zu: R.begin(cam, fog=0.0); return
        R.sonne([W.m_welt, W.m_sk, W.m_unt], center=(cam.target[0], cam.target[1], 0.0), radius=max(300.0, cam.dist * 1.5), soft=3.0, staerke=0.35)
        W.kol_gewehr = False                                                                                     # Anmarsch: die Gewehre gibt es erst im Lager (Einstellung 1)
        W.bild(cam, 84.0 + (t - 152.0), fog=0.00042 * min(1.0, 260.0 / max(cam.dist, 1.0)), nacht=na); W.kol_gewehr = True
    def welt2(self, t, cam, teil):
        R, W, N, V = self.R, self.W, self.N, self.V; n = self.licht2(t, teil); w5 = 1.0 if teil == 3 else 0.0; tf = t - 1.6 if teil == 3 else t; tw = tf + 455.4;   # tf: die Uebergabe an f_fahrt liegt seit der neuen Sprecherdatei 1,6 s spaeter (203,2)
        lf = sm(0.25, 0.80, n)
        R.lights = [(p, 13.0, (2.3 * lf, 1.65 * lf, 0.9 * lf)) for p in V.lampen] if lf > 0.004 else []
        if teil == 2: R.lights = [(self.auf_licht, 17.0, (1.15, 0.98, 0.80))] + R.lights[:3]                        # Aufhellung von der Kameraseite: die Strickausgabe steht sonst im Gegenlicht der Abendsonne
        an = teil < 3; dyn = []; sk = None
        if an:
            dyn = [N.netz("a", N.ausgabe(min(t - AUSGABE0, 11.9))), N.netz("l", N.lehrer(t - 170.0)), N.netz("p", N.pfarrer(t - 176.6)), N.netz("s", N.strickgabe(t - 185.2)), N.netz("o", N.offizier(t - 188.1))] + ([N.netz("w", N.schreiber(t - 150.0))] if drei.LOOK else [])
            sk = N.netz("m", heimat.schattenkoerper(W.leben.menschen(tw), 1.7))
        c, r = self.sonne[teil]
        R.sonne([W.m_welt, W.m_skm if an else W.m_sk, W.m_unt] + ([N.m_lehr_fest, N.m_lehr, N.m_altar, N.m_komp] if an else []) + dyn + ([sk] if sk is not None else []), center=c, radius=r, soft=0.5, staerke=1.0)
        dunst = 1.0 + float(os.environ.get("DUNST", "2.6")) * (1.0 - ramp(float(cam.eye[2]), 3.0, 12.0)) if (drei.LOOK and an) else 1.0      # Runde 9: aus Augenhoehe draengt sich das ferne Gelaende (Zaeune, Feldstreifen, Zelte) in 2–3 Bildzeilen am Horizont und flimmerte -> Dunst nimmt es weg
        W.bild(cam, tw, fog=(0.00042 + 0.00018 * w5) * min(1.0, 400.0 / max(cam.dist, 1.0)) * dunst, nacht=n, tk=60.0 + (tf - 165.0))
        if an:
            for nm in ("n", "o", "w"): m, P = W.viereck[nm]; k = len(P); R.draw(R.instances(m, np.concatenate([P[:, :2], np.zeros((k, 1)), W.var_g[:k], W.var_t[:k]], 1)))
            for m in (N.m_boden, N.m_lehr_fest, N.m_lehr, N.m_altar, N.m_komp): R.draw(m)
            for m in dyn: R.draw(m)
        V.bild(tf - 204.6 + 360.0, True); return 0.45 + 0.35 * w5, 0.35 + 0.10 * w5

    # ------------------------------------------------------------------------------------------------ gezeichnete Ebene
    def regnen(self, o, t, a):
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.regen
        y = (P[:, 1] + t * 1900.0 * P[:, 2]) % 1300.0 - 110.0; x = P[:, 0] + (y - 500.0) * 0.16
        for xx, yy, k in zip(x, y, P[:, 2]): L = 70.0 * k; d.line([(xx * QS, yy * QS), ((xx + L * 0.16) * QS, (yy + L) * QS)], fill=(205, 212, 224, int(78 * a * k)), width=max(1, int(1.6 * QS * k)))
        o.im.alpha_composite(lay); o.used = True
    def karte(self, o, t, st, ka):
        """Bayernkarte dieses Bilds (als Vektor neu gezeichnet). -> (Sichtbreite in m, Gesamtdeckkraft)"""
        c = math.cos(math.radians(TLL[1])); bm = st[2] * 111320.0 * c; A = ease(ramp(bm, RK, 1.9 * RK))
        if A <= 0.004: return bm, 0.0
        im, px = karten.bayern_bild(self.K, *st); q = px(*karten.LECHFELD); KG.karte_legen(o, im, A, (q[0], q[1], RK / bm * 1920.0, ka)); al = A * ka
        m = px(*karten.MUENCHEN); o.dot(m, 7, AMBER, al, outline=(255, 255, 255)); o.text((m[0] + 16, m[1] - 40), "MUNICH", "Inter-Bold.otf", 26, AMBER, al, "l", 2.5)
        le = al * ramp(t, 153.2, 153.8); o.dot(q, 7, AMBER, le, outline=(255, 255, 255)); o.text((q[0] - 16, q[1] - 40), "LECHFELD", "Inter-Bold.otf", 26, AMBER, le, "r", 2.5)
        karten.zug_muenchen_lechfeld(o, t, px, al)                                                                 # Gleis und Zugsymbol (gemeinsam mit c_aufbruch; Ankunft 154,6)
        return bm, A * ka
    def runde(self, o, t):
        """„… at night up to 40 km“: die Umgebungskarte mit einer 40-km-Runde als EINBLENDUNG ueber der stehenden Totale (statt eines Hinausflugs). Der Weg ist nicht belegt – Massstab."""
        a = ramp(t, 162.1, 162.8)
        if a <= 0.004: return
        F = 2.4; q = drei.QS; PW, PH, X0, Y0 = 800, 450, 1050, 96; o2 = Overlay(None); im, px = karten.bayern_bild(self.K, *REG); KG.karte_legen(o2, im, 1.0); P = lambda x, y: px(*ll(x, y))
        o2.line([P(*p) for p in LECH], (96, 132, 176), 6.0 * F, 0.8); p = P(5.9, 4.0); o2.text((p[0] + 12 * F, p[1]), "LECH", "Inter-Bold.otf", int(20 * F), (96, 132, 176), 0.9)
        for nm, x, y, haupt in ORTE:
            p = P(x, y); o2.dot(p, (9 if haupt else 6) * F, AMBER if haupt else TEXT_DIM, 1.0, outline=(255, 255, 255) if haupt else None); li = x < -3; gr = int((22 if haupt else 19) * F)
            o2.text((p[0] + (-16 if li else 16) * F, p[1] - gr * 0.62), nm, "Inter-Bold.otf", gr, AMBER if haupt else TEXT_DIM, 1.0, "r" if li else "l", 1.0)
        u = ease(ramp(t, 162.9, 164.9)); KG.weg(o2, [P(*p) for p in RUNDE], u, AMBER, 1.0, 4.0 * F)
        k = o2.im.resize((PW * q, PH * q), Image.LANCZOS); mk = Image.new("L", k.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, PW * q - 1, PH * q - 1), 14 * q, fill=int(255 * a)); k.putalpha(mk)
        o.plate((X0 - 5, Y0 - 5, X0 + PW + 5, Y0 + PH + 5), a, radius=18); o.im.alpha_composite(k, (X0 * q, Y0 * q)); o.used = True
        o.text((X0 + 4, Y0 + PH + 22), "%d KM" % round(40 * u), "Inter-Bold.otf", 84, TEXT, a); o.text((X0 + 300, Y0 + PH + 44), "ONE NIGHT MARCH", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5); o.text((X0 + 300, Y0 + PH + 82), "ROUTE NOT RECORDED · SHOWN FOR SCALE", "Inter-Bold.otf", 17, TEXT_DIM, a, "l", 1.0)
    def gedanke(self, o, t, cam, blasen):
        """Das Geruecht als Gedankenbild ueber den Koepfen der Zuhoerer (190,1–201,0; die Zuhoerer bleiben darunter im Bild): flach gezeichnet, Rot = Feindbild. Es wird den Leuten ERZAEHLT – deshalb kein Modell."""
        al = ramp(t, 189.3, 189.9) * (1 - ramp(t, 202.15, 202.6))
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
        hs = ramp(t, 189.3, 189.9) * (1 - ramp(t, 197.2, 197.8)); GY = 452.0; ZF = 1.2                             # ---- Teil 1: Haus in Belgien, Schuesse aus den Fenstern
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
            SCH = (0, 2, 3); a_ = hs * ramp(t, 190.1, 190.6)                                                       # „civilians shoot“: rote Schemen in drei Fenstern
            if a_ > 0.004:
                d = B.neu()
                for k in SCH: fx, fy = F[k]; rund(d, fx + 30, fy + 34, 12, fill=RED); d.polygon(TP([(fx + 8, fy + 77), (fx + 14, fy + 52), (fx + 46, fy + 52), (fx + 52, fy + 77)]), fill=RED); d.line(TP([(fx + 34, fy + 62), (fx - 16, fy + 84)]), fill=RED, width=lw(4))
                B.ab(a_)
            so = hs * ramp(t, 190.4, 191.0); fall = ease(ramp(t, 191.8, 192.5))                                      # „German soldiers“ auf der Strasse; einer faellt
            if so > 0.004:
                d = B.neu()
                for k in range(3): flach(d, q, 112.0 + k * 70.0 + (14.0 * fall if k == 2 else 0.0), GY - (5.0 if k == 2 else 0.0) * fall, 150.0, "soldat", FG_T, kipp=(1.35 * fall if k == 2 else 0.0))
                B.ab(so)
            d = B.neu(); gez = False                                                                               # Muendungsfeuer flackert (191,4–195,4)
            for k in SCH:
                fx, fy = F[k]; bl = max(0.0, math.sin((t - 191.2) * 8.0 + k * 2.3)) ** 5 * ramp(t, 190.8, 191.0) * (1 - ramp(t, 193.6, 194.1))
                if bl > 0.05:
                    gez = True; cx, cy = fx - 22.0, fy + 87.0
                    for w_ in range(8): an = w_ * math.pi / 4 + 0.3; rr = (30.0 if w_ % 2 else 17.0) * (0.6 + 0.4 * bl); d.line(TP([(cx, cy), (cx + rr * math.cos(an), cy + rr * math.sin(an))]), fill=(*AMBER, int(255 * bl)), width=lw(3.4))
                    rund(d, cx, cy, 7, fill=(255, 244, 214, int(255 * bl))); d.line(TP([(cx - 8, cy + 4), (cx - 150, cy + 84)]), fill=(*AMBER, int(120 * bl)), width=lw(1.8))
            if gez: B.ab(hs)
            o_ = hs
            if o_ > 0.004: d = B.neu(); d.text((34 * q, 24 * q), "B E L G I U M", font=drei.font("Inter-Bold.otf", 22), fill=TEXT_DIM); B.ab(o_)
            sa = hs * ramp(t, 193.0, 193.6)                                                                        # „that's what the ropes are for“: die Schlinge davor (Bernstein = Hervorhebung)
            if sa > 0.004:
                d = B.neu(); cx = 796.0; zu_ = ease(ramp(t, 193.0, 194.0)); d.line(RD([(cx, 0), (cx, 0 + 190 * zu_)]), fill=AMBER, width=int(6 * q))
                if zu_ > 0.6:
                    for k in range(6): d.line(RD([(cx - 13, 186 + k * 12), (cx + 13, 181 + k * 12)]), fill=AMBER, width=int(6 * q))
                    d.ellipse(((cx - 56) * q, 254 * q, (cx + 56) * q, 410 * q), outline=AMBER, width=int(6 * q))
                B.ab(sa)
        rs = ramp(t, 197.6, 198.2)                                                                                 # ---- Teil 2: „doesn't even wear a uniform … he could be anybody“
        if rs > 0.004:
            AR = ("mann", "frau", "alt", "kind", "maedchen", "mann", "frau"); uni = 1 - ease(ramp(t, 198.6, 199.9)); FY = 430.0; HS = {"kind": 150.0, "maedchen": 176.0, "frau": 222.0, "alt": 226.0}
            for k, art in enumerate(AR):
                x = 450.0 + (k - 3) * 112.0 + (0 if k == 3 else 0); rot = ease(ramp(t, 201.3 + 0.08 * abs(k - 3), 201.75 + 0.08 * abs(k - 3))); col = tuple(int(a * (1 - rot) + b * rot) for a, b in zip(KREIDE, RED))
                if k == 3:                                                                                         # in der Mitte: der Feind in Uniform (rot) – die Uniform verschwindet, ein Zivilist bleibt
                    if uni > 0.004: d = B.neu(); flach(d, q, x, FY, 236.0, "soldat", RED); B.ab(rs * uni)
                    if uni < 0.996: d = B.neu(); flach(d, q, x, FY, 236.0, "mann", col); B.ab(rs * (1 - uni))
                else:
                    a_ = rs * ramp(t, 199.8 + 0.12 * abs(k - 3), 200.3 + 0.12 * abs(k - 3))
                    if a_ > 0.004: d = B.neu(); flach(d, q, x, FY, HS.get(art, 236.0), art, col); B.ab(a_)
            d = B.neu(); d.line(RD([(60, FY), (BW - 60, FY)]), fill=(128, 140, 160), width=int(2.2 * q)); B.ab(rs)
            f = drei.font("Inter-Bold.otf", 24); a1 = rs * ramp(t, 198.0, 198.6) * (1 - ramp(t, 201.1, 201.5)); a2 = rs * ramp(t, 201.4, 201.8)
            for a_, s_, cc in ((a1, "NO UNIFORM", TEXT_DIM), (a2, "ANYBODY", RED)):
                if a_ > 0.004: d = B.neu(); wd = f.getlength(s_) + 4 * q * (len(s_) - 1); xx = BW * q / 2 - wd / 2
                else: continue
                for ch in s_: d.text((xx, 452 * q), ch, font=f, fill=cc); xx += f.getlength(ch) + 4 * q
                B.ab(a_)
        mk = Image.new("L", B.im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, BW * q - 1, BH * q - 1), 26 * q, fill=255); B.im.putalpha(Image.fromarray((np.minimum(np.asarray(B.im.getchannel("A")), np.asarray(mk)) * al).astype(np.uint8)))
        if blasen and al > 0.004:                                                                                  # Gedankenblasen zu den Koepfen der Zuhoerer
            for kp in self.koepfe:
                p = cam.px(kp)
                if p is None or not (0 < p[0] < 1920 and Y0 + BH + 40 < p[1] < 1080): continue
                a_ = (X0 + min(BW - 60, max(60, p[0] - X0)), Y0 + BH)
                for i, r_ in enumerate((20.0, 14.0, 9.0)): u = 0.16 + 0.27 * i; o.dot((a_[0] + (p[0] - a_[0]) * u, a_[1] + (p[1] - 16 - a_[1]) * u), r_, (20, 27, 44), 0.95 * al, outline=AMBER)
        o.im.alpha_composite(B.im, (int(X0 * q), int(Y0 * q))); o.used = True
    def zeichnung(self, o, t, cam, st, ka, teil, na):
        N, W = self.N, self.W
        if teil == 0:
            bm, A = self.karte(o, t, st, ka); hoch = 1.0 - ramp(bm, 500.0, 2400.0); self.regnen(o, t, hoch * (1.0 - 0.6 * na / 0.85)); KG.tafel(o, "LECHFELD", "TRAINING GROUND · OCTOBER 1914", auf(t, 153.0, 156.6))
            a = auf(t, 158.4, 161.6)
            if a > 0: m = 390 + (1020 - 390) * ease(ramp(t, 158.7, 160.8)); KG.tafel(o, "%02d:%02d" % (int(m) // 60, int(m) % 60 // 5 * 5), "ON THE MARCH SINCE 06:30", a, breite=360)
            self.runde(o, t); return
        if teil == 1: KG.schild(o, (self.tisch[0] + 0.62, self.tisch[1], 1.28), "WENZL", auf(t, 167.4, 169.9), 110, -150, 26, AMBER, sub="GEWEHR 98")
        KG.tafel(o, "3 DAYS", "BEFORE THEY LEAVE", auf(t, 167.4, 170.6))
        if teil == 2: pf = N.pfarrer_ort; KG.schild(o, (pf[0], pf[1], pf[2] + 1.86), "DIVISIONAL CHAPLAIN", auf(t, 177.6, 180.6), -70, -200, 26, TEXT, sub="PROTESTANT · FIELD SERVICE")
        if teil == 2: wp = e_nah.st_ort(e_nah.RP); KG.schild(o, (wp[0], wp[1], 1.25), "WENZL", auf(t, 186.6, 188.9), -150, -170, 26, AMBER)
        KG.tafel(o, "“HOLY WAR”", "FROM THE FIELD SERMON", auf(t, 179.4, 181.4, 0.3), farbe=KG.ROT_T)
        if teil == 2 and drei.LOOK:                                                                              # Runde 7e (Wunsch): Sprechblase am Pfarrer – Kreuz mit Ausrufezeichen = die Predigt vom „heiligen Krieg“ (Bildzeichen, kein erfundener Wortlaut)
            import blase
            if "kreuzruf" not in blase.EXTRA:                                                                    # Runde 9 (Rueckfrage des Nutzers): das Schwert las sich als umgedrehtes Kreuz -> EIN Kreuz und ein rotes Ausrufezeichen (er ruft es aus)
                def _ks(d, P, linie, s):
                    w = max(2, int(s * 0.26)); linie([(-0.42, -0.88), (-0.42, 0.88)], blase.TINTE, w); linie([(-0.92, -0.34), (0.08, -0.34)], blase.TINTE, w)
                    linie([(0.72, -0.86), (0.72, 0.28)], blase.ROT, int(w * 1.15)); linie([(0.72, 0.78), (0.72, 0.80)], blase.ROT, int(w * 1.3))
                blase.EXTRA["kreuzruf"] = _ks
            pf = N.pfarrer_ort; blase.zeichne(o, cam, (pf[0], pf[1], pf[2] + 1.92), "kreuzruf", drei.pulse(t, 180.5, 183.4, 0.3, 0.4), "r", 1.5)
        a = auf(t, 184.6, 188.6)
        if a > 0.004:
            KG.tafel(o, "1 NOOSE FOR EVERY 3 MEN", "RECORDED FOR ONE COMPANY", a); KG.quelle(o, "DIARY OF AN OFFICER OF THE REGIMENT, OCTOBER 1914", a); lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; gez = False
            for j, (x, y, gl, k, hat) in enumerate(self.traeger if teil == 2 else ()):
                a_ = a * ramp(t, 186.0 + 0.22 * j, 186.4 + 0.22 * j) if k > 0 else a * ramp(t, 187.9, 188.3); p = cam.px((x, y, 0.78)); p2 = cam.px((x, y, 1.13))
                if a_ > 0.004 and p is not None and p2 is not None and 0 < p[0] < 1920: r_ = max(9.0, abs(p[1] - p2[1]) * 0.62); d.ellipse(((p[0] - r_) * QS, (p[1] - r_ * 1.25) * QS, (p[0] + r_) * QS, (p[1] + r_ * 1.25) * QS), outline=(*AMBER, int(235 * a_)), width=max(2, int(2.6 * QS))); gez = True
            if gez: o.im.alpha_composite(lay); o.used = True
        KG.tafel(o, "THE RUMOUR", "WHAT THE RECRUITS ARE TOLD", auf(t, 189.2, 202.2)); self.gedanke(o, t, cam, teil == 2)
        # das Feindbild-Zeichen: loest sich von der Tafel „Der Feind“ und setzt sich oben links fest
        stf = 2 if t < 179.5 else 3 if t < 201.5 else 4; t0 = {2: 175.0, 3: 179.5, 4: 201.5}[stf]; al = ramp(t, 173.9, 174.3) * (1 - ramp(t, 202.5, 203.0))
        if al > 0.004:
            ein = sm(174.2, 175.3, t); bp = cam.px(tuple((N.M_lehr @ np.array((-0.05, 0.0, 2.45, 1.0)))[:3])) if ein < 1.0 and teil == 1 else None; bp = (bp[0], bp[1]) if bp is not None else (132.0, 128.0)
            feind(o, stf, max(0.0, 1 - (t - t0) / 0.6) if t >= t0 else 0.0, al, (bp[0] + (132.0 - bp[0]) * ein, bp[1] + (128.0 - bp[1]) * ein), 1.5 - 0.5 * ein)
            o.text((132, 226), {2: "LESSON", 3: "+ HOLY WAR", 4: "+ ANYBODY"}[stf], "Inter-Bold.otf", 23, TEXT_DIM if stf == 2 else RED, al * ein, "m", 3.0)
            a = al * auf(t, 175.2, 179.0, 0.4); o.text((204, 100), "THE ENEMY", "Inter-Bold.otf", 28, RED, a, "l", 3.0); o.text((206, 140), "WHAT THE MEN ARE TAUGHT TO SEE", "Inter-Medium.otf", 18, TEXT_DIM, a, "l", 1.0)

    # ------------------------------------------------------------------------------------------------ Bild
    def bild(self, t, teil):
        R = self.R; cam, st, ka = self.kamera(t, teil); na = 0.0
        lup = None
        if teil == 0: zu = ka >= 0.999 and st[2] * 111320.0 * math.cos(math.radians(TLL[1])) > 2.2 * RK; na = 0.85 * ease(ramp(t, 161.2, 163.2)); self.welt1(t, cam, zu, na); bloom, vig = 0.45, 0.35
        else:
            lup = None
            if drei.LOOK and teil == 1 and 172.2 < t < 175.9 and not getattr(self, "pov", False):                    # Runde 7e (Wunsch): zum Satz ueber das Feindbild eine Lupe auf den Lehrenden mit dem Zeigestock an der Tafel
                N = self.N; pl = (N.M_lehr @ np.array((-0.2, -0.95, 0.0, 1.0)))[:3]; lc = KG.lupencam(tuple(pl), 330.0, 6.0, 12.5, 1.8, 30.0)
                b_, v_ = self.welt2(t, lc, 1); li = Image.fromarray(R.end(None, bloom=b_, thr=1.0, vig=0.0, fade=1.0)); lw, lh = li.size; lup = li.crop(((lw - lh) // 2, 0, (lw + lh) // 2, lh))
            bloom, vig = self.welt2(t, cam, teil)
        o = Overlay(cam); self.zeichnung(o, t, cam, st, ka, teil, na)
        if teil == 1 and lup is not None:
            e_ = sm(172.3, 173.1, t) * (1 - sm(175.2, 175.8, t)); an = cam.px(tuple((self.N.M_lehr @ np.array((-0.05, 0.0, 2.1, 1.0)))[:3]))
            if an is not None and e_ > 0.004:
                for t0_ in (172.4, 173.3, 174.2): KG.ankunft(o, (an[0], an[1]), t, t0_, RED, 0.9, 54.0)                   # die Tafel „Der Feind“ leuchtet auf (drei Ringwellen)
                KG.lupe(o, lup, (540.0, 420.0) if drei.LOOK else (410.0, 560.0), 236.0, anker=(an[0], an[1]), col=RED, titel="THE LESSON", unter="WHO THE ENEMY IS", seite="r", ein=e_)   # Runde 9: weit links, die Tafel in der Ferne bleibt frei; Runde 12 (Nutzer 2:52): hoeher und mittiger
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=1.0)
    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0; return lageplan.drauf(im, "lechfeld", ramp(ta, 158.4, 159.4) * (1 - ramp(ta, 161.6, 162.2)) + ramp(ta, 165.6, 166.2) * (1 - ramp(ta, 170.0, 170.8)), ta, "ru", unter="OCTOBER 1914")   # weg, solange die 40-km-Karte steht
    def _frame(self, t):
        t = t + self.A0; T = teile(t); wp = 1.0 - sm(POV[0], POV[1], t)                                        # Einstellung 1 beginnt ueber Wenzls Schulter (Rueckmeldung: der Zuschauer soll MIT Wenzl sein), dann weiche Blende in die Seitenansicht
        def B(k):
            if k != 1 or wp <= 0.0: self.pov = False; return self.bild(t, k)
            self.pov = True; a = self.bild(t, k); self.pov = False
            return a if wp >= 1.0 else np.clip(a.astype(np.float32) * wp + self.bild(t, k).astype(np.float32) * (1 - wp) + 0.5, 0, 255).astype(np.uint8)
        if len(T) == 1: return B(T[0][0])
        return np.clip(sum(B(k).astype(np.float32) * w for k, w in T) + 0.5, 0, 255).astype(np.uint8)   # weiche Ueberblendung zweier stehender Einstellungen

if __name__ == "__main__":
    drei.run(Szene())
