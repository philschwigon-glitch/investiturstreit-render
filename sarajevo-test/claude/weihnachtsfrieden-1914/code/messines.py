"""Die Stellung vor Messines, Ende November / Anfang Dezember 1914 – Modell fuer die Vogelperspektive mit Lupen (Szene k_linie.py).
Echtes Gelaende (data/gelaende-front.npz, Koordinaten wie front.py: Meter um 50,7560 N / 2,8950 O, x Ost, y Nord): das Dorf Messines auf dem
flachen Ruecken (63 m), die Stellung unten am Westhang (31 m), dazwischen 1 km offener Vorderhang – deshalb Abloesung nur bei Nacht.

BELEGT (Sprechertext / allgemeine Lage): Dorf auf dem Ruecken, Stellung am Hang; Wasser im Graben, nachrutschender Lehm; Essen nur bei Dunkelheit;
Brustwehr – Draht – Grasstreifen – englischer Draht – Brustwehr – Graben; an manchen Stellen < 100 m; Regiment 16 traegt Muetzen mit grauem Ueberzug.
ANNAHMEN: Das Gelaende ist 1,6-fach UEBERHOEHT (UEB), damit Ruecken und Hang von oben lesbar sind. Genauer Verlauf beider Graeben (die deutsche
Linie laeuft wie in front.py bei x = -780 von Nord nach Sued; sie entsteht hier aus verstreuten Schuetzenloechern und ist deshalb unregelmaessig
geknickt, dazu Schulterwehren etwa alle 12 m (deutsch) bzw. 14 m (britisch, eigener Verlauf)), Abstand hier 92 m, Grabentiefe 1,2 m mit aufgesetzter Brustwehr (hohes Grundwasser), Wassertiefe 45 cm;
zwei Verbindungsgraeben den Hang hinunter (einer hinab, einer herauf), ihr Beginn am Hang; ueberdeckter Unterstand; Aussehen der Ruinen von
Messines (Kirche St. Nikolaus mit Turmstumpf und das Kloster/Institut als grosser Ruinenblock sind belegt, die Haeuser an den vier Strassen sind
Sinnbild); Antreteplatz des Regiments oestlich des Dorfs; alle Alltagsszenen (Schoepfer mit Eimer, Faschinen, Essentraeger zu zweit mit Kessel an
der Stange, Ratten, Kraehen, Fuhrwerk, Feldkueche). Die Aufstellung 3 000 Plaetze / 1 400 Mann (zwei Treffen zu je sechs Kompanien) ist ein SCHAUBILD, keine belegte Formation.
Ebenfalls angenommen: Gaerten, Hecken und Schuppen im Dorf, Ruebenfeld-Reste, Zaunstuecke und Stuempfe im Niemandsland, Pfuetzen, Leuchtkugel,
die Zahl der Maenner je Loch beim Eingraben, Wenzls Platz (Bucht bei y = 1004) und die Rutschstelle 12 m noerdlich davon.
Ausbau der Graeben (Sandsaecke, Laufroste teils unter Wasser, Unterstandseingaenge mit Zeltbahn, Schiessscharten, Leitern, Spanische Reiter) und
das Feld (Stoppelacker, Hecken, Kopfweiden, zerschossener Hof, hohes Gras, toter Baum, stehen gebliebener Wagen und Pflug im Niemandsland) sind
typische Bilder fuer Flandern im Winter 1914, nicht fuer diese Stelle belegt. Die Leuchtkugel (24 m, Rauchspur, sinkt, pendelt, treibt) ist angenommen. Die Haeuser an den Strassen sind durchweg beschaedigt dargestellt
(Ruinen oder halbe Daecher mit kahlen Sparren, Schutt auf der Strasse, Licht nur aus Kellerfenstern) – Grad der Zerstoerung Ende 1914 geschaetzt."""
import math, tote, os
import numpy as np
import drei
from drei import Geo
import innen as I, front, heimat, lechfeld as LF, leben as LB, bauten as B, volk as VK

UEB = 1.6; ZB = 31.0
XG, XB = -780.0, -872.0; Y0, Y1 = 640.0, 1400.0; YW = 1004.0; YR = 1016.0     # deutsche / britische Linie, Laenge der ausgebauten Graeben, Wenzls Bucht, Rutschstelle
MX, MY = front.MESSINES; KX = -330.0; YAB, YAUF = 1040.0, 944.0                # oberes Ende der Verbindungsgraeben, Muendungen (hinab / herauf)
LUECKEN = (772.0, 807.6)                                                       # Gassen im Draht (n_begegnung: Treffpunkt YM, Hecke YH)
DACH = (982.0, 991.0)                                                          # ueberdeckter Unterstand ueber dem Graben
FELD = (660.0, 1250.0); RANG, ROTTE, BLOCK = 1.3, 0.9, 12.0                    # Antreteplatz (Schaubild 3 000 Plaetze)
LEHM = np.array((0.47, 0.38, 0.24)); NASS = np.array((0.28, 0.23, 0.16)); SOHLE = np.array((0.19, 0.16, 0.12)); WASSER = (0.37, 0.37, 0.33)
FG = LF.FG; KH = np.array(front.KHAKI); HOLZ = (0.30, 0.22, 0.14)
PAL = np.array(((0.33, 0.27, 0.19), (0.42, 0.38, 0.25), (0.33, 0.37, 0.22), (0.36, 0.36, 0.23), (0.30, 0.33, 0.21), (0.40, 0.35, 0.23), (0.35, 0.29, 0.20), (0.34, 0.38, 0.23)))
STR = [[(MX, MY), (-2200.0, 600.0), (-5200.0, 300.0)], [(MX, MY), front.xy(50.752, 2.899), front.ST_YVON], [(MX, MY), (MX - 300, MY + 900), front.WIJTSCHATE], [(MX, MY), (3000.0, 1400.0)]]
#        d      Huegel Schnitt Art (0 Gelaende, 1 Aufwurf, 2 Wand, 3 Auftritt, 4 Sohle); d < 0 = Feindseite
PROF_F = np.array(((-5.6, 0, 0, 0), (-4.8, 0, 0, 0), (-3.5, 0.40, 0, 1), (-2.3, 0.72, 0, 1), (-1.3, 0.74, 0, 1), (-1.05, 0.60, 0, 2), (-0.98, 0, 0.70, 3), (-0.50, 0, 0.70, 3), (-0.47, 0, 1.20, 4), (0.50, 0, 1.20, 4),
                   (0.68, 0.22, 0, 2), (1.5, 0.38, 0, 1), (3.2, 0.14, 0, 1), (4.8, 0, 0, 0), (5.6, 0, 0, 0)))
PROF_K = np.array(((-5.6, 0, 0, 0), (-4.8, 0, 0, 0), (-2.6, 0.28, 0, 1), (-1.2, 0.36, 0, 1), (-0.72, 0.24, 0, 2), (-0.50, 0, 1.5, 4), (0.50, 0, 1.5, 4), (0.72, 0.24, 0, 2), (1.2, 0.36, 0, 1), (2.6, 0.28, 0, 1), (4.8, 0, 0, 0), (5.6, 0, 0, 0)))
TIEF_F, STUFE, TIEF_K, WT = 1.20, 0.70, 1.5, 0.44

def sm(x, a, b): u = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def s1(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
rausch = front._rausch
def _hash(a, b, c=0.0): return np.abs(np.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453) % 1.0
def zack(y, per, amp):
    """Schulterwehr-Verlauf: Buchten (um YW + per*k ohne Versatz) und dazwischen um 2*amp feindwaerts versetzte Buchten, Uebergang 1,6 m."""
    u = ((np.asarray(y, float) - YW) / per) % 1.0; tri = np.abs(u * 2 - 1) * 2 - 1; v = np.clip(tri * (per / 2 / 1.6), -1, 1) * 0.5 + 0.5; return amp * (v * v * (3 - 2 * v) - 1.0)
def _achse(teile): return np.concatenate([np.arange(a, b, st) for a, b, st in teile] + [[teile[-1][1]]])
def _segdist(X, Y, P):
    """Abstand der Punkte (X, Y) vom Linienzug P."""
    D = np.full(np.shape(X), 1e9)
    for (ax, ay), (bx, by) in zip(P[:-1], P[1:]):
        ex, ey = bx - ax, by - ay; u = np.clip(((X - ax) * ex + (Y - ay) * ey) / (ex * ex + ey * ey), 0, 1); D = np.minimum(D, np.hypot(X - ax - u * ex, Y - ay - u * ey))
    return D
def _netz(g, P, C, k=None):
    Q = np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]], 2); CQ = np.stack([C[:-1, :-1], C[1:, :-1], C[1:, 1:], C[:-1, 1:]], 2)
    Q = Q[k] if k is not None else Q.reshape(-1, 4, 3); CQ = CQ[k] if k is not None else CQ.reshape(-1, 4, 3)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]])); return g

# ------------------------------------------------------------------------------------------------------------- Figuren und Geraet
def fahrt(keys, t):
    """Kamerafahrt ohne Ueberschwingen (monotone Hermite-Kurve je Groesse; Abstand logarithmisch). keys: (t, (x, y, z, Abstand, Azimut, Hoehenwinkel, Bildwinkel))."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2)); h = np.diff(T)[:, None]; d = np.diff(V, axis=0) / h
    M = np.zeros_like(V); ok = d[:-1] * d[1:] > 0; w1 = 2 * h[1:] + h[:-1]; w2 = h[1:] + 2 * h[:-1]
    M[1:-1] = np.where(ok, (w1 + w2) / (w1 / np.where(ok, d[:-1], 1.0) + w2 / np.where(ok, d[1:], 1.0)), 0.0)
    hh = T[i + 1] - T[i]; u = (t - T[i]) / hh; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * hh * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * hh * M[i + 1]
    return drei.Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])
def blick(auge, az, el, d=20.0, fov=38.0):
    """Schluesselbild aus Augpunkt und Blickrichtung (el > 0 = nach unten)."""
    a, e = math.radians(az), math.radians(el); return (auge[0] + math.sin(a) * math.cos(e) * d, auge[1] + math.cos(a) * math.cos(e) * d, auge[2] - math.sin(e) * d, d, az, el, fov)

# ------------------------------------------------------------------------------------------------------------- Figuren: Runde 3
WENZL_H = 1.67                                                                                  # Wenzl ist 18, etwas kleiner und schmaler als seine Nachbarn
def _deckel(g):
    """Muetzenloch schliessen (Kopfsystem g.Hd): kleine Scheibe in der Deckelmitte jeder Wachstuchmuetze."""
    hr = g.hr; d = Geo().revolve([(hr * 0.03, hr * 1.1097), (1e-4, hr * 1.1104)], 8, (0.50, 0.50, 0.45)); I.add(g, d, g.Hd); return g
def wenzl_gesicht(g, sorge=0.0, blick=0.0):
    """Wenzls Gesicht (in JEDER Einstellung gleich; Vorgabe Runde 3): helle Augaepfel mit dunkler Pupille, helle Brauen, kleine Nase, angedeuteter Mund,
    KEINE Wangenscheiben. sorge 0..1 hebt die inneren Brauenenden (Unbehagen/Angst), blick = Pupillen seitlich (-1..1, + = nach links)."""
    import kopf
    if kopf.OHNE: return LF.gesicht(g, art=2, haar=front.WENZL_HAAR)                             # Runde 7e: ohne Gesicht
    hr = g.hr; e = Geo(); haut = np.array(I.SKIN, float); blond = np.array(front.WENZL_HAAR) * 0.92
    for sd in (1, -1):
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.93, 0.92, 0.88), 0.0, 10, 7); I.add(e, a_, I.tr(hr * 0.865, sd * hr * 0.34, hr * 0.10) @ I.sc(hr * 0.075, hr * 0.105, hr * 0.085))
        p_ = Geo(); p_.sphere((0, 0, 0), 1.0, (0.13, 0.17, 0.22), 0.0, 8, 6); I.add(e, p_, I.tr(hr * 0.918, sd * hr * 0.335 + hr * 0.035 * blick, hr * 0.095) @ I.sc(hr * 0.032, hr * 0.050, hr * 0.060))
        I.limb(e, (hr * 0.925, sd * hr * 0.20, hr * (0.262 + 0.05 * sorge)), (hr * 0.875, sd * hr * 0.49, hr * (0.262 - 0.035 * sorge)), hr * 0.026, hr * 0.018, blond, 5)
        o_ = Geo(); o_.sphere((0, 0, 0), 1.0, haut * 0.96, 0.0, 6, 5); I.add(e, o_, I.tr(hr * 0.02, sd * hr * 0.97, hr * 0.02) @ I.sc(hr * 0.10, hr * 0.05, hr * 0.15))
    I.limb(e, (hr * 0.935, 0, hr * 0.10), (hr * 1.015, 0, hr * -0.115), hr * 0.036, hr * 0.058, haut * 0.96, 6)
    I.limb(e, (hr * 0.91, -hr * 0.135, hr * (-0.445 - 0.012 * sorge)), (hr * 0.915, 0.0, hr * -0.452), hr * 0.018, hr * 0.022, (0.66, 0.38, 0.33), 5); I.limb(e, (hr * 0.915, 0.0, hr * -0.452), (hr * 0.91, hr * 0.135, hr * (-0.445 - 0.012 * sorge)), hr * 0.022, hr * 0.018, (0.66, 0.38, 0.33), 5)
    I.add(g, e, g.Hd); return g
def straehne(g):
    """Die blonde Straehne schaut vorn rechts unter dem Muetzenrand hervor (in jeder Szene gleich)."""
    import kopf
    if kopf.OHNE: return g
    hr = g.hr; e = Geo(); c = front.WENZL_HAAR
    I.limb(e, (hr * 0.80, -hr * 0.60, hr * 0.37), (hr * 0.905, -hr * 0.42, hr * 0.30), hr * 0.085, hr * 0.065, c, 6); I.limb(e, (hr * 0.905, -hr * 0.42, hr * 0.30), (hr * 0.955, -hr * 0.22, hr * 0.285), hr * 0.065, hr * 0.03, c, 6)
    I.limb(e, (hr * 0.84, -hr * 0.52, hr * 0.37), (hr * 0.90, -hr * 0.50, hr * 0.235), hr * 0.06, hr * 0.022, c, 5); I.add(g, e, g.Hd); return g
def wenzl_fig(gewehr=None, rucksack=True, muetze=True, sorge=0.0, blick=0.0, **kw):
    """Josef Wenzl als Landser des R.I.R. 16: blond, jung, schmal; Gesicht und Straehne wie oben. Rueckgabe wie innen.figur (hands, Hd, T, hr, s)."""
    kw.setdefault("h", WENZL_H); kw.setdefault("shoes", (0.30, 0.20, 0.12)); f = front.soldat(muetze=False, wenzl=True, nah=None, **kw); wenzl_gesicht(f, sorge, blick); LF.ausruestung(f, gewehr, rucksack, muetze)
    if muetze: VK.unter_muetze(f); straehne(f)
    S = I.sc(0.96, 0.925, 1.0); g = Geo(); I.add(g, f, S); g.hands = tuple((S @ np.array((*h, 1.0)))[:3] for h in f.hands); g.Hd = S @ np.asarray(f.Hd, float); g.T = S @ np.asarray(f.T, float); g.hr = f.hr; g.s = f.s
    for k in ("head", "hip_z"):
        if hasattr(f, k): setattr(g, k, getattr(f, k))
    return g
def landser(gewehr=None, rucksack=True, wenzl=False, nah=True, muetze=True, art=None, bart=None, **kw):
    """lechfeld.landser fuer diese Szenen: Haar unter der Muetze, Deckel geschlossen (volk.unter_muetze); wenzl=True -> wenzl_fig."""
    if wenzl: return wenzl_fig(gewehr, rucksack, muetze, **kw)
    g = LF.landser(gewehr, rucksack, False, nah, muetze, art, bart, **kw); return VK.unter_muetze(g) if muetze else g
def schreiber_kopf(f):
    """Der Mann aus der 1. Kompanie (bleibt UNBENANNT) sieht aus wie in abteil.schreiber: voller dunkler Schnurrbart mit ausgezogenen Enden, dunkle Straehne."""
    dunkel = (0.09, 0.075, 0.065); hr = f.hr; b = Geo()
    for sd in (1, -1):
        I.limb(b, (hr * 0.965, sd * hr * 0.02, hr * -0.30), (hr * 0.90, sd * hr * 0.30, hr * -0.36), hr * 0.085, hr * 0.060, dunkel, 6); I.limb(b, (hr * 0.90, sd * hr * 0.30, hr * -0.36), (hr * 0.80, sd * hr * 0.52, hr * -0.33), hr * 0.060, hr * 0.022, dunkel, 6)
    I.limb(b, (hr * 0.90, -hr * 0.30, hr * 0.40), (hr * 0.94, hr * 0.22, hr * 0.31), hr * 0.07, hr * 0.045, dunkel, 5); I.add(f, b, f.Hd); return f

def brite(phase=None, **kw):
    """Britischer Infanterist 1914 als Mengenfigur: khaki, steife Schirmmuetze."""
    g = LF.mann(phase, col=KH, hut=tuple(KH * 0.92), hose=KH * 0.86, **kw)
    if not kw.get("liegt") and not kw.get("sitz"): s = Geo(); s.sphere((0, 0, 0), 1.0, (0.22, 0.17, 0.10), 0.0, 6, 3); I.add(g, s, I.tr(0.14, 0, 1.655) @ I.sc(0.085, 0.10, 0.014)); I.limb(g, (0.02, 0, 1.735), (0.02, 0, 1.75), 0.145, 0.15, tuple(KH * 0.92), 9)
    return g
def spaten(g, a, b, lang=0.50, blatt=0.20, breit=0.15):
    """Spaten: Stiel vom Griff a durch die zweite Hand b, dahinter das Blatt (aus den tatsaechlichen Haenden berechnet)."""
    a, b = np.asarray(a, float), np.asarray(b, float); e = (b - a) / max(1e-6, np.linalg.norm(b - a)); c = a + e * lang; I.limb(g, a - e * 0.06, c, 0.019, 0.017, (0.42, 0.31, 0.18), 6)
    M, _ = I._axis(c, c + e); bl = Geo(); bl.box((-breit / 2, -0.012, 0.0), (breit / 2, 0.012, blatt), (0.20, 0.20, 0.21)); I.add(g, bl, M); return c + e * blatt
def graeber(u, art=3, stand=True, wenzl=False, lang=None):
    """Schanzender (Blick +x). u = Umlauf 0..1: stoesst den Spaten in die Erde, hebt, wirft nach vorn. stand=False: kniend mit dem kurzen Infanteriespaten."""
    c = math.cos(2 * math.pi * u); s_ = math.sin(2 * math.pi * u); st = 0.5 - 0.5 * c
    if stand:
        hr = (0.26 + 0.06 * st, -0.12, 0.98 - 0.26 * st + 0.10 * max(0.0, s_)); hl = (0.50 + 0.10 * st, 0.06, 0.66 - 0.34 * st + 0.22 * max(0.0, -s_) * 0)
        f = landser(None, rucksack=False, wenzl=wenzl, nah=True, art=art, lean=0.26 + 0.30 * st, nod=0.25, step=0.5, reach=(hl, hr)); spaten(f, f.hands[1], f.hands[0], lang or 0.95, 0.24, 0.17)
    else:
        hr = (0.34 + 0.08 * st, -0.10, 0.52 - 0.16 * st); hl = (0.52 + 0.10 * st, 0.05, 0.36 - 0.20 * st)
        f = landser(None, rucksack=False, wenzl=wenzl, nah=True, art=art, kneel=True, lean=0.42 + 0.22 * st, nod=0.2, reach=(hl, hr)); spaten(f, f.hands[1], f.hands[0], lang or 0.42, 0.18, 0.14)
    return f
def eimerfigur(u, art=5, khaki=False):
    """Wasserschoepfer (Blick +x = zur Rueckwand), steht auf der Sohle. Umlauf: buecken und fuellen (0–0,25), heben (–0,45), ueber die Wand kippen (–0,70), zurueck.
    Der Eimer haengt zwischen den tatsaechlichen Haenden. Rueckgabe: (Figur, Tropfen-Geo oder None)."""
    tief = s1(0.0, 0.14, u) * (1 - s1(0.22, 0.42, u)); hoch = s1(0.25, 0.47, u) * (1 - s1(0.72, 0.95, u)); kipp = s1(0.46, 0.56, u) * (1 - s1(0.66, 0.76, u))
    z = 0.86 - 0.42 * tief + 0.62 * hoch; x = 0.34 + 0.10 * tief + 0.08 * hoch; kw = dict(coat=tuple(KH), legs=tuple(KH * 0.86)) if khaki else {}
    f = landser(None, rucksack=False, nah=True, art=art, muetze=not khaki, lean=0.10 + 0.55 * tief - 0.10 * hoch, nod=0.15 + 0.2 * tief, step=0.55 * tief, reach=((x, 0.15, z), (x, -0.15, z)), **kw) if not khaki else LF.gesicht(I.figur(h=1.74, style="kurz", shoes=(0.30, 0.20, 0.12), lean=0.10 + 0.55 * tief - 0.10 * hoch, nod=0.15 + 0.2 * tief, step=0.55 * tief, reach=((x, 0.15, z), (x, -0.15, z)), **kw), art)
    if khaki: m = Geo(); hr = f.hr; m.revolve([(hr * 1.0, hr * 0.42), (hr * 1.0, hr * 0.74), (hr * 1.30, hr * 0.86), (hr * 1.28, hr * 0.98), (1e-4, hr * 1.04)], 16, tuple(KH * 0.92)); m.box((hr * 0.7, -hr * 0.6, hr * 0.36), (hr * 1.5, hr * 0.6, hr * 0.42), (0.22, 0.17, 0.10)); I.add(f, m, f.Hd)
    hl, hr_ = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); c = (hl + hr_) / 2 + (0.06, 0, -0.04); M = I.tr(*c) @ I.ry(1.9 * kipp); e = Geo()
    e.revolve([(0.0, -0.30), (0.115, -0.30), (0.15, 0.0), (0.142, 0.0), (0.108, -0.285), (0.0, -0.285)], 12, (0.36, 0.37, 0.38))
    if tief < 0.5 and u < 0.56 and u > 0.12: e.revolve([(0.0, -0.06), (0.14, -0.06)], 12, WASSER)
    I.add(f, e, M); tr = None
    if 0.50 < u < 0.86:                                                                   # der Schwall: Tropfen auf Wurfbahnen vom Eimerrand
        tr = Geo(); p0 = (M @ np.array((0.14, 0.0, 0.0, 1.0)))[:3]
        for k in range(7):
            a = u - 0.50 - 0.022 * k
            if 0.0 < a < 0.30: tt = a * 2.6; tr.sphere((p0[0] + (0.9 + 0.12 * k) * tt, p0[1] + 0.05 * (k - 3) * tt, p0[2] + 0.3 * tt - 4.9 * tt * tt), 0.045 - 0.003 * k, (0.62, 0.66, 0.68), 0.0, 6, 4)
    return f, tr
def kessel(g, p, r=0.19, h=0.36):
    g.revolve([(0.0, 0.0), (r * 0.92, 0.0), (r, h * 0.5), (r * 0.95, h), (r * 0.99, h + 0.02), (r * 0.5, h + 0.06), (0.0, h + 0.07)], 12, (0.20, 0.21, 0.22), 0.0, (p[0], p[1], p[2] - h - 0.20))
    for sd in (-1, 1): I.limb(g, (p[0], p[1] + sd * r * 0.9, p[2] - 0.20), p, 0.012, 0.012, (0.15, 0.15, 0.16), 4)
def traegerpaar(ph):
    """Zwei Essentraeger hintereinander (Blick +x), der Kessel haengt an einer Stange auf ihren Schultern – Stange aus den tatsaechlichen Haenden."""
    g = Geo(); H = []
    for k, (x, art) in enumerate(((0.95, 4), (-0.95, 8))):
        f = landser(None, rucksack=False, nah=True, art=art, bart="schnauz" if k else None, walk=ph + 0.5 * k, tempo="schleichen", reach=((0.16, 0.24, 0.80) if k == 0 else None, (0.10, -0.20, 1.50)), h=1.74 - 0.04 * k)
        if k == 0: hl = np.asarray(f.hands[0], float); f.box((hl[0] - 0.06, hl[1] - 0.06, hl[2] - 0.30), (hl[0] + 0.06, hl[1] + 0.06, hl[2] - 0.08), (0.10, 0.10, 0.11)); f.box((hl[0] - 0.045, hl[1] - 0.045, hl[2] - 0.31), (hl[0] + 0.045, hl[1] + 0.045, hl[2] - 0.30), (1.0, 0.70, 0.35), 2.5); I.limb(f, hl, hl - (0, 0, 0.09), 0.01, 0.01, (0.1, 0.1, 0.1), 4)    # abgeblendete Laterne: Licht nur nach unten
        H.append(np.asarray(f.hands[1], float) + (x, 0, 0)); I.add(g, f, I.tr(x, 0, 0))
    a, b = H; e = (a - b) / np.linalg.norm(a - b); I.limb(g, b - e * 0.3, a + e * 0.3, 0.022, 0.022, (0.40, 0.30, 0.18), 6); m = (a + b) / 2; kessel(g, (m[0] + 0.03 * math.sin(4 * math.pi * ph), m[1], m[2] - 0.02)); return g
def ruine(r, w, d, hh, putz):
    """Ausgebranntes Haus: Mauern in unterschiedlicher Hoehe, ein Giebelstumpf, leere Fensterhoehlen, Schutt, verkohlte Balken."""
    g = Geo(); a, b = w / 2, d / 2; c = np.asarray(putz, float); ru = c * 0.55 + np.array((0.10, 0.09, 0.08))
    for (x0, y0, x1, y1, nx, ny) in ((-a, -b, a, -b + 0.4, 0, -1), (-a, b - 0.4, a, b, 0, 1), (-a, -b, -a + 0.4, b, -1, 0), (a - 0.4, -b, a, b, 1, 0)):
        n = 3; L = (x1 - x0) if ny else (y1 - y0)
        for k in range(n):
            h = hh * r.uniform(0.25, 1.05); u0, u1 = k / n, (k + 1) / n
            p0 = (x0 + (L * u0 if ny else 0), y0 + (0 if ny else L * u0), -0.6); p1 = (x0 + (L * u1 if ny else 0.4), y0 + (0.4 if ny else L * u1), h); g.box(p0, p1, c * r.uniform(0.85, 1.0))
            if h > 2.4: xm, ym = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2; e = 0.26; g.box((xm - (0.5 if ny else e), ym - (e if ny else 0.5), 1.0), (xm + (0.5 if ny else e), ym + (e if ny else 0.5), 2.2), (0.06, 0.05, 0.05))
    if r.random() < 0.7: gy = b - 0.2 if r.random() < 0.5 else -b + 0.2; g.tris([[(-a, gy, hh), (a, gy, hh), (0.0, gy, hh + 0.5 * w)], [(a, gy, hh), (-a, gy, hh), (0.0, gy, hh + 0.5 * w)]], c * 0.9); g.box((-a, gy - 0.2, -0.6), (a, gy + 0.2, hh), c * 0.92)
    g.box((-a + 0.4, -b + 0.4, -0.6), (a - 0.4, b - 0.4, 0.25), ru * 0.5)
    for k in range(5): s = Geo(); s.sphere((0, 0, 0), 1.0, ru * r.uniform(0.8, 1.2), 0.0, 6, 4); I.add(g, s, I.tr(r.uniform(-a, a) * 1.1, r.uniform(-b, b) * 1.1, 0.1) @ I.sc(r.uniform(0.8, 1.8), r.uniform(0.8, 1.8), r.uniform(0.3, 0.7)))
    for k in range(3): x = r.uniform(-a + 0.6, a - 0.6); I.limb(g, (x, -b + 0.5, r.uniform(0.3, 1.2)), (x + r.uniform(-0.8, 0.8), b - 0.5, r.uniform(0.6, hh * 0.8)), 0.11, 0.10, (0.09, 0.08, 0.07), 4)
    return g
def haus(r, w, d, hh, putz, rot, licht=False):
    """Zerschossenes, noch halb stehendes Haus (First laengs y): Mauern und beide Giebel stehen, das Dach ist nur noch auf einem Teil der Laenge da,
    darueber kahle, verkohlte Sparren; leere Fensterhoehlen, Schutt am Fuss. licht = ein abgeschirmt schimmerndes Kellerfenster."""
    g = Geo(); a, b = w / 2, d / 2; c = np.asarray(putz, float) * 0.82; f = hh + 0.5 * w; rot = np.asarray(rot, float) * 0.72; q_ = np.random.default_rng(int(w * 1000) + 7 * int(d * 1000)); kohl = np.array((0.10, 0.09, 0.08))
    for (x0, y0, x1, y1) in ((-a, -b, a, -b + 0.35), (-a, b - 0.35, a, b), (-a, -b, -a + 0.35, b), (a - 0.35, -b, a, b)): g.box((x0, y0, -0.6), (x1, y1, hh), c * q_.uniform(0.9, 1.0))
    g.box((-a + 0.35, -b + 0.35, -0.6), (a - 0.35, b - 0.35, 0.22), c * 0.42)
    for e in (-1, 1): q = [(-a, e * b, hh), (a, e * b, hh), (0.0, e * b, f)]; g.tris([q, q[::-1]], c * 0.95)
    e0 = 1 if q_.random() < 0.5 else -1; lang = q_.uniform(0.28, 0.5) * 2 * b; ya, yb = (b - lang, b + 0.3) if e0 > 0 else (-b - 0.3, -b + lang); ue = 0.3     # Dachrest an einem Ende
    for sd in (-1, 1):
        for k in range(5):                                                                    # Ziegelbaender, die Bruchkante gezackt
            u0, u1 = k / 5, (k + 1) / 5; x0, x1 = sd * (a + ue) * (1 - u0), sd * (a + ue) * (1 - u1); z0 = hh - 0.18 + (f - hh + 0.18) * u0; z1 = hh - 0.18 + (f - hh + 0.18) * u1; zk = q_.uniform(-1.3, 0.6); y0, y1 = (ya + zk, yb) if e0 > 0 else (ya, yb - zk)
            for dz, cc in ((0.0, rot * (0.9 + 0.12 * (k % 3))), (-0.12, kohl * 1.6)): qq = [(x0, y0, z0 + dz), (x1, y0, z1 + dz), (x1, y1, z1 + dz), (x0, y1, z0 + dz)]; g.quads([qq, qq[::-1]], cc)
    yo0, yo1 = (-b + 0.3, ya) if e0 > 0 else (yb, b - 0.3)                                    # offener Teil: Sparren, manche gebrochen, Firstbalken
    I.limb(g, (0, yo0 - 0.3, f - 0.05), (0, yo1 + 0.3, f - 0.05 - q_.uniform(0.0, 0.5)), 0.09, 0.08, kohl, 5)
    for y in np.arange(yo0 + 0.4, yo1 - 0.2, 1.15):
        for sd in (-1, 1):
            z_ = q_.random()
            if z_ < 0.22: continue
            u = 1.0 if z_ > 0.5 else q_.uniform(0.4, 0.8); I.limb(g, (sd * (a + 0.1), y, hh - 0.05), (sd * (a + 0.1) * (1 - u), y + q_.uniform(-0.15, 0.15), hh + (f - hh) * u - 0.05), 0.075, 0.065, kohl * q_.uniform(0.9, 1.5), 4)
    for k in range(int(r.integers(1, 4))):                                                 # Granatloecher im Dachrest: dunkle Flecken 6 cm ueber den Ziegeln
        sd = r.choice([-1, 1]); u = r.uniform(0.25, 0.75); y = r.uniform(-b * 0.7, b * 0.7); x = sd * (a + 0.3) * (1 - u); z = hh - 0.18 + (f - hh + 0.18) * u; s = Geo(); s.sphere((0, 0, 0), 1.0, (0.05, 0.05, 0.05), 0.0, 7, 4); sx, sy = r.uniform(0.5, 0.9), r.uniform(0.6, 1.1)
        if ya + 1.6 < y < yb - 1.0: I.add(g, s, I.tr(x, y, z + 0.05) @ I.ry(sd * math.atan2(f - hh, a)) @ I.sc(sx, sy, 0.06))
    for e in (-1, 1):                                                                         # leere Fensterhoehlen
        for y in np.arange(-b + 1.6, b - 1.0, 2.6): g.box((e * a - 0.06, y - 0.45, 1.0), (e * a + 0.06, y + 0.45, 2.2), (0.05, 0.045, 0.045))
    for k in range(5):                                                                        # Schutt am Fuss der Mauern (unter dem offenen Teil)
        sp = Geo(); sp.sphere((0, 0, 0), 1.0, (c * 0.55 + 0.05) * q_.uniform(0.8, 1.15), 0.0, 6, 4); sd = 1 if q_.random() < 0.5 else -1; I.add(g, sp, I.tr(sd * (a + q_.uniform(0.3, 1.0)), q_.uniform(yo0, yo1), 0.05) @ I.sc(q_.uniform(0.5, 1.2), q_.uniform(0.6, 1.5), q_.uniform(0.25, 0.6)))
    if licht: g.quads([[(a + 0.06, -0.40, 0.12), (a + 0.06, 0.40, 0.12), (a + 0.06, 0.40, 0.42), (a + 0.06, -0.40, 0.42)]], (1.0, 0.66, 0.30), 0.8)
    return g
def kahl(r, gr=1.0, stumpf=False):
    """Kahler Winterbaum (Stamm, Aeste, Zweige – nichts duenner als 6 cm) oder zerschossener Stumpf."""
    g = Geo(); c = np.array((0.17, 0.14, 0.11)); hh = (r.uniform(1.6, 3.2) if stumpf else r.uniform(3.5, 5.0)) * gr; I.limb(g, (0, 0, -0.4), (r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2), hh), 0.24 * gr, 0.15 * gr, c, 6)
    if stumpf: I.limb(g, (0, 0, hh), (0.5 * gr, 0.2, hh + 0.9 * gr), 0.10, 0.03, c * 1.3, 4); return g
    for k in range(7):
        a = k * 0.9 + r.uniform(-0.3, 0.3); z0 = hh * r.uniform(0.6, 1.0); L = r.uniform(2.0, 3.6) * gr; e = np.array((math.cos(a) * 0.7, math.sin(a) * 0.7, 0.72)); p1 = np.array((0, 0, z0)) + e * L; I.limb(g, (0, 0, z0), p1, 0.10 * gr, 0.05 * gr, c, 5)
        for j in range(3): a2 = a + r.uniform(-0.9, 0.9); I.limb(g, p1 - e * L * 0.35 * j, p1 - e * L * 0.35 * j + np.array((math.cos(a2) * 0.6, math.sin(a2) * 0.6, 0.9)) * r.uniform(1.0, 1.8) * gr, 0.05 * gr, 0.03 * gr, c * 1.15, 4)
    return g

# ------------------------------------------------------------------------------------------------------------- das Modell
class Messines:
    NP = 16
    def __init__(self, R):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-front.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"]); self.tmp = {}; self._schatten = None
        self._linien(); self._gelaende(); self._graeben(); self._dorf(); self._klein(); self._feld(); self._leute(); self._himmel()

    def H(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1; u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return ZB + UEB * (Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv - ZB)

    # --------------------------------------------------------------------------------------------- Verlauf der Graeben
    def _linien(self):
        def lochreihe(r, x0, fest):
            ys = [Y0 + 3.0]
            while ys[-1] < Y1 - 12.0: ys.append(ys[-1] + r.uniform(8.0, 12.5))
            ys = np.array(ys); xs = x0 + r.uniform(-2.6, 2.6, len(ys))
            for f in fest: k = int(np.argmin(np.abs(ys - f))); ys[k] = f
            w = np.ones(len(ys))
            for f in fest: w *= sm(np.abs(ys - f), 5.0, 16.0)
            return np.stack([x0 + (xs - x0) * w, ys], 1)
        self.loch = lochreihe(np.random.default_rng(1914), XG, (YW, YAB, YAUF, 986.0)); self.loch_b = lochreihe(np.random.default_rng(1915), XB, (YW,))
        def dicht(L, zus=()):
            P = front._glatt(np.concatenate([[(L[0, 0], Y0)], L, [(L[-1, 0], Y1)]]), 2); yd = np.unique(np.concatenate([np.arange(Y0, Y1 + 0.01, 0.6), np.asarray(zus, float)])); return np.stack([np.interp(yd, P[:, 1], P[:, 0]), yd], 1)
        self.pg = dicht(self.loch, [YAB - 0.75, YAB + 0.75, YAUF - 0.75, YAUF + 0.75]); self.pb = dicht(self.loch_b); self.pg[:, 0] += 2 * zack(self.pg[:, 1], 12.0, 0.7); self.pb[:, 0] -= 2 * zack(self.pb[:, 1], 14.0, 0.8)
        r = np.random.default_rng(7); self.th = r.uniform(0.0, 1.2, len(self.loch)); self.tk = np.where(np.arange(len(self.loch) - 1) % 3 == 1, 5.6, 4.2) + r.uniform(-0.3, 0.3, len(self.loch) - 1)
        self.th_b = r.uniform(0.2, 1.6, len(self.loch_b)); self.tk_b = 4.6 + r.uniform(-0.5, 0.9, len(self.loch_b) - 1)
        self.pk = []                                                                         # Verbindungsgraeben: vom Hang (KX) im Zickzack zur Muendung
        for yj, ye in ((YAB, 1000.0), (YAUF, 932.0)):
            xf = XG + 0.5; xs = np.arange(KX, xf + 30.0, -19.0); L = [(x, ye + (yj - ye) * (KX - x) / (KX - xf) + (5.0 if k % 2 else -5.0) * (k > 0)) for k, x in enumerate(xs)] + [(xf + 9.0, yj), (xf, yj)]
            P = front._glatt(np.array(L), 2); xd = np.arange(xf, KX + 0.01, 0.7); self.pk.append(np.stack([xd, np.interp(xd, P[::-1, 0], P[::-1, 1])], 1))
        D = np.array(front._D); n_ = D[D[:, 1] > Y1 + 300]; s_ = D[D[:, 1] < Y0 - 300]
        def ganz(P, dx): return front._glatt(np.concatenate([n_ + (dx, 0), [(P[-1, 0], Y1 + 70.0)], P[::-60], P[:1], [(P[0, 0], Y0 - 70.0)], s_ + (dx, 0)]), 3)
        self.fern_d = ganz(self.pg, 0.0); self.fern_b = ganz(self.pb, XB - XG - 50.0); fy = self.fern_b[:, 1]; self.fern_b[:, 0] += (34.0 * np.sin(fy / 420.0) + 16.0 * np.sin(fy / 130.0 + 1.0)) * sm(np.abs(fy - 1020.0), 420.0, 800.0)                    # ganze Linien (Nord -> Sued) fuer die rote Linie und die Spur im Gelaende
    def gx(self, y): return np.interp(y, self.pg[:, 1], self.pg[:, 0])
    def bx(self, y): return np.interp(y, self.pb[:, 1], self.pb[:, 0])
    def ky(self, k, x): return np.interp(x, self.pk[k][:, 0], self.pk[k][:, 1])
    def kg(self, x): return sm(x, KX, KX - 9.0)                                            # Verbindungsgraben laeuft am oberen Ende als Rampe aus
    def grab(self, s, y, brit=False):
        """Wie weit der Graben an der Stelle y ausgehoben ist (0..1) zur Graben-Uhr s: Loecher werden tiefer, wachsen in die Laenge, schliessen sich."""
        y = np.asarray(y, float)
        if s is None: return np.ones_like(y)
        L_, th, tk = (self.loch_b, self.th_b, self.tk_b) if brit else (self.loch, self.th, self.tk); vh = L_[:, 1]
        tief = sm((s - th) / 3.4, 0.0, 1.0) ** 0.8; halb = np.diff(vh) / 2 + 1.2; ext = 1.0 + (halb - 1.0) * sm(s, tk - 1.6, tk); D = y[..., None] - vh
        e = np.where(D >= 0, np.append(ext, 3.0), np.insert(ext, 0, 3.0)); return (sm(e - np.abs(D), 0.0, 1.1) * tief).max(-1)

    # --------------------------------------------------------------------------------------------- Boden
    def farbe(self, X, Y):
        """Winterflur im Regen als stetige Funktion: Schlaege mit weichen Raendern, Lehm an den Stellungen, der unbetretene Grasstreifen, Wege, Dorfgrund."""
        X = np.asarray(X, float); Y = np.asarray(Y, float); wx = X + 160 * (rausch(X, Y, 520.0, 21) - 0.5); wy = Y + 160 * (rausch(X + 300, Y, 520.0, 22) - 0.5)
        a = rausch(wx, wy * 1.5, 330.0, 31); b = rausch(wx * 1.4 + 900, wy, 250.0, 32); c = rausch(wx - 400, wy + 700, 190.0, 33); ka, kb, kc = (sm(q, 0.40, 0.60)[..., None] for q in (a, b, c))   # Schlaege gehen ueber 40-60 m weich ineinander ueber
        C = ((PAL[0] * (1 - ka) + PAL[1] * ka) * (1 - kb) + (PAL[2] * (1 - ka) + PAL[3] * ka) * kb) * (1 - 0.5 * kc) + ((PAL[4] * (1 - ka) + PAL[5] * ka) * (1 - kb) + (PAL[6] * (1 - ka) + PAL[7] * ka) * kb) * 0.5 * kc
        n1 = rausch(X, Y, 36.0, 3); n2 = rausch(X, Y, 5.0, 4); C = C * (0.86 + 0.18 * n1 + 0.10 * n2)[..., None]
        nah = sm(Y, Y0 - 120, Y0) * (1 - sm(Y, Y1, Y1 + 120)); G = self.gx(Y); Bx = self.bx(Y); lehm = LEHM * (0.80 + 0.25 * n2 + 0.12 * n1)[..., None]
        gras = np.array((0.37, 0.38, 0.24)) * (0.85 + 0.22 * n1 + 0.14 * n2)[..., None]; m = (sm(X, Bx + 16.0, Bx + 26.0) * (1 - sm(X, G - 26.0, G - 16.0)) * nah)[..., None]; C = C * (1 - 0.85 * m) + gras * 0.85 * m      # Niemandsland: hohes, fahles Gras
        m = (np.maximum(np.exp(-((X - G + 4.0) / 15.0) ** 2), np.exp(-((X - Bx - 4.0) / 15.0) ** 2)) * nah * 0.85)[..., None]; C = C * (1 - m) + lehm * m
        for k in (0, 1):
            xf = self.pk[k][0, 0]; m = (np.exp(-((Y - self.ky(k, X)) / 5.5) ** 2) * (X > xf - 3) * (1 - sm(X, KX, KX + 12)) * 0.7)[..., None]; C = C * (1 - m) + lehm * 0.9 * m
        m = (sm(_segdist(X, Y, np.array([(KX + 4, 1000.0), (-250.0, 964.0), (KX + 4, 932.0)])), 7.0, 2.0) * 0.6)[..., None]; C = C * (1 - m) + lehm * 0.8 * m       # Trampelpfade von der Strasse zu den Grabeneingaengen
        dr = np.hypot(X - MX, Y - MY); m = (sm(dr, 340.0, 180.0) * 0.55)[..., None]; C = C * (1 - m) + np.array((0.36, 0.33, 0.29)) * (0.85 + 0.3 * n2)[..., None] * m
        m = (sm(np.hypot((X - FELD[0]) / 1.4, Y - FELD[1]), 95.0, 60.0) * 0.55)[..., None]; C = C * (1 - m) + lehm * 0.85 * m
        ds = np.minimum.reduce([_segdist(X, Y, np.array(s)) for s in STR]); m = (sm(ds, 5.5, 2.2) * 0.85)[..., None]; C = C * (1 - m) + np.array((0.37, 0.34, 0.29)) * (0.9 + 0.2 * n2)[..., None] * m
        return C * (0.80 + 0.26 * sm(self.H(X, Y), ZB - 2.0, ZB + 50.0))[..., None]                 # die Senke ist nass und dunkler

    def _gelaende(self):
        R = self.R; r = np.random.default_rng(3)
        xs = _achse([(-1400, -960, 10), (-960, -900, 2.5), (-900, -760, 1.0), (-760, -320, 2.5), (-320, -100, 10), (-100, 560, 5), (560, 1000, 10)]); ys = _achse([(280, 640, 10), (640, 900, 2.5), (900, 1130, 1.0), (1130, 1400, 2.5), (1400, 1800, 10)])
        X, Y = np.meshgrid(xs, ys); Zg = self.H(X, Y); C = self.farbe(X, Y); self.krater = []
        while len(self.krater) < 80:                                                          # Granattrichter (nicht in den Graeben)
            x, y, rr = r.uniform(XB - 45, XG + 70), r.uniform(Y0 + 10, Y1 - 10), r.uniform(1.5, 3.3)
            if min(abs(x - self.gx(y)), abs(x - self.bx(y))) < 8.5 + rr or (x > XG and min(abs(y - self.ky(0, x)), abs(y - self.ky(1, x))) < 8.0 + rr) or abs(y - YW) < 6 and x > XB: continue
            if any(math.hypot(x - a, y - b) < rr + c + 1.0 for a, b, c, _ in self.krater): continue
            self.krater.append((x, y, rr, rr * r.uniform(0.26, 0.36)))
        for (x, y, rr, t) in self.krater:
            i0, i1 = np.searchsorted(xs, (x - 2.4 * rr, x + 2.4 * rr)); j0, j1 = np.searchsorted(ys, (y - 2.4 * rr, y + 2.4 * rr)); q = np.hypot(X[j0:j1, i0:i1] - x, Y[j0:j1, i0:i1] - y) / rr
            Zg[j0:j1, i0:i1] += -t * np.exp(-q ** 2) + 0.28 * t * np.exp(-((q - 1.3) / 0.35) ** 2); m = np.exp(-(q / 1.5) ** 2)[..., None] * 0.75; C[j0:j1, i0:i1] = C[j0:j1, i0:i1] * (1 - m) + NASS * 1.1 * m
        xm, ym = (X[:-1, :-1] + X[1:, 1:]) / 2, (Y[:-1, :-1] + Y[1:, 1:]) / 2; hx, hy = (X[1:, 1:] - X[:-1, :-1]) / 2, (Y[1:, 1:] - Y[:-1, :-1]) / 2; ok = np.ones(xm.shape, bool); inY = (ym > Y0) & (ym < Y1)
        ok &= ~(inY & (np.abs(xm - self.gx(ym)) < 1.45 + hx + 0.7 * hy)); ok &= ~(inY & (np.abs(xm - self.bx(ym)) < 1.45 + hx + 0.7 * hy))
        for k in (0, 1): ok &= ~((xm > XG) & (xm < KX - 1.5) & (np.abs(ym - self.ky(k, xm)) < 1.45 + hy + 0.7 * hx))
        g = _netz(Geo(), np.stack([X, Y, Zg], -1), C, ok)
        for (P0, P1) in ((np.stack([X[0], Y[0], Zg[0]], -1), None), (np.stack([X[-1], Y[-1], Zg[-1]], -1), None), (np.stack([X[:, 0], Y[:, 0], Zg[:, 0]], -1), None), (np.stack([X[:, -1], Y[:, -1], Zg[:, -1]], -1), None)):   # Schuerze am Rand
            Q = np.stack([P0[:-1], P0[1:], P0[1:] - (0, 0, 5.0), P0[:-1] - (0, 0, 5.0)], 1); g.quads(Q, (0.30, 0.29, 0.21))
        self.m_mitte = R.mesh(g)
        st = 2; Zf = self.Z[::st, ::st]; n = Zf.shape[0]; gl = np.linspace(-self.r, self.r, n); Xf, Yf = np.meshgrid(gl, gl); Pf = np.stack([Xf, Yf, ZB + UEB * (Zf - ZB)], -1); Cf = self.farbe(Xf, Yf)
        cx, cy = Xf[:-1, :-1] + self.d * st / 2, Yf[:-1, :-1] + self.d * st / 2; kf = ~((cx > xs[0]) & (cx < xs[-1]) & (cy > ys[0]) & (cy < ys[-1])); g = _netz(Geo(), Pf, Cf, kf)
        zr = ZB + UEB * (float(np.mean([Zf[0].mean(), Zf[-1].mean(), Zf[:, 0].mean(), Zf[:, -1].mean()])) - ZB) - 6.0; rr = self.r; F = 70000.0
        for (a, b, c_, d_) in (((-F, -F), (F, -F), (F, -rr), (-F, -rr)), ((-F, rr), (F, rr), (F, F), (-F, F)), ((-F, -rr), (-rr, -rr), (-rr, rr), (-F, rr)), ((rr, -rr), (F, -rr), (F, rr), (rr, rr))): g.quads([[(*a, zr), (*b, zr), (*c_, zr), (*d_, zr)]], (0.30, 0.31, 0.21))
        self.m_fern = R.mesh(g)
        g = Geo()                                                                             # Strassen als aufgelegte Baender (nur ausserhalb der Stellungen)
        for s in STR:
            P, _ = _dichtweg(np.array(s, float), 3.0); P = P[(np.abs(P[:, 0]) < 8600) & (np.abs(P[:, 1]) < 8600)]; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1) * 2.4
            A, B_ = P - N, P + N; za, zb = self.H(A[:, 0], A[:, 1]) + 0.12, self.H(B_[:, 0], B_[:, 1]) + 0.12; k = (P[:-1, 0] > XG + 45) | (P[:-1, 0] < XB - 45); c = np.array((0.38, 0.35, 0.30))[None] * (0.9 + 0.2 * rausch(P[:-1, 0], P[:-1, 1], 9.0, 5))[:, None]
            Q = np.stack([np.c_[A[:-1], za[:-1]], np.c_[A[1:], za[1:]], np.c_[B_[1:], zb[1:]], np.c_[B_[:-1], zb[:-1]]], 1); g.quads(Q[k], c[k])
        self.m_str = R.mesh(g)

    def band(self, P, g_, prof, sp=1.0, offen=None, zus=0.04):
        """Grabenband laengs der Mittellinie P (n, 2): Querschnitt prof, Ausbau g_ (n,) 0..1. offen = (Zeilenmaske, ab Profilpunkt): dort fehlt die Rueckseite (Muendung)."""
        T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([T[:, 1], -T[:, 0]], 1) * sp; d = prof[:, 0]; g_ = np.asarray(g_, float)[:, None]
        X = P[:, :1] + N[:, :1] * d[None]; Y = P[:, 1:2] + N[:, 1:2] * d[None]; Zg = self.H(X, Y); Z = Zg + zus + prof[None, :, 1] * g_ ** 0.7 - prof[None, :, 2] * g_; Z[:, 0] = Zg[:, 0] - 0.25; Z[:, -1] = Zg[:, -1] - 0.25
        C0 = self.farbe(X, Y); n2 = rausch(X, Y, 1.4, 7)[..., None]; art = prof[None, :, 3] + 0 * g_; w = np.clip(g_ * 3.0, 0, 1) ** 0.6 * (art > 0)
        Cl = np.where(art == 1, 1.0, 0.0)[..., None] * LEHM * (0.82 + 0.3 * n2) + np.where(art == 2, 1.0, 0.0)[..., None] * (LEHM * 0.55 + NASS * 0.45) * (0.85 + 0.25 * n2) + np.where(art == 3, 1.0, 0.0)[..., None] * NASS * (0.95 + 0.2 * n2) + np.where(art == 4, 1.0, 0.0)[..., None] * SOHLE
        C = C0 * (1 - w[..., None]) + Cl * w[..., None]; k = None
        if offen is not None: k = np.ones((len(P) - 1, len(d) - 1), bool); k[offen[0][:-1] & offen[0][1:], offen[1]:] = False
        return _netz(Geo(), np.stack([X, Y, Z], -1), C, k)
    def wasser(self, P, g_, prof, tief):
        """Wasserspiegel auf der Sohle (nur wo der Graben fertig ist)."""
        j = np.where(prof[:, 3] == 4)[0]; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([T[:, 1], -T[:, 0]], 1); z = self.H(P[:, 0], P[:, 1]) + 0.04 - tief + WT; k = (g_[:-1] > 0.98) & (g_[1:] > 0.98)
        A = np.c_[P + N * (prof[j[0], 0] - 0.02), z]; B_ = np.c_[P + N * (prof[j[-1], 0] + 0.02), z]; Q = np.stack([A[:-1], A[1:], B_[1:], B_[:-1]], 1)[k]; g = Geo(); wc = (np.array(NASS) * 0.62 + np.array(WASSER) * 0.18) if drei.LOOK else np.array(WASSER); g.quads(Q, wc[None] * (0.90 + 0.20 * rausch(P[:-1, 0][k], P[:-1, 1][k], 2.0, 9))[:, None]); return g   # Runde 7f: lehmtruebes Wasser statt hellgrauer Flaeche

    def _graeben(self):
        R = self.R; yg = self.pg[:, 1]; muend = (np.abs(yg - YAB) < 0.76) | (np.abs(yg - YAUF) < 0.76); self.muend = muend; jE = int(np.where(PROF_F[:, 3] == 4)[0][-1])
        self.m_gd = R.mesh(self.band(self.pg, np.ones(len(yg)), PROF_F, offen=(muend, jE))); self.m_gb = R.mesh(self.band(self.pb, np.ones(len(self.pb)), PROF_F, sp=-1.0))
        gk = Geo(); gk0 = Geo(); gw = Geo(); kel = Geo()
        for P in self.pk:
            I.add(gk, self.band(P, self.kg(P[:, 0]), PROF_K)); I.add(gk0, self.band(P, np.zeros(len(P)), PROF_K))
        self.m_komm = R.mesh(gk); self.m_komm0 = R.mesh(gk0)
        I.add(gw, self.wasser(self.pg, np.ones(len(yg)), PROF_F, TIEF_F)); I.add(gw, self.wasser(self.pb, np.ones(len(self.pb)), PROF_F, TIEF_F)); self.m_wasser = R.mesh(gw)
        for P in [self.pg, self.pb] + self.pk:                                               # dunkler Grund unter allen Graeben (deckt Fugen an den Muendungen)
            Q = P[::4]; z = self.H(Q[:, 0], Q[:, 1]) - 2.6; e = np.array((7.0, 0.0)) if P is self.pg or P is self.pb else np.array((0.0, 7.0)); A = np.c_[Q - e, z]; B_ = np.c_[Q + e, z]; kel.quads(np.stack([A[:-1], A[1:], B_[1:], B_[:-1]], 1), tuple(SOHLE * 0.8))
        self.m_keller = R.mesh(kel)
        self.m_ausbau = None
        if drei.LOOK:                                                                        # Runde 7f: Rueckwand um Wenzls Bucht stueckweise mit Brettern und Pfosten verkleidet (ANGENOMMEN: behelfsmaessig, lueckenhaft – Dezember 1914), sonst kahle Lehmwand
            ga = Geo(); P = self.pg; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([T[:, 1], -T[:, 0]], 1); Hh = self.H(P[:, 0], P[:, 1]) + 0.04; holz = np.array((0.40, 0.33, 0.23))
            def pt(i, fr, ein=0.035): d = 0.50 + 0.18 * fr - ein; return np.array((P[i, 0] + N[i, 0] * d, P[i, 1] + N[i, 1] * d, Hh[i] - 1.20 + 1.42 * fr))
            weg_ = 0.0
            for i in range(len(P) - 1):
                y = P[i, 1]; L_ = float(np.hypot(*(P[i + 1] - P[i])))
                if abs(y - YW) > 46.0 or muend[i] or muend[i + 1] or (_hash(np.floor(y / 7.0), 3.0, 1.0) < 0.36 and abs(y - YW) > 9.0) or float(np.dot(T[i], T[i + 1])) < 0.93: weg_ = 0.0; continue
                for j, fr in enumerate((0.40, 0.56, 0.72, 0.88)):
                    c = holz * (0.86 + 0.26 * float(_hash(np.floor(y / 2.6), j * 1.0, 5.0))); ga.quads(np.array([[pt(i, fr - 0.062), pt(i + 1, fr - 0.062), pt(i + 1, fr + 0.062), pt(i, fr + 0.062)]]), tuple(c)); ga.quads(np.array([[pt(i, fr + 0.062), pt(i + 1, fr + 0.062), pt(i + 1, fr - 0.062), pt(i, fr - 0.062)]]), tuple(c))
                if weg_ <= 0.0: I.limb(ga, pt(i, 0.0, 0.07), pt(i, 1.04, 0.07), 0.045, 0.04, tuple(holz * 0.8), 5); weg_ = 1.4
                weg_ -= L_
            self.m_ausbau = R.mesh(ga)
        z3 = lambda L, dz: np.stack([L[:, 0], L[:, 1], self.H(L[:, 0], L[:, 1]) + dz], 1); dn = lambda L: _dichtweg(L, 25.0)[0]
        self.l_rot = R.lines(z3(dn(self.fern_d), 2.0)); self.l_brit = R.lines(z3(dn(self.fern_b), 2.0)); self.l_rot_nah = R.lines(z3(self.pg, 1.6)); self.l_brit_nah = R.lines(z3(self.pb, 1.6))
        self.l_spur = R.lines([z3(dn(L[:int(np.argmax(L[:, 1] < Y1 - 2))] if nord else L[len(L) - int(np.argmax(L[::-1, 1] > Y0 + 2)):]), 0.5) for L in (self.fern_d, self.fern_b) for nord in (True, False)])

    def _dorf(self):
        """Messines auf dem Ruecken: Kirche mit Turmstumpf, Klosterblock, Haeuser an den vier Strassen (meist Ruinen), Mauern, Schutt; dazu Gehoefte ringsum und das ferne Wijtschate."""
        R = self.R; r = np.random.default_rng(1411); g = Geo(); self.kamine = []; self.fenster = []; gaerten = []; putze = ((0.62, 0.36, 0.28), (0.70, 0.62, 0.50), (0.56, 0.33, 0.27), (0.66, 0.58, 0.48), (0.60, 0.40, 0.30)); belegt = []
        def setz(teil, x, y, ang, rad): I.add(g, teil, I.tr(x, y, float(self.H(x, y))) @ I.rz(ang)); belegt.append((x, y, rad))
        kx, ky = MX + 38.0, MY + 46.0; ch = Geo(); st = np.array((0.50, 0.47, 0.42))                                     # Kirche: Schiff ohne Dach, Spitzbogenhoehlen, Turmstumpf im Westen
        for (x0, y0, x1, y1) in ((-22, -9, 22, -8), (-22, 8, 22, 9), (21, -9, 22, 9)): ch.box((x0, y0, -1), (x1, y1, 11.0), st)
        for x in np.arange(-17, 20, 6.5):
            for sd in (-1, 1): ch.box((x - 1.0, sd * 9.06 - 0.03, 3.0), (x + 1.0, sd * 9.06 + 0.03, 8.5), (0.06, 0.06, 0.07)); ch.box((x - 3.6, sd * 9 - 1.4, -1), (x - 2.6, sd * 9 + 1.4, 9.0), st * 0.94)
        ch.box((-21, -8, -1), (21, 8, 0.6), (0.24, 0.22, 0.20)); ch.box((-31, -5.5, -1), (-22, 5.5, 19.0), st * 0.97)
        for (a, b, h) in ((-31, -5.5, 26.0), (-31, 2.5, 22.5), (-25, -5.5, 21.0), (-25, 2.5, 24.0)): ch.box((a, b, 19.0), (a + 3, b + 3, h), st * 0.9)
        for sd in (-1, 1): ch.box((-31.06, sd * 2.2 - 0.9, 11.0), (-31.0, sd * 2.2 + 0.9, 15.5), (0.05, 0.05, 0.06))
        for k in range(9): s = Geo(); s.sphere((0, 0, 0), 1.0, st * r.uniform(0.6, 0.9), 0.0, 6, 4); I.add(ch, s, I.tr(r.uniform(-30, 20), r.uniform(-13, 13), 0.2) @ I.sc(r.uniform(1.5, 3.5), r.uniform(1.5, 3.0), r.uniform(0.5, 1.3)))
        setz(ch, kx, ky, 0.12, 36.0); self.kirche = (kx - 28.0, ky - 3.0, float(self.H(kx, ky)) + 26.0)
        kl = Geo(); zg = np.array((0.58, 0.36, 0.29))                                                                       # Kloster / Institut: dreifluegeliger Block, ausgebrannt
        for (x0, y0, x1, y1) in ((-30, -7, 30, 7), (-30, 7, -18, 34), (18, 7, 30, 34)):
            kl.box((x0, y0, -1), (x1, y0 + 0.6, 9.5), zg); kl.box((x0, y1 - 0.6, -1), (x1, y1, 8.0 + 1.5 * (x0 > 0)), zg); kl.box((x0, y0, -1), (x0 + 0.6, y1, 9.0), zg * 0.95); kl.box((x1 - 0.6, y0, -1), (x1, y1, 7.0), zg * 0.95); kl.box((x0 + 0.6, y0 + 0.6, -1), (x1 - 0.6, y1 - 0.6, 0.5), (0.20, 0.17, 0.15))
        for x in np.arange(-27, 28, 4.5):
            for z in (1.2, 5.2): kl.box((x - 0.7, -7.06, z), (x + 0.7, -7.0, z + 2.2), (0.05, 0.05, 0.06))
        for (x0, y0, x1, y1) in ((-30, -7, 30, 7), (-30, 7, -18, 34), (18, 7, 30, 34)):                                      # Zwischenwaende, Schutt und Dachreste: ausgebrannt, nicht leer
            lang = (x1 - x0) > (y1 - y0)
            for u in np.arange((x0 if lang else y0) + 6.0, (x1 if lang else y1) - 3.0, 6.0):
                hq = r.uniform(2.0, 8.5); kl.box((u - 0.25, y0 + 0.6, -1), (u + 0.25, y1 - 0.6, hq), zg * 0.9) if lang else kl.box((x0 + 0.6, u - 0.25, -1), (x1 - 0.6, u + 0.25, hq), zg * 0.9)
                for j in range(2): sp = Geo(); sp.sphere((0, 0, 0), 1.0, zg * r.uniform(0.45, 0.7), 0.0, 6, 4); I.add(kl, sp, I.tr((u + r.uniform(-2, 2)) if lang else r.uniform(x0 + 2, x1 - 2), r.uniform(y0 + 2, y1 - 2) if lang else (u + r.uniform(-2, 2)), 0.5) @ I.sc(r.uniform(1.2, 2.6), r.uniform(1.2, 2.4), r.uniform(0.5, 1.4)))
                if r.random() < 0.45:
                    q = [(u - 3.0, y0, 9.4), (u + 3.0, y0, 9.4), (u + 3.0, (y0 + y1) / 2, 12.6), (u - 3.0, (y0 + y1) / 2, 12.6)] if lang else [(x0, u - 3.0, 9.0), (x0, u + 3.0, 9.0), ((x0 + x1) / 2, u + 3.0, 12.0), ((x0 + x1) / 2, u - 3.0, 12.0)]
                    kl.quads([q, q[::-1]], (0.27, 0.27, 0.30))
        setz(kl, kx + 12.0, ky + 52.0, 0.12, 46.0)
        for si, s in enumerate(STR):                                                                                         # Haeuserzeilen an den vier Strassen
            a, b = np.array(s[0]), np.array(s[1]); e = (b - a) / np.linalg.norm(b - a); nn = np.array((-e[1], e[0])); wk = math.atan2(e[1], e[0]); L = (300.0, 250.0, 260.0, 270.0)[si]
            for u in np.arange(26.0, L, 12.5):
                for sd in (-1, 1):
                    if r.random() < 0.16 + 0.5 * (u / L) ** 2: continue
                    w, d_, hh = r.uniform(6.5, 9.0), r.uniform(9.0, 13.0), r.uniform(3.2, 5.6); p = a + e * (u + r.uniform(-1.5, 1.5)) + nn * sd * (3.4 + w / 2 + r.uniform(0.8, 3.0))
                    if any(math.hypot(p[0] - bx_, p[1] - by_) < rad + 3.0 for bx_, by_, rad in belegt[:2]) or any(math.hypot(p[0] - bx_, p[1] - by_) < 7.5 for bx_, by_, rad in belegt[2:]): continue
                    put = np.array(putze[int(r.integers(len(putze)))]) * r.uniform(0.85, 1.05); wk_h = wk + r.uniform(-0.10, 0.10); gc = p + nn * sd * (w / 2 + 6.5); hk = np.array((0.21, 0.23, 0.15)) * r.uniform(0.8, 1.15)
                    ecken = [gc + e * (ea * d_ * 0.62) + nn * sd * eb for ea, eb in ((-1, -5.5), (-1, 5.5), (1, 5.5), (1, -5.5))]; gaerten.append(tuple(gc))
                    for k_ in range(3):
                        if r.random() < 0.8: qa, qb = ecken[k_], ecken[k_ + 1]; I.limb(g, (qa[0], qa[1], float(self.H(*qa)) + 0.55), (qb[0], qb[1], float(self.H(*qb)) + 0.55), 0.55, 0.50, hk if r.random() < 0.7 else (0.50, 0.40, 0.33), 5)
                    if r.random() < 0.5: sx, sy = gc + e * r.uniform(-2, 2) + nn * sd * 3.0; zs = float(self.H(sx, sy)); g.box((sx - 1.4, sy - 1.1, zs - 0.3), (sx + 1.4, sy + 1.1, zs + 2.0), (0.30, 0.24, 0.18)); g.box((sx - 1.6, sy - 1.3, zs + 2.0), (sx + 1.6, sy + 1.3, zs + 2.15), (0.22, 0.20, 0.20))
                    if r.random() < 0.62: setz(ruine(r, w, d_, hh, put), p[0], p[1], wk_h + math.pi / 2, 6.0)
                    else:
                        li = len(self.fenster) < 7 and r.random() < 0.5; ang = wk + (math.pi if sd > 0 else 0.0); setz(haus(r, w, d_, hh, put, ((0.44, 0.25, 0.19), (0.27, 0.24, 0.22))[int(r.integers(2))], licht=li), p[0], p[1], ang + math.pi / 2 * 0, 6.0)
                        z = float(self.H(p[0], p[1])); self.kamine.append((p[0], p[1], z + hh + 0.5 * w + 0.8))
                        if li: q = I.place(p[0], p[1], z, ang) @ np.array((w / 2 + 0.5, 0.0, 0.5, 1.0)); self.fenster.append(tuple(q[:3]))
        for k in range(26):                                                                                                  # Gehoefte ringsum; nahe der Front zerschossen
            x, y = r.uniform(-1300, 980), r.uniform(320, 1780)
            if math.hypot(x - MX, y - MY) < 380 or abs(x - (XG + XB) / 2) < 150 or (XG < x < KX + 60 and 880 < y < 1090) or math.hypot(x - FELD[0], y - FELD[1]) < 150 or any(math.hypot(x - a_, y - b_) < 90 for a_, b_, _ in belegt[2:] if _ > 10): continue
            nahe = abs(x - XG) < 420
            if nahe: setz(ruine(r, 9.0, 20.0, 4.5, (0.62, 0.40, 0.30)), x, y, r.uniform(0, 3.14), 16.0)
            else: hf, O, _ = B.bauernhof(r); setz(hf, x, y, r.uniform(0, 6.28), 16.0)
        for k in range(90):                                                                                                  # Schutthaufen und Trichter im Dorf
            a_ = r.uniform(0, 6.28); q = 250 * math.sqrt(r.uniform(0, 1)); x, y = MX + q * math.cos(a_), MY + q * math.sin(a_)
            if any(math.hypot(x - bx_, y - by_) < rad for bx_, by_, rad in belegt): continue
            sp = Geo(); sp.sphere((0, 0, 0), 1.0, np.array(putze[k % 5]) * r.uniform(0.5, 0.75), 0.0, 7, 4); I.add(g, sp, I.tr(x, y, float(self.H(x, y)) + 0.05) @ I.sc(r.uniform(0.8, 2.4), r.uniform(0.8, 2.2), r.uniform(0.3, 0.9)))
        rs = np.random.default_rng(2207); P0, P1 = np.array((MX - 30.0, MY - 10.0)), np.array((-250.0, 966.0)); es = (P1 - P0) / np.linalg.norm(P1 - P0); ns = np.array((-es[1], es[0]))     # Schutt und Balken auf der Strasse, seitlich der Marschlinie (>= 1,9 m)
        for k in range(46):
            q = P0 + es * rs.uniform(8.0, 230.0) + ns * rs.choice([-1, 1]) * rs.uniform(1.9, 4.2); sp = Geo(); sp.sphere((0, 0, 0), 1.0, np.array(putze[k % 5]) * rs.uniform(0.45, 0.7), 0.0, 6, 4); I.add(g, sp, I.tr(q[0], q[1], float(self.H(*q)) + 0.04) @ I.rz(rs.uniform(0, 3)) @ I.sc(rs.uniform(0.4, 0.95), rs.uniform(0.4, 0.9), rs.uniform(0.18, 0.5)))
            if k % 4 == 0: w_ = rs.uniform(0, 3.1); zq = float(self.H(*q)); I.limb(g, (q[0], q[1], zq + 0.12), (q[0] + 2.2 * math.cos(w_) * 0.5, q[1] + 2.2 * math.sin(w_) * 0.5, zq + rs.uniform(0.15, 0.6)), 0.09, 0.08, (0.10, 0.09, 0.08), 4)
        self.gaerten = gaerten
        wx, wy = front.WIJTSCHATE                                                                                           # Wijtschate, Kirche und Ruinen grob (2 km entfernt)
        for k in range(70): a_ = r.uniform(0, 6.28); q = 300 * math.sqrt(r.uniform(0, 1)); x, y = wx + q * math.cos(a_), wy + q * math.sin(a_); z = float(self.H(x, y)); w, d_ = r.uniform(7, 13), r.uniform(6, 10); g.box((x - w / 2, y - d_ / 2, z - 1), (x + w / 2, y + d_ / 2, z + r.uniform(2, 7)), np.array((0.42, 0.32, 0.26)) * r.uniform(0.8, 1.15))
        g.box((wx - 6, wy - 6, float(self.H(wx, wy))), (wx + 6, wy + 6, float(self.H(wx, wy)) + 24), (0.44, 0.40, 0.36))
        self.m_dorf = R.mesh(g); self.belegt = belegt
        pts = []; mitte = (XG + XB) / 2                                                                                      # Baeume: kahle Kronen, Pappelreihen an den Strassen, an der Front nur Stuempfe
        def frei(x, y, rad=4.0): return not any(math.hypot(x - a_, y - b_) < c_ + rad for a_, b_, c_ in belegt) and math.hypot((x - FELD[0]) / 1.4, y - FELD[1]) > 70 and not (XG - 6 < x < KX + 10 and min(abs(y - self.ky(0, x)), abs(y - self.ky(1, x))) < 9)
        while len(pts) < 520:
            x, y = r.uniform(-1390, 990), r.uniform(290, 1790)
            if abs(x - mitte) > 190 and frei(x, y) and float(np.min([_segdist(x, y, np.array(s)) for s in STR])) > 7: pts.append((x, y, float(self.H(x, y)), r.uniform(0.8, 1.5), *np.clip(1 + r.normal(0, 0.1, 3), 0.8, 1.2)))
        for (gx_, gy_) in self.gaerten:                                                                                     # Obstbaeume in den Gaerten, Baeume im Dorf
            for j in range(int(r.integers(1, 4))):
                x, y = gx_ + r.uniform(-4, 4), gy_ + r.uniform(-4, 4)
                if frei(x, y, 1.5): pts.append((x, y, float(self.H(x, y)), r.uniform(0.55, 0.9), 0.95, 0.95, 0.9))
        for k in range(160):
            a_ = r.uniform(0, 6.28); q = 120 + 260 * math.sqrt(r.uniform(0, 1)); x, y = MX + q * math.cos(a_), MY + q * math.sin(a_)
            if frei(x, y, 3.0) and float(np.min([_segdist(x, y, np.array(s)) for s in STR])) > 7: pts.append((x, y, float(self.H(x, y)), r.uniform(0.9, 1.5), 0.95, 0.95, 0.95))
        for s in (STR[2], STR[3], STR[1]):
            P, _ = _dichtweg(np.array(s[:2], float), 13.0); e = P[1] - P[0]; e /= np.linalg.norm(e)
            for k, p in enumerate(P[22:70]):
                for sd in (-1, 1):
                    x, y = p + np.array((-e[1], e[0])) * sd * 5.2
                    if frei(x, y, 1.0) and (k * 7 + sd) % 9: pts.append((x, y, float(self.H(x, y)), 1.9, 0.9, 0.9, 0.9))
        self.m_baum = R.mesh(kahl(np.random.default_rng(5), 1.0), instances=np.array(pts, np.float32)); self.staemme = np.array(pts)[:, :2]
        st = []
        while len(st) < 46:
            x, y = r.uniform(XB - 150, XG + 170), r.uniform(Y0 - 100, Y1 + 100)
            if min(abs(x - self.gx(y)), abs(x - self.bx(y))) > 9 and frei(x, y) and not (self.bx(y) + 8 < x < self.gx(y) - 8 and r.random() < 0.6): st.append((x, y, float(self.H(x, y)), r.uniform(0.7, 1.3), 1, 1, 1))
        self.m_stumpf = R.mesh(kahl(np.random.default_rng(6), 1.0, stumpf=True), instances=np.array(st, np.float32))
        tg = Geo(); tg.revolve([(0.16, 0.0), (0.14, 2.2)], 6, (0.16, 0.12, 0.09)); tg.revolve([(1.9, 2.0), (1.5, 5.0), (0.7, 8.5), (0.05, 10.5)], 8, (0.13, 0.14, 0.11)); wx, wy = front.PLOEGSTEERT_WALD; pts = []
        while len(pts) < 4200:
            x, y = wx + r.uniform(-1150, 1150), wy + r.uniform(-700, 650)
            if ((x - wx) / 1150) ** 2 + ((y - wy) / 700) ** 2 < 1: pts.append((x, y))
        for k in range(900):
            x, y = r.uniform(-6000, 6000), r.uniform(-4000, 6500)
            if not (-1400 < x < 1000 and 280 < y < 1800): pts += [(x + r.uniform(-40, 40), y + r.uniform(-40, 40)) for _ in range(int(r.integers(1, 7)))]
        pts = np.array(pts); self.m_wald = R.mesh(tg, instances=np.concatenate([pts, self.H(pts[:, 0], pts[:, 1])[:, None], r.uniform(0.8, 1.5, len(pts))[:, None], np.ones((len(pts), 3))], 1).astype(np.float32))

    def _klein(self):
        """Draht, Sandsaecke, Pfuetzen, Unterstand, Ofenrohre, Fuhrwerke, Feldkueche, Kisten – alles Feste."""
        R = self.R; r = np.random.default_rng(22); g = Geo(); L = []; self.pfosten = []
        for (fx, sg) in ((self.gx, -1.0), (self.bx, 1.0)):                                                                  # Drahtverhau 12–19 m vor jeder Brustwehr: zwei Pfahlreihen, Draehte laengs und kreuz
            reihen = []; luecke = []
            for d in (12.5, 15.5, 18.5):
                P = []; LU = []
                for y in np.arange(Y0 + 2, Y1 - 2, 3.4):
                    yy = y + r.uniform(-0.6, 0.6); x = float(fx(yy)) + sg * (d + r.uniform(-0.5, 0.5)); z = float(self.H(x, yy)); lu = any(abs(yy - c) < 2.8 for c in LUECKEN)   # Runde 10: Gassen im Draht (Nutzer: liefen durch Zaeune)
                    if not lu: g.box((x - 0.05, yy - 0.05, z - 0.3), (x + 0.05, yy + 0.05, z + 1.15), HOLZ)
                    P.append((x, yy, z)); LU.append(lu)
                reihen.append(np.array(P)); luecke.append(LU); self.pfosten += [p_ for p_, l_ in zip(P[::7], LU[::7]) if not l_]
            for P, LU in zip(reihen, luecke):
                st = 0
                for i in range(len(P) + 1):
                    if i == len(P) or LU[i]:
                        if i - st >= 2: L.append(P[st:i] + (0, 0, 1.05)); L.append(P[st:i] + (0, 0, 0.55))
                        st = i + 1
            n = min(len(p) for p in reihen)
            for i in range(n - 2):
                for (ra, rb) in ((0, 1), (1, 2)):
                    j = i + int(r.integers(0, 3)); c1, c2 = r.choice([0.25, 0.6, 1.05]), r.choice([0.2, 0.7, 1.0])
                    if r.random() < 0.85 and not luecke[ra][i] and not luecke[rb][j]: L.append(np.stack([reihen[ra][i] + (0, 0, c1), reihen[rb][j] + (0, 0, c2)]))
        self.l_draht = R.lines(L)
        for (x, y, rr, t) in self.krater:                                                                                   # Wasser in den Trichtern
            z = float(self.H(x, y)) - t * 0.72; a = np.linspace(0, 2 * math.pi, 13); rp = rr * 0.52; g.tris([[(x, y, z), (x + rp * math.cos(a[i]), y + rp * math.sin(a[i]), z), (x + rp * math.cos(a[i + 1]), y + rp * math.sin(a[i + 1]), z)] for i in range(12)], WASSER)
        y0, y1 = DACH; x = float(self.gx(986.0)); z = float(self.H(x, 986.0)); self.dach_z = z                              # Unterstand: Balkenlage und Erde ueber dem Graben, Ofenrohr
        for y in np.arange(y0 + 0.2, y1, 0.42): I.limb(g, (x - 2.0, y, z + 0.78), (x + 1.7, y, z + 0.66), 0.16, 0.15, np.array(HOLZ) * r.uniform(0.8, 1.15), 6)
        e = Geo(); e.sphere((0, 0, 0), 1.0, tuple(LEHM * 0.9), 0.0, 12, 6); I.add(g, e, I.tr(x - 0.1, (y0 + y1) / 2, z + 0.82) @ I.sc(2.3, (y1 - y0) / 2 + 0.5, 0.55))
        self.rohre = [(x + 1.2, 986.0, z + 1.9)]; I.limb(g, (x + 1.2, 986.0, z + 0.9), (x + 1.2, 986.0, z + 1.9), 0.07, 0.07, (0.14, 0.14, 0.15), 6)
        for (fx, sg, ys_) in ((self.gx, 1.0, (700.0, 790.0, 866.0, 1071.0, 1148.0, 1236.0, 1320.0)), (self.bx, -1.0, (735.0, 848.0, 940.0, 1026.0, 1110.0, 1215.0, 1300.0))):                 # Ofenrohre weiterer Erdloecher in der Rueckwand
            for y in ys_: x = float(fx(y)) + sg * 1.6; z = float(self.H(x, y)); I.limb(g, (x, y, z + 0.2), (x, y, z + 1.3), 0.07, 0.07, (0.14, 0.14, 0.15), 6); self.rohre.append((x, y, z + 1.3)); g.box((x - 0.9, y - 1.1, z + 0.30), (x + 0.9, y + 1.1, z + 0.52), tuple(LEHM * 0.8))
        sb = Geo(); I.rbox(sb, (-0.15, -0.27, 0.0), (0.15, 0.27, 0.20), (0.62, 0.55, 0.40), 0.06); S = []                     # Sandsaecke auf der Brustwehrkrone (luftig gesetzt, mit Luecken)
        for (fx, sg) in ((self.gx, -1.0), (self.bx, 1.0)):
            for y in np.arange(Y0 + 1, Y1 - 1, 0.58):
                if _hash(y, sg, 5.0) < 0.22: continue
                for lage in (0, 1):
                    if lage and _hash(y, sg, 9.0) < 0.55: continue
                    x = float(fx(y)) + sg * (1.42 + 0.03 * lage); z = float(self.H(x, y)) + 0.04 + 0.70 + 0.19 * lage; t = 0.8 + 0.35 * _hash(y, lage, 2.0); S.append((x, y + 0.29 * lage, z, 1.0, t, t * 0.97, t * 0.9))
        self.m_sack = R.mesh(sb, instances=np.array(S, np.float32))
        def auf(teil, x, y, ang=0.0, dz=0.0): I.add(g, teil, I.tr(x, y, float(self.H(x, y)) + dz) @ I.rz(ang))
        w = Geo(); LF.wagen(w, 0, 0, 0, r, last="plane"); auf(w, MX - 60.0, MY - 30.0, 2.9); w = Geo(); LF.wagen(w, 0, 0, 0, r, last="kisten"); auf(w, FELD[0] + 37.0, FELD[1] - 60.0, 1.5); w = Geo(); LF.wagen(w, 0, 0, 0, r, last="kisten"); auf(w, FELD[0] + 38.0, FELD[1] + 70.0, 1.7)
        fk = Geo(); fk.box((-0.9, -0.6, 0.7), (0.9, 0.6, 1.45), (0.33, 0.35, 0.31)); fk.revolve([(0.36, 0.0), (0.40, 0.22), (0.0, 0.30)], 10, (0.20, 0.21, 0.22), 0.0, (0.2, 0, 1.45)); I.limb(fk, (-0.6, 0, 1.45), (-0.6, 0, 2.7), 0.07, 0.07, (0.14, 0.14, 0.15), 6)        # Feldkueche (Gulaschkanone)
        for sd in (-1, 1): LF.rad(fk, 0.0, sd * 0.72, 0.6)
        I.limb(fk, (0.9, 0, 0.8), (2.6, 0, 0.55), 0.04, 0.04, HOLZ, 4); self.kueche = (FELD[0] + 34.0, FELD[1] + 38.0); auf(fk, *self.kueche, 1.2); self.rohre_h = [(self.kueche[0] - 0.6 * math.cos(1.2), self.kueche[1] - 0.6 * math.sin(1.2), float(self.H(*self.kueche)) + 2.7)]
        for k in range(30):                                                                                                 # Kisten, Fass, Holzstoesse am Antreteplatz und im Dorf
            x, y = (FELD[0] + r.uniform(29, 42), FELD[1] + r.uniform(-84, 84)) if k < 14 else (MX + r.uniform(-120, 120), MY + r.uniform(-90, 60))
            if k >= 14 and any(math.hypot(x - a_, y - b_) < c_ + 1 for a_, b_, c_ in self.belegt): continue
            s = r.uniform(0.5, 0.9); z = float(self.H(x, y)); g.box((x - s, y - s * 0.6, z - 0.1), (x + s, y + s * 0.6, z + s * 0.9), np.array((0.42, 0.33, 0.20)) * r.uniform(0.8, 1.1))
        for k in range(46):                                                                                                 # Pfuetzen auf dem zertretenen Platz (4 cm ueber dem Boden)
            x, y = FELD[0] + r.uniform(-62, 46), FELD[1] + r.uniform(-98, 98)
            if -19 < x - FELD[0] < 20: continue
            z = float(self.H(x, y)) + 0.04; a = np.linspace(0, 2 * math.pi, 11); ra, rb, w0 = r.uniform(0.7, 2.2), r.uniform(0.5, 1.4), r.uniform(0, 3.1); pp = [(x + ra * math.cos(q) * math.cos(w0) - rb * math.sin(q) * math.sin(w0), y + ra * math.cos(q) * math.sin(w0) + rb * math.sin(q) * math.cos(w0), z) for q in a]
            g.tris([[(x, y, z), pp[i], pp[i + 1]] for i in range(10)], WASSER)
        for (x, y) in ((KX + 6.0, 1003.0), (KX + 7.0, 929.0)):                                                              # Wegweiser-Bretter an den Grabeneingaengen
            z = float(self.H(x, y)); I.limb(g, (x, y, z - 0.2), (x, y, z + 1.5), 0.05, 0.05, HOLZ, 5); g.box((x - 0.04, y - 0.45, z + 1.15), (x + 0.04, y + 0.45, z + 1.45), (0.66, 0.60, 0.46))
        for k, (x, y) in enumerate(((self.gx(YR) + 0.60, YR - 3.2), (self.gx(YW) + 0.60, YW - 4.5), (self.gx(1024.0) + 0.60, 1024.0))):     # Faschinen-Flechtwerk an der Rueckwand, Laufrost-Stuecke
            z = float(self.H(x, y)) + 0.04
            for j in range(5): I.limb(g, (x + 0.02 * j, y - 1.3, z - 1.05 + 0.24 * j), (x + 0.02 * j, y + 1.3, z - 1.05 + 0.24 * j), 0.11, 0.11, np.array((0.36, 0.28, 0.17)) * r.uniform(0.85, 1.15), 5)
            for dy in (-1.2, 0.0, 1.2): I.limb(g, (x - 0.14, y + dy, z - 1.25), (x - 0.08, y + dy, z + 0.3), 0.045, 0.045, HOLZ, 4)
        mitte = (XG + XB) / 2                                                                                               # Niemandsland: altes Ruebenfeld (Reihen dunkler Blattbueschel), Grasbulten, Zaunreste, ein zerschossener Karren
        for k in range(520):
            y = r.uniform(Y0 + 5, Y1 - 5); x = mitte + r.uniform(-25.0, 25.0)
            if any(math.hypot(x - a_, y - b_) < c_ * 1.6 for a_, b_, c_, _ in self.krater): continue
            if k % 3: x = mitte - 24.0 + 2.4 * round((x - mitte + 24.0) / 2.4) + r.uniform(-0.15, 0.15)
            sp = Geo(); sp.sphere((0, 0, 0), 1.0, np.array(((0.20, 0.27, 0.14), (0.27, 0.30, 0.15), (0.33, 0.31, 0.17))[k % 3]) * r.uniform(0.85, 1.15), 0.0, 6, 4); I.add(g, sp, I.tr(x, y, float(self.H(x, y)) + 0.04) @ I.sc(r.uniform(0.28, 0.6), r.uniform(0.28, 0.6), r.uniform(0.14, 0.30)))
        for k, (dy, dx) in enumerate(((-9.0, 6.0), (13.0, -9.0), (31.0, 14.0), (-34.0, -4.0), (58.0, 3.0), (-70.0, 10.0))):
            x, y = mitte + dx, YW + dy; z = float(self.H(x, y))
            if k % 3 == 0:
                for j in range(4): I.limb(g, (x, y + 2.2 * j, z - 0.2), (x + 0.1 * (j % 2), y + 2.2 * j, z + 0.9 - 0.3 * (j == 2)), 0.06, 0.06, HOLZ, 5)
                I.limb(g, (x, y, z + 0.7), (x, y + 4.4, z + 0.7), 0.05, 0.05, HOLZ, 4)
            else: I.add(g, kahl(r, 0.8, stumpf=True), I.tr(x, y, z))
        self.tote = [(float(self.gx(y)) - d, y, a) for y, d, a in ((1012.0, 9.0, 3.14), (1019.5, 12.0, 3.14), (1027.0, 7.0, 3.14), (1034.0, 11.0, 3.14), (968.0, 31.0, 3.3), (1058.0, 38.0, 0.4), (931.0, 44.0, 2.2), (1089.0, 29.0, 3.6))]   # die im November Gefallenen liegen noch im Gras
        self.m_klein = R.mesh(g)
        k_ = Geo(); k_.box((-0.16, -0.07, 0.0), (0.14, 0.07, 0.16), (0.07, 0.07, 0.08)); k_.sphere((0.17, 0, 0.19), 0.07, (0.07, 0.07, 0.08), 0.0, 6, 4); k_.box((0.22, -0.015, 0.17), (0.31, 0.015, 0.20), (0.12, 0.11, 0.10)); k_.box((-0.30, -0.04, 0.04), (-0.14, 0.04, 0.09), (0.06, 0.06, 0.07))
        self.m_kraehe = R.mesh(k_); self.m_vogel = [R.mesh(LB.vogel(0.0, a)) for a in (True, False)]

    def _feld(self):
        """Charakter des Feldes (immer sichtbar, auch vor dem Eingraben): Stoppelacker, Hecken, Kopfweiden, zerschossener Hof, Pfuetzen, die den Himmel spiegeln,
        hohes vergilbtes Gras im Niemandsland, toter Baum, stehen gebliebener Wagen und Pflug. Dazu m_moebel = Ausbau der fertigen Graeben."""
        R = self.R; r = np.random.default_rng(77); g = Geo(); gxw = float(self.gx(YW)); mitte = (XG + XB) / 2; Hh = lambda x, y: float(self.H(x, y))
        def frei(x, y, rad=6.5):
            if abs(x - float(self.gx(y))) < rad or abs(x - float(self.bx(y))) < rad: return False
            if XG < x < KX + 12 and min(abs(y - float(self.ky(0, x))), abs(y - float(self.ky(1, x)))) < rad + 1.0: return False
            return not any(math.hypot(x - a_, y - b_) < c_ * 1.7 for a_, b_, c_, _ in self.krater)
        Q = []; C = []                                                                           # Stoppelacker oestlich der deutschen Linie: Reihen als 6 cm hohe Baender
        for xr_ in np.arange(gxw + 8.0, gxw + 128.0, 1.3):
            y = YW - 150.0 + r.uniform(0, 3)
            while y < YW + 46.0:
                L = r.uniform(1.6, 3.2)
                if r.random() < 0.8 and frei(xr_, y + L / 2) and not (abs(y + L / 2 - (YW - 38.0)) < 3.0):
                    z0, z1 = Hh(xr_, y) + 0.06, Hh(xr_, y + L) + 0.06; Q.append([(xr_ - 0.17, y, z0), (xr_ + 0.17, y, z0), (xr_ + 0.17, y + L, z1), (xr_ - 0.17, y + L, z1)]); C.append(r.uniform(0.9, 1.1))
                y += L + r.uniform(0.1, 0.9)
        # Pruefrunde (560,6–561,1: waagerechte helle Strichreihen flimmerten beim Kameraflug): die Reihen hatten eine feste helle Farbe auf dunklerer Flur und waren nur 26 cm breit
        # -> jetzt Flurfarbe am Ort, nur wenig heller/gelber (weicher Kontrast, flimmert nicht mehr), 34 cm breit
        Qa = np.array(Q); cx_ = Qa[:, :, 0].mean(1); cy_ = Qa[:, :, 1].mean(1); C = self.farbe(cx_, cy_) * np.array((1.07, 1.06, 0.96)) * (0.97 + 0.3 * (np.array(C) - 1.0))[:, None]
        g.quads(Qa, C)
        def hecke(a, b, luecke=0.2):
            P, _ = _dichtweg(np.array([a, b], float), 1.15)
            for i in range(len(P) - 1):
                if r.random() < luecke or not frei(P[i][0], P[i][1], 4.0): continue
                hh = r.uniform(0.8, 1.5); c = np.array((0.23, 0.27, 0.14)) * r.uniform(0.8, 1.2); sp = Geo(); sp.sphere((0, 0, 0), 1.0, c, 0.0, 7, 5); I.add(g, sp, I.tr(P[i][0] + r.uniform(-0.3, 0.3), P[i][1] + r.uniform(-0.3, 0.3), Hh(*P[i]) + hh * 0.42) @ I.rz(r.uniform(0, 3)) @ I.sc(r.uniform(0.7, 1.1), r.uniform(0.55, 0.8), hh * 0.62))
        hecke((gxw + 8.0, YW + 50.0), (gxw + 135.0, YW + 58.0), 0.12); hecke((gxw + 131.0, YW + 56.0), (gxw + 138.0, YW - 150.0), 0.2); hecke((mitte - 20.0, YW + 51.0), (mitte + 22.0, YW + 49.0), 0.6); hecke((XB - 8.0, YW - 64.0), (XB - 120.0, YW - 58.0), 0.15)
        for k in range(12):                                                                      # Kopfweiden an einem Graben (y = YW - 38)
            x, y = gxw + 9.0 + 10.5 * k + r.uniform(-1.5, 1.5), YW - 38.0 + r.uniform(-0.8, 0.8)
            if not frei(x, y, 5.0): continue
            z = Hh(x, y); hh = r.uniform(1.9, 2.5); c = np.array((0.20, 0.17, 0.13)); I.limb(g, (x, y, z - 0.3), (x + r.uniform(-0.15, 0.15), y, z + hh), 0.30, 0.26, c, 7); kp = Geo(); kp.sphere((0, 0, 0), 1.0, c * 1.1, 0.0, 8, 5); I.add(g, kp, I.tr(x, y, z + hh + 0.15) @ I.sc(0.52, 0.52, 0.40))
            for j in range(7): a = j * 0.9 + r.uniform(-0.2, 0.2); I.limb(g, (x, y, z + hh + 0.3), (x + 0.9 * math.cos(a), y + 0.9 * math.sin(a), z + hh + r.uniform(1.4, 2.1)), 0.06, 0.035, (0.36, 0.27, 0.13), 4)
        for k, (dx, dy, w0) in enumerate(((66.0, 92.0, 0.3), (84.0, 78.0, 1.9))):                 # zerschossener Hof hinter der Linie
            x, y = gxw + dx, YW + dy; I.add(g, ruine(r, 9.0 - 2 * k, 19.0 - 7 * k, 4.6 - k, (0.60, 0.38, 0.29)), I.tr(x, y, Hh(x, y)) @ I.rz(w0))
        n = 0
        while n < 90:                                                                            # Pfuetzen spiegeln den hellen Himmel (4 cm ueber dem Boden)
            x, y = r.uniform(XB - 70, gxw + 125), r.uniform(YW - 160, YW + 175)
            if not frei(x, y, 7.5): continue
            n += 1; z = Hh(x, y) + 0.04; a = np.linspace(0, 2 * math.pi, 11); ra, rb, w0 = r.uniform(0.5, 1.7), r.uniform(0.35, 1.0), r.uniform(0, 3.1); pp = [(x + ra * math.cos(q) * math.cos(w0) - rb * math.sin(q) * math.sin(w0), y + ra * math.cos(q) * math.sin(w0) + rb * math.sin(q) * math.cos(w0), z) for q in a]
            g.tris([[(x, y, z), pp[i], pp[i + 1]] for i in range(10)], np.array((0.60, 0.64, 0.68)) * r.uniform(0.9, 1.05))
        for k in range(1500):                                                                     # Niemandsland: hohes vergilbtes Gras in Bulten
            y = r.uniform(Y0 + 5, Y1 - 5); x = mitte + r.uniform(-27.0, 27.0) + 0.5 * (float(self.gx(y)) + float(self.bx(y)) - XG - XB)
            if not frei(x, y, 12.0): continue
            c = np.array(((0.50, 0.46, 0.25), (0.43, 0.43, 0.22), (0.54, 0.49, 0.29))[k % 3]) * r.uniform(0.85, 1.12); hh = r.uniform(0.55, 1.05); z = Hh(x, y)
            for j in range(6): a = j * 1.05 + r.uniform(-0.3, 0.3); e = r.uniform(0.10, 0.42); I.limb(g, (x + 0.10 * math.cos(a), y + 0.10 * math.sin(a), z - 0.05), (x + e * math.cos(a), y + e * math.sin(a), z + hh * r.uniform(0.6, 1.0)), 0.075, 0.03, c * r.uniform(0.9, 1.1), 4)
        x, y = mitte - 11.0, YW - 15.0; I.add(g, kahl(r, 1.35), I.tr(x, y, Hh(x, y)))                                     # toter Baum
        x, y = mitte + 9.0, YW - 9.0; w = Geo(); LF.wagen(w, 0, 0, 0, r, last=None, pferde=0); I.add(g, w, I.tr(x, y, Hh(x, y) - 0.12) @ I.rz(2.2))       # Ackerwagen, im Oktober stehen geblieben
        x, y = mitte - 4.0, YW + 12.0; z = Hh(x, y); I.limb(g, (x - 1.3, y, z + 0.55), (x + 0.9, y, z + 0.30), 0.05, 0.05, HOLZ, 5); rd = Geo(); LF.rad(rd, 0, 0, 0.3); I.add(g, rd, I.tr(x + 0.9, y, z))   # Pflug: Grindel, Rad, Schar, Sterzen
        g.tris([[(x - 0.9, y - 0.02, z + 0.5), (x - 0.4, y - 0.02, z - 0.05), (x - 1.2, y - 0.02, z - 0.05)], [(x - 1.2, y + 0.02, z - 0.05), (x - 0.4, y + 0.02, z - 0.05), (x - 0.9, y + 0.02, z + 0.5)]], (0.20, 0.20, 0.22))
        for sd in (-1, 1): I.limb(g, (x - 1.2, y, z + 0.5), (x - 2.1, y + sd * 0.28, z + 1.0), 0.035, 0.03, HOLZ, 4)
        self.m_feld = R.mesh(g)
        g = Geo()                                                                                # ---- Ausbau der Graeben (nur wenn fertig)
        for (fx, sg, per, brit) in ((self.gx, 1.0, 12.0, False), (self.bx, -1.0, 14.0, True)):
            for k in range(-64, 70):
                y = YW + per / 2 * k
                if not (Y0 + 4 < y < Y1 - 4) or (not brit and (DACH[0] - 3 < y < DACH[1] + 3 or min(abs(y - YAB), abs(y - YAUF)) < 3)): continue
                x = float(fx(y)); zg = Hh(x, y) + 0.04; zf = zg - TIEF_F; h = _hash(k, per, 1.0); nahe = (not brit) and abs(y - YW) < 1 or (not brit) and abs(y - YR) < 4
                if h < 0.55 and not nahe:                                                        # Laufrost, ein Ende unter Wasser
                    z0, z1 = zf + WT + 0.06, zf + WT - 0.07 + 0.10 * (h < 0.2)
                    for j in range(11): yy = y - 1.7 + 0.34 * j; zz = z0 + (z1 - z0) * j / 10; g.box((x - 0.32, yy - 0.11, zz - 0.03), (x + 0.32, yy + 0.11, zz + 0.03), np.array((0.40, 0.31, 0.19)) * (0.85 + 0.3 * _hash(j, k, 2.0)))
                if 0.30 < h < 0.62 or (not brit and k in (-1, 3)):                              # Unterstandseingang in der Rueckwand: Rahmen, dunkles Loch, Zeltbahn
                    xe = x + sg * 0.47; g.box((min(xe, xe + sg * 0.03), y - 0.48, zf + WT - 0.1), (max(xe, xe + sg * 0.03), y + 0.48, zf + 1.20), (0.05, 0.045, 0.04))
                    for dy in (-0.50, 0.50): I.limb(g, (xe - sg * 0.05, y + dy, zf), (xe - sg * 0.05, y + dy, zf + 1.28), 0.06, 0.06, HOLZ, 5)
                    I.limb(g, (xe - sg * 0.05, y - 0.6, zf + 1.28), (xe - sg * 0.05, y + 0.6, zf + 1.28), 0.065, 0.065, HOLZ, 5); xz = xe - sg * 0.10; q = [(xz, y - 0.46, zf + WT + 0.12), (xz, y + 0.08, zf + WT + 0.22), (xz, y + 0.08, zf + 1.22), (xz, y - 0.46, zf + 1.22)]; g.quads([q, q[::-1]], tuple(KH * 0.8) if brit else (0.40, 0.41, 0.31))
                if 0.5 < _hash(k, per, 4.0):                                                     # Schiessscharte: Holzkasten in der Brustwehr
                    xs_ = x - sg * 1.25; g.box((xs_ - 0.34, y + 1.2 - 0.30, zg + 0.62), (xs_ + 0.34, y + 1.2 + 0.30, zg + 0.98), HOLZ); g.box((xs_ - 0.36, y + 1.2 - 0.20, zg + 0.72), (xs_ + 0.36, y + 1.2 + 0.20, zg + 0.90), (0.04, 0.04, 0.04))
                if _hash(k, per, 6.0) < 0.22:                                                    # Leiter an der Brustwehr
                    for dy in (-0.2, 0.2): I.limb(g, (x - sg * 0.52, y - 1.4 + dy, zg - STUFE), (x - sg * 1.05, y - 1.4 + dy, zg + 0.95), 0.035, 0.035, HOLZ, 4)
                    for j in range(5): u = (j + 0.5) / 5; I.limb(g, (x - sg * (0.52 + 0.53 * u), y - 1.6, zg - STUFE + (0.95 + STUFE) * u), (x - sg * (0.52 + 0.53 * u), y - 1.2, zg - STUFE + (0.95 + STUFE) * u), 0.03, 0.03, HOLZ, 4)
            for k in range(26):                                                                  # Spanische Reiter vor und zwischen dem Draht
                y = r.uniform(Y0 + 10, Y1 - 10) if k > 5 else YW - 50 + 20 * k + r.uniform(-4, 4); x = float(fx(y)) - sg * r.choice([10.0, 21.5, 16.8]); z = Hh(x, y); w0 = r.uniform(-0.25, 0.25); e = np.array((math.sin(w0), math.cos(w0), 0.0)) * 1.5; c = np.array((x, y, z + 0.62))
                I.limb(g, c - e, c + e, 0.05, 0.05, HOLZ, 5)
                for q in (-1.0, 0.0, 1.0):
                    for sd in (-1, 1): n_ = np.array((math.cos(w0), -math.sin(w0), 0.0)); I.limb(g, c + e * q * 0.95 - n_ * 0.55 * sd - (0, 0, 0.62), c + e * q * 0.95 + n_ * 0.55 * sd + (0, 0, 0.55), 0.045, 0.045, HOLZ, 4)
        self.m_moebel = R.mesh(g)

    def _leute(self):
        R = self.R; r = np.random.default_rng(16); NP = self.NP
        self.m_steh = R.mesh(LF.mann(None)); self.m_geh = [R.mesh(LF.mann(k / NP)) for k in range(NP)]; self.m_lauf = [R.mesh(LF.mann(k / NP, amp=1.5)) for k in range(NP)]; self.GS, self.LS = 1.65, 2.35
        if drei.LOOK:                                                                             # Runde 9 (Nutzer): auch die Mengenfiguren gehen/laufen mit dem echten Gang aus der Bewegungsdatenbank (mocap), Schrittlaenge der Aufnahme
            import mocap; self.GS, self.LS = float(mocap.weg("gehen", 1.0)), float(mocap.weg("rennen", 1.0))
            self.m_geh = [R.mesh(landser("schulter", nah=False, art=4, walk=k / NP, h=1.75)) for k in range(NP)]; self.m_lauf = [R.mesh(landser(None, nah=False, art=4, walk=k / NP, tempo="fast", h=1.75)) for k in range(NP)]
        self.m_lieg = R.mesh(LF.mann(liegt=True))
        self.m_bsteh = R.mesh(brite(None)); self.m_blieg = R.mesh(brite(liegt=True)); self.m_tot = R.mesh(LF.mann(liegt=True, gewehr=False, muetze=False))
        lg = []                                                                                                              # liegend schanzen: der kurze Spaten sticht vor dem Kopf in die Erde
        for khaki in (False, True):
            ms = []
            for k in range(8):
                f = brite(liegt=True) if khaki else LF.mann(liegt=True); c = math.cos(2 * math.pi * k / 8)
                for L_ in (f.p, f.n, f.c, f.e): L_.pop()                                                                 # Pruefrunde: das vorgestreckte Gewehr (letztes Teilnetz von LF.mann liegt) ging durch den Kopf -> neben den Leib gelegt
                I.limb(f, (-0.30, -0.36, 0.05), (0.88, -0.31, 0.05), 0.022, 0.015, (0.26, 0.17, 0.10), 5); spaten(f, (0.66, -0.10, 0.16 + 0.05 * c), (0.80 + 0.05 * c, -0.07, 0.12 + 0.03 * c), 0.34, 0.16, 0.13); ms.append(R.mesh(f))
            lg.append(ms)
        self.m_lgrab = lg; self.m_knie = [R.mesh(graeber(k / 10, art=3 + k * 0, stand=False)) for k in range(10)]; self.m_grab = [[R.mesh(graeber(k / 12, art=a)) for k in range(12)] for a in (3, 6)]
        kn = []                                                                                                              # Briten schanzen (Mengenfigur mit Spaten, zwei Haltungen)
        for k in range(6): f = brite(None, gewehr=False); c = math.cos(2 * math.pi * k / 6); spaten(f, (0.20, -0.24, 1.02 - 0.10 * c), (0.36, -0.20, 0.72 - 0.16 * c), 0.95, 0.22, 0.16); kn.append(R.mesh(f))
        self.m_bgrab = kn
        self.m_eimer = []; self.m_tropfen = {}
        for k in range(24): f, tr = eimerfigur(k / 24); self.m_eimer.append(R.mesh(f)); self.m_tropfen[k] = R.mesh(tr) if tr is not None and tr.p else None
        self.m_beimer = []
        self.m_btropfen = {}                                                                                                 # Runde 12 (Nutzer 4:42: Eimer): 24 Phasen wie die Deutschen und der Schwall ueber die Wand
        for k in range(24): f, tr = eimerfigur(k / 24, art=2, khaki=True); self.m_beimer.append(R.mesh(f)); self.m_btropfen[k] = R.mesh(tr) if tr is not None and tr.p else None
        self.m_traeger = [R.mesh(traegerpaar(k / NP)) for k in range(NP)]
        self.m_ldr = [[R.mesh(landser("schulter", wenzl=(v == 0), nah=True, art=(2, 5, 9)[v], bart="schnauz" if v == 2 else None, walk=k / NP, h=(1.71, 1.77, 1.69)[v])) for k in range(NP)] for v in range(3)]
        # ---- Besatzung bei Tag: stehen auf der Sohle im Wasser (Kopf unter der Brustwehr), manche sitzen laengs auf dem Auftritt; Briten ebenso
        g = Geo(); self.besatz = []
        for (fx, sg, bau) in ((self.gx, -1.0, LF.mann), (self.bx, 1.0, brite)):
            y = Y0 + 6.0
            while y < Y1 - 6:
                y += r.uniform(4.0, 9.5)
                if DACH[0] - 2 < y < DACH[1] + 2 or min(abs(y - YAB), abs(y - YAUF)) < 2.0 or (sg < 0 and (abs(y - YW) < 6.5 or abs(y - YR) < 4.0)): continue
                x0 = float(fx(y)); z = float(self.H(x0, y)) + 0.04; sitzt = r.random() < 0.3
                if sitzt: I.put(g, bau(sitz=True, gewehr=False), x0 + sg * 0.74, y, z - STUFE, r.choice([1, -1]) * math.pi / 2)
                else: I.put(g, bau(None), x0 + sg * 0.18, y, z - TIEF_F, (math.pi if sg < 0 else 0.0) + r.uniform(-0.5, 0.5), r.uniform(0.94, 1.03)); self.besatz.append((x0, y, sg))
        self.m_besatz = R.mesh(g)
        P = []; yy = Y0 + 4.0                                                                                                # Posten bei Nacht: auf dem Auftritt, Blick ueber die Brustwehr
        while yy < Y1 - 4: yy += r.uniform(6.0, 11.0); x0 = float(self.gx(yy)) - 0.74; P.append((-x0, -yy, float(self.H(x0, yy)) + 0.04 - STUFE, r.uniform(0.94, 1.03), 1, 1, 1))
        self.m_posten = R.mesh(LF.mann(None), instances=np.array(P, np.float32)); P = []; yy = Y0 + 4.0
        while yy < Y1 - 4: yy += r.uniform(6.0, 11.0); x0 = float(self.bx(yy)) + 0.74; P.append((x0, yy, float(self.H(x0, yy)) + 0.04 - STUFE, r.uniform(0.94, 1.03), 1, 1, 1))
        self.m_bposten = R.mesh(brite(None), instances=np.array(P, np.float32))
        # ---- Antreteplatz: 12 Kompanien zu je 250 Plaetzen (10 Rotten x 25 Glieder) in zwei Treffen zu je sechs, Blick nach Osten; besetzt sind 1 400
        Pl = []; voll = []
        for k in range(12):
            for f in range(10):
                for g_ in range(25): x = FELD[0] + 16.0 - g_ * RANG - 40.0 * (k // 6); y = FELD[1] + (k % 6 - 2.5) * BLOCK + (f - 4.5) * ROTTE; Pl.append((x, y, k, f, g_)); voll.append(g_ < 11 or (g_ == 11 and f < (7 if k < 8 else 6)))
        Pl = np.array(Pl); voll = np.array(voll); jit = r.uniform(-0.07, 0.07, (len(Pl), 2)); Z = self.H(Pl[:, 0], Pl[:, 1]); gr = r.uniform(0.93, 1.05, len(Pl)); tn = np.clip(1 + r.normal(0, 0.06, (len(Pl), 3)), 0.85, 1.15)
        self.platz = np.concatenate([Pl[:, :2] + jit, Z[:, None], gr[:, None], tn], 1); self.platz_k = Pl[:, 2].astype(int); self.voll = voll; self.neu = voll & (Pl[:, 4] >= 7); self.alt = voll & ~self.neu
        self.neu_T = 540.3 + 1.0 * _hash(Pl[:, 2], 3.0) + 0.05 * (Pl[:, 4] - 7) + 0.0 * r.uniform(0, 1, len(Pl)); assert int(voll.sum()) == 1400
        self.m_platz = R.mesh(LF.mann(None), instances=np.zeros((3000, 7), np.float32)); self.m_leer = R.mesh(LF.mann(None, gewehr=False), instances=self.platz[~voll].astype(np.float32)); self.m_zugang = [R.mesh(LF.mann(k / NP), instances=np.zeros((600, 7), np.float32)) for k in range(NP)]
        iw = int(np.where((Pl[:, 2] == 1) & (Pl[:, 3] == 4) & (Pl[:, 4] == 0))[0][0]); self.wenzl_i = iw; self.wenzl_feld = tuple(self.platz[iw, :3]); nb = (Pl[:, 2] == 1) & (Pl[:, 4] <= 2); self.nah_i = nb; g = Geo()        # um Wenzl: ausgearbeitete Maenner
        for i in np.where(nb)[0]:
            w = i == iw; g2 = Geo() if w else g; f = landser("fuss", wenzl=w, nah=True, art=int(i) % 11 + 1, bart="schnauz" if (i % 4 == 1 and not w) else None, h=1.71 if w else 1.66 + 0.14 * _hash(i, 1.0), turn=0.0 if w else 0.25 * (_hash(i, 2.0) - 0.5))
            I.add(g2, f, I.place(self.platz[i, 0], self.platz[i, 1], self.platz[i, 2], 0.0))
            if w: self.m_nahw = R.mesh(g2)
        self.m_nah = R.mesh(g)
        g = Geo(); x, y = FELD[0] + 27.0, FELD[1] - 30.0; z = float(self.H(x, y)); I.add(g, LB.pferd((0.22, 0.16, 0.12)), I.place(x, y, z, math.pi)); I.add(g, LB.reiter(LF.mann(None, sitz=True, gepaeck=False, gewehr=False)), I.place(x, y, z, math.pi))             # Stab vor der Front: ein Berittener, Offiziere zu Fuss
        for k in range(5): xx, yy = FELD[0] + 23.0 + 1.1 * (k % 2), FELD[1] - 24.0 + 1.3 * k; I.add(g, LF.mann(None, gepaeck=False, gewehr=False), I.place(xx, yy, float(self.H(xx, yy)), math.pi + 0.2 * (k - 2)))
        for k in range(4): xx, yy = self.kueche[0] + 2.2 * math.cos(k * 1.5), self.kueche[1] + 2.2 * math.sin(k * 1.5); I.add(g, LF.mann(None, gepaeck=False, gewehr=False, muetze=k != 1), I.place(xx, yy, float(self.H(xx, yy)), k * 1.5 + math.pi))
        for k, (dx, dy) in enumerate(((-64, -20), (-66, -17), (-70, 30), (-73, 33))): xx, yy = MX + dx, MY + dy; I.add(g, LB.pferd(((0.30, 0.20, 0.13), (0.42, 0.30, 0.20))[k % 2], kopf_unten=k % 2 == 0), I.place(xx, yy, float(self.H(xx, yy)), 1.2 + k))
        self.m_stab = R.mesh(g)
        self.m_ross = [R.mesh(LB.pferd((0.30, 0.20, 0.13), gang=2 * math.pi * k / 12, geschirr=True)) for k in range(12)]; w = Geo(); LF.wagen(w, 0, 0, 0, r, last="plane", pferde=0); I.add(w, LF.mann(None, sitz=True, gepaeck=False, gewehr=False), I.tr(1.2, 0, 1.50)); self.m_wagen = R.mesh(w)
        rt = []
        for k in range(4): f = Geo(); b = Geo(); b.sphere((0, 0, 0), 1.0, (0.16, 0.14, 0.12), 0.0, 7, 5); I.add(f, b, I.tr(0, 0, 0.055) @ I.sc(0.11, 0.045, 0.045)); f.sphere((0.11, 0, 0.06), 0.035, (0.17, 0.15, 0.13), 0.0, 6, 4); I.limb(f, (-0.10, 0, 0.05), (-0.26, 0.02 * math.sin(k * 1.57), 0.03), 0.012, 0.006, (0.30, 0.22, 0.20), 4); [f.box((0.05 * sx + 0.03 * math.sin(k * 1.57 + (sx > 0) * 3.14 + (sy > 0) * 3.14) - 0.012, sy * 0.04 - 0.01, 0.0), (0.05 * sx + 0.03 * math.sin(k * 1.57 + (sx > 0) * 3.14 + (sy > 0) * 3.14) + 0.012, sy * 0.04 + 0.01, 0.03), (0.30, 0.22, 0.20)) for sx in (-1, 1) for sy in (-1, 1)]; rt.append(R.mesh(f))
        self.m_ratte = rt
        # ---- Wege der Abloesung: hinab (Dorf -> Strasse -> Pfad -> Verbindungsgraben -> vorderster Graben -> unter das Dach), herauf (Dach -> Graben -> zweiter Verbindungsgraben -> Dorf)
        def weg(k, yj, ye, y_dach):
            st, _ = _dichtweg(np.array([(MX - 30.0, MY - 10.0), (-250.0, 966.0)]), 1.0); pf, _ = _dichtweg(np.array([(-250.0, 966.0), (KX + 14.0, ye + (10.0 if k == 0 else -8.0)), (KX, ye)]), 1.0); kg_ = self.pk[k][::-1]
            fr = np.stack([np.full(40, 0.0), np.linspace(yj, y_dach, 40)], 1); fr[:, 0] = self.gx(fr[:, 1]) + 0.05; fr[0] = (XG + 0.3, yj)
            P = np.concatenate([st, pf[1:], kg_[1:], fr]); Q, s = _dichtweg(P, 0.5); z = self.H(Q[:, 0], Q[:, 1]); ink = (Q[:, 0] < KX) & (Q[:, 0] > XG + 0.6); inf = Q[:, 0] <= XG + 0.6
            z = z + 0.04 * (ink | inf) - TIEF_K * self.kg(Q[:, 0]) * ink - TIEF_F * inf; zg = np.convolve(np.pad(z, 3, mode="edge"), np.ones(7) / 7, "valid"); return (Q, s, zg) if k == 0 else (Q[::-1], s[-1] - s[::-1], zg[::-1])
        self.w_ab = weg(0, YAB, 1000.0, DACH[1] - 0.5); self.w_auf = weg(1, YAUF, 932.0, DACH[0] + 0.5); la = Geo(); la.box((-0.07, -0.07, 0.0), (0.07, 0.07, 0.2), (1.0, 0.75, 0.40), 3.0); self.m_laterne = R.mesh(la); kl_ = Geo(); I.rbox(kl_, (-0.11, -0.10, -0.07), (0.11, 0.10, 0.07), tuple(LEHM * 0.75), 0.05); self.m_klumpen = R.mesh(kl_)
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.78, 0.78, 0.80), 0.0, 8, 6); self.m_rauch = R.mesh(d); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.96, 0.9), 4.0, 8, 6); self.m_blitz = R.mesh(fl); pk = Geo(); pk.sphere((0, 0, 0), 1.0, tuple(c / 255 for c in drei.AMBER), 1.8, 14, 8); self.m_punkt = R.mesh(pk)
        self.l_weg = R.lines(np.c_[self.w_ab[0][::6], self.w_ab[2][::6] + 2.2 + 1.3 * ((self.w_ab[0][::6, 0] < KX))]); self.l_halb = R.lines([np.array([(FELD[0] + 16.0 - 12.5 * RANG - 40.0 * rw, FELD[1] + y, float(self.H(FELD[0] - 40.0 * rw, FELD[1] + y)) + 0.35) for y in np.linspace(-3 * BLOCK, 3 * BLOCK, 16)]) for rw in (0, 1)])

    def _himmel(self):
        R = self.R; self.m_decke = R.mesh(heimat.wolken(8, 150, 0.55, 1.9)); k = Geo(); heimat.kamm(k, (-200.0, 1000.0), 8400.0, 0, 360, lambda az: 70.0 + 22.0 * float(rausch(np.array(az * 30.0), np.array(0.0), 37.0, 41)), (0.52, 0.56, 0.58), n=300, fuss=0.0, col_oben=(0.58, 0.62, 0.66)); self.m_kul = R.mesh(k)

    # --------------------------------------------------------------------------------------------- Licht
    def licht(self, nacht=0.0, art="regen"):
        """Geschlossene Wolkendecke, Regen: weiches Licht ohne harten Schatten. nacht 0..1: bedeckte Dezembernacht mit diffusem Mondlicht – dunkel, aber lesbar."""
        k = 1.0 - 0.72 * nacht; self.nacht = nacht; mix = lambda a, b: tuple(x + (y - x) * nacht for x, y in zip(a, b))
        self.R.env = dict(sunDir=(-0.35, -0.55, 0.76), sunCol=mix((0.52, 0.53, 0.56), (0.50, 0.60, 0.86)), skyCol=mix((0.64, 0.67, 0.72), (0.36, 0.43, 0.66)), gndCol=mix((0.34, 0.35, 0.36), (0.16, 0.20, 0.31)),
                          fogCol=mix((0.62, 0.65, 0.68), (0.09, 0.12, 0.20)), zenith=mix((0.50, 0.53, 0.58), (0.02, 0.03, 0.06)), stars=0.0)
        self.R.lights = []
    def schatten(self, center, radius=260.0):
        key = (tuple(np.round(center, 0)), radius)
        if self._schatten != key: self.R.sonne([self.m_dorf, self.m_klein, self.m_mitte, self.m_gd, self.m_gb, self.m_komm], center=center, radius=radius, soft=2.5, staerke=0.42); self._schatten = key

    # --------------------------------------------------------------------------------------------- Zeichnen
    def _mesh(self, name, geo, M=None):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m
        if M is not False: R.draw(m, M)
        return m
    def auf_weg(self, W, s):
        """Ort auf einem Abloesungsweg bei Bogenlaenge s -> (x, y, z, Richtung)."""
        Q, S, z = W; x = float(np.interp(s, S, Q[:, 0])); y = float(np.interp(s, S, Q[:, 1])); x2 = float(np.interp(s + 0.6, S, Q[:, 0])); y2 = float(np.interp(s + 0.6, S, Q[:, 1])); return x, y, float(np.interp(s, S, z)), math.atan2(y2 - y, x2 - x)

    def welt(self, cam, t, nacht=0.0, fog=None, grab=None, sack=1.0, wasser=1.0, draht=1.0):
        """Gelaende, Dorf, Graeben. grab = Graben-Uhr (Zahl): die Linien entstehen gerade (je Bild neu gebaut); None = fertig."""
        R = self.R; fg = fog if fog is not None else min(0.0011, 0.32 / max(cam.dist, 1.0)) * (1.0 + 0.5 * nacht); R.begin(cam, fog=fg); e = cam.eye
        R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.95 * (1 - 0.9 * nacht), lit=0.0, depth_write=False, tint=(0.06, 0.08, 0.14, 0.8 * nacht)); R.draw(self.m_kul, lit=0.0, alpha=1 - 0.9 * nacht)
        R.draw(self.m_fern); R.draw(self.m_mitte); R.draw(self.m_keller); R.draw(self.m_str); R.draw(self.m_feld); R.draw(self.m_dorf); R.draw(self.m_baum); R.draw(self.m_stumpf); R.draw(self.m_wald)
        if grab is None:
            R.draw(self.m_gd); R.draw(self.m_gb); R.draw(self.m_komm); R.draw(self.m_klein); R.draw(self.m_moebel)
            if self.m_ausbau is not None: R.draw(self.m_ausbau)
            if wasser > 0: R.draw(self.m_wasser, wasser=t if drei.LOOK else None)                   # Pruefrunde: Wasser mit leichtem Glanz/Spiegel (vorher matt wie Beton)
            if sack > 0: R.draw(self.m_sack)
            da = 0.85 * draht * (1.0 - float(np.clip((cam.dist - 80.0) / 170.0, 0.0, 1.0)))
            if da > 0.01: R.line(self.l_draht, (0.24, 0.23, 0.24), 1.4, da, depth=True)
            R.line(self.l_spur, (0.36, 0.29, 0.20), 2.6, 0.75, meters=True, depth="vorn", vor=0.25)
        else:
            self._mesh("gd", self.band(self.pg, self.grab(grab, self.pg[:, 1]), PROF_F)); self._mesh("gb", self.band(self.pb, self.grab(grab * 0.9, self.pb[:, 1], True), PROF_F, sp=-1.0)); R.draw(self.m_komm0)
        if nacht > 0.3 and self.fenster:
            for p in self.fenster: R.draw(self.m_laterne, I.place(p[0], p[1], p[2] - 0.1, 0.0, 1.6), emis=0.5 * nacht, lit=0.0)

    def rauch(self, t, nacht=0.0, dorf=True):
        R = self.R
        for i, p in enumerate(self.rohre + self.rohre_h + (self.kamine[::3] if dorf else [])):
            gr = 1.0 if i < len(self.rohre) else 1.8
            for j in range(6):
                u = (t * 0.14 + j / 6.0 + i * 0.137) % 1.0; R.draw(self.m_rauch, I.place(p[0] + 5.0 * u * u * gr, p[1] + 2.2 * u * u * gr + 0.3 * math.sin(i + 6 * u), p[2] + 5.5 * u * gr, 0.0, (0.22 + 1.5 * u) * gr), alpha=0.30 * (1 - u) * (1 - 0.6 * nacht), depth_write=False)
    def voegel(self, t, cam, nacht=0.0):
        if nacht > 0.6: return
        R = self.R
        for i in range(11):                                                                  # Kraehen kreisen ueber dem Niemandsland
            cx, cy = (XG + XB) / 2 + 30 * math.sin(i * 2.1), YW + 60 * math.sin(i * 1.3) + 8 * i - 40; rr = 14 + 3.0 * (i % 4); w = (0.16 + 0.02 * (i % 3)) * (1 if i % 2 else -1); a = w * t + i * 1.9; x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            R.draw(self.m_vogel[int(t * 3.2 + i * 0.37) % 2], I.place(x, y, float(self.H(x, y)) + 9 + 2.5 * math.sin(0.3 * t + i), a + (math.pi / 2 if w > 0 else -math.pi / 2), 1.25))
        for i, p in enumerate(self.pfosten[::2]):                                             # und sitzen auf den Drahtpfaehlen
            if abs(p[1] - cam.target[1]) < 90 and i % 3 != 2: R.draw(self.m_kraehe, I.place(p[0], p[1], p[2] + 1.15, 0.7 * i + 0.25 * math.sin(0.4 * t + i), 1.3))
    def fuhrwerk(self, t):
        R = self.R; P, S = self._fuhr if hasattr(self, "_fuhr") else self.__dict__.setdefault("_fuhr", _dichtweg(np.array([(MX + 620.0, MY + 78.0), (MX + 30.0, MY + 4.0)]), 2.0)); s = (40.0 + 1.25 * t) % S[-1]
        x, y = float(np.interp(s, S, P[:, 0])), float(np.interp(s, S, P[:, 1])); w = math.atan2(P[1, 1] - P[0, 1], P[1, 0] - P[0, 0]); z = float(self.H(x, y)) + 0.1; R.draw(self.m_wagen, I.place(x, y, z, w))
        for sy in (-0.45, 0.45): xx, yy = x + 3.25 * math.cos(w) - sy * math.sin(w), y + 3.25 * math.sin(w) + sy * math.cos(w); R.draw(self.m_ross[int(s / 1.7 * 12 + (sy > 0) * 6) % 12], I.place(xx, yy, float(self.H(xx, yy)) + 0.1, w))
    def kolonne(self, W, t, cam, radius, v=1.05, ab=1.7, wenzl=None, fein=None, atem=None, seite=0.0):
        """Maenner im Gaensemarsch auf dem Weg W; Gang haengt an der Wegstrecke. wenzl = Nummer des Mannes, dessen Ort zurueckgegeben wird. fein = (Ort, Radius): dort ausgearbeitete Landser."""
        R = self.R; L = W[1][-1]; n = int(L / ab); s0 = (v * t) % ab; NP = self.NP; ort = None; tg = cam.target
        for i in range(n):
            s = s0 + i * ab; x, y, z, w = self.auf_weg(W, s); nr = i - int(math.floor(v * t / ab))
            if seite: f_ = min(1.0, max(0.0, (x - KX - 2.0) / 10.0)); x += seite * f_ * math.sin(w); y -= seite * f_ * math.cos(w)      # Runde 9: rechts halten – ausserhalb der Graeben gehen Abloesung und Abgeloeste in zwei Linien aneinander vorbei (vorher durcheinander hindurch)
            if wenzl is not None and nr == wenzl: ort = (x, y, z)
            if (x - tg[0]) ** 2 + (y - tg[1]) ** 2 > radius ** 2 and not (fein is not None and (x - fein[0]) ** 2 + (y - fein[1]) ** 2 < fein[2] ** 2): continue
            gr = 0.95 + 0.09 * LB._h(nr, 3.0)
            if fein is not None and (x - fein[0]) ** 2 + (y - fein[1]) ** 2 < fein[2] ** 2: vv = 0 if (wenzl is not None and nr == wenzl) else 1 + nr % 2; R.draw(self.m_ldr[vv][int(s / (1.44 * (1.71, 1.77, 1.69)[vv] / 1.75) * NP) % NP], I.place(x, y, z, w))
            else: R.draw(self.m_geh[int(s / self.GS * NP) % NP], I.place(x, y, z, w) @ I.sc(gr, gr, gr))
            if atem is not None and nr % 2 == 0: u = (atem * 0.45 + 0.37 * nr) % 1.0; R.draw(self.m_rauch, I.place(x + (0.28 + 0.3 * u) * math.cos(w), y + (0.28 + 0.3 * u) * math.sin(w), z + 1.58 + 0.12 * u, 0.0, 0.05 + 0.13 * u), alpha=0.30 * (1 - u) * (u < 0.6), depth_write=False) if u < 0.6 else None
        return ort

    def tote_netz(self):
        """Runde 12: Netze aus tote.py (einmal gebaut): ([Gefallene je Haltung], [[Sturz-Zwischenbilder 0..6] je Haltung])."""
        if not hasattr(self, "_tote_n"):
            import tote; R = self.R; self._tote_n = ([R.mesh(tote.tot(v, seed=v + 3)) for v in range(tote.VAR)], [[R.mesh(tote.fall(j / (tote.NF - 1.0), v)) for j in range(tote.NF)] for v in range(tote.VAR)])
        return self._tote_n
    def stellung(self, t, cam, nacht=0.0, eimer=True, ohne_laeufer=False):
        """Leben in den Graeben: Besatzung (Tag) oder Posten (Nacht), Schoepfer mit Eimer, Briten ebenso, die stillen Gefallenen im Gras."""
        R = self.R
        if nacht < 0.5: R.draw(self.m_besatz)
        else: R.draw(self.m_posten, I.rz(math.pi)); R.draw(self.m_bposten)
        for i, (x, y, a) in enumerate(self.tote):                                               # Runde 12 (Nutzer: Tote schlaff/verdreht, nie wie zielend): tote.py statt gekipptem Stehenden
            if ohne_laeufer and i < 4: continue
            R.draw(self.tote_netz()[0][(1, 3, 0, 2, 1, 0, 3, 2)[i % 8]], I.place(x, y, float(self.H(x, y)) + 0.02, a + 0.3 * math.sin(i * 1.7)))
        if eimer and nacht < 0.5:
            for i, y in enumerate((YR + 3.1, 1052.0, 962.0, 1100.0, 908.0)):
                if abs(y - cam.target[1]) > 120: continue
                x = float(self.gx(y)); z = float(self.H(x, y)) + 0.04 - TIEF_F; k = int(((t * 0.21 + i * 0.37) % 1.0) * 24); M = I.place(x - 0.12, y, z, 0.0); R.draw(self.m_eimer[k], M)
                if self.m_tropfen[k] is not None: R.draw(self.m_tropfen[k], M)
            for i, y in enumerate((YW - 3.0, 1046.0, 948.0)):
                x = float(self.bx(y)); z = float(self.H(x, y)) + 0.04 - TIEF_F; k = int(((t * 0.19 + i * 0.41) % 1.0) * 24); M = I.place(x + 0.34, y, z, math.pi); R.draw(self.m_beimer[k], M)   # Runde 12: weiter von der Rueckwand (Kopf ging beim Buecken in die Wand)
                if self.m_btropfen[k] is not None: R.draw(self.m_btropfen[k], M)

    def antreten(self, t, glut=0.0, leer=0.0, lupe=False):
        """Schaubild auf dem Antreteplatz: t = Filmzeit (der Ersatz rueckt bis ~541 s ein, Gang haengt am Weg); glut = 2. Kompanie in Bernstein; leer = die fehlenden 1 600 als Schemen."""
        R = self.R; P = self.platz; AMB = np.array((2.0, 1.4, 0.45)); T = P[:, 4:7].copy(); k2 = self.platz_k == 1; T[k2] = T[k2] * (1 - glut) + AMB * glut; da = self.alt & ~self.nah_i; rest = (self.neu_T - t) * 1.45; an = self.neu & (rest <= 0); geht = self.neu & (rest > 0) & (rest < 75)
        A = np.concatenate([P[da | an, :4], T[da | an]], 1); R.draw(R.instances(self.m_platz, A)); R.draw(self.m_nah, tint=(0.16, 0.17, 0.19, 0.26) if lupe else (1.0, 0.72, 0.28, 0.35 * glut)); R.draw(self.m_nahw, tint=(1.0, 0.72, 0.28, 0.0 if lupe else 0.35 * glut)); R.draw(self.m_stab)
        if geht.any():
            x = P[geht, 0] - rest[geht]; z = self.H(x, P[geht, 1]); ph = (np.floor(x / self.GS * self.NP) % self.NP).astype(int)
            for k in range(self.NP):
                s = ph == k
                if s.any(): R.draw(R.instances(self.m_zugang[k], np.concatenate([x[s][:, None], P[geht, 1][s][:, None], z[s][:, None], P[geht, 3:4][s], T[geht][s]], 1)))
        if leer > 0.01: R.draw(self.m_leer, alpha=0.11 * leer, lit=0.0, tint=(0.62, 0.68, 0.80, 0.95), depth_write=False)

    # --------------------------------------------------------------------------------------------- Handlungen
    def schanzen(self, s, t, lauf=None, tempo=1.0, ueb=None, nah=None, tempo_ab=None):
        """Einstellung „sie graben sich ein“: s = Graben-Uhr (None vor dem ersten Spatenstich), t = Filmzeit. Jeder Mann liegt an seinem Loch, schanzt liegend, dann
        kniend, dann stehend und sinkt mit der Sohle ein. lauf = Liste (Nr, Startzeit, Fallzeit): die vier, die ueber das Feld laufen und fallen.
        nah = (x, y, r): wer dort kniend -> stehend wechselt, richtet sich in einer je Bild gebauten Zwischenhaltung auf (Pruefrunde: statt Bildblende/Doppelfigur)."""
        R = self.R; NP = self.NP; tt = t * tempo if tempo_ab is None else tempo_ab + (t - tempo_ab) * tempo   # tempo_ab: Takt ab dieser Zeit schneller, Phase stetig (sonst sprangen alle Schanzer)
        def aufrichten(u_k, u_s, w, art):                                                       # Haltung zwischen graeber(stand=False) und graeber(stand=True), w = 0..1
            sk = 1.74 / 1.75; mx = lambda a_, b_: np.asarray(a_, float) * (1 - w) + np.asarray(b_, float) * w
            st1 = 0.5 - 0.5 * math.cos(2 * math.pi * u_k); st2 = 0.5 - 0.5 * math.cos(2 * math.pi * u_s); s2 = math.sin(2 * math.pi * u_s)
            hl = mx((0.52 + 0.10 * st1, 0.05, 0.36 - 0.20 * st1), (0.50 + 0.10 * st2, 0.06, 0.66 - 0.34 * st2)); hr = mx((0.34 + 0.08 * st1, -0.10, 0.52 - 0.16 * st1), (0.26 + 0.06 * st2, -0.12, 0.98 - 0.26 * st2 + 0.10 * max(0.0, s2)))
            hz_ = (0.50 + 0.38 * w) * sk; fl = mx((-0.12, 0.06), (0.119, 0.07)) * sk; fr = mx((0.20, 0.07), (-0.171, 0.10)) * sk
            po = dict(wur=(0.0, 0.0, hz_), huefte=[np.array((0.0, 0.1 * sk, hz_)), np.array((0.0, -0.1 * sk, hz_))], fuss=[np.array((fl[0], 0.1 * sk, fl[1])), np.array((fr[0], -0.1 * sk, fr[1]))],
                      pol=[(1.0, 0.0, 0.25), (1.0, 0.0, 0.25)], pitch=[0.0, 0.0], T=I.tr(0.0, 0.0, hz_), kopf=np.eye(4))
            f = landser(None, rucksack=False, nah=True, art=art, lean=float(mx(0.42 + 0.22 * st1, 0.26 + 0.30 * st2)), nod=0.2 + 0.05 * w, pose=po, reach=(tuple(hl), tuple(hr)))
            spaten(f, f.hands[1], f.hands[0], 0.42 + 0.53 * w, 0.18 + 0.06 * w, 0.14 + 0.03 * w); return f
        def hinknien(u_k, w, art):                                                              # vom liegenden Schanzer (m_lgrab) zum knienden (m_knie = aufrichten(.., 0)), w = 0..1
            sk = 1.74 / 1.75; st = 0.5 - 0.5 * math.cos(2 * math.pi * u_k); wb = s1(0.0, 0.65, w); wr = s1(0.25, 1.0, w)     # erst die Beine heranziehen, dann den Leib aufrichten
            mx = lambda a_, b_, q: np.asarray(a_, float) * (1 - q) + np.asarray(b_, float) * q
            hx = float(mx(-0.37, 0.0, wb)); hz_ = float(mx(0.17, 0.50 * sk, wr))
            fl = mx((-1.20, 0.13, 0.08), (-0.12 * sk, 0.10 * sk, 0.06 * sk), wb); fr = mx((-1.18, -0.13, 0.08), (0.20 * sk, -0.10 * sk, 0.07 * sk), wb)
            po = dict(wur=(hx, 0.0, hz_), huefte=[np.array((hx, 0.1 * sk, hz_)), np.array((hx, -0.1 * sk, hz_))], fuss=[fl, fr],
                      pol=[tuple(mx((0.0, 0.0, -1.0), (1.0, 0.0, 0.25), wb)), tuple(mx((0.0, 0.0, -1.0), (1.0, 0.0, 0.25), wb))], pitch=[1.3 * (1 - wb), 1.3 * (1 - wb)], T=I.tr(hx, 0.0, hz_), kopf=np.eye(4))
            hl = mx((0.52 + 0.05 * st, 0.05, 0.10), (0.52 + 0.10 * st, 0.05, 0.36 - 0.20 * st), wr); hr = mx((0.36 + 0.04 * st, -0.10, 0.17 + 0.03 * st), (0.34 + 0.08 * st, -0.10, 0.52 - 0.16 * st), wr)
            f = landser(None, rucksack=False, nah=True, art=art, lean=float(mx(1.42, 0.42 + 0.22 * st, wr)), nod=float(mx(-1.0, 0.2, wr)), pose=po, reach=(tuple(hl), tuple(hr)))
            spaten(f, f.hands[1], f.hands[0], float(mx(0.34, 0.42, wr)), float(mx(0.16, 0.18, wr)), float(mx(0.13, 0.14, wr))); return f
        if not hasattr(self, "m_lgew"): g_ = Geo(); I.limb(g_, (-0.30, -0.36, 0.05), (0.88, -0.31, 0.05), 0.022, 0.015, (0.26, 0.17, 0.10), 5); self.m_lgew = R.mesh(g_)   # sein Gewehr (wie in m_lgrab)
        for brit, L_ in ((False, self.loch), (True, self.loch_b)):
            g = np.zeros(len(L_)) if s is None else self.grab(s * (0.9 if brit else 1.0), L_[:, 1], brit); fx = self.bx if brit else self.gx; w = 0.0 if brit else math.pi
            for k, (xl, y) in enumerate(L_):
                x = float(fx(y)); gk = float(g[k]); z = float(self.H(x, y)) + 0.04 - TIEF_F * gk; ph = tt * 1.25 + 0.37 * k; fertig = s is not None and gk > 0.985
                if abs(y - YW) > 230: continue
                wk = s1(0.08, 0.24, gk) if s is not None and 0.0 < gk < 0.24 and not brit and abs(y - YW) > 0.1 and nah is not None and ueb is None and math.hypot(x - nah[0], y - nah[1]) < nah[2] else -1.0
                if 0.0 <= wk < 1.0:                                                             # Pruefrunde: nah an der Kamera kniet der liegende Schanzer auf (vorher sprang er bei gk 0,16 vom Liegen ins Knien);
                                                                                                #  ab dem ersten Spatenstich liegt er schon als dieselbe Figur da (Wechsel der Netzart, solange er klein/fern ist)
                    self._mesh("knien%d" % k, hinknien(ph % 1.0, wk, 3), I.place(x + 0.25, y, z, w)); R.draw(self.m_lgew, I.place(x + 0.5, y, z, w), alpha=1 - s1(0.5, 1.0, wk))
                elif s is None or gk <= 0.0: R.draw(self.m_blieg if brit else self.m_lieg, I.place(x - 0.5 * math.cos(w), y, z, w))
                elif fertig: R.draw(self.m_bsteh if brit else self.m_steh, I.place(x + (0.2 if brit else -0.2), y, z, w + 0.3 * math.sin(k * 2.3)))
                elif brit: R.draw(self.m_lgrab[1][int(ph * 8) % 8], I.place(x - 0.5, y, z, w)) if gk < 0.25 else R.draw(self.m_bgrab[int(ph * 6) % 6], I.place(x, y, z, w + 0.4 * math.sin(k)))
                elif gk < 0.16 and abs(y - YW) > 0.1: R.draw(self.m_lgrab[0][int(ph * 8) % 8], I.place(x + 0.5, y, z, w))
                else:                                                                           # kniend -> stehend (gk 0,43..0,57), der Stehende taucht aus der Hocke auf
                    ue = s1(0.43, 0.57, gk); steh = (ue >= 0.5) if ueb is None or ue <= 0.0 or ue >= 1.0 else bool(ueb)       # ueb = 0/1: Haltung erzwingen (die Lupe blendet beide Bilder)
                    un = s1(0.30, 0.64, gk)                                                     # nah: laengeres Fenster (der Graben waechst im Zeitraffer, 0,43–0,57 waeren nur ~0,1 s)
                    if 0.0 < un < 1.0 and ueb is None and nah is not None and math.hypot(x - nah[0], y - nah[1]) < nah[2]:
                        ue = un; self._mesh("aufr%d" % k, aufrichten(ph % 1.0, (ph * 0.8) % 1.0, ue, (3, 6)[k % 2]), I.place(x + 0.25 - 0.05 * ue, y, z - 0.36 * ue * (1 - s1(0.5, 0.70, gk)), w + 0.5 * math.sin(k * 1.7) * s1(0.5, 0.75, gk)))
                    elif not steh: R.draw(self.m_knie[int(ph * 10) % 10], I.place(x + 0.25, y, z, w))
                    else: R.draw(self.m_grab[k % 2][int(ph * 0.8 * 12) % 12], I.place(x + 0.2 + 0.05 * (1 - ue), y, z - 0.36 * (1 - s1(0.5, 0.70, gk)), w + 0.5 * math.sin(k * 1.7) * s1(0.5, 0.75, gk)))
                if s is not None and 0.02 < gk < 0.985: self._wurf(x, y, z, ph * (1.0 if gk < 0.5 else 0.8), brit, gk)
            ys = np.concatenate([L_[:-1, 1] + (L_[1:, 1] - L_[:-1, 1]) * f for f in ((0.35, 0.68) if brit else (0.27, 0.52, 0.76))]); ge = np.zeros(len(ys)) if s is None else self.grab(s * (0.9 if brit else 1.0), ys, brit)
            for j, (y, gk) in enumerate(zip(ys, ge)):                                              # die Maenner zwischen den Loechern: scharren liegend, bis der Graben sie erreicht
                if abs(y - YW) > 230 or (not brit and abs(y - YW) < 1.7): continue
                x = float(fx(y)); gk = float(gk); z = float(self.H(x, y)) + 0.04 - TIEF_F * gk; ph = tt * 1.25 + 0.53 * j; xo = x - 0.5 * math.cos(w)
                if s is None: R.draw(self.m_blieg if brit else self.m_lieg, I.place(xo, y, z, w))
                elif gk <= 0.03: R.draw(self.m_lgrab[1 if brit else 0][int(ph * 8) % 8], I.place(xo, y, z, w))
                elif gk < 0.985: (R.draw(self.m_bgrab[int(ph * 6) % 6], I.place(x, y, z, w + 0.4 * math.sin(j))) if brit else R.draw(self.m_knie[int(ph * 10) % 10], I.place(x + 0.25, y, z, w))); self._wurf(x, y, z, ph, brit, gk)
                else: R.draw(self.m_bsteh if brit else self.m_steh, I.place(x + (0.2 if brit else -0.2), y, z, w + 0.3 * math.sin(j * 2.3)))
        def aufsteh(w):                                                                          # Pruefrunde: Aufstehen aus der Bauchlage (Gelenkfigur wie tote.py, Blick +x), w = 0..1 in ~0,65 s
            A = dict(P=(0.0, 0.0, 0.15), u=(1.0, 0.0, 0.06), s=(0.0, 1.0, 0.0), H=[(0.80, 0.18, 0.06), (0.78, -0.18, 0.06)], HP=[(-0.2, 1.0, -0.3), (-0.2, -1.0, -0.3)],
                     F=[(-0.86, 0.15, 0.08), (-0.86, -0.15, 0.08)], FP=[(0.0, 0.0, -1.0), (0.0, 0.0, -1.0)], Z=[(-0.9, 0.0, -0.4), (-0.9, 0.0, -0.4)], G=None, K=None, KF=None, KS=None, ab=False)
            B_ = dict(A, P=(0.0, 0.0, 0.18), u=(1.0, 0.0, 0.30), H=[(0.45, 0.24, 0.05), (0.45, -0.24, 0.05)], HP=[(-0.5, 0.6, 0.6), (-0.5, -0.6, 0.6)], F=[(-0.84, 0.15, 0.13), (-0.84, -0.15, 0.13)], Z=[(-0.4, 0.0, -0.9), (-0.4, 0.0, -0.9)])     # Haende unter die Brust
            C = dict(B_, P=(0.0, 0.0, 0.42), u=(1.0, 0.0, 0.45), H=[(0.55, 0.22, 0.05), (0.55, -0.22, 0.05)], HP=[(-0.6, 0.5, 0.3), (-0.6, -0.5, 0.3)],                                              # hochgestemmt, linkes Knie unter den Leib
                     F=[(-0.13, 0.10, 0.07), (-0.78, -0.14, 0.13)], FP=[(1.0, 0.0, 0.0), (0.0, 0.0, -1.0)], Z=[(-0.9, 0.0, -0.3), (-0.4, 0.0, -0.9)])
            D = dict(C, P=(0.02, 0.0, 0.58), u=(1.0, 0.0, 1.1), H=[(0.45, 0.25, 0.72), (0.36, -0.28, 0.60)], HP=[(-0.3, 0.8, -1.0), (-0.3, -0.8, -1.0)],                                            # Hocke, die Haende kommen hoch
                     F=[(0.30, 0.11, 0.07), (-0.42, -0.11, 0.10)], FP=[(1.0, 0.0, 0.3), (1.0, 0.0, -0.5)], Z=[(1.0, 0.0, -0.1), (0.5, 0.0, -0.85)])
            B2 = dict(B_, P=(0.0, 0.0, 0.28), u=(1.0, 0.0, 0.38), F=[(-0.42, 0.24, 0.20), (-0.84, -0.15, 0.13)], FP=[(0.5, 1.0, 0.0), (0.0, 0.0, -1.0)], Z=[(-0.9, 0.0, -0.3), (-0.4, 0.0, -0.9)])   # Knie seitlich heranziehen
            E = dict(tote._lauf(), G=None)
            # Runde 17 (Nutzer T2 2:29: „sie rennen ohne Gewehr los, beim Treffer haben sie ploetzlich eins“): das Gewehr ist in JEDER Phase da – liegend neben
            # der rechten Hand, beim Aufstemmen unter ihr, in der Hocke quer vor der Brust (aus den Haenden), im Lauf vorgehalten wie in tote._lauf/tote.fall.
            def _gh(J):                                                                          # Gewehr aus den Haenden (dieselbe Regel wie tote.fall: rechte Hand am Kolbenhals)
                h0, h1 = np.array(J["H"][1], float), np.array(J["H"][0], float); d = (h1 - h0) / max(1e-6, float(np.linalg.norm(h1 - h0))); return (h0 - d * 0.32, h0 + d * 0.92)
            GL = (np.array((0.00, -0.26, 0.06)), np.array((1.20, -0.20, 0.06)))                  # liegt neben/unter der rechten Hand, Muendung nach vorn
            GW = {id(A): GL, id(B_): GL, id(B2): GL, id(C): GL, id(D): _gh(D), id(E): _gh(E)}
            for (a_, b_, P_, Q_) in ((0.0, 0.20, A, B_), (0.20, 0.40, B_, B2), (0.40, 0.56, B2, C), (0.56, 0.78, C, D), (0.78, 1.0, D, E)):
                if w <= b_:
                    q = s1(a_, b_, w); g0, g1 = GW[id(P_)], GW[id(Q_)]; return tote._figur(tote._mix(P_, Q_, q), gewehr=(g0[0] * (1 - q) + g1[0] * q, g0[1] * (1 - q) + g1[1] * q))
            return tote._figur(E, gewehr=GW[id(E)])
        if lauf and not hasattr(self, "m_lauf_g"):                                                        # Runde 17: Laufschritt MIT vorgehaltenem Gewehr (Haende wie tote._lauf, damit der Sturz nahtlos anschliesst)
            L_ = tote._lauf(); self.m_lauf_g = []
            for k_ in range(NP):
                f_ = landser(None, rucksack=False, nah=False, art=4, walk=k_ / NP, tempo="fast", h=1.75, reach=(tuple(L_["H"][0]), tuple(L_["H"][1])))
                h0, h1 = np.array(f_.hands[1], float), np.array(f_.hands[0], float); d = (h1 - h0) / max(1e-6, float(np.linalg.norm(h1 - h0))); I.limb(f_, tuple(h0 - d * 0.32), tuple(h0 + d * 0.92), 0.024, 0.014, tote.HOLZ, 5)
                self.m_lauf_g.append(R.mesh(f_))
        for (nr, ts, tf) in (lauf or ()):                                                       # liegen – aufstehen (0,65 s) – anlaufen (Gang haengt am Weg) – fallen – still liegen
            xe, y, a = self.tote[nr]; v = 4.6; wa = 0.45; xs_ = xe + v * (tf - ts - wa / 2); dt = t - ts
            x = max(xe, xs_ - (0.0 if dt <= 0 else v * dt * dt / (2 * wa) if dt < wa else v * (dt - wa / 2))); z = float(self.H(x, y))
            if t > tf + 0.02:                                                                    # getroffen: Sturz aus dem Lauf (tote.fall), je Bild gebaut (stetig statt 19 Stufen), 1,3 s; Endlage = Ende des Sturzes (kein Sprung)
                vv = (1, 3, 0, 2)[nr % 4]; uf = (t - tf - 0.02) / 1.3
                if uf < 1.0: self._mesh("fall%d" % nr, tote.fall(uf, vv), I.place(x, y, z + 0.02, math.pi))
                else:
                    if not hasattr(self, "_fall1"): self._fall1 = {}
                    if vv not in self._fall1: self._fall1[vv] = R.mesh(tote.fall(1.0, vv))
                    R.draw(self._fall1[vv], I.place(x, y, z + 0.02, math.pi))
            elif t < ts:
                wu = (t - (ts - 0.65)) / 0.65
                if wu <= 0.0:
                    if not hasattr(self, "_auf0"): self._auf0 = R.mesh(aufsteh(0.0))
                    R.draw(self._auf0, I.place(x, y, z, math.pi))
                else: self._mesh("auf%d" % nr, aufsteh(wu), I.place(x, y, z, math.pi))
            else: R.draw(self.m_lauf_g[int((xs_ - x) / self.LS * NP) % NP], I.place(x, y, z, math.pi))
            if tf - 0.30 < t < tf + 1.3:                                                        # der Schuss von drueben: Muendungsblitz und Rauch am britischen Loch
                j = int(np.argmin(np.abs(self.loch_b[:, 1] - y))); bx_, by_ = float(self.bx(self.loch_b[j, 1])) + 1.0, float(self.loch_b[j, 1]); bz = float(self.H(bx_, by_)) + 0.35; d_ = t - (tf - 0.30)
                if d_ < 0.09: R.draw(self.m_blitz, I.place(bx_, by_, bz, 0.0, 0.35), lit=0.0)
                R.draw(self.m_rauch, I.place(bx_ + 0.6 * d_, by_ + 0.3 * d_, bz + 0.5 * d_, 0.0, 0.3 + 0.7 * d_), alpha=0.4 * (1 - d_ / 1.6), depth_write=False)

    def _wurf(self, x, y, z, ph, brit, gk):
        """Die Schaufel Erde fliegt nach vorn auf die wachsende Brustwehr (Wurfbahn, an den Schaufeltakt gebunden)."""
        u = ph % 1.0
        if 0.5 < u < 0.92: v = (u - 0.5) / 0.42; sg = 1.0 if brit else -1.0; self.R.draw(self.m_klumpen, I.place(x + sg * (0.5 + 1.5 * v), y + 0.2 * math.sin(7.0 * y), z + TIEF_F * gk + 0.55 + 1.5 * v - 1.9 * v * v, 3.0 * v, 1.0))
    def schnitt(self, yc, name="schnitt"):
        """Schnittflaeche quer durch den deutschen Graben bei y = yc (Blick nach Norden): Erdreich im Profil, Wasser im Querschnitt. Fuer die Lupen (Kamera schneidet mit der Nahebene davor ab)."""
        g = Geo(); x0 = float(self.gx(yc)); d = np.concatenate([[-14.0], PROF_F[:, 0], [14.0]]); hu = np.concatenate([[0.0], PROF_F[:, 1], [0.0]]); cu = np.concatenate([[0.0], PROF_F[:, 2], [0.0]]); X = x0 + d; Z = self.H(X, yc) + 0.04 + hu - cu; zu = float(self.H(x0, yc)) - 4.0
        for i in range(len(d) - 1):
            q = [(X[i], yc, zu), (X[i + 1], yc, zu), (X[i + 1], yc, Z[i + 1] - 0.22), (X[i], yc, Z[i] - 0.22)]; g.quads([q, q[::-1]], (0.25, 0.19, 0.12)); q = [(X[i], yc, Z[i] - 0.22), (X[i + 1], yc, Z[i + 1] - 0.22), (X[i + 1], yc, Z[i + 1]), (X[i], yc, Z[i])]; g.quads([q, q[::-1]], (0.36, 0.28, 0.17))
        zf = float(self.H(x0, yc)) + 0.04 - TIEF_F; q = [(x0 - 0.47, yc - 0.02, zf), (x0 + 0.5, yc - 0.02, zf), (x0 + 0.5, yc - 0.02, zf + WT), (x0 - 0.47, yc - 0.02, zf + WT)]; g.quads([q, q[::-1]], (0.40, 0.45, 0.46))
        self._mesh(name, g, False)
    def schnitt_k(self, x, y, zf, w=0.0, name="schnittk"):
        """Erdreich unter der Sohle des Verbindungsgrabens an der Schnittkante durch (x, y), laengs der Grabenrichtung w (Lupe Essentraeger)."""
        g = Geo(); c, s_ = 9.0 * math.cos(w), 9.0 * math.sin(w); q = [(x - c, y - s_, zf - 3.0), (x + c, y + s_, zf - 3.0), (x + c, y + s_, zf + 0.01), (x - c, y - s_, zf + 0.01)]; g.quads([q, q[::-1]], (0.25, 0.19, 0.12)); self._mesh(name, g, False)
    def wenzl_wasser(self, u, zeichne=True):
        """Wenzl in seiner Bucht (YW): steht bis zu den Knien im Wasser, Blick zur Brustwehr; verlagert das Gewicht, haucht in die Haende (Umlauf 7 s). Gewehr lehnt an der Wand."""
        u = u % 7.0; hauch = s1(1.6, 2.5, u) * (1 - s1(4.4, 5.3, u)); tritt = math.sin(2 * math.pi * u / 7.0); x = float(self.gx(YW)); z = float(self.H(x, YW)) + 0.04 - TIEF_F
        ha = lambda sd: (0.20 + 0.03 * hauch, sd * (0.12 - 0.07 * hauch), 1.12 + 0.36 * hauch)
        f = landser(None, rucksack=False, wenzl=True, nah=True, art=2, h=1.71, lean=0.06 + 0.05 * hauch + 0.015 * math.sin(u * 9.0) * (1 - hauch), nod=0.04 + 0.16 * hauch, step=0.22 * tritt, reach=(ha(1), ha(-1)))
        M = I.place(x - 0.02, YW, z, 2.3); self.wenzl_kopf = (x - 0.02, YW, z + 1.72)
        if zeichne:
            self._mesh("wz", f, M); g = Geo(); zs = z + TIEF_F - STUFE; I.limb(g, (x - 0.66, YW - 0.62, zs), (x - 1.0, YW - 0.66, zs + 1.22), 0.024, 0.014, (0.30, 0.19, 0.11), 6)       # Gewehr: Kolben auf dem Auftritt, Lauf an der Brustwehr
            self._mesh("wzg", g); zw = z + WT + 0.035                                             # Ringe im Wasser um die Beine (3,5 cm ueber dem Spiegel), laufen mit der Gewichtsverlagerung aus
            wc = (np.array(NASS) * 0.62 + np.array(WASSER) * 0.18) * 1.45                            # Pruefrunde: Ringe unregelmaessig, schmal, schwach und ausblendend (vorher perfekt runde weisse Scheibenringe)
            for j in range(2):
                ph = (u / 3.5 + j * 0.5) % 1.0; ra0 = 0.20 + 0.44 * ph; rw = 0.022 + 0.022 * (1 - ph); a = np.linspace(0, 2 * math.pi, 37); gr_ = Geo()
                rr = lambda aa, r0: r0 * (1.0 + 0.11 * math.sin(3 * aa + 1.7 * j + 2.0 * ph) + 0.05 * math.sin(5 * aa + 2.3 * j) + 0.03 * math.sin(8 * aa + 4.1 * j))
                gr_.quads([[(x - 0.02 + rr(a[i], ra0 - rw) * math.cos(a[i]), YW + rr(a[i], ra0 - rw) * math.sin(a[i]), zw), (x - 0.02 + rr(a[i], ra0) * math.cos(a[i]), YW + rr(a[i], ra0) * math.sin(a[i]), zw),
                            (x - 0.02 + rr(a[i + 1], ra0) * math.cos(a[i + 1]), YW + rr(a[i + 1], ra0) * math.sin(a[i + 1]), zw), (x - 0.02 + rr(a[i + 1], ra0 - rw) * math.cos(a[i + 1]), YW + rr(a[i + 1], ra0 - rw) * math.sin(a[i + 1]), zw)]
                           for i in range(36) if abs(rr(a[i], ra0) * math.cos(a[i])) < 0.44 and abs(rr(a[i + 1], ra0) * math.cos(a[i + 1])) < 0.44], tuple(wc))
                al = 0.55 * (1 - ph) ** 1.3 * s1(0.0, 0.08, ph)
                if gr_.p and al > 0.01: self.R.draw(self._mesh("wzr%d" % j, gr_, False), alpha=al, depth_write=False)
        return f, M
    def ratte(self, t, y0, lang=9.0, T=5.0):
        """Eine Ratte laeuft ueber die Sandsaecke der Brustwehr (Beinchen wechseln mit der Strecke), verschwindet in einer Luecke."""
        u = (t % T) / T; y = y0 + lang * (0.5 - u); x = float(self.gx(y)) - 1.42; self.R.draw(self.m_ratte[int(u * lang / 0.06) % 4], I.place(x, y, float(self.H(x, y)) + 0.04 + 0.92, -math.pi / 2, 1.5))
    def rutsch(self, u, y=None):
        """Die Rueckwand gibt nach (YR): u = Sekunden. 0,4–1,9 loest sich eine zusammenhaengende Lehmscholle, kippt und rutscht auf die Sohle; ab 1,6 drueckt
        einer AN der Abbruchstelle eine Faschine gegen die Wand (aus den Haenden berechnet). Der Schoepfer daneben gehoert zu stellung(). Runde 12: y = andere Stelle (k_linie: neben Wenzl, damit kein Schnitt noetig ist)."""
        R = self.R; YR = globals()["YR"] if y is None else y; x = float(self.gx(YR)); zg = float(self.H(x, YR)) + 0.04; zf = zg - TIEF_F; k = s1(0.4, 1.9, u); g = Geo(); c = LEHM * 0.80
        sch = Geo(); I.rbox(sch, (-0.42, -0.95, -0.55), (0.42, 0.95, 0.55), tuple(c), 0.16); I.rbox(sch, (-0.30, -0.60, 0.45), (0.36, 0.70, 0.72), tuple(c * 0.92), 0.12); I.rbox(sch, (-0.46, 0.2, -0.5), (-0.2, 0.9, 0.1), tuple(NASS * 1.1), 0.10)
        # Pruefrunde (Lehm sprang in einem Bild als dunkler Quader herein): die Scholle kippt erst um ihre Fusskante aus der Wand (0,4–1,15 s), dann rutscht der Fuss
        # ab und sie sackt auf die Sohle (0,85–1,9 s, beschleunigt); Endlage wie vorher. Die Abbruchnische zieht mit auf: weiche, flache Linsen aus frischem Lehm,
        # der Wandneigung folgend (Vorderseite 3 cm vor den Brettern), innen dunkler und nass – kein Quader mehr.
        kp = s1(0.4, 1.15, u); f = s1(0.85, 1.9, u); pv = np.array((-0.42, 0.0, -0.55)); th = -(0.55 * kp + 0.45 * f)
        P0 = np.array((x + 0.60, YR - 0.6, zf + 0.17)); P1 = np.array((x + 0.436, YR - 0.6, zf - 0.31)); P = P0.copy(); P[0] += (P1[0] - P0[0]) * f ** 0.8; P[1] += 0.0; P[2] += (P1[2] - P0[2]) * f ** 1.6
        I.add(g, sch, I.tr(*P) @ I.ry(th) @ I.rz(0.12 * f) @ I.tr(*(-pv)))
        for j in range(5):                                                                       # Brocken, die nachfallen (Wurfbahn, taumeln)
            kk = s1(0.25 + 0.12 * j, 0.8 + 0.05 * j, k); q0 = np.array((x + 0.95, YR - 1.3 + 0.36 * j, zg - 0.1)); q1 = np.array((x + 0.30 - 0.1 * (j % 2), YR - 1.5 + 0.42 * j, zf + WT + 0.05)); q = q0.copy(); q[:2] += (q1[:2] - q0[:2]) * kk ** 0.7; q[2] += (q1[2] - q0[2]) * kk * kk
            b = Geo(); I.rbox(b, (-0.13, -0.15, -0.10), (0.13, 0.15, 0.10), tuple(c * (0.85 + 0.06 * j)), 0.07); I.add(g, b, I.tr(*q) @ I.ry(-2.2 * kk * (1.0 + 0.25 * j)) @ I.rx(0.9 * kk * (j - 2)))
        nk = s1(0.55, 1.5, u)
        if nk > 0.01:
            sl = 0.127; xw = x + 0.465 + sl * 0.70 - 0.03                        # Bretterflaeche der Rueckwand in Hoehe der Nische, 3 cm davor (Linsen nur 9 cm dick: von der Seite sonst als stehendes Blatt sichtbar)
            for (sy, sz, dx_, col) in ((0.95, 0.62, 0.0, LEHM * 0.92), (0.70, 0.44, -0.035, NASS * 1.05), (0.42, 0.28, -0.07, NASS * 0.80)):
                s_ = (0.30 + 0.70 * nk); n = Geo(); n.sphere((0, 0, 0), 1.0, tuple(col), 0.0, 16, 8); I.add(g, n, I.tr(xw + dx_ * 0.9 + 0.035, YR - 0.6, zf + 1.30 - 0.62 * s_ - (0.62 - sz) * 0.5) @ I.ry(sl) @ I.sc(0.045, 0.8 * sy * s_, sz * s_))   # waechst von der Abbruchkante oben nach unten
        self._mesh("rutsch", g)
        heb = s1(1.0, 2.2, u); f = landser(None, rucksack=False, nah=True, art=7, bart="schnauz", h=1.76, lean=0.08 + 0.14 * heb, nod=0.1, step=0.3, reach=((0.26 + 0.22 * heb, 0.22, 0.70 + 0.42 * heb), (0.26 + 0.22 * heb, -0.22, 0.70 + 0.42 * heb)))
        hl, hr = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); m = (hl + hr) / 2 + (0.10, 0, 0.0); e = (hl - hr) / np.linalg.norm(hl - hr)
        for dz in (-0.10, 0.10): I.limb(f, m - e * 0.9 + (0, 0, dz), m + e * 0.9 + (0, 0, dz), 0.10, 0.10, (0.37, 0.29, 0.17), 6)
        for q in (-0.6, 0.0, 0.6): I.limb(f, m + e * q - e * 0.03, m + e * q + e * 0.03, 0.215, 0.215, (0.24, 0.18, 0.11), 8)
        self._mesh("fasch", f, I.place(x - 0.24, YR + 0.62, zf, 0.0))
    def traeger(self, t, n=3):
        """Essentraeger im Verbindungsgraben (hinab), zu zweit mit Kessel; -> Ort und Richtung des ersten Paars."""
        W = self.w_ab; sj = float(W[1][np.argmax(W[0][:, 0] < XG + 0.7)]); out = None
        for i in range(n):
            s = sj - 7.6 + 0.62 * (t - 574.0) - 11.0 * i; x, y, z, w = self.auf_weg(W, s); self.R.draw(self.m_traeger[int(s / 0.915 * self.NP) % self.NP], I.place(x, y, z, w))
            for j in range(3): u = (t * 0.5 + j / 3.0 + i * 0.3) % 1.0; self.R.draw(self.m_rauch, I.place(x, y - 0.2, z + 1.25 + 0.7 * u, 0.0, 0.07 + 0.16 * u), alpha=0.35 * (1 - u), depth_write=False)
            if i == 0: out = (x, y, z, w)
        return out
    def leuchtkugel(self, u, ort=(-828.0, 1105.0)):
        """Leuchtkugel ueber dem Niemandsland: steigt 1,1 s auf 24 m (Rauchspur), haengt, sinkt langsam, pendelt und treibt; -> (Ort, Staerke 0..1) oder None."""
        if u <= 0 or u > 8.0: self._lk = None; return None
        self._lk = (self._lk_ort(u, ort), s1(0.0, 0.45, u) * (1 - s1(6.5, 8.0, u)) * (0.92 + 0.08 * math.sin(23.0 * u)), u, ort); return self._lk[:2]
    def _lk_ort(self, u, ort):
        sink = max(0.0, u - 1.3); pend = s1(1.2, 2.4, u); return (ort[0] + 1.6 * u + 1.5 * pend * math.sin(1.9 * u), ort[1] - 2.2 * u + 0.9 * pend * math.sin(1.3 * u + 1.0), float(self.H(*ort)) + 24.0 * s1(0.0, 1.1, u) - 2.2 * sink)
    def leuchtkugel_bild(self):
        if getattr(self, "_lk", None):
            p, k, u, ort = self._lk; R = self.R
            for j in range(30):                                                                  # Rauchspur des Aufstiegs: bleibt stehen, wird breiter, verweht
                uj = 0.06 + 1.04 * j / 29.0
                if u <= uj: break
                q = self._lk_ort(uj, ort); al = u - uj; R.draw(self.m_rauch, I.place(q[0] + 0.5 * al, q[1] - 0.3 * al + 0.25 * math.sin(3.0 * j), q[2] + 0.15 * al, 0.0, 0.34 + 0.24 * al), alpha=0.22 * k * max(0.0, 1 - al / 5.5), lit=0.0, emis=0.55, depth_write=False)
            for i in range(27, -1, -1): R.draw(self.m_blitz, I.place(*p, 0.0, 0.20 * 1.125 ** i), alpha=(0.004 + 0.05 * (1 - i / 28.0) ** 1.6) * k, lit=0.0, depth_write=False)   # weicher Schein in vielen duennen Schichten (kein Ring)
            R.draw(self.m_blitz, I.place(*p, 0.0, 0.17), emis=2.2 * k, lit=0.0)

def _dichtweg(L, schritt):
    L = np.asarray(L, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); u = np.linspace(0, s[-1], max(2, int(s[-1] / schritt) + 1)); return np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1), u
