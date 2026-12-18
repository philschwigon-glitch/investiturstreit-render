"""Muenchen, September/Oktober 1914: ein Schulhaus als Kaserne, im Hof das angetretene Regiment – fuer die Vogelperspektive mit Lupen.
BELEGT: Unterbringung des Regiments in Muenchner Schulen (die Kasernen waren voll); 3 000 Mann, 12 Kompanien; Wachstuchmuetzen mit grauem Ueberzug statt
Helmen; Verabschiedung durch Koenig Ludwig III. am 8. Oktober. Trambahn weiss-blau, Frauenkirche im Sueden.
ANGENOMMEN / SINNBILD: WELCHE Schule und ihr Grundriss, das Viertel (Blockrand-Mietshaeuser im Raster, nicht nach Stadtplan), dass alle 3 000 in EINEM Hof stehen
(sie lagen in mehreren Schulen), Podest, Zuschauer, Strohsackwagen, Feldkueche; Tageszeit (frueher Nachmittag) und Himmelsrichtung des Hofs. Ursprung = Hofmitte, Boden eben auf z = 0.
Himmelsrichtung: geografisch Norden liegt bei Weltazimut NORD (= -x); Kartenfluege mit nord=NORD. Das Regiment blickt nach -y (zum Podest), Wenzls Kompanie steht vorn in der Mitte."""
import math
import numpy as np
from drei import Geo
import innen as I
import front, heimat, bauten as B, lechfeld as LF, leben as LB, schwandorf as SW, stadtleben as SL, gemein, volk as V
NORD = -90.0

SX = (-315.0, -205.0, -95.0, 95.0, 205.0, 315.0); SY = (-291.0, -181.0, -71.0, 96.0, 206.0, 316.0)       # Strassenachsen (Raster); Hauptstrasse mit Trambahn = y -71
BREIT = 7.0; HAUPT = 9.5
def sm(a, b, x): x = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

def haustuer(h, xw, y, w=1.3, hh=2.5):
    """Runde 15: Haustuer der Mietshaeuser OHNE dicht gestapelte Flaechen (B.tuer legte Rahmen 4 cm, Blatt 6 cm vor die Wand und in den Sockel bei 5 cm –
    aus 100+ m Entfernung kaempften die Tiefenwerte, die Tuer flimmerte, Film 150 s). Jetzt: Gewaende als Kloetze 24 cm vor der Wand, Tuerblatt 20 cm vor der Wand
    (15 cm vor dem Sockel), Klinke als kleiner Klotz. Wand bei x = xw, Front zeigt nach -x."""
    g = 0.14; f0 = xw - 0.24; d = xw - 0.20
    h.box((f0, y - w / 2 - g, 0.0), (xw, y - w / 2, hh + g), B.STEIN); h.box((f0, y + w / 2, 0.0), (xw, y + w / 2 + g, hh + g), B.STEIN)
    h.box((f0, y - w / 2, hh), (xw, y + w / 2, hh + g), B.STEIN)
    h.quads([[(d, y + w / 2, 0.0), (d, y - w / 2, 0.0), (d, y - w / 2, hh), (d, y + w / 2, hh)]], B.HOLZ)
    h.box((d - 0.07, y - w / 2 + 0.12, 1.0), (d + 0.01, y - w / 2 + 0.22, 1.09), (0.75, 0.62, 0.25))
def mietshaus(r, L, d, hh, putz, rot, laden=False, licht=0.0):
    """Blockrandhaus, lokal: Strassenfront bei -x (Laenge L laengs y), First laengs y, Traufe zur Strasse; 4–5 Geschosse, Fensterachsen, Haustuer, Kamine."""
    h = Geo(); a, b = d / 2, L / 2; putz = np.asarray(putz, float); f = hh + 0.42 * d; h.box((-a, -b, 0.0), (a, b, hh), putz); h.box((-a - 0.05, -b - 0.02, 0.0), (a + 0.05, b + 0.02, 0.9), putz * 0.74); h.box((-a - 0.06, -b, hh - 0.5), (a + 0.06, b, hh - 0.25), putz * 1.08)
    for e, yy in ((-1, -b), (1, b)): h.tris([[(-a, yy, hh), (a, yy, hh), (0, yy, f)][::-e]], putz * 0.95)
    B.dach(h, a, b, hh, f, np.asarray(rot, float), ue=0.25); n = max(2, int(L / 2.7)); st = int((hh - 1.0) // 3.3); tk = int(r.integers(n))
    for sd in (-1, 1):
        for fl in range(st):
            for i in range(n):
                y = -b + (i + 0.5) * L / n
                if fl == 0 and sd < 0:
                    if i == tk: haustuer(h, -a, y); continue
                    if laden: h.quads([[(-a - 0.05, y + 0.95, 0.6), (-a - 0.05, y - 0.95, 0.6), (-a - 0.05, y - 0.95, 2.6), (-a - 0.05, y + 0.95, 2.6)]], B.GLAS); h.box((-a - 0.10, y - 1.1, 2.6), (-a - 0.03, y + 1.1, 2.9), (0.22, 0.18, 0.14)); continue
                B.fenster(h, sd * a, y, 1.5 + fl * 3.3, sd, 0, w=1.0, hh=1.75, licht=licht > 0 and r.random() < licht)
    for k in range(2 + int(L > 16)): B.kamin(h, r.uniform(-a * 0.5, a * 0.5), -b + L * (k + 0.5) / (2 + int(L > 16)), hh + 0.3 * (f - hh), f + 1.0)
    return h

def koenig(ph=None):
    """Koenig Ludwig III. (69 J.): gedrungen, weisser Vollbart, runde Brille, kahler Oberkopf, hellblauer Generalsrock mit Orden – nach den bekannten Bildnissen, vereinfacht.
    ph = Phase 0..1 seiner Ansprache (Runde 3: er spricht zu den Maennern und gestikuliert deutlich): die Rechte holt weit aus – von vor der Brust hinaus zur Truppe und
    hinauf –, die Linke begleitet tiefer, der Kopf wandert ueber die Front. Geste ANGENOMMEN (dass er sprach, ist belegt; wie, nicht)."""
    if ph is None: kw = dict(arms=((0.1, 0.2), (0.15, 0.3)))
    else:
        a = 2 * math.pi * ph; e = 0.5 - 0.5 * math.cos(a); e2 = 0.5 - 0.5 * math.cos(2 * a + 0.7)                  # Qualitaet: ruhige Redegeste – eine Hand ruht tief am Koerper, die andere oeffnet sich nach vorn zur Truppe und kehrt zurueck
        kw = dict(reach=((0.16 + 0.03 * e2, 0.24, 0.90 + 0.03 * e2), (0.36 + 0.14 * e + 0.03 * e2, -0.28 - 0.12 * e, 1.06 + 0.16 * e + 0.04 * e2)),
                                        turn=0.30 * math.sin(a + 0.4), nod=-0.03 + 0.05 * math.sin(2 * a + 1.0), lean=0.03 + 0.025 * math.sin(a + 0.6))
    kg = front._gesicht_nah(front.soldat(muetze=False, nah=None, coat=(0.36, 0.50, 0.72), legs=(0.14, 0.15, 0.20), h=1.66, hair=tuple(np.array(I.SKIN) * 1.0), style="kurz", **kw), False, 3); hr = kg.hr; ex = Geo(); w = (0.93, 0.93, 0.91); go = (0.70, 0.58, 0.25)   # festes Gesicht (sonst wechselte es je Phase)
    for (bx, by, bz, br) in ((0.55, 0.0, -0.62, 0.52), (0.50, 0.34, -0.50, 0.40), (0.50, -0.34, -0.50, 0.40), (0.62, 0.0, -0.95, 0.40), (0.30, 0.62, -0.25, 0.30), (0.30, -0.62, -0.25, 0.30), (0.80, 0.22, -0.33, 0.17), (0.80, -0.22, -0.33, 0.17),
                             (-0.62, 0.50, 0.0, 0.50), (-0.62, -0.50, 0.0, 0.50), (-0.85, 0.0, -0.05, 0.50), (-0.1, 0.86, 0.05, 0.30), (-0.1, -0.86, 0.05, 0.30)): ex.sphere((hr * bx, hr * by, hr * bz), hr * br, w, 0.0, 10, 7)
    for sd in (1, -1):
        n_ = 14; C_ = [(hr * 0.975, sd * hr * 0.36 + math.cos(a_) * hr * 0.19, hr * 0.10 + math.sin(a_) * hr * 0.19) for a_ in np.linspace(0, 2 * math.pi, n_, endpoint=False)]
        for k_ in range(n_): I.limb(ex, C_[k_], C_[(k_ + 1) % n_], hr * 0.022, hr * 0.022, go, 5)
        I.limb(ex, (hr * 0.95, sd * hr * 0.55, hr * 0.12), (hr * 0.2, sd * hr * 0.98, hr * 0.14), hr * 0.018, hr * 0.018, go, 5)
    I.limb(ex, (hr * 0.99, -hr * 0.17, hr * 0.12), (hr * 0.99, hr * 0.17, hr * 0.12), hr * 0.02, hr * 0.02, go, 5); I.add(kg, ex, kg.Hd)
    od = Geo(); s_ = kg.s; od.sphere((0.215 * s_, 0.07 * s_, 0.50 * s_), 0.03 * s_, (0.90, 0.78, 0.30), 0.3, 8, 6); od.sphere((0.21 * s_, 0.12 * s_, 0.46 * s_), 0.022 * s_, (0.92, 0.92, 0.95), 0.3, 8, 6); I.add(kg, od, kg.T)
    g = Geo(); I.add(g, kg, I.sc(1.12, 1.22, 1.0)); return g

def tram():
    """Muenchner Trambahn um 1914 (weiss-blau, offene Plattformen, Stangenstromabnehmer), Fahrtrichtung +x. Sinnbild."""
    g = Geo(); bl = (0.20, 0.36, 0.62); ws = (0.92, 0.91, 0.86); g.box((-4.4, -1.05, 0.45), (4.4, 1.05, 1.45), bl); g.box((-3.0, -1.08, 1.45), (3.0, 1.08, 2.75), ws); g.box((-4.6, -1.15, 2.75), (4.6, 1.15, 2.95), (0.78, 0.76, 0.70)); g.box((-3.2, -0.6, 2.95), (3.2, 0.6, 3.12), (0.70, 0.68, 0.62))
    for k in range(5):
        for sd in (-1, 1): g.box((-2.8 + k * 1.16, sd * 1.09 - 0.01, 1.6), (-1.9 + k * 1.16, sd * 1.09 + 0.01, 2.55), (0.30, 0.36, 0.42))
    for sx in (-4.3, 4.3):
        for sd in (-1, 1): I.limb(g, (sx, sd * 1.0, 1.45), (sx, sd * 1.0, 2.75), 0.035, 0.035, (0.25, 0.25, 0.26), 4)
    for sx in (-2.2, 2.2):
        for sd in (-1, 1): I.limb(g, (sx, sd * 0.72, 0.38), (sx, sd * 0.80, 0.38), 0.38, 0.38, (0.13, 0.13, 0.14), 10)
    I.limb(g, (0.0, 0.0, 3.1), (-3.4, 0.0, 5.4), 0.04, 0.03, (0.20, 0.20, 0.21), 4); I.put(g, SL.buerger(0), 3.7, 0.0, 0.62, 0.0); return g

class Muenchen:
    def __init__(self, R):
        self.R = R; r = self.r = np.random.default_rng(1916); g = Geo(); self.kam = []
        # ---------------------------------------------------------------- Boden: EIN Netz, Farben gehen weich ineinander ueber (Hof, Pflaster, Gehsteig, Hofgruen)
        st = 2.5; gk = np.arange(-450.0, 450.1, st); X, Y = np.meshgrid(gk, gk); n1 = front._rausch(X, Y, 14.0, 3); n2 = front._rausch(X, Y, 3.5, 5); n3 = front._rausch(X, Y, 46.0, 9)
        dx = np.min(np.abs(X[..., None] - np.array(SX)), -1); dy = np.min(np.abs(Y[..., None] - np.array(SY)), -1); dyh = np.abs(Y + 71.0)
        str_ = np.maximum(np.maximum(1 - sm(BREIT - 1.2, BREIT + 1.2, dx), 1 - sm(BREIT - 1.2, BREIT + 1.2, dy)), 1 - sm(HAUPT - 1.2, HAUPT + 1.2, dyh))
        fahr = np.maximum(np.maximum(1 - sm(BREIT - 4.2, BREIT - 2.2, dx), 1 - sm(BREIT - 4.2, BREIT - 2.2, dy)), 1 - sm(HAUPT - 4.4, HAUPT - 2.4, dyh))
        hof = (1 - sm(86.0, 89.0, np.abs(X))) * sm(-64.0, -61.0, Y) * (1 - sm(85.0, 88.0, Y)); gruen = (0.30 + 0.10 * n3)[..., None] * np.array((0.95, 1.12, 0.62)) + 0.06 * (n2[..., None] - 0.5)
        erde = np.array((0.47, 0.43, 0.36)) * (0.9 + 0.2 * n1[..., None]); C = erde * (1 - sm(0.45, 0.7, n3)[..., None]) + gruen * sm(0.45, 0.7, n3)[..., None]                        # Hinterhoefe: Erde und Gruen
        kies = np.array((0.66, 0.62, 0.53)) * (0.90 + 0.14 * n1[..., None] + 0.06 * n2[..., None]); tritt = np.array((0.58, 0.54, 0.47)) * (0.95 + 0.1 * n2[..., None])
        wt = (1 - sm(48.0, 60.0, np.abs(X))) * sm(-52.0, -44.0, Y) * (1 - sm(30.0, 40.0, Y)) * (0.55 + 0.45 * n1); kies = kies * (1 - wt[..., None]) + tritt * wt[..., None]                # festgetretener Antreteplatz
        C = C * (1 - hof[..., None]) + kies * hof[..., None]; steig = np.array((0.64, 0.62, 0.58)) * (0.95 + 0.08 * n2[..., None]); pfl = np.array((0.44, 0.42, 0.40)) * (0.90 + 0.14 * n1[..., None] + 0.08 * n2[..., None])
        C = C * (1 - str_[..., None]) + steig * str_[..., None]; C = C * (1 - fahr[..., None]) + pfl * fahr[..., None]
        dunst = sm(330.0, 445.0, np.maximum(np.abs(X), np.abs(Y)))[..., None]; fern = np.array((0.50, 0.50, 0.48)); C = C * (1 - dunst) + fern * dunst
        P = np.stack([X, Y, np.zeros_like(X)], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gb = Geo(); gb.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]])); F = 4000.0
        for (p, q, c_, d_) in (((-F, -F), (F, -F), (F, -450), (-F, -450)), ((-F, 450), (F, 450), (F, F), (-F, F)), ((-F, -450), (-450, -450), (-450, 450), (-F, 450)), ((450, -450), (F, -450), (F, 450), (450, 450))): gb.quads([[(*p, 0.0), (*q, 0.0), (*c_, 0.0), (*d_, 0.0)]], fern)
        self.m_boden = R.mesh(gb)
        for o_ in (-1.9, -0.5, 0.5, 1.9):                                                                                        # Tramgleise (zwei Gleise in der Hauptstrasse)
            g.box((-450.0, -71.0 + o_ * 1.0 - 0.06, 0.0), (450.0, -71.0 + o_ * 1.0 + 0.06, 0.035), (0.30, 0.30, 0.31))
        # ---------------------------------------------------------------- Schulhaus (Dreifluegelbau, nach Sueden offen), Mittelbau mit Uhrgiebel, Hofmauer mit Tor
        heimat.bau(g, 0.0, 56.0, 16.0, 118.0, 17.0, 90.0, (0.86, 0.80, 0.64), (0.46, 0.24, 0.18), stock=4, achsen=28); heimat.bau(g, -66.0, 20.0, 14.0, 58.0, 16.0, 0.0, (0.84, 0.78, 0.62), (0.44, 0.23, 0.17), stock=4, achsen=14); heimat.bau(g, 66.0, 20.0, 14.0, 58.0, 16.0, 0.0, (0.84, 0.78, 0.62), (0.44, 0.23, 0.17), stock=4, achsen=14)
        g.box((-9.0, 46.6, 0.0), (9.0, 48.2, 19.5), (0.88, 0.82, 0.66)); g.tris([[(-9.0, 46.6, 19.5), (9.0, 46.6, 19.5), (0.0, 46.6, 24.5)]], (0.88, 0.82, 0.66)); g.quads([[(-9.4, 46.3, 19.4), (0.0, 46.3, 24.8), (0.0, 48.6, 24.8), (-9.4, 48.6, 19.4)], [(0.0, 46.3, 24.8), (9.4, 46.3, 19.4), (9.4, 48.6, 19.4), (0.0, 48.6, 24.8)]], (0.44, 0.23, 0.17))
        uh = Geo(); uh.revolve([(0.0, 0.0), (1.3, 0.0), (1.3, 0.12), (0.0, 0.12)], 24, (0.94, 0.92, 0.84)); I.add(g, uh, I.tr(0.0, 46.5, 20.6) @ I.rx(math.pi / 2)); I.limb(g, (0.0, 46.34, 20.6), (0.0, 46.34, 21.5), 0.05, 0.04, (0.10, 0.10, 0.10), 4); I.limb(g, (0.0, 46.34, 20.6), (0.62, 46.34, 20.3), 0.05, 0.04, (0.10, 0.10, 0.10), 4)
        g.box((-2.0, 46.2, 0.0), (2.0, 46.6, 4.2), (0.74, 0.68, 0.56)); g.box((-1.3, 46.1, 0.0), (1.3, 46.25, 3.2), (0.28, 0.19, 0.12)); g.box((-3.2, 44.6, 0.0), (3.2, 46.2, 0.3), (0.62, 0.60, 0.56)); g.box((-2.8, 45.1, 0.3), (2.8, 46.2, 0.55), (0.62, 0.60, 0.56))
        for k in range(3):
            for x in np.arange(-7.0, 7.1, 3.5):
                if k == 0 and abs(x) < 3: continue
                B.fenster(g, float(x), 46.6, 1.6 + k * 4.0 + 4.0 * (k == 0) * 0, 0, -1, w=1.3, hh=2.3)
        heimat.schrift(g, "Volksschule", 1.0, (0.0, 46.15, 4.6), (1, 0, 0), (0, 0, 1), (0.16, 0.14, 0.13), font="LiberationSerif-Bold.ttf")
        gst = Geo(); gfe = Geo()
        for (x0, x1) in ((-86.0, -6.0), (6.0, 86.0)):
            g.box((x0, -61.6, 0.0), (x1, -61.1, 0.7), (0.70, 0.66, 0.58))
            for x in np.arange(x0, x1 + 0.1, 4.0): g.box((x - 0.3, -61.65, 0.0), (x + 0.3, -61.05, 2.3), (0.74, 0.69, 0.60)); g.box((x - 0.38, -61.72, 2.3), (x + 0.38, -60.98, 2.45), (0.52, 0.32, 0.26))
            for x in np.arange(x0 + 0.5, x1 - 0.4, 0.5): gst.box((x - 0.05, -61.40, 0.7), (x + 0.05, -61.30, 2.05), (0.16, 0.17, 0.18))                   # Eisengitter: eigene Netze, s. bild() (flimmerte aus der Ferne – Rueckmeldung zum Muster Runde 5)
            gfe.box((x0, -61.37, 0.7), (x1, -61.33, 1.9), (0.16, 0.17, 0.18))
            g.box((x0, -61.42, 1.9), (x1, -61.28, 2.0), (0.16, 0.17, 0.18))
        for (x, y) in [(sx * xx, yy) for sx in (-1, 1) for xx in (78.0,) for yy in np.arange(-52.0, -12.0, 9.0)] + [(float(x), 90.0) for x in np.arange(-80, 81, 16.0)]:                 # Kastanien an der Mauer und hinter dem Haus
            I.put(g, SW.laubbaum(r, 1.5), x, y, 0.0, r.uniform(0, 6.28))
        # ---------------------------------------------------------------- Blockraender: Mietshaeuser entlang aller Strassen (Schulblock ausgespart)
        putze = ((0.86, 0.80, 0.66), (0.80, 0.74, 0.62), (0.88, 0.84, 0.76), (0.78, 0.70, 0.56), (0.84, 0.76, 0.66), (0.74, 0.72, 0.66), (0.86, 0.72, 0.58)); rote = ((0.50, 0.26, 0.19), (0.44, 0.23, 0.18), (0.54, 0.30, 0.22), (0.40, 0.24, 0.20))
        gx = [-425.0] + list(SX) + [425.0]; gy = [-401.0] + list(SY) + [426.0]; self.baeume = []; self.haus_n = 0
        for i in range(len(gx) - 1):
            for j in range(len(gy) - 1):
                x0, x1 = gx[i] + (BREIT + 2 if i > 0 else 0), gx[i + 1] - (BREIT + 2 if i < len(gx) - 2 else 0); y0, y1 = gy[j] + ((HAUPT if gy[j] == -71.0 else BREIT) + 2 if j > 0 else 0), gy[j + 1] - ((HAUPT if gy[j + 1] == -71.0 else BREIT) + 2 if j < len(gy) - 2 else 0)
                if gx[i] == -95.0 and gy[j] == -71.0: continue                                                                         # der Schulblock
                d = 12.5
                for (ax, ay, ex_, ey_, nx_, ny_) in ((x0, y0, 1, 0, 0, -1), (x1, y0, 0, 1, 1, 0), (x1, y1, -1, 0, 0, 1), (x0, y1, 0, -1, -1, 0)):        # vier Seiten: Start, Laufrichtung, Aussennormale
                    Ls = (x1 - x0) if ex_ else (y1 - y0); s = d if (ex_ + ey_) > 0 else 0.0; s = 0.0
                    while s < Ls - 11.0:
                        L = min(float(r.uniform(13.0, 21.0)), Ls - s); L = L if Ls - s - L > 11.0 else Ls - s
                        if r.random() < 0.05 and L < 20: s += L; continue                                                             # Bauluecke
                        hh = float(r.choice([14.2, 14.2, 17.5, 17.5, 20.8])); mx = ax + ex_ * (s + L / 2) - nx_ * d / 2; my = ay + ey_ * (s + L / 2) - ny_ * d / 2
                        if abs(mx) > 430 or abs(my) > 430: s += L; continue
                        nah = max(abs(mx), abs(my)) < 240
                        if nah: hs = mietshaus(r, L - 0.15, d, hh, np.array(putze[int(r.integers(len(putze)))]) * r.uniform(0.93, 1.05), rote[int(r.integers(4))], laden=r.random() < 0.45)
                        else: hs = Geo(); pz = np.array(putze[int(r.integers(len(putze)))]); hs.box((-d / 2, -L / 2 + 0.1, 0.0), (d / 2, L / 2 - 0.1, hh), pz); B.dach(hs, d / 2, L / 2 - 0.1, hh, hh + 0.42 * d, np.asarray(rote[int(r.integers(4))]), ue=0.25)
                        I.add(g, hs, I.tr(mx, my, 0.0) @ I.rz(math.atan2(-ny_, -nx_) + math.pi)); s += L; self.haus_n += 1
                        if nah: self.kam.append((mx, my, hh + 0.42 * d + 1.2))
                for k in range(int((x1 - x0) * (y1 - y0) / 900.0)):                                                                    # Hinterhofbaeume
                    bx, by = r.uniform(x0 + d + 5, x1 - d - 5) if x1 - x0 > 2 * d + 12 else None, r.uniform(y0 + d + 5, y1 - d - 5) if y1 - y0 > 2 * d + 12 else None
                    if bx is not None and by is not None: self.baeume.append((bx, by, 0.0, r.uniform(0.9, 1.4), *np.clip(1.0 + r.normal(0, 0.08, 3), 0.8, 1.2)))
        for x in np.arange(-430.0, 431.0, 14.0):                                                                                     # Alleebaeume an der Hauptstrasse, Gaslaternen
            for sd in (-1, 1):
                if min(abs(x - s_) for s_ in SX) > BREIT + 3 and not (abs(x) < 9 and sd > 0): self.baeume.append((float(x), -71.0 + sd * (HAUPT - 1.6), 0.0, 1.15, 1.0, 1.0, 1.0))
        for x in np.arange(-423.0, 431.0, 28.0):
            for sd in (-1, 1): px = float(x); py = -71.0 + sd * (HAUPT - 2.4); I.limb(g, (px, py, 0.0), (px, py, 3.6), 0.07, 0.05, (0.14, 0.17, 0.15), 5); g.box((px - 0.17, py - 0.17, 3.6), (px + 0.17, py + 0.17, 4.0), (0.95, 0.90, 0.68))
        self.m_baum = R.mesh(SW.laubbaum(np.random.default_rng(5), 1.0), instances=np.array(self.baeume, np.float32))
        # Frauenkirche im Sueden (Sinnbild, 3D, weit weg)
        fk = Geo()
        for sx in (-14.0, 14.0):
            fx, fy = -160.0 + sx, -760.0; fk.box((fx - 6, fy - 6, 0), (fx + 6, fy + 6, 86.0), (0.56, 0.36, 0.30)); fk.sphere((fx, fy, 88.0), 7.4, (0.34, 0.48, 0.42), 0.0, 14, 8); fk.revolve([(2.2, 0.0), (0.05, 7.0)], 8, (0.34, 0.48, 0.42), 0.0, (fx, fy, 94.0))
        fk.box((-182.0, -750.0, 0), (-138.0, -660.0, 38.0), (0.56, 0.36, 0.30)); fk.quads([[(-184.0, -752.0, 38.0), (-160.0, -752.0, 58.0), (-160.0, -658.0, 58.0), (-184.0, -658.0, 38.0)], [(-160.0, -752.0, 58.0), (-136.0, -752.0, 38.0), (-136.0, -658.0, 38.0), (-160.0, -658.0, 58.0)]], (0.50, 0.28, 0.22))
        I.add(g, fk, I.rz(math.pi / 2))
        # ---------------------------------------------------------------- Hof: Podest mit Fahnen, Koenig und Gefolge, Zuschauer am Gitter, Strohsackwagen, Feldkueche
        self.pod = (0.0, -52.0); px_, py_ = self.pod; g.box((px_ - 3.2, py_ - 2.2, 0.0), (px_ + 3.2, py_ + 2.2, 0.8), (0.44, 0.32, 0.21)); g.box((px_ - 3.3, py_ + 2.1, 0.0), (px_ + 3.3, py_ + 2.25, 0.82), (0.78, 0.84, 0.94))
        for k in range(6): g.box((px_ - 3.3 + k * 1.1 + 0.55 * (k % 2 == 0), py_ + 2.25, 0.0), (px_ - 3.3 + k * 1.1 + 0.55 + 0.55 * (k % 2 == 0), py_ + 2.30, 0.80), (0.30, 0.52, 0.82))
        # keine Stufen am Podest: sie flimmerten (Rueckmeldung zu 0:51 und 1:09), der Nutzer hat sie freigegeben
        self.fahnen = [(px_ - 4.6, py_), (px_ + 4.6, py_), (0.0, 47.4)]; self.NF = 45; self.m_fahne = []
        for (fx, fy) in self.fahnen[:2]: I.limb(g, (fx, fy, 0.0), (fx, fy, 8.2), 0.07, 0.04, (0.88, 0.88, 0.86), 8)
        I.limb(g, (0.0, 47.4, 24.6), (0.0, 47.4, 31.0), 0.09, 0.05, (0.88, 0.88, 0.86), 8)
        for k in range(self.NF):
            fg = Geo(); ph = 2 * math.pi * k / self.NF; nx = 12; U = np.linspace(0, 1, nx + 1); Yw = 0.20 * U * np.sin(U * 5.0 - ph) + 0.06 * U * np.sin(U * 11.0 - 2 * ph)
            for q in range(6):
                z1_, z0_ = -q * 0.46, -(q + 1) * 0.46; c_ = (0.92, 0.93, 0.95) if q % 2 == 0 else (0.30, 0.52, 0.82)
                for i_ in range(nx): a_, b_ = (0.06 + 2.3 * U[i_], Yw[i_]), (0.06 + 2.3 * U[i_ + 1], Yw[i_ + 1]); Q_ = [(a_[0], a_[1], z0_), (b_[0], b_[1], z0_), (b_[0], b_[1], z1_), (a_[0], a_[1], z1_)]; fg.quads([Q_, Q_[::-1]], c_)
            self.m_fahne.append(R.mesh(fg))
        self.koenig = (px_, py_ + 0.7, 0.8); self.M_koenig = I.place(px_, py_ + 0.7, 0.8, math.radians(38.0)); self.NK = 48; self.m_koenig = [R.mesh(koenig(k / self.NK)) for k in range(self.NK)]   # spricht zum linken Fluegel hin (dort stehen die Juengsten); 48 Phasen = 3,2 s
        for k, (dx_, dy_) in enumerate(((-2.0, -0.5), (-2.9, -0.5), (-1.3, -1.5), (-2.4, -1.5))): I.put(g, V.landser(None, rucksack=False, nah=True, art=11 + k, bart="schnauz" if k % 2 else None, coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24), h=1.78), px_ + dx_, py_ + dy_, 0.8, math.pi / 2)
        for i in range(70):                                                                                                         # Zuschauer draussen am Gitter (Angehoerige, Kinder)
            zx = float(r.choice([-1, 1]) * r.uniform(8.0, 84.0)); v = int(r.choice([0, 1, 2, 2, 3, 3, 4])); I.put(g, SL.buerger(v), zx, -62.5 - r.random() ** 2 * 2.2, 0.0, math.pi / 2 + r.uniform(-0.3, 0.3), 0.72 if v == 4 else r.uniform(0.94, 1.05))
        for b in range(3):                                                                                                          # je Bataillon ein Offizier zu Pferd und zwei zu Fuss vor der Front
            ox_ = (b - 1) * 33.0 + (8.0 if b == 1 else 0.0); I.put(g, LB.pferd((0.30, 0.20, 0.13) if b != 1 else (0.55, 0.52, 0.48)), ox_ + 9.0, -45.5, 0.0, -math.pi / 2); I.put(g, V.reiter(31 + b), ox_ + 9.0, -45.5, 0.0, -math.pi / 2)
            for dx_ in ((-6.0, 0.0) if b != 1 else (-19.0, -22.0)): I.put(g, V.landser(None, rucksack=False, nah=False), ox_ + dx_, -44.0, 0.0, -math.pi / 2)
        LF.wagen(g, 50.0, 38.0, 0.0, r, last="plane"); self.kueche = (-50.0, 38.5)
        for i in range(26): sk = Geo(); sk.sphere((0, 0, 0), 1.0, np.array((0.80, 0.72, 0.50)) * r.uniform(0.9, 1.05), 0.0, 8, 5); I.add(g, sk, I.tr(40.0 + r.uniform(0, 7), 44.2 + r.uniform(-0.6, 0.5), 0.17 + 0.3 * (i % 3)) @ I.rz(r.uniform(-0.3, 0.3)) @ I.sc(0.55, 0.32, 0.17))   # Strohsaecke an der Wand
        kx, ky = self.kueche; g.box((kx - 0.9, ky - 0.6, 0.5), (kx + 0.9, ky + 0.6, 1.3), (0.30, 0.32, 0.28)); I.limb(g, (kx + 0.5, ky, 1.3), (kx + 0.5, ky, 2.6), 0.09, 0.08, (0.14, 0.14, 0.14), 6)
        for sd in (-1, 1): I.limb(g, (kx - 0.2, ky + sd * 0.7, 0.55), (kx - 0.2, ky + sd * 0.78, 0.55), 0.55, 0.55, (0.24, 0.18, 0.11), 12)
        for k in range(3): I.put(g, V.landser(None, rucksack=False, nah=False, muetze=k != 1), kx + 1.6 + 0.9 * k, ky - 1.2 - 0.4 * (k % 2), 0.0, math.pi * 0.75 + 0.3 * k)
        # ---------------------------------------------------------------- das Regiment: 12 Kompanien je 250 (25 Rotten x 10 Glieder), Blick nach Sueden zum Podest
        Pm = []; komp = []; fu = []
        for b in range(3):
            for k in range(4):
                cx = (b - 1) * 33.0; cy = -38.0 + k * 17.5
                for gl in range(10):
                    for ro in range(25): Pm.append((cx + (ro - 12) * 1.05 + r.uniform(-0.09, 0.09), cy + gl * 1.25 + r.uniform(-0.08, 0.08))); komp.append(b * 4 + k)
                if not (b == 1 and k == 0): fu += [(cx, cy - 2.6), (cx - 8.4, cy - 1.5), (cx + 8.4, cy - 1.5)]                                  # Kompaniefuehrer und zwei Zugfuehrer vor der Front
        for (x, y) in fu: I.put(g, V.landser(None, rucksack=False, nah=False), x, y, 0.0, -math.pi / 2, float(r.uniform(0.98, 1.06)))
        self.P = np.array(Pm); self.komp = np.array(komp); n = len(Pm); self.los = r.random(n); self.los2 = r.random(n); self.gr = np.clip(r.normal(0.99, 0.035, n), 0.90, 1.08); self.tint = np.clip(1.0 + r.normal(0, 0.07, (n, 1)) + r.normal(0, 0.025, (n, 3)), 0.80, 1.18); self.sway = r.uniform(0, 6.28, n)
        ik = np.where(self.komp == 4)[0]; self.i_wenzl = int(ik[24]); self.P[self.i_wenzl] = (12.6, -38.0)                                    # Wenzl: linker Fluegelmann des ersten Glieds (ANGENOMMEN; dort stehen die Kleinsten)
        p = self.P[self.i_wenzl]; self.wenzl = (float(p[0]), float(p[1]), 0.0)
        self.los[self.i_wenzl] = 0.2; self.los2[self.i_wenzl] = 0.3; self.nah = {}; self.nah_leute = []                                    # Wenzl: Bauernsohn (belegt: aus Schwandorf; Beruf ANGENOMMEN), ungedient
        haare = ((0.20, 0.15, 0.10), (0.30, 0.21, 0.12), (0.12, 0.10, 0.09), (0.42, 0.30, 0.16), (0.36, 0.34, 0.32))
        for q, idx in enumerate(ik[:75]):                                                                                           # die vorderen drei Glieder der Kompanie: ausgearbeitete Maenner (Gesichter!) statt Mengenfiguren
            self.gr[idx] = 0.0; pp = self.P[idx]; alt = V._v(900 + q, 1)
            if idx == self.i_wenzl: f = V.wenzl_soldat(nod=-0.05)
            else: f = V.landser(None, rucksack=False, nah=True, art=20 + q, bart=("schnauz" if alt > 0.45 and q % 2 == 0 else None), h=float(r.uniform(1.70, 1.86)), hair=haare[int(V._v(900 + q, 2) * 5) % 5], turn=float(r.uniform(-0.12, 0.12)))
            kl = (0 if self.los[idx] < 1 / 3 else 1 if 0.36 < self.los[idx] < 0.62 else 2, bool(self.los2[idx] < 0.7), idx == self.i_wenzl)
            if kl not in self.nah: self.nah[kl] = Geo()
            I.put(self.nah[kl], f, pp[0], pp[1], 0.0, -math.pi / 2 + (0.0 if idx == self.i_wenzl else r.uniform(-0.06, 0.06))); self.nah_leute.append((int(idx), q))
        self.nah = {k_: R.mesh(v_) for k_, v_ in self.nah.items()}
        self.m_mann = R.mesh(heimat.gedreht(LF.mann(None, gepaeck=False, gewehr=False), -math.pi / 2), instances=np.zeros((n, 7), np.float32)); self.m_sch = R.mesh(heimat.schattenkoerper(self.P))
        # Flimmern (Rueckmeldung zu Sekunde 51): 3 000 winzige Figuren sind aus der Ferne ein feines Muster, das von Bild zu Bild springt. Aus der Ferne liegt
        # deshalb je Block eine ruhige, halb deckende Flaeche in Kopfhoehe ueber den Maennern; aus der Naehe ist sie weg (bild()).
        def gruppen(v):
            u = np.unique(np.round(v, 1)); cut = np.where(np.diff(u) > 2.5)[0]; return list(zip(np.concatenate([[u[0]], u[cut + 1]]), np.concatenate([u[cut], [u[-1]]])))
        gt = Geo(); self.mitte = np.array([self.P[:, 0].mean(), self.P[:, 1].mean(), 1.0])
        for x0, x1 in gruppen(self.P[:, 0]):
            for y0, y1 in gruppen(self.P[:, 1]):
                if np.any((self.P[:, 0] >= x0 - 0.1) & (self.P[:, 0] <= x1 + 0.1) & (self.P[:, 1] >= y0 - 0.1) & (self.P[:, 1] <= y1 + 0.1)): self._platte(gt, x0, x1, y0, y1)
        self.m_teppich = R.mesh(gt)
        # Runde 5 (Rueckmeldung „Qualitaet der Details“): der Hof war eine glatte Flaeche. Feiner Hofboden 3 cm ueber dem groben: Kies in zwei Koernungen, festgetretene
        # Bahnen zwischen und unter den Kompanien, Radspuren vom Tor zur Feldkueche, feuchte dunklere Flecken, ein Grasstreifen am Gitter. Dazu Turngeraete (Reck, Barren),
        # ein Pumpbrunnen mit Trog und Baenke an der Hauswand. ANGENOMMEN: alles davon (typische Ausstattung eines Schulhofs um 1914, nicht fuer diese Schule belegt).
        st = 0.7; Xf, Yf = np.meshgrid(np.arange(-85.0, 85.01, st), np.arange(-60.5, 84.01, st)); r_ = front._rausch
        n1 = r_(Xf, Yf, 9.0, 41); n2 = r_(Xf + 300, Yf - 120, 2.2, 42); n3 = r_(Xf - 700, Yf + 400, 26.0, 43); sm_ = lambda a_, b_, x: (lambda v: v * v * (3 - 2 * v))(np.clip((x - a_) / (b_ - a_), 0, 1))
        C = np.array((0.66, 0.62, 0.53)) * (0.86 + 0.20 * n1 + 0.10 * (n2 - 0.5))[..., None]
        feucht = sm_(0.62, 0.80, n3)[..., None]; C = C * (1 - 0.22 * feucht) * (1 - feucht * np.array((0.0, 0.01, 0.03)))
        tr_ = np.zeros_like(Xf)
        for x0, x1 in gruppen(self.P[:, 0]):
            for y0, y1 in gruppen(self.P[:, 1]): tr_ = np.maximum(tr_, (1 - sm_(0.0, 2.2, np.maximum(np.maximum(x0 - Xf, Xf - x1), np.maximum(y0 - Yf, Yf - y1)))))
        C = C * (1 - 0.16 * tr_[..., None]) + np.array((0.02, 0.012, 0.0)) * tr_[..., None]
        for off in (-0.72, 0.72):                                                                                                   # Radspuren: von der Suedseite im Bogen zur Feldkueche
            ya = np.clip((Yf + 60.0) / (self.kueche[1] + 60.0), 0, 1); xs = self.kueche[0] * ya ** 2 + off
            sp = (1 - sm_(0.10, 0.34, np.abs(Xf - xs))) * (Yf < self.kueche[1] - 2.0); C = C * (1 - 0.20 * sp[..., None])
        gras = ((1 - sm_(1.2, 3.0, Yf + 60.5)) * (0.5 + 0.5 * n1))[..., None]; gf = (0.85 + 0.3 * n2)[..., None] * np.array((0.36, 0.44, 0.24)); C = C * (1 - gras) + gf * gras      # Grasstreifen am Gitter
        P_ = np.stack([Xf, Yf, np.full_like(Xf, 0.03)], -1); Q_ = np.stack([P_[:-1, :-1], P_[:-1, 1:], P_[1:, 1:], P_[1:, :-1]], 2).reshape(-1, 4, 3); CQ_ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gh = Geo(); gh.tris(np.concatenate([Q_[:, [0, 1, 2]], Q_[:, [0, 2, 3]]]), np.concatenate([CQ_[:, [0, 1, 2]], CQ_[:, [0, 2, 3]]]))
        eis = (0.20, 0.20, 0.22); holz = (0.46, 0.34, 0.22)
        for (rx, ry) in ((-72.0, 60.0), (-66.0, 60.0)):                                                                              # zwei Recks
            for sd in (-1, 1): I.limb(gh, (rx + sd * 1.1, ry, 0.0), (rx + sd * 1.1, ry, 2.35), 0.05, 0.045, holz, 8)
            I.limb(gh, (rx - 1.1, ry, 2.30), (rx + 1.1, ry, 2.30), 0.02, 0.02, eis, 6)
        for sd in (-1, 1):                                                                                                           # Barren
            for e_ in (-1.2, 1.2): I.limb(gh, (-58.0 + e_, 60.0 + sd * 0.24, 0.0), (-58.0 + e_, 60.0 + sd * 0.24, 1.55), 0.04, 0.035, eis, 6)
            I.limb(gh, (-59.6, 60.0 + sd * 0.24, 1.56), (-56.4, 60.0 + sd * 0.24, 1.56), 0.03, 0.03, holz, 8)
        bx, by = 70.0, 62.0; I.limb(gh, (bx, by, 0.0), (bx, by, 1.5), 0.10, 0.08, eis, 10); I.limb(gh, (bx, by, 1.25), (bx + 0.55, by, 1.05), 0.03, 0.03, eis, 6); I.limb(gh, (bx, by, 1.45), (bx - 0.6, by, 1.0), 0.02, 0.02, eis, 6)      # Pumpbrunnen
        gh.box((bx + 0.3, by - 0.35, 0.0), (bx + 1.9, by + 0.35, 0.5), (0.52, 0.50, 0.46)); gh.box((bx + 0.42, by - 0.23, 0.44), (bx + 1.78, by + 0.23, 0.47), (0.22, 0.30, 0.34))
        for kx in (-40.0, -20.0, 20.0, 40.0):                                                                                        # Baenke an der Hauswand (Nordseite)
            gh.box((kx - 1.2, 82.2, 0.42), (kx + 1.2, 82.7, 0.48), holz); gh.box((kx - 1.2, 82.72, 0.5), (kx + 1.2, 82.78, 0.95), holz)
            for e_ in (-1.0, 1.0): gh.box((kx + e_ - 0.05, 82.2, 0.0), (kx + e_ + 0.05, 82.78, 0.42), eis)
        self.m_hof = R.mesh(gh)
        ph_ = Geo(); ph_.revolve([(0.118, 0.02), (0.122, 0.08), (0.116, 0.13), (0.10, 0.17), (0.075, 0.195), (0.04, 0.208), (0.0, 0.212)], 32, (0.10, 0.10, 0.11)); ph_.revolve([(0.018, 0.205), (0.014, 0.26), (0.0, 0.31)], 10, (0.80, 0.66, 0.28), 0.2); ph_.box((0.095, -0.05, 0.05), (0.125, 0.05, 0.13), (0.80, 0.66, 0.28), 0.2)
        ph_.box((0.10, -0.11, 0.0), (0.19, 0.11, 0.022), (0.10, 0.10, 0.11)); ph2 = Geo(); I.add(ph2, ph_, I.sc(0.86, 0.86, 0.86)); self.m_pickel = R.mesh(ph2)
        self.m_fest = R.mesh(g); self.m_gitter = R.mesh(gst); self.m_gitter_f = R.mesh(gfe)
        # ---------------------------------------------------------------- was von selbst geschieht: Passanten, Trambahn, Fuhrwerk, Traeger im Hof, Tauben, Rauch
        self.NP = 16; self.m_ge = [[R.mesh(SL.buerger(v, 2 * math.pi * k / self.NP)) for k in range(self.NP)] for v in range(5)]; self.m_sg = [R.mesh(LF.mann(k / self.NP, gepaeck=False, gewehr=False)) for k in range(self.NP)]
        sackm = Geo(); sackm.sphere((0, 0, 0), 1.0, (0.80, 0.72, 0.50), 0.0, 8, 5); self.m_sack = R.mesh(sackm); self.wege = []; self.geher = []
        for i in range(1, len(gx) - 2):                                                                                              # Gehsteig-Runden um die inneren Bloecke
            for j in range(1, len(gy) - 2):
                hb = lambda v: HAUPT if v == -71.0 else BREIT; a0, a1, b0, b1 = gx[i] + BREIT - 1.6, gx[i + 1] - BREIT + 1.6, gy[j] + hb(gy[j]) - 1.6, gy[j + 1] - hb(gy[j + 1]) + 1.6
                if max(abs(a0), abs(a1), abs(b0), abs(b1)) > 330: continue
                self.wege.append(np.array(((a0, b0), (a1, b0), (a1, b1), (a0, b1)))); Lw = 2 * (a1 - a0 + b1 - b0)
                for k in range(int(Lw / 34.0)): self.geher.append((len(self.wege) - 1, r.uniform(0, Lw), float(r.choice([-1, 1])) * r.uniform(1.1, 1.5), int(r.choice([0, 0, 1, 2, 2, 3, 4])), r.uniform(0.93, 1.05)))
        self.traeger = np.array(((47.0, 39.5), (30.0, 41.0), (14.0, 44.0), (3.5, 44.8), (14.0, 42.6), (30.0, 39.4)))                      # Strohsaecke vom Wagen zum Portal und zurueck
        self.m_tram = R.mesh(tram()); self.m_ross = [R.mesh(LB.pferd((0.30, 0.20, 0.13), gang=2 * math.pi * k / 12, geschirr=True)) for k in range(12)]; wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, np.random.default_rng(3), last="kisten", pferde=0); self.m_wagen = R.mesh(wg)
        self.m_vogel = [R.mesh(LB.vogel(0.0, a)) for a in (True, False)]; d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.82, 0.82, 0.84), 0.0, 8, 6); self.m_rauch = R.mesh(d_); kk = np.array(self.kam); self.rauch = kk[r.choice(len(kk), 46, replace=False)]

    def auf_weg(self, P, s):
        """Punkt und Richtung auf einem geschlossenen Streckenzug; an den Ecken dreht die Richtung ueber 3 m weich mit."""
        n = len(P); L = np.hypot(*(np.roll(P, -1, 0) - P).T); s = s % L.sum(); k = 0
        while s > L[k]: s -= L[k]; k += 1
        a, b = P[k], P[(k + 1) % n]; e = (b - a) / L[k]; w = math.atan2(e[1], e[0]); c = P[(k + 2) % n]; w2 = math.atan2(c[1] - b[1], c[0] - b[0]); pv = P[k - 1]; w0 = math.atan2(a[1] - pv[1], a[0] - pv[0]); dd = lambda x: (x + math.pi) % (2 * math.pi) - math.pi
        if L[k] - s < 1.5: w = w + dd(w2 - w) * 0.5 * (1 - (L[k] - s) / 1.5)
        elif s < 1.5: w = w - dd(w - w0) * 0.5 * (1 - s / 1.5)
        return a[0] + e[0] * s, a[1] + e[1] * s, w

    def licht(self):
        gemein.licht(self.R, sonne=(125.0, 33.0)); e = self.R.env; e["skyCol"] = tuple(c * 1.35 for c in e["skyCol"]); e["gndCol"] = tuple(c * 2.2 for c in e["gndCol"]); self.R.lights = []
    def schatten(self, center=(0.0, -5.0, 0.0), radius=260.0): self.R.sonne([self.m_fest, self.m_sch] + list(self.nah.values()), center=center, radius=radius, soft=0.4 * min(1.0, max(0.5, radius / 260.0)))
    def _platte(self, gt, x0, x1, y0, y1):
        """Ruhige Flaeche ueber einem Block (gegen Flimmern aus der Ferne). Runde 7b: nicht mehr einfarbig grau (sah aus wie eine Platte), sondern weich gemustert –
        ueber jedem Mann ein heller Muetzenfleck, dazwischen dunkler (Schultern, Schatten). Das Muster ist weich und verschwindet in der Ferne zu einem ruhigen Grau."""
        import drei as _d
        if not _d.LOOK: gt.box((x0 - 0.3, y0 - 0.3, 1.70), (x1 + 0.3, y1 + 0.3, 1.74), (0.36, 0.38, 0.35)); return
        M = self.P[(self.P[:, 0] >= x0 - 0.1) & (self.P[:, 0] <= x1 + 0.1) & (self.P[:, 1] >= y0 - 0.1) & (self.P[:, 1] <= y1 + 0.1)]; st = 0.22
        X, Y = np.meshgrid(np.arange(x0 - 0.45, x1 + 0.45 + st, st), np.arange(y0 - 0.45, y1 + 0.45 + st, st), indexing="ij"); G = np.stack([X, Y], -1).reshape(-1, 2)
        d2 = ((G[:, None, :] - M[None, :, :]) ** 2).sum(-1).min(1).reshape(X.shape); w = np.exp(-d2 / (2 * 0.17 ** 2))
        C = np.array((0.22, 0.25, 0.23))[None, None] * (1 - w[..., None]) + np.array((0.50, 0.51, 0.47))[None, None] * w[..., None]
        P = np.stack([X, Y, np.full_like(X, 1.72)], -1); q = lambda A: np.stack([A[:-1, :-1], A[1:, :-1], A[1:, 1:], A[:-1, 1:]], 2).reshape(-1, 4, 3); Q, CQ = q(P), q(C)
        gt.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
    def bild(self, cam, t, gruppe=None, staerke=0.0, farbe=(1.9, 1.35, 0.45), fog=None, hell=None):
        """gruppe = Wahrheitsfeld (Laenge 3000): diese Maenner leuchten in farbe, die anderen treten zurueck (staerke 0..1); hell = 0 (Bauern) | 1 (Handwerker) | "ung" (Ungediente)
        sagt den ausgearbeiteten Maennern, welche Gruppe gemeint ist."""
        R = self.R; n = len(self.P); T = self.tint.copy()
        if gruppe is not None and staerke > 0: T = T * np.where(gruppe[:, None], 1.0 + (np.array(farbe) - 1.0) * staerke, 1.0 - 0.45 * staerke)
        Pw = self.P + 0.012 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1); inst = np.concatenate([Pw, np.zeros((n, 1)), self.gr[:, None], T], 1)
        R.shadow(None); R.begin(cam, fog=fog if fog is not None else 0.5 / max(cam.dist * 4.0, 1400.0)); R.draw(self.m_boden); R.draw(self.m_hof); R.draw(self.m_fest); R.draw(self.m_baum); R.draw(R.instances(self.m_mann, inst)); k = int(round(t * 30))
        for (kl, ung, wz), m in self.nah.items():                                                                                    # die ausgearbeiteten Maenner nehmen an der Hervorhebung teil
            tt = (0, 0, 0, 0)
            if gruppe is not None and staerke > 0: drin = bool(gruppe[self.i_wenzl]) if wz else (ung if hell == "ung" else kl == hell); tt = (*np.clip(np.array(farbe) * 0.48, 0, 1), 0.55 * staerke) if drin else (0.22, 0.23, 0.21, 0.45 * staerke)
            R.draw(m, tint=tt)
        R.draw(self.m_koenig[int(t * 15.0) % self.NK], self.M_koenig)
        for i, (fx, fy) in enumerate(self.fahnen): R.draw(self.m_fahne[(k + i * 17) % self.NF], I.place(fx, fy, 8.1 if i < 2 else 30.9))
        for (wi, s0, v, var, gr) in self.geher:                                                                                       # Passanten: Schrittfolge haengt an der Wegstrecke
            s = s0 + v * t; x, y, w = self.auf_weg(self.wege[wi], s if v > 0 else -s) if v > 0 else self.auf_weg(self.wege[wi][::-1], -s)
            R.draw(self.m_ge[var][int((abs(s) / 1.5 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, w) @ I.sc(gr, gr, gr))
        for j in range(4):                                                                                                           # Traeger mit Strohsack (hin beladen, zurueck leer)
            Lt = float(np.hypot(*(np.roll(self.traeger, -1, 0) - self.traeger).T).sum()); s = (t * 1.25 + j * Lt / 4.0) % Lt; x, y, w = self.auf_weg(self.traeger, s); R.draw(self.m_sg[int((s / 1.5 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, w))
            if s < Lt * 0.47: R.draw(self.m_sack, I.place(x, y, 1.62, w) @ I.sc(0.50, 0.30, 0.16))
        for (ri, yy, v, ph) in ((1, -71.5, 5.5, 60.0), (-1, -69.5, 5.0, 330.0)):                                                        # zwei Trambahnen
            x = ((ph + v * t) % 900.0 - 450.0) * ri; R.draw(self.m_tram, I.place(x, yy - ri * 0.2 + (0.0 if ri > 0 else -1.0) + (0.0 if ri < 0 else -1.0) * 0, 0.0, 0.0 if ri > 0 else math.pi))
        for (ri, xx, ph) in ((1, 97.6, 40.0), (-1, -97.4, 150.0)):                                                                     # Fuhrwerke im Schritt in den Querstrassen
            s = (ph + 1.3 * t); y = (s % 700.0 - 350.0) * ri; w = math.pi / 2 * ri; R.draw(self.m_wagen, I.place(xx, y, 0.0, w)); kk = int((s / 2.2 % 1.0) * 12) % 12
            for sd in (-0.55, 0.55): R.draw(self.m_ross[(kk + (3 if sd > 0 else 0)) % 12], I.place(xx - sd * ri, y + 3.3 * ri, 0.0, w))
        for j in range(22):                                                                                                          # Taubenschwarm kreist ueber dem Hof
            a = t * 0.42 + j * 0.13 + 0.5 * math.sin(j * 2.3); rr = 34.0 + 9.0 * math.sin(t * 0.21 + j * 1.9) + 4.0 * math.sin(j * 5.1); x, y = 8.0 + rr * math.cos(a) * 1.5, 4.0 + rr * math.sin(a); z = 26.0 + 5.0 * math.sin(t * 0.33 + j) + 3.0 * math.sin(j * 3.7)
            R.draw(self.m_vogel[int((t * 5.0 + j * 0.37) % 1.0 > 0.5)], I.place(x, y, z, a + math.pi / 2 + (0.0 if True else 0.0), 0.75))
        for i, p in enumerate(list(self.rauch) + [(self.kueche[0] + 0.5, self.kueche[1], 2.6)]):
            for j in range(5): u = ((t * 0.10 + j / 5.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(self.m_rauch, I.place(p[0] + 8.0 * u * u + w_ * u, p[1] + 3.0 * u * u, p[2] + 0.2 + 6.0 * u, 0.0, 0.3 + 1.8 * u), alpha=0.16 * min(1.0, u * 8) * (1 - u) ** 1.5, lit=0.35, depth_write=False)
        e = cam.eye; d = math.sqrt((max(6.0, min(86.0, abs(e[0]))) - abs(e[0])) ** 2 + (e[1] + 61.35) ** 2 + (e[2] - 1.4) ** 2); a = min(1.0, max(0.0, (85.0 - d) / 45.0)); a = a * a * (3 - 2 * a)   # Gitterstaebe nur aus der Naehe; aus der Ferne ein ruhiges, halb durchsichtiges Band
        if a < 1.0: R.draw(self.m_gitter_f, alpha=0.26 * (1 - a), depth_write=False)
        dm = float(np.linalg.norm(np.asarray(e) - self.mitte)); at = min(1.0, max(0.0, (dm - 80.0) / 70.0)); at = at * at * (3 - 2 * at) * 0.72 * (1.0 - 0.6 * staerke)
        at = at * 0.4                                                                                                              # Runde 10 (Nutzer, 2:09: „schwarze Decke ueber allen“): nur noch ein Hauch (max. ~0,3); ganz ohne flimmerten die Reihen messbar staerker (3,39 statt 2,72)
        if at > 0.0: R.draw(self.m_teppich, alpha=at, depth_write=False)
        if a > 0.0: R.draw(self.m_gitter, alpha=a)

