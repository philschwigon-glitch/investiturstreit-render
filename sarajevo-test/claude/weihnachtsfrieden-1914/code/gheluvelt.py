"""Geluveld (Gheluvelt), 28./29. Oktober 1914 – EIN Landschaftsmodell oestlich des Dorfes (Szene i_gheluvelt.py; das Nahe auf Augenhoehe: i_nah.py).
x = Ost, y = Nord, z = oben; Ursprung in der Mulde an der Strasse Menin–Ypern. Angriffsrichtung von Osten (+x) nach Westen (-x).

BELEGT (Sprechertext/Regimentsgeschichte, quellen/recherche-regiment-okt1914.md; Wikipedia en „First Battle of Ypres“, de „Koeniglich Bayerisches 16. Reserve-Infanterie-Regiment“,
de „Geluveld“): Dorf an der Strasse Menin–Ypern mit Kirche, Schloss und Windmuehle; Angriff am Morgen des 29.10.1914 von Osten im dichten Nebel (en.wp: „at dawn, in thick fog“;
dort angreifend das XXVII. Reservekorps = Sachsen und Wuerttemberger, die 6. bayer. Reserve-Division gehoerte zur Armeegruppe Fabeck); Maschinengewehre in der Muehle, britische
Berufssoldaten in einem Tabakfeld; Wuerttemberger und Sachsen schiessen von hinten, weil das Regiment Muetzen mit grauem Ueberzug statt Pickelhauben traegt; 349 Tote.
Am Vortag ein beschossenes deutsches Flugzeug, verirrte Feldkueche, Nachtmarsch auf brennende Doerfer zu, frische Graeber mit Helmen an der Strasse. Das Dorf selbst fiel erst am 31.10.

ANNAHMEN (ortsueblich bzw. zur Verdeutlichung, NICHT vermessen):
- Gelaende: Hoehen ueberhoeht (Huegel 12 m, Dorfruecken 15 m; in Wirklichkeit flachere Wellen). Lage von Huegel, Mulde, Bach, Hecken, Gehoeften sinnbildlich nach dem
  Satz des Kompaniefuehrers; kein Stadtplan des Dorfes. Die Strasse laeuft im Modell etwa West–Ost (in Wirklichkeit WNW–OSO).
- Runde 9: Nachtmarsch „ohne Tritt“ (jeder Mann mit eigener Schrittphase; ueblich bei Nacht-/Reisemarsch, fuer diese Nacht nicht belegt). Mengenfiguren: Tornister mit
  Mantelrolle als Hufeisen und aufgeschnalltem Kochgeschirr (Trageweise M1895 allgemein, quellen/recherche-ausruestung-1914.md; Einzelheiten vereinfacht). Zahl und Zeitpunkt
  der im Vorgehen Fallenden (vorn 390 von 500, hinten 184 von 660, vor dem Tabakfeld 270) sind Sinnbild fuer die hohen Verluste, nicht gezaehlt; ohne Blut, ohne Wunden.
- Genaue Lage von Muehle (hier: am Ostrand des Dorfes knapp suedlich der Strasse, Bockwindmuehle; das heutige Denkmal der Muehle steht suedlich der Meenseweg) und Tabakfeld
  (hier: am Hang noerdlich der Strasse; Ende Oktober abgeerntete Strunken mit welken Blaettern, ein Trockengestell).
- Rastplatz des Vortags, Feldweg der Feldkueche und Graeber liegen im Ostteil DESSELBEN Modells (der wirkliche Marsch war laenger: vier Stunden). Graeber: neun Huegel mit
  Holzkreuz und Pickelhaube am noerdlichen Strassenrand.
- Flugzeug: unbewaffneter Doppeldecker mit Zugpropeller, Eisernes Kreuz unter und auf den Fluegeln; Flughoehe 40 m und Abdrehen nach Norden, damit es im Bild bleibt.
- Licht: „gegen 6 Uhr“ lag der Sonnenaufgang (etwa 7.35 Uhr MEZ) noch fern – das Bild zeigt blaugrauen Nebel vor Tagesanbruch („frueh“), der zum Angriff heller wird („weiss“).
  Der Blick von oben auf die Nebeldecke (der Satz des Kompaniefuehrers als rote Linie) ist ein erklaerendes Bild, kein Augenzeugenblick.
- Nebel: Sicht unter 40 m = Dunstdichte 0,058/m auf Augenhoehe; fuer die britische Linie (0,0105) und die Schuesse von hinten (0,03) gelichtet, damit das Gemeinte zu sehen ist.
- Zahl und Stellung der Maschinengewehre (zwei Luken), Aufstellung der Briten, Formation der Schuetzenlinien, Wetter des Vortags (grau, trocken), Sanitaeter mit Laternen am Abend,
  Postkartenschreiber, Zaun und Heuschober hinter dem Huegel, Kopfweiden auf der Kuppe.
- Staerken sinnbildlich: 660 Mann in sechs Gliedern hinter dem Huegel (Wenzl im hintersten), 500 in vier Wellen in der Mulde, 190 mit Pickelhaube in zwei Linien, 150, die vor dem
  Tabakfeld aus dem Nebel auftauchen (Zeitraffer). Im Modell fallen 260 vorn und 89 durch das Feuer von hinten – die Aufteilung ist NICHT belegt.
- Die Linien mit Pickelhaube halten 18 m hinter den letzten Bayern (naeher als wahrscheinlich, damit beide im Dunst im selben Bild stehen).
- Der Kompaniefuehrer traegt dieselbe Muetze wie die Mannschaft; der Wortlaut seines Satzes ist ueberliefert, die Szene (er kniet vor den Liegenden) gestellt.
- Runde 16: Strohmieten, Ruebenmieten (Zuckerrueben-Ernte Ende Oktober), ein stehen gelassener Bauernkarren und alte Granattrichter zwischen Huegel und Mulde; drei Hoefe in
  der Mulde brennen am 29.10. (Rauch, Schein) – ortsueblich bzw. nach den Kaempfen seit dem 21.10. plausibel, Orte und Zahl gesetzt, NICHT belegt.
  Im Nebel: dunklere/hellere Baenke und Muendungsfeuer als weicher Schein (Sinnbild fuer „schiessen auf alles, was aus dem Nebel kommt“).
Gewalt ist stilisiert: Getroffene fallen und liegen ruhig, kein Blut."""
import math
import numpy as np
from drei import Geo
import drei
import innen as I, front, heimat, gemein as KG
import lechfeld as LF, leben as LB, bauten as B, schwandorf as SW, volk
import tote

def _glanz_netz(R, col, emis, q, k):
    """Runde 15: Schein als EINE Scheibe ohne Stufen. Die Deckung laeuft im Shader glatt aus: das Netz kommt in R._weich (dort Deckung = |cos(Normale, Blick)|^1,7),
    die Normalen der Ringe sind so geneigt, dass |cos| = f(rho)^(1/1,7) – mit dem Blickwinkel innerhalb der Scheibe (q = Radius/Abstand) verrechnet, sonst bliebe
    am Rand ein Saum. f(rho) = (1 − rho²)·(e^(−k rho²) − e^(−k))/(1 − e^(−k)): heller Kern, radial auslaufend, Rand mit Steigung 0 (keine Aussenkante)."""
    key = (tuple(col), emis, q, k); C = R.__dict__.setdefault("_glanz", {})
    if key in C: return C[key]
    NR, NS = 40, 48; rho = np.linspace(0.0, 1.0, NR + 1); f = (1.0 - rho ** 2) * (np.exp(-k * rho ** 2) - math.exp(-k)) / (1.0 - math.exp(-k))
    th = np.arccos(np.clip(f, 0.0, 1.0) ** (1.0 / 1.7)) - np.arctan(rho * q); a = np.linspace(0.0, 2 * math.pi, NS + 1)
    P = np.zeros((NR + 1, NS + 1, 3)); N = np.zeros_like(P); ca, sa = np.cos(a), np.sin(a)
    P[..., 0] = rho[:, None] * ca[None]; P[..., 1] = rho[:, None] * sa[None]
    N[..., 0] = np.sin(th)[:, None] * ca[None]; N[..., 1] = np.sin(th)[:, None] * sa[None]; N[..., 2] = np.cos(th)[:, None]
    T = []; TN = []
    for i in range(NR):
        for j in range(NS):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))):
                if i == 0 and tri[2] == (0, j + 1): continue                                                               # Mitte: nur ein Dreieck je Sektor
                T.append([P[u, v] for u, v in tri]); TN.append([N[u, v] for u, v in tri])
    g = Geo(); g.tris(np.array(T), col, emis, N=np.array(TN)); m = R.mesh(g); R._weich.add(id(m[0])); C[key] = m; return m

def glanz(R, eye, p, r, alpha, col=(1.0, 0.80, 0.46), emis=1.6, k=3.0, vor=0.0):
    """Weicher Licht-/Muendungsschein um p (Radius r, Deckung alpha in der Mitte): Scheibe genau zum Auge gedreht, ohne Stufen und ohne Aussenkante (_glanz_netz).
    vor = Anteil von r, um den die Scheibe zum Auge rueckt (damit Naheliegendes wie ein Muehlenkasten sie nicht mit harter Kante abschneidet)."""
    p = np.asarray(p, float); e = np.asarray(eye, float); n0 = e - p; d = float(np.linalg.norm(n0))
    if d < 1e-3 or alpha <= 0.002: return
    n0 /= d; sh = min(vor * r, 0.5 * d); p = p + n0 * sh; d -= sh
    if d <= 1.05 * r: alpha *= max(0.0, (d / r - 0.6) / 0.45)                                                          # Auge fast im Schein: ausblenden statt Scheibe vor der Linse
    if alpha <= 0.002: return
    q = round(min(0.6, r / d) / 0.02) * 0.02; up = np.array((0.0, 0.0, 1.0)) if abs(n0[2]) < 0.95 else np.array((0.0, 1.0, 0.0))
    u1 = np.cross(up, n0); u1 /= np.linalg.norm(u1); u2 = np.cross(n0, u1)
    M = np.eye(4); M[:3, 0] = u1 * r; M[:3, 1] = u2 * r; M[:3, 2] = n0 * r; M[:3, 3] = p
    R.draw(_glanz_netz(R, tuple(float(c) for c in col), float(emis), q, float(k)), M, alpha=min(0.99, alpha), lit=0.0, depth_write=False)

FG = np.array(front.FELDGRAU); KH = np.array(front.KHAKI); HAUT = np.array(I.SKIN); HOLZ = (0.33, 0.24, 0.15)
MZ = (0.50, 0.50, 0.45); UEBERZUG = (0.46, 0.46, 0.37)                 # Muetzenueberzug R.I.R. 16 · schilfgruener Helmueberzug der anderen
def sst(a, b, x): x = np.clip((np.asarray(x, float) - a) / (b - a), 0.0, 1.0); return x * x * (3 - 2 * x)
def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def hsh(a, b=0.0, c=0.0): x = np.sin(np.asarray(a, float) * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return x - np.floor(x)
RS = front._rausch

# ------------------------------------------------------------------------------------------------ Gelaende
def H(x, y):
    """Hoehe (m): Huegel bei x = 330, Mulde mit Bach bei x = 70, Gegenhang, Dorfruecken ab x = -290; sanfte Wellen bis zum Horizont."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    h = 12.0 * np.exp(-((x - 330.0) / 120.0) ** 2 - (y / 430.0) ** 2) + 15.0 * sst(-70.0, -290.0, x) * (1.0 - 0.45 * sst(-650.0, -1700.0, x)) * (0.82 + 0.18 * np.exp(-(y / 600.0) ** 2))
    h = h - 2.2 * np.exp(-((x - 70.0) / 85.0) ** 2) + 3.0 * sst(560.0, 1250.0, x) + 4.4 * (RS(x, y, 520.0, 3) - 0.5) + 1.8 * (RS(x, y, 190.0, 4) - 0.5)
    return h
def hz(x, y): return float(H(x, y))
def p3(x, y, dz=0.0): return (float(x), float(y), hz(x, y) + dz)

STRASSE = KG.glatt(np.array([(-3600.0, 420.0), (-1700.0, 215.0), (-900.0, 105.0), (-430.0, 30.0), (-250.0, 8.0), (0.0, -14.0), (330.0, -40.0), (700.0, -70.0), (1100.0, -108.0), (1900.0, -200.0), (3600.0, -420.0)]), 2)
QUER = KG.glatt(np.array([(-390.0, -3400.0), (-350.0, -900.0), (-338.0, -300.0), (-330.0, 22.0), (-318.0, 330.0), (-280.0, 950.0), (-200.0, 3400.0)]), 2)      # Strasse Zandvoorde – Beselare durch das Dorf
IRRWEG = KG.glatt(np.array([(868.0, -90.0), (884.0, -128.0), (930.0, -205.0), (1010.0, -300.0), (1065.0, -420.0), (1180.0, -560.0), (1400.0, -700.0)]), 2)       # der falsche Weg der Feldkueche
FELDWEGE = [IRRWEG, KG.glatt(np.array([(120.0, -20.0), (128.0, 60.0), (150.0, 150.0), (135.0, 300.0), (160.0, 520.0)]), 2), KG.glatt(np.array([(20.0, -16.0), (10.0, -110.0), (-25.0, -230.0), (-10.0, -420.0)]), 2),
            KG.glatt(np.array([(905.0, -92.0), (900.0, -20.0), (915.0, 110.0), (960.0, 260.0), (940.0, 520.0)]), 2), KG.glatt(np.array([(560.0, -62.0), (540.0, 80.0), (585.0, 240.0), (560.0, 480.0)]), 2),
            KG.glatt(np.array([(-330.0, 150.0), (-380.0, 175.0), (-415.0, 215.0)]), 1)]
BACH = KG.glatt(np.array([(40.0, -700.0), (62.0, -420.0), (84.0, -210.0), (70.0, -60.0), (66.0, 60.0), (88.0, 220.0), (60.0, 420.0), (95.0, 700.0)]), 2)
WEGP = np.concatenate([np.stack([np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(P)), P[:, 0]), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(P)), P[:, 1])], 1) for P in FELDWEGE])
def sy(x): return float(np.interp(x, STRASSE[:, 0], STRASSE[:, 1]))
def auf_linie(P, s):
    """Punkt und Richtung bei Bogenlaenge s (m) auf dem Linienzug P."""
    L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); s = float(np.clip(s, 0.0, L[-1] - 1e-3)); k = int(np.searchsorted(L, s, "right") - 1); k = min(k, len(P) - 2); u = (s - L[k]) / (L[k + 1] - L[k])
    d = P[k + 1] - P[k]; return P[k, 0] + d[0] * u, P[k, 1] + d[1] * u, math.atan2(d[1], d[0])
def abstand(XX, YY, P, bis=60.0):
    """Abstand jedes Punkts zum Linienzug P (nur nahe Punkte genau, sonst `bis`)."""
    D = np.full(XX.shape, bis, float); a = P[:-1]; b = P[1:]
    for (ax, ay), (bx, by) in zip(a, b):
        m = (XX > min(ax, bx) - bis) & (XX < max(ax, bx) + bis) & (YY > min(ay, by) - bis) & (YY < max(ay, by) + bis)
        if not m.any(): continue
        px, py = XX[m] - ax, YY[m] - ay; dx, dy = bx - ax, by - ay; u = np.clip((px * dx + py * dy) / (dx * dx + dy * dy), 0, 1); D[m] = np.minimum(D[m], np.hypot(px - u * dx, py - u * dy))
    return D

LAGER = (848.0, -52.0, 962.0, 62.0)                                    # Rastwiese des Vortags noerdlich der Strasse (x0, y0, x1, y1)
TABAK = (-252.0, 48.0, -172.0, 142.0)                                  # Tabakfeld am Hang noerdlich der Strasse
MUEHLE = (-198.0, -52.0); KIRCHE = (-352.0, 64.0); SCHLOSS = (-430.0, 250.0); GRAB_X = 572.0; GRAB_N = 9
BRAND = [(-1950.0, 620.0), (-2250.0, -380.0), (-1500.0, -1050.0), (-1650.0, 1500.0)]   # brennende Doerfer am westlichen Horizont (Sinnbilder)
PAL = np.array(((0.43, 0.40, 0.26), (0.33, 0.28, 0.21), (0.33, 0.38, 0.22), (0.31, 0.36, 0.20), (0.39, 0.36, 0.23), (0.28, 0.33, 0.20), (0.41, 0.38, 0.25), (0.33, 0.36, 0.21), (0.32, 0.28, 0.21), (0.35, 0.39, 0.23), (0.31, 0.35, 0.20), (0.37, 0.36, 0.23)))   # Stoppel, Sturzacker, Wintersaat, Weide, Brache, Rueben, Stoppel, Weide, Acker, Klee

def farbe(XX, YY, wege=True):
    """Bodenfarbe als stetige Funktion: flandrische Kleinparzellen (weiche Raine), Weiden in der Mulde, Hofraeume, Wegraender, Bachlauf, Tabakfeld, Rastwiese."""
    c, s = math.cos(0.33), math.sin(0.33); U = XX * c + YY * s + 70.0 * (RS(XX, YY, 260.0, 21) - 0.5) + 16.0 * (RS(XX, YY, 70.0, 23) - 0.5); V = -XX * s + YY * c + 70.0 * (RS(XX, YY, 260.0, 22) - 0.5) + 16.0 * (RS(XX, YY, 70.0, 24) - 0.5)
    bu, bv = 210.0, 150.0; ju, jv = np.floor(U / bu), np.floor(V / bv); quer = hsh(ju, jv, 2.0) < 0.5; nst = 3 + (hsh(ju, jv, 3.0) * 5).astype(int)                       # Block -> 3..7 Streifen, laengs oder quer
    fu = U / bu - ju; fv = V / bv - jv; q = np.where(quer, fu, fv); kq = np.floor(q * nst + 0.35 * (hsh(ju, jv, 4.0) - 0.5)); k = (hsh(ju * 7.0 + kq, jv * 3.0 - kq, 5.0) * len(PAL)).astype(int) % len(PAL)
    C = PAL[k] * (0.90 + 0.20 * hsh(ju + kq, jv - 2 * kq, 9.0))[..., None]; ds = np.abs((q * nst + 0.35 * (hsh(ju, jv, 4.0) - 0.5)) - kq - 0.5); ds = (0.5 - ds) * np.where(quer, bu, bv) / nst
    du = np.minimum(fu, 1 - fu) * bu; dv = np.minimum(fv, 1 - fv) * bv; rain = 1.0 - sst(0.5, 5.5, np.minimum(np.minimum(du, dv), ds)); gras = np.array((0.31, 0.34, 0.20))
    C = C * (1 - 0.8 * rain[..., None]) + gras * 0.8 * rain[..., None]
    mulde = np.exp(-((XX - 70.0) / 110.0) ** 2) * sst(900.0, 500.0, np.abs(YY)); wi = np.array((0.30, 0.37, 0.20)) * (0.92 + 0.16 * RS(XX, YY, 30.0, 31))[..., None]; C = C * (1 - 0.7 * mulde[..., None]) + wi * 0.7 * mulde[..., None]
    C = C * (0.90 + 0.12 * RS(XX, YY, 75.0, 11) + 0.08 * RS(XX, YY, 13.0, 12))[..., None]
    x0, y0, x1, y1 = TABAK; tb = sst(x0 - 5, x0 + 4, XX) * sst(x1 + 5, x1 - 4, XX) * sst(y0 - 5, y0 + 4, YY) * sst(y1 + 5, y1 - 4, YY); C = C * (1 - tb[..., None]) + np.array((0.34, 0.29, 0.19)) * (0.92 + 0.14 * RS(XX, YY, 9.0, 41))[..., None] * tb[..., None]
    x0, y0, x1, y1 = LAGER; lg = sst(x0 - 16, x0 + 10, XX) * sst(x1 + 16, x1 - 10, XX) * sst(y0 - 14, y0 + 8, YY) * sst(y1 + 16, y1 - 10, YY); C = C * (1 - lg[..., None]) + np.array((0.34, 0.38, 0.21)) * (0.90 + 0.18 * RS(XX, YY, 17.0, 42))[..., None] * lg[..., None]
    dorf = np.clip(np.exp(-((XX + 345.0) / 150.0) ** 2 - ((YY - 30.0) / 120.0) ** 2) * 1.5, 0, 1) * (0.55 + 0.45 * RS(XX, YY, 40.0, 51)); C = C * (1 - 0.6 * dorf[..., None]) + np.array((0.40, 0.36, 0.27)) * 0.6 * dorf[..., None]
    if wege:
        erde = np.array((0.42, 0.37, 0.28)); d = np.minimum(abstand(XX, YY, STRASSE), abstand(XX, YY, QUER)); k_ = (1 - sst(4.0, 13.0, d))[..., None] * 0.75; C = C * (1 - k_) + erde * (0.93 + 0.12 * RS(XX, YY, 6.0, 61))[..., None] * k_
        for P in FELDWEGE: d = abstand(XX, YY, P); k_ = (1 - sst(1.2, 5.5, d))[..., None] * 0.85; C = C * (1 - k_) + erde * 0.95 * k_
        d = abstand(XX, YY, BACH); k_ = (1 - sst(1.5, 7.0, d))[..., None]; C = C * (1 - 0.8 * k_) + np.array((0.24, 0.30, 0.20)) * 0.8 * k_; k_ = (1 - sst(0.4, 3.0, d))[..., None]; C = C * (1 - k_) + np.array((0.27, 0.32, 0.35)) * k_
    return C

def gitter(g, X, Y, wege=True, dz=0.0, rand=None):
    XX, YY = np.meshgrid(X, Y); Z = H(XX, YY) + dz; C = farbe(XX, YY, wege)
    if rand is not None:                                                # Randknoten auf die Gerade des groben Nachbarnetzes legen (keine Risse)
        n = rand
        for A in (Z[0], Z[-1], Z[:, 0], Z[:, -1]):
            i = np.arange(len(A)); k0 = (i // n) * n; k1 = np.minimum(k0 + n, len(A) - 1); u = (i - k0) / n; A[:] = A[k0] * (1 - u) + A[k1] * u
    P = np.stack([XX, YY, Z], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    return Q, CQ
def qt(g, Q, C): g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([C[:, [0, 1, 2]], C[:, [0, 2, 3]]]))
def band3(g, P, breite, col, lift=0.10, r=None, schritt=5.0):
    """Strassenband, das dem Gelaende folgt (Raender je auf eigener Hoehe + lift)."""
    Pd, _ = KG.weg(P, schritt) if False else (None, None); L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); s = np.arange(0.0, L[-1], schritt); A = np.stack([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])], 1)
    T = np.gradient(A, axis=0); T /= np.maximum(1e-6, np.linalg.norm(T, axis=1))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1) * breite / 2; Lf = A - N; Rt = A + N; M = A
    zl = H(Lf[:, 0], Lf[:, 1]) + lift; zr = H(Rt[:, 0], Rt[:, 1]) + lift; zm = np.maximum(H(M[:, 0], M[:, 1]) + lift + 0.05, (zl + zr) / 2 + 0.05); col = np.asarray(col, float); Q = []; C = []
    for i in range(len(A) - 1):
        f = 1.0 if r is None else r.uniform(0.95, 1.05)
        Q.append([(*Lf[i], zl[i]), (*Lf[i + 1], zl[i + 1]), (*M[i + 1], zm[i + 1]), (*M[i], zm[i])]); Q.append([(*M[i], zm[i]), (*M[i + 1], zm[i + 1]), (*Rt[i + 1], zr[i + 1]), (*Rt[i], zr[i])]); C += [col * f, col * f]
    g.quads(Q, np.array(C))

# ------------------------------------------------------------------------------------------------ Mengenfigur
LIEG = np.array(((0.0, 0, 1.0, -0.9), (0, 1.0, 0, 0), (-1.0, 0, 0, 0.21), (0, 0, 0, 1.0)))       # aufrecht gebaut -> baeuchlings, Kopf nach +x
RUECK = np.array(((0.0, 0, -1.0, 0.9), (0, 1.0, 0, 0), (1.0, 0, 0, 0.16), (0, 0, 0, 1.0)))       # aufrecht gebaut -> auf dem Ruecken, Kopf nach -x
def kopfzeug(g, Hd, kopf, r=0.108, col=None, haar=(0.25, 0.20, 0.14), seg=9):
    """Kopfbedeckung im Kopfsystem Hd (Ursprung Kopfmitte, +x Gesicht): "muetze" = Wachstuchmuetze mit grauem Ueberzug (R.I.R. 16), "pickel" = Pickelhaube mit Ueberzug,
    "brit" = britische Schirmmuetze (khaki), "bar" = ohne."""
    k = r / 0.108; m = Geo()
    if kopf == "muetze":
        m.revolve([(0.114 * k, 0.040 * k), (0.126 * k, 0.118 * k), (0.118 * k, 0.140 * k), (0.03 * k, 0.1458 * k), (0.0002, 0.146 * k)], seg, MZ); m.revolve([(0.116 * k, 0.036 * k), (0.118 * k, 0.060 * k)], seg, tuple(c * 0.86 for c in MZ))
        s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.10, 0.10, 0.11), 0.0, 6, 3); I.add(m, s_, I.tr(0.118 * k, 0, 0.048 * k) @ I.sc(0.075 * k, 0.095 * k, 0.013 * k))
    elif kopf == "pickel":
        c = np.array(UEBERZUG if col is None else col); d = Geo(); d.sphere((0, 0, 0), 1.0, c, 0.0, seg, 6); I.add(m, d, I.tr(0, 0, 0.035 * k) @ I.sc(0.124 * k, 0.122 * k, 0.118 * k))
        for (dx, sx_) in ((0.105, 0.085), (-0.105, 0.095)): s_ = Geo(); s_.sphere((0, 0, 0), 1.0, c * 0.90, 0.0, 6, 3); I.add(m, s_, I.tr(dx * k, 0, 0.012 * k) @ I.ry(0.35 if dx > 0 else -0.45) @ I.sc(sx_ * k, 0.105 * k, 0.014 * k))
        m.revolve([(0.040 * k, 0.140 * k), (0.030 * k, 0.165 * k), (0.016 * k, 0.185 * k), (0.012 * k, 0.262 * k), (0.002, 0.285 * k)], 7, c * 1.04)
    elif kopf == "brit":
        c = KH * 0.95 if col is None else np.array(col); m.revolve([(0.112 * k, 0.035 * k), (0.114 * k, 0.085 * k), (0.156 * k, 0.118 * k), (0.150 * k, 0.136 * k), (0.03 * k, 0.1418 * k), (0.0002, 0.142 * k)], seg, c)
        s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.22, 0.16, 0.10), 0.0, 6, 3); I.add(m, s_, I.tr(0.125 * k, 0, 0.040 * k) @ I.ry(0.25) @ I.sc(0.075 * k, 0.10 * k, 0.013 * k))
    else:
        d = Geo(); d.sphere((0, 0, 0), 1.0, haar, 0.0, 8, 5); I.add(m, d, I.tr(-0.012 * k, 0, 0.028 * k) @ I.sc(0.108 * k, 0.110 * k, 0.095 * k))
    I.add(g, m, Hd); return g

def kerl(pose="steh", ph=0.0, kopf="muetze", col=None, gewehr=True, gepaeck=True, k=1.0, ang=0.0, binde=False):
    """Menschenform fuer Exemplar-Mengen, Blick +x (danach um ang gedreht). pose: steh | geh | sturm | hoch (k = 0..1 Gewehr gehoben) | ziel | knie | sitz |
    lieg (baeuchlings im Anschlag) | tot (liegt still, Gesicht nach unten) | ruh (auf dem Ruecken, schlaeft) | fall1 | fall2 | trage (geht, Haende an Griffen)."""
    g = Geo(); col = FG if col is None else np.asarray(col, float); hose = col * 0.84; led = (0.30, 0.20, 0.12); holz = (0.26, 0.17, 0.10)
    hip = 0.92; lean = 0.0; nick = 0.0; hand = [None, None]; gw = None; beine = None; a = 0.0; ampl = 1.0; glob = None; base = pose
    if pose in ("fall1", "fall2"): base = "sturm"; ph = 0.30
    if base in ("geh", "trage"): a = 0.50 * math.sin(2 * math.pi * ph)
    elif base == "sturm": a = 0.66 * math.sin(2 * math.pi * ph); lean = 0.30; hip = 0.88; ampl = 1.5
    elif base == "knie": hip = 0.52; beine = [((0.40, 0.50), (0.40, 0.06)), ((0.10, 0.07), (-0.32, 0.07))]; lean = 0.10
    elif base == "sitz": hip = 0.14; beine = [((0.34, 0.47), (0.56, 0.06)), ((0.36, 0.44), (0.60, 0.06))]; lean = 0.22; nick = 0.15
    mp = None
    if drei.LOOK and base in ("geh", "trage", "sturm") and pose not in ("fall1", "fall2"):                              # Runde 9 (Nutzer: Laufstil aus der Bewegungsdatenbank ueberall): Mengenfiguren gehen/laufen nach echter Aufnahme
        import mocap; mp = mocap.pose({"geh": "gehen", "trage": "gehen", "sturm": "joggen"}[base], ph, 1.0, weg={"geh": 1.55, "trage": 1.55, "sturm": 2.3}[base]); hip = float(mp["wur"][2]); lean = 0.16 if base == "sturm" else (0.04 if base == "geh" else 0.0)
    if base == "knie" and not gewehr: lean = 0.42; nick = 0.35                                                         # Runde 12: kniender Sanitaeter beugt sich ueber den Gefallenen (sah aus wie ein Schuetze im Anschlag)
    T = (mp["T"] @ I.ry(lean)) if mp is not None else I.tr(0, 0, hip) @ I.ry(lean)
    def W(p): return (T @ np.array((p[0], p[1], p[2], 1.0)))[:3]
    if base in ("hoch", "ziel", "knie"):
        el = 1.15 * k - 0.22 * (1 - k) if base == "hoch" else 0.0; d = np.array((math.cos(el), 0.0, math.sin(el)))
        if base == "hoch": lean = -0.16 * k; nick = -0.75 * k; T = I.tr(0, 0, hip) @ I.ry(lean)
        S = W((0.06, -0.19, 0.50 - 0.10 * (1 - k if base == "hoch" else 0.0))); bu = S - d * 0.03; hand[1] = bu + d * 0.30 + np.array((0, 0.02, -0.05)); hand[0] = bu + d * 0.66 + np.array((0, 0.12, -0.03)); gw = (bu - d * 0.02, bu + d * 1.23)
    if base == "knie" and not gewehr: hand = [np.array((0.50, 0.16, 0.50)), np.array((0.52, -0.14, 0.46))]; gw = None
    if base == "sturm": hand[1] = np.array((0.20, -0.17, 0.98)); hand[0] = np.array((0.50, 0.06, 1.16)); d = hand[0] - hand[1]; d /= np.linalg.norm(d); gw = (hand[1] - d * 0.32, hand[1] + d * 0.92)
    elif base == "sitz": hand = [np.array((0.36, 0.15, 0.50)), np.array((0.38, -0.15, 0.47))]
    elif base == "lieg": hand = [np.array((0.10, 0.03, 1.86)), np.array((0.10, -0.15, 1.60))]; d = np.array((0.0, 0.10, 0.99)); d /= np.linalg.norm(d); gw = (np.array((0.07, -0.19, 1.34)), np.array((0.07, -0.19, 1.34)) + d * 1.23); nick = -1.05; glob = LIEG
    elif base == "tot": hand = [np.array((0.09, 0.30, 1.70)), np.array((0.07, -0.30, 1.02))]; gw = (np.array((0.13, -0.50, 0.75)), np.array((0.13, -0.36, 1.97))); nick = 0.1; glob = LIEG
    elif base == "ruh": glob = RUECK; nick = -0.1
    elif base == "trage": hand = [np.array((0.02, 0.27, 0.74)), np.array((0.02, -0.27, 0.74))]
    if drei.LOOK and pose in ("fall1", "fall2"):                                                                           # Runde 9: Getroffene deutlicher lesbar (auch von hinten): Arme fliegen auseinander, das Gewehr faellt, der Koerper kippt seitlich weg
        hand = [np.array((0.16, 0.48, 1.52)), np.array((0.10, -0.52, 1.32))] if pose == "fall1" else [np.array((0.36, 0.42, 1.18)), np.array((0.30, -0.46, 1.00))]; nick = -0.45 if pose == "fall1" else 0.2
        gw = (np.array((0.36, -0.42, 0.50)), np.array((0.58, -0.56, 1.66))) if pose == "fall1" else None
    for i, (sd, s_) in enumerate(((1, a), (-1, -a))):                                                                     # Beine
        hp = (0.0, sd * 0.085, hip); vxz = None
        if mp is not None:
            hp = tuple(mp["huefte"][i]); kn, fu = I._ik(mp["huefte"][i], mp["fuss"][i], 0.43, 0.40, mp["pol"][i]); kn, fu = tuple(kn), tuple(fu); pt = float(np.clip(mp["pitch"][i], -0.5, 1.1)); vxz = (math.cos(pt), -math.sin(pt))
        elif beine is not None: (kx, kz), (fx, fz) = beine[i]; kn = (kx, sd * 0.10, kz); fu = (fx, sd * 0.10, fz)
        else:
            beug = (max(0.0, -math.cos(2 * math.pi * ph) * sd) * 0.5 * ampl) if base in ("geh", "sturm", "trage") else 0.0; sp = sd * 0.03 if base in ("tot", "ruh") else 0.0
            kn = (math.sin(s_) * 0.45, sd * 0.085 + sp, hip - math.cos(s_) * 0.45); fu = (kn[0] + math.sin(s_ - beug) * 0.41, sd * 0.085 + 3 * sp, max(0.06, kn[2] - math.cos(s_ - beug) * 0.41))
        I.limb(g, hp, kn, 0.088, 0.076, hose, 6); I.limb(g, kn, fu, 0.074, 0.066, hose if kopf != "brit" else col * 0.72, 6)
        vx, vz = (1.0, 0.0) if base not in ("lieg", "tot", "ruh") else ((0.0, -1.0) if base == "ruh" else (0.3, 1.0)); vx, vz = (vx, vz) if base != "ruh" else (1.0, 0.0)
        if vxz is not None: vx, vz = vxz
        I.limb(g, (kn[0] + (fu[0] - kn[0]) * 0.3, fu[1], kn[2] + (fu[2] - kn[2]) * 0.3), fu, 0.076, 0.068, led, 6); I.limb(g, (fu[0] - 0.03 * vx, fu[1], fu[2] - 0.03 * vz), (fu[0] + 0.15 * vx, fu[1], fu[2] + 0.15 * vz), 0.062, 0.05, led, 5)
    b = Geo(); b.revolve([(0.0, 0.0), (0.150, 0.02), (0.168, 0.16), (0.186, 0.42), (0.170, 0.56), (0.075, 0.63), (0.0, 0.64)], 10, col); I.add(g, b, T @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))                    # Rumpf, Koppel
    r_ = Geo(); r_.revolve([(0.172, 0.13), (0.178, 0.155), (0.172, 0.18)], 10, led); I.add(g, r_, T @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))
    for i, sd in enumerate((1, -1)):                                                                                       # Arme
        S = W((0.0, sd * 0.225, 0.50)); s_ = a if sd > 0 else -a
        if hand[i] is None and mp is not None: el_ = S + mp["ob"][i] * 0.30; ha = el_ + mp["un"][i] * 0.27
        elif hand[i] is None:
            el_ = S + np.array((math.sin(-s_ * 0.7) * 0.30, sd * 0.015, -math.cos(s_ * 0.7) * 0.30)); ha = el_ + np.array((math.sin(-s_ * 0.7 + 0.25) * 0.27, -sd * 0.005, -math.cos(-s_ * 0.7 + 0.25) * 0.27))
        else: el_, ha = I._ik(S, hand[i], 0.30, 0.27, (-0.3, sd * 0.8, -1.0) if base not in ("lieg", "tot") else (-0.6, sd * 1.0, -0.2))
        I.limb(g, S, el_, 0.056, 0.048, col, 5); I.limb(g, el_, ha, 0.048, 0.042, col, 5); g.sphere(tuple(ha), 0.044, HAUT, 0.0, 5, 3)
        if binde and sd > 0: I.limb(g, S + (el_ - S) * 0.45, S + (el_ - S) * 0.75, 0.062, 0.060, (0.92, 0.92, 0.90), 6)
    Hd = T @ I.tr(0.02, 0, 0.68) @ (mp["kopf"] if mp is not None else np.eye(4)) @ I.ry(nick); h_ = Geo(); h_.sphere((0, 0, 0), 0.108, HAUT, 0.0, 8, 6); I.limb(h_, (0, 0, -0.16), (0, 0, -0.06), 0.055, 0.05, HAUT, 5); I.add(g, h_, Hd); kopfzeug(g, Hd, kopf)
    if gepaeck and base not in ("ruh", "sitz"):
        p_ = Geo(); p_.sphere((0, 0, 0), 1.0, (0.44, 0.42, 0.33) if kopf != "brit" else KH * 0.8, 0.0, 7, 5); I.add(g, p_, T @ I.tr(-0.20, 0, 0.37) @ I.sc(0.10, 0.17, 0.20))
        if kopf != "brit" and drei.LOOK:                                                                                   # Runde 9 (Nutzer: „komisches schwarzes Ding hinten drauf“): Mantelrolle als runder Hufeisenbogen in Mantelgrau statt eckigem Rahmen, Klappe, Kochgeschirr
            mr = (0.52, 0.53, 0.50); Q = [(sd_ * 0.165, 0.22) for sd_ in (-1,)] + [(-0.165 + 0.0, 0.50)] + [(-0.165 + 0.075 * (1 - math.cos(u_)), 0.50 + 0.075 * math.sin(u_)) for u_ in (0.5, 1.0, math.pi / 2)]
            Q = Q + [(-y_, z_) for y_, z_ in reversed(Q)]
            for (y0_, z0_), (y1_, z1_) in zip(Q[:-1], Q[1:]): I.limb(g, W((-0.215, y0_, z0_)), W((-0.215, y1_, z1_)), 0.050, 0.050, mr, 6)
            for y_, z_ in Q: g.sphere(tuple(W((-0.215, y_, z_))), 0.050, mr, 0.0, 6, 4)
            k_ = Geo(); k_.sphere((0, 0, 0), 1.0, (0.36, 0.34, 0.27), 0.0, 7, 4); I.add(g, k_, T @ I.tr(-0.275, 0, 0.46) @ I.sc(0.045, 0.125, 0.085))                # Klappe
            I.limb(g, W((-0.315, 0.0, 0.33)), W((-0.315, 0.0, 0.45)), 0.062, 0.062, (0.24, 0.24, 0.25), 7)                                                  # Kochgeschirr, auf die Klappe geschnallt (ANNAHME zur Trageweise wie lechfeld.ausruestung)
        elif kopf != "brit":
            mr = (0.40, 0.41, 0.37); I.limb(g, W((-0.21, -0.17, 0.58)), W((-0.21, 0.17, 0.58)), 0.045, 0.045, mr, 6)
            for sd in (1, -1): I.limb(g, W((-0.21, sd * 0.185, 0.58)), W((-0.21, sd * 0.185, 0.24)), 0.045, 0.042, mr, 6)
    if gewehr:
        if gw is None and base in ("steh", "geh"): gw = (W((0.10, -0.26, 0.06)), W((-0.12, -0.24, 1.06)))
        if gw is not None: I.limb(g, gw[0], gw[1], 0.024, 0.014, holz, 5)
    if pose in ("fall1", "fall2"): glob = I.tr(0, 0, 0.28 if pose == "fall1" else 0.50) @ I.ry(0.62 if pose == "fall1" else 1.18)
    if drei.LOOK and pose in ("fall1", "fall2"): glob = glob @ I.rx(0.42 if pose == "fall1" else 0.8)
    if glob is not None or ang:
        o = Geo(); I.add(o, g, I.rz(ang) @ (np.eye(4) if glob is None else glob)); return o
    return g
def muendung(pose, k=1.0):
    """Ort der Gewehrmuendung der Mengenfigur (lokal, Blick +x) fuer Muendungsblitze."""
    if pose == "hoch": el = 1.15 * k - 0.22 * (1 - k); return (0.06 + math.cos(el) * 1.2, -0.19, 1.40 + math.sin(el) * 1.2)
    if pose == "knie": return (1.30, -0.19, 1.00)
    if pose == "lieg": return (1.75, -0.07, 0.12)
    return (1.28, -0.19, 1.42)

# ------------------------------------------------------------------------------------------------ Bauten
def kirche():
    g = Geo(); st = np.array((0.62, 0.50, 0.40)); da = (0.26, 0.27, 0.31)                                                 # Backstein, Schiefer; Turm im Westen (-x), Chor im Osten
    g.box((-12, -5.5, -2.0), (12, 5.5, 8.5), st); B.dach(g, 5.5, 12.0, 8.5, 14.0, np.array(da), ue=0.3) if False else None
    g.quads([[(-12.3, -5.9, 8.5), (12.3, -5.9, 8.5), (12.3, 0, 14.0), (-12.3, 0, 14.0)], [(-12.3, 0, 14.0), (12.3, 0, 14.0), (12.3, 5.9, 8.5), (-12.3, 5.9, 8.5)]], da); g.tris([[(12, -5.5, 8.5), (12, 5.5, 8.5), (12, 0, 14.0)], [(-12, 5.5, 8.5), (-12, -5.5, 8.5), (-12, 0, 14.0)]], st)
    g.revolve([(4.6, -2.0), (4.6, 7.5), (0.1, 11.0)], 8, st * 0.97, 0.0, (12.0, 0, 0)); g.box((-18.5, -3.6, -2.0), (-11.5, 3.6, 21.0), st * 0.95); g.revolve([(5.2, 21.0), (3.0, 25.0), (0.9, 35.0), (0.05, 40.0)], 4, da, 0.0, (-15.0, 0, 0))
    for y in (-5.56, 5.56):
        for x in (-8, -3.5, 1, 5.5, 10): g.box((x - 0.7, y - 0.03, 2.6), (x + 0.7, y + 0.03, 6.6), (0.10, 0.11, 0.15))
    for sd in (-1, 1): g.box((-16.0, sd * 3.63 - 0.03, 15.0), (-14.0, sd * 3.63 + 0.03, 18.5), (0.10, 0.10, 0.12))
    g.box((-18.56, -1.0, 15.0), (-18.5, 1.0, 18.5), (0.10, 0.10, 0.12)); g.box((-18.58, -1.1, 0.0), (-18.5, 1.1, 3.2), (0.25, 0.18, 0.12)); return g
def schloss():
    g = Geo(); pu = np.array((0.86, 0.83, 0.74)); da = np.array((0.27, 0.28, 0.33))
    g.box((-17, -7, -2.0), (17, 7, 10.0), pu); g.box((-17.1, -7.1, -2.0), (17.1, 7.1, 0.9), pu * 0.72)
    g.quads([[(-17.5, -7.5, 10.0), (17.5, -7.5, 10.0), (13.0, -2.5, 14.5), (-13.0, -2.5, 14.5)], [(17.5, 7.5, 10.0), (-17.5, 7.5, 10.0), (-13.0, 2.5, 14.5), (13.0, 2.5, 14.5)], [(17.5, -7.5, 10.0), (17.5, 7.5, 10.0), (13.0, 2.5, 14.5), (13.0, -2.5, 14.5)],
             [(-17.5, 7.5, 10.0), (-17.5, -7.5, 10.0), (-13.0, -2.5, 14.5), (-13.0, 2.5, 14.5)], [(-13.0, -2.5, 14.5), (13.0, -2.5, 14.5), (13.0, 2.5, 14.5), (-13.0, 2.5, 14.5)]], da)
    for sx in (-1, 1):
        g.box((sx * 17 - 4, -10.5, -2.0), (sx * 17 + 4, -6.0, 9.0), pu * 0.97); g.revolve([(3.4, -2.0), (3.4, 11.0)], 10, pu * 0.95, 0.0, (sx * 19.0, 8.0, 0)); g.revolve([(3.9, 11.0), (2.0, 14.5), (0.05, 19.0)], 10, da, 0.0, (sx * 19.0, 8.0, 0))
        g.quads([[(sx * 17 - 4.3, -10.8, 9.0), (sx * 17 + 4.3, -10.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)], [(sx * 17 + 4.3, -5.8, 9.0), (sx * 17 - 4.3, -5.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)],
                 [(sx * 17 - 4.3, -5.8, 9.0), (sx * 17 - 4.3, -10.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)], [(sx * 17 + 4.3, -10.8, 9.0), (sx * 17 + 4.3, -5.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)]], da)
    for y, n in ((-7.06, -1), (7.06, 1)):
        for x in np.arange(-14.0, 14.1, 3.5):
            for z in (2.0, 6.0): g.box((x - 0.6, y - 0.03, z), (x + 0.6, y + 0.03, z + 2.2), (0.12, 0.13, 0.17)); g.box((x - 0.72, y - 0.02, z - 0.12), (x + 0.72, y + 0.02, z), pu * 0.8)
    g.box((-2.2, -8.6, -2.0), (2.2, -7.0, 0.6), pu * 0.8); g.box((-1.0, -7.12, 0.6), (1.0, -7.0, 3.4), (0.24, 0.17, 0.11))
    for x in (-10.0, 10.0): g.box((x - 0.5, -0.5, 14.0), (x + 0.5, 0.5, 16.5), (0.50, 0.30, 0.24))
    return g
def muehle():
    """Bockwindmuehle (in Flandern ueblich): Bock aus Kreuzschwellen und Streben, hoelzerner Kasten, Satteldach, Sterz und Treppe; Fluegel getrennt (drehen sich).
    Lokal: Fluegel an der Westseite (-x), Luken nach Osten (+x) – die Angriffsseite. -> (Kasten, Fluegel, Luken, Nabe)."""
    g = Geo(); ho = np.array((0.36, 0.28, 0.19)); dk = np.array((0.22, 0.17, 0.12))
    for a in (0.0, math.pi / 2): c, s = math.cos(a), math.sin(a); g.box((-3.4 * c - 0.2 * s - 0.2 * c, -3.4 * s - 0.2 * c - 0.2 * s, 0.0), (3.4 * c + 0.2 * s + 0.2 * c, 3.4 * s + 0.2 * c + 0.2 * s, 0.45), dk)
    for k in range(4): a = k * math.pi / 2; I.limb(g, (3.0 * math.cos(a), 3.0 * math.sin(a), 0.4), (0.3 * math.cos(a), 0.3 * math.sin(a), 3.6), 0.17, 0.15, dk, 5)
    I.limb(g, (0, 0, 0.0), (0, 0, 4.4), 0.38, 0.34, dk, 8); g.box((-2.6, -2.2, 3.4), (2.6, 2.2, 10.2), ho)
    for z in np.arange(3.9, 10.0, 0.9): g.box((-2.63, -2.23, z), (2.63, 2.23, z + 0.08), ho * 0.78)                              # Bretterfugen
    g.quads([[(-2.9, -2.5, 10.2), (2.9, -2.5, 10.2), (2.9, 0, 12.6), (-2.9, 0, 12.6)], [(-2.9, 0, 12.6), (2.9, 0, 12.6), (2.9, 2.5, 10.2), (-2.9, 2.5, 10.2)]], dk * 0.9); g.tris([[(2.6, -2.2, 10.2), (2.6, 2.2, 10.2), (2.6, 0, 12.4)], [(-2.6, 2.2, 10.2), (-2.6, -2.2, 10.2), (-2.6, 0, 12.4)]], ho)
    luken = [(2.66, -0.9, 8.3), (2.66, 0.9, 5.4)]
    for (x, y, z) in luken: g.box((x - 0.04, y - 0.55, z - 0.42), (x + 0.02, y + 0.55, z + 0.42), (0.05, 0.05, 0.06)); g.box((x - 0.02, y - 0.62, z - 0.52), (x + 0.05, y + 0.62, z - 0.42), dk)
    I.limb(g, (2.6, 0, 4.2), (9.5, 0, 0.5), 0.13, 0.11, dk, 5); g.box((2.6, -0.6, 3.2), (3.6, 0.6, 3.4), dk)                       # Sterz, Podest
    for k in range(7): g.box((3.6 + k * 0.55, -0.55, 2.95 - k * 0.45), (4.1 + k * 0.55, 0.55, 3.05 - k * 0.45), ho * 0.9)         # Treppe
    nabe = (-3.3, 0.0, 8.9); I.limb(g, (-2.6, 0, 8.9), nabe, 0.26, 0.22, dk, 8)
    f = Geo()
    for k in range(4):
        a = k * math.pi / 2; c, s = math.cos(a), math.sin(a); arm = Geo(); arm.box((-0.10, -0.13, 0.0), (0.10, 0.13, 9.6), dk)
        for z in np.arange(1.6, 9.5, 1.3): arm.box((-0.06, 0.0, z), (0.06, 1.9, z + 0.12), ho * 0.9)
        arm.box((-0.05, 1.82, 1.5), (0.05, 1.94, 9.5), ho * 0.9); arm.box((-0.02, 0.12, 1.6), (0.02, 1.84, 9.4), (0.70, 0.66, 0.54)); I.add(f, arm, I.rx(a))
    return g, f, luken, nabe
def gestell(r):
    """Trockengestell fuer Tabak: Pfosten, zwei Stangen, daran dichte Reihen brauner Blattbuendel."""
    g = Geo(); ho = (0.38, 0.30, 0.20)
    for x in (-3.0, 0.0, 3.0): I.limb(g, (x, 0, 0), (x, 0, 2.5), 0.07, 0.06, ho, 5); I.limb(g, (x, -0.9, 0), (x, 0, 1.9), 0.05, 0.05, ho, 4); I.limb(g, (x, 0.9, 0), (x, 0, 1.9), 0.05, 0.05, ho, 4)
    for z in (2.4, 1.5): I.limb(g, (-3.3, 0, z), (3.3, 0, z), 0.045, 0.045, ho, 5)
    for z in (2.35, 1.45):
        for x in np.arange(-3.0, 3.0, 0.5): g.box((x + 0.03, -0.09, z - 0.72 + r.uniform(-0.06, 0.06)), (x + 0.47, 0.09, z), np.array((0.50, 0.36, 0.15)) * r.uniform(0.8, 1.15))
    return g
def feldkueche():
    """Fahrbare Feldkueche („Gulaschkanone“): Protze mit Kutschbock vorn, dahinter der Kesselwagen mit hohem Rauchrohr. Deichsel nach +x. Sitzflaeche z = 1,50; Fussbrett z = 0,86."""
    g = Geo(); gr = np.array((0.33, 0.36, 0.31)); ei = (0.15, 0.15, 0.16)
    g.box((0.55, -0.62, 0.86), (1.50, 0.62, 1.50), gr); g.box((0.55, -0.62, 1.50), (0.62, 0.62, 1.85), gr * 0.9); g.box((1.50, -0.5, 0.80), (1.95, 0.5, 0.86), gr * 0.8)
    for sd in (-1, 1): LF.rad(g, 1.02, sd * 0.86, 0.62); LF.rad(g, -1.25, sd * 0.90, 0.66)
    I.limb(g, (1.02, -0.86, 0.62), (1.02, 0.86, 0.62), 0.04, 0.04, ei, 5); I.limb(g, (-1.25, -0.9, 0.66), (-1.25, 0.9, 0.66), 0.04, 0.04, ei, 5); I.limb(g, (1.5, 0, 0.72), (4.4, 0, 0.95), 0.04, 0.035, HOLZ, 5)
    g.box((-2.3, -0.70, 0.70), (0.45, 0.70, 0.82), gr * 0.85); I.limb(g, (0.45, 0, 0.76), (0.60, 0, 0.90), 0.05, 0.05, ei, 5)
    g.revolve([(0.60, 0.82), (0.62, 1.55), (0.56, 1.66), (0.10, 1.74), (0.0, 1.74)], 14, gr, 0.0, (-0.95, 0, 0)); g.revolve([(0.10, 1.74), (0.07, 1.84), (0.0, 1.85)], 8, ei, 0.0, (-0.95, 0, 0))
    g.box((-2.25, -0.55, 0.82), (-1.62, 0.55, 1.42), gr * 0.9); g.box((-2.27, -0.25, 0.90), (-2.25, 0.25, 1.20), (0.9, 0.45, 0.15), 1.2); I.limb(g, (-1.9, 0, 1.42), (-1.9, 0, 3.1), 0.11, 0.10, ei, 8); g.revolve([(0.15, 3.1), (0.02, 3.3)], 8, ei, 0.0, (-1.9, 0, 0))
    I.limb(g, (1.5, -0.6, 1.5), (1.72, -0.72, 2.05), 0.025, 0.025, ei, 4)                                                    # Laternenarm; Laterne bei (1.72, -0.72, 1.92)
    return g
def hof_einfach(r):
    """Flandrischer Hof fuer die Ferne: Wohnhaus und Scheune im Winkel, rote Pfannendaecher."""
    g = Geo(); pu = np.array(((0.86, 0.82, 0.72), (0.70, 0.44, 0.34), (0.80, 0.76, 0.66))[int(r.integers(3))]) * r.uniform(0.92, 1.04); da = np.array(((0.50, 0.26, 0.19), (0.44, 0.25, 0.20), (0.36, 0.30, 0.24))[int(r.integers(3))]); O = {"kamin": []}
    for (x0, y0, x1, y1, hh, c) in ((-5.0, -11.0, 5.0, 2.0, 4.2, pu), (-5.0, 5.0, 14.0, 13.0, 4.8, pu * 0.8)):
        g.box((x0, y0, -3.0), (x1, y1, hh), c); lx = (x1 - x0) > (y1 - y0); f = hh + 0.55 * min(x1 - x0, y1 - y0)
        if lx: ym = (y0 + y1) / 2; g.quads([[(x0 - 0.4, y0 - 0.4, hh), (x1 + 0.4, y0 - 0.4, hh), (x1 + 0.4, ym, f), (x0 - 0.4, ym, f)], [(x0 - 0.4, ym, f), (x1 + 0.4, ym, f), (x1 + 0.4, y1 + 0.4, hh), (x0 - 0.4, y1 + 0.4, hh)]], da); g.tris([[(x1, y0, hh), (x1, y1, hh), (x1, ym, f)], [(x0, y1, hh), (x0, y0, hh), (x0, ym, f)]], c)
        else: xm = (x0 + x1) / 2; g.quads([[(x0 - 0.4, y1 + 0.4, hh), (x0 - 0.4, y0 - 0.4, hh), (xm, y0 - 0.4, f), (xm, y1 + 0.4, f)], [(xm, y1 + 0.4, f), (xm, y0 - 0.4, f), (x1 + 0.4, y0 - 0.4, hh), (x1 + 0.4, y1 + 0.4, hh)]], da); g.tris([[(x0, y0, hh), (x1, y0, hh), (xm, y0, f)], [(x1, y1, hh), (x0, y1, hh), (xm, y1, f)]], c)
    g.box((-0.5, -8.0, 6.0), (0.5, -7.0, 8.2), (0.50, 0.30, 0.24)); O["kamin"].append((0.0, -7.5, 8.2))
    for y in (-8.0, -4.0, 0.0):
        for sx in (-5.03, 5.03): g.box((sx - 0.02, y - 0.5, 1.2), (sx + 0.02, y + 0.5, 2.6), (0.12, 0.13, 0.16))
    return g, O, None
def trage(ph, last=True):
    """Zwei Sanitaeter mit Trage (Blick +x), Gangphase ph; die Holme liegen in ihren Haenden."""
    g = Geo()
    for x in (1.15, -1.15): I.put(g, kerl("trage", ph + (0.5 if x < 0 else 0.0), gewehr=False, gepaeck=False, binde=True), x, 0.0, 0.0)
    for sd in (-1, 1): I.limb(g, (1.30, sd * 0.27, 0.74), (-1.30, sd * 0.27, 0.74), 0.022, 0.022, HOLZ, 5)
    g.box((-0.95, -0.27, 0.735), (0.95, 0.27, 0.755), (0.62, 0.60, 0.50))
    if last: o = Geo(); I.add(o, kerl("ruh", gewehr=False, gepaeck=False), I.tr(0.0, 0.0, 0.75) @ I.sc(1.0, 0.92, 1.0)); I.add(g, o)
    return g

# ------------------------------------------------------------------------------------------------ das Modell
KERN = (-768.0, -480.0, 1248.0, 480.0)                                 # fein gerasterter Boden (4 m); aussen 32 m
FREI = [(LAGER[0] - 12, LAGER[1] - 10, LAGER[2] + 12, LAGER[3] + 12), (-262.0, -118.0, 500.0, 118.0), (TABAK[0] - 6, TABAK[1] - 6, TABAK[2] + 8, TABAK[3] + 6), (MUEHLE[0] - 16, MUEHLE[1] - 14, MUEHLE[0] + 16, MUEHLE[1] + 14)]
FALL = (0.36, 0.78) if drei.LOOK else (0.2, 0.42)
NFALL, DFALL = tote.NF + 1, 1.1                                                                     # Runde 12: Sturz aus tote.py in 7 Zwischenbildern ueber 1,1 s
def tote_geo(pose, kopf, ang):
    """Netz fuer netz(): "T<v>" = Gefallener in Haltung v, "F<v>_<j>" = Sturz, Zwischenbild j von NFALL-1; gedreht um ang (Blick wie kerl)."""
    v = int(pose[1]); col = KH if kopf == "brit" else None
    g = tote.tot(v, kopf, col, seed=v + 1) if pose[0] == "T" else tote.fall(int(pose.split("_")[1]) / (NFALL - 2), v, kopf, col)
    o = Geo(); I.add(o, g, I.rz(ang)); return o                                        # Dauer der zwei Sturz-Zwischenbilder (Runde 9: laenger, damit man das Fallen sieht)
T_AUF = 427.7; T_HINTEN = 440.3; T_HALT = 446.3; T_FEUER = 453.4; T_ENDE = 456.0      # sie stehen auf · die Eigenen kommen · sie halten · Schuesse in den Ruecken · Abend (Zeiten der neuen Sprecherfassung)
class Daten: pass

class Gheluvelt:
    NP = 16; NS = 12; CAP = 1300
    def __init__(self, R, seed=29):
        self.R = R; self.r = np.random.default_rng(seed); self._m = {}; self._fest = {}; self.tmp = {}; self.batch = {}; self.blitze = []; self.schein = []; self.orte = []; self.fogd = 0.0004; self._fd = 0.0004
        self._welt(); self._baeume(); self._leute(); self._bewegtes(); self._orte(); self.art = "tag"; self._aus = []; self._r16()

    # -------------------------------------------------------------------------------------------- Aufbau
    def frei(self, x, y, rad=0.0, strasse=7.0):
        if any(x0 - rad < x < x1 + rad and y0 - rad < y < y1 + rad for (x0, y0, x1, y1) in FREI): return False
        if abs(y - sy(x)) < strasse + rad or abs(x - float(np.interp(y, QUER[:, 1], QUER[:, 0]))) < strasse - 1 + rad: return False
        if abs(x - float(np.interp(y, BACH[:, 1], BACH[:, 0]))) < 2.5 + rad * 0.3: return False
        if rad > 3.0 and np.hypot(WEGP[:, 0] - x, WEGP[:, 1] - y).min() < 7.0 + rad * 0.5: return False
        return all((x - a) ** 2 + (y - b) ** 2 > (rad + c) ** 2 for a, b, c in self.orte)
    def _hof(self, g, x, y, ang, einfach=False):
        r = self.r; hf, O, _ = B.bauernhof(r, licht=False) if not einfach else hof_einfach(r); z = hz(x, y); M = I.tr(x, y, z) @ I.rz(ang); I.add(g, hf, M); d = hf.data(); lo, hi = d[:, :2].min(0), d[:, :2].max(0)
        so = Geo(); so.box((lo[0] - 0.4, lo[1] - 0.4, -3.0), (hi[0] + 0.4, hi[1] + 0.4, 0.04), (0.38, 0.34, 0.27)); I.add(g, so, M); self.orte.append((x, y, 21.0))
        for q in O.get("kamin", []): self.kamine.append(tuple((M @ np.array((*q[:3], 1.0)))[:3]))
        for k in range(int(r.integers(4, 8))):
            a = r.uniform(0, 6.28); d_ = r.uniform(17, 27); self.obst.append((x + d_ * math.cos(a), y + d_ * math.sin(a)))
        if r.random() < 0.7: a = r.uniform(0, 6.28); hx, hy = x + 24 * math.cos(a), y + 24 * math.sin(a); g.revolve([(0.0, 0.0), (2.6, 0.0), (2.9, 1.6), (1.6, 3.6), (0.0, 4.4)], 10, np.array((0.62, 0.52, 0.26)) * r.uniform(0.85, 1.05), 0.0, (hx, hy, hz(hx, hy) - 0.1)); self.orte.append((hx, hy, 4.0))
    def _hecke(self, g, P, hoch=1.0):
        r = self.r; L = float(np.hypot(*np.diff(np.asarray(P, float), axis=0).T).sum()); P = np.asarray(P, float)
        for s in np.arange(0.0, L, 2.5):
            x, y, _ = auf_linie(P, s)
            if not self.frei(x, y, 0.0, 5.0): continue
            c = np.array(((0.25, 0.30, 0.15), (0.34, 0.31, 0.15), (0.22, 0.27, 0.14), (0.40, 0.30, 0.14))[int(r.integers(4))]) * r.uniform(0.85, 1.12); b = Geo(); b.sphere((0, 0, 0), 1.0, c, 0.0, 6, 4)
            I.add(g, b, I.tr(x + r.uniform(-0.3, 0.3), y + r.uniform(-0.3, 0.3), hz(x, y) + 0.55 * hoch) @ I.sc(r.uniform(1.5, 1.9), r.uniform(1.4, 1.8), r.uniform(1.0, 1.5) * hoch)); self.sch_b.append((x, y, 1.2))
    def _dorf(self, g, cx, cy, wk, L, kirche_=True, n_seite=1):
        """Strassendorf (Sinnbild) um (cx, cy)."""
        r = self.r; e = np.array((math.cos(wk), math.sin(wk))); nn = np.array((-e[1], e[0])); self.orte.append((cx, cy, L * 0.9))
        for s in np.arange(-L + 8, L - 8, 13.0):
            for sd in (-1, 1):
                if r.random() < 0.22: continue
                w_, d_, hh = r.uniform(7.5, 10.0), r.uniform(10, 15), r.uniform(4.6, 6.4); p = np.array((cx, cy)) + e * (s + r.uniform(-2, 2)) + nn * sd * (2.6 + d_ / 2 + r.uniform(1.5, 4.0))
                hs, kk = SW.stadthaus(r, w_, d_, hh, np.array(((0.74, 0.44, 0.34), (0.66, 0.38, 0.30), (0.84, 0.80, 0.70), (0.70, 0.42, 0.34), (0.80, 0.74, 0.62))[int(r.integers(5))]) * r.uniform(0.9, 1.05), ((0.52, 0.28, 0.20), (0.34, 0.33, 0.36), (0.46, 0.25, 0.19))[int(r.integers(3))])
                M_ = I.tr(p[0], p[1], hz(p[0], p[1])) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)); I.add(g, hs, M_); self.kamine += [tuple((M_ @ np.array((*q, 1.0)))[:3]) for q in kk]
        if kirche_: k = np.array((cx, cy)) + nn * 26.0; I.add(g, kirche(), I.tr(k[0], k[1], hz(k[0], k[1])) @ I.rz(wk) @ I.sc(0.8, 0.8, 0.8))
        for i in range(22): a_ = r.uniform(0, 6.28); d_ = r.uniform(20, L * 0.9); self.laub.append((cx + math.cos(a_) * d_, cy + math.sin(a_) * d_, r.uniform(0.8, 1.2)))

    def _welt(self):
        R, r = self.R, self.r; g = Geo(); self.kamine = []; self.obst = []; self.laub = []; self.pappel = []; self.weide = []; self.sch_b = []
        X = np.arange(KERN[0], KERN[2] + 1, 4.0); Y = np.arange(KERN[1], KERN[3] + 1, 4.0); Q, C = gitter(g, X, Y, rand=8); qt(g, Q, C)
        X = np.arange(-3840.0, 3841.0, 32.0); Q, C = gitter(g, X, X); m = Q[:, :, 0].mean(1); n = Q[:, :, 1].mean(1); ok = ~((m > KERN[0]) & (m < KERN[2]) & (n > KERN[1]) & (n < KERN[3])); qt(g, Q[ok], C[ok])
        pfl = (0.44, 0.42, 0.38); band3(g, STRASSE[(STRASSE[:, 0] > -3300) & (STRASSE[:, 0] < 3300)], 7.0, pfl, 0.10, r); band3(g, QUER[np.abs(QUER[:, 1]) < 3000], 5.0, (0.45, 0.41, 0.34), 0.11, r)
        # Geluveld: Haeuser an der Strasse Menin–Ypern und an der Querstrasse, Kirche, Schloss mit Park, Muehle
        self.orte += [(KIRCHE[0], KIRCHE[1], 26.0), (SCHLOSS[0], SCHLOSS[1], 34.0), (-330.0, 22.0, 9.0)]; self.dorf = p3(-330.0, 22.0, 9.0)
        def zeile(P, s0, s1, tiefe=1.0):
            Lp = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
            for sd in (-1, 1):
                s = s0
                while s < s1:
                    w_ = r.uniform(7.0, 10.5); d_ = r.uniform(9.5, 14.0); hh = r.uniform(4.4, 7.2); x, y, wk = auf_linie(P, s + w_ / 2); nx, ny = -math.sin(wk), math.cos(wk); ab = 3.5 + 2.5 + d_ / 2 + r.uniform(0.3, 2.0)
                    px, py = x + nx * sd * ab, y + ny * sd * ab; s += w_ + r.uniform(0.4, 4.5)
                    if r.random() < 0.10 or any((px - a) ** 2 + (py - b) ** 2 < (c + 5.0) ** 2 for a, b, c in self.orte) or px > -262: continue
                    hs, kk = SW.stadthaus(r, w_, d_, hh, np.array(((0.70, 0.42, 0.33), (0.64, 0.37, 0.30), (0.86, 0.82, 0.72), (0.74, 0.46, 0.36), (0.80, 0.74, 0.62), (0.60, 0.36, 0.30))[int(r.integers(6))]) * r.uniform(0.9, 1.05), ((0.52, 0.28, 0.20), (0.34, 0.33, 0.36), (0.46, 0.25, 0.19))[int(r.integers(3))])
                    M_ = I.tr(px, py, hz(px, py)) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)); I.add(g, hs, M_); self.kamine += [tuple((M_ @ np.array((*q, 1.0)))[:3]) for q in kk]; self.orte.append((px, py, 6.5))
                    if r.random() < 0.5: self.obst.append((px + nx * sd * (d_ / 2 + r.uniform(5, 12)), py + ny * sd * (d_ / 2 + r.uniform(5, 12))))
        sL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(STRASSE, axis=0).T))]); s_a = float(np.interp(-560.0, STRASSE[:, 0], sL)); s_b = float(np.interp(-262.0, STRASSE[:, 0], sL)); zeile(STRASSE, s_a, s_b)
        qL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(QUER, axis=0).T))]); zeile(QUER, float(np.interp(-170.0, QUER[:, 1], qL)), float(np.interp(-14.0, QUER[:, 1], qL))); zeile(QUER, float(np.interp(60.0, QUER[:, 1], qL)), float(np.interp(200.0, QUER[:, 1], qL)))
        I.add(g, kirche(), I.tr(KIRCHE[0], KIRCHE[1], hz(*KIRCHE)) @ I.rz(0.12)); self.turm = (KIRCHE[0] - 15.0, KIRCHE[1] - 1.8, hz(*KIRCHE) + 40.0)
        I.add(g, schloss(), I.tr(SCHLOSS[0], SCHLOSS[1], hz(*SCHLOSS)) @ I.rz(0.5))
        tx, ty = SCHLOSS[0] + 46.0, SCHLOSS[1] - 34.0; tz = hz(tx, ty) + 0.14; a = np.linspace(0, 2 * math.pi, 25); g.tris([[(tx, ty, tz), (tx + 19 * math.cos(a[i]), ty + 11 * math.sin(a[i]), tz), (tx + 19 * math.cos(a[i + 1]), ty + 11 * math.sin(a[i + 1]), tz)] for i in range(24)], (0.25, 0.31, 0.36)); self.orte.append((tx, ty, 18.0))
        for i in range(70):                                                                                               # Parkbaeume um das Schloss
            a_ = r.uniform(0, 6.28); d_ = r.uniform(36, 105); x, y = SCHLOSS[0] + d_ * math.cos(a_), SCHLOSS[1] + 20 + d_ * math.sin(a_) * 0.85
            if self.frei(x, y, 2.0): self.laub.append((x, y, r.uniform(1.0, 1.5)))
        kast, flg, luk, nabe = muehle(); mz = hz(*MUEHLE); a = np.linspace(0, 2 * math.pi, 21); g.tris([[(MUEHLE[0], MUEHLE[1], mz + 0.9), (MUEHLE[0] + 7 * math.cos(a[i]), MUEHLE[1] + 7 * math.sin(a[i]), mz - 0.4), (MUEHLE[0] + 7 * math.cos(a[i + 1]), MUEHLE[1] + 7 * math.sin(a[i + 1]), mz - 0.4)] for i in range(20)], (0.36, 0.36, 0.22))
        Mm = I.tr(MUEHLE[0], MUEHLE[1], mz + 0.85); I.add(g, kast, Mm); self.m_fluegel = R.mesh(flg); self.nabe = tuple((Mm @ np.array((*nabe, 1.0)))[:3]); self.luken = [tuple((Mm @ np.array((*q, 1.0)))[:3]) for q in luk]; self.muehle = (MUEHLE[0], MUEHLE[1], mz + 7.5)
        # Tabakfeld: stehengebliebene Reihen, Trockengestelle, offener Trockenschuppen
        x0, y0, x1, y1 = TABAK
        for x in np.arange(x0 + 3, x1 - 2, 3.2):
            if int((x - x0) / 3.2) % 5 in (1, 2) or x > x1 - 5.5 or abs(x - (x1 - 26.0)) < 2.4: continue
            for y in np.arange(y0 + 2, y1 - 4, 5.0):
                if abs(x - (x0 + 30)) < 9 and abs(y - (y0 + 46)) < 26: continue
                z = hz(x, y + 2.3); g.box((x - 0.32, y, z - 0.6), (x + 0.32, y + 4.6, z + r.uniform(0.38, 0.62)), np.array((0.30, 0.33, 0.16)) * r.uniform(0.85, 1.15))
        self.gestelle = [(x0 + 30.0, y0 + 26.0 + k * 9.0) for k in range(5)] + [(x0 + 58.0, y0 + 20.0), (x0 + 58.0, y0 + 74.0)]
        for (x, y) in self.gestelle: I.add(g, gestell(r), I.tr(x, y, hz(x, y) - 0.05))
        sx_, sy_ = x0 + 9.0, y1 + 9.0; sz = hz(sx_, sy_); g.box((sx_ - 7, sy_ - 3.5, sz - 1.5), (sx_ + 7, sy_ + 3.5, sz + 0.1), (0.36, 0.32, 0.25))
        for a_ in (-6.6, 0, 6.6):
            for b_ in (-3.1, 3.1): I.limb(g, (sx_ + a_, sy_ + b_, sz), (sx_ + a_, sy_ + b_, sz + 3.2), 0.14, 0.12, HOLZ, 5)
        g.quads([[(sx_ - 7.5, sy_ - 4, sz + 3.2), (sx_ + 7.5, sy_ - 4, sz + 3.2), (sx_ + 7.5, sy_, sz + 5.4), (sx_ - 7.5, sy_, sz + 5.4)], [(sx_ - 7.5, sy_, sz + 5.4), (sx_ + 7.5, sy_, sz + 5.4), (sx_ + 7.5, sy_ + 4, sz + 3.2), (sx_ - 7.5, sy_ + 4, sz + 3.2)]], (0.44, 0.26, 0.20)); g.box((sx_ - 6.4, sy_ - 0.2, sz + 1.6), (sx_ + 6.4, sy_ + 0.2, sz + 3.1), (0.48, 0.35, 0.15))
        self.briten = np.array([(x1 - 2.0 + 1.2 * math.sin(k * 1.3), y0 + 4.0 + k * 2.15) for k in range(-13, 40) if abs(y0 + 4.0 + k * 2.15 - (y0 - 5.0)) > 1.7] + [(x1 - 26.0 + 1.0 * math.sin(k * 2.1), y0 + 8.0 + k * 3.3) for k in range(24)])
        # Gehoefte: in der Mulde beiderseits der Angriffsbahn, um den Rastplatz, im Umland
        for (x, y, a_) in ((42.0, 150.0, 0.3), (158.0, 166.0, 1.9), (112.0, -158.0, 2.6), (-18.0, -176.0, 0.9), (30.0, 290.0, 4.0), (196.0, -300.0, 5.2), (-80.0, 240.0, 2.2), (232.0, 345.0, 1.0), (-120.0, -300.0, 3.3),
                           (790.0, 150.0, 1.2), (1040.0, -18.0, 4.4), (858.0, -196.0, 0.2), (1000.0, 180.0, 2.9), (640.0, 110.0, 5.0), (700.0, -190.0, 3.7), (480.0, 190.0, 0.6), (520.0, -210.0, 2.0), (1130.0, -300.0, 1.4)):
            self._hof(g, x, y, a_)
        for (cx, cy, wk, L, ki) in ((1560.0, -160.0, -0.12, 80.0, True), (-1250.0, 760.0, 0.4, 90.0, True), (300.0, -1250.0, 1.2, 80.0, True), (700.0, 1150.0, 2.0, 90.0, True), (2300.0, 700.0, 0.8, 80.0, True), (-900.0, -1500.0, 0.2, 70.0, True),
                                (1500.0, 1700.0, 0.3, 70.0, False), (2200.0, -1300.0, 1.0, 80.0, True), (-2700.0, 1500.0, 0.5, 80.0, True)) + tuple((b[0], b[1], 0.3 + k, 95.0, True) for k, b in enumerate(BRAND)):
            self._dorf(g, cx, cy, wk, L, ki)
        for k in range(260):
            x, y = r.uniform(-3000, 3000), r.uniform(-3000, 3000)
            if self.frei(x, y, 34.0): self._hof(g, x, y, r.uniform(0, 6.28), einfach=not (KERN[0] - 150 < x < KERN[2] + 150 and KERN[1] - 250 < y < KERN[3] + 250) or k % 3 > 0)
        # Hecken: um Hoefe und an Feldgrenzen (die Angriffsbahn bleibt frei), Kopfweiden am Bach, Allee an der Strasse
        for (P, hh) in (([(215, -300), (212, -126)], 1.0), ([(212, 126), (220, 300)], 1.0), ([(-44, -260), (-40, -124)], 1.0), ([(-40, 124), (-48, 270)], 1.0), ([(-60, 126), (228, 122)], 1.1), ([(-56, -124), (232, -126)], 1.1), ([(130, 190), (128, 420)], 1.0),
                        ([(-170, -126), (-60, -124)], 1.0), ([(-160, 124), (-60, 126)], 1.0), ([(300, 126), (480, 130)], 1.0), ([(300, -128), (470, -122)], 1.0), ([(x0 - 6, y0 - 5), (x1 + 5, y0 - 5)], 0.9), ([(x0 - 5, y1 + 5), (x1 + 6, y1 + 5)], 0.9),
                        ([(LAGER[0] - 14, LAGER[1] - 12), (LAGER[0] - 16, LAGER[3] + 14), (LAGER[2] - 40, LAGER[3] + 16)], 1.0), ([(LAGER[2] + 14, LAGER[1] + 30), (LAGER[2] + 14, LAGER[3] + 14)], 1.0)):
            self._hecke(g, P, hh)
        for k in range(170):
            x, y = r.uniform(KERN[0] - 300, KERN[2] + 300), r.uniform(KERN[1] - 400, KERN[3] + 400); w = float(r.choice([0.33, 0.33 + math.pi / 2])) + r.uniform(-0.1, 0.1); L = r.uniform(40, 130)
            if r.random() < 0.35:
                for s in np.arange(0, L, 8.0):
                    px, py = x + math.cos(w) * s, y + math.sin(w) * s
                    if self.frei(px, py, 3.0): self.pappel.append((px, py, r.uniform(0.85, 1.15)))
            else: self._hecke(g, [(x, y), (x + math.cos(w) * L, y + math.sin(w) * L)], r.uniform(0.8, 1.2))
        bL = float(np.hypot(*np.diff(BACH, axis=0).T).sum())
        for s in np.arange(0, bL, 13.0):
            x, y, w = auf_linie(BACH, s + r.uniform(-3, 3)); sd = 1 if int(s / 13) % 2 else -1; x += -math.sin(w) * sd * 3.4; y += math.cos(w) * sd * 3.4
            if abs(y - sy(x)) > 9 and not (-118 < y < 118 and int(s / 13) % 3): self.weide.append((x, y, r.uniform(0.85, 1.15)))
        for s in np.arange(float(np.interp(-2600.0, STRASSE[:, 0], sL)), float(np.interp(2900.0, STRASSE[:, 0], sL)), 14.0):
            x, y, w = auf_linie(STRASSE, s)
            for sd in (-1, 1):
                px, py = x - math.sin(w) * sd * 7.2, y + math.cos(w) * sd * 7.2
                if -560 < px < -262 or r.random() < 0.12 or abs(px - float(np.interp(py, QUER[:, 1], QUER[:, 0]))) < 8 or (GRAB_X - 9 < px < GRAB_X + 2.3 * GRAB_N + 6 and sd > 0): continue
                self.pappel.append((px, py, r.uniform(0.9, 1.2)))
        # Graeber an der Strasse (Nordseite, rechts der nach Westen marschierenden Kolonne): Erdhuegel, Holzkreuz, darauf ein Helm
        self.graeber = []
        for k in range(GRAB_N):
            x = GRAB_X + k * 2.3 + 0.3 * math.sin(k * 3.1); y = sy(x) + 7.3 + 0.35 * math.sin(k * 2.0); z = hz(x, y); e = Geo(); e.sphere((0, 0, 0), 1.0, np.array((0.30, 0.24, 0.17)) * r.uniform(0.9, 1.1), 0.0, 10, 6); I.add(g, e, I.tr(x, y + 1.15, z) @ I.sc(0.62, 1.20, 0.34))
            g.box((x - 0.05, y - 0.045, z), (x + 0.05, y + 0.045, z + 1.22), (0.52, 0.43, 0.30)); g.box((x - 0.36, y - 0.04, z + 0.82), (x + 0.36, y + 0.04, z + 0.93), (0.52, 0.43, 0.30))
            kopfzeug(g, I.tr(x, y, z + 1.19) @ I.rz(-math.pi / 2 + r.uniform(-0.5, 0.5)) @ I.ry(r.uniform(-0.12, 0.12)), "pickel", seg=14); self.graeber.append((x, y, z))
        if drei.LOOK:                                                                                                      # Runde 12 (Nutzer 0:19–0:22: mehr historisches Detail): an der Strasse bei den Graebern
            ZG = (0.52, 0.30, 0.22); x0 = GRAB_X + 2.3 * GRAB_N + 7.0; y0 = sy(x0) + 8.5; z0 = hz(x0, y0)                  # flaemisches Wegkapellchen (Backstein, weisses Kreuz) – ANNAHME: typisch fuer die Gegend, Ort gesetzt
            I.rbox(g, (x0 - 0.75, y0 - 0.6, z0 - 0.1), (x0 + 0.75, y0 + 0.6, z0 + 1.9), ZG, 0.03)
            for sd in (-1, 1): I.limb(g, (x0, y0 + sd * 0.72, z0 + 1.85), (x0, y0, z0 + 2.55), 0.09, 0.09, (0.30, 0.20, 0.17), 4)
            I.limb(g, (x0, y0 - 0.75, z0 + 1.85), (x0, y0 + 0.75, z0 + 1.85), 0.06, 0.06, (0.30, 0.20, 0.17), 4)
            g.box((x0 - 0.62, y0 - 0.42, z0 + 0.45), (x0 - 0.70, y0 + 0.42, z0 + 1.45), (0.10, 0.09, 0.08))                   # Nische (dunkel, zur Strasse)
            g.box((x0 - 0.04, y0 - 0.03, z0 + 2.5), (x0 + 0.04, y0 + 0.03, z0 + 2.95), (0.86, 0.84, 0.80)); g.box((x0 - 0.04, y0 - 0.16, z0 + 2.74), (x0 + 0.04, y0 + 0.16, z0 + 2.81), (0.86, 0.84, 0.80))
            for k, (dx, dy, rr) in enumerate(((-9.0, 11.5, 1.4), (14.0, 14.0, 1.9), (27.0, -12.0, 1.2), (-22.0, 15.0, 1.7))):   # Granattrichter: Erdwall als Ring (kein Flaechenpaar am Boden)
                cx, cy = GRAB_X + dx, sy(GRAB_X + dx) + dy
                for j in range(10): a_ = j * 2 * math.pi / 10; b_ = a_ + 2 * math.pi / 10 + 0.15; I.limb(g, (cx + rr * math.cos(a_), cy + rr * math.sin(a_), hz(cx, cy) - 0.04), (cx + rr * math.cos(b_), cy + rr * math.sin(b_), hz(cx, cy) - 0.04), 0.17, 0.17, (0.34, 0.27, 0.19), 6)
            for k in range(5):                                                                                         # Telegrafenmasten an der Strasse, einer umgeknickt (ohne Draehte: zu fein)
                x = GRAB_X - 30.0 + 38.0 * k; y = sy(x) - 5.5; z = hz(x, y); top = (x, y, z + 6.0) if k != 2 else (x + 3.4, y - 1.2, z + 4.6)
                I.limb(g, (x, y, z - 0.2), top, 0.11, 0.09, (0.30, 0.24, 0.18), 6); tp = np.array(top); I.limb(g, tuple(tp + (0, -0.6, -0.4)), tuple(tp + (0, 0.6, -0.4)), 0.05, 0.05, (0.30, 0.24, 0.18), 4)
            x, y = GRAB_X + 21.0, sy(GRAB_X + 21.0) - 4.2; z = hz(x, y)                                                   # liegen gebliebener Karren im Graben: schiefer Kasten, ein Rad ab
            M = I.tr(x, y, z + 0.35) @ I.rz(0.35) @ I.rx(0.28); b = Geo(); b.box((-1.3, -0.6, 0.0), (1.3, 0.6, 0.45), (0.36, 0.27, 0.17)); I.add(g, b, M)
            w = Geo(); w.revolve([(0.0, -0.04), (0.55, -0.04), (0.55, 0.04), (0.0, 0.04)], 14, (0.26, 0.19, 0.12)); I.add(g, w, I.tr(x - 0.6, y - 1.5, z + 0.06)); I.add(g, w, I.tr(x + 0.7, y + 0.8, z + 0.55) @ I.rx(math.pi / 2 - 0.28))
            for k in range(3):                                                                                         # zurueckgelassene Tornister und ein Gewehr im Gras
                x, y = GRAB_X + 4.0 + 7.5 * k, sy(GRAB_X + 4.0 + 7.5 * k) + 3.6 + 0.6 * k; z = hz(x, y); I.rbox(g, (x - 0.18, y - 0.14, z), (x + 0.18, y + 0.14, z + 0.32), (0.40, 0.31, 0.20), 0.05)
            x, y = GRAB_X + 15.0, sy(GRAB_X + 15.0) + 4.4; z = hz(x, y); I.limb(g, (x, y, z + 0.05), (x + 1.2, y + 0.3, z + 0.05), 0.03, 0.02, (0.30, 0.20, 0.12), 5)
        # Kleinigkeiten: Wagen und Gewehrpyramiden am Rastplatz, Feldkreuz, Viehtraenke, Holzstoesse
        self.pyr = []
        for k in range(20):
            x, y = r.uniform(LAGER[0] + 8, LAGER[2] - 8), r.uniform(LAGER[1] + 8, LAGER[3] - 8); self.pyr.append((x, y)); z = hz(x, y)
            for j in range(4): a_ = j * math.pi / 2 + 0.4; I.limb(g, (x + 0.42 * math.cos(a_), y + 0.42 * math.sin(a_), z), (x + 0.03 * math.cos(a_), y + 0.03 * math.sin(a_), z + 1.2), 0.024, 0.014, (0.26, 0.17, 0.10), 5)
        self.wagen = []
        for k in range(5): x = LAGER[0] + 18 + k * 13.0; y = sy(x) + 10.5; LF.wagen(g, x, y, math.pi + 0.05 * math.sin(k), r, "plane" if k % 2 else "kisten", pferde=2 if k < 3 else 0); self._heben(g, x, y); self.wagen.append((x, y))
        x, y = 128.0, -27.0; z = hz(x, y); g.box((x - 0.09, y - 0.09, z), (x + 0.09, y + 0.09, z + 3.4), (0.30, 0.22, 0.14)); g.box((x - 0.7, y - 0.07, z + 2.55), (x + 0.7, y + 0.07, z + 2.72), (0.30, 0.22, 0.14)); g.box((x - 0.5, y - 0.4, z), (x + 0.5, y + 0.4, z + 0.5), (0.55, 0.53, 0.50))
        self.m_welt = R.mesh(g); print('Welt: %d Dreiecke' % (sum(len(a) for a in g.p) // 3))
        # Horizont: dunstige Baumkulisse
        k = Geo(); heimat.kamm(k, (0, 0), 3700.0, 0, 360, lambda az: 30.0 + 16.0 * math.sin(az * 0.21) + 9.0 * math.sin(az * 0.83 + 1.0) + 5.0 * math.sin(az * 2.9), (0.36, 0.40, 0.42), n=540, fuss=-40.0, col_oben=(0.52, 0.56, 0.60)); self.m_kul = R.mesh(k); self.m_decke = R.mesh(heimat.wolken(11, 80, 0.32, 1.5))
        # Nebelschicht: gewelltes Netz, wird mehrfach uebereinander gezeichnet
        n = Geo(); X = np.arange(-2700.0, 2701.0, 36.0); XX, YY = np.meshgrid(X, X); Z = 1.5 * (RS(XX, YY, 170.0, 71) - 0.5) + 1.0 * (RS(XX, YY, 60.0, 72) - 0.5); P = np.stack([XX, YY, Z], -1); C = (0.96 + 0.06 * RS(XX, YY, 240.0, 73))[..., None] * np.ones(3)
        qt(n, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3), np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)); self.m_nebel = R.mesh(n)
    def _heben(self, g, x, y, rad=6.0):
        """Das zuletzt mit z = 0 eingefuegte Teil (LF.wagen) auf Gelaendehoehe heben."""
        g.p[-1] = g.p[-1] + np.array((0, 0, hz(x, y) + 0.02), np.float32)

    def _baeume(self):
        R, r = self.R, self.r
        for k in range(2600):                                                                                             # Einzelbaeume, Baumgruppen (im Kernbereich dichter)
            x, y = (r.uniform(-3300, 3300), r.uniform(-3300, 3300)) if k < 1700 else (r.uniform(KERN[0] - 200, KERN[2] + 300), r.uniform(KERN[1] - 300, KERN[3] + 300))
            if self.frei(x, y, 4.0): self.laub.append((x, y, r.uniform(0.8, 1.35)))
        for (cx, cy, rx_, ry_, n) in ((-1250.0, 1250.0, 420.0, 300.0, 520), (900.0, 1800.0, 380.0, 260.0, 380), (-400.0, -1900.0, 450.0, 280.0, 420), (2300.0, -500.0, 300.0, 380.0, 380), (-2500.0, -1500.0, 400.0, 400.0, 380), (360.0, 620.0, 70.0, 50.0, 40), (-620.0, -330.0, 60.0, 50.0, 34)):   # Waelder
            for k in range(n):
                a_ = r.uniform(0, 6.28); d_ = math.sqrt(r.random()); x, y = cx + rx_ * d_ * math.cos(a_), cy + ry_ * d_ * math.sin(a_)
                if self.frei(x, y, 2.0): self.laub.append((x, y, r.uniform(1.0, 1.6)))
        for (x, y) in self.obst:
            if self.frei(x, y, 1.0): self.laub.append((x, y, r.uniform(0.5, 0.7)))
        def inst(L):
            A = np.array(L); return np.concatenate([A[:, :2], H(A[:, 0], A[:, 1])[:, None] - 0.15, A[:, 2:3], np.clip(1.0 + r.normal(0, 0.09, (len(A), 3)), 0.78, 1.22)], 1).astype(np.float32)
        def krone(c0, hh, rr, n, rs):
            g = Geo(); I.limb(g, (0, 0, 0), (rs.uniform(-0.2, 0.2), rs.uniform(-0.2, 0.2), hh), 0.26, 0.15, (0.27, 0.21, 0.15), 6)
            for k in range(n):
                a = rs.uniform(0, 6.283); d = rs.uniform(0.0, 0.75) * rr; z = hh + rs.uniform(-0.25, 0.9) * rr; s = rs.uniform(0.5, 0.72) * rr; b = Geo(); b.sphere((0, 0, 0), 1.0, np.array(c0) * (0.80 + 0.45 * (z - hh + 0.25 * rr) / (1.15 * rr)) * rs.uniform(0.92, 1.08), 0.0, 7, 5)
                I.add(g, b, I.tr(d * math.cos(a), d * math.sin(a), z) @ I.sc(s, s, s * 0.82))
            return g
        A = inst(self.laub); self.m_laub = []; farben = ((0.47, 0.37, 0.14), (0.34, 0.37, 0.16), (0.54, 0.31, 0.12), (0.27, 0.33, 0.15), (0.50, 0.42, 0.17))                 # Ende Oktober: gelb, braun, noch etwas Gruen
        for v in range(5): self.m_laub.append(R.mesh(krone(farben[v], 4.6, 3.1, 7, np.random.default_rng(40 + v)), instances=A[v::5]))
        pg = Geo(); I.limb(pg, (0, 0, 0), (0, 0, 4.0), 0.22, 0.16, (0.27, 0.21, 0.15), 6)
        for (z, sx_, sz_) in ((7.0, 1.5, 4.2), (11.5, 1.25, 4.4), (15.0, 0.8, 2.6)): b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.50, 0.44, 0.16)) * (0.8 + z * 0.02), 0.0, 7, 5); I.add(pg, b, I.tr(0, 0, z) @ I.sc(sx_, sx_, sz_))
        self.m_pappel = R.mesh(pg, instances=inst(self.pappel))
        wg = Geo(); I.limb(wg, (0, 0, 0), (0.1, 0, 2.3), 0.42, 0.34, (0.30, 0.25, 0.19), 7); wg.sphere((0.1, 0, 2.45), 0.55, (0.28, 0.23, 0.17), 0.0, 7, 4); rs = np.random.default_rng(3)
        for k in range(11): a = k * 0.571 * 2 + rs.uniform(-0.2, 0.2); e = rs.uniform(0.5, 1.1); I.limb(wg, (0.1, 0, 2.5), (0.1 + 1.9 * math.cos(a) * math.cos(e), 1.9 * math.sin(a) * math.cos(e), 2.5 + 2.6 * math.sin(e)), 0.05, 0.02, (0.52, 0.44, 0.20), 4)
        b = Geo(); b.sphere((0, 0, 0), 1.0, (0.46, 0.44, 0.20), 0.0, 7, 5); I.add(wg, b, I.tr(0.1, 0, 4.1) @ I.sc(1.9, 1.9, 1.25)); self.m_weide = R.mesh(wg, instances=inst(self.weide))
        sg = Geo()                                                                                                        # Schattenwerfer (nur fuer R.sonne): Kronen im Kernbereich, Hecken
        for (x, y, s) in self.laub + [(p[0], p[1], 1.6) for p in self.pappel]:
            if KERN[0] - 100 < x < KERN[2] + 200 and KERN[1] - 200 < y < KERN[3] + 200: z = hz(x, y); b = Geo(); b.sphere((0, 0, 0), 1.0, (0, 0, 0), 0.0, 6, 4); I.add(sg, b, I.tr(x, y, z + 6.0 * s) @ I.sc(3.0 * s, 3.0 * s, 3.4 * s)); sg.box((x - 0.2, y - 0.2, z), (x + 0.2, y + 0.2, z + 5 * s), (0, 0, 0))
        self.m_sch = R.mesh(sg)

    def _leute(self):
        r = np.random.default_rng(1028); D = self.lager = Daten(); Z = []                                                # Rastplatz: Gruppen um die spaeteren Feuerstellen
        while len(Z) < 60:
            x, y = r.uniform(LAGER[0] + 5, LAGER[2] - 5), r.uniform(LAGER[1] + 5, LAGER[3] - 5)
            if all(math.hypot(x - a, y - b) > 10.3 for a, b in Z) and all(math.hypot(x - a, y - b) > 3.5 for a, b in self.pyr): Z.append((x, y))
        self.feuer = np.array(Z); P = []; W = []
        for (cx, cy) in Z:
            n = int(r.integers(12, 17))
            for k in range(n):
                a = 2 * math.pi * k / n + r.uniform(-0.15, 0.15); d = r.uniform(1.9, 2.6) if k % 3 else r.uniform(3.2, 4.6); x, y = cx + d * math.cos(a), cy + d * math.sin(a)
                if all(math.hypot(x - a_, y - b_) > 0.9 for a_, b_ in self.pyr): P.append((x, y)); W.append(a + math.pi + r.uniform(-0.3, 0.3))
        D.P = np.array(P); n = len(P); D.z = H(D.P[:, 0], D.P[:, 1]); D.wk = (np.round(np.array(W) / (math.pi / 3)).astype(int)) % 6; u = r.random(n); D.tag = np.where(u < 0.42, 0, np.where(u < 0.86, 1, 2)); u2 = r.random(n)          # 0 sitzt, 1 steht, 2 liegt
        D.abend = np.where(D.tag == 0, 0, np.where(u2 < 0.25, 0, 2)); D.gr = r.uniform(0.94, 1.06, n); D.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14) * r.uniform(0.9, 1.1, (n, 1)); D.t_hoch = 376.0 + r.uniform(0.0, 0.9, n); D.h = r.random(n)
        self.sk_lager = D.P
        K = self.kol = Daten(); K.a = np.repeat(np.arange(170), 4) * 1.25 + r.uniform(-0.08, 0.08, 680); K.b = (np.tile(np.arange(4), 170) - 1.5) * 0.92 + r.uniform(-0.06, 0.06, 680); K.gr = r.uniform(0.94, 1.06, 680); K.tint = np.clip(1.0 + r.normal(0, 0.05, (680, 3)), 0.86, 1.14)
        self.sL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(STRASSE, axis=0).T))])
        # Gefecht: hintere Gruppe (liegt hinter dem Huegel, steht auf, geht bis ueber die Kuppe), vordere Wellen (Mulde/Hang), die Pickelhauben von hinten
        def gruppe(n): d = Daten(); d.n = n; d.gr = r.uniform(0.94, 1.06, n); d.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14) * r.uniform(0.88, 1.04, (n, 1)); d.h = r.random(n); d.h2 = r.random(n); d.ph = r.random(n); return d
        A = self.hinten = gruppe(660); row = np.repeat(np.arange(6), 110); c = np.tile(np.arange(110), 6); A.x0 = 362.0 + row * 6.0 + r.uniform(-0.7, 0.7, 660); A.y = -66.0 + c * 1.2 + r.uniform(-0.3, 0.3, 660) + 0.6 * (row % 2); A.row = row
        A.tup = T_AUF + row * 0.10 + r.uniform(0.0, 0.55, 660); A.v = r.uniform(2.7, 3.3, 660); A.xh = 327.0 + row * 6.4 + r.uniform(-1.6, 1.6, 660); A.tf = np.full(660, 1e9); ix = np.argsort(-(row + r.uniform(0, 2.2, 660)))[:89]; A.tf[ix] = T_FEUER + 0.15 + r.uniform(0, 1.0, 89) ** 1.3 * 2.2
        A.kn = A.h2 < 0.62; A.strasse = np.abs(A.y - np.interp(A.x0, STRASSE[:, 0], STRASSE[:, 1])) < 4.6
        F = self.vorn = gruppe(500); wl = np.repeat(np.arange(4), 125); c = np.tile(np.arange(125), 4); F.x0 = np.array((128.0, 168.0, 208.0, 248.0))[wl] + r.uniform(-4, 4, 500); F.y = -93.0 + c * 1.5 + r.uniform(-0.5, 0.5, 500); F.v = r.uniform(2.3, 2.9, 500)
        F.tf = np.full(500, 1e9); ix = r.permutation(500)[:260]; F.tf[ix] = 429.3 + r.uniform(0, 1, 260) ** 0.85 * 10.6 + wl[ix] * 0.25; F.tl = np.where(F.tf > 1e8, 433.6 + r.uniform(0, 6.0, 500), 1e9)
        # die Wuerttemberger und Sachsen: zwei Linien, gehen von T_HINTEN an im Schritt vor (2 m/s, Gewehr vorgehalten), halten um T_HALT 30 m hinter den letzten Bayern
        Pk = self.pickel = gruppe(190); ln = np.repeat(np.arange(2), 95); c = np.tile(np.arange(95), 2); Pk.y = -70.0 + c * 1.5 + r.uniform(-0.3, 0.3, 190) + 0.7 * ln; Pk.xh = 377.0 + ln * 5.5 + r.uniform(-0.9, 0.9, 190); Pk.v = r.uniform(1.85, 2.10, 190)
        Pk.x0 = Pk.xh + Pk.v * (T_HALT - T_HINTEN + r.uniform(-0.35, 0.35, 190)); Pk.ln = ln; Pk.strasse = np.abs(Pk.y + 6.5) < 2.9                 # Gasse: hier gehen die ausgearbeiteten Figuren und die Kamera
        # die aus dem Nebel vor dem Tabakfeld (Zeitraffer des Angriffs, ANGENOMMEN): einzelne Gruppen tauchen 100 m vor der britischen Linie auf und fallen
        E = self.raus_nebel = gruppe(150); E.x0 = r.uniform(-112.0, -80.0, 150); E.y = r.uniform(-20.0, 118.0, 150); E.t0 = 428.5 + r.uniform(0.0, 11.5, 150); E.v = r.uniform(2.3, 2.9, 150); E.tf = E.t0 + r.uniform(4.5, 15.0, 150)
        if drei.LOOK:                                                                                                      # Runde 12 (Nutzer 1:06: „die Briten sollen die Deutschen treffen“): 40 kommen naeher an das Tabakfeld heran und fallen dort, gut sichtbar
            r3 = np.random.RandomState(1212); ix = r3.permutation(150)[:40]; E.x0[ix] = r3.uniform(-162.0, -138.0, 40); E.t0[ix] = 430.6 + r3.uniform(0.0, 8.0, 40); E.tf[ix] = E.t0[ix] + r3.uniform(1.2, 4.8, 40)
        self.wenzl = (392.0, -9.0, hz(392.0, -9.0)); self.fuehrer = (389.5, -10.7, hz(389.5, -10.7)); self.schreiber = (393.7, -6.6, hz(393.7, -6.6)); A.weg = A.strasse.copy(); A.tint = A.tint * 0.80     # feldgrau dunkel gegen den hellen Dunst      # Wenzl liegt im hintersten Glied
        A.nahm = np.zeros(660, bool)                                                                                       # Maenner, die die Szene als ausgearbeitete Figuren zeichnet (i_nah.py setzt die Maske)
        if drei.LOOK:                                                                                                      # Runde 9 (Nutzer: „da koennen noch deutlich mehr fallen“, 7:00–7:23): eigener Zufallsstrom, die alte Aufstellung bleibt
            r2 = np.random.RandomState(914); frei = np.where(F.tf > 1e8)[0]; ix = r2.permutation(frei)[:130]; F.tf[ix] = 429.0 + r2.uniform(0, 1, 130) ** 0.7 * 10.8 + wl[ix] * 0.25; F.tl[ix] = 1e9      # vorn fallen 390 von 500 statt 260
            frei = np.where((A.tf > 1e8) & ~A.strasse & ~((A.x0 > 383.0) & (A.y > -22.0) & (A.y < 12.0)))[0]; ix = r2.permutation(frei)[:150]; A.tf[ix] = A.tup[ix] + 1.5 + r2.uniform(0, 1, 150) ** 0.8 * 14.0                                          # auch die hintere Gruppe verliert im Vorgehen Maenner (vorher: erst durch die Schuesse in den Ruecken)
            frei = np.where((A.tf > 1e8) & ~A.strasse & (A.x0 < 390.0) & (np.abs(A.y + 5.0) < 15.0) & ~((np.abs(A.x0 - 392.0) < 4.0) & (np.abs(A.y + 7.0) < 6.0)))[0]; ix = r2.permutation(frei)[:30]; A.tf[ix] = A.tup[ix] + 1.5 + r2.uniform(0, 1, len(ix)) * 3.2                 # ... und zwar auch vor der Kamera (429–432,5 s)
            n2 = 120; E.x0 = np.concatenate([E.x0, r2.uniform(-112.0, -80.0, n2)]); E.y = np.concatenate([E.y, r2.uniform(-20.0, 118.0, n2)]); t0 = 429.0 + r2.uniform(0.0, 10.5, n2); E.t0 = np.concatenate([E.t0, t0]); E.v = np.concatenate([E.v, r2.uniform(2.3, 2.9, n2)])
            E.tf = np.concatenate([E.tf, t0 + r2.uniform(5.0, 14.0, n2)]); E.gr = np.concatenate([E.gr, r2.uniform(0.94, 1.06, n2)]); E.tint = np.concatenate([E.tint, np.clip(1.0 + r2.normal(0, 0.05, (n2, 3)), 0.86, 1.14) * r2.uniform(0.88, 1.04, (n2, 1))])
            E.h = np.concatenate([E.h, r2.random(n2)]); E.h2 = np.concatenate([E.h2, r2.random(n2)]); E.ph = np.concatenate([E.ph, r2.random(n2)]); E.n = 150 + n2
        # Sanitaeter am Abend: Wege (Start, Ziel), Tragen und Einzelne mit Laterne
        self.sani = [((350.0, -17.0), (316.0, -3.0), 0.0), ((320.0, 23.0), (347.0, 13.0), 3.0), ((354.0, 25.0), (326.0, 31.0), 6.0), ((314.0, -11.0), (341.0, -21.0), 0.0), ((140.0, -60.0), (40.0, -30.0), 5.0), ((300.0, -50.0), (352.0, -12.0), 9.0), ((90.0, 70.0), (180.0, 30.0), 2.0)]
        self.sani_e = [((326.0, -26.0), (346.0, 2.0), 2.0), ((312.0, 22.0), (338.0, 34.0), 5.0), ((342.0, 10.0), (306.0, -22.0), 1.0), ((210.0, -20.0), (160.0, 48.0), 4.0), ((60.0, 10.0), (-20.0, 40.0), 0.0), ((318.0, 44.0), (286.0, 70.0), 6.0), ((-60.0, -40.0), (-120.0, 0.0), 3.0)]
        self.kniender = (338.6, 6.2)                                                                                       # Lupe am Schluss: Sanitaeter kniet bei einem Gefallenen

    def _bewegtes(self):
        R = self.R; r = np.random.default_rng(77); Z = lambda n: np.zeros((n, 7), np.float32)
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 8, 6); self.m_rauch = R.mesh(d); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.42, 0.22), 3.2, 8, 6); self.m_blitz = R.mesh(fl); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.5), 3.0, 8, 6); self.m_blitz_w = R.mesh(fl)
        la = Geo(); la.sphere((0, 0, 0), 0.5, (1.0, 0.78, 0.40), 4.0, 8, 6); self.m_laterne = R.mesh(la); fe = Geo(); fe.revolve([(0.0, 0.0), (0.30, 0.05), (0.22, 0.35), (0.05, 0.80), (0.0, 0.95)], 7, (1.0, 0.55, 0.16), 3.0); self.m_flamme = R.mesh(fe)
        sc = Geo(); a = np.linspace(0, 2 * math.pi, 25)
        for j, rr in enumerate(np.linspace(1.0, 0.06, 26) ** 1.25): sc.tris([[(0, 0, j * 0.004), (rr * math.cos(a[i]), rr * math.sin(a[i]), j * 0.004), (rr * math.cos(a[i + 1]), rr * math.sin(a[i + 1]), j * 0.004)] for i in range(24)], (1.0, 0.55, 0.22), 1.0)
        self.m_schein = R.mesh(sc)
        hz_ = Geo()
        for k in range(5): a_ = k * 1.257; I.limb(hz_, (0.42 * math.cos(a_), 0.42 * math.sin(a_), 0.04), (-0.1 * math.cos(a_), -0.1 * math.sin(a_), 0.30), 0.05, 0.04, (0.20, 0.14, 0.09), 5)
        self.m_holz = R.mesh(hz_, instances=np.concatenate([self.feuer, H(self.feuer[:, 0], self.feuer[:, 1])[:, None], np.ones((len(self.feuer), 4))], 1).astype(np.float32))
        flg = LB.doppeldecker(); kr = Geo()                                                                              # Eisernes Kreuz (Tatzenkreuz) auf weissem Feld: auf dem Oberfluegel und UNTER dem Unterfluegel, am Seitenruder
        def tatze(cx, cy, z, s, nz):
            q = []
            for k in range(4):
                a_ = k * math.pi / 2; c, s_ = math.cos(a_), math.sin(a_); P = [(0.0, 0.0), (1.0, -0.62), (1.0, 0.62)]; q.append([(cx + s * (px * c - py * s_), cy + s * (px * s_ + py * c), z) for px, py in (P if nz > 0 else P[::-1])])
            return q
        for y in (-4.3, 4.3):
            kr.box((-0.15, y - 0.82, 1.802), (1.45, y + 0.82, 1.812), (0.93, 0.92, 0.88)); kr.tris(tatze(0.65, y, 1.824, 0.72, 1), (0.04, 0.04, 0.05)); kr.box((-0.15, y - 0.82, -0.012), (1.45, y + 0.82, -0.002), (0.93, 0.92, 0.88)); kr.tris(tatze(0.65, y, -0.024, 0.72, -1), (0.04, 0.04, 0.05))
        I.add(flg, kr); self.m_flug = R.mesh(flg); pr = Geo(); pr.revolve([(0.0, 0.0), (1.25, 0.0)], 14, (0.5, 0.45, 0.35)); self.m_prop = R.mesh(pr)
        self.NG = 12; self.m_paar = []; self.m_ross = []
        for k in range(self.NG):
            ph = 2 * math.pi * k / self.NG; pg = Geo()
            for sy_, cc, dd in ((-0.45, (0.36, 0.26, 0.17), 0.0), (0.45, (0.22, 0.16, 0.12), 1.1)): I.put(pg, LB.pferd(cc, geschirr=True, gang=ph + dd), 0.0, sy_, 0.03 * abs(math.sin(ph + dd)))
            self.m_paar.append(R.mesh(pg)); self.m_ross.append(R.mesh(LB.pferd((0.24, 0.17, 0.12), gang=ph)))
        self.m_kueche0 = R.mesh(feldkueche()); fk = feldkueche(); I.put(fk, kerl("sitz", gewehr=False, gepaeck=False), 0.86, 0.0, 1.47); self.m_kueche = R.mesh(fk)
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, r, "plane", pferde=0); I.put(wg, LF.mann(sitz=True, col=(0.30, 0.27, 0.24), hut=(0.25, 0.22, 0.2)), 1.2, 0.0, 1.9); self.m_karren = R.mesh(wg)
        self.m_reiter = R.mesh(LB.reiter(LF.mann(sitz=True, gepaeck=False, gewehr=False)))
        self.vog = [[R.mesh(LB.vogel(k * math.pi / 4, a), instances=Z(60)) for a in (True, False)] for k in range(8)]; self.vP = (r.uniform(0, 6.3, 60), r.uniform(0.5, 1.3, 60), r.uniform(-7, 7, 60), r.uniform(0, 6.3, 60), r.uniform(0.8, 1.2, 60))
        KF = ((0.86, 0.84, 0.78), (0.32, 0.20, 0.14), (0.20, 0.18, 0.17)); self.kO = np.array([(40.0 + r.uniform(-40, 40), -230.0 + r.uniform(-40, 40)) for _ in range(9)] + [(690.0 + r.uniform(-30, 30), 40.0 + r.uniform(-30, 30)) for _ in range(7)] + [(990.0 + r.uniform(-25, 25), -160.0 + r.uniform(-25, 25)) for _ in range(6)])
        self.h_kuehe = LB.Herde(R, lambda v, kopf, gang, amp: LB.kuh(kopf, gang, amp, farbe=KF[v]), len(self.kO), r, farben=3, tempo=0.6, schritt=0.95, T=(16.0, 34.0), streu=4.0, gr=(0.94, 1.06), kopf_geh=0.3, schau=0.2)
        self.h_ross = LB.Herde(R, lambda v, kopf, gang, amp: LB.pferd(((0.30, 0.20, 0.13), (0.44, 0.32, 0.20))[v], kopf, gang, amp=amp), 4, r, farben=2, tempo=0.8, schritt=1.2, T=(18.0, 36.0), streu=5.0, gr=(0.95, 1.03), kopf_geh=0.25, schau=0.3)
        NT = self.NT = 24 if drei.LOOK else 8; self.m_trage = [R.mesh(trage(k / NT)) for k in range(NT)]; self.m_sani = [R.mesh(kerl("geh", k / NT, gewehr=False, gepaeck=False, binde=True)) for k in range(NT)]; self.m_sani_k = R.mesh(kerl("knie", gewehr=False, gepaeck=False, binde=True, k=0.0))   # Runde 9: 24 statt 8 Schrittbilder (bei 0,8 m/s ruckte der Gang)
        def weich(col, emis, n=26, p=1.25, glatt=False):                                                                  # der Kamera zugewandte Scheibe, zum Rand weich auslaufend (Stapel duenner Scheiben)
            sc = Geo(); a = np.linspace(0, 2 * math.pi, 25); RR = (1.0 - np.sqrt(np.linspace(0.0, 0.94, n))) if glatt else np.linspace(1.0, 0.06, n) ** p   # glatt: Deckung ~ (1 − r)², ohne sichtbaren Rand
            for j, rr in enumerate(RR): sc.tris([[(0, 0, j * 0.002), (rr * math.cos(a[i]), rr * math.sin(a[i]), j * 0.002), (rr * math.cos(a[i + 1]), rr * math.sin(a[i + 1]), j * 0.002)] for i in range(24)], col, emis)
            return R.mesh(sc)
        self.m_glow_w = weich((1.0, 0.80, 0.46), 1.6)                  # Muendungs- und Laternenschein: Runde 15 glanz() (eine glatte Scheibe statt 40 gestufter)
        self.m_dunst = weich((0.8, 0.8, 0.8), 0.0, 22, 1.0)
        self.dW = np.stack([r.uniform(0, 120, 46), r.uniform(0, 120, 46), r.uniform(9.0, 17.0, 46), r.uniform(0.6, 2.6, 46)], 1)   # Schwaden: Ort im 120-m-Raster, Radius, Hoehe ueber Grund
        self.fern = [(-2600.0 + 300.0 * math.sin(i * 2.1), -2300.0 + 420.0 * i, 420.0 + 120.0 * (i % 3)) for i in range(12)]     # ferne Front im Westen
        K = self.kol; K.nahm = np.zeros(680, bool)
        self.wegl = None

    # -------------------------------------------------------------------------------------------- Licht
    #          Sonne/Mond-Richtung      Sonnenfarbe          Himmelslicht         Bodenlicht           Horizont/Dunst       Zenit                Sterne Decke Kulisse Dunst
    LICHT = {"tag": ((-0.45, -0.66, 0.44), (1.30, 1.12, 0.88), (0.44, 0.49, 0.58), (0.27, 0.27, 0.27), (0.70, 0.72, 0.75), (0.50, 0.55, 0.64), 0.0, 0.75, 1.0, 0.00034),
             "abend": ((-0.93, -0.28, 0.13), (0.90, 0.50, 0.26), (0.40, 0.42, 0.56), (0.23, 0.22, 0.24), (0.62, 0.42, 0.36), (0.17, 0.22, 0.40), 0.15, 0.30, 0.55, 0.00040),
             "nacht": ((0.42, -0.50, 0.62), (0.40, 0.47, 0.68), (0.19, 0.23, 0.37), (0.08, 0.09, 0.13), (0.075, 0.078, 0.12), (0.016, 0.026, 0.064), 0.9, 0.0, 0.10, 0.00038),
             "frueh": ((0.86, -0.30, 0.36), (0.10, 0.11, 0.14), (0.33, 0.38, 0.50), (0.22, 0.25, 0.32), (0.31, 0.36, 0.46), (0.29, 0.34, 0.44), 0.0, 0.0, 0.0, 0.060),
             "weiss": ((0.86, -0.30, 0.36), (0.42, 0.38, 0.32), (0.74, 0.76, 0.80), (0.48, 0.48, 0.49), (0.79, 0.80, 0.81), (0.76, 0.78, 0.81), 0.0, 0.0, 0.0, 0.055),
             "nebel": ((0.86, -0.30, 0.36), (1.30, 1.04, 0.76), (0.60, 0.64, 0.76), (0.37, 0.37, 0.39), (0.78, 0.74, 0.72), (0.50, 0.58, 0.72), 0.0, 0.35, 0.12, 0.0011),
             "danach": ((-0.95, -0.22, 0.14), (0.80, 0.46, 0.28), (0.50, 0.50, 0.62), (0.28, 0.27, 0.30), (0.62, 0.45, 0.40), (0.22, 0.26, 0.44), 0.05, 0.45, 0.8, 0.0040)}
    def licht(self, art, hell=1.0, zu=None, w=0.0):
        """art: tag (28.10., grauer Herbsttag) | abend | nacht | frueh (29.10. gegen 6 Uhr: Nebel vor Tagesanbruch, blaugrau) | weiss (Nebel bei Tag) | nebel (der Blick von oben auf die
        Nebeldecke) | danach (Abend des 29.10.). zu/w: stufenlos zu einem zweiten Licht ueberblenden (nie hart umschalten – Lehre aus k_linie). hell = Helligkeit insgesamt."""
        V = [np.array(v, float) for v in self.LICHT[art]]
        if zu is not None and w > 0.0: Z = [np.array(v, float) for v in self.LICHT[zu]]; V = [a + (b - a) * w for a, b in zip(V, Z)]
        sd, sc, sk, gn, fo, ze, st, de, ku, fd = V; sd = sd / np.linalg.norm(sd); self.art = art; self.decke = float(de); self.kul = float(ku); self.fogd = float(fd)
        self.R.env = dict(sunDir=tuple(sd), sunCol=tuple(sc * hell), skyCol=tuple(sk * hell), gndCol=tuple(gn * hell), fogCol=tuple(fo * hell), zenith=tuple(ze * hell), stars=float(st))
    def schatten(self, center=None, radius=420.0, staerke=0.55, koerper=()):
        """Sonnenschatten (nur bei Tag). Je Einstellung EINMAL setzen (fester Bereich: die Schattenkarte wandert nicht). center=None: aus. koerper = zusaetzliche Standorte (x, y, z)."""
        key = None if center is None else (tuple(np.round(center, 1)), radius, len(koerper))
        if key == getattr(self, "_sch_key", 0): return
        self._sch_key = key
        if center is None: self.R.sonne(()); return
        if not hasattr(self, "m_sk"): self.m_sk = self.R.mesh(heimat.schattenkoerper([(p[0], p[1], z) for p, z, t in zip(self.lager.P, self.lager.z, self.lager.tag) if t == 1] + list(koerper), 1.7))
        self.R.sonne([self.m_welt, self.m_sch, self.m_sk], center=center, radius=radius, soft=1.6, staerke=staerke)

    # -------------------------------------------------------------------------------------------- Hilfen
    def _mesh(self, name, geo, M=None, **kw):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M, **kw)
    def fest(self, name, bau):
        """Einmal gebautes Netz (ruhende ausgearbeitete Figuren): bau() wird nur beim ersten Mal aufgerufen."""
        if name not in self._fest: self._fest[name] = self.R.mesh(bau())
        return self._fest[name]
    def netz(self, pose, kopf="muetze", ph=0.0, ang=math.pi, k=1.0):
        key = (pose, kopf, round(float(ph), 4), round(float(ang), 3), round(float(k), 2))
        if key not in self._m:
            if pose[:1] in ("T", "F") and pose[1:2].isdigit(): geo = tote_geo(pose, kopf, ang)                         # Runde 12: schlaffe Gefallene / Sturz aus tote.py
            else: geo = kerl(pose, ph, kopf, k=k, ang=ang, col=KH if kopf == "brit" else None, gepaeck=pose not in ("ruh", "sitz"))
            self._m[key] = self.R.mesh(geo, instances=np.zeros((self.CAP, 7), np.float32))
        return key
    def sturz(self, d, x, y, z, m0, dt, kopf="muetze", tint=None, ang=math.pi):
        """Runde 12 (Rueckmeldung A5): Getroffene fallen ueber NF Zwischenbilder (tote.fall, ~1,1 s) und liegen danach schlaff in einer von tote.VAR Haltungen
        – nie mehr in Schuetzenhaltung. d.h (0..1) waehlt Haltung und eine kleine Drehung; dt = Zeit seit dem Treffer."""
        tint = d.tint if tint is None else tint; var = (d.h * 97.0).astype(int) % 4; dr = ((d.h * 31.0).astype(int) % 3)
        for v in range(tote.VAR):
            for r in range(3):
                mv = m0 & (var == v) & (dr == r)
                if not mv.any(): continue
                a = ang + (r - 1) * 0.35; fa = mv & (dt >= 0) & (dt < DFALL); j = np.clip((dt / DFALL * (NFALL - 1)).astype(int), 0, NFALL - 2)
                for jj in range(NFALL - 1):
                    m = fa & (j == jj)
                    if m.any(): self.stell(self.netz("F%d_%d" % (v, jj), kopf, ang=a), x[m], y[m], z[m], d.gr[m], tint[m])
                m = mv & (dt >= DFALL)
                if m.any(): self.stell(self.netz("T%d" % v, kopf, ang=a), x[m], y[m], z[m], d.gr[m], tint[m])
    def stell(self, key, x, y, z, gr, tint):
        """Exemplare fuer das Netz key vormerken (x, y, z, Groesse, Farbe)."""
        if len(x): self.batch.setdefault(key, []).append(np.concatenate([np.stack([x, y, z, gr], 1), tint], 1))
    def raus(self):
        R = self.R
        for key, L in self.batch.items(): R.draw(R.instances(self._m[key], np.concatenate(L)[:self.CAP]))
        self.batch = {}
    def _frm(self, x, y):
        """Maske: frei von den Kreisen, in denen ausgearbeitete Figuren stehen."""
        ok = np.ones(len(x), bool)
        for a in getattr(self, "_aus", []) or []: ok &= np.hypot(x - a[0], y - a[1]) > a[2]
        return ok
    def flug(self, ta):
        """Das Flugzeug des Vortags: von Westen nach Osten, 76 m noerdlich an Wenzls Gruppe vorbei (378,9 s am naechsten), 40 m hoch; ab 377,4 legt es sich nach links
        (Norden) und dreht ab – die Unterseite mit den Kreuzen zeigt dann zu den Schuetzen. -> (x, y, z, Kurs, Querneigung)."""
        cx, cy, _ = self.MO["lager"]; d = 27.0 * (ta - 378.9); k = sm(377.4, 380.4, ta); return (cx + 6.0 + d, cy + 76.0 + 16.0 * k * k + 0.05 * d, hz(cx, cy) + 40.0 + 1.5 * math.sin(ta * 0.9) + 5.0 * k, 0.05 + 0.42 * k, -0.52 * sm(377.2, 378.7, ta))
    def kueche(self, ta):
        s = 66.0 + 1.25 * (ta - 380.6); x, y, w = auf_linie(IRRWEG, s); return x, y, hz(x, y) + 0.04, w, s
    KOL_W = 24 * 4 + 3                                                                                                 # Wenzls Platz in der Marschkolonne: 25. Glied, rechte (noerdliche) Rotte
    def kopf(self, ta):
        """Marschkolonne der Nacht: Bogenlaenge der Spitze auf der Strasse. Wenzl (Glied 24) ist bei 394,0 s auf der Hoehe des ersten Grabes."""
        return float(np.interp(GRAB_X + 2.3 * GRAB_N - 2.0, STRASSE[:, 0], self.sL)) - 1.45 * (ta - 394.0) - 24 * 1.25
    def auf_strasse(self, s, q=0.0):
        s = np.asarray(s, float); x = np.interp(s, self.sL, STRASSE[:, 0]); y = np.interp(s, self.sL, STRASSE[:, 1]); x2 = np.interp(s + 2.0, self.sL, STRASSE[:, 0]); y2 = np.interp(s + 2.0, self.sL, STRASSE[:, 1]); tx, ty = (x2 - x) / 2.0, (y2 - y) / 2.0
        return x - ty * q, y + tx * q, np.arctan2(ty, tx)
    def plakat(self, cam):
        """Matrix (Drehung), die eine Scheibe in der xy-Ebene der Kamera zuwendet."""
        M = np.eye(4); M[:3, 0] = cam.V[0, :3]; M[:3, 1] = cam.V[1, :3]; M[:3, 2] = cam.V[2, :3]; return M

    # -------------------------------------------------------------------------------------------- Menschen
    def _lager(self, ta, abend):
        D = self.lager; ro = D.abend if abend else D.tag; ok = self._frm(D.P[:, 0], D.P[:, 1])
        kk = np.clip((ta - D.t_hoch) / 0.30, 0, 1) * (1 - np.clip((ta - 378.8 - 0.9 * D.h) / 0.4, 0, 1)); st = np.where(kk < 0.25, 0, np.where(kk < 0.8, 1, 2))
        for w in range(6):
            ang = w * math.pi / 3; mk = (D.wk == w) & ok
            for rolle, pose in ((0, "sitz"), (2, "ruh")):
                m = mk & (ro == rolle); self.stell(self.netz(pose, ang=ang), D.P[m, 0], D.P[m, 1], D.z[m], D.gr[m], D.tint[m] * (np.array((1.75, 1.30, 0.90)) if abend else 1.0))
            if abend: continue
            for s_, (pose, k) in enumerate((("steh", 1.0), ("hoch", 0.45), ("hoch", 1.0))):
                m = mk & (ro == 1) & (st == s_); self.stell(self.netz(pose, ang=ang, k=k), D.P[m, 0], D.P[m, 1], D.z[m], D.gr[m], D.tint[m])
            m = mk & (ro == 1) & (st == 2) & (((ta + 7.0 * D.h) / 1.25) % 1.0 < 0.07) & (ta < 378.8)
            if m.any(): mu = muendung("hoch"); c, s = math.cos(ang), math.sin(ang); self.blitze += [(x + mu[0] * c - mu[1] * s, y + mu[0] * s + mu[1] * c, z + mu[2], 0.20, 1) for x, y, z in zip(D.P[m, 0], D.P[m, 1], D.z[m])]
    def kol_ort(self, ta, glied, rotte, ds=0.0):
        """Ort (x, y, z, Marschrichtung) eines Platzes in der Kolonne: glied 0 = Spitze, rotte 0..3 von Sued nach Nord."""
        x, y, w = self.auf_strasse(self.kopf(ta) + glied * 1.25 + ds, (rotte - 1.5) * 0.92); return float(x), float(y), hz(x, y) + 0.14, float(w) + math.pi
    def _kolonne(self, ta, cam):
        K = self.kol; R = self.R; s = self.kopf(ta) + K.a; x, y, w = self.auf_strasse(s, K.b); z = H(x, y) + 0.14; k = int(((1.45 * ta / 1.55) % 1.0) * self.NP) % self.NP; ok = ~K.nahm if self._aus else np.ones(680, bool)
        if drei.LOOK:                                                                                                      # Runde 9: Marsch ohne Tritt (Nachtmarsch, 4 Stunden) – jeder Mann mit eigener Schrittphase statt alle im selben Bild
            if not hasattr(K, "pho"): K.pho = (hsh(np.arange(680), 7.0) * self.NP).astype(int)
            pk = (k + K.pho) % self.NP
            for j in range(self.NP): m = ok & (pk == j); self.stell(self.netz("geh", ph=j / self.NP), x[m], y[m], z[m], K.gr[m], K.tint[m])
        else: self.stell(self.netz("geh", ph=k / self.NP), x[ok], y[ok], z[ok], K.gr[ok], K.tint[ok])
        L = []
        for i in range(0, 680, 68): L.append((float(x[i]) - 0.3, float(y[i]) - 0.75, float(z[i]) + 0.95))
        for p in L: R.draw(self.m_laterne, I.place(p[0], p[1], p[2], 0.0, 0.20), lit=0.0); self.schein.append((p[0], p[1], p[2], 0.9, 0.5))
        d = 1.45 * ta
        for (off, q) in ((-9.0, 0.0), (120.0, -3.1)):                                                                      # Offiziere zu Pferd
            rx_, ry_, rw = self.auf_strasse(self.kopf(ta) + off, q); M = I.place(float(rx_), float(ry_), hz(rx_, ry_) + 0.14, float(rw) + math.pi); R.draw(self.m_ross[int(d / 1.7 * self.NG) % self.NG], M); R.draw(self.m_reiter, M)
        for off in (226.0, 240.0):                                                                                        # Fahrzeuge am Schluss
            rx_, ry_, rw = self.auf_strasse(self.kopf(ta) + off, 0.0); an = float(rw) + math.pi; z_ = hz(rx_, ry_) + 0.14; R.draw(self.m_karren, I.place(float(rx_), float(ry_), z_, an)); R.draw(self.m_paar[int(d / 1.7 * self.NG) % self.NG], I.place(float(rx_) + math.cos(an) * 3.25, float(ry_) + math.sin(an) * 3.25, z_, an))
    def _gefecht(self, ta, nur_tote=False, pickel=True):
        NS = self.NS; W = math.pi
        def fallen(d, x, y, m0, kopf="muetze", hell=1.0):                                                                 # Getroffene: Sturz (tote.fall), dann liegen sie schlaff (Runde 12)
            z = H(x, y); dt = ta - d.tf; self.sturz(d, x, y, z, m0, dt, kopf, d.tint * hell)
        A = self.hinten; t2 = A.tup + 0.7; tm = (A.x0 - A.xh) / A.v; x = A.x0 - np.clip(np.minimum(ta, A.tf) - t2, 0, tm) * A.v; y = A.y; z = H(x, y); ok = ~A.weg & ~(A.nahm & (ta < A.tup)); tot = ta >= A.tf
        ok = ok & self._frm(x, y)
        fallen(A, x, y, ok & tot, hell=1.2 if nur_tote else 1.0)
        if not nur_tote:
            lebt = ok & ~tot; m = lebt & (ta < A.tup); self.stell(self.netz("lieg"), x[m], y[m], z[m], A.gr[m], A.tint[m])
            m = lebt & (ta >= A.tup) & (ta < t2); self.stell(self.netz("knie", k=0.0), x[m], y[m], z[m], A.gr[m], A.tint[m])
            geht = lebt & (ta >= t2) & (ta < t2 + tm); ph = (((A.x0 - x) / 2.3 + A.ph) % 1.0 * NS).astype(int) % NS
            for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", ph=k / NS), x[m], y[m], z[m], A.gr[m], A.tint[m])
            halt = lebt & (ta >= t2 + tm); m = halt & A.kn; self.stell(self.netz("knie"), x[m], y[m], z[m], A.gr[m], A.tint[m]); m = halt & ~A.kn; self.stell(self.netz("lieg"), x[m], y[m], z[m], A.gr[m], A.tint[m])
            f = halt & (((ta + 2.3 * A.h) / 2.3) % 1.0 < 0.05) & (ta < T_FEUER + 0.4)                                        # sie schiessen nach vorn in den Nebel
            self.blitze += [(xx - 1.30, yy + 0.19, zz + 1.0, 0.20, 0) for xx, yy, zz in zip(x[f & A.kn], y[f & A.kn], z[f & A.kn])]
            ag = (((ta + 2.3 * A.h) / 2.3) % 1.0) * 2.3; f2 = halt & A.kn & (ag < 0.9) & (ta < T_FEUER + 1.3); self.wolke(x[f2] - 1.30, y[f2] + 0.19, z[f2] + 1.0, ag[f2])
        F = self.vorn; te = np.minimum(F.tf, F.tl); x = F.x0 - F.v * np.maximum(0.0, np.minimum(ta, te) - T_AUF - 0.8 * F.h); y = F.y; z = H(x, y); tot = ta >= F.tf
        if ta >= T_AUF:                                                                                                    # vorher liegt das ganze Regiment hinter dem Huegel
            fallen(F, x, y, tot, hell=1.2 if nur_tote else 1.0)
            if not nur_tote:
                m = ~tot & ((ta >= F.tl) | (ta < T_AUF + 0.8 * F.h)); self.stell(self.netz("lieg"), x[m], y[m], z[m], F.gr[m], F.tint[m]); geht = ~tot & (ta < F.tl) & (ta >= T_AUF + 0.8 * F.h); ph = (((F.x0 - x) / 2.3 + F.ph) % 1.0 * NS).astype(int) % NS
                for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", ph=k / NS), x[m], y[m], z[m], F.gr[m], F.tint[m])
        if pickel and not nur_tote and ta > T_HINTEN - 3.0:
            P = self.pickel; tm = (P.x0 - P.xh) / P.v; x = P.x0 - np.clip(ta - T_HINTEN, -3.0, tm) * P.v; y = P.y; z = H(x, y); geht = ta < T_HINTEN + tm; ph = (((P.x0 - x) / 1.7 + P.ph) % 1.0 * NS).astype(int) % NS; dk = P.tint * 0.74
            nah_ = self._frm(x, y) & ~P.strasse; geht = geht & nah_; an = ta >= T_FEUER - 1.6 + 0.8 * P.h
            for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", "pickel", ph=k / NS), x[m], y[m], z[m], P.gr[m], dk[m])
            halt = (ta >= T_HINTEN + tm) & nah_; m = halt & (P.ln == 0); self.stell(self.netz("knie", "pickel"), x[m], y[m], z[m], P.gr[m], dk[m]); m2 = halt & (P.ln == 1) & an; self.stell(self.netz("ziel", "pickel"), x[m2], y[m2], z[m2], P.gr[m2], dk[m2])
            m3 = halt & (P.ln == 1) & ~an; self.stell(self.netz("steh", "pickel"), x[m3], y[m3], z[m3], P.gr[m3], dk[m3])
            if ta >= T_FEUER:
                f = halt & (((ta - T_FEUER + 1.5 * P.h) / 1.5) % 1.0 < 0.07) & ((ta - T_FEUER + 1.5 * P.h) > 1.5 * P.h)
                self.blitze += [(xx - 1.30, yy + 0.19, zz + (1.0 if l == 0 else 1.42), 0.22, 0) for xx, yy, zz, l in zip(x[f], y[f], z[f], P.ln[f])]
                ag = (((ta - T_FEUER + 1.5 * P.h) / 1.5) % 1.0) * 1.5; f2 = halt & (ag < 0.9) & ((ta - T_FEUER + 1.5 * P.h) > 1.5 * P.h); self.wolke(x[f2] - 1.30, y[f2] + 0.19, z[f2] + np.where(P.ln[f2] == 0, 1.0, 1.42), ag[f2])
    def _aus_nebel(self, ta):
        """Vor dem Tabakfeld: Bayern tauchen aus dem Nebel auf, laufen auf die britische Linie zu und fallen (Zeitraffer; stilisiert)."""
        E = self.raus_nebel; NS = self.NS; W = math.pi; x = E.x0 - E.v * np.clip(np.minimum(ta, E.tf) - E.t0, 0.0, None); y = E.y; z = H(x, y); da = ta >= E.t0; dt = ta - E.tf; dk = E.tint * 0.80
        geht = da & (dt < 0); ph = (((E.x0 - x) / 2.3 + E.ph) % 1.0 * NS).astype(int) % NS
        for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", ph=k / NS), x[m], y[m], z[m], E.gr[m], dk[m])
        self.sturz(E, x, y, z, np.ones(len(x), bool), dt, tint=dk)                                                        # Runde 12: schlaff statt Schuetzenhaltung
    def mg_an(self, ta, i): return int(ta * 15) % 2 == i % 2 and math.sin(ta * 1.9 + i * 2.2) > -0.35
    def _briten(self, ta, feuer):
        Bp = self.briten; n = len(Bp); z = H(Bp[:, 0], Bp[:, 1]); ok = self._frm(Bp[:, 0], Bp[:, 1])
        self.stell(self.netz("lieg", "brit", ang=0.0), Bp[ok, 0], Bp[ok, 1], z[ok], np.ones(ok.sum()), np.ones((ok.sum(), 3)))
        if feuer:
            h = hsh(np.arange(n), 3.0); f = (((ta + 9.0 * h) / 1.7) % 1.0 < 0.05) & ok; self.blitze += [(xx + 1.80, yy - 0.07, zz + 0.16, 0.22, 0) for xx, yy, zz in zip(Bp[f, 0], Bp[f, 1], z[f])]
            ag = (((ta + 9.0 * h) / 1.7) % 1.0) * 1.7; f2 = ok & (ag < 0.9); self.wolke(Bp[f2, 0] + 1.80, Bp[f2, 1] - 0.07, z[f2] + 0.16, ag[f2])
            for i, p in enumerate(self.luken):
                if self.mg_an(ta, i): self.blitze.append((p[0] + 0.5, p[1], p[2], 0.42, 0))

    # -------------------------------------------------------------------------------------------- Bild
    def bild(self, cam, ta, art, fog=None, nah=None, aus=None, weg=None, lichter=(), meer=0.0, dunst=0.0, front=0.0, glut=1.0, feuer=True, wega=1.0, tiefe=0.0):
        """Ein Bild der Welt; das Licht setzt vorher licht(). art = wer zu sehen ist: tag (Rastplatz am 28.10.) | abend (derselbe Platz, Feuer, Feldkueche) | nacht (Marschkolonne) |
        nebel (das Regiment hinter dem Huegel und sein Angriff) | hinten (dazu die Linien mit Pickelhauben) | brit (britische Linie am Tabakfeld, Muehle) | danach (Abend des 29.10.).
        fog = Dunstdichte (1/m; Sicht 40 m ~ 0,06); nah = Funktion(ta, cam), die die ausgearbeiteten Figuren zeichnet; aus = [(x, y, Radius)]: dort keine Mengenfiguren;
        weg = 0..1 Fortschritt der gezeichneten Angriffslinie; lichter = zusaetzliche Punktlichter (vorn in der Liste, der Renderer nutzt vier);
        meer 0..1 = Nebeldecke von oben; dunst 0..1 = ziehende Schwaden in Augenhoehe; front 0..1 = fernes Geschuetzfeuer als weiches Flackern am Westhorizont; glut = Feuer am Rastplatz.
        tiefe 0..1 (Runde 16) = Staffelung im Nebel: dunklere Baenke in mittlerer Ferne, warmer Schein der brennenden Hoefe, Muendungsfeuer vorn als weicher Schein."""
        R = self.R; self._cam = cam; self._aus = list(aus or []); self.blitze = []; self.schein = []; self.wolken = []; e = cam.eye; fo = np.array(R.env["fogCol"]); fd = self.fogd if fog is None else fog; self._fd = fd
        R.lights = []; R.begin(cam, fog=fd)
        if self.decke > 0.004: R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=self.decke, lit=0.0, depth_write=False)
        if self.kul > 0.004: R.draw(self.m_kul, lit=0.0, alpha=self.kul)
        if art in ("nacht", "abend"): self._braende(ta, 1.0 if art == "nacht" else 0.35)
        if front > 0.004: self._flackern(ta, front, cam)
        L = [(l[0], l[1], tuple(l[2])) for l in list(lichter) + self._lichter(ta, art, cam)][:4]; R.lights = L; p = R.prog; L = (L + [((0, 0, 0), 1.0, (0, 0, 0))] * 4)[:4]; Tp = np.zeros(3) if R._auto is None else -R._auto[:3, 3]
        p["pl"].write(np.array([[l[0][0] - Tp[0], l[0][1] - Tp[1], l[0][2] - Tp[2], l[1]] for l in L], "f4").tobytes()); p["plc"].write(np.array([l[2] for l in L], "f4").tobytes())
        R.draw(self.m_welt); R.draw(self.m_nah)
        if art == "nacht": self._brandherde(ta, 1.0)
        for m in self.m_laub: R.draw(m)
        R.draw(self.m_pappel); R.draw(self.m_weide)
        if self.m_r16 is not None: R.draw(self.m_r16)                                                                    # Runde 16: Mieten, Karren, Trichter zwischen Huegel und Mulde
        R.draw(self.m_fluegel, I.tr(*self.nabe) @ I.rx(0.5 + (0.22 * ta if art in ("tag", "abend") else 0.0)))
        tg = cam.target; nahb = cam.dist < 900
        if art == "tag":
            self._lager(ta, False); fx, fy, fz, fw, fr = self.flug(ta); M = I.place(fx, fy, fz, fw, 1.15) @ I.rx(fr); R.draw(self.m_flug, M); R.draw(self.m_prop, M @ I.tr(2.36, 0, 0.6) @ I.ry(math.pi / 2), alpha=0.35, depth_write=False)
            d = 1.25 * (ta - 361.6); x, y, w = self.auf_strasse(float(np.interp(840.0, STRASSE[:, 0], self.sL)) + d, -1.6); z = hz(x, y) + 0.14; R.draw(self.m_karren, I.place(float(x), float(y), z, float(w))); R.draw(self.m_paar[int(d / 1.7 * self.NG) % self.NG], I.place(float(x) + math.cos(w) * 3.25, float(y) + math.sin(w) * 3.25, z, float(w)))
            d = 1.6 * (ta - 361.6); x, y, w = self.auf_strasse(float(np.interp(1010.0, STRASSE[:, 0], self.sL)) - d, 1.7); M = I.place(float(x), float(y), hz(x, y) + 0.14, float(w) + math.pi); R.draw(self.m_ross[int(d / 1.7 * self.NG) % self.NG], M); R.draw(self.m_reiter, M)
        if art == "abend":
            self._lager(ta, True); x, y, z, w, s = self.kueche(ta); R.draw(self.m_kueche, I.place(x, y, z, w)); R.draw(self.m_paar[int(s / 1.7 * self.NG) % self.NG], I.place(x + math.cos(w) * 3.25, y + math.sin(w) * 3.25, z, w))
            lp = (I.place(x, y, z, w) @ np.array((1.72, -0.72, 1.92, 1.0)))[:3]; R.draw(self.m_laterne, I.place(lp[0], lp[1], lp[2], 0.0, 0.30), lit=0.0); self.schein.append((lp[0], lp[1], lp[2], 2.6, 0.9)); ch = (I.place(x, y, z, w) @ np.array((-1.9, 0.0, 3.3, 1.0)))[:3]
            for j in range(6): u = (ta * 0.35 + j / 6.0) % 1.0; R.draw(self.m_rauch, I.place(ch[0] - 1.25 * 2.9 * u * math.cos(w) + 1.0 * u, ch[1] - 1.25 * 2.9 * u * math.sin(w), ch[2] + 3.5 * u, 0.0, 0.25 + 1.3 * u), alpha=0.30 * (1 - u), depth_write=False)
        if art in ("tag", "abend", "danach") and nahb:
            self.h_kuehe.zeichne(ta, lambda i, t: self.kO[i], z=hz, nah=(tg[0], tg[1], 700.0)) if art != "danach" else None
            wx = self.wagen[4]; self.h_ross.zeichne(ta, (lambda i, t: (wx[0] + 16.0 + 7.0 * i, wx[1] + 14.0 + 3.0 * (i % 2))) if art != "danach" else (lambda i, t: (236.0 + 13.0 * i, 78.0 + 6.0 * (i % 2))), z=hz)
        if art == "nacht": self._kolonne(ta, cam)
        if art in ("nebel", "hinten"): self._gefecht(ta, pickel=art == "hinten")
        if art == "brit": self._briten(ta, True); self._aus_nebel(ta)
        if art == "danach": self._gefecht(T_ENDE + 5.0, nur_tote=True); self._sanitaeter(ta)
        self.raus()
        if art in ("nebel", "brit"): self._r16_brand(ta, cam, meer)                                             # Runde 16: brennende Hoefe in der Mulde (29.10.)
        if nah is not None: nah(ta, cam)
        if art in ("tag", "danach"): self._voegel(ta, art)
        if art in ("tag", "abend") and nahb: self._kaminrauch(ta, tg, 1.0 if art == "tag" else 0.6)
        if art == "abend": self._feuer(ta, glut)
        if meer > 0.004:
            for k in range(18): R.draw(self.m_nebel, I.tr(((k * 53.0 + 0.45 * ta) % 72.0) - 36.0, (k * 29.0) % 36.0 - 18.0, 0.2 + 0.39 * k), alpha=0.135 * meer, lit=0.0, depth_write=False, tint=(*np.clip(fo * 1.04, 0, 1), 1.0))
        if weg is not None and weg > 0.0:
            if self.wegl is None: X = np.linspace(398.0, -322.0, 180); Y = -6.0 + 9.0 * np.sin((X - 40.0) / 95.0) + 14.0 * sst(-120.0, -320.0, X); self.wegp = np.stack([X, Y, np.maximum(H(X, Y), 3.0) + 2.0], 1); self.wegl = R.lines(self.wegp)
            R.line(self.wegl, (1.0, 0.33, 0.27), 9.0, alpha=0.20 * wega, emis=1.6, meters=True, to=weg, depth="vorn", vor=0.25); R.line(self.wegl, (1.0, 0.36, 0.28), 2.6, alpha=0.95 * wega, emis=2.2, meters=True, to=weg, depth="vorn", vor=0.25)
        if art == "brit": self._leuchtspur(ta)
        if dunst > 0.004: self._dunst(ta, cam, dunst, fo)
        if tiefe > 0.004: self._r16_tiefe(ta, cam, tiefe, fo)                                                           # Runde 16: Staffelung im Nebel, Muendungsfeuer als Schein
        self._glimmen(cam); self._aus = []
    def wolke(self, x, y, z, ag):
        """Nacht-Runde: nach jedem Schuss ein schwaches, helles Woelkchen (rauchschwaches Pulver 1914: kaum Rauch – nur ein Hauch), das sich in 0,9 s weitet,
        etwas steigt und vergeht; dazu glimmt die Muendung 0,1 s nach (der Blitz hoert nicht abrupt auf)."""
        if len(x): self.wolken += list(zip(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float), np.asarray(ag, float)))
    def _glimmen(self, cam):
        """Muendungsfeuer und Laternen als kleiner heller Kern mit weichem Schein (der Kamera zugewandte, zum Rand auslaufende Scheibe) – im Dunst bleibt nur der Schein."""
        R = self.R; e_ = np.asarray(cam.eye, float); B = self.plakat(cam)
        for (x, y, z, s, rot) in self.blitze:
            d = float(np.linalg.norm(e_ - (x, y, z))); tr_ = math.exp(-d * self._fd)
            if tr_ > 0.12: R.draw(self.m_blitz_w if rot == 1 else self.m_blitz, I.place(x, y, z, 0.0, s * 0.45), lit=0.0, alpha=min(0.999, tr_ * 1.5), depth_write=False)
            if rot == 0 and d > 2.5: rr = s * (2.2 + 0.085 * d); glanz(R, e_, (x, y, z), rr, 0.75 * (0.3 + 0.7 * tr_ ** 0.5) * min(1.0, (d - 2.5) / 6.0), (1.0, 0.50, 0.26), 1.6, 4.0, vor=1.0)   # Runde 15: glatte Scheibe (vorher 40 Stufen), zum Auge vorgerueckt – der Muehlenkasten schnitt den Schein mit senkrechter Kante ab
        for (x, y, z, r, a) in self.schein: glanz(R, e_, (x, y, z), r, 0.5 * a, (1.0, 0.80, 0.46), 1.6, 4.0)                    # Runde 15: Laternenschein ohne Ringe und ohne Aussenkante
        fo = (*np.clip(np.array(R.env["fogCol"]) * 0.5 + 0.42, 0, 1), 1.0)
        for (x, y, z, ag) in getattr(self, "wolken", []):
            d = float(np.linalg.norm(e_ - (x, y, z)))
            if d < 2.0 or d > 260.0: continue
            if 0.085 < ag < 0.20: R.draw(self.m_blitz, I.place(x, y, z, 0.0, 0.09 * (1.0 - (ag - 0.085) / 0.115)), lit=0.0, alpha=0.6 * (1.0 - (ag - 0.085) / 0.115), depth_write=False)   # Nachglimmen
            u = ag / 0.9; rr = 0.12 + 0.55 * u ** 0.6; a = 0.16 * (1.0 - u) ** 1.5 * min(1.0, (260.0 - d) / 60.0)
            if a > 0.004: R.draw(self.m_dunst, I.tr(x + 0.25 * u, y, z + 0.30 * u) @ B @ I.sc(rr, rr, rr), alpha=a, lit=0.0, depth_write=False, tint=fo)
    def _dunst(self, ta, cam, k, fo):
        """Ziehende Nebelschwaden um die Kamera: grosse, flache, zum Rand auslaufende Scheiben in Dunstfarbe an festen Orten der Welt, die langsam nach Sueden treiben."""
        R = self.R; e = np.asarray(cam.eye, float); B = self.plakat(cam); n = len(self.dW); col = (*np.clip(fo * 1.05, 0, 1), 1.0)
        gx = np.floor((e[0] - self.dW[:, 0]) / 120.0 + 0.5) * 120.0 + self.dW[:, 0]; yy = self.dW[:, 1] - 0.6 * ta; gy = np.floor((e[1] - yy) / 120.0 + 0.5) * 120.0 + yy
        for i in range(n):
            px, py = float(gx[i]), float(gy[i]); d = math.hypot(px - e[0], py - e[1])
            if d > 58.0: continue
            a = k * 0.028 * min(1.0, max(0.0, (d - 2.5) / 7.0)) * min(1.0, (58.0 - d) / 12.0); r = self.dW[i, 2]
            if a > 0.0008: R.draw(self.m_dunst, I.tr(px, py, hz(px, py) + self.dW[i, 3]) @ B @ I.sc(r, r * 0.34, r), alpha=a, lit=0.0, depth_write=False, tint=col)
    def _flackern(self, ta, k, cam):
        """Die ferne Front: lautloses, weiches Aufleuchten unter der Wolkendecke am Westhorizont (unregelmaessig, klein, weit weg; nie Bloecke oder Kugeln)."""
        R = self.R; B = self.plakat(cam)
        for i, (x, y, r) in enumerate(self.fern):
            a = 0.0
            for j, f in enumerate((0.43, 0.61, 0.29)):
                t_ = ta * f + 7.3 * i + 3.1 * j; n_ = math.floor(t_); u = t_ - n_
                if hsh(n_, i, j) > 0.52: a += math.exp(-u * (7.0 + 5.0 * hsh(n_, j, i))) * (0.5 + 0.5 * hsh(n_ + 0.5, i))
            if a > 0.01: R.draw(self.m_glow_w, I.tr(x, y, hz(x, y) + 60.0) @ B @ I.sc(r, r * 0.42, r), alpha=min(0.05, 0.022 * a * k), lit=0.0, depth_write=False, tint=(1.0, 0.80, 0.60, 0.7))

    def _lichter(self, ta, art, cam):
        tg = cam.target; L = []
        if art == "abend":
            F = sorted(self.feuer.tolist(), key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2)
            for i, p in enumerate(F[:3]): fl = 1.0 + 0.10 * math.sin(ta * 5.1 + i * 2.0) + 0.06 * math.sin(ta * 8.3 + i); fl *= 0.5 if drei.LOOK else 1.0; L.append(((p[0], p[1], hz(*p) + 0.9), 13.0, (1.5 * fl, 0.82 * fl, 0.30 * fl)))
        elif art == "nacht":
            K = self.kol; s = self.kopf(ta) + K.a[::68]; x, y, w = self.auf_strasse(s, K.b[::68]); P = sorted([(float(a) - 0.3, float(b) - 0.75, hz(a, b) + 1.7) for a, b in zip(x, y)], key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2); L = [(p, 17.0, (1.25, 0.86, 0.46) if drei.LOOK else (2.3, 1.6, 0.8)) for p in P[:3]]                       # Runde 7f: Laternenlicht ruhiger (Maentel wurden gelbgruen)
        elif art == "danach":
            P = sorted(self._laternen(ta), key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2); L = [((p[0], p[1], p[2] + 0.3), 15.0, (1.7, 1.15, 0.55) if drei.LOOK else (2.4, 1.7, 0.85)) for p in P[:3]]
        return L
    def _braende(self, ta, k):
        R = self.R
        for i, b in enumerate(BRAND):
            z = hz(*b)
            for (rad, al) in ((120.0, 0.016), (260.0, 0.008)): fl = 1.0 + 0.06 * math.sin(ta * 2.3 + i * 1.7 + rad); R.draw(self.m_schein, I.tr(b[0] + 40.0, b[1], z + 16.0) @ I.ry(math.pi / 2) @ I.sc(rad * 0.62 * fl, rad * 1.7 * fl, 1.0), alpha=al * k, lit=0.0, depth_write=False)
    def _brandherde(self, ta, k):
        R = self.R
        for i, b in enumerate(BRAND):
            z = hz(*b)
            for j in range(7):
                a = j * 0.9 + i; d = 18.0 + 13.0 * (j % 3); fl = 0.75 + 0.25 * math.sin(ta * (3.1 + 0.4 * j) + j * 2.0 + i) + 0.12 * math.sin(ta * 7.7 + j); R.draw(self.m_flamme, I.place(b[0] + d * math.cos(a), b[1] + d * math.sin(a), z + 3.0, 0.0, 1.0) @ I.sc(9.0, 9.0, 15.0 * fl), lit=0.0, emis=k)
            for j in range(8): u = (ta * 0.05 + j / 8.0) % 1.0; R.draw(self.m_rauch, I.place(b[0] - 60.0 * u, b[1] + 30.0 * u, z + 20.0 + 110.0 * u, 0.0, 10.0 + 26.0 * u), alpha=0.22 * (1 - u) * k, depth_write=False, tint=(0.20, 0.13, 0.11, 0.85))
    def _feuer(self, ta, glut=1.0):
        R = self.R; R.draw(self.m_holz)
        for i, p in enumerate(self.feuer):
            z = hz(*p); fl = (0.8 + 0.14 * math.sin(ta * 5.1 + i * 2.0) + 0.08 * math.sin(ta * 8.3 + i * 1.3)) * (0.35 + 0.65 * glut); R.draw(self.m_flamme, I.place(p[0], p[1], z + 0.08, i * 1.0, 1.0) @ I.sc(0.85 * (0.5 + 0.5 * glut), 0.85 * (0.5 + 0.5 * glut), 0.9 * fl), lit=0.0)
            R.draw(self.m_schein, I.place(p[0], p[1], z + 0.07, 0.0, 5.6 + 0.4 * fl), alpha=0.014 * glut, lit=0.0, depth_write=False)
    def _voegel(self, ta, art):
        R = self.R; cx, cy, hh, rad = {"tag": (640.0, 60.0, 34.0, 70.0), "nebel": (330.0, 10.0, 26.0, 60.0), "angriff": (-330.0, 60.0, 48.0, 80.0), "danach": (150.0, 20.0, 30.0, 90.0)}[art]; a0, rr, dz, fz_, sp = self.vP; n = len(a0)
        a = a0 + 0.30 * ta * sp; x = cx + rad * rr * np.cos(a); y = cy + rad * rr * np.sin(a) * 0.8; z = hz(cx, cy) + hh + dz + 2.0 * np.sin(ta * 0.7 + fz_); k = np.round((a + math.pi / 2) / (math.pi / 4)).astype(int) % 8; auf_ = np.sin(ta * 9.0 + fz_) > 0
        for kk in range(8):
            for f in (0, 1):
                m = (k == kk) & (auf_ == (f == 0))
                if m.any(): R.draw(R.instances(self.vog[kk][f], np.concatenate([np.stack([x[m], y[m], z[m], np.full(m.sum(), 1.5)], 1), np.ones((m.sum(), 3))], 1)))
    def _kaminrauch(self, ta, tg, k):
        R = self.R; K = [p for p in self.kamine if (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2 < 600.0 ** 2][::2][:26]
        for i, p in enumerate(K):
            for j in range(5): u = (ta * 0.14 + j / 5.0 + i * 0.13) % 1.0; R.draw(self.m_rauch, I.place(p[0] + 5.0 * u * u * 3, p[1] + 2.0 * u * u * 3, p[2] + 0.5 + 8.0 * u, 0.0, 0.4 + 2.2 * u), alpha=0.26 * (1 - u) * k, depth_write=False)
    def _leuchtspur(self, ta):
        """Feuer von Muehle und Tabakfeld: kurze Leuchtstriche, die die Bahn entlanglaufen, und Erdspritzer, wo sie einschlagen (keine durchgehenden Linien)."""
        R = self.R
        if not hasattr(self, "spur"):
            r = np.random.default_rng(8); self.spur = []; self.spz = []
            for i in range(40):
                # Runde 17 (Nutzer T2 1:00: „viele Schuesse gehen viel zu hoch ueber die Ziele“): Ziel ist jetzt der Streifen, in dem die Bayern aus dem Nebel kommen
                # (raus_nebel: x −112..−45, y −20..118), auf Koerperhoehe oder knapp davor in den Boden – vorher endeten die Bahnen 250–400 m weiter hinter der Kuppe
                # und standen darum hoch ueber den Angreifern. Zwei Drittel von den liegenden Schuetzen im Tabakfeld (0,3 m), ein Drittel MG aus der unteren Muehlenluke.
                a = self.luken[1] if i % 3 == 1 else p3(TABAK[2] - 1.0, TABAK[1] + r.uniform(5, 85), 0.3); x, y = r.uniform(-108.0, -48.0), r.uniform(-15.0, 112.0); e = (x, y, hz(x, y) + r.uniform(0.15, 1.3)); self.spur.append(R.lines(np.array([a, e]))); self.spz.append((x, y, hz(x, y) + 0.05))
        for i in range(40):
            u = (ta * 1.6 + hsh(i, 2.0) * 7.0) % 2.4                                                                       # 0..1 Flug (0,62 s), danach Pause
            if u < 1.0: R.line(self.spur[i], (1.0, 0.62, 0.40), 1.1, alpha=0.75, emis=2.2, frm=max(0.0, u - 0.035), to=u)
            elif u < 1.55:
                v = (u - 1.0) / 0.55; e = self.spz[i]
                for j in range(3): R.draw(self.m_rauch, I.place(e[0] + 0.25 * j * v * math.cos(i + 2.1 * j), e[1] + 0.25 * j * v * math.sin(i + 2.1 * j), e[2] + (0.9 + 0.3 * j) * v * (1.3 - v), 0.0, 0.10 + 0.32 * v), alpha=0.55 * (1 - v), depth_write=False, tint=(0.36, 0.28, 0.20, 0.9))
    def _laternen(self, ta):
        L = []
        for (a, b, off) in self.sani_e:
            d = 0.85 * (ta - 449.6 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; w = math.atan2(b[1] - a[1], b[0] - a[0]); L.append((x + 0.25 * math.cos(w) + 0.27 * math.sin(w), y + 0.25 * math.sin(w) - 0.27 * math.cos(w), hz(x, y) + 0.62))
        k = self.kniender; L.append((k[0] + 1.25, k[1] + 0.75, hz(*k) + 0.22))
        for (a, b, off) in self.sani: d = 0.8 * (ta - 449.6 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; w = math.atan2(b[1] - a[1], b[0] - a[0]); L.append((x + 1.55 * math.cos(w) - 0.36 * math.sin(w), y + 1.55 * math.sin(w) + 0.36 * math.cos(w), hz(x, y) + 0.62))
        return L
    def _sanitaeter(self, ta):
        R = self.R
        for (a, b, off) in self.sani:
            d = 0.8 * (ta - 449.6 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; R.draw(self.m_trage[int(min(d, L_) / 1.55 * self.NT) % self.NT], I.place(x, y, hz(x, y), math.atan2(b[1] - a[1], b[0] - a[0])))
        for (a, b, off) in self.sani_e:
            d = 0.85 * (ta - 449.6 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; R.draw(self.m_sani[int(min(d, L_) / 1.55 * self.NT) % self.NT], I.place(x, y, hz(x, y), math.atan2(b[1] - a[1], b[0] - a[0])))
        k = self.kniender; R.draw(self.m_sani_k, I.place(k[0], k[1], hz(*k), 2.2))
        for p in self._laternen(ta): R.draw(self.m_laterne, I.place(p[0], p[1], p[2], 0.0, 0.34 if self._cam.dist > 40 else 0.16), lit=0.0)

    # -------------------------------------------------------------------------------------------- Runde 16: Leben zwischen Huegel und Mulde, Tiefe im Nebel
    BRAND16 = ((112.0, -158.0), (42.0, 150.0), (196.0, -300.0))                                                       # brennende Hoefe in der Mulde am 29.10. (Hofstellen aus _welt)
    def _r16(self):
        """Runde 16 (Leiter, Durchsicht R15, Video 6:52 = 412 s: „Pappelalleen ueber leeren Feldern“): stille Spuren des Landes zwischen Huegel und Mulde, nur im Streifen
        x 258..322 m, in dem nie Mengenfiguren gehen oder liegen (hintere Gruppe x >= 327, Wellen vorn x <= 252, Pickelhauben x >= 377): Strohmieten, zwei Ruebenmieten
        (Ende Oktober Zuckerrueben-Ernte in Flandern), ein stehen gelassener zweiraedriger Bauernkarren mit aufliegender Deichsel, einige alte Granattrichter der Kaempfe
        seit dem 21.10. ANNAHMEN: Art und Orte gesetzt (ortsueblich), nicht belegt. Eigener Zufallsstrom und eigenes Netz – die Welt von Runde 15 bleibt unveraendert."""
        R = self.R; rs = np.random.default_rng(1610); g = Geo(); self.m_r16 = None
        for (x, y, s_) in ((284.0, 47.0, 1.0), (271.0, -66.0, 0.9), (318.0, -96.0, 1.05), (347.0, -121.0, 0.95), (298.0, -142.0, 0.85), (306.0, 104.0, 0.9)):        # Strohmieten mit Stange
            z = hz(x, y); c = np.array((0.55, 0.47, 0.27)) * rs.uniform(0.86, 1.0)
            g.revolve([(0.0, 0.0), (2.4 * s_, 0.0), (2.55 * s_, 1.9 * s_), (2.15 * s_, 2.7 * s_), (1.2 * s_, 3.6 * s_), (0.3 * s_, 4.15 * s_), (0.0, 4.25 * s_)], 12, c, 0.0, (x, y, z - 0.15))
            I.limb(g, (x, y, z + 4.0 * s_), (x + 0.05, y, z + 4.9 * s_), 0.06, 0.045, (0.30, 0.24, 0.17), 5)
        for (x, y, w) in ((264.0, 22.0, 1.62), (334.0, -84.0, 0.10)):                                                    # Ruebenmieten: lange, flache, mit Stroh und Erde gedeckte Haufen
            z = hz(x, y); b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.33, 0.28, 0.20)) * rs.uniform(0.92, 1.05), 0.0, 14, 7); I.add(g, b, I.tr(x, y, z - 0.35) @ I.rz(w) @ I.sc(6.5, 1.3, 1.45))
            c = Geo(); c.sphere((0, 0, 0), 1.0, (0.50, 0.43, 0.25), 0.0, 12, 5); I.add(g, c, I.tr(x, y, z + 0.92) @ I.rz(w) @ I.sc(5.6, 0.32, 0.22))   # Strohfirst
        x, y = 306.0, sy(306.0) - 21.0; z = hz(x, y); M = I.tr(x, y, z) @ I.rz(2.2)                                     # Bauernkarren: Achse 0,75 m, Kasten vornueber, Deichsel am Boden
        k = Geo(); k.box((-1.15, -0.62, 0.0), (0.95, 0.62, 0.08), (0.34, 0.25, 0.16)); k.box((-1.15, -0.66, 0.0), (0.95, -0.60, 0.52), (0.36, 0.27, 0.17)); k.box((-1.15, 0.60, 0.0), (0.95, 0.66, 0.52), (0.36, 0.27, 0.17))
        k.box((-1.21, -0.66, 0.0), (-1.15, 0.66, 0.45), (0.33, 0.24, 0.16)); k.box((0.95, -0.66, 0.0), (1.01, 0.66, 0.52), (0.33, 0.24, 0.16))
        for sd in (-1, 1): I.limb(k, (0.9, sd * 0.42, 0.05), (3.1, sd * 0.38, 0.05), 0.05, 0.04, (0.32, 0.24, 0.15), 5)
        I.add(g, k, M @ I.tr(0.0, 0.0, 0.80) @ I.ry(0.33))
        w = Geo(); w.revolve([(0.08, -0.05), (0.72, -0.05), (0.76, 0.0), (0.72, 0.05), (0.08, 0.05)], 16, (0.27, 0.20, 0.13)); w.revolve([(0.0, -0.09), (0.12, -0.09), (0.12, 0.09), (0.0, 0.09)], 8, (0.22, 0.17, 0.12))
        for sd in (-1, 1): I.add(g, w, M @ I.tr(0.0, sd * 0.80, 0.76) @ I.rx(math.pi / 2))
        I.limb(g, tuple((M @ np.array((0.0, -0.80, 0.76, 1.0)))[:3]), tuple((M @ np.array((0.0, 0.80, 0.76, 1.0)))[:3]), 0.04, 0.04, (0.22, 0.17, 0.12), 5)
        for (cx, cy, rr) in ((262.0, 18.0, 1.5), (289.0, 62.0, 1.9), (316.0, -88.0, 1.3), (300.0, 4.0, 1.2), (268.0, -96.0, 1.7), (311.0, 122.0, 1.4)):   # alte Granattrichter: Erdwall als Ring
            zc = hz(cx, cy)
            for j in range(10): a_ = j * 2 * math.pi / 10; b_ = a_ + 2 * math.pi / 10 + 0.15; I.limb(g, (cx + rr * math.cos(a_), cy + rr * math.sin(a_), zc - 0.04), (cx + rr * math.cos(b_), cy + rr * math.sin(b_), zc - 0.04), 0.17, 0.17, (0.33, 0.27, 0.19), 6)
        self.m_r16 = R.mesh(g)
        self.r16_bank = np.stack([rs.uniform(0, 90, 18), rs.uniform(0, 90, 18), rs.uniform(12.0, 20.0, 18), rs.uniform(0.3, 1.2, 18)], 1)   # dunkle Nebelbaenke: Ort im 90-m-Raster, Radius, Hoehe
        self.r16_mf = np.stack([rs.uniform(190.0, 300.0, 40), rs.uniform(-95.0, 95.0, 40), rs.uniform(1.1, 2.4, 40), rs.uniform(0.0, 9.0, 40), rs.uniform(427.9, 431.0, 40)], 1)   # Feuerschein hinter der Kuppe: x, y, Periode, Phase, Beginn
    def _r16_brand(self, ta, cam, meer):
        """Brennende Hoefe in der Mulde (ANNAHME: Gehoefte um Geluveld brannten nach den Kaempfen seit dem 21.10.; diese drei gesetzt): duenne, langsam steigende Rauchsaeule
        (weiche Scheiben, Farbe und Deckung mit dem Dunst verrechnet) und ein warmer Schein am Boden, den die Nebeldecke daempft. Ruhig: ein Zyklus ~33 s, nichts springt."""
        R = self.R; e = np.asarray(cam.eye, float); B = self.plakat(cam); fd = self._fd; fo = np.array(R.env["fogCol"])
        for i, (x, y) in enumerate(self.BRAND16):
            z = hz(x, y); d0 = float(np.linalg.norm(e - (x, y, z)))
            if d0 > 1400.0: continue
            for j in range(12):
                u = (ta * 0.030 + j / 12.0 + 0.37 * i) % 1.0; px, py, pz = x - 20.0 * u - 34.0 * u * u, y - 12.0 * u - 10.0 * u * u, z + 5.0 + 66.0 * u; rr = 4.0 + 30.0 * u
                d = float(np.linalg.norm(e - (px, py, pz))); v = math.exp(-d * fd); a = 0.08 * math.sin(math.pi * u) ** 0.8 * v * (1.0 - 0.4 * u)   # Pruefung 420 s: Saeule wirkte von oben dunkel wie eine Windhose -> heller, breiter, oben auslaufend
                if a > 0.003: c = np.array((0.54, 0.53, 0.52)) * v + fo * (1.0 - v); R.draw(self.m_dunst, I.tr(px, py, pz) @ B @ I.sc(rr, rr, rr), alpha=a, lit=0.0, depth_write=False, tint=(*np.clip(c, 0, 1), 1.0))
            fl = 0.92 + 0.05 * math.sin(ta * 1.7 + 2.0 * i) + 0.03 * math.sin(ta * 3.1 + i); v = math.exp(-d0 * fd * 0.22)
            glanz(self.R, e, (x, y, z + 3.0), 12.0 + 0.03 * d0, 0.22 * v * fl, (1.0, 0.58, 0.28), 1.5, 2.6)
    def _bank(self, e, p, r, fl, alpha, col):
        """Flache, weiche Nebelbank (Runde 16): glatte Scheibe ohne Stufen wie glanz(), aber unbeleuchtet in Dunstfarbe (kein Leuchten), senkrecht auf fl gestaucht."""
        p = np.asarray(p, float); n0 = e - p; d = float(np.linalg.norm(n0)); n0 /= d; q = round(min(0.6, r / d) / 0.02) * 0.02
        up = np.array((0.0, 0.0, 1.0)); u1 = np.cross(up, n0); u1 /= np.linalg.norm(u1); u2 = np.cross(n0, u1)
        M = np.eye(4); M[:3, 0] = u1 * r; M[:3, 1] = u2 * r * fl; M[:3, 2] = n0 * r; M[:3, 3] = p
        self.R.draw(_glanz_netz(self.R, col, 0.0, q, 1.5), M, alpha=min(0.99, alpha), lit=0.0, depth_write=False)
    def _r16_tiefe(self, ta, cam, k, fo):
        """Staffelung im Nebel (Runde 16, Leiter: 396–440 s „sehr grau und eintoenig“): (1) dunklere Nebelbaenke in mittlerer Ferne (14–70 m, ortsfest, weich) – Nahes bleibt
        davor, Fernes liegt dahinter: hell–dunkel–hell; (2) der warme Schein der brennenden Hoefe, im dichten Nebel nur als breiter, schwacher Hof (Sinnbild); (3) ab T_AUF
        Muendungsfeuer vorn: das Feuer selbst liegt hinter der Kuppe, zu sehen ist nur sein kurzer, weicher Schein im Nebel darueber (wer schiesst, bleibt unsichtbar). Kein Blut."""
        R = self.R; e = np.asarray(cam.eye, float); B = self.plakat(cam); fd = self._fd; Bk = self.r16_bank; dk = (*np.clip(np.asarray(fo) * 0.62 + np.array((0.0, 0.01, 0.03)), 0, 1), 1.0)
        dn = float(np.clip(0.022 / max(fd, 1e-4), 0.0, 1.0))                                                               # dichter Nebel (Sicht < 40 m): kaum dunkle Baenke, nur hellere Ferne
        gx = np.floor((e[0] - Bk[:, 0]) / 90.0 + 0.5) * 90.0 + Bk[:, 0]; yy = Bk[:, 1] - 0.45 * ta; gy = np.floor((e[1] - yy) / 90.0 + 0.5) * 90.0 + yy
        for i in range(len(Bk)):
            px, py = float(gx[i]), float(gy[i]); d = math.hypot(px - e[0], py - e[1])
            if d < 20.0 or d > 85.0: continue
            w_ = sst(32.0, 52.0, d); a = k * (0.065 + 0.02 * w_) * min(1.0, (d - 20.0) / 10.0) * min(1.0, (85.0 - d) / 15.0); r = Bk[i, 2]                     # nah: dunkler, fern: heller als der Dunst
            c = (np.asarray(dk[:3]) * dn + np.asarray(fo) * (1.0 - dn)) * (1.0 - w_) + np.clip(np.asarray(fo) * 1.14 + 0.02, 0, 1) * w_; c = tuple(float(round(v_ * 32.0) / 32.0) for v_ in c)   # Farbe gerastert: Netz-Cache klein
            if a > 0.002: self._bank(e, (px, py, hz(px, py) + Bk[i, 3]), r, 0.20, a, c)
        for i, (x, y) in enumerate(self.BRAND16):
            z = hz(x, y); d = float(np.linalg.norm(e - (x, y, z)))
            fl = 0.90 + 0.06 * math.sin(ta * 1.3 + 2.0 * i) + 0.04 * math.sin(ta * 2.9 + i); glanz(R, e, (x, y, z + 2.0), 10.0 + 0.08 * d, k * 0.24 * math.exp(-d * fd * 0.045) * fl, (1.0, 0.60, 0.30), 1.4, 2.4)
        if ta > T_AUF:
            for (x, y, P, ph, t0) in self.r16_mf:
                if ta < t0: continue
                u = (ta + ph) % P
                if u > 0.30: continue
                b = math.exp(-u / 0.12); z = hz(x, y) + 6.0 + 2.0 * hsh(x, y); d = float(np.linalg.norm(e - (x, y, z))); a = k * 0.32 * b * math.exp(-d * fd * 0.08) * min(1.0, (ta - t0) / 0.8)
                if a > 0.004: glanz(R, e, (x, y, z), 8.0 + 0.05 * d, a, (1.0, 0.68, 0.40), 1.5, 2.6)   # das Feuer selbst bleibt hinter der Kuppe; man sieht nur den Schein im Nebel darueber

    # -------------------------------------------------------------------------------------------- Orte der Nahaufnahmen: feiner Boden
    def _orte(self):
        """Orte, an denen die Kamera auf Augenhoehe kommt (x, y, Radius ohne Mengenfiguren), und feiner Boden dort."""
        F = self.feuer; c = np.array(((LAGER[0] + LAGER[2]) / 2, (LAGER[1] + LAGER[3]) / 2)); i = int(np.argmin(np.hypot(*(F - (c + (-18.0, -22.0))).T)))
        bx, by = self.briten[28:32].mean(0); self.MO = dict(lager=(F[i, 0], F[i, 1], 5.2), tabak=(float(bx), float(by), 5.0), graeber=(GRAB_X + 10.0, sy(GRAB_X + 10.0) + 4.0, 0.0))
        g = Geo()
        # Der Huegel, auf dem das Regiment liegt: ein zusammenhaengendes feines Bodenstueck (nasses Gras, Ackerfurchen, zertretene Stellen) statt einzelner Flecken
        X = np.arange(312.0, 418.01, 0.5); Y = np.arange(-52.0, 52.01, 0.5); XX, YY = np.meshgrid(X, Y); C0 = farbe(XX, YY); n1 = RS(XX, YY, 1.3, 81); n2 = RS(XX + 40, YY - 70, 0.55, 82); n3 = RS(XX - 90, YY + 15, 4.5, 83); n4 = RS(XX, YY, 34.0, 85)
        fu = np.sin(2 * np.pi * YY / 1.4 + 5.0 * RS(XX, YY, 9.0, 84)) * np.clip((n4 - 0.42) * 5.0, 0, 1); C = C0 * (1.0 + 0.20 * (n1 - 0.5) + 0.16 * (n2 - 0.5) + 0.075 * fu)[..., None]; m = (np.clip((n3 - 0.60) * 4.0, 0, 1) * 0.28)[..., None]
        C = C * (1 - m) + np.array((0.45, 0.42, 0.26)) * (0.92 + 0.16 * n2)[..., None] * m; f = sst(0.0, 8.0, np.minimum(np.minimum(XX - 312.0, 418.0 - XX), np.minimum(YY + 52.0, 52.0 - YY)))[..., None]; C = C0 * (1 - f) + C * f; P = np.stack([XX, YY, H(XX, YY) + 0.045], -1)
        qt(g, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3), np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3))
        A = self.hinten; rs = np.random.default_rng(9)                                                                    # abgelegte Tornister hinter jeder sechsten Rotte
        for i in range(0, A.n, 6):
            x, y = float(A.x0[i]) + rs.uniform(2.3, 2.8), float(A.y[i]) + rs.uniform(-0.3, 0.3)
            if A.weg[i] or abs(y) > 48.0 or (384.0 < x < 398.0 and -14.0 < y < 9.0) or (370.0 < x < 402.0 and abs(y + 6.5) < 4.2): continue   # Pruefrunde: nicht auf den Wegen/Haltepunkten der Pickelhauben vor der Kamera (i_nah.PK, y -8,6..-4,8; Bein stand im Tornister)
            b = Geo(); b.box((-0.15, -0.17, 0.0), (0.15, 0.17, 0.14), (0.42, 0.33, 0.22)); b.box((-0.18, -0.20, 0.14), (0.18, 0.20, 0.20), (0.36, 0.38, 0.40)); I.add(g, b, self._boden(x, y, rs.uniform(0, 6.28), 0.05))
        for k, y in enumerate((-64.0, -47.0, -31.0, -17.0, 9.0, 24.0, 41.0, 58.0)):                                       # Kopfweiden auf der Kuppe (Schemen im Dunst)
            x = 304.0 + 6.0 * math.sin(k * 1.9); z = hz(x, y); hh = 2.2 + 0.5 * math.sin(k * 2.7); I.limb(g, (x, y, z - 0.1), (x + 0.15, y, z + hh), 0.30, 0.25, (0.30, 0.25, 0.18), 7)
            b = Geo(); b.sphere((0, 0, 0), 1.0, (0.47, 0.47, 0.23), 0.0, 8, 5); I.add(g, b, I.tr(x + 0.15, y, z + hh + 0.9) @ I.sc(1.6, 1.7, 1.15))
            for j in range(9): a = j * 0.7 + k; I.limb(g, (x + 0.15, y, z + hh + 0.5), (x + 0.15 + 1.9 * math.cos(a), y + 1.9 * math.sin(a), z + hh + 2.3 + 0.5 * math.sin(j * 2.3)), 0.035, 0.012, (0.26, 0.22, 0.16), 4)   # Ruten
        # Zaunpfaehle mit Draht und ein Heuschober hinter dem Huegel: Schemen, die im Dunst gestaffelt verschwinden (ANGENOMMEN)
        for k in range(26): y = -50.0 + 4.0 * k; x = 365.0 + 0.5 * math.sin(k * 1.7); z = hz(x, y); I.limb(g, (x, y, z - 0.1), (x + 0.04 * math.sin(k * 3.0), y, z + 1.25), 0.05, 0.04, (0.27, 0.22, 0.16), 5)
        for dz_ in (0.55, 1.05): Pz = np.array([(365.0 + 0.5 * math.sin(k * 1.7), -50.0 + 4.0 * k, hz(365.0, -50.0 + 4.0 * k) + dz_) for k in range(26)]); [I.limb(g, Pz[k], Pz[k + 1], 0.007, 0.007, (0.20, 0.19, 0.18), 3) for k in range(25)]
        for (x, y, rr) in ((399.5, -25.0, 2.6), (400.0, 30.0, 2.2), (398.0, 2.0, 1.5)): z = hz(x, y); b = Geo(); b.revolve([(0.0, 0.0), (rr, 0.0), (rr * 1.05, rr * 0.55), (rr * 0.6, rr * 1.15), (0.02, rr * 1.5)], 12, (0.50, 0.44, 0.27)); I.add(g, b, I.tr(x, y, z - 0.05))
        for (x, y, _) in list(self.MO.values())[:2]:
            X = np.arange(x - 12.0, x + 12.01, 0.4); Y = np.arange(y - 12.0, y + 12.01, 0.4); XX, YY = np.meshgrid(X, Y); C0 = farbe(XX, YY); n1 = RS(XX, YY, 1.3, 81); n2 = RS(XX + 40, YY - 70, 0.55, 82); n3 = RS(XX - 90, YY + 15, 4.5, 83)
            C = C0 * (1.0 + 0.22 * (n1 - 0.5) + 0.18 * (n2 - 0.5))[..., None]; m = (np.clip((n3 - 0.56) * 4.0, 0, 1) * 0.5)[..., None]; C = C * (1 - m) + np.array((0.45, 0.42, 0.26)) * (0.92 + 0.16 * n2)[..., None] * m
            f = sst(12.0, 6.5, np.hypot(XX - x, YY - y))[..., None]; C = C0 * (1 - f) + C * f; P = np.stack([XX, YY, H(XX, YY) + 0.045], -1); d = np.hypot(XX - x, YY - y); ok = (np.stack([d[:-1, :-1], d[:-1, 1:], d[1:, 1:], d[1:, :-1]], 2).max(2) < 12.0).reshape(-1)
            qt(g, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)[ok], np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)[ok])
        tx, ty, _ = self.MO["tabak"]; I.add(g, gestell(self.r), I.tr(tx - 4.6, ty - 17.0, hz(tx - 4.6, ty - 17.0) - 0.05) @ I.rz(math.pi / 2)); rs = np.random.default_rng(5)
        for k in range(44):                                                                                               # Tabakstauden (Ende Oktober: abgeerntete Strunken, einzelne welke Blaetter – ANGENOMMEN)
            x, y = tx + rs.uniform(-9.0, 2.2), ty + rs.uniform(-11.0, 11.0)
            if np.hypot(self.briten[:, 0] - x + 0.5, self.briten[:, 1] - y).min() < 1.0 or x > tx - 1.3 or math.hypot(x - tx + 4.3, y - ty - 7.4) < 2.2: continue
            z = hz(x, y); hh = rs.uniform(0.7, 1.3); I.limb(g, (x, y, z), (x, y, z + hh), 0.03, 0.02, (0.36, 0.36, 0.18), 5)
            for j in range(5): a = j * 2.4 + k; zz = z + hh * (0.25 + 0.15 * j); b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.40, 0.40, 0.17)) * rs.uniform(0.8, 1.15) if j < 3 else (0.50, 0.42, 0.18), 0.0, 6, 3); I.add(g, b, I.tr(x + 0.22 * math.cos(a), y + 0.22 * math.sin(a), zz) @ I.rz(a) @ I.ry(0.6) @ I.sc(0.19, 0.08, 0.02))
        if drei.LOOK:                                                                                                     # Runde 7f: Grasbueschel, Stoppelreihen und Maulwurfshuegel auf dem Huegel und am Rastplatz (der Boden war vorn eine glatte Flaeche)
            rs = np.random.default_rng(71); cx_, cy_, _ = self.MO["lager"]
            def bueschel(x, y, k=1.0):
                z = hz(x, y); c = np.array((0.36, 0.41, 0.23)) * rs.uniform(0.92, 1.14) if rs.random() < 0.7 else np.array((0.47, 0.45, 0.27)) * rs.uniform(0.92, 1.1)
                for j in range(3):
                    a_ = rs.uniform(0, 6.28); r_ = rs.uniform(0.0, 0.16) * k; hh = rs.uniform(0.07, 0.15) * k; b = Geo(); b.revolve([(0.15 * k, 0.0), (0.13 * k, hh * 0.5), (0.07 * k, hh * 0.9), (0.004, hh)], 6, c * (0.95 + 0.07 * j)); I.add(g, b, I.tr(x + r_ * math.cos(a_), y + r_ * math.sin(a_), z - 0.02) @ I.rz(a_) @ I.ry(rs.uniform(-0.25, 0.25)))
            for _ in range(5200):
                x, y = rs.uniform(314.0, 416.0), rs.uniform(-50.0, 50.0)
                if float(RS(np.array([x]), np.array([y]), 11.0, 91)[0]) < 0.38: continue
                bueschel(x, y, rs.uniform(0.45, 0.95))
            for _ in range(520):
                a_ = rs.uniform(0, 6.28); r_ = 11.5 * math.sqrt(rs.random()); x, y = cx_ + r_ * math.cos(a_), cy_ + r_ * math.sin(a_)
                if np.hypot(self.feuer[:, 0] - x, self.feuer[:, 1] - y).min() > 1.6: bueschel(x, y, rs.uniform(0.45, 0.9))
            for _ in range(26):                                                                                           # Maulwurfshuegel (dunkle, nasse Erde)
                x, y = rs.uniform(316.0, 414.0), rs.uniform(-48.0, 48.0); rr = rs.uniform(0.22, 0.40); b = Geo(); b.revolve([(rr, 0.0), (rr * 0.7, rr * 0.38), (0.01, rr * 0.5)], 8, np.array((0.26, 0.21, 0.15)) * rs.uniform(0.9, 1.1)); I.add(g, b, I.tr(x, y, hz(x, y) - 0.02))
        self.m_nah = self.R.mesh(g)
    def _boden(self, x, y, ang, dz=0.0):
        """Matrix: Figur am Ort, dem Hang in Blickrichtung angepasst (Liegende schweben sonst an einem Ende)."""
        c, s = math.cos(ang), math.sin(ang); st = float(H(x + c, y + s) - H(x - c, y - s)) / 2.0; return I.place(x, y, hz(x, y) + dz, ang) @ I.ry(-math.atan(st))

def _stab(a, b, r, col): g = Geo(); I.limb(g, a, b, r, r * 0.7, col, 5); return g
def wenzl_gesicht(g, angst=0.0, mund=0.0):
    """Josef Wenzl, die Hauptfigur – in jeder Szene gleich (Vorgabe Runde 3, Masse wie e_nah.wenzl_kopf): heller Augapfel mit dunkler Pupille, helle Brauen, kleine Nase,
    angedeuteter Mund, strohblondes Haar mit einer Straehne vorn rechts unter dem Muetzenrand; KEINE Wangenscheiben. angst 0..1: die Brauen stellen sich innen hoch,
    die Augen werden groesser; mund 0..1: der Mund steht offen. Das Gesicht wird hier selbst gebaut (lechfeld.gesicht, Spielart 2), damit es reagieren kann."""
    import kopf
    if kopf.OHNE: return LF.gesicht(g, art=2, haar=front.WENZL_HAAR)                             # Runde 7e: Koepfe ohne Gesicht gelten auch hier (keine Augen, keine Straehne)
    hr = g.hr; e = Geo(); haut = np.array(I.SKIN, float); ab = 0.33 + 0.025 * math.sin(2 * 2.399 * 2.3); bl = np.array(front.WENZL_HAAR, float); br = bl * 0.9; v = lambda k: math.sin(2 * 2.399 * (k + 1.3)); au = 1.0 + 0.16 * angst
    for sd in (1, -1):
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.93, 0.93, 0.90), 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.888, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.050, hr * 0.105, hr * 0.085 * au))
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.16, 0.22, 0.30), 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.912, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.034, hr * 0.050, hr * 0.058))
        k = 0.05 * v(3); zi = hr * (0.245 + k + 0.085 * angst); za = hr * (0.235 - k - 0.02 * angst); I.limb(e, (hr * 0.915, sd * hr * (ab - 0.13), zi), (hr * 0.875, sd * hr * (ab + 0.14), za), hr * 0.024, hr * 0.018, br, 5)
        o_ = Geo(); o_.sphere((0, 0, 0), 1.0, haut * 0.96, 0.0, 6, 5); I.add(e, o_, I.tr(hr * 0.02, sd * hr * 0.97, hr * 0.02) @ I.sc(hr * 0.10, hr * 0.05, hr * 0.15))
    nl = 0.26 + 0.04 * v(4); I.limb(e, (hr * 0.93, 0, hr * 0.13), (hr * 1.035, 0, hr * (0.13 - nl)), hr * 0.045, hr * 0.068, haut * 0.95, 6)
    mw = (0.17 + 0.03 * v(5)) * (1.0 - 0.30 * mund); I.limb(e, (hr * 0.905, -hr * mw, hr * -0.44), (hr * 0.905, hr * mw, hr * -0.44), hr * 0.022, hr * 0.022, (0.50, 0.28, 0.24), 5)
    if mund > 0.02: a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.20, 0.09, 0.08), 0.0, 8, 5); I.add(e, a_, I.tr(hr * 0.915, 0, hr * (-0.44 - 0.045 * mund)) @ I.sc(hr * 0.03, hr * mw * 0.85, hr * 0.075 * mund))
    for k, (y_, z_, w_) in enumerate(((-0.50, 0.23, 0.0), (-0.36, 0.26, 0.25), (-0.63, 0.20, -0.25))):
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, bl * (1.0 - 0.06 * k), 0.0, 8, 5); I.add(e, a_, I.tr(hr * (0.80 if k else 0.83), hr * y_, hr * z_) @ I.rx(w_) @ I.sc(hr * 0.13, hr * 0.105, hr * 0.17))
    I.add(g, e, g.Hd); return g
def nah(kopf="muetze", art=1, wenzl=False, bart=None, rucksack=True, haar=None, angst=0.0, mund=0.0, gewehr=None, **kw):
    """Ausgearbeitete Figur (innen.figur + lechfeld.gesicht mit FESTER art): kopf = "muetze" (R.I.R. 16) | "pickel" (Helm mit schilfgruenem Ueberzug) | "brit" (khaki, Schirmmuetze) | "bar".
    Das Haar liegt UNTER der Muetze, die Oeffnung im Deckel ist geschlossen (volk.unter_muetze). wenzl=True: sein einheitliches Aussehen, 1,68 m (kleiner als die Nachbarn)."""
    if haar is not None: kw["hair"] = haar
    if kopf == "brit":
        kw.setdefault("h", 1.74); kw.setdefault("shoes", (0.20, 0.14, 0.09)); g = front.soldat(deutsch=False, muetze=False, nah=None, **kw); LF.gesicht(g, art, bart, haar=kw.get("hair", (0.24, 0.17, 0.10))); sc = g.s; d = Geo(); gurt = (0.66, 0.62, 0.46)
        ring = Geo(); ring.revolve([(0.204 * sc, 0.232 * sc), (0.210 * sc, 0.238 * sc), (0.210 * sc, 0.290 * sc), (0.204 * sc, 0.296 * sc)], 20, gurt); I.add(g, ring, g.T @ I.sc(0.70, 1, 1))
        for sd in (1, -1):
            d.box((-0.02 * sc, sd * 0.10 * sc, 0.30 * sc), (0.150 * sc, sd * 0.14 * sc, 0.575 * sc), gurt)
            for k_ in range(2): d.box(((0.120 - k_ * 0.02) * sc, sd * (0.05 + k_ * 0.06) * sc - 0.025 * sc, 0.225 * sc), ((0.172 - k_ * 0.026) * sc, sd * (0.05 + k_ * 0.06) * sc + 0.025 * sc, 0.31 * sc), gurt)
        if rucksack: d.box((-0.29 * sc, -0.15 * sc, 0.27 * sc), (-0.125 * sc, 0.15 * sc, 0.52 * sc), tuple(c * 0.9 for c in gurt))
        I.add(g, d, g.T); kopfzeug(g, g.Hd, "brit", r=g.hr, seg=18); return g
    if wenzl:
        kw["h"] = min(kw.get("h", 1.68), 1.68); kw.setdefault("shoes", (0.30, 0.20, 0.12)); g = front.soldat(muetze=False, wenzl=True, nah=None, **kw); wenzl_gesicht(g, angst, mund); g = LF.ausruestung(g, gewehr, rucksack, kopf == "muetze")
    else: g = LF.landser(gewehr, rucksack=rucksack, wenzl=False, nah=True, muetze=(kopf == "muetze"), art=art, bart=bart, **kw)
    if kopf == "muetze": volk.unter_muetze(g)
    if kopf == "pickel":
        hr = g.hr; c = np.array(UEBERZUG); m = Geo(); m.revolve([(hr * 1.05, hr * 0.34), (hr * 1.07, hr * 0.62), (hr * 0.97, hr * 0.92), (hr * 0.66, hr * 1.14), (hr * 0.28, hr * 1.25), (hr * 0.20, hr * 1.30)], 20, c)
        m.revolve([(hr * 0.26, hr * 1.24), (hr * 0.22, hr * 1.36), (hr * 0.10, hr * 1.46), (hr * 0.075, hr * 1.92), (0.0003, hr * 2.08)], 10, c * 1.05)
        for (dx, ry_, sx_) in ((1.02, 0.42, 0.50), (-1.00, -0.55, 0.62)): s_ = Geo(); s_.sphere((0, 0, 0), 1.0, c * 0.88, 0.0, 10, 4); I.add(m, s_, I.tr(hr * dx, 0, hr * 0.32) @ I.ry(ry_) @ I.sc(hr * sx_, hr * 0.80, hr * 0.07))
        m.box((hr * 1.04, -hr * 0.16, hr * 0.56), (hr * 1.09, hr * 0.16, hr * 0.80), (0.62, 0.16, 0.13)); I.add(g, m, g.Hd)                                    # rote Regimentsnummer auf dem Ueberzug (angedeutet)
    return g
def gewehr98(g, hl, hr_, M=None, lang=1.25, holz=(0.28, 0.18, 0.10)):
    """Gewehr durch die TATSAECHLICHEN Haende (rechte am Kolbenhals, linke am Vorderschaft), in g einfuegen. -> (Kolbenende, Muendung) in Weltkoordinaten."""
    hl = np.asarray(hl, float); hr_ = np.asarray(hr_, float); d = hl - hr_; d /= np.linalg.norm(d); a = hr_ - d * 0.34; b = a + d * lang; w = Geo()
    I.limb(w, a, a + d * 0.30, 0.032, 0.023, holz, 6); I.limb(w, a + d * 0.28, a + d * (lang - 0.30), 0.021, 0.017, holz, 6); I.limb(w, a + d * (lang - 0.34), b, 0.010, 0.009, (0.10, 0.10, 0.11), 5); I.limb(w, a + d * 0.36, a + d * 0.36 + np.array((0, -0.05, 0.0)), 0.008, 0.008, (0.10, 0.10, 0.11), 4)
    M = np.eye(4) if M is None else M; I.add(g, w, M); return (M @ np.append(a, 1.0))[:3], (M @ np.append(b, 1.0))[:3]
LIEG_N = np.array(((0.0, 0, 1.0, -0.9), (0, 1.0, 0, 0), (-1.0, 0, 0, 0.0), (0, 0, 0, 1.0)))
def liegend(kopf="muetze", art=1, ziel=True, kopf_hoch=0.0, turn=0.0, lade=0.0, rueck=0.0, tot=False, dz=0.17, **kw):
    """Ausgearbeitete Figur baeuchlings (Kopf nach +x, Bauch am Boden): Oberkoerper auf die Ellbogen gestuetzt. ziel = im Anschlag (Haende am Gewehr; .hl0/.hr0 = Griffpunkte
    fuer gewehr98, bleiben beim Repetieren (lade) am Gewehr); tot = liegt flach und still, Arme neben dem Koerper. Rueckgabe: fertig gedrehte Geo mit .hands in Liegekoordinaten."""
    hr0 = np.array((-0.105, -0.12, 1.585 - rueck)); hl0 = np.array((-0.105, -0.065, 1.80 - rueck))
    if tot: f = nah(kopf, art, rucksack=kw.pop("rucksack", True), lean=-0.03, nod=0.10, turn=0.9, reach=((0.10, 0.30, 1.52), (0.09, -0.33, 0.95)), pole=((0.6, 0.9, -0.2), (0.6, -0.9, 0.2)), **kw)
    elif ziel: f = nah(kopf, art, lean=-0.25, nod=-0.62 - kopf_hoch, turn=turn - 0.12, reach=(tuple(hl0), tuple(hr0 + lade * np.array((-0.06, -0.03, -0.02)))), pole=((1.0, 0.7, -0.5), (1.0, -0.8, -0.5)), **kw)
    else: f = nah(kopf, art, lean=-0.22, nod=-0.45 - kopf_hoch, turn=turn, reach=((0.06, 0.20, 1.62), (0.06, -0.20, 1.62)), pole=((1.0, 0.8, -0.6), (1.0, -0.8, -0.6)), **kw)
    Mz = LIEG_N.copy(); Mz[2, 3] = dz; o = Geo(); I.add(o, f, Mz); o.hands = [(Mz @ np.append(np.asarray(h_, float), 1.0))[:3] for h_ in f.hands]; o.hl0 = (Mz @ np.append(hl0, 1.0))[:3]; o.hr0 = (Mz @ np.append(hr0, 1.0))[:3]; o.s = f.s; return o
