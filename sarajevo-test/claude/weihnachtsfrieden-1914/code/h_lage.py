"""Block H · Die Lage (5:46,4–6:12,4) – ersetzt die alte Kartenszene w05_ypern. EINE durchgehende, langsame Kartenfahrt im Kartenstil des Films (gemein.Karte1914,
je Bild neu als Vektor gezeichnet – nichts wird aufgeblasen). Zeiten = Sekunden der NEUEN Sprecherdatei (alte Wortzeiten + 1,6 s). ta = t + A0.
  346,4–348,8  „nobody tells them where they're going“: Wenzl als Punkt in Lille; drei gestrichelte Richtungen mit Fragezeichen
  348,8–352,5  hinaus auf den Westen: der deutsche Plan (Pfeil durch Belgien auf Paris, „6 WEEKS“) – an der Marne im September 1914 gescheitert (durchgestrichen)
  352,5–356,9  „a single line … from the Alps to the North Sea“: die Front waechst von der Schweizer Grenze nach Norden; entlang der Linie flackert es klein
  355,2–359,3  die Kamera folgt der Linie an die Kueste (kein tiefer Sturz: Breite 12 Grad -> 2,5 Grad in 4,1 s)
  357,3–360,7  die Ueberschwemmung an der Yser waechst von den Schleusen bei Nieuwpoort nach Sueden (26.–30.10.1914)
  360,8–366,0  „breakthrough to the sea“: an der Kueste gesperrt; der Stoss auf die Kanalhaefen geht ueber EINEN Punkt – Ring um Ypern
  366,0–372,4  langsam heran auf Ypern–Gheluvelt–Menin: die Strasse Ypern–Menin, das Strassenkreuz, GHELUVELT; Wenzls Weg kommt von Lille ueber Menin von OSTEN
Schlussbild (372,4 s, Uebergabe an i_gheluvelt): ruhende Karte, Mitte 3,00 E / 50,835 N, Breite 0,43 Grad; Szene.schlusskarte() liefert es bildgleich.
BELEGT (en.wikipedia „Battle of the Yser“, „First Battle of Ypres“/„Battle of Gheluvelt“, „Military career of Adolf Hitler“, de.wikipedia „Lille“): Schleusen bei
Nieuwpoort in den Naechten 26.–30.10. geoeffnet, ueberflutete Flaeche etwa 1,6 km breit bis Diksmuide; Lille seit 13.10. deutsch; Gheluvelt bis 31.10. britisch, die
Front lief am 28./29.10. knapp oestlich des Dorfs ueber die Strasse nach Menin; das R.I.R. 16 griff am 29.10. an (Angriff noerdlich der Strasse, aus Osten).
ANNAHMEN / grob: der genaue Verlauf der Front (aus den Ortsangaben von Hand gezeichnet, Stand Ende Oktober 1914; im Sueden der Verlauf aus a_brief), der Pfeil des
Plans (Sinnbild fuer den rechten Fluegel), Umriss der Ueberschwemmung (zwischen Yser und Bahndamm Nieuwpoort–Diksmuide), Strassen als gerade Verbindungen der Orte,
Hoehenruecken und Waelder um Ypern (Runde 7f: Lage und Groesse grob, ohne Namen im Bild), Ortsflecken als Sinnbild (kein Ortsplan),
Wenzls Marschweg Lille–Tourcoing–Menin–Dadizele (nur Anfang und Ende sind belegt), der gestrichelte Bahnweg Lechfeld–Lille (Runde 15; dieselbe vereinfachte Strecke wie f_fahrt/w03_fahrt.WEG), „ABOUT 700 KM“ (uebliche Angabe fuer die Laenge der Westfront)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, platz, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
import lechfeld as LF

K = KG.Karte1914
ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T; BLAU = (96, 150, 220); STRASSE = (150, 160, 178); DUNKEL = (10, 15, 25); ORTGRAU = (150, 164, 188)
LILLE = (3.06, 50.63); YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); PARIS = (2.35, 48.86)
# Westfront Ende Oktober 1914, von der Schweizer Grenze nach Norden (grob; Flandern nach den Ortsangaben: Armentieres, Messines, Zandvoorde, Gheluvelt, Zonnebeke,
# Langemark, Diksmuide, Nieuwpoort noch alliiert – Lille, Menin, Becelaere, Passchendaele, Poelkapelle deutsch)
FRONT = [(7.17, 47.50), (7.18, 47.62), (7.12, 47.90), (7.05, 48.25), (6.60, 48.62), (6.05, 48.90), (5.55, 48.89), (5.62, 49.05), (5.42, 49.27), (4.95, 49.22), (4.10, 49.32), (3.33, 49.42), (3.00, 49.56), (2.80, 49.70), (2.72, 50.00),
         (2.85, 50.29), (2.80, 50.53), (2.84, 50.60), (2.95, 50.70), (2.935, 50.735), (2.93, 50.765), (2.955, 50.80), (2.995, 50.815), (3.010, 50.830), (3.011, 50.845), (3.008, 50.860), (3.004, 50.876), (2.985, 50.893),
         (2.94, 50.918), (2.90, 50.928), (2.865, 50.94), (2.855, 50.975), (2.875, 51.035), (2.84, 51.07), (2.79, 51.11), (2.76, 51.14), (2.745, 51.158)]
PLAN = [(6.08, 50.78), (5.30, 50.72), (4.40, 50.76), (3.85, 50.42), (3.45, 49.92), (3.25, 49.42), (3.12, 49.05)]
BAHN = [(2.752, 51.128), (2.762, 51.108), (2.795, 51.076), (2.858, 51.034)]                       # Bahndamm Nieuwpoort–Diksmuide (Westrand der Flut), von Nord nach Sued
YSERO = [(2.757, 51.136), (2.770, 51.130), (2.795, 51.115), (2.825, 51.098), (2.845, 51.075), (2.868, 51.040)]   # die Yser (Ostrand), von Nord nach Sued
YSER = [(2.745, 51.155), (2.757, 51.136), (2.770, 51.130), (2.795, 51.115), (2.825, 51.098), (2.845, 51.075), (2.868, 51.040), (2.820, 50.985), (2.760, 50.950), (2.690, 50.925), (2.620, 50.910), (2.560, 50.880)]
LYS = [(2.62, 50.64), (2.75, 50.665), (2.88, 50.69), (2.95, 50.735), (3.00, 50.765), (3.06, 50.775), (3.12, 50.790), (3.20, 50.810), (3.265, 50.828), (3.40, 50.87), (3.55, 50.95)]
ORTE = {"YPRES": YPERN, "LILLE": LILLE, "MENIN": (3.121, 50.796), "ROUBAIX": (3.18, 50.69), "ARMENTIÈRES": (2.88, 50.688), "COURTRAI": (3.265, 50.828), "DUNKIRK": (2.377, 51.034), "NIEUPORT": (2.75, 51.13), "DIXMUDE": (2.865, 51.033),
        "OSTEND": (2.92, 51.225), "ROULERS": (3.125, 50.945), "COMINES": (3.008, 50.765), "ZONNEBEKE": (2.987, 50.873), "ZANDVOORDE": (2.98, 50.812), "BECELAERE": (3.025, 50.853), "MESSINES": (2.897, 50.765), "GHELUVELT": GHEL,
        "CALAIS": (1.86, 50.95), "TOURCOING": (3.16, 50.72), "DADIZELE": (3.095, 50.853)}
STRASSEN = [["YPRES", "GHELUVELT", "MENIN", "COURTRAI"], ["ZANDVOORDE", "GHELUVELT", "BECELAERE"], ["YPRES", "ZONNEBEKE", "ROULERS"], ["YPRES", "MESSINES", "ARMENTIÈRES", "LILLE"], ["LILLE", "ROUBAIX", "COURTRAI"],
            ["LILLE", "TOURCOING", "MENIN", "DADIZELE", "ROULERS"], ["YPRES", "DIXMUDE", "NIEUPORT", "OSTEND"], ["DUNKIRK", "NIEUPORT"], ["CALAIS", "DUNKIRK"]]
WEG = [LILLE, (3.115, 50.675), (3.16, 50.72), (3.135, 50.765), (3.121, 50.796), (3.105, 50.83), (3.095, 50.853), (3.06, 50.846), (3.034, 50.841)]      # Wenzls Marsch (ANGENOMMEN bis auf Anfang und Ende)
MEER = [(3.24, 50.80), (3.02, 50.845), YPERN, (2.66, 50.94), (2.40, 51.02), (2.02, 50.97)]                                          # der Stoss auf die Kanalhaefen (Sinnbild)
#        Zeit,  Mitte (Laenge, Breite), Kartenbreite in Grad Laenge
# Runde 7f (grob, Lage aus den Ortsangaben geschaetzt): der flache Hoehenruecken oestlich und suedlich von Ypern (Passchendaele – Broodseinde – Polygonwald – Gheluvelt – Zandvoorde – Wytschaete – Messines)
RUECKEN = [(3.020, 50.900), (3.000, 50.875), (2.990, 50.857), (2.997, 50.838), (2.980, 50.812), (2.945, 50.800), (2.900, 50.785), (2.895, 50.765)]
WALD = [(2.985, 50.857, 0.011, 0.006), (2.960, 50.852, 0.006, 0.004), (2.945, 50.838, 0.007, 0.005), (2.958, 50.826, 0.010, 0.006), (2.972, 50.840, 0.006, 0.004), (3.012, 50.846, 0.005, 0.004), (2.950, 50.975, 0.030, 0.014)]   # Polygonwald, Nonnebosschen, Sanctuary Wood, Shrewsbury Forest, Herenthage, Polderhoek, Houthulster Wald (lon, lat, halbe Breite/Hoehe in Grad)
KEYS = [(346.4, 3.00, 50.80, 3.4), (348.8, 3.02, 50.79, 3.3), (351.6, 4.60, 49.40, 12.0), (355.2, 4.60, 49.42, 11.7), (359.3, 2.95, 50.93, 2.5), (361.2, 2.93, 50.93, 2.4), (366.0, 2.95, 50.87, 1.35), (367.2, 2.95, 50.87, 1.33),
        (370.8, 3.00, 50.835, 0.44), (372.4, 3.00, 50.835, 0.43)]

def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def c4(col, a): return (*col, int(round(255 * min(1.0, max(0.0, a)))))
def teil(Q, u):
    """Linienzug (Pixel) bis zum Anteil u der Laenge -> (Punkte, Endpunkt, Richtung am Ende)."""
    Q = np.asarray(Q, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); e = s[-1] * float(np.clip(u, 0, 1))
    p = np.array((np.interp(e, s, Q[:, 0]), np.interp(e, s, Q[:, 1]))); e0 = max(0.0, e - 0.03 * s[-1] - 1.0); p0 = np.array((np.interp(e0, s, Q[:, 0]), np.interp(e0, s, Q[:, 1]))); v = p - p0; n = np.linalg.norm(v)
    return [tuple(q) for q in Q[s < e]] + [tuple(p)], p, (v / n if n > 1e-6 else np.array((1.0, 0.0)))
def spitze(d, p, v, gr, col):
    n = np.array((-v[1], v[0])); d.polygon([tuple(p + v * gr), tuple(p - v * gr * 0.6 + n * gr * 0.8), tuple(p - v * gr * 0.6 - n * gr * 0.8)], fill=col)
def punkt(d, p, r, col, rand=None, w=2):
    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col, outline=rand, width=w)
def striche(d, Q, col, breite, lang, luecke):
    """Gestrichelte Linie entlang Q (Pixel): Striche an festen Bogenlaengen (wandern nicht, wenn die Linie waechst)."""
    Q = np.asarray(Q, float)
    if len(Q) < 2: return
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); u = 0.0
    while u < s[-1]:
        e = min(s[-1], u + lang); d.line([(float(np.interp(u, s, Q[:, 0])), float(np.interp(u, s, Q[:, 1]))), (float(np.interp(e, s, Q[:, 0])), float(np.interp(e, s, Q[:, 1])))], fill=col, width=breite); u += lang + luecke

def gestrichelt_ab_ende(d, Q, col, breite, lang, luecke, rand=40.0):
    """Runde 15: gestrichelte Linie entlang Q (Pixel), die Striche von ENDE her an festen Bogenlaengen gezaehlt (am Zielpunkt ruhig, wenn die Karte zoomt),
    nur die Striche im Bild (die Strecke ist im Zoom viele tausend Bildpunkte lang – sonst Renderzeit-Falle wie gemein.strich, vgl. f_fahrt.Szene.gestrichelt)."""
    Q = np.asarray(Q, float)[::-1]
    if len(Q) < 2: return
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); u0 = np.arange(0.0, s[-1], lang + luecke); u1 = np.minimum(s[-1], u0 + lang)
    x0, y0, x1, y1 = (np.interp(u, s, Q[:, k]) for u in (u0, u1) for k in (0, 1)); Wb, Hb = drei.W * drei.QS, drei.H * drei.QS
    k = (np.maximum(x0, x1) > -rand) & (np.minimum(x0, x1) < Wb + rand) & (np.maximum(y0, y1) > -rand) & (np.minimum(y0, y1) < Hb + rand)
    for a0, b0, a1, b1 in zip(x0[k], y0[k], x1[k], y1[k]): d.line([(float(a0), float(b0)), (float(a1), float(b1))], fill=col, width=breite)

class Kurve:
    """Monotone kubische Kurve (PCHIP) durch Schluesselwerte: an Haltepunkten steht die Fahrt wirklich, dazwischen laeuft sie ohne Ruck durch."""
    def __init__(self, T, V):
        self.T = np.asarray(T, float); self.V = V = np.asarray(V, float); h = np.diff(self.T); d = np.diff(V, axis=0) / h[:, None]; m = np.zeros_like(V)
        for i in range(1, len(T) - 1):
            ok = d[i - 1] * d[i] > 0; w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; m[i, ok] = (w1 + w2) / (w1 / d[i - 1, ok] + w2 / d[i, ok])
        self.m = m
    def __call__(self, t):
        T, V, m = self.T, self.V, self.m; t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2)); h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
        return (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * h * m[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * h * m[i + 1]

class Szene:
    name = "h_lage"; A0 = 346.4; DUR = 26.0; out = "h_lage.mp4"
    def __init__(self, R=None):
        self.R = R or drei.Renderer(); self.K = K(); self.front = KG.glatt(FRONT, 2); self.plan = KG.glatt(PLAN, 3); self.weg = KG.glatt(WEG, 3); self.meer = KG.glatt(MEER, 3)
        import w03_fahrt; self.bahn = KG.glatt(np.array(w03_fahrt.WEG), 5)                                                  # Runde 15: der Bahnweg der Fahrt (dieselbe Strecke wie die Wegkarte in f_fahrt), endet in Lille
        self.ruecken = KG.glatt(RUECKEN, 3); self.yser = KG.glatt(YSER, 2); self.lys = KG.glatt(LYS, 2); self.kurve = Kurve([k[0] for k in KEYS], [(k[1], k[2], math.log(k[3])) for k in KEYS]); self._schluss = None
        s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(self.front[:, 0]) * 0.65, np.diff(self.front[:, 1])))]); self.front_s = s / s[-1]
        bw = KG.glatt(BAHN, 2); yo = KG.glatt(YSERO, 2); n = 24; f = lambda L: np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(L)), L[:, k]) for k in (0, 1)], 1); self.flut_w, self.flut_o = f(bw), f(yo)
        r = np.random.default_rng(5); self.funken = np.sort(np.concatenate([r.uniform(0.0, 1.0, 46), r.uniform(0.80, 1.0, 34)]))                 # Orte des Flackerns entlang der Front (dichter in Flandern)

    def stand(self, t): v = self.kurve(t); return float(v[0]), float(v[1]), float(math.exp(v[2]))
    def schlusskarte(self):
        """Das letzte Bild der Szene (372,4 s) als Feld – fuer die Nachbarszene, die daraus weiterblendet."""
        if self._schluss is None: self._schluss = self.frame(self.DUR).copy()
        return self._schluss

    def frame(self, t):
        t = t + self.A0; R = self.R; S = drei.QS; lon0, lat0, b = self.stand(t)
        im, px = self.K.bild(lon0, lat0, b, {K.D: (GRAU, 0.80)}, fluesse=("Rhein", "Seine", "Maas", "Schelde")); d = ImageDraw.Draw(im, "RGBA")
        P = lambda L: np.array([px(p[0], p[1]) for p in L], float) * S; W = lambda x: max(1, int(round(x * S)))
        nah = 1 - ramp(b, 2.8, 5.5); nah2 = 1 - ramp(b, 0.85, 1.7); weit = ramp(b, 5.5, 9.0)
        u_plan = ease(ramp(t, 349.4, 351.5)); a_plan = 1 - ramp(t, 352.9, 353.8); u_front = float(np.clip((t - 352.6) / 4.0, 0.0, 1.0)); u_front = u_front - 0.10 * math.sin(2 * math.pi * u_front) / (2 * math.pi)
        u_flut = ease(ramp(t, 358.0, 360.5)); u_kueste = ease(ramp(t, 360.9, 361.9)); u_meer = ease(ramp(t, 362.0, 364.2)); a_meer = 1 - ramp(t, 367.0, 368.2); u_weg = ramp(t, 366.0, 371.9); u_weg = 0.5 * u_weg + 0.5 * float(np.clip((t - 366.0) / 5.9, 0, 1))
        ring = ramp(t, 364.2, 364.7) * (1 - ramp(t, 368.4, 369.4))
        if drei.LOOK and nah2 > 0.01:                                                                                  # Runde 7f: im tiefen Zoom war die Karte leer – Hoehenruecken (weiche Schummerung), Waelder, Ortsflecken
            from PIL import ImageFilter
            k = 4; ly = Image.new("RGBA", (im.size[0] // k, im.size[1] // k), (0, 0, 0, 0)); dl = ImageDraw.Draw(ly); Pk = lambda L: [tuple(q / k) for q in P(L)]; gx = abs(P([(3.0, 50.8)])[0][0] - P([(3.01, 50.8)])[0][0]) / k    # Bildpunkte je 0,01 Grad Laenge
            dl.line(Pk(self.ruecken), fill=(190, 186, 160, int(20 * nah2)), width=max(2, int(gx * 2.4)), joint="curve"); dl.line(Pk(self.ruecken), fill=(214, 208, 176, int(14 * nah2)), width=max(1, int(gx * 1.0)), joint="curve")
            for (wx, wy, rx, ry) in WALD: q = Pk([(wx, wy)])[0]; dl.ellipse((q[0] - rx * gx * 100, q[1] - ry * gx * 160, q[0] + rx * gx * 100, q[1] + ry * gx * 160), fill=(52, 84, 62, int(150 * nah2)))
            ly = ly.filter(ImageFilter.GaussianBlur(float(max(1.0, gx * 0.5)))).resize(im.size, Image.BILINEAR); im = Image.alpha_composite(im.convert("RGBA"), ly).convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
            for n, q in ORTE.items():                                                                                    # Ortsflecken: ein paar kleine Bloecke um den Ortspunkt (wachsen mit dem Zoom, kein Flimmern: feste Zufallsfolge je Ort)
                gr = {"YPRES": 2.6, "MENIN": 1.8, "COMINES": 1.3, "ROULERS": 1.8, "COURTRAI": 2.2}.get(n, 1.0); r_ = np.random.default_rng(sum(map(ord, n))); c = P([q])[0]; g4 = gx * k
                for j in range(int(9 * gr)):
                    w_ = r_.uniform(0, 6.28); rr = abs(r_.normal(0, 0.16 * gr)) * g4; bx, by = c[0] + rr * math.cos(w_), c[1] + rr * math.sin(w_) * 0.9; sz = r_.uniform(0.035, 0.07) * g4
                    d.rectangle((bx - sz, by - sz * 0.8, bx + sz, by + sz * 0.8), fill=c4((150, 158, 176), 0.42 * nah2))
        # ---- Fluesse, Strassen, Orte (erst in der Naehe)
        if nah > 0:
            for L in (self.yser, self.lys): d.line([tuple(q) for q in P(L)], fill=c4((58, 84, 122), nah), width=W(2.2), joint="curve")
            ruhe = 1.0 - 0.75 * ramp(t, 352.4, 353.6)                                                                       # Runde 10 (Nutzer, 6:03: „so viele Linien“): sobald die Front steht, treten die Strassen fast ganz zurueck
            for Sx in STRASSEN: d.line([tuple(q) for q in P([ORTE[n] for n in Sx])], fill=c4(STRASSE, (0.16 * nah + 0.34 * nah2) * ruhe), width=W(1.4 + 1.4 * nah2), joint="curve")
            for n, q in ORTE.items():
                if n in ("YPRES", "LILLE", "GHELUVELT", "CALAIS"): continue
                kl = n in ("ZONNEBEKE", "ZANDVOORDE", "BECELAERE", "COMINES", "MESSINES", "TOURCOING", "DADIZELE"); punkt(d, P([q])[0], (3.0 if kl else 4.0) * S, c4((120, 132, 154), nah * (nah2 if kl else 1.0)))
        # ---- 346,6–349: wohin? drei Richtungen mit Fragezeichen
        fr = auf(t, 346.7, 349.3, 0.6); frage = []
        if fr > 0:
            for j, ziel in enumerate(((2.40, 51.00), (2.93, 51.02), (2.66, 50.22))):
                Q, p, v = teil(P(KG.glatt([LILLE, ((LILLE[0] + ziel[0]) / 2 + 0.05 * (j - 1), (LILLE[1] + ziel[1]) / 2 + 0.03), ziel], 3)), ease(ramp(t, 346.8 + 0.25 * j, 348.2 + 0.25 * j))); striche(d, Q[2:] if len(Q) > 3 else Q, c4(HELL, 0.55 * fr), W(2.6), 13 * S, 10 * S)
                if len(Q) > 6: spitze(d, p, v, 9 * S, c4(HELL, 0.7 * fr)); frage.append((p / S + v * 30.0, ramp(t, 347.4 + 0.25 * j, 348.0 + 0.25 * j) * fr))
        # ---- die Ueberschwemmung waechst von Nieuwpoort nach Sueden
        if u_flut > 0:
            m = max(2, int(round(u_flut * (len(self.flut_w) - 1))) + 1); Q = [tuple(q) for q in P(self.flut_w[:m])] + [tuple(q) for q in P(self.flut_o[:m])][::-1]
            if len(Q) >= 3: d.polygon(Q, fill=c4(BLAU, 0.66 * min(1.0, u_flut * 3))); d.line(Q + [Q[0]], fill=c4((150, 196, 255), min(1.0, u_flut * 3)), width=W(1.6))
        # ---- Runde 15 (Nutzer 5:55): woher sie kommen – der Bahnweg Lechfeld – Ulm – Rhein – Koeln – Aachen – Luettich – Loewen – Lille, gestrichelt in Bernstein bis zum Punkt
        a_bahn = ease(ramp(t, 349.6, 351.0)) * (1 - ramp(t, 365.6, 366.4))
        if a_bahn > 0:
            Q = P(self.bahn); gestrichelt_ab_ende(d, Q, c4(DUNKEL, 0.45 * a_bahn), W(5.0), 14 * S, 8 * S); gestrichelt_ab_ende(d, Q, c4(AMBER, 0.95 * a_bahn), W(3.0), 14 * S, 8 * S)
        # ---- der Plan: durch Belgien auf Paris
        if u_plan > 0 and a_plan > 0:
            Q, p, v = teil(P(self.plan), u_plan); d.line(Q, fill=c4(GRAU, 0.22 * a_plan), width=W(17), joint="curve"); d.line(Q, fill=c4(GRAU, 0.9 * a_plan), width=W(7), joint="curve"); spitze(d, p, v, 16 * S, c4(GRAU, a_plan))
        # ---- die Front
        if u_front > 0:
            Q, p, v = teil(P(self.front), u_front); d.line(Q, fill=c4(ROT, 0.14), width=W(15), joint="curve"); d.line(Q, fill=c4(ROT, 0.22), width=W(8.5), joint="curve"); d.line(Q, fill=c4(ROT, 1.0), width=W(3.8), joint="curve")
            if u_front < 1: punkt(d, p, 6.5 * S, c4((255, 255, 255), 1.0), c4(ROT, 1.0), W(2.5))
            FP = P(self.front)
            for j, uf in enumerate(self.funken):                                                # kleines, weiches Flackern entlang der Linie (unregelmaessig, stetig in der Zeit)
                if uf > u_front - 0.01: break
                T_ = 0.9 + 0.5 * float(LF._hash(j + 0.0, 3.0, 1)); n0 = math.floor(t / T_); v_ = 0.0
                for n in (n0 - 1, n0, n0 + 1):
                    h = lambda k: float(LF._hash(n + 0.0, j * 7.0 + k, 4))
                    if h(1) > 0.5: v_ += (0.4 + 0.6 * h(2)) * math.exp(-((t - (n + h(3)) * T_) / (0.14 + 0.16 * h(4))) ** 2)
                if v_ < 0.03: continue
                q = (float(np.interp(uf, self.front_s, FP[:, 0])), float(np.interp(uf, self.front_s, FP[:, 1]))); v_ = min(1.0, v_)
                for rr, al in ((9.0, 0.10), (5.5, 0.20), (2.6, 0.75)): punkt(d, q, rr * S * (0.7 + 0.5 * nah), c4((255, 214, 150), al * v_))
        # ---- an der Kueste gesperrt; der Stoss auf die Kanalhaefen ueber Ypern
        if u_kueste > 0 and a_meer > 0:
            Q, p, v = teil(P(KG.glatt([(3.10, 51.20), (2.98, 51.165), (2.865, 51.115)], 2)), u_kueste); striche(d, Q, c4(GRAU, 0.9 * a_meer), W(4.5), 13 * S, 9 * S); spitze(d, p, v, 11 * S, c4(GRAU, a_meer))
            x_ = ramp(t, 361.7, 362.1) * a_meer
            if x_ > 0: q = P([(2.835, 51.102)])[0]; r_ = 11 * S; d.line([(q[0] - r_, q[1] - r_), (q[0] + r_, q[1] + r_)], fill=c4(ROT, x_), width=W(4.5)); d.line([(q[0] - r_, q[1] + r_), (q[0] + r_, q[1] - r_)], fill=c4(ROT, x_), width=W(4.5))
        if u_meer > 0 and a_meer > 0:
            Q, p, v = teil(P(self.meer), u_meer); striche(d, Q, c4(GRAU, 0.95 * a_meer), W(5.5), 17 * S, 11 * S); spitze(d, p, v, 14 * S, c4(GRAU, a_meer))
        # ---- das Strassenkreuz von Gheluvelt, Wenzls Weg
        kz = ramp(t, 368.8, 369.6) * nah2
        if kz > 0:
            for Sx in (["YPRES", "GHELUVELT", "MENIN"], ["ZANDVOORDE", "GHELUVELT", "BECELAERE"]): d.line([tuple(q) for q in P([ORTE[n] for n in Sx])], fill=c4(HELL, 0.80 * kz), width=W(3.6), joint="curve")
        if u_weg > 0:
            Q, p, v = teil(P(self.weg), u_weg); d.line(Q, fill=c4(AMBER, 0.20), width=W(11), joint="curve"); d.line(Q, fill=c4(AMBER, 1.0), width=W(4.2), joint="curve"); wp = p
        else: wp = P([LILLE])[0]
        for n, q, r_ in (("YPRES", YPERN, 6.5), ("GHELUVELT", GHEL, 6.0)):
            a = nah if n == "YPRES" else nah2
            if a > 0: punkt(d, P([q])[0], r_ * S, c4(HELL, a), c4(DUNKEL, a), W(2))
        if ring > 0:
            p = P([YPERN])[0]
            for k_ in range(2): rr = (18 + 9 * k_ + 4 * math.sin((t - 364.2) * 2.4 - k_)) * S; d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=c4(AMBER, ring * (1.0 - 0.55 * k_)), width=W(3.2 - k_))
        punkt(d, P([LILLE])[0], 5.0 * S, c4(AMBER, 0.75 * (1 - weit))); punkt(d, wp, 15 * S, c4(AMBER, 0.22 * (1 - weit))); punkt(d, wp, 8.0 * S, c4(AMBER, 1.0 - weit), c4((255, 255, 255), 1.0 - weit), W(2))
        punkt(d, P([LILLE])[0], 4.5 * S, c4(AMBER, weit))
        # ---- Schrift
        cam = Cam((0, 0, 0), 10.0, 0.0, 30.0); R.begin(cam); o = Overlay(platz.KartenCam(px)); o.im.paste(im.convert("RGBA")); o.used = True
        for (q, s, col, gr) in (((9.6, 50.6), "GERMANY", GRAU, 28), ((2.3, 47.9), "FRANCE", HELL, 28), ((4.75, 50.62), "BELGIUM", HELL, 18), ((8.2, 47.42), "SWITZERLAND", HELL, 16)):
            platz.marke(o, px(*q), s, gr, col, 0.85 * weit, sp=4.0)
        for (q, s, gr) in (((4.55, 50.52), "BELGIUM", 20), ((3.45, 50.47), "FRANCE", 20)): platz.marke(o, px(*q), s, gr, (120, 132, 154), 0.8 * nah * (1 - nah2) * (1 - ramp(b, 3.6, 5.0) * 0.0), sp=5.0)
        gross = ("DUNKIRK", "NIEUPORT", "DIXMUDE", "ROULERS", "COURTRAI", "MENIN", "ROUBAIX", "ARMENTIÈRES", "OSTEND")
        for n in gross:
            q = px(*ORTE[n]); li = n in ("DUNKIRK", "NIEUPORT", "ARMENTIÈRES"); platz.marke(o, (q[0] + (-10 if li else 10), q[1] - 1), n, 18 + 2 * nah2, ORTGRAU, 0.9 * nah * (1 - ramp(b, 2.9, 3.6) * (n in ("ROUBAIX", "DIXMUDE", "MENIN"))), "r" if li else "l", "Inter-Medium.otf", 1.5)
        for n in ("ZONNEBEKE", "ZANDVOORDE", "BECELAERE", "COMINES", "MESSINES", "TOURCOING", "DADIZELE"):
            q = px(*ORTE[n]); li = n in ("ZANDVOORDE", "MESSINES", "ZONNEBEKE"); platz.marke(o, (q[0] + (-10 if li else 10), q[1] - 1), n, 19, ORTGRAU, 0.9 * nah2, "r" if li else "l", "Inter-Medium.otf", 1.5)
        q = px(*ORTE["CALAIS"]); o.dot(q, 4, (120, 132, 154), nah); platz.marke(o, (q[0] + 10, q[1] - 1), "CALAIS", 18, ORTGRAU, 0.9 * nah, "l", "Inter-Medium.otf", 1.5)
        a = weit * auf(t, 349.2, 354.4); q = px(*PARIS); o.dot(q, 5, HELL, a); platz.marke(o, (q[0] - 10, q[1] + 20), "PARIS", 18, HELL, a, "r")
        # 346,4–349 Lille: Wenzl, wohin?
        q = px(*LILLE); a = (1 - weit) * (1 - ramp(t, 365.6, 366.4)); platz.marke(o, (q[0] + 16, q[1] + 24), "LILLE", 20 + 4 * nah2, AMBER, a * ramp(b, 0.5, 0.8), "l"); platz.marke(o, (q[0] + 16, q[1] - 26), "WENZL", 24, AMBER, a * (1 - ramp(t, 350.2, 350.9)), "l", platte=True)
        for (p, a) in frage: platz.marke(o, (float(p[0]), float(p[1])), "?", 44, TEXT, a, "m")
        KG.tafel(o, "LILLE · LATE OCTOBER 1914", "MARCHING ORDERS · NO DESTINATION GIVEN", auf(t, 346.9, 349.4))
        # 348,8–352,5 der Plan: sechs Wochen – gescheitert
        a = auf(t, 350.3, 353.6, 0.3)
        if a > 0:
            q = px(1.35, 49.86); platz.marke(o, q, "6 WEEKS", 42, TEXT, a, "m", platte=True); z = ramp(t, 351.95, 352.4)
            if z > 0: blase.fein(o, q[0] - 140, q[1] - 14, q[0] + 140, q[1] + 14, lambda d_, P_: d_.line([P_(q[0] - 124, q[1] + 7), P_(q[0] - 124 + 248 * z, q[1] - 7)], fill=(*ROT, int(255 * a)), width=int(6 * P_.k)))
        q = px(3.12, 49.05); platz.marke(o, (q[0] + 22, q[1] + 30), "THE MARNE · SEPTEMBER 1914", 20, ROT, weit * auf(t, 351.6, 354.2), "l", platte=True, rand=(120, 40, 34))
        KG.tafel(o, "THE GERMAN PLAN", "BEAT FRANCE IN SIX WEEKS" if t < 352.15 else "BEAT FRANCE IN SIX WEEKS · FAILED", auf(t, 349.3, 353.0), unterfarbe=TEXT if t < 352.15 else RED, breite=470)
        # 352,5–356,9 eine Linie von den Alpen bis zur Nordsee
        platz.marke(o, px(8.9, 47.72), "THE ALPS", 24, TEXT, weit * ramp(t, 354.7, 355.2), sp=5.0); a = ramp(t, 355.7, 356.2); platz.marke(o, px(3.3, 51.42), "NORTH SEA", 24, TEXT, a * weit, sp=5.0)
        platz.marke(o, px(2.52, 51.20), "NORTH SEA", 19, ORTGRAU, nah * (1 - nah2) * ramp(t, 356.6, 357.2) * (1 - ramp(b, 1.45, 1.9) * 0.0), sp=5.0)
        KG.tafel(o, "THE WESTERN FRONT", "ONE LINE · ABOUT 700 KM · SINCE AUTUMN 1914", auf(t, 353.3, 357.2), farbe=RED)
        # 357,3–360,7 ueberflutet · 360,8–366 der Stoss zum Meer · Ypern
        KG.schild(o, (2.815, 51.078, 0), "FLOODED", auf(t, 358.5, 361.3), -110, 80, 28, (150, 196, 255), sub="BY THE BELGIANS · 26–30 OCT 1914")
        KG.schild(o, (2.752, 51.130, 0), "SLUICES", auf(t, 358.2, 360.6), -90, -50, 20, (150, 196, 255), sub="NIEUPORT")
        q = px(2.40, 51.02); platz.marke(o, (q[0] - 20, q[1] - 44), "TO THE SEA", 22, GRAU, auf(t, 363.2, 367.4) * ramp(b, 1.2, 1.5), "m", platte=True)
        KG.schild(o, (*YPERN, 0), "YPRES", auf(t, 365.6, 368.9), -70, -70, 32, AMBER, sub="THE ONE SPOT")
        q = px(*YPERN); platz.marke(o, (q[0] - 14, q[1] - 20), "YPRES", 24, HELL, ramp(t, 368.8, 369.3), "r")
        a = nah * (1 - nah2) * auf(t, 359.6, 366.6, 0.6)                                        # wer wo steht (4. Armee im Norden, 6. Armee im Sueden: belegt; Lage der Schrift grob)
        for (q, s_, col) in (((2.60, 51.065), "BELGIAN ARMY", HELL), ((2.63, 50.83), "BRITISH · FRENCH", KHAKI), ((3.22, 51.06), "GERMAN 4TH ARMY", GRAU), ((3.30, 50.60), "GERMAN 6TH ARMY", GRAU)):
            platz.marke(o, px(*q), s_, 19, col, a, sp=4.0)
        # 366–372,4 Gheluvelt am Strassenkreuz; Wenzl kommt von Osten
        q = px(3.062, 50.813); platz.marke(o, (q[0], q[1] + 16), "MENIN ROAD", 15, (176, 186, 204), kz, "m", "Inter-Medium.otf", 3.0)
        KG.schild(o, (*GHEL, 0), "GHELUVELT", ramp(t, 370.0, 370.5), -80, 62 if drei.LOOK else -90, 34, TEXT, sub="A VILLAGE AT A CROSSROADS")
        a = ramp(t, 369.4, 370.0) * nah2; q = px(2.955, 50.905); platz.marke(o, q, "BRITISH", 17, KHAKI, a, "m", sp=4.0); q = px(3.075, 50.905); platz.marke(o, q, "GERMAN", 17, GRAU, a, "m", sp=4.0)
        q = wp / S; platz.marke(o, (q[0] + 18, q[1] + 26), "WENZL", 22, AMBER, ramp(t, 366.3, 366.9), "l", platte=True)
        return R.end(o.im, bloom=0.0, thr=1.0, vig=0.3, fade=1.0)

if __name__ == "__main__":
    drei.run(Szene())
