"""Ausgearbeitete Zivilfiguren von 1914 fuer Naheinstellungen (Meldestelle, Bahnsteig): Buerger, Arbeiter, Bauern, Frauen, Kinder – mit Gesicht
(lechfeld.gesicht, feste Spielart), Hut/Muetze/Kopftuch, langem Rock, Kragen; dazu Kleinigkeiten in den Haenden (Taschentuch, Strauss, Koffer),
Musikanten und Fahnen. Alle Figuren: Blick +x, Fuesse auf z = 0 (innen.figur). Jede Figur ist durch ihre Nummer `art` voellig bestimmt (kein Zufall
je Bild – sonst flimmert es). Kleidung: ANGENOMMEN (ortsuebliche Tracht um 1914, schlicht)."""
import math
import numpy as np
from drei import Geo
import innen as I, lechfeld as LF, front

ANZUG = [(0.20, 0.20, 0.23), (0.30, 0.25, 0.20), (0.36, 0.31, 0.24), (0.26, 0.30, 0.28), (0.40, 0.38, 0.34), (0.22, 0.24, 0.30), (0.44, 0.36, 0.26), (0.30, 0.33, 0.24)]
HEMD = [(0.80, 0.77, 0.68), (0.74, 0.76, 0.78), (0.82, 0.74, 0.62), (0.70, 0.72, 0.64)]
BLUSE = [(0.90, 0.88, 0.82), (0.80, 0.85, 0.90), (0.90, 0.80, 0.76), (0.80, 0.84, 0.74), (0.93, 0.90, 0.76), (0.72, 0.66, 0.74)]
ROCK = [(0.30, 0.26, 0.34), (0.24, 0.22, 0.24), (0.38, 0.24, 0.22), (0.22, 0.29, 0.36), (0.38, 0.34, 0.26), (0.20, 0.31, 0.27), (0.44, 0.40, 0.44)]
HAAR = [(0.20, 0.15, 0.10), (0.30, 0.20, 0.12), (0.42, 0.30, 0.16), (0.12, 0.10, 0.09), (0.58, 0.56, 0.54), (0.62, 0.46, 0.22), (0.34, 0.16, 0.10)]
STROH = (0.86, 0.77, 0.50); WEISS = (0.95, 0.95, 0.92)
TYPEN = ("herr", "arbeiter", "bauer", "frau", "baeuerin", "bub", "maedel", "alter")

def _v(art, k):
    x = math.sin(art * 127.1 + k * 311.7 + 3.3) * 43758.5453; return x - math.floor(x)
def _w(L, art, k): return L[int(_v(art, k) * len(L)) % len(L)]

def kopfputz(g, was, col=None, art=0):
    """Hut auf den Kopf setzen (sitzt an g.Hd, dreht also mit): "hut" Filzhut, "kappe" Schiebermuetze, "stroh" Kreissaege, "damenhut", "tuch" Kopftuch, "schleife"."""
    hr = g.hr; m = Geo(); M = g.Hd
    if was == "hut":
        c = col or (0.17, 0.16, 0.16); m.revolve([(hr * 1.00, hr * 0.50), (hr * 1.62, hr * 0.46), (hr * 1.64, hr * 0.52), (hr * 1.05, hr * 0.62), (hr * 1.00, hr * 1.24), (hr * 0.78, hr * 1.38), (0.004, hr * 1.34)], 22, c)
        m.revolve([(hr * 1.052, hr * 0.61), (hr * 1.047, hr * 0.78)], 22, tuple(x * 0.55 for x in c)); M = M @ I.ry(-0.06)
    elif was == "kappe":
        c = col or (0.34, 0.30, 0.25); m.revolve([(hr * 1.00, hr * 0.46), (hr * 1.06, hr * 0.60), (hr * 1.22, hr * 0.88), (hr * 1.10, hr * 1.10), (hr * 0.5, hr * 1.17), (0.004, hr * 1.18)], 20, c)
        s = Geo(); s.sphere((0, 0, 0), 1.0, tuple(x * 0.7 for x in c), 0.0, 10, 5); I.add(m, s, I.tr(hr * 1.02, 0, hr * 0.52) @ I.sc(hr * 0.55, hr * 0.72, hr * 0.06)); M = M @ I.ry(-0.10)
    elif was == "stroh":
        m.revolve([(hr * 1.00, hr * 0.56), (hr * 1.66, hr * 0.55), (hr * 1.66, hr * 0.61), (hr * 1.04, hr * 0.63), (hr * 1.04, hr * 1.04), (0.004, hr * 1.05)], 22, STROH)
        m.revolve([(hr * 1.05, hr * 0.63), (hr * 1.05, hr * 0.80)], 22, col or (0.16, 0.16, 0.20)); M = M @ I.ry(-0.05)
    elif was == "damenhut":
        c = col or (0.88, 0.82, 0.66); m.revolve([(hr * 0.98, hr * 0.62), (hr * 1.95, hr * 0.50), (hr * 1.97, hr * 0.56), (hr * 1.06, hr * 0.72), (hr * 0.98, hr * 1.08), (0.004, hr * 1.14)], 24, c)
        m.revolve([(hr * 1.07, hr * 0.71), (hr * 1.04, hr * 0.86)], 24, (0.30, 0.20, 0.34))
        for k in range(5): a = -0.9 + 0.45 * k; m.sphere((hr * 1.16 * math.cos(a), hr * 1.16 * math.sin(a), hr * 0.80), hr * 0.13, ((0.86, 0.34, 0.36), (0.95, 0.90, 0.60), (0.92, 0.92, 0.94))[(k + art) % 3], 0.0, 7, 5)
        M = M @ I.ry(-0.10)
    elif was == "tuch":
        c = col or (0.72, 0.20, 0.18); s = Geo(); s.sphere((0, 0, 0), 1.0, c, 0.0, 18, 12); I.add(m, s, I.tr(-hr * 0.20, 0, hr * 0.14) @ I.sc(hr * 1.06, hr * 1.02, hr * 1.14)); m.sphere((hr * 0.62, 0, -hr * 1.02), hr * 0.16, c, 0.0, 8, 6)
        for sd in (1, -1): I.limb(m, (hr * 0.40, sd * hr * 0.80, -hr * 0.30), (hr * 0.62, 0, -hr * 1.00), hr * 0.14, hr * 0.10, c, 6)
    elif was == "schleife":
        c = col or (0.80, 0.22, 0.22)
        for sd in (1, -1): s = Geo(); s.sphere((0, 0, 0), 1.0, c, 0.0, 8, 6); I.add(m, s, I.tr(-hr * 0.35, sd * hr * 0.30, hr * 1.12) @ I.sc(hr * 0.10, hr * 0.30, hr * 0.20))
    I.add(g, m, M); return g

def unter_muetze(g, zmax=1.05, rand=0.97):
    """Haar sauber UNTER die Wachstuchmuetze (lechfeld.ausruestung) legen: die Haarkappe von innen.figur reicht bis ~1,2 Kopfradien hoch und stiess durch den
    flachen Muetzendeckel (1,09) – von oben sah man eine Haarscheibe auf der Muetze. Alles am Kopf, was nicht Muetze ist (Muetzengrau, Schirm), wird im
    Kopfsystem unter den Deckel (zmax) und innerhalb der Muetzenwand (rand x Wandradius) gedrueckt; unter dem Muetzenrand (Schlaefen, Nacken) bleibt das Haar."""
    hr = g.hr; Hd = np.asarray(g.Hd, float); Hi = np.linalg.inv(Hd); mf = [np.array(c, np.float32) for c in ((0.50, 0.50, 0.45), (0.45, 0.45, 0.405), (0.10, 0.10, 0.11), (0.42, 0.42, 0.378))]   # Runde 17: + Band von kopf.muetze (wurde sonst als „Haar“ unter die Wand gedrueckt)
    for k in range(len(g.p)):
        P = np.array(g.p[k], np.float32); L = P.astype(float) @ Hi[:3, :3].T + Hi[:3, 3]; z = L[:, 2] / hr; r = np.hypot(L[:, 0], L[:, 1]) / hr; c = np.asarray(g.c[k], np.float32)
        m = (z > 0.40) & (z < 1.45) & (r < 1.30)
        for f in mf: m &= np.abs(c - f).max(1) > 0.012
        if not m.any(): continue
        wand = rand * np.interp(z, [0.40, 1.0, 1.09], [1.0, 1.045, 1.0]); q = np.where(m & (r > wand), wand / np.maximum(r, 1e-6), 1.0)
        L[:, 0] *= q; L[:, 1] *= q; L[:, 2] = np.where(m & (z > zmax), zmax * hr, L[:, 2]); g.p[k] = (L @ Hd[:3, :3].T + Hd[:3, 3]).astype(np.float32)
    d = Geo().revolve([(hr * 0.03, hr * 1.1097), (1e-4, hr * 1.1104)], 8, (0.50, 0.50, 0.45)); I.add(g, d, g.Hd); return g          # die 4-mm-Oeffnung in der Deckelmitte schliessen
def landser(*a, **kw):
    """lechfeld.landser mit Haar unter der Muetze (fuer alle Soldaten dieser Szene)."""
    g = LF.landser(*a, **kw); return unter_muetze(g) if kw.get("muetze", True) else g

def stolz(g):
    """Wenzls offenes, stolzes Gesicht: die Mundwinkel heben sich ein wenig (kleines Laecheln). KEINE Wangenscheiben (Rueckmeldung Runde 3: von der Seite haesslich)."""
    import kopf
    if kopf.OHNE: return g
    hr = g.hr; e = Geo(); c = (0.50, 0.28, 0.24)
    for sd in (1, -1): I.limb(e, (hr * 0.900, sd * hr * 0.165, -hr * 0.442), (hr * 0.872, sd * hr * 0.245, -hr * 0.395), hr * 0.021, hr * 0.015, c, 5)
    I.add(g, e, g.Hd); return g
def schmal(g, f=0.94):
    """Figur etwas schmaler (Wenzl: der Juengste, schmaechtiger als die Nachbarn): quer zur Blickrichtung gestaucht, Haende/Fuesse wandern mit."""
    for k in range(len(g.p)): P = np.array(g.p[k], np.float32); P[:, 1] *= f; g.p[k] = P
    for nm in ("hands", "feet", "knees"):
        if hasattr(g, nm): setattr(g, nm, [None if q is None else np.asarray(q, float) * (1.0, f, 1.0) for q in getattr(g, nm)])
    return g
def wenzl_soldat(**kw):
    """Josef Wenzl in Uniform, wie er in dieser Szene ueberall aussieht: Gesicht und blonde Straehne aus front.wenzl_zuege (gemeinsame Vorgabe), dazu das kleine
    Laecheln; 1,64 m und schmaler als die Nachbarn (1,74 m). Keine Wangen."""
    kw.setdefault("h", 1.64); kw.setdefault("art", 2); return schmal(stolz(landser(None, rucksack=False, wenzl=True, nah=True, **kw)))

def reiter(art=0, rock=(0.47, 0.47, 0.42)):
    """Offizier ZU PFERD mit Sattel (zu leben.pferd, Widerrist 1,55 m; Ursprung = Boden unter dem Sattel, Blick +x): er SITZT rittlings – Oberschenkel schraeg nach vorn
    unten am Pferdeleib, Unterschenkel haengen, Fuesse in Steigbuegeln an Riemen; die Haende halten die Zuegel vor dem Sattelknopf. (Rueckmeldung Runde 3: die
    alten Reiter hatten keine Beine.)"""
    z0 = 1.06; f = landser(None, rucksack=False, nah=False, art=art, coat=rock, sit=True, seat=0.46, beine=((0.20, -0.38), (0.13, -0.80)), gratsche=0.25, reach=((0.36, 0.07, 0.66), (0.36, -0.07, 0.66)), lean=0.02, h=1.76)
    g = Geo(); led = (0.20, 0.14, 0.09); g.box((-0.32, -0.29, 1.44), (0.28, 0.29, 1.52), led); g.box((-0.36, -0.31, 1.30), (0.32, 0.31, 1.45), (0.36, 0.38, 0.33)); I.limb(g, (0.26, 0, 1.50), (0.30, 0, 1.60), 0.05, 0.035, led, 6)
    for k, sd in enumerate((1, -1)):
        fu = np.asarray(f.feet[k], float) + (0.0, 0.0, z0); I.limb(g, (0.02, sd * 0.31, 1.46), (fu[0] + 0.02, fu[1] + sd * 0.055, fu[2] - 0.02), 0.014, 0.012, led, 4)                 # Steigbuegelriemen
        g.box((fu[0] - 0.02, fu[1] - 0.065, fu[2] - 0.115), (fu[0] + 0.16, fu[1] + 0.065, fu[2] - 0.09), (0.62, 0.62, 0.60))                                              # Buegeltritt
        for dy in (-0.065, 0.065): I.limb(g, (fu[0] + 0.07, fu[1] + dy, fu[2] - 0.10), (fu[0] + 0.03, fu[1] + sd * 0.055 * 0 + dy * 0.6, fu[2] + 0.03), 0.010, 0.010, (0.62, 0.62, 0.60), 4)
        h_ = np.asarray(f.hands[k], float) + (0.0, 0.0, z0); I.limb(g, tuple(h_), (1.02, sd * 0.06, 1.66), 0.008, 0.008, led, 4)                                           # Zuegel zum Gebiss
    I.put(g, f, 0.0, 0.0, z0); return g

def zivil(art, typ=None, kopf=None, wenzl=False, **kw):
    """Zivilfigur Nummer art. typ aus TYPEN (sonst nach art gemischt); kopf = Kopfbedeckung (None = passend zum Typ, "" = barhaeuptig).
    Weitere Angaben (walk, arms, reach, lean, nod, turn, sit, h …) gehen an innen.figur. Rueckgabe wie figur (hands, Hd, T, hr, s)."""
    if typ is None: typ = ("herr", "arbeiter", "bauer", "herr", "arbeiter", "alter")[int(_v(art, 0) * 6) % 6]
    frau = typ in ("frau", "baeuerin", "maedel"); kind = typ in ("bub", "maedel"); haar = _w(HAAR, art, 1)
    if typ == "alter": haar = (0.66, 0.65, 0.63)
    if wenzl: typ = "bauer"; haar = front.WENZL_HAAR; kw.setdefault("h", 1.66); kw.setdefault("coat", (0.36, 0.31, 0.24)); kw.setdefault("legs", (0.21, 0.20, 0.18))
    if frau:
        dunkel = typ == "baeuerin" or _v(art, 2) < 0.3; rock = _w(ROCK, art, 3); kw.setdefault("coat", tuple(c * 0.9 for c in rock) if dunkel else _w(BLUSE, art, 4)); kw.setdefault("legs", rock)
        kw.setdefault("h", 1.18 + 0.16 * _v(art, 5) if kind else 1.56 + 0.10 * _v(art, 5)); kw.setdefault("style", "zopf" if kind else "dutt"); kw.setdefault("shoes", (0.12, 0.10, 0.09))
    else:
        if typ in ("arbeiter", "bub"): kw.setdefault("coat", _w(HEMD, art, 4)); kw.setdefault("legs", _w(((0.30, 0.26, 0.21), (0.22, 0.22, 0.24), (0.34, 0.31, 0.26)), art, 3))
        else: c = _w(ANZUG, art, 4); kw.setdefault("coat", c); kw.setdefault("legs", tuple(x * (0.8 if _v(art, 6) < 0.6 else 1.25) for x in c))
        kw.setdefault("h", 1.16 + 0.20 * _v(art, 5) if kind else 1.64 + 0.17 * _v(art, 5)); kw.setdefault("style", "topf" if kind else "kurz")
    kw.setdefault("hair", haar); kw.setdefault("collar", False)
    g = I.figur(**kw); s = g.s; hr = g.hr; d = Geo(); coat = np.asarray(kw["coat"], float)
    bart = None if (frau or kind or wenzl) else ("schnauz" if _v(art, 7) < (0.75 if typ == "alter" else 0.45) else None)
    LF.gesicht(g, art=art, bart=bart, haar=haar)
    if wenzl: front.wenzl_zuege(g); stolz(g)                                                   # dasselbe Gesicht wie in Uniform (blonde Straehne vorn rechts, helle Augen), keine Wangen
    if frau:                                                                                  # knoechellanger Rock (an der Huefte, schwingt beim Gehen nicht – die Schuhe sehen vor)
        if not kw.get("sit"):
            r = Geo(); r.revolve([(0.205 * s, 0.04 * s), (0.225 * s, -0.10 * s), (0.275 * s, -0.45 * s), (0.315 * s, -0.78 * s), (0.30 * s, -0.795 * s)], 20, kw["legs"]); I.add(g, r, I.tr(0, 0, g.hip_z) @ I.sc(0.80, 1.0, 1.0))
        if typ == "baeuerin" or _v(art, 8) < 0.35:                                             # Schuerze
            sz = Geo(); sz.revolve([(0.212 * s, -0.02 * s), (0.232 * s, -0.10 * s), (0.282 * s, -0.45 * s), (0.300 * s, -0.62 * s)], 20, (0.86, 0.85, 0.80) if _v(art, 9) < 0.6 else (0.30, 0.36, 0.52)); dd = sz.data().reshape(-1, 3, 10); ok = dd[:, :, 0].min(1) > 0.07 * s; h2 = Geo(); I.add(h2, dd[ok].reshape(-1, 10)); I.add(g, h2, I.tr(0, 0, g.hip_z) @ I.sc(0.80, 1.0, 1.0))
        if not kind: d.sphere((0.150 * s, 0, 0.555 * s), 0.018 * s, (0.80, 0.66, 0.28), 0.15, 8, 6)                                    # Brosche
    else:
        if typ in ("herr", "alter", "bauer"):                                                 # Hemdkragen, Knoepfe
            d.tris([[(0.139 * s, -0.045 * s, 0.585 * s), (0.139 * s, 0.045 * s, 0.585 * s), (0.150 * s, 0.0, 0.47 * s)]], WEISS)
            if typ != "bauer": I.limb(d, (0.146 * s, 0, 0.575 * s), (0.154 * s, 0, 0.45 * s), 0.014 * s, 0.020 * s, (0.30, 0.12, 0.12) if _v(art, 10) < 0.4 else (0.10, 0.10, 0.12), 5)
            for z in (0.18, 0.28, 0.38): d.sphere((0.66 * float(np.interp(z, [0.10, 0.28, 0.44], [0.187, 0.20, 0.225])) * s + 0.002 * s, 0.02 * s, z * s), 0.011 * s, tuple(coat * 0.45), 0.0, 6, 4)
        else:                                                                                 # Hosentraeger
            for sd in (1, -1): I.limb(d, (0.128 * s, sd * 0.075 * s, 0.02 * s), (0.118 * s, sd * 0.10 * s, 0.56 * s), 0.014 * s, 0.014 * s, (0.26, 0.20, 0.14), 5)
    I.add(g, d, g.T)
    if kopf is None:
        if wenzl: kopf = ""
        elif frau: kopf = "schleife" if kind and _v(art, 11) < 0.6 else "" if kind else "tuch" if typ == "baeuerin" else ("damenhut" if _v(art, 11) < 0.55 else "")
        else: kopf = ("kappe" if _v(art, 11) < 0.7 else "") if kind else {"herr": ("hut", "stroh", "hut")[int(_v(art, 11) * 3) % 3], "arbeiter": "kappe", "bauer": ("hut", "kappe")[int(_v(art, 11) * 2) % 2], "alter": "hut"}[typ]
    if kopf: kopfputz(g, kopf, None if kopf != "tuch" else _w(((0.72, 0.20, 0.18), (0.22, 0.26, 0.40), (0.86, 0.84, 0.78), (0.20, 0.20, 0.22)), art, 12), art)
    g.typ = typ; g.kopf = kopf; return schmal(g) if wenzl else g

# ---------------------------------------------------------------- Kleinigkeiten in der Hand (k: 0 = links, 1 = rechts); alles haengt an g.hands
def tuch(g, k=1, hoch=True, weh=0.0):
    """Weisses Taschentuch in der Hand (zwei gekreuzte Flaechen); weh = so weit (m) weht der freie Rand der Hand nach (quer, y)."""
    h = np.asarray(g.hands[k], float); a = 0.11; z = 0.05 if hoch else -0.12; Q = [[h + (-a, 0, z - a), h + (a, 0, z - a), h + (a * 0.7, 0.03 + weh, z + a), h + (-a * 0.8, -0.03 + weh, z + a)], [h + (0, -a, z - a), h + (0, a, z - a), h + (0.03, a * 0.8 + weh, z + a), h + (-0.03, -a * 0.7 + weh, z + a)]]
    g.quads(Q + [q[::-1] for q in Q], WEISS); return g
def strauss(g, k=1, art=0):
    """Kleiner Blumenstrauss: Stiele und bunte Bluetenkoepfe."""
    h = np.asarray(g.hands[k], float); I.limb(g, tuple(h + (0, 0, -0.10)), tuple(h + (0, 0, 0.10)), 0.018, 0.03, (0.20, 0.36, 0.16), 6)
    for j in range(7): a = j * 0.9 + art; g.sphere(tuple(h + (0.055 * math.cos(a), 0.055 * math.sin(a), 0.13 + 0.03 * (j % 3))), 0.038, ((0.88, 0.30, 0.32), (0.96, 0.88, 0.50), (0.94, 0.94, 0.96), (0.80, 0.50, 0.78))[(j + art) % 4], 0.0, 7, 5)
    return g
def koffer(g, k=0, pappe=True):
    """Pappkoffer oder verschnuertes Buendel am haengenden Arm."""
    h = np.asarray(g.hands[k], float); c = (0.50, 0.38, 0.24) if pappe else (0.60, 0.56, 0.46)
    if pappe: I.rbox(g, h + (-0.24, -0.075, -0.40), h + (0.24, 0.075, -0.05), c, 0.02); I.limb(g, tuple(h + (-0.06, 0, -0.05)), tuple(h + (0.06, 0, -0.05)), 0.012, 0.012, (0.20, 0.15, 0.10), 5)
    else: g.sphere(tuple(h + (0, 0, -0.22)), 0.17, c, 0.0, 10, 7); I.limb(g, tuple(h + (0, 0, -0.06)), tuple(h + (0, 0, -0.02)), 0.05, 0.02, c, 6)
    return g
def muetze_in_hand(g, k=0):
    h = np.asarray(g.hands[k], float); m = Geo(); m.revolve([(0.004, -0.03), (0.10, -0.03), (0.125, 0.0), (0.10, 0.04), (0.004, 0.045)], 14, (0.30, 0.27, 0.22)); I.add(g, m, I.tr(h[0] + 0.03, h[1], h[2] - 0.06) @ I.ry(1.2)); return g

def musikant(art, was, phase=0.0):
    """Blasmusiker der Stadtkapelle (dunkler Rock, Schirmmuetze): was = "trompete" | "tuba" | "klarinette" | "trommel" | "taktstock". phase 0..1 wiegt leicht mit."""
    w = 0.04 * math.sin(2 * math.pi * phase); mess = (0.86, 0.70, 0.26)
    if was == "trommel": kw = dict(reach=((0.34, 0.14, 1.02 + 0.07 * math.sin(2 * math.pi * phase)), (0.34, -0.14, 1.02 - 0.07 * math.sin(2 * math.pi * phase))))
    elif was == "tuba": kw = dict(reach=((0.30, 0.10, 1.16), (0.28, -0.10, 0.98)))
    elif was == "taktstock": kw = dict(reach=((0.34, 0.26, 1.30 + 0.10 * math.sin(2 * math.pi * phase)), (0.36, -0.28, 1.36 - 0.14 * math.sin(2 * math.pi * phase))))
    else: kw = dict(reach=((0.36, 0.05, 1.46), (0.30, -0.05, 1.46)))
    g = zivil(art, "herr", kopf="", coat=(0.16, 0.18, 0.26), legs=(0.13, 0.14, 0.18), lean=w * 0.5, nod=-0.05 if was != "trommel" else 0.1, **kw); hr = g.hr; m = Geo()
    m.revolve([(hr * 1.00, hr * 0.40), (hr * 1.02, hr * 0.80), (hr * 1.10, hr * 1.02), (hr * 0.6, hr * 1.12), (0.004, hr * 1.13)], 20, (0.16, 0.18, 0.26)); m.revolve([(hr * 1.03, hr * 0.44), (hr * 1.03, hr * 0.58)], 20, (0.70, 0.16, 0.14))
    m.box((hr * 0.75, -hr * 0.62, hr * 0.36), (hr * 1.48, hr * 0.62, hr * 0.42), (0.08, 0.08, 0.09)); I.add(g, m, g.Hd); L, Rr = np.asarray(g.hands[0], float), np.asarray(g.hands[1], float); mid = (L + Rr) / 2; mund = (g.Hd @ np.array((hr * 0.95, 0, -hr * 0.45, 1.0)))[:3]
    if was == "trompete": e = mund + (0.52, 0, -0.02); I.limb(g, tuple(mund), tuple(e), 0.014, 0.018, mess, 8); I.limb(g, tuple(e), tuple(e + (0.10, 0, 0)), 0.02, 0.085, mess, 12); I.limb(g, tuple(mid + (0, 0, -0.06)), tuple(mid + (0, 0, 0.04)), 0.03, 0.03, mess, 6)
    elif was == "klarinette": I.limb(g, tuple(mund), tuple(mund + (0.42, 0, -0.34)), 0.016, 0.024, (0.10, 0.09, 0.09), 8)
    elif was == "tuba":
        I.limb(g, tuple(mid + (-0.02, 0.06, -0.26)), tuple(mid + (-0.04, 0.10, 0.34)), 0.10, 0.07, mess, 12); I.limb(g, tuple(mid + (-0.04, 0.10, 0.34)), tuple(mid + (0.02, 0.14, 0.62)), 0.07, 0.24, mess, 14); I.limb(g, tuple(mund), tuple(mid + (-0.02, 0.04, 0.05)), 0.012, 0.016, mess, 6)
    elif was == "trommel":
        t = Geo(); t.revolve([(0.004, -0.11), (0.22, -0.11), (0.22, 0.11), (0.004, 0.11)], 18, (0.82, 0.80, 0.74)); t.revolve([(0.223, -0.09), (0.223, 0.09)], 18, (0.26, 0.36, 0.62)); I.add(g, t, I.tr(0.30, 0, 0.93) @ I.ry(0.35))
        for h_ in (L, Rr): I.limb(g, tuple(h_), tuple(h_ + (0.10, 0, -0.10)), 0.01, 0.008, (0.50, 0.38, 0.22), 4)
    elif was == "taktstock": I.limb(g, tuple(Rr), tuple(Rr + (0.10, 0, 0.26)), 0.008, 0.004, (0.92, 0.90, 0.84), 4)
    return g

def fahne(streifen, phase, b=2.3, h=0.46, quer=False):
    """Fahnentuch (haengt an der Stange bei x = 0, weht nach +x), streifen = Farben von oben nach unten (quer=True: von der Stange nach aussen), phase 0..1."""
    fg = Geo(); ph = 2 * math.pi * phase; nx = 12; U = np.linspace(0, 1, nx + 1); Yw = 0.20 * U * np.sin(U * 5.0 - ph) + 0.06 * U * np.sin(U * 11.0 - 2 * ph); n = len(streifen)
    for q in range(n):
        for i_ in range(nx):
            if quer and int(i_ * n / nx) != q: continue
            z1_, z0_ = (0.0, -n * h) if quer else (-q * h, -(q + 1) * h); a_, b_ = (0.06 + b * U[i_], Yw[i_]), (0.06 + b * U[i_ + 1], Yw[i_ + 1]); Q_ = [(a_[0], a_[1], z0_), (b_[0], b_[1], z0_), (b_[0], b_[1], z1_), (a_[0], a_[1], z1_)]; fg.quads([Q_, Q_[::-1]], streifen[q])
    return fg
BAYERN = ((0.92, 0.93, 0.95), (0.30, 0.52, 0.82)) * 2; REICH = ((0.08, 0.08, 0.09), (0.93, 0.93, 0.92), (0.78, 0.14, 0.12))
