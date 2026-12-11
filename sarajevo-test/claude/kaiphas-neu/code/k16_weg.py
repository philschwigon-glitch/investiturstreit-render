"""k16 – Freitag, kurz vor neun: der Weg hinaus (20:22,6–21:15,6). "In paintings it's a long road up a mountain. On the map it's 350 metres."
Vom Platz vor dem Palast nach Norden, ein paar Gassen bis zum naechsten Tor der Stadtmauer (Gennath-Tor). Er soll den Querbalken selbst tragen;
nach der Geisselung kann er nicht. Am Tor greifen die Soldaten einen Mann, der vom Feld hereinkommt: Simon, ein Pilger aus Kyrene in
Nordafrika (Mk 15,21). Gleich vor dem Tor liegt Golgatha: kein Berg, ein alter Steinbruch direkt an der Strasse – mit Absicht: Rom kreuzigt, wo
alle vorbeimuessen (Ps.-Quintilian, Decl. 274). Unter der heutigen Kirche fanden Archaeologen genau das: Steinbruch, Felsgraeber, Spuren eines Gartens.
ANFANG: exakt K_15_16 = (Mitte PALAST_PLATZ, Platzhoehe + 10; 420 m, az 200, el 42, fov 36), Sonne (108, 36) wie k15-Ende: der Gefangene im eigenen
        Gewand (Flecken am Ruecken, Dornenkranz, gebunden) auf der Terrasse westlich neben dem Richterstuhl (x1 + 4,45 / yT + 5,5), 1,9 m/s nach
        Norden, ein Soldat 1,4 m vor ihm, drei hinter ihm (1,4 / 2,8 / 4,2 m); Richterstuhl leer. Keine Blende.
ENDE:   exakt K17.K_16_17 (von Suedosten auf Stufen und Felsbank, 72 m), Sonne (112, 38), keine Blende. Alles auf Golgatha zeichnet
        k17.aufstellung(ta, …) – dieselbe Funktion wie in k17, also derselbe Stand bei 1275,6: die beiden anderen haengen schon (im Zeitraffer
        1263–1268 aufgerichtet), er liegt auf dem Kreuz, ein Soldat nagelt, zwei halten; die uebrigen Soldaten und die Zuschauer auf ihren Plaetzen.
5. RUNDE: (1) drei selbst gezeichnete Bildtafeln (langer Weg bergauf, Kreuztraeger, Gipfel) 1223,5–1227,0, dann die Karte mit der Messlinie.
        (2) der ganze Zug: Centurio, drei Vierergruppen, drei Verurteilte, Simon, dahinter die Menge mit klagenden Frauen; Schaulustige an
        beiden Seiten der Gassen und dicht am Tor. (3) keine Klotzfiguren mehr; die Platten des Platzes vor dem Tor sind glatte Baender.
QUELLEN / ANNAHMEN (im Bild als "assumed"/"schematic" gekennzeichnet, wo es darauf ankommt):
  - Wer ging mit: Hinrichtungskommando unter einem Centurio (Mk 15,39.44 f.), je Verurteiltem vier Soldaten (Joh 19,23; Apg 12,4 "Quaternio") –
    dass auch die beiden anderen je vier Bewacher hatten, ist ANNAHME (zusammen zwoelf und der Centurio). Zwei andere werden mit ihm
    hinausgefuehrt (Lk 23,32). "Es folgte ihm eine grosse Volksmenge und Frauen, die klagten" (Lk 23,27): Zahl im Bild frei (17 im Zug, rund
    170 am Rand). Auf Daechern zeigt das Bild niemanden.
  - Er traegt wieder sein eigenes Gewand (Mk 15,20), mit Flecken am Ruecken; der Dornenkranz auf dem Weg ist Annahme (Mk 15,17 nennt ihn nur
    bei der Verspottung). Figur aus k15 (K15.jesus).
  - Der Weg ist nicht ueberliefert. Im Modell: Nordtreppe der Terrasse – am Palast entlang nach Norden – die Ost-West-Strasse – ein kleiner
    Platz vor dem Tor – Gennath-Tor – Strasse nach Norden – Trampelpfad zum Fels – Stufen an der Suedflanke (k17). Der Sprecher nennt 350 m:
    so weit ist es in der Luftlinie vom Platz bis zum Felsen (im Bild als Messlinie).
  - Gennath-Tor (Josephus, Bell. 5.146) als "naechstes Tor": Lage im Modell angenommen.
  - Querbalken (patibulum): bei roemischen Kreuzigungen ueblich (Plautus; Seneca), fuer diesen Fall nicht gesagt. Die Pfaehle liegen oben bereit
    (k17: Ablauf angenommen). Simon traegt den Balken HINTER ihm (Lk 23,26); Aussehen und Ort des Zugriffs frei gestaltet.
  - Bildtafeln: eigene Zeichnung im Stil spaetmittelalterlicher Tafelbilder (keine Wiedergabe eines bestimmten Werks).
  - Umriss der heutigen Grabeskirche: schematisch (Rotunde ueber dem Grab, Langbau ueber dem Felsen), nicht massstaeblich vermessen.
python3 code/k16_weg.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import Rahmen
import innen
import k_gemein as KG
import k15_urteil as K15                     # dieselben Figuren wie am Ende von k15 (Soldat, Gefangener)
import k17_golgatha as K17                   # Schlussbild = Anfang von k17: die ganze Aufstellung von dort

A0, A1 = 1222.6, 1275.6      # TONSPUR (quellen/wortzeiten-900-1777s.json): "In paintings …" 1223,0 – "… the traces of a garden." 1275,3 ("Nine o'clock" 1275,9 = k17)
BERN = (1.0, 0.72, 0.27); ROT = K15.ROT; HOLZ = K17.HOLZ
_PM = ((stadt.PALAST_PLATZ[0] + stadt.PALAST_PLATZ[2]) / 2, (stadt.PALAST_PLATZ[1] + stadt.PALAST_PLATZ[3]) / 2)
GOL = stadt.GOLGATHA
V_ZUG = getattr(K15, "V_ZUG", 1.9)       # Tempo des Zugs auf der Terrasse (wie k15)
T_K15 = 1223.5                           # bis hierher das Bild von k15 (Ende k15 = Anfang k16); der Wechsel liegt unter den Bildtafeln
T_BILD0, T_BILD1 = 1223.0, 1227.0        # die Bildtafeln ("In paintings it's a long road up a mountain" 1223,0–1226,9)
T_RAFF0, T_RAFF1 = 1225.2, 1233.2        # Zeitraffer 1: Platz – Gassen – vor das Tor
T_HALT = 1239.6                          # "after the flogging he can't"
T_KNIE = 1240.3
T_GRIFF = 1243.2                         # "grab a man"
T_HEBT = 1247.0                          # "force him to carry it"
T_AUF = 1247.7
T_LOS = 1249.6
T_RAFF2, T_RAFF3 = 1254.4, 1267.6        # Zeitraffer 2: durch das Tor – die Strasse – zum Steinbruch
T_AN = 1272.4                            # er steht oben auf der Felsbank
def sonne(ta): return float(np.interp(ta, [A0, A1], [108.0, 112.0])), float(np.interp(ta, [A0, A1], [36.0, 38.0]))


def glatt_s(keys, ta, b=0.4):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def _cum(P): P = np.asarray(P, float); return np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))])

def quer_max(G, P, hw, n=5):
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    return np.max(np.stack([G.h(P[:, 0] + nrm[:, 0] * q, P[:, 1] + nrm[:, 1] * q) for q in np.linspace(-hw, hw, n)], 0), 0)

def band_glatt(g, P, Z, hw, col, tief=6.0):
    """Gepflasterter Streifen als GLATTES Band (keine einzelnen Platten mehr: die ebenen Platten standen am Hang als Stufen und Faecher)."""
    P = np.asarray(P, float); Z = np.asarray(Z, float); hw = np.broadcast_to(np.asarray(hw, float), (len(P),)); d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1); A = np.column_stack([P + nrm * hw[:, None], Z]); B = np.column_stack([P - nrm * hw[:, None], Z]); U = np.array([0, 0, tief]); Q = []
    for i in range(len(P) - 1): Q += [[B[i], B[i + 1], A[i + 1], A[i]], [A[i] - U, A[i], A[i + 1], A[i + 1] - U], [B[i + 1] - U, B[i + 1], B[i], B[i] - U]]
    g.quads(np.array(Q), tuple(float(c) for c in col))


# ------------------------------------------------------------------------------------------------ Figuren
def jesus_balken(walk=None):
    """Der Verurteilte traegt den Querbalken (patibulum) quer ueber beiden Schultern, die Arme darueber gehakt; gebeugt, langsam. Eigenes Gewand
    mit dunklen Flecken am Ruecken, Dornenkranz (wie am Ende von k15)."""
    j = K15.jesus_weg(walk, gebunden=False, reach=((-0.02, 0.60, 1.43), (-0.02, -0.60, 1.43)), lean=0.30, nod=0.28, tempo="schleichen" if walk is not None else "walk")
    a, b = np.asarray(j.hands[0], float), np.asarray(j.hands[1], float); m = (a + b) / 2; d = (a - b) / max(float(np.linalg.norm(a - b)), 1e-6)
    off = np.array([-0.075, 0.0, 0.035]); innen.limb(j, m + off - d * 0.93, m + off + d * 0.93, 0.085, 0.085, HOLZ, 4); return j

def traeger(i, walk=None):
    """Einer der beiden anderen Verurteilten (Lk 23,32): dunkles, kurzes Arbeitsgewand, der Balken ueber den Schultern."""
    j = KG.gewandfigur(1.70 + 0.03 * i, ((0.50, 0.44, 0.36), (0.44, 0.40, 0.36))[i], kopf=None, bart=KG.bartfarbe(3 + 5 * i), haar=((0.14, 0.11, 0.09), (0.30, 0.22, 0.15))[i], walk=walk,
                       reach=((-0.02, 0.60, 1.42), (-0.02, -0.60, 1.42)), lean=0.20, nod=0.20, guertel=(0.30, 0.24, 0.16))
    a, b = np.asarray(j.hands[0], float), np.asarray(j.hands[1], float); m = (a + b) / 2; d = (a - b) / max(float(np.linalg.norm(a - b)), 1e-6)
    off = np.array([-0.075, 0.0, 0.035]); innen.limb(j, m + off - d * 0.93, m + off + d * 0.93, 0.085, 0.085, HOLZ, 4); return j

simon = K17.simon
def sold(walk=None, waffen=True, **kw): return KG.soldat_figur(walk=walk, fern=True, speer=waffen, schild=waffen, **kw)


# ------------------------------------------------------------------------------------------------ die Bildtafeln (eigene Zeichnung)
def _tafelbild(k, w=500, h=640):
    """Stilisierte Tafel im Stil alter Tafelbilder, nur aus Flaechen: 0 = der lange Weg den Berg hinauf, 1 = der Kreuztraeger im Zug, 2 = der Gipfel."""
    S = 2 * drei.QS; W_, H_ = w * S, h * S; im = Image.new("RGB", (W_, H_)); d = ImageDraw.Draw(im); r = np.random.default_rng(160 + k)
    P = lambda pts: [(x * W_, y * H_) for x, y in pts]
    for y in range(H_):                                                                               # Goldgrund, nach unten heller
        u = y / H_; d.line([(0, y), (W_, y)], fill=(int(196 + 40 * u), int(150 + 50 * u), int(58 + 60 * u)))
    def figur(x, y, s, kleid, kopf=(222, 184, 150), nimbus=False, helm=False, lanze=False, beuge=0.0):
        """Kleine Gestalt: Gewand als Trapez, Kopf als Kreis (x, y = Fusspunkt, s = Hoehe in Bildanteilen)."""
        hx = x + beuge * s * 0.45; d.polygon(P([(x - s * 0.17, y), (x + s * 0.17, y), (hx + s * 0.10, y - s * 0.76), (hx - s * 0.10, y - s * 0.76)]), fill=kleid)
        d.polygon(P([(x - s * 0.17, y), (x - s * 0.02, y), (hx - s * 0.02, y - s * 0.74), (hx - s * 0.10, y - s * 0.76)]), fill=tuple(int(c * 0.78) for c in kleid))
        cx, cy, rr = (hx + beuge * s * 0.1) * W_, (y - s * 0.87) * H_, s * 0.115 * H_
        if nimbus: d.ellipse((cx - rr * 1.9, cy - rr * 1.9, cx + rr * 1.9, cy + rr * 1.9), fill=(238, 200, 96), outline=(150, 104, 40), width=max(1, S))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=kopf)
        if helm: d.pieslice((cx - rr * 1.15, cy - rr * 1.25, cx + rr * 1.15, cy + rr * 0.9), 180, 360, fill=(120, 124, 132))
        if lanze: d.line([((x + s * 0.24) * W_, y * H_), ((x + s * 0.24) * W_, (y - s * 1.5) * H_)], fill=(70, 52, 36), width=max(1, int(S * 1.2)))
    def kreuz(x, y, s, col=(58, 40, 28), schraeg=0.0):
        d.line(P([(x, y), (x + schraeg * s, y - s)]), fill=col, width=max(2, int(s * W_ * 0.085))); d.line(P([(x + schraeg * s * 0.75 - s * 0.30, y - s * 0.75), (x + schraeg * s * 0.75 + s * 0.30, y - s * 0.75)]), fill=col, width=max(2, int(s * W_ * 0.085)))
    ROBE = [(150, 52, 44), (44, 70, 120), (198, 160, 72), (70, 104, 74), (122, 74, 120), (206, 190, 160), (96, 60, 40)]
    if k == 0:
        d.polygon(P([(0, 0.52), (0.20, 0.40), (0.42, 0.50), (0.60, 0.36), (1, 0.50), (1, 1), (0, 1)]), fill=(104, 132, 150))                       # ferne blaue Berge
        d.polygon(P([(0.10, 1), (0.30, 0.62), (0.52, 0.30), (0.66, 0.13), (0.80, 0.10), (0.92, 0.30), (1, 0.52), (1, 1)]), fill=(96, 118, 70))     # der Berg
        d.polygon(P([(0.52, 0.30), (0.66, 0.13), (0.80, 0.10), (0.74, 0.34), (0.60, 0.60), (0.40, 1), (0.10, 1), (0.30, 0.62)]), fill=(120, 138, 80))
        d.polygon(P([(0, 0.78), (0.36, 0.74), (0.36, 1), (0, 1)]), fill=(190, 170, 130))                                                            # die Stadt unten links: Mauer, Tuerme, Tor
        for x0 in (0.02, 0.16, 0.30): d.rectangle((x0 * W_, 0.66 * H_, (x0 + 0.07) * W_, 0.80 * H_), fill=(204, 184, 142)); d.polygon(P([(x0 - 0.01, 0.66), (x0 + 0.035, 0.60), (x0 + 0.08, 0.66)]), fill=(150, 62, 46))
        d.pieslice((0.225 * W_, 0.82 * H_, 0.295 * W_, 0.94 * H_), 180, 360, fill=(60, 44, 34)); d.rectangle((0.225 * W_, 0.88 * H_, 0.295 * W_, H_), fill=(60, 44, 34))
        T_ = np.linspace(0, 1, 160); wx = 0.26 + 0.50 * T_ + 0.20 * np.sin(T_ * 3.6 * math.pi) * (1 - T_) ** 0.7; wy = 0.97 - 0.80 * T_ ** 0.92                # der lange Weg: Serpentinen
        for i in range(len(T_) - 1): d.line([(wx[i] * W_, wy[i] * H_), (wx[i + 1] * W_, wy[i + 1] * H_)], fill=(214, 190, 136), width=int((0.050 - 0.030 * T_[i]) * W_))
        for j, t in enumerate(np.linspace(0.06, 0.86, 26)):                                                                                           # der Zug, klein
            i = int(t * 159); s = 0.075 - 0.038 * t; figur(wx[i] + 0.012 * math.sin(j * 2.4), wy[i] + 0.004, s, ROBE[j % 7], helm=j % 5 == 1, lanze=j % 5 == 1, nimbus=j == 13)
            if j == 13: kreuz(wx[i] + 0.03, wy[i] - s * 0.35, s * 1.2, schraeg=-0.7)
        for x0, s in ((0.70, 0.055), (0.755, 0.07), (0.81, 0.055)): kreuz(x0, 0.115, s)
    elif k == 1:
        d.polygon(P([(0, 0.46), (0.30, 0.36), (0.62, 0.44), (1, 0.30), (1, 1), (0, 1)]), fill=(110, 130, 84)); d.polygon(P([(0, 0.70), (1, 0.52), (1, 1), (0, 1)]), fill=(196, 172, 122))   # Hang und Weg
        for j in range(9): figur(0.06 + 0.115 * j + 0.02 * math.sin(j * 3.1), 0.60 - 0.018 * j + 0.015 * math.cos(j * 1.7), 0.30, ROBE[(j * 3 + 1) % 7], helm=j % 3 == 0, lanze=j % 3 == 0)   # hintere Reihe
        figur(0.18, 0.84, 0.40, ROBE[1], kopf=(226, 190, 160)); figur(0.07, 0.88, 0.38, ROBE[4], kopf=(226, 190, 160))                                       # klagende Frauen links (Kopftuch)
        for x0, y0 in ((0.18, 0.84), (0.07, 0.88)): cx, cy, rr = x0 * W_, (y0 - 0.40 * 0.87 + 0.004) * H_, 0.40 * 0.135 * H_; d.pieslice((cx - rr, cy - rr, cx + rr, cy + rr), 150, 390, fill=(232, 226, 208))
        d.line(P([(0.36, 0.44), (0.80, 0.90)]), fill=(66, 46, 30), width=int(0.062 * W_)); d.line(P([(0.36, 0.66), (0.64, 0.50)]), fill=(66, 46, 30), width=int(0.062 * W_))   # das ganze Kreuz, wie auf den Tafeln
        figur(0.50, 0.90, 0.44, (86, 96, 128), nimbus=True, beuge=0.30); figur(0.80, 0.93, 0.42, (188, 150, 70), beuge=-0.1)                               # der Kreuztraeger, dahinter Simon
        figur(0.93, 0.90, 0.44, (150, 52, 44), helm=True, lanze=True)
    else:
        d.polygon(P([(0, 0.70), (0.25, 0.60), (0.5, 0.66), (0.8, 0.58), (1, 0.66), (1, 1), (0, 1)]), fill=(104, 132, 150))
        d.polygon(P([(0, 1), (0.12, 0.74), (0.34, 0.50), (0.50, 0.40), (0.68, 0.48), (0.90, 0.76), (1, 1)]), fill=(112, 128, 78)); d.polygon(P([(0.34, 0.50), (0.50, 0.40), (0.68, 0.48), (0.60, 0.60), (0.42, 0.62)]), fill=(150, 150, 110))
        for x0, s in ((0.36, 0.22), (0.50, 0.30), (0.64, 0.22)): kreuz(x0, 0.52 if s < 0.25 else 0.50, s)
        for j in range(15): figur(0.14 + 0.052 * j, 0.66 + 0.10 * abs(math.sin(j * 1.3)) + 0.05 * abs(j - 7) / 7, 0.13, ROBE[(j * 2) % 7], helm=j in (3, 11), lanze=j in (3, 11), nimbus=j == 7 and False)
        d.polygon(P([(0.0, 1), (0.0, 0.90), (0.16, 0.88), (0.16, 1)]), fill=(190, 170, 130)); d.rectangle((0.03 * W_, 0.84 * H_, 0.08 * W_, 0.92 * H_), fill=(204, 184, 142)); d.polygon(P([(0.02, 0.84), (0.055, 0.80), (0.09, 0.84)]), fill=(150, 62, 46))
    for _ in range(46):                                                                                # Krakelee und Firnis
        x, y = r.uniform(0, W_), r.uniform(0, H_); pts = [(x, y)]
        for _ in range(int(r.integers(3, 8))): x += r.normal(0, 16 * S); y += r.normal(0, 16 * S); pts.append((x, y))
        d.line(pts, fill=(96, 74, 46), width=1)
    im = im.filter(ImageFilter.GaussianBlur(0.6 * S)); a = np.asarray(im, np.float32); yy, xx = np.mgrid[0:H_, 0:W_]; v = 1.0 - 0.30 * (((xx / W_ - 0.5) * 2) ** 2 + ((yy / H_ - 0.5) * 2) ** 2) / 2
    a = a * v[..., None] * np.array([1.0, 0.95, 0.84]) + r.normal(0, 3.0, a.shape[:2])[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((w * drei.QS, h * drei.QS), Image.LANCZOS)
    # Rahmen: vergoldete Leiste mit Fase und Bogenfeld
    Q = drei.QS; R = 26 * Q; out = Image.new("RGBA", (w * Q + 2 * R, h * Q + 2 * R), (0, 0, 0, 0)); do = ImageDraw.Draw(out)
    do.rounded_rectangle((0, 0, out.width - 1, out.height - 1), 8 * Q, fill=(92, 62, 30, 255)); do.rounded_rectangle((4 * Q, 4 * Q, out.width - 1 - 4 * Q, out.height - 1 - 4 * Q), 6 * Q, fill=(176, 132, 54, 255))
    do.rectangle((10 * Q, 10 * Q, out.width - 1 - 10 * Q, out.height - 1 - 10 * Q), fill=(214, 172, 80, 255)); do.rectangle((R - 5 * Q, R - 5 * Q, out.width - 1 - R + 5 * Q, out.height - 1 - R + 5 * Q), fill=(110, 76, 34, 255))
    m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m); dm.rectangle((0, w * Q // 2, w * Q, h * Q), fill=255); dm.ellipse((0, 0, w * Q - 1, w * Q), fill=255)   # Bogenfeld oben
    out.paste((214, 172, 80, 255), (R, R, R + w * Q, R + h * Q)); out.paste(im, (R, R), m); return out


class Szene:
    name = "k16"; DUR = A1 - A0; out = "k16_weg.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.G = G = Wt.G                 # die Gassen und die Zweite Mauer stehen seit Runde 5 im Stadtmodell (kein lokaler Umbau mehr)
        self.zp = float(G.zplatz); self.zt = self.zp + 3.2; self.x1 = stadt.PALAST[2]; self.yT = stadt.PALAST_TERRASSE[1]
        welt_ = KG.Welt; KG.Welt = lambda: Wt                                        # k17 auf DERSELBEN Welt aufbauen (kein zweites Stadtmodell)
        try: self.k17 = K17.Szene(); self.k15 = K15.Szene()                           # k15: sein Schlussbild steht am Anfang (bis die Bildtafeln decken)
        finally: KG.Welt = welt_
        self._route(); self._figuren(); self._kulisse(); self._kamera()
        self.p_b = KG.Punkte(Wt, 2); self.p_m = KG.Punkte(Wt, 8); self.p_v = KG.Punkte(Wt, 400, figur=True)
        self._karte = None; self.tafeln = [_tafelbild(k) for k in range(3)]

    def _linien(self):
        """Streifen am Palast (schmal) und der Platz vor dem Tor (breit)."""
        x1 = stadt.PALAST[2]; d_ = stadt.PALAST_PLATZ[3]; Pow = stadt.band_mitte(stadt.OST_WEST); k = int(np.where(Pow[:, 0] < -447.0)[0][-1])
        Rt = Rahmen(stadt.GENNATH, math.radians(5.0)); gs = Rt.P(0.0, -6.5)
        La = np.array([(x1 + 4.0, d_ + 0.02), (x1 + 4.0, -240.0), (x1 + 5.5, -226.0), (-601.5, -217.6), tuple(Pow[1])])
        Lc = np.array([tuple(Pow[k]), (-441.5, -189.5), (-437.6, -179.0), tuple(gs)])
        return La, Lc, Pow, k, Rt

    # -------------------------------------------------------------------------------------------- Boden auf Terrasse und Platz (wie k15)
    def boden15(self, x, y):
        x1 = self.x1; yT = self.yT; zp, zt = self.zp, self.zt
        if x < x1 - 0.3: return zt + 0.04
        if x <= x1 + 9.0 and abs(y - yT) <= 13.0: return zt + 0.04
        if x <= x1 + 4.5:
            for sg in (-1, 1):
                d = sg * (y - yT) - 13.0
                if 0.0 < d <= 5.6: return zt - 0.4 * (int(d / 0.8) + 1)
        return zp + 0.03

    # -------------------------------------------------------------------------------------------- der Weg (ANNAHME) mit Hoehen
    def _route(self):
        G = self.G; R = self.R; x1 = self.x1; yT = self.yT; zp = self.zp; La, Lc, Pow, k, Rt = self._linien(); g = Geo(); PF = stadt.PFLASTER * 0.95; k7 = self.k17; T = k7.T
        W_ = lambda L, n=2, d=0.25: KG.weg(KG.glatt(np.array(L, float), n), d)[0]; WZ = lambda P: np.asarray(stadt.weg_z(G, P[:, 0], P[:, 1]), float)
        # 1 Terrasse – Nordtreppe – Platz (die ersten Punkte wie k15: derselbe Ort bei A0)
        P1 = W_([(x1 - 1.5, yT), (x1 + 1.2, yT), (x1 + 4.45, yT + 1.6), (x1 + 4.45, yT + 9.6), (x1 + 2.2, yT + 13.0), (x1 + 1.4, yT + 19.0), tuple(La[0])])
        Z1 = np.array([self.boden15(x, y) for x, y in P1])
        # 2 gepflasterter Streifen am Palast entlang hinab zur Ost-West-Strasse
        zow = WZ(Pow)
        P2 = W_(La, 2, 0.5); u = _cum(P2); Z2 = np.maximum(zp - 0.02 + (zow[1] - 0.03 - zp + 0.02) * u / u[-1], quer_max(G, P2, 2.6) + 0.12); Z2[-6:] = np.minimum(Z2[-6:], zow[1] - 0.03)
        band_glatt(g, P2, Z2, 2.6, PF)
        # 3 die Ost-West-Strasse (Band des Stadtmodells)
        P3 = Pow[1:k + 1]; Z3 = zow[1:k + 1]
        # 4 der Platz vor dem Tor
        za, zm, zb = [float(G.h(*Rt.P(0, v))) for v in (-6.5, 0.0, 6.5)]; n = max(3, int(round(abs(za - zb) / 0.2))); hub = max(0.15, zm + 0.15 - (za + zb) / 2)
        ztor = max(za, zb) + hub; dz = abs(za - zb) / n; self.tor = (Rt, n, ztor, dz, za > zb)
        P4 = W_(Lc, 2, 0.5); u = _cum(P4); Z4 = np.maximum(zow[k] - 0.04 + (ztor - zow[k] + 0.04) * u / u[-1], quer_max(G, P4, 7.0) + 0.12); e = np.clip((u - (u[-1] - 4.0)) / 4.0, 0, 1); Z4 = Z4 * (1 - e) + ztor * e
        for _ in range(8): Z4[1:-1] = (Z4[:-2] + 2 * Z4[1:-1] + Z4[2:]) / 4                                                 # keine Knicke im Platz
        hw = np.interp(u, [0, 6, u[-1] - 3.0, u[-1]], [3.0, 7.0, 7.0, 5.0]); band_glatt(g, P4, Z4, hw, PF); self.platz = (P4, Z4, hw)
        # 5 durch das Tor: Stufen (wie stadt.tore sie baut)
        v = np.arange(-6.5, 6.5001, 0.25); P5 = np.stack(Rt.P(np.zeros_like(v), v), 1)
        i5 = np.clip(np.floor((v + 6.5) / (13.0 / n)), 0, n - 1); i5 = i5 if za > zb else (n - 1 - i5); Z5 = ztor - dz * (i5 + 1)
        # 6 Rampe vom Tor zur Strasse, 7 die Strasse nach Norden (Band des Stadtmodells)
        Pr = stadt.band_mitte(stadt.WEGE[4]); zr = WZ(Pr)
        P6 = KG.weg(np.array([tuple(P5[-1]), tuple(Pr[0]), tuple(Pr[1])]), 0.5)[0]; u = _cum(P6); Z6 = np.maximum(Z5[-1] - 0.02 + (zr[1] - 0.03 - Z5[-1] + 0.02) * u / u[-1], quer_max(G, P6, 2.3) + 0.12)
        Z6[-4:] = np.minimum(Z6[-4:], zr[1] - 0.03); band_glatt(g, P6, Z6, 2.3, PF)
        ab = np.array(T.P(40.0, -23.1)); m = int(np.argmin(np.hypot(Pr[:, 0] - ab[0], Pr[:, 1] - ab[1]))); self.m_ab = m
        P7 = Pr[1:m + 1]; Z7 = zr[1:m + 1]
        # 8 auf dem Trampelpfad zum Fels (stadt.gol_plan), 9 die Stufen an der Suedflanke und die Felsbank (k17)
        fy = k7.st_fuss
        P8 = KG.weg(KG.glatt(np.array([tuple(Pr[m]), tuple(T.P(29.3, -16.0)), tuple(T.P(18.7, -10.0)), tuple(T.P(8.0, -13.2)), tuple(T.P(1.6, fy - 2.4)), tuple(T.P(0.0, fy - 0.5))]), 2), 0.5)[0]
        u = _cum(P8); Z8 = G.h(P8[:, 0], P8[:, 1]) + 0.03; e = np.clip(u / 6.0, 0, 1); Z8 = zr[m] * (1 - e) + Z8 * e
        yl = np.arange(fy - 0.5, -3.2 + 1e-6, 0.15)[1:]; xl = 0.7 * np.clip((yl + 4.4) / 1.2, 0, 1); P9 = np.stack(T.P(xl, yl), 1); Z9 = np.array([k7.boden(a_, b_) for a_, b_ in zip(xl, yl)])
        self.m_weg = R.mesh(g)
        teile = [(P1, Z1), (P2, Z2), (P3, Z3), (P4, Z4), (P5, Z5), (P6, Z6), (P7, Z7), (P8, Z8), (P9, Z9)]; Pa = []; Za = []; grenzen = []
        for (P, Z) in teile:
            if Pa and np.hypot(*(np.asarray(P[0]) - Pa[-1])) < 1e-6: P, Z = P[1:], Z[1:]
            Pa += [tuple(p) for p in P]; Za += list(Z); grenzen.append(len(Pa))
        Pa = np.array(Pa); Za = np.array(Za); S = _cum(Pa); self.rP, self.rZ, self.rS = Pa, Za, S; self.L = float(S[-1])
        self.s_platz = float(S[grenzen[0] - 1]); self.s_pal = float(S[grenzen[1] - 1]); self.s_tor = float(S[grenzen[3] - 1]); self.s_tor1 = float(S[grenzen[4] - 1]); self.s_ab = float(S[grenzen[6] - 1]); self.s_fuss = float(S[grenzen[7] - 1])
        self.l_weg = R.lines(np.column_stack([Pa, Za + 1.2])[:grenzen[7]:2])
        luft = float(np.hypot(_PM[0] - GOL[0], _PM[1] - GOL[1]))
        print("k16 Weg im Modell: Terrassentor – Tor %.0f m, Tor – Felsbank %.0f m, zusammen %.0f m; ab Platzrand %.0f m; Luftlinie Platzmitte – Fels %.0f m (Sprecher: 350 m)"
              % (self.s_tor, self.L - self.s_tor, self.L, self.L - self.s_platz, luft), flush=True)

    def auf(self, s, lat=0.0):
        """Ort auf dem Weg bei Bogenlaenge s, lat m nach links versetzt: (x, y, z, Richtung)."""
        s = float(np.clip(s, 0.0, self.L)); S = self.rS; i = int(np.clip(np.searchsorted(S, s, "right") - 1, 0, len(S) - 2)); u = (s - S[i]) / max(S[i + 1] - S[i], 1e-9)
        q = self.rP[i] + (self.rP[i + 1] - self.rP[i]) * u; z = self.rZ[i] + (self.rZ[i + 1] - self.rZ[i]) * u
        j0 = int(np.clip(np.searchsorted(S, s - 0.8, "right") - 1, 0, len(S) - 2)); j1 = int(np.clip(np.searchsorted(S, s + 0.8, "right"), 1, len(S) - 1))
        d = self.rP[j1] - self.rP[j0]; w = math.atan2(d[1], d[0])
        return float(q[0] - math.sin(w) * lat), float(q[1] + math.cos(w) * lat), float(z), w

    # -------------------------------------------------------------------------------------------- wer geht wo
    def _figuren(self):
        Wt = self.W; R = self.R; M = R.mesh; k7 = self.k17; J = lambda ph=None, **kw: K15.jesus_weg(ph, **kw)                  # 6. Runde: Fassung des Schalters K15.OHNE_GEWAND
        G_ = lambda fn, steh=None, n=8: KG.Geher(Wt, fn, n=n, schritt=1.4, steh=steh)
        self.g_j0 = G_(lambda ph: J(ph, nod=0.14), J(None, nod=0.14), 12)                                         # gebunden, wie am Ende von k15
        self.g_jb = G_(jesus_balken, jesus_balken(None)); self.g_j = G_(lambda ph: J(ph, gebunden=False, nod=0.24, lean=0.14, tempo="schleichen"), J(None, gebunden=False, nod=0.24, lean=0.12))
        self.m_j_knie = M(J(None, gebunden=False, kniend="einbein", nod=0.34, lean=0.22, arms=((0.25, 0.5), (0.25, 0.5))))
        self.g_rom = G_(K15.soldat, K15.soldat(None), 12); self.g_sold = G_(sold, sold(None)); self.g_cent = G_(lambda ph: K17.centurio(walk=ph), K17.centurio())
        self.g_sold0 = G_(lambda ph: sold(ph, False), sold(None, False, reach=((0.10, 0.28, 0.95), (0.10, -0.28, 0.95))))
        self.m_s_greif = M(sold(None, False, reach=((0.12, 0.28, 0.98), (0.56, -0.12, 1.28)))); self.m_s_zeigt = M(sold(None, False, reach=((0.12, 0.28, 0.98), (0.58, -0.20, 1.02))))
        self.g_tr = [G_(lambda ph, i=i: traeger(i, ph), traeger(i)) for i in range(2)]
        self.g_si = G_(simon, simon(None, arms=((0.05, 0.3), (0.05, 0.3)))); self.g_sib = G_(lambda ph: simon(ph, balken=True), simon(None, balken=True))
        self.m_si_wehrt = M(simon(None, arms=((0.7, 1.5), (0.7, 1.5)), lean=-0.06)); self.m_si_bueck = M(simon(None, reach=((0.50, 0.14, 0.42), (0.50, -0.14, 0.42)), lean=0.75, nod=0.2))
        b = Geo(); innen.limb(b, (-0.93, 0, 0.09), (0.93, 0, 0.09), 0.085, 0.085, HOLZ, 4); self.m_balken = M(b)
        # Zeitplan des Gefangenen (Bogenlaenge ab Terrassentor); bei A0 steht er, wo k15 ihn zeigt
        st = self.s_tor; self.s_h = sh = st - 10.0; i0 = int(np.argmin(np.hypot(self.rP[:60, 0] - (self.x1 + 4.45), self.rP[:60, 1] - (self.yT + 5.5)))); s0 = float(self.rS[i0]); L = self.L
        self.jkeys = [(A0 - 10, s0 - 10 * V_ZUG), (A0, s0), (T_RAFF0, s0 + V_ZUG * (T_RAFF0 - A0)), (T_RAFF1, sh - 7.0), (T_HALT, sh), (T_LOS, sh), (T_RAFF2, sh + 5.6), (1263.2, L - 31.0), (T_RAFF3, L - 9.0), (T_AN, L), (A1 + 30, L)]
        # Simon (u = Bogenlaenge relativ zum Tor-Sueden, lat: + = links/westlich): kommt durch das Tor herein, wird gegriffen, geht zum Balken
        self.sikeys = [(1234.2, 7.5, -1.25), (T_GRIFF - 0.2, -5.4, -1.35), (T_GRIFF + 0.9, -5.6, -1.35), (1245.9, -11.3, -1.45), (1246.3, -11.55, -0.78), (T_LOS + 0.6, -11.55, -0.78)]
        # der vordere Soldat (ohne Schild und Lanze): steht vorn – tritt Simon in den Weg – fuehrt ihn zum Balken – wieder nach vorn
        self.s0keys = [(1241.9, -7.2, 0.0), (T_GRIFF - 0.3, -6.3, -0.62), (T_GRIFF + 0.9, -6.3, -0.62), (1245.9, -11.9, -2.35), (1247.4, -11.9, -2.35), (T_LOS, -7.2, 0.0)]
        # der uebrige Zug: (Art, Nummer, Abstand vor ihm, Zuschlag im Zeitraffer 2, seitlich)
        Z = [("cent", 1, 14.5, 19.0, 0.0), ("anderer", 0, 11.0, 19.0, 0.0), ("anderer", 2, 5.6, 18.4, 0.0)]
        Z += [("sold", k, d, 19.0, la) for k, d, la in ((0, 12.4, 0.75), (2, 12.4, -0.75), (3, 9.7, 0.75), (8, 9.7, -0.75))] + [("sold", k, d, 18.4, la) for k, d, la in ((9, 7.0, 0.75), (10, 7.0, -0.75), (11, 4.3, 0.75), (12, 4.3, -0.75))]
        n = k7.n_zu; folge = [n - 3, n - 2, n - 1] + list(range(n - 3))                                             # die Menge, die folgt (Lk 23,27): vorn die Frauen
        Z += [("volk", j, -6.6 - 1.15 * (q // 2) - 0.35 * (q % 2), 0.0, 0.72 if q % 2 else -0.72) for q, j in enumerate(folge)]; self.zug = Z
        # Schaulustige an beiden Seiten des Wegs (dicht am Tor, lockerer in den Gassen, einzelne draussen an der Strasse)
        r = np.random.default_rng(16); P4, Z4, hw4 = self.platz; u4 = _cum(P4); self.zus = []; s = self.s_platz + 6.0
        while s < self.s_tor1 + 60.0:
            nah = s > self.s_tor - u4[-1] + 3.0 and s < self.s_tor - 1.5; draussen = s > self.s_tor1 + 4.0
            if self.s_tor - 1.5 <= s <= self.s_tor1 + 4.0: s += 1.0; continue
            for sg in (-1, 1):
                if r.random() < (0.9 if nah else 0.45 if draussen else 0.7):
                    rand = float(np.interp(s - (self.s_tor - u4[-1]), u4, hw4)) if nah else 2.6 if draussen else 2.25
                    for reihe in range(3 if nah else 1):
                        if reihe and r.random() < 0.4: continue
                        lat = sg * (r.uniform(1.9, max(2.3, rand - 0.4)) if nah else rand - 0.45 - r.uniform(0.0, 0.25))
                        x, y, z, w = self.auf(s + r.uniform(-0.3, 0.3), lat); zz = z if not draussen else float(self.G.h(x, y))
                        self.zus.append((x, y, zz, w - sg * math.pi / 2 + r.uniform(-0.45, 0.45), int(r.integers(0, 11)), ("ruhe", "ruhe", "zeigt", "haende", "klage", "ruhe")[int(r.integers(0, 6))]))
            s += r.uniform(0.7, 1.5) if nah else r.uniform(2.6, 4.4) if draussen else r.uniform(1.3, 2.2)
        print("k16: %d Schaulustige am Weg, %d im Zug" % (len(self.zus), len(Z) + 6), flush=True)
        self._volk15()

    def _volk15(self):
        x1 = self.x1; yT = self.yT; x0, y0, _, y1 = stadt.PALAST; yk = y1 - 50.0; yn0, yn1 = yk - 87.0, yk - 5.0
        hof = (x0 + 27.0, yn0 + 15.0, x1 - 27.0, yn1 - 15.0); C = ((hof[0] + hof[2]) / 2, (hof[1] + hof[3]) / 2 - 13.5); r = np.random.default_rng(15); hx0, hy0, hx1, hy1 = hof
        for (n, rad) in ((13, 5.4), (17, 7.3), (12, 9.1)):                                     # nur um die Zufallsfolge von k15 nachzugehen
            for k in range(n):
                th = 2 * math.pi * (k + 0.5 * (rad > 6)) / n + r.uniform(-0.05, 0.05); d = (th + math.pi) % (2 * math.pi) - math.pi
                if abs(d) < math.radians(62 if rad < 8 else 40): continue
                p = np.array([C[0] + rad * math.cos(th), C[1] + rad * math.sin(th)]); p[1] = min(p[1], hy0 + 22.2)
                aus = r.uniform(7.0, 15.0); q = p + aus * np.array([math.cos(th), math.sin(th)])
                if q[1] > hy0 + 21.3: q = np.array([C[0] + (rad + aus) * 1.7 * math.cos(th), hy0 + 21.3 - r.uniform(0, 2.5)])
                r.uniform(0, 0.9); r.uniform(0, 1.4)
        xk = x1 + 13.0 + 3.6
        for i in range(11): r.uniform(-0.5, 0.5)
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; P = []
        while len(P) < 330:
            p = np.array([r.uniform(xk + 10.5, c_ - 1.5), r.uniform(b_ + 3, d_ - 3)]); p[0] = xk + 10.5 + (p[0] - xk - 10.5) ** 1.35 / (c_ - 1.5 - xk - 10.5) ** 0.35
            if all(np.hypot(*(p - q)) > 0.75 for q in P[-60:]): P.append(p)
        self.volk = np.array([(p[0], p[1], self.zp + 0.03) for p in P]); pal = np.array([(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)])
        self.volk_c = pal[r.integers(0, 6, len(P))] * r.uniform(0.85, 1.1, (len(P), 1)); self.volk_g = r.uniform(1.0, 1.16, len(P)); self.volk_t = np.random.default_rng(161).uniform(0.4, 5.2, len(P))
        self.l_lin = self.R.lines(np.array(KG.weg(np.array([(x1 + 0.6, yT - 20.6, self.zp + 0.09), (x1 + 13.0, yT - 20.6, self.zp + 0.09), (x1 + 13.0, yT + 20.6, self.zp + 0.09), (x1 + 0.6, yT + 20.6, self.zp + 0.09)]), 0.5)[0]))

    def raffer(self, ta): return (T_RAFF0 < ta < T_RAFF1) or (T_RAFF2 < ta < T_RAFF3)
    def sj(self, ta): return glatt_s(self.jkeys, ta, 0.4)

    def _key(self, keys, ta):
        """(u, lat, Richtung der Bewegung oder None, Strecke)."""
        f = lambda t_: (glatt_s([(k[0], k[1]) for k in keys], t_, 0.25), glatt_s([(k[0], k[2]) for k in keys], t_, 0.25))
        u, lat = f(ta); a = np.array(self.auf(self.s_tor + f(ta - 0.12)[0], f(ta - 0.12)[1])[:2]); b = np.array(self.auf(self.s_tor + f(ta + 0.12)[0], f(ta + 0.12)[1])[:2]); v = float(np.linalg.norm(b - a)) / 0.24
        T = np.array([k[0] for k in keys]); Lk = np.concatenate([[0], np.cumsum([math.hypot(k1[1] - k0[1], k1[2] - k0[2]) for k0, k1 in zip(keys, keys[1:])])])
        return u, lat, (math.atan2(b[1] - a[1], b[0] - a[0]) if v > 0.2 else None), float(np.interp(ta, T, Lk))

    def _um_fels(self, p, q, e):
        """Von p nach q im Bogen um den Fels (Winkel und Abstand gemischt): niemand laeuft durch die Bloecke."""
        c = np.array(GOL); a = np.array(p[:2]) - c; b = np.array(q[:2]) - c; ra, rb = np.linalg.norm(a), np.linalg.norm(b); wa, wb = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
        dw = (wb - wa + math.pi) % (2 * math.pi) - math.pi; r = ra + (rb - ra) * e; w = wa + dw * e; return c[0] + r * math.cos(w), c[1] + r * math.sin(w)

    def _ort(self, m, ta):
        """Ort eines Mitglieds des uebrigen Zugs: (x, y, z, e) – e = 1: angekommen auf seinem Platz in der Aufstellung von k17."""
        art, nr, ds, zu, lat = m; k7 = self.k17; s = self.sj(ta) + ds + zu * ease(ramp(ta, T_RAFF2, 1262.4)); L = self.L; x, y, z, w = self.auf(s, lat * (1.0 - ramp(s, self.s_fuss - 2.0, self.s_fuss + 1.0)))
        if art == "anderer":
            e = ease(ramp(s, L - 2.5, L - 0.2)); q = k7.T.P(K17.KX[nr] + 0.55, -3.1); return x + (q[0] - x) * e, y + (q[1] - y) * e, z, e
        if art == "volk": q = k7.zu[nr]; e = ease(ramp(s, L - 52.0, L - 30.0))
        else: q = k7.sold[nr]; e = ease(ramp(s, L - 46.0, L - 22.0))
        if e <= 0: return x, y, z, 0.0
        a = self.auf(min(s, L - 46.0 if art != "volk" else L - 52.0), lat); px, py = self._um_fels(a, q, e); return px, py, a[2] * (1 - e) + q[2] * e if e < 1 else q[2], e

    def leute(self, ta):
        """Die Hauptgruppe dieses Bildes: Liste (name, zeichner, x, y, z, ang, strecke, steht, farbe). zeichner = KG.Geher oder Netz."""
        s = self.sj(ta); st = self.s_tor; out = []; nah = ease(ramp(ta, T_RAFF1 - 0.6, T_RAFF1 + 0.4)) * (1.0 - ease(ramp(ta, T_LOS + 0.4, T_LOS + 2.4))); k7 = self.k17
        hinter = ease(ramp(ta, T_LOS, T_LOS + 2.4)); steht = (T_HALT + 0.4 < ta < T_LOS - 0.1) or ta > T_AN + 0.3; v = (self.sj(ta + 0.1) - self.sj(ta - 0.1)) / 0.2; alt = ta < T_RAFF0 + 0.2
        f15 = 1.0 - ease(ramp(ta, 1224.2, 1225.6))                                                                  # Aufstellung wie am Ende von k15 (einer vorn, drei hinten) -> zwei vorn, zwei hinten
        x, y, z, w = self.auf(s)
        if ta < K17.T_LIEGT[1]:
            if alt: g = self.g_j0
            elif ta < T_KNIE: g = self.g_jb
            elif ta < T_AUF or ta >= 1273.0: g = self.m_j_knie
            else: g = self.g_j
            out.append(("jesus", g, x, y, z, w if ta < T_AN else w + 0.9 * ramp(ta, T_AN, T_AN + 0.5), s, steht or v < 0.12, (0.86, 0.88, 0.98)))
        gs = self.g_rom if alt else self.g_sold
        def an(k, p, ww, g, sk):                                                                                    # die vier treten oben auf ihre Plaetze (k17.soldat)
            e = max(ease(ramp(sk, self.L - 3.0, self.L - 0.3)), ease(ramp(ta, T_AN, T_AN + 1.0)))
            if e <= 0: return g, p[0], p[1], p[2], ww
            q = k7.soldat(k, ta); return (q[4] if e >= 1 else g), p[0] + (q[0] - p[0]) * e, p[1] + (q[1] - p[1]) * e, p[2] + (q[2] - p[2]) * e, (q[3] if e >= 1 else ww)
        # der vordere Soldat
        if 1241.9 <= ta < T_LOS:
            u, lat, wk, sk = self._key(self.s0keys, ta); x0, y0, z0, w0 = self.auf(st + u, lat)
            if T_GRIFF - 0.25 <= ta < T_GRIFF + 0.85: g0 = self.m_s_greif; wk = w0 - math.radians(62)
            elif 1245.9 <= ta < 1247.35: g0 = self.m_s_zeigt; wk = w0 + math.radians(148)
            else: g0 = self.g_sold0
            out.append(("rom0", g0, x0, y0, z0, w0 if wk is None else wk, s + sk, wk is None, ROT))
        else:
            d0 = 2.8 * (1 - f15) - 1.4 * f15; x0, y0, z0, w0 = self.auf(s + d0); g0, x0, y0, z0, w0 = an(4, (x0, y0, z0), w0, self.g_rom if alt else self.g_sold0, s + d0); out.append(("rom0", g0, x0, y0, z0, w0, s, steht or v < 0.12, ROT))
        for k, (ds, la) in enumerate(((1.4, 0.0), (-1.4 - 0.3 * nah - 1.9 * hinter - 1.4 * f15, 1.05 * nah), (-2.8 - 0.4 * nah - 1.9 * hinter - 1.4 * f15, 1.05 * nah))):
            xx, yy, zz, ww = self.auf(s + ds, la); g, xx, yy, zz, ww = an(5 + k, (xx, yy, zz), ww, gs, s + ds); out.append(("rom%d" % (k + 1), g, xx, yy, zz, ww, s + ds, steht or v < 0.12, ROT))
        # Simon
        if 1234.2 <= ta < T_LOS + 0.5:
            u, lat, wk, sk = self._key(self.sikeys, ta); xs, ys, zs, ws = self.auf(st + u, lat); ws = ws + math.pi if wk is None else wk
            if T_GRIFF - 0.1 <= ta < T_GRIFF + 0.9: gs_ = self.m_si_wehrt; ws = self.auf(st + u, lat)[3] + math.pi - 0.2
            elif 1246.25 <= ta < T_HEBT: gs_ = self.m_si_bueck; ws = self.auf(st + u, lat)[3]
            elif ta >= T_HEBT: gs_ = self.g_sib; ws = self.auf(st + u, lat)[3]; wk = None
            else: gs_ = self.g_si
            out.append(("simon", gs_, xs, ys, zs, ws, sk, wk is None, (0.80, 0.62, 0.30)))
        elif T_LOS + 0.5 <= ta < 1273.2:
            la = -0.78 * (1.0 - ease(ramp(ta, T_LOS + 0.5, T_LOS + 2.6))); ds = 1.55; xs, ys, zs, ws = self.auf(s - ds, la); ab = ta > T_AN + 0.3; e = ramp(ta, T_AN, 1273.2)
            if e > 0: q = k7.T.P(-1.1, -3.2); xs += (q[0] - xs) * e; ys += (q[1] - ys) * e; zs = k7.zb
            out.append(("simon", self.g_si if ab else self.g_sib, xs, ys, zs, ws, s - ds + 2.0 * e, (v < 0.12 and e <= 0) or s - 1.55 < self.s_h - 1.54, (0.80, 0.62, 0.30)))
        return out

    def balken(self, ta):
        """Der Balken, solange ihn niemand traegt: Matrix oder None. Am Tor gleitet er von der Schulter; oben liegt er auf dem bereitliegenden Pfahl."""
        if T_KNIE <= ta < T_HEBT:
            x, y, z, w = self.auf(self.s_h, -0.78); e = ease(ramp(ta, T_KNIE, T_KNIE + 0.45)); return innen.place(x, y, z + 0.02 + 0.55 * (1 - e), w) @ innen.ry(-0.5 * (1 - e))
        if T_AN + 0.3 < ta < K17.T_LIEGT[1]:
            k7 = self.k17; x, y = k7.T.P(0.0, -2.01); return innen.place(x, y, k7.zb + 0.14, K17.FELS_A)
        return None

    # -------------------------------------------------------------------------------------------- was am Weg steht
    def _kulisse(self):
        R = self.R; G = self.G; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo(); sol = K15.soldat(None); k7 = self.k17
        for (x, y, a) in ((x1 + 0.9, yT - 3.3, 0.0), (x1 + 0.9, yT + 3.3, 0.0), (x1 + 8.0, yT - 11.6, 0.0), (x1 + 8.0, yT + 11.6, 0.0)): innen.put(g, sol, x, y, zt, a)        # wie k13/k15
        for (x, y, a) in ((x1 + 6.2, yT + 13.0 + 6.6, 0.15), (x1 + 3.4, yT + 13.0 + 6.9, -0.1)): innen.put(g, sol, x, y, zp, a)
        bx, by = x1 + 6.3, yT + 5.6; self.bema = (bx, by); innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        Rt = self.tor[0]                                                                                             # zwei Torwachen am Gennath-Tor (innen)
        for sg in (-1, 1): px_, py_ = Rt.P(sg * 3.6, -7.4); innen.put(g, sol, px_, py_, self.tor[2], math.radians(5 - 90) + sg * 0.25)
        self.m_kul = R.mesh(g)
        # Linien: Messlinie Platz – Fels (Luftlinie), Umriss der heutigen Kirche (schematisch)
        zl = self.zp + 34.0; a = np.array([_PM[0], _PM[1], zl]); b = np.array([GOL[0], GOL[1], zl]); self.l_mess = R.lines(KG.weg(np.array([a, b]), 2.0)[0])
        self.l_lot = [R.lines(np.array([(_PM[0], _PM[1], self.zp + 0.5), a])), R.lines(np.array([(GOL[0], GOL[1], float(G.h(*GOL)) + 5.0), b]))]; self.mess = (a, b)
        H = lambda P: np.column_stack([P, np.maximum(G.h(P[:, 0], P[:, 1]), stadt.netz_h(G, P[:, 0], P[:, 1])) + 1.4])
        self.grab = (GOL[0] - 40.0, GOL[1] + 16.0); t = np.linspace(0, 2 * math.pi, 73); ro = np.stack([self.grab[0] - 3.5 + 17.0 * np.cos(t), self.grab[1] + 17.0 * np.sin(t)], 1)
        Rk = Rahmen((self.grab[0] - 3.5, self.grab[1]), -0.31); q = [Rk.P(15.5, -17.0), Rk.P(74.0, -17.0), Rk.P(74.0, 17.0), Rk.P(15.5, 17.0)]
        re = KG.weg(np.array([tuple(p) for p in q] + [tuple(q[0])]), 2.0)[0]; self.l_kirche = [R.lines(H(ro)), R.lines(H(re))]; self.kirche_m = Rk.P(44.0, 0.0)
        self.beete = tuple(k7.T.P(-13.0, 28.0))

    # -------------------------------------------------------------------------------------------- Kamera: EINE Fahrt
    def _kamera(self):
        zp = self.zp; G = self.G; st = self.s_tor; U = lambda u, dz=1.3: (lambda q: (q[0], q[1], q[2] + dz))(self.auf(st + u))
        self.K_15_16 = (_PM[0], _PM[1], zp + 10.0, 420.0, 200.0, 42.0, 36.0)
        zg = float(G.h(*GOL)); self.K_16_17 = k = K17.K_16_17(G); gx, gy = stadt.GENNATH; zt_ = self.tor[2]
        self.keys = [(A0, (*self.K_15_16[:4], 560.0, *self.K_15_16[5:])), (1223.3, (*self.K_15_16[:4], 560.0, *self.K_15_16[5:])), (1226.8, (-520, -135, 66, 700, 622, 62, 36)), (1229.8, (-512, -140, 66, 640, 636, 60, 36)), (1232.6, (-470, -185, 68, 300, 682, 44, 36)),
                     (1235.4, (*U(-12.0), 46, 730, 30, 36)), (1240.6, (*U(-10.0), 34, 738, 27, 36)), (1247.0, (*U(-9.0), 34, 744, 27, 36)), (1250.8, (*U(-6.0), 42, 738, 31, 36)),
                     (1253.8, (gx - 6, gy + 14, zt_ + 4, 170, 712, 30, 36)), (1257.4, (-486, -40, 60, 300, 690, 33, 36)), (1262.0, (GOL[0] + 12, GOL[1] - 10, zg + 3, 150, 672, 31, 36)),
                     (1267.6, (GOL[0] - 12, GOL[1] + 6, zg + 3, 150, 660, 38, 36)), (A1, (k[0], k[1], k[2], k[3], k[4] + 360.0, k[5], k[6]))]

    def kamera(self, ta): return KG.fahrt(self.keys[1:], max(ta, self.keys[1][0]))      # 6. Runde: bis 1223,3 steht die Kamera wirklich still (vorher schwang die Kurve zwischen zwei gleichen Schluesselbildern leicht aus)

    # -------------------------------------------------------------------------------------------- Bilder
    def _geh(self, g, x, y, z, w, st, steht, gs=1.0):
        m = g.ms if steht else g.m[int((st / g.schritt) % 1.0 * g.n) % g.n]; self.R.draw(m, M=innen.place(x, y, z, w, gs))

    def figuren(self, ta, hell, heller=1.0, cam=None, lupe=False):
        R = self.R; P = innen.place; L = self.leute(ta); k7 = self.k17; hg = heller + (1.0 - heller) * ramp(ta, 1255.0, 1268.0) if not lupe else heller; hell(hg)
        for (name, g, x, y, z, w, st, steht, col) in L:
            if isinstance(g, KG.Geher): g.draw(x, y, z, w, st, stehend=steht)
            else: R.draw(g, M=P(x, y, z, w))
        Mb = self.balken(ta)
        if Mb is not None: R.draw(self.m_balken, M=Mb)
        ein = float(ease(ramp(ta, 1224.4, 1225.5))); s = self.sj(ta); v = abs(self.sj(ta + 0.1) - self.sj(ta - 0.1)) / 0.2
        if ein > 0.01:                                                                                              # der uebrige Zug (tritt unter den Bildtafeln dazu)
            for m in self.zug:
                art, nr = m[0], m[1]
                if art == "anderer" and ta >= K17.T_LIEGT[nr]: continue
                x, y, z, e = self._ort(m, ta)
                if e >= 1.0 and art != "anderer":
                    if art == "volk": q = k7.zu[nr]; R.draw(k7.netz(q[4], q[5]), M=P(q[0], q[1], q[2], q[3]))
                    else: q = k7.soldat(nr, ta); R.draw(q[4], M=P(*q[:4]))
                    continue
                a = self._ort(m, ta - 0.15); b = self._ort(m, ta + 0.15); dd = math.hypot(b[0] - a[0], b[1] - a[1]); w = math.atan2(b[1] - a[1], b[0] - a[0]) if dd > 0.03 else self.auf(s + m[2])[3]; steht = dd < 0.03 or (v < 0.12 and e <= 0)
                g = self.g_cent if art == "cent" else self.g_tr[nr // 2] if art == "anderer" else self.g_sold if art == "sold" else k7.geher[k7.zu[nr][4]]
                self._geh(g, x, y, z, w, s + m[2] + 0.31 * nr, steht, ein)
        if cam is None or float(np.hypot(cam.eye[0] - stadt.GENNATH[0], cam.eye[1] - stadt.GENNATH[1])) < 520:
            for (x, y, z, w, typ, art) in self.zus: R.draw(k7.netz(typ, art), M=P(x, y, z, w))
        R.draw(self.m_kul); hell(1.0); R.draw(self.m_weg)
        k7.aufstellung(ta, hell, 1.0 if not lupe else heller, lupe=lupe, soldaten=False, zuschauer=False, leute=float(ease(ramp(ta, 1251.5, 1256.5))), fern=not lupe)   # Golgatha: dieselbe Funktion wie k17
        if ta >= 1273.2: k7.simon(ta)
        hell(1.0)

    def welt(self, cam, ta, t, **kw):
        return self.W.bild(cam, ta - K17.A0, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True, **kw)

    def bild_haupt(self, cam, ta, t):
        if ta < T_K15: return self.k15.bild_haupt(cam, ta, ta - K15.A0)                                           # Anschluss: bis die Bildtafeln decken, zeichnet k15 sein eigenes Schlussbild weiter
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.1, cam)
        g = np.clip(1.0 - (ta - A0 - self.volk_t[:140]) / 1.6, 0, 1)                                             # der Platz leert sich (weich)
        if g.max() > 0: self.p_v.draw(self.volk[:140], self.volk_g[:140] * g, self.volk_c[:140], emis=1.0)
        al = 0.5 * (1.0 - ramp(ta, A0 + 0.3, A0 + 2.3))
        if al > 0: R.line(self.l_lin, BERN, 3.0, al, emis=1.3, dash=0.0, depth="vorn", vor=0.02)
        L = self.leute(ta); s = self.sj(ta); x, y, z, _ = self.auf(s)
        # der Weg (Annahme) – waechst mit dem Zug; die Messlinie "350 m" (Luftlinie)
        wa = 0.55 * pulse(ta, 1229.0, 1236.0, 0.8, 1.6) + 0.5 * pulse(ta, 1252.6, 1266.0, 0.8, 2.0)
        if wa > 0: R.line(self.l_weg, BERN, 2.2, wa, emis=1.2, to=float(np.clip((s + 3.0) / self.s_fuss, 0, 1)), dash=0.0, depth="vorn", vor=0.02)
        ma = pulse(ta, 1227.0, 1231.2, 0.3, 0.8)
        if ma > 0:
            R.line(self.l_mess, (1.0, 1.0, 1.0), 2.6, 0.9 * ma, emis=1.3, to=ease(ramp(ta, 1227.1, 1228.6)), dash=0.0, depth="vorn", vor=0.02)
            R.line(self.l_lot[0], (1.0, 1.0, 1.0), 1.6, 0.6 * ma, emis=1.1, dash=0.0, depth="vorn", vor=0.02); R.line(self.l_lot[1], (1.0, 1.0, 1.0), 1.6, 0.6 * ma * ramp(ta, 1228.4, 1228.8), emis=1.1, dash=0.0, depth="vorn", vor=0.02)
        ka = pulse(ta, 1266.0, A1 - 0.02, 1.0, 1.2)
        if ka > 0:
            for l_ in self.l_kirche: R.line(l_, BERN, 2.4, 0.75 * ka, emis=1.3, to=ease(ramp(ta, 1266.0, 1268.2)), dash=0.0, depth="vorn", vor=0.02)
        # Marke aus der Ferne: Blau im Ring der roten
        d = float(np.linalg.norm(cam.eye - np.array([x, y, z]))); gr = float(np.clip(d / 150.0, 0.5, 4.0)) * float(np.clip((d - 110.0) / 60.0, 0, 1)) * (1.0 - ramp(ta, 1262.0, 1265.0))
        if gr > 0.01:
            q = (x, y, z + 2.5); rm = ramp(ta, A0 + 0.4, A0 + 1.6) * float(np.clip((d - 130.0) / 60.0, 0, 1))
            Pm = [(p[2], p[3], p[4] + 1.9) for p in L if p[0].startswith("rom")] if rm > 0 else []
            R.ctx.depth_func = "1"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=0.8, alpha=0.5)
            if Pm: self.p_m.draw(Pm, 0.36 * gr * rm, (0.85, 0.16, 0.10), emis=0.5, alpha=0.35)
            R.ctx.depth_func = "<"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=1.1)
            if Pm: self.p_m.draw(Pm, 0.36 * gr * rm, (0.85, 0.16, 0.10), emis=0.8)
        e = ramp(ta, 1255.0, 1270.0); self.W.schluss(cam, t + K15.A1 - K15.A0, 0.25 + 0.17 * e)                                  # Nachbearbeitung gleitet auf die Werte von k17
        return R.end(None, bloom=0.6 - 0.1 * e, thr=0.95 + 0.05 * e, vig=0.38 - 0.03 * e)

    def lupe_ziel(self, ta):
        st = self.s_tor; a = np.array(self.auf(self.s_h)[:3]); b = np.array(self.auf(st - 7.3, -0.9)[:3]); c = np.array(self.auf(st - 10.9, -0.6)[:3])
        u1 = ease(ramp(ta, 1241.4, 1243.0)); u2 = ease(ramp(ta, 1244.2, 1246.2)); p = a + (b - a) * u1; return p + (c - p) * u2

    def lupenbild(self, ta, t):
        p = self.lupe_ziel(ta); az = 232.0 + 10.0 * ramp(ta, 1236.0, 1249.0); dist = 6.8 + 0.9 * ease(ramp(ta, 1241.4, 1243.0)) - 0.5 * ease(ramp(ta, 1244.2, 1246.2))
        lc = KG.lupencam((p[0], p[1], p[2]), az, 9.0, dist, 1.0, 30)
        def extra(hell): self.figuren(ta, hell, 1.25, None, True)
        return self.W.lupenbild(lc, t, extra=extra, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True)

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta); a1 = pulse(ta, 1235.9, 1249.4, 0.7, 0.7); L1 = self.lupenbild(ta, t) if a1 > 0 else None
        arr = self.bild_haupt(cam, ta, t); o = Overlay(cam); self.schrift(o, cam, ta, L1, a1)
        ab = pulse(ta, T_BILD0, T_BILD1, 0.35, 0.3)                                                                 # die Bildtafeln; darunter steigt die Kamera zur Karte
        if ab > 0:
            import blase
            o.plate((-10, -10, drei.W + 10, drei.H + 10), 0.95 * ab, fill=(14, 12, 10), border=(14, 12, 10), radius=0)
            for k, im in enumerate(self.tafeln):
                ak = ab * ramp(ta, T_BILD0 + 0.5 * k, T_BILD0 + 0.5 * k + 0.4); blase.einsetzen(o, im, 96 + 588 * k, 150 - 8 * ease(ramp(ta, T_BILD0 + 0.5 * k, T_BILD0 + 0.5 * k + 1.2)), ak)
            o.text((960, 880), "OWN DRAWING  ·  IN THE MANNER OF LATE-MEDIEVAL PANEL PAINTINGS", "Inter-Medium.otf", 16, TEXT_DIM, 0.9 * ab, "m", 2.0)
        self.k17.stunden(o, K17.A0, ramp(ta, A1 - 1.2, A1 - 0.3)); KG.uhr(o, 5, 1.0 - ab, zusatz="SHORTLY BEFORE 9 A.M." if ta < A1 - 0.6 else "9 AM"); K15.frist_kurz(o, ta)
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k15 endet auf K_15_16, k17 beginnt auf K_16_17

    # -------------------------------------------------------------------------------------------- Schrift
    def karte(self, o, a):
        """Kleine Karte unten links: Kyrene (heute Libyen) – Jerusalem."""
        if a <= 0.004: return
        QS = drei.QS; bw, bh = 640, 330; X0, Y0 = 70, 640; lon0, lat0, br = 28.6, 32.6, 22.5 * drei.W / bw
        if self._karte is None:
            im, px = self.W.karte.bild(lon0, lat0, br); cx, cy = drei.W // 2, drei.H // 2
            self._karte = (im.crop(((cx - bw // 2) * QS, (cy - bh // 2) * QS, (cx + bw // 2) * QS, (cy + bh // 2) * QS)).convert("RGBA"), px)
        im, px0 = self._karte; px = lambda lo, la: (px0(lo, la)[0] - (drei.W // 2 - bw // 2) + X0, px0(lo, la)[1] - (drei.H // 2 - bh // 2) + Y0)
        o.plate((X0 - 6, Y0 - 6, X0 + bw + 6, Y0 + bh + 6), 0.95 * a); k = im.copy(); k.putalpha(int(255 * a)); o.im.alpha_composite(k, (X0 * QS, Y0 * QS)); o.used = True
        ta = self._ta; C = px(21.86, 32.82); J = px(35.23, 31.78)
        P = KG.glatt([C, px(25.5, 33.6), px(30.5, 32.9), px(33.6, 32.2), J]); KG.strich(o, P, ease(ramp(ta, 1249.9, 1251.2)), AMBER, 2.6, a, luecke=6)
        o.dot(C, 6, AMBER, a * ramp(ta, 1249.6, 1250.0)); o.text((C[0] + 2, C[1] - 44), "CYRENE", "Inter-Bold.otf", 26, AMBER, a * ramp(ta, 1249.6, 1250.0), "m", 3.0)
        o.text((X0 + 190, Y0 + 222), "NORTH AFRICA", "Inter-Bold.otf", 22, TEXT, a * ramp(ta, 1250.6, 1251.0), "m", 5.0)
        o.dot(J, 5, TEXT, a); o.text((J[0] - 12, J[1] + 12), "JERUSALEM", "Inter-Bold.otf", 18, TEXT, a, "r", 2.0)
        o.text((X0 + 14, Y0 + 10), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 13, TEXT_DIM, a * 0.9, "l", 1.2)

    def schrift(self, o, cam, ta, L1, a1):
        G = self.G; S = KG.schild; zp = self.zp; self._ta = ta; gx, gy = stadt.GENNATH; zg = float(G.h(*GOL)); L = self.leute(ta)
        # die Messlinie ("On the map it's 350 meters" 1227,1)
        a = pulse(ta, 1227.3, 1231.2, 0.4, 0.6); m = (self.mess[0] + self.mess[1]) / 2
        S(o, tuple(m), "350 M", a * ramp(ta, 1228.3, 1228.7), dx=0, dy=-74, size=40, fill=TEXT, sub="straight line", dot=False)
        S(o, (gx, gy, self.tor[2] + 6.0), "THE NEAREST GATE", pulse(ta, 1232.9, 1236.4, 0.4, 0.5), dx=-300, dy=-70, size=28, fill=AMBER, sub="Gennath Gate  ·  assumed")
        # am Tor
        if L1 is not None:
            p = self.lupe_ziel(ta); tit, unt = ("THE CROSSBEAM", "patibulum") if ta < 1241.6 else ("A MAN FROM THE FIELDS", None) if ta < 1246.0 else ("FORCED TO CARRY IT", None)
            KG.lupe(o, L1, (1470, 440), 250, cam.px((p[0], p[1], p[2] + 1.3)), 1.0, KG.BLAU_T if ta < 1241.6 else AMBER, tit, unt, seite="u", ein=a1)
        si = [q for q in L if q[0] == "simon"]
        if si: q = si[0]; S(o, (q[2], q[3], q[4] + 1.95), "SIMON OF CYRENE", pulse(ta, 1247.9, 1252.6, 0.3, 0.6), dx=-190, dy=-130, size=28, fill=AMBER, dot=False)
        self.karte(o, pulse(ta, 1249.3, 1252.9, 0.4, 0.5))
        # vor dem Tor
        S(o, (GOL[0], GOL[1], zg + 5.2), "GOLGOTHA", pulse(ta, 1253.2, 1259.2, 0.4, 0.5), dx=190, dy=110, size=32, fill=RED, sub="“place of the skull”")
        S(o, (GOL[0] - 34, GOL[1] - 38, float(G.h(GOL[0] - 34, GOL[1] - 38)) + 2), "AN OLD QUARRY", pulse(ta, 1256.3, 1259.4, 0.3, 0.5), dx=-170, dy=110, size=27, fill=AMBER)
        pr = self.rP[int(np.searchsorted(self.rS, self.s_ab - 30.0))]; S(o, (pr[0], pr[1], float(G.h(pr[0], pr[1])) + 1.5), "THE ROAD", pulse(ta, 1257.5, 1260.4, 0.3, 0.5), dx=150, dy=90, size=26)
        KG.quelle(o, "PS.-QUINTILIAN, DECLAMATIONS 274", pulse(ta, 1260.2, 1265.6, 0.4, 0.5))
        # was unter der Kirche gefunden wurde
        km = self.kirche_m; S(o, (km[0], km[1], float(G.h(*km)) + 1.5), "CHURCH OF THE HOLY SEPULCHRE", pulse(ta, 1266.3, 1270.4, 0.4, 0.5), dx=40, dy=-190, size=27, fill=AMBER, sub="today  ·  outline schematic", dot=False)
        qb = (GOL[0] + 4, GOL[1] - 34, float(G.h(GOL[0] + 4, GOL[1] - 34)) + 1.5); aus = 1.0 - ramp(ta, A1 - 1.3, A1 - 0.5)
        S(o, qb, "QUARRY", pulse(ta, 1270.8, A1, 0.3, 0.3) * aus, dx=-240, dy=150, size=27, fill=TEXT)
        S(o, (self.grab[0], self.grab[1], float(G.h(*self.grab)) + 3.0), "ROCK-CUT TOMBS", pulse(ta, 1272.0, A1, 0.3, 0.3) * aus, dx=-180, dy=-110, size=27, fill=TEXT)
        S(o, (self.beete[0], self.beete[1], float(G.h(*self.beete)) + 1.2), "TRACES OF A GARDEN", pulse(ta, 1273.7, A1, 0.3, 0.3) * aus, dx=90, dy=-120, size=27, fill=TEXT, sub="John 19:41")
        KG.quelle(o, "MARK 15:20–22  ·  LUKE 23:26–32", pulse(ta, 1236.2, 1252.6, 0.5, 0.4)); KG.quelle(o, "EXCAVATIONS: CORBO  ·  BROSHI  ·  GIBSON & TAYLOR", pulse(ta, 1267.5, A1, 0.5, 0.3) * aus)


if __name__ == "__main__": run(Szene())
