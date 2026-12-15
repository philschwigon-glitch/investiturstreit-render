"""Schauplaetze in der Heimat (Aug.–Okt. 1914), alle SCHEMATISCH (siehe quellen/annahmen-modell.md):
Bahnhof (Abschied im August), Schulhof in Muenchen (3 000 Mann, 12 Kompanien), Lechfeld (Marsch im Regen, Gewehre, Unterricht, Feldgottesdienst).
Jeder Platz liegt eben auf z = 0 an einem eigenen Ort (BHF, HOF, LECH), damit Schatten und Nebel sich nicht stoeren."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, innen as I, front, ort
from drei import Geo

MEL = np.array((-3000.0, 0.0)); BHF = np.array((0.0, 0.0)); HOF = np.array((3000.0, 0.0)); LECH = np.array((6000.0, 0.0))
KREIDE = "Weihnachten sind wir zu Haus!"

def schrift(g, text, hoehe, o, u, v, col, emi=0.0, font="LiberationSerif-Italic.ttf", mitte=True):
    """Schrift als Flaeche: Zeilenlaeufe eines Schriftbilds -> schmale Vierecke. o = Ursprung (links unten bzw. Mitte unten), u/v = Einheitsvektoren."""
    f = drei.font(font, 64 / drei.QS); w = int(f.getlength(text)) + 8; im = Image.new("L", (w, 90), 0); ImageDraw.Draw(im).text((4, 4), text, font=f, fill=255)
    A = np.asarray(im) > 110; k = hoehe / 64.0; o = np.asarray(o, float); u = np.asarray(u, float); v = np.asarray(v, float); Q = []
    if mitte: o = o - u * w * k / 2
    for y in range(0, 90, 2):
        z = A[y] | A[min(89, y + 1)]; d = np.diff(np.concatenate([[0], z.astype(np.int8), [0]])); a = np.where(d == 1)[0]; b = np.where(d == -1)[0]
        for x0, x1 in zip(a, b):
            y0, y1 = (88 - y) * k, (90 - y) * k; Q.append([o + u * x0 * k + v * y0, o + u * x1 * k + v * y0, o + u * x1 * k + v * y1, o + u * x0 * k + v * y1])
    if Q: g.quads(Q, col, emi)
    return w * k

def fleck(g, r=0.34):
    """(frueher: dunkle Scheibe unter der Figur – sah aus wie ein Spielfiguren-Sockel; jetzt nichts mehr, Schatten kommen aus schattenkoerper)."""
    return g

def schattenkoerper(P, h=1.7):
    """Unsichtbares statisches Netz (ein schmaler Quader je Figur) nur fuer R.sonne: so werfen auch Exemplar-Mengen Sonnenschatten."""
    g = Geo()
    for p in P: g.box((p[0] - 0.17, p[1] - 0.13, (p[2] if len(p) > 2 else 0.0)), (p[0] + 0.17, p[1] + 0.13, (p[2] if len(p) > 2 else 0.0) + h * 0.86), (0, 0, 0)); g.sphere((p[0], p[1], (p[2] if len(p) > 2 else 0.0) + h * 0.92), 0.13, (0, 0, 0), 0.0, 6, 4)
    return g

def gedreht(f, ang):
    g = Geo(); I.add(g, f, I.rz(ang)); return g

def boden(g, x0, y0, x1, y1, col, zelle=4.0, z=0.0, r=None, streu=0.04, col2=None, col3=None):
    """Ebene Flaeche mit weich wechselnder Farbe (ortsfestes Rauschen, daher nahtlos zwischen Nachbarflaechen). col2/col3: Flecken anderer Farbe."""
    st = min(zelle, max(1.0, (x1 - x0) / 280.0, (y1 - y0) / 280.0)) if zelle <= 5 else zelle / 2.5
    X = np.linspace(x0, x1, max(2, int(round((x1 - x0) / st)) + 1)); Y = np.linspace(y0, y1, max(2, int(round((y1 - y0) / st)) + 1)); XX, YY = np.meshgrid(X, Y); col = np.asarray(col, float)
    a = front._rausch(XX, YY, 38.0, 11); b = front._rausch(XX + 500, YY - 200, 7.0, 12); c = front._rausch(XX - 300, YY + 900, 1.9, 13)
    C = col[None, None, :] * (1.0 + streu * 3.2 * (a - 0.5) + streu * 2.2 * (b - 0.5) + streu * 1.6 * (c - 0.5))[..., None]
    if col2 is not None: m = np.clip((front._rausch(XX + 77, YY + 31, 55.0, 14) - 0.48) * 5.0, 0, 1)[..., None]; C = C * (1 - m) + np.asarray(col2, float) * (0.9 + 0.2 * b)[..., None] * m
    if col3 is not None: m = np.clip((front._rausch(XX - 410, YY + 260, 140.0, 15) - 0.55) * 4.0, 0, 1)[..., None]; C = C * (1 - m) + np.asarray(col3, float) * (0.9 + 0.2 * b)[..., None] * m
    P = np.stack([XX, YY, np.full_like(XX, z)], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))

def kamm(g, c, R_, az0, az1, hoehe, col, n=160, fuss=-8.0, col_oben=None):
    """Kulisse am Horizont: Band im Abstand R_ um c von Azimut az0 bis az1 (Grad), Oberkante hoehe(az); beidseitig sichtbar. Ohne Licht/Nebel zeichnen."""
    A = np.radians(np.linspace(az0, az1, n)); H_ = np.array([hoehe(math.degrees(a)) for a in A]); col = np.asarray(col, float); co = col if col_oben is None else np.asarray(col_oben, float)
    P0 = np.stack([c[0] + np.sin(A) * R_, c[1] + np.cos(A) * R_, np.full(n, fuss)], 1); P1 = P0.copy(); P1[:, 2] = H_
    T = []; C = []
    for i in range(n - 1):
        for tri in ([P0[i], P0[i + 1], P1[i + 1]], [P0[i], P1[i + 1], P1[i]], [P0[i + 1], P0[i], P1[i + 1]], [P1[i + 1], P0[i], P1[i]]):
            T.append(tri); C.append([co if p[2] > fuss + 1 else col for p in tri])
    g.tris(np.array(T), np.array(C))

def wolken(seed, n=44, grau=0.0, dicht=1.0):
    import drei
    if drei.LOOK: g = Geo(); g.tris([[(0, 0, -9.0), (1e-4, 0, -9.0), (0, 1e-4, -9.0)]], (0, 0, 0)); return g      # Runde 7: die Wolken malt der Himmel selbst (weich); das Netz bleibt als unsichtbarer Platzhalter
    """Wolkenfeld auf einer Einheitskuppel (mit der Kamera mitfuehren, ohne Licht/Nebel/Tiefe zeichnen)."""
    r = np.random.default_rng(seed); g = Geo(); w = np.array((0.97, 0.97, 0.99)) * (1 - 0.45 * grau)
    for i in range(n):
        az = r.uniform(0, 2 * math.pi); el = math.radians(r.uniform(5, 38)); d = math.cos(el); c = np.array((math.sin(az) * d, math.cos(az) * d, math.sin(el))); t_ = np.array((math.cos(az), -math.sin(az), 0.0)); gr = r.uniform(0.045, 0.11) * dicht
        for k in range(int(r.integers(5, 10))):
            o = c + t_ * r.uniform(-1.6, 1.6) * gr + np.array((0, 0, r.uniform(-0.12, 0.25) * gr)); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, w * r.uniform(0.9, 1.0), 0.0, 10, 6)
            I.add(g, s_, I.tr(*o) @ I.rz(-az) @ I.sc(gr * r.uniform(0.7, 1.3), gr * 0.6, gr * r.uniform(0.28, 0.5)))
    return g

def bau(g, x, y, w, d, h, ang, col, roof, stock=3, achsen=8, r=None):
    """Grosser Bau (Schule, Empfangsgebaeude): Walmdach vereinfacht als Satteldach, Fensterachsen an allen Laengsseiten, Sockel, Gesims."""
    ort.haus(g, x, y, 0.0, w, d, h, ang, col, roof, fenster=False); c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(p): return (x + p[0] * c - p[1] * s, y + p[0] * s + p[1] * c, p[2])
    a, b = w / 2, d / 2; gl = (0.10, 0.12, 0.16); rahmen = (0.90, 0.88, 0.82); sg = (h - 1.2) / stock
    if drei.LOOK:                                                                                                                 # Runde 7: Fassade mit Gliederung – Glas spiegelt den Himmel (unten dunkel, oben hell), Fensterkreuz, Fensterbank, Sockel, Gurtgesimse, Traufgesims
        cw = np.asarray(col, float); g0, g1 = np.array((0.10, 0.13, 0.19)), np.array((0.34, 0.43, 0.55)); bank = tuple(cw * 0.80 + 0.12); sock = tuple(cw * 0.74); ges = tuple(np.minimum(cw * 1.08 + 0.03, 1.0))
        def wand(sd, lang, halb, tief, n, br):                                                                                     # eine Wandseite: lang = True -> Laengsseite (Normale +-x lokal), sonst Giebelseite (Normale +-y)
            def W(u, e, z): return T((e, u, z)) if lang else T((u, e, z))
            o = sd * (1 if lang else -1)                                                                                           # Umlaufsinn so, dass die Flaechen nach aussen zeigen
            for fl in range(stock):
                for i in range(n):
                    v = -halb + (i + 0.5) * 2 * halb / n; z0 = 1.5 + fl * sg; z1 = z0 + sg * 0.55; e0, e1, e2, e3 = (sd * (tief + q) for q in (0.03, 0.07, 0.11, 0.20))
                    def R4(ua, ub, za, zb, e): return [W(v - ua * o, e, za), W(v + ub * o, e, za), W(v + ub * o, e, zb), W(v - ua * o, e, zb)]
                    g.quads([R4(br + 0.2, br + 0.2, z0 - 0.2, z1 + 0.2, e0)], rahmen); q = R4(br, br, z0, z1, e1); g.tris([[q[0], q[1], q[2]], [q[0], q[2], q[3]]], np.array([[g0, g0, g1], [g0, g1, g1]]), 0.10)
                    g.quads([R4(0.07, 0.07, z0, z1, e2), R4(br, br, z0 + (z1 - z0) * 0.62, z0 + (z1 - z0) * 0.62 + 0.14, e2)], rahmen)                  # Kreuz (11–12 cm breit: flimmert nicht)
                    pa, pb = W(v - (br + 0.28), sd * (tief + 0.03), z0 - 0.36), W(v + (br + 0.28), e3, z0 - 0.20); g.box(tuple(np.minimum(pa, pb)), tuple(np.maximum(pa, pb)), bank) if ang % 90 == 0 else None
            for (za, zb, vor, cc) in ((0.0, 1.05, 0.10, sock), (h - 0.55, h - 0.10, 0.16, ges)) + tuple((1.5 + fl * sg - 0.62, 1.5 + fl * sg - 0.46, 0.07, ges) for fl in range(1, stock)):
                pa, pb = W(-halb - vor, sd * (tief - 0.05), za), W(halb + vor, sd * (tief + vor), zb)
                if ang % 90 == 0: g.box(tuple(np.minimum(pa, pb)), tuple(np.maximum(pa, pb)), cc)
        for sd in (1, -1): wand(sd, True, b, a, achsen, 0.6); wand(sd, False, a, b, max(2, int(w / 3.2)), 0.6)
        return
    for sd in (1, -1):
        for fl in range(stock):
            for i in range(achsen):
                v = -b + (i + 0.5) * d / achsen; z0 = 1.5 + fl * sg; z1 = z0 + sg * 0.55; e = sd * (a + 0.05); e2 = sd * (a + 0.02); P = [(e, v - 0.6 * sd, z0), (e, v + 0.6 * sd, z0), (e, v + 0.6 * sd, z1), (e, v - 0.6 * sd, z1)]
                g.quads([[T(p) for p in P]], gl); P2 = [(e2, v - 0.8 * sd, z0 - 0.2), (e2, v + 0.8 * sd, z0 - 0.2), (e2, v + 0.8 * sd, z1 + 0.2), (e2, v - 0.8 * sd, z1 + 0.2)]; g.quads([[T(p) for p in P2]], rahmen)
    n = max(2, int(w / 3.2))
    for sd in (1, -1):
        for fl in range(stock):
            for i in range(n):
                u = -a + (i + 0.5) * w / n; z0 = 1.5 + fl * sg; z1 = z0 + sg * 0.55; e = sd * (b + 0.05); P = [(u + 0.6 * sd, e, z0), (u - 0.6 * sd, e, z0), (u - 0.6 * sd, e, z1), (u + 0.6 * sd, e, z1)]; g.quads([[T(p) for p in P]], gl)

class Heimat:
    def __init__(self, R):
        self.R = R; self.r = np.random.default_rng(1916); self._melde(); self._bahnhof(); self._hof(); self._lech()

    # ---------------------------------------------------------------------------------------- Bahnhof (August 1914)
    def _wagen(self, g, x0, L=9.2, col=(0.22, 0.30, 0.20)):
        """Zweiachsiger Abteilwagen 3. Klasse, steht auf dem Gleis bei y = -3.2 (Seite zum Bahnsteig = +y)."""
        y0, y1 = -4.55, -1.85; z0, z1 = 1.05, 3.25; g.box((x0, y0, z0), (x0 + L, y1, z1), col); g.box((x0 - 0.1, y0 - 0.08, z1), (x0 + L + 0.1, y1 + 0.08, z1 + 0.16), (0.16, 0.16, 0.17)); g.box((x0 + 0.3, y0 + 0.5, z1 + 0.16), (x0 + L - 0.3, y1 - 0.5, z1 + 0.36), (0.19, 0.19, 0.20))
        g.box((x0 + 0.2, y0 + 0.3, 0.62), (x0 + L - 0.2, y1 - 0.3, z0), (0.10, 0.10, 0.11))
        for xw in (x0 + 1.9, x0 + L - 1.9):
            for yy in (y0 + 0.42, y1 - 0.42): g.revolve([(0.0, -0.06), (0.52, -0.06), (0.52, 0.06), (0.0, 0.06)], 18, (0.09, 0.09, 0.10), 0.0, (xw, yy, 0.52), cap=False) if False else I.limb(g, (xw, yy - 0.06, 0.60), (xw, yy + 0.06, 0.60), 0.50, 0.50, (0.09, 0.09, 0.10), 18)
        n = 5; a = L / n
        for i in range(n):                                                                  # Abteiltueren mit Fenster, Trittbrett
            xm = x0 + (i + 0.5) * a; g.box((xm - 0.36, y1, 2.05), (xm + 0.36, y1 + 0.03, 2.85), (0.07, 0.09, 0.12)); g.box((xm - 0.42, y1, 1.12), (xm - 0.38, y1 + 0.035, 3.0), tuple(c * 0.7 for c in col)); g.box((xm + 0.38, y1, 1.12), (xm + 0.42, y1 + 0.035, 3.0), tuple(c * 0.7 for c in col))
            for dx in (-0.72, 0.72): g.box((xm + dx - 0.2, y1, 2.15), (xm + dx + 0.2, y1 + 0.03, 2.8), (0.07, 0.09, 0.12))
        g.box((x0 + 0.2, y1, 0.78), (x0 + L - 0.2, y1 + 0.3, 0.84), (0.20, 0.15, 0.10))
        for xb in (x0 - 0.28, x0 + L + 0.06):
            for yy in (y0 + 0.5, y1 - 0.5): g.box((xb, yy - 0.12, 0.92), (xb + 0.22, yy + 0.12, 1.16), (0.12, 0.12, 0.13))

    def _lok(self, g, x0):
        """Schlepptenderlok (vereinfacht), Schornstein vorn bei +x."""
        sw = (0.07, 0.075, 0.08); rot = (0.42, 0.10, 0.08); y = -3.2
        g.box((x0, y - 1.3, 0.75), (x0 + 9.6, y + 1.3, 1.15), rot); I.limb(g, (x0 + 2.6, y, 2.25), (x0 + 9.2, y, 2.25), 0.95, 0.95, sw, 22); g.box((x0, y - 1.38, 1.15), (x0 + 2.6, y + 1.38, 3.5), sw); g.box((x0 - 0.2, y - 1.45, 3.5), (x0 + 2.8, y + 1.45, 3.62), (0.12, 0.12, 0.13))
        I.limb(g, (x0 + 8.4, y, 3.1), (x0 + 8.4, y, 4.05), 0.24, 0.30, sw, 14); I.limb(g, (x0 + 5.6, y, 3.1), (x0 + 5.6, y, 3.55), 0.36, 0.30, (0.62, 0.50, 0.22), 14); g.box((x0 + 0.5, y + 1.39, 2.3), (x0 + 1.6, y + 1.41, 3.1), (0.10, 0.13, 0.16))
        for xw in (x0 + 3.4, x0 + 5.2, x0 + 7.0):
            for yy in (y - 0.78, y + 0.78): I.limb(g, (xw, yy - 0.07, 0.85), (xw, yy + 0.07, 0.85), 0.75, 0.75, rot, 22)
        for yy in (y - 0.78, y + 0.78): I.limb(g, (x0 + 8.8, yy - 0.06, 0.55), (x0 + 8.8, yy + 0.06, 0.55), 0.45, 0.45, rot, 18); g.box((x0 + 3.2, yy + (0.1 if yy > y else -0.16), 0.8), (x0 + 7.2, yy + (0.16 if yy > y else -0.1), 0.9), (0.6, 0.6, 0.62))
        g.box((x0 - 6.2, y - 1.35, 0.75), (x0 - 0.5, y + 1.35, 2.75), sw); g.box((x0 - 5.8, y - 1.0, 2.75), (x0 - 1.0, y + 1.0, 2.95), (0.05, 0.05, 0.05))
        for xw in (x0 - 5.2, x0 - 3.3, x0 - 1.5):
            for yy in (y - 0.78, y + 0.78): I.limb(g, (xw, yy - 0.06, 0.55), (xw, yy + 0.06, 0.55), 0.50, 0.50, rot, 18)
        self.schlot = (x0 + 8.4, y, 4.1)

    def _bahnhof(self):
        R = self.R; r = self.r; g = Geo(); bx, by = BHF
        boden(g, -160, -60, 160, -6.5, (0.34, 0.40, 0.20), 10.0, 0.0, r, 0.08); boden(g, -160, 24, 160, 90, (0.40, 0.42, 0.22), 10.0, 0.0, r, 0.08); boden(g, -160, 8.0, 160, 24, (0.62, 0.58, 0.50), 4.0, 0.0, r)
        boden(g, -160, -6.5, 160, 0.0, (0.36, 0.33, 0.30), 3.0, 0.02, r, 0.06)                                           # Schotterbett
        for yy in (-3.92, -2.48): g.box((-160, yy - 0.04, 0.2), (160, yy + 0.04, 0.34), (0.50, 0.50, 0.52))
        for xs in np.arange(-160, 160, 0.75): g.box((xs, -4.5, 0.06), (xs + 0.26, -1.9, 0.2), (0.22, 0.17, 0.12))
        g.box((-70, 0.0, 0.0), (70, 8.0, 0.42), (0.60, 0.58, 0.54)); g.box((-70, 0.0, 0.42), (70, 0.35, 0.44), (0.80, 0.78, 0.72))  # Bahnsteig mit heller Kante
        bau(g, 0.0, 17.5, 13.0, 34.0, 8.6, 90.0, (0.80, 0.70, 0.52), (0.44, 0.22, 0.17), stock=2, achsen=9)
        for xs in np.arange(-15, 15.1, 5.0): I.limb(g, (xs, 4.0, 0.42), (xs, 4.0, 4.0), 0.07, 0.06, (0.16, 0.20, 0.17), 10)   # Vordach auf Gusssaeulen
        g.box((-17.5, 3.5, 4.0), (17.5, 11.0, 4.14), (0.30, 0.26, 0.22))
        g.box((-3.2, 10.9, 4.6), (3.2, 10.98, 5.5), (0.92, 0.90, 0.84)); schrift(g, "Schwandorf", 0.62, (0.0, 10.86, 4.76), (1, 0, 0), (0, 0, 1), (0.08, 0.08, 0.09), font="LiberationSerif-Bold.ttf")
        for xs in (-40, -24, 24, 40):                                                                                    # Laternen, Baenke
            I.limb(g, (xs, 6.6, 0.42), (xs, 6.6, 3.6), 0.05, 0.04, (0.10, 0.11, 0.11)); g.box((xs - 0.16, 6.44, 3.6), (xs + 0.16, 6.76, 4.0), (0.95, 0.88, 0.66), 0.25)
        for xs in (-58, -47, 52, 61): I.limb(g, (xs, 30 + (xs % 7), 0.0), (xs, 30 + (xs % 7), 4.0), 0.25, 0.18, (0.28, 0.20, 0.13)); g.sphere((xs, 30 + (xs % 7), 6.0), 3.2, (0.20, 0.32, 0.14), 0.0, 12, 8)
        boden(g, -160, -14.0, 160, -6.5, (0.36, 0.33, 0.30), 3.0, 0.02, r, 0.06)                                          # zweites Gleis, Telegrafenmasten, Signal, Gueterschuppen, Ort hinter dem Bahnhof
        for yy in (-10.92, -9.48): g.box((-160, yy - 0.04, 0.2), (160, yy + 0.04, 0.34), (0.50, 0.50, 0.52))
        for xs in np.arange(-160, 160, 0.75): g.box((xs, -11.5, 0.06), (xs + 0.26, -8.9, 0.2), (0.22, 0.17, 0.12))
        for xs in np.arange(-150, 151, 50.0):
            I.limb(g, (xs, -16.0, 0.0), (xs, -16.0, 8.0), 0.13, 0.09, (0.30, 0.22, 0.14), 8); g.box((xs - 0.9, -16.05, 7.2), (xs + 0.9, -15.95, 7.32), (0.30, 0.22, 0.14)); g.box((xs - 0.7, -16.05, 6.7), (xs + 0.7, -15.95, 6.8), (0.30, 0.22, 0.14))
        I.limb(g, (62.0, -6.3, 0.0), (62.0, -6.3, 8.5), 0.10, 0.07, (0.88, 0.88, 0.86), 8); g.box((62.0, -6.36, 7.4), (63.9, -6.24, 7.75), (0.80, 0.16, 0.12)); g.box((63.5, -6.37, 7.4), (63.9, -6.23, 7.75), (0.92, 0.92, 0.90))
        ort.haus(g, -52.0, 16.0, 0.0, 9.0, 22.0, 4.6, 90.0, (0.46, 0.34, 0.24), (0.26, 0.24, 0.24), fenster=False); g.box((-63.5, 9.6, 0.0), (-40.5, 11.4, 1.1), (0.52, 0.50, 0.46))
        for i in range(46):
            hx_ = r.uniform(-150, 150); hy_ = r.uniform(42, 150)
            ort.haus(g, hx_, hy_, 0.0, r.uniform(7.5, 11), r.uniform(9, 13), r.uniform(5, 8), r.choice([0.0, 90.0]) + r.uniform(-6, 6), np.array(((0.80, 0.74, 0.60), (0.86, 0.70, 0.52), (0.74, 0.66, 0.52), (0.90, 0.84, 0.70))[int(r.integers(4))]) * r.uniform(0.9, 1.05), ((0.50, 0.24, 0.17), (0.42, 0.22, 0.16))[int(r.integers(2))], fenster=True, r=r, seiten=True)
        for i in range(70):
            tx_, ty_ = r.uniform(-158, 158), r.choice([r.uniform(-58, -19), r.uniform(30, 150)]); I.limb(g, (tx_, ty_, 0.0), (tx_, ty_, 3.4), 0.22, 0.15, (0.28, 0.20, 0.13), 8); g.sphere((tx_, ty_, 5.6), r.uniform(2.4, 3.6), np.array((0.20, 0.33, 0.14)) * r.uniform(0.8, 1.2), 0.0, 10, 7)
        self._lok(g, 34.0); self.wagen = []
        for i in range(6): x0 = 17.0 - i * 10.0; self._wagen(g, x0); self.wagen.append(x0)
        x0 = self.wagen[2]; schrift(g, KREIDE, 0.34, (x0 + 4.6, -1.79, 1.42), (-1, 0, 0), (0, 0, 1), (0.93, 0.93, 0.90), 0.25)       # Kreideschrift am Wagen (ERFUNDEN, dem Satz des Sprechers nachgebildet)
        self.kreide = (x0 + 4.6, -1.85, 1.65)
        # Menschen: Rekruten (Zivil, Hut, Pappkarton) in lockerer Reihe an der Bahnsteigkante, dahinter Angehoerige (winken); Rekruten in den Fenstern
        pk = Geo(); pk.box((-0.20, -0.14, 0.0), (0.20, 0.14, 0.26), (0.55, 0.42, 0.26)); pk.box((-0.21, -0.01, 0.0), (0.21, 0.01, 0.27), (0.30, 0.22, 0.14))
        def rekrut(h=None, **kw):
            f = ort.buerger(r=r, **({"h": h} if h else {}), **kw); return f
        for i, xs in enumerate(np.arange(-26.0, 12.0, 1.35)):
            if abs(xs - (-3.0)) < 0.8: continue
            yy = 1.5 + r.uniform(-0.25, 0.5); f = rekrut(hut=r.random() < 0.8, arms=((0.1, 0.25), (0.05, 0.1)) if r.random() < 0.6 else ((0.0, 0.0), (0.9, 1.4))); I.put(g, f, xs, yy, 0.42, -math.pi / 2 + r.uniform(-0.5, 0.5))
            if r.random() < 0.7: I.put(g, pk, xs + 0.35, yy - 0.1, 0.42, r.uniform(0, 3))
        for i in range(34):
            xs = r.uniform(-34, 22); yy = r.uniform(3.0, 7.4); frau = r.random() < 0.6
            f = ort.buerger(frau=frau, r=r, arms=((0.2, 0.4), (0.2, 0.4)), **({"h": r.uniform(1.15, 1.4), "hut": False} if (not frau and r.random() < 0.3) else {})); I.put(g, f, xs, yy, 0.42, -math.pi / 2 + r.uniform(-0.35, 0.35))
        # Winkende (bewegt): zwei Gestalten x NW Phasen des erhobenen Arms als Exemplar-Netze; drei Gruppen winken versetzt
        self.NW = 24; self.m_wink = [[], []]; W_ = []
        for i in range(48): W_.append((r.uniform(-34, 22), r.uniform(2.6, 7.4), 0.42, r.uniform(0.94, 1.04), *(np.array((1.0, 1.0, 1.0)) * r.uniform(0.75, 1.15) + r.uniform(-0.08, 0.08, 3)), int(r.random() < 0.6), int(r.integers(3))))
        self.wink = np.array(W_); tuch = Geo(); tuch.box((-0.07, -0.01, -0.02), (0.07, 0.01, 0.16), (0.95, 0.95, 0.93))
        for typ in (0, 1):
            for k in range(self.NW):
                ph = 2 * math.pi * k / self.NW; f = ort.buerger(frau=bool(typ), r=np.random.default_rng(40 + typ), coat=(0.50, 0.46, 0.44), arms=((2.55 + 0.30 * math.sin(ph), 0.35 + 0.30 * math.sin(ph + 1.2)), (0.15, 0.3)), spread=0.12 + 0.10 * math.cos(ph))
                if typ: I.add(f, tuch, I.tr(*f.hands[0]))
                self.m_wink[typ].append(R.mesh(fleck(gedreht(f, -math.pi / 2)), instances=np.zeros((48, 7), np.float32)))
        for x0 in self.wagen[:5]:
            for i in range(5):
                if r.random() < 0.55: f = rekrut(hut=r.random() < 0.6, arms=((2.4, 0.4), (0.2, 0.9)) if r.random() < 0.6 else ((0.4, 1.2), (0.4, 1.2))); I.put(g, f, x0 + (i + 0.5) * 9.2 / 5 + r.uniform(-0.1, 0.1), -2.25, 1.22, math.pi / 2 + r.uniform(-0.4, 0.4))
        w = front.augen(I.figur(h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=front.WENZL_HAAR, style="kurz", arms=((0.1, 0.2), (0.05, 0.1)), turn=0.5), True); wx, wy = -3.0, 1.75; I.put(g, w, wx, wy, 0.42, -math.pi / 2 + 0.2); I.put(g, pk, wx + 0.45, wy - 0.05, 0.42, 0.4)
        mu = ort.buerger(frau=True, r=np.random.default_rng(8), h=1.58, coat=(0.30, 0.26, 0.30), arms=((1.25, 0.5), (0.3, 0.9)), nod=-0.1); I.put(g, mu, wx - 0.62, wy + 0.12, 0.42, 0.1)          # die Mutter (Sinnbild), Hand an seinem Arm
        for (kx, ky) in ((-12.0, 5.6), (9.0, 6.4), (-30.0, 6.0)):                                                                      # Gepaeckkarren, Koffer, Milchkannen
            g.box((kx - 0.9, ky - 0.5, 0.42 + 0.35), (kx + 0.9, ky + 0.5, 0.42 + 0.45), (0.36, 0.27, 0.17)); g.box((kx - 0.6, ky - 0.4, 0.87), (kx + 0.2, ky + 0.1, 1.25), (0.44, 0.30, 0.18)); g.box((kx + 0.25, ky - 0.3, 0.87), (kx + 0.8, ky + 0.3, 1.12), (0.30, 0.24, 0.20))
            for sd in (-1, 1): I.limb(g, (kx + sd * 0.7, ky - 0.56, 0.42 + 0.26), (kx + sd * 0.7, ky - 0.5, 0.42 + 0.26), 0.26, 0.26, (0.20, 0.15, 0.10), 14); I.limb(g, (kx + sd * 0.7, ky + 0.5, 0.68), (kx + sd * 0.7, ky + 0.56, 0.68), 0.26, 0.26, (0.20, 0.15, 0.10), 14)
        for i in range(7): mx_ = 14.0 + (i % 4) * 0.5; my_ = 6.6 + (i // 4) * 0.5; g.revolve([(0.0, 0.0), (0.17, 0.0), (0.17, 0.42), (0.10, 0.52), (0.10, 0.6), (0.0, 0.6)], 12, (0.62, 0.64, 0.66), 0.0, (mx_, my_, 0.42))
        for x0 in self.wagen[:5]:                                                                                                     # Gruen und Baender an den Wagen
            for i in range(6): xg = x0 + (i + 0.5) * 9.2 / 6; g.sphere((xg, -1.80, 3.12 - 0.12 * math.sin(i * 1.1)), 0.13, (0.18, 0.36, 0.14), 0.0, 8, 5); g.box((xg - 0.02, -1.83, 2.9), (xg + 0.02, -1.81, 3.1), (0.92, 0.93, 0.95) if i % 2 else (0.30, 0.52, 0.82))
        self.b_wenzl = (wx, wy, 0.42 + 1.62); self.m_bhf = R.mesh(g); self.b_mitte = (0.0, 0.0, 0.0)
        self.m_dampf = R.dampf(0.87); self.m_wolken = R.mesh(wolken(3)); self.m_decke = R.mesh(wolken(5, 150, 0.5, 1.9))
        k = Geo(); hz = lambda az: 40.0 + 55.0 * front._rausch(np.array(az * 9.0), np.array(0.0), 160.0, 21) + 30.0 * front._rausch(np.array(az * 9.0), np.array(50.0), 40.0, 22)
        kamm(k, (0, 0), 1500.0, 0, 360, lambda az: float(hz(az)), (0.50, 0.60, 0.52), col_oben=(0.40, 0.52, 0.46)); kamm(k, (0, 0), 1250.0, 0, 360, lambda az: float(hz(az + 77) * 0.55), (0.44, 0.56, 0.40), col_oben=(0.34, 0.48, 0.34)); self.m_bkul = R.mesh(k)

    def himmel(self, cam, mesh, alpha=0.8):
        e = cam.eye; self.R.draw(mesh, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=alpha, lit=0.0, depth_write=False)
    # ---------------------------------------------------------------------------------------- Meldestelle (August 1914)
    def _melde(self):
        """Kriegsfreiwillige melden sich: Schlange vor dem Schreibtisch am Kasernentor, Eintrag in die Liste, aerztliche Musterung (Messlatte), Kammer mit Uniformstapeln.
        Ort und Einzelheiten sind Annahme (wo Wenzl sich meldete, ist nicht bekannt); Ablauf nach dem ueblichen Gang 1914: melden, mustern, eintragen, einkleiden."""
        R = self.R; r = np.random.default_rng(88); g = Geo(); ox, oy = MEL; P = lambda x, y, z=0.0: (ox + x, oy + y, z)
        boden(g, ox - 60, oy - 60, ox + 60, oy + 0.0, (0.52, 0.49, 0.44), 1.2, 0.0, r, 0.08, col2=(0.46, 0.44, 0.41))
        wand = (0.80, 0.74, 0.60); g.box(P(-30, 0, 0), P(30, 12, 11.0), wand); g.box(P(-30.3, -0.25, 0), P(30.3, 0.0, 1.1), (0.55, 0.52, 0.47)); g.box(P(-30.4, -0.4, 11.0), P(30.4, 12.4, 11.5), (0.62, 0.58, 0.50))
        g.tris([[P(-30.4, -0.4, 11.5), P(30.4, -0.4, 11.5), P(30.4, 6, 16.0)], [P(-30.4, -0.4, 11.5), P(30.4, 6, 16.0), P(-30.4, 6, 16.0)]], (0.42, 0.20, 0.16))
        for st in range(3):
            for a in range(-9, 10):
                if st == 0 and abs(a) <= 0: continue
                x = a * 3.0; z0 = 1.9 + st * 3.1; g.box(P(x - 0.62, -0.06, z0 - 0.08), P(x + 0.62, 0.0, z0 + 1.88), (0.90, 0.88, 0.80)); g.box(P(x - 0.5, -0.09, z0), P(x + 0.5, -0.05, z0 + 1.8), (0.14, 0.16, 0.20))
        g.box(P(-1.7, -0.12, 0), P(1.7, 0.0, 3.5), (0.42, 0.40, 0.38)); g.box(P(-1.4, -0.16, 0), P(1.4, -0.1, 3.2), (0.10, 0.09, 0.08))                       # Tor, offen
        g.box(P(-4.2, -0.14, 3.75), P(4.2, -0.04, 4.75), (0.93, 0.91, 0.84)); schrift(g, "Meldestelle für Freiwillige", 0.52, P(0, -0.16, 4.0), (1, 0, 0), (0, 0, 1), (0.10, 0.09, 0.09), 0.0, font="LiberationSerif-Bold.ttf")
        for (x, c) in ((-6.5, (0.88, 0.80, 0.62)), (-8.0, (0.84, 0.30, 0.24)), (9.5, (0.88, 0.80, 0.62))): g.box(P(x - 0.45, -0.03, 1.5), P(x + 0.45, 0.0, 2.8), c); g.box(P(x - 0.33, -0.04, 2.45), P(x + 0.33, -0.03, 2.62), (0.12, 0.11, 0.10))   # Anschlaege
        for sd in (-1, 1):                                                                                                               # weiss-blaue Schilderhaeuser
            x = sd * 3.3; g.box(P(x - 0.55, -1.5, 0), P(x + 0.55, -0.4, 2.4), (0.90, 0.90, 0.92))
            for k in range(6): g.box(P(x - 0.56, -1.51, k * 0.4), P(x + 0.56, -1.49, k * 0.4 + 0.2), (0.30, 0.52, 0.82))
            g.tris([[P(x - 0.7, -1.6, 2.4), P(x + 0.7, -1.6, 2.4), P(x, -0.95, 3.0)]], (0.25, 0.25, 0.28)); I.put(g, front.soldat(h=1.80, coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24)), ox + x + sd * 1.0, oy - 1.3, 0.0, -math.pi / 2)
        # Schreibtisch im Freien: Feldwebel sitzt und schreibt, Schreiber steht daneben, die Liste liegt offen
        tx, ty = 0.0, -5.2; g.box(P(tx - 1.3, ty - 0.5, 0.74), P(tx + 1.3, ty + 0.5, 0.80), (0.40, 0.29, 0.18))
        for (a, b) in ((-1.2, -0.42), (1.2, -0.42), (-1.2, 0.42), (1.2, 0.42)): g.box(P(tx + a - 0.04, ty + b - 0.04, 0), P(tx + a + 0.04, ty + b + 0.04, 0.74), (0.34, 0.24, 0.15))
        g.box(P(tx - 0.42, ty - 0.3, 0.80), P(tx + 0.42, ty + 0.3, 0.83), (0.93, 0.91, 0.84)); g.box(P(tx - 0.01, ty - 0.3, 0.83), P(tx + 0.01, ty + 0.3, 0.835), (0.3, 0.25, 0.2))
        for k in range(9): g.box(P(tx - 0.36, ty + 0.22 - k * 0.055, 0.831), P(tx - 0.06 - 0.1 * (k % 3 == 2), ty + 0.235 - k * 0.055, 0.833), (0.2, 0.2, 0.3)); g.box(P(tx + 0.06, ty + 0.22 - k * 0.055, 0.831), P(tx + 0.3, ty + 0.235 - k * 0.055, 0.833), (0.2, 0.2, 0.3)) if k < 4 else None
        g.box(P(tx + 0.7, ty - 0.1, 0.80), P(tx + 0.82, ty + 0.02, 0.9), (0.10, 0.10, 0.14)); g.box(P(tx - 1.1, ty - 0.3, 0.80), P(tx - 0.7, ty + 0.25, 0.92), (0.86, 0.84, 0.78))                           # Tintenfass, Papierstoss
        g.box(P(tx - 0.25, ty + 0.75, 0.0), P(tx + 0.25, ty + 1.2, 0.46), (0.36, 0.26, 0.16))
        I.put(g, front.soldat(h=1.78, sit=True, seat=0.46, nod=0.3, coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24), reach=((0.42, 0.12, 0.86), (0.40, -0.10, 0.86))), ox + tx, oy + ty + 0.95, 0.0, -math.pi / 2)
        I.put(g, front.soldat(h=1.74, coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24), arms=((0.9, 1.5), (0.1, 0.2)), nod=0.2), ox + tx + 1.9, oy + ty + 0.7, 0.0, -math.pi * 0.7)
        # Wenzl am Tisch: Muetze in der Linken, beugt sich vor und unterschreibt
        wx, wy = tx + 0.1, ty - 0.95; w = front.augen(I.figur(h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=front.WENZL_HAAR, style="kurz", lean=0.22, nod=0.25, reach=(None, (0.46, -0.10, 0.90))), True); mz = Geo(); mz.revolve([(0.0, 0.0), (0.13, 0.0), (0.13, 0.05), (0.0, 0.07)], 14, (0.27, 0.25, 0.21)); I.add(w, mz, I.tr(*np.asarray(w.hands[0], float)) @ I.ry(1.2))
        I.put(g, w, ox + wx, oy + wy, 0.0, math.pi / 2); self.m_wenzl = (ox + wx, oy + wy, 1.60)
        # die Schlange: junge Maenner in Zivil, manche mit Pappkoffer oder Buendel; erst gerade nach Sueden, dann die Mauer entlang nach Osten
        Q = [(wx + 0.05 * math.sin(k * 2.1), wy - 1.0 - 0.95 * k) for k in range(9)]; Q += [(wx + 0.9 + 0.95 * k, wy - 9.3 + 0.12 * math.sin(k * 1.7)) for k in range(26)]
        for k, (x, y) in enumerate(Q):
            zu = math.atan2((Q[k - 1][1] if k else ty) - y, (Q[k - 1][0] if k else tx) - x) + r.uniform(-0.25, 0.25); typ = r.integers(4)
            f = ort.buerger(r=r, hut=r.random() < 0.75, h=r.uniform(1.62, 1.82), arms=((0.05, 0.1), (0.05, 0.1)) if typ else ((0.3, 1.3), (0.3, 1.3)), turn=r.uniform(-0.5, 0.5), nod=r.uniform(0, 0.15)); I.put(g, f, ox + x, oy + y, 0.0, zu)
            if typ == 1: g.box(P(x + 0.3, y - 0.18, 0.0), P(x + 0.48, y + 0.32, 0.36), (0.44, 0.30, 0.18))
            if typ == 2: g.sphere(P(x - 0.32, y + 0.1, 0.22), 0.22, (0.62, 0.58, 0.48), 0.0, 8, 6)
        # Musterung: Messlatte an der Wand, Arzt im weissen Kittel, ein Mann in Hemdsaermeln wird gemessen; zwei warten
        ax = 8.0; g.box(P(ax - 0.04, -0.5, 0), P(ax + 0.04, -0.42, 2.15), (0.86, 0.80, 0.62)); g.box(P(ax - 0.5, -0.9, 0), P(ax + 0.5, -0.3, 0.06), (0.40, 0.30, 0.20)); g.box(P(ax - 0.22, -0.85, 1.74), P(ax + 0.22, -0.45, 1.77), (0.40, 0.30, 0.20))
        for k in range(21): g.box(P(ax - 0.045, -0.51, 0.1 * k), P(ax + (0.045 if k % 5 else 0.09), -0.5, 0.1 * k + 0.008), (0.1, 0.1, 0.1))
        I.put(g, front.augen(I.figur(h=1.72, coat=(0.90, 0.88, 0.82), legs=(0.26, 0.24, 0.22), style="kurz", collar=False)), ox + ax, oy - 0.72, 0.0, -math.pi / 2)
        I.put(g, front.augen(I.figur(h=1.76, coat=(0.94, 0.94, 0.92), legs=(0.20, 0.20, 0.22), hair=(0.6, 0.6, 0.6), style="kurz", arms=((1.5, 0.6), (0.1, 0.2)))), ox + ax + 0.95, oy - 1.0, 0.0, math.pi * 0.85)
        for k in range(3): I.put(g, ort.buerger(r=r, hut=False, coat=(0.88, 0.86, 0.80)), ox + ax + 2.4 + k * 0.9, oy - 1.2 - 0.2 * (k % 2), 0.0, math.pi)
        g.box(P(ax + 1.6, -0.9, 0), P(ax + 2.4, -0.4, 0.75), (0.40, 0.29, 0.18)); g.box(P(ax + 1.75, -0.8, 0.75), P(ax + 2.25, -0.5, 0.95), (0.25, 0.2, 0.18))
        # Kammer: Tisch mit gefalteten feldgrauen Roecken, Stiefelreihe; ein Unteroffizier gibt aus, zwei gehen eingekleidet-beladen zum Tor
        kx = -9.0; g.box(P(kx - 2.2, -3.2, 0.74), P(kx + 2.2, -2.2, 0.80), (0.40, 0.29, 0.18))
        for (a, b) in ((-2.1, -3.1), (2.1, -3.1), (-2.1, -2.3), (2.1, -2.3)): g.box(P(kx + a - 0.04, b - 0.04, 0), P(kx + a + 0.04, b + 0.04, 0.74), (0.34, 0.24, 0.15))
        for k in range(7):
            for j in range(int(r.integers(2, 6))): g.box(P(kx - 2.0 + k * 0.6, -3.05, 0.80 + j * 0.07), P(kx - 1.5 + k * 0.6, -2.4, 0.86 + j * 0.07), tuple(np.array(front.FELDGRAU) * r.uniform(0.92, 1.08)))
        for k in range(8): g.box(P(kx - 2.0 + k * 0.5, -1.7, 0.0), P(kx - 1.82 + k * 0.5, -1.4, 0.42), (0.10, 0.08, 0.07)); g.box(P(kx - 2.0 + k * 0.5, -1.95, 0.0), P(kx - 1.82 + k * 0.5, -1.7, 0.10), (0.10, 0.08, 0.07))
        I.put(g, front.soldat(h=1.78, coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24), arms=((1.2, 0.5), (1.2, 0.5))), ox + kx, oy - 1.75, 0.0, -math.pi / 2)
        for (x, y, zu) in ((kx + 0.2, -4.2, math.pi / 2), (kx - 3.6, -3.0, 0.5), (kx - 5.2, -1.6, 0.9)):
            f = ort.buerger(r=r, hut=False, arms=((1.15, 0.9), (1.15, 0.9))); bd = Geo(); bd.box((0.22, -0.26, 0.98), (0.52, 0.26, 1.16), front.FELDGRAU); bd.box((0.24, -0.2, 1.16), (0.48, 0.2, 1.22), (0.10, 0.08, 0.07)); I.add(f, bd, np.eye(4)); I.put(g, f, ox + x, oy + y, 0.0, zu)
        for i in range(16):                                                                                                               # Zuschauer: Frauen, Kinder, Alte am Rand
            x, y = r.uniform(4, 26), r.uniform(-19, -14.5); I.put(g, ort.buerger(frau=r.random() < 0.65, r=r, **({"h": r.uniform(1.05, 1.35), "hut": False} if r.random() < 0.25 else {})), ox + x, oy + y, 0.0, math.pi / 2 + r.uniform(-0.5, 0.5))
        for (x, y) in ((-16, -7), (15, -3.5), (-22, -3)): I.limb(g, P(x, y, 0), P(x, y, 3.0), 0.22, 0.16, (0.25, 0.19, 0.13), 8); g.sphere(P(x, y, 5.2), 2.6, (0.28, 0.40, 0.18), 0.0, 12, 8); g.sphere(P(x + 1.2, y + 0.6, 4.4), 1.8, (0.25, 0.37, 0.16), 0.0, 10, 7)
        self.m_melde = R.mesh(g); k = Geo(); kamm(k, tuple(MEL), 420.0, 0, 360, lambda az: 14.0 + 10.0 * float(front._rausch(np.array(az * 9.0), np.array(3.0), 17.0, 61)), (0.62, 0.60, 0.56), col_oben=(0.50, 0.40, 0.36), n=240); self.m_mkul = R.mesh(k)
    def melde_schatten(self): self.R.sonne([self.m_melde], center=(MEL[0], MEL[1] - 6, 0), radius=45.0, soft=0.12)
    def melde_bild(self, cam):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0012); self.himmel(cam, self.m_wolken, 0.8); R.draw(self.m_mkul, lit=0.0); R.draw(self.m_melde)

    def bahnhof_licht(self):
        import gemein; gemein.licht(self.R, sonne=(118.0, 34.0)); e = self.R.env; e["skyCol"] = tuple(c * 1.7 for c in e["skyCol"]); e["gndCol"] = tuple(c * 2.2 for c in e["gndCol"]); self.R.lights = []
    def bahnhof_schatten(self):
        if not hasattr(self, "m_bsch"): self.m_bsch = self.R.mesh(schattenkoerper([(w[0], w[1], 0.42) for w in self.wink]))
        self.R.sonne([self.m_bhf, self.m_bsch], center=(0, 2, 0), radius=95.0, soft=0.12)
    def bahnhof_bild(self, cam, t=0.0):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0011); self.himmel(cam, self.m_wolken, 0.8); R.draw(self.m_bkul, lit=0.0); R.draw(self.m_bhf); sx, sy, sz = self.schlot; fr = int(round(t * 30))
        for typ in (0, 1):
            for gr_ in range(3):
                W_ = self.wink[(self.wink[:, 7] == typ) & (self.wink[:, 8] == gr_)]
                if len(W_): R.draw(R.instances(self.m_wink[typ][(fr + gr_ * 8 + typ * 5) % self.NW], W_[:, :7]))
        for k in range(22):                                                                   # Dampf: langsam steigende, wachsende Ballen (stetig in t)
            u = ((t * 0.16 + k / 22.0) % 1.0); R.draw(self.m_dampf, I.place(sx - 6.0 * u * u + 0.5 * math.sin(k * 2.4), sy + 0.6 * math.sin(k * 1.7) * u, sz + 0.3 + 9.0 * u, 0.0, 0.35 + 2.4 * u), alpha=0.5 * (1 - u) * min(1.0, u * 8), lit=0.6, depth_write=False)

    # ---------------------------------------------------------------------------------------- Schulhof in Muenchen (September/Oktober 1914)
    def _hof(self):
        R = self.R; r = self.r; g = Geo(); ox, oy = HOF
        boden(g, ox - 110, oy - 75, ox + 110, oy + 60, (0.56, 0.52, 0.45), 2.0, 0.0, r, 0.05, col2=(0.50, 0.47, 0.42)); boden(g, ox - 260, oy - 200, ox + 260, oy - 75, (0.50, 0.50, 0.48), 15.0, -0.02, r, 0.05)
        boden(g, ox - 260, oy + 60, ox + 260, oy + 220, (0.50, 0.50, 0.48), 15.0, -0.02, r, 0.05); boden(g, ox - 260, oy - 75, ox - 110, oy + 60, (0.50, 0.50, 0.48), 15.0, -0.02, r, 0.05); boden(g, ox + 110, oy - 75, ox + 260, oy + 60, (0.50, 0.50, 0.48), 15.0, -0.02, r, 0.05)
        bau(g, ox, oy + 50.0, 15.0, 96.0, 15.5, 90.0, (0.84, 0.78, 0.62), (0.42, 0.22, 0.17), stock=4, achsen=24)               # Schulhaus (Nordseite), zwei Fluegel
        bau(g, ox - 88.0, oy + 12.0, 14.0, 62.0, 14.5, 0.0, (0.80, 0.74, 0.60), (0.40, 0.21, 0.17), stock=4, achsen=15); bau(g, ox + 88.0, oy + 12.0, 14.0, 62.0, 14.5, 0.0, (0.86, 0.80, 0.66), (0.44, 0.23, 0.17), stock=4, achsen=15)
        g.box((ox - 6, oy + 42.3, 0.0), (ox + 6, oy + 42.6, 5.2), (0.74, 0.68, 0.56)); g.box((ox - 1.4, oy + 42.2, 0.0), (ox + 1.4, oy + 42.35, 3.2), (0.28, 0.19, 0.12)); schrift(g, "Volksschule", 0.9, (ox, oy + 42.25, 3.75), (1, 0, 0), (0, 0, 1), (0.16, 0.14, 0.13), font="LiberationSerif-Bold.ttf")
        for (a, b) in (((ox - 110, oy - 75), (ox - 9, oy - 75)), ((ox + 9, oy - 75), (ox + 110, oy - 75))): g.box((a[0], a[1] - 0.25, 0.0), (b[0], b[1] + 0.25, 2.2), (0.72, 0.66, 0.56)); g.box((a[0], a[1] - 0.32, 2.2), (b[0], b[1] + 0.32, 2.36), (0.50, 0.30, 0.24))
        for xs in (-100, -60, 60, 100):                                                                                         # Kastanien am Rand
            for yy in (-66,): I.limb(g, (ox + xs, oy + yy, 0.0), (ox + xs, oy + yy, 4.2), 0.3, 0.2, (0.28, 0.20, 0.13)); g.sphere((ox + xs, oy + yy, 7.0), 4.4, (0.30, 0.34, 0.14), 0.0, 12, 8); g.sphere((ox + xs + 2.2, oy + yy + 1.0, 5.6), 3.0, (0.36, 0.32, 0.13), 0.0, 10, 7)
        for hx in np.arange(-240, 241, 40.0):                                                                                   # Stadthaeuser ringsum (nur Kulisse)
            for hy in (-120, -160, 110, 150):
                if abs(hx) < 30 and hy == -120: continue
                ort.haus(g, ox + hx + r.uniform(-6, 6), oy + hy, 0.0, r.uniform(14, 22), r.uniform(26, 34), r.uniform(12, 17), 90.0, np.array((0.78, 0.72, 0.60)) * r.uniform(0.85, 1.05), (0.40, 0.22, 0.17), fenster=True, r=r, seiten=True)
        # Podest fuer den Koenig (Suedseite, vor dem Tor), Fahnen weiss-blau
        px_, py_ = ox, oy - 62.0; g.box((px_ - 3.0, py_ - 2.0, 0.0), (px_ + 3.0, py_ + 2.0, 0.7), (0.42, 0.30, 0.20)); g.box((px_ - 3.1, py_ + 1.9, 0.0), (px_ + 3.1, py_ + 2.05, 0.72), (0.78, 0.82, 0.92))
        for sd in (-1, 1):
            fx = px_ + sd * 4.2; I.limb(g, (fx, py_, 0.0), (fx, py_, 7.5), 0.06, 0.04, (0.86, 0.86, 0.84), 8)
        self.fahnen = [(px_ - 4.2, py_), (px_ + 4.2, py_)]; self.NF = 45; self.m_fahne = []                                        # Fahnen wehen: NF Phasen
        for k in range(self.NF):
            fg = Geo(); ph = 2 * math.pi * k / self.NF; nx = 12; U = np.linspace(0, 1, nx + 1); Yw = 0.16 * U * np.sin(U * 5.0 - ph) + 0.05 * U * np.sin(U * 11.0 - 2 * ph)
            for q in range(6):
                z1_, z0_ = 7.4 - q * 0.42, 7.4 - (q + 1) * 0.42; c_ = (0.92, 0.93, 0.95) if q % 2 == 0 else (0.30, 0.52, 0.82)
                for i_ in range(nx):
                    a_, b_ = (0.06 + 1.9 * U[i_], Yw[i_]), (0.06 + 1.9 * U[i_ + 1], Yw[i_ + 1]); Q_ = [(a_[0], a_[1], z0_), (b_[0], b_[1], z0_), (b_[0], b_[1], z1_), (a_[0], a_[1], z1_)]; fg.quads([Q_, Q_[::-1]], c_)
            self.m_fahne.append(R.mesh(fg))
        for i in range(40):
            tx_, ty_ = ox + r.uniform(-250, 250), oy + r.choice([r.uniform(-195, -85), r.uniform(70, 210)]); I.limb(g, (tx_, ty_, 0.0), (tx_, ty_, 4.0), 0.25, 0.17, (0.28, 0.20, 0.13), 8); g.sphere((tx_, ty_, 7.0), r.uniform(3.0, 4.6), np.array((0.34, 0.36, 0.15)) * r.uniform(0.8, 1.2), 0.0, 10, 7)
        # Koenig Ludwig III. (69 J.): gedrungen, weisser Vollbart, runde Brille, hohe Stirn, hellblauer Generalsrock mit Orden – nach den bekannten Bildnissen, vereinfacht
        kg = front.soldat(muetze=False, nah=True, coat=(0.36, 0.50, 0.72), legs=(0.14, 0.15, 0.20), h=1.66, hair=tuple(np.array(I.SKIN) * 1.0), style="kurz", arms=((0.1, 0.2), (0.15, 0.3))); hr = kg.hr; ex = Geo()
        for (bx_, by_, bz_, br_) in ((0.55, 0.0, -0.62, 0.52), (0.50, 0.34, -0.50, 0.40), (0.50, -0.34, -0.50, 0.40), (0.62, 0.0, -0.95, 0.40), (0.30, 0.62, -0.25, 0.30), (0.30, -0.62, -0.25, 0.30), (0.80, 0.22, -0.33, 0.17), (0.80, -0.22, -0.33, 0.17)):
            ex.sphere((hr * bx_, hr * by_, hr * bz_), hr * br_, (0.93, 0.93, 0.91), 0.0, 10, 7)
        for (bx_, by_, bz_, br_) in ((-0.62, 0.50, 0.0, 0.50), (-0.62, -0.50, 0.0, 0.50), (-0.85, 0.0, -0.05, 0.50), (-0.1, 0.86, 0.05, 0.30), (-0.1, -0.86, 0.05, 0.30)): ex.sphere((hr * bx_, hr * by_, hr * bz_), hr * br_, (0.93, 0.93, 0.91), 0.0, 10, 7)   # weisser Haarkranz, Oberkopf kahl
        for sd in (1, -1):
            n_ = 14; C_ = [(hr * 0.975, sd * hr * 0.36 + math.cos(a_) * hr * 0.19, hr * 0.10 + math.sin(a_) * hr * 0.19) for a_ in np.linspace(0, 2 * math.pi, n_, endpoint=False)]
            for k_ in range(n_): I.limb(ex, C_[k_], C_[(k_ + 1) % n_], hr * 0.022, hr * 0.022, (0.70, 0.58, 0.25), 5)
            I.limb(ex, (hr * 0.95, sd * hr * 0.55, hr * 0.12), (hr * 0.2, sd * hr * 0.98, hr * 0.14), hr * 0.018, hr * 0.018, (0.70, 0.58, 0.25), 5)
        I.limb(ex, (hr * 0.99, -hr * 0.17, hr * 0.12), (hr * 0.99, hr * 0.17, hr * 0.12), hr * 0.02, hr * 0.02, (0.70, 0.58, 0.25), 5); I.add(kg, ex, kg.Hd)
        od = Geo(); s_ = kg.s; od.sphere((0.215 * s_, 0.07 * s_, 0.50 * s_), 0.03 * s_, (0.90, 0.78, 0.30), 0.3, 8, 6); od.sphere((0.21 * s_, 0.12 * s_, 0.46 * s_), 0.022 * s_, (0.92, 0.92, 0.95), 0.3, 8, 6); I.add(kg, od, kg.T)
        I.add(g, kg, I.place(px_, py_ + 0.6, 0.7, math.pi / 2) @ I.sc(1.12, 1.22, 1.0))
        for dx in (-1.7, 1.6, -2.6): I.put(g, front.soldat(coat=(0.26, 0.34, 0.50), legs=(0.16, 0.18, 0.24), h=1.78), px_ + dx, py_ - 0.5, 0.7, math.pi / 2)
        for i in range(46):                                                                                                     # Zuschauer an der Mauer, Offiziere vor den Bataillonen, Wagen mit Strohsaecken
            zx = ox + r.choice([-1, 1]) * r.uniform(9, 60); I.put(g, ort.buerger(frau=r.random() < 0.6, r=r, **({"h": r.uniform(1.1, 1.4), "hut": False} if r.random() < 0.2 else {})), zx, oy - 72.0 + r.uniform(-1.2, 1.0), 0.0, math.pi / 2 + r.uniform(-0.3, 0.3))
        for b in range(3): I.put(g, front.soldat(h=1.80, arms=((0.05, 0.1), (0.9, 2.1))), ox + (b - 1) * 33.0, oy - 49.0, 0.0, -math.pi / 2); I.put(g, front.soldat(h=1.78), ox + (b - 1) * 33.0 + 15.5, oy - 46.0, 0.0, -math.pi / 2)
        wx_, wy_ = ox + 56.0, oy + 36.0; g.box((wx_ - 2.0, wy_ - 0.9, 0.75), (wx_ + 2.0, wy_ + 0.9, 0.9), (0.38, 0.28, 0.17))
        for sx_ in (-1.4, 1.4):
            for sy_ in (-1.0, 0.94): I.limb(g, (wx_ + sx_, wy_ + sy_, 0.55), (wx_ + sx_, wy_ + sy_ + 0.06, 0.55), 0.55, 0.55, (0.22, 0.16, 0.10), 16)
        for i in range(14): sx_ = r.uniform(-1.6, 1.6); sy_ = r.uniform(-0.6, 0.6); sk = Geo(); sk.sphere((0, 0, 0), 1.0, np.array((0.80, 0.72, 0.50)) * r.uniform(0.9, 1.05), 0.0, 10, 6); I.add(g, sk, I.tr(wx_ + sx_, wy_ + sy_, 1.05 + 0.22 * (i % 3)) @ I.rz(r.uniform(0, 3)) @ I.sc(0.55, 0.32, 0.17))
        for i in range(20): sk = Geo(); sk.sphere((0, 0, 0), 1.0, np.array((0.80, 0.72, 0.50)) * r.uniform(0.9, 1.05), 0.0, 10, 6); I.add(g, sk, I.tr(ox + 30.0 + r.uniform(0, 14), oy + 40.4 + r.uniform(-0.5, 0.5), 0.17 + 0.3 * (i % 3)) @ I.rz(r.uniform(-0.3, 0.3)) @ I.sc(0.55, 0.32, 0.17))
        ph_ = Geo(); ph_.revolve([(0.118, 0.02), (0.122, 0.08), (0.116, 0.13), (0.10, 0.17), (0.075, 0.195), (0.04, 0.208), (0.0, 0.212)], 32, (0.10, 0.10, 0.11)); ph_.revolve([(0.018, 0.205), (0.014, 0.26), (0.0, 0.31)], 10, (0.80, 0.66, 0.28), 0.2); ph_.box((0.095, -0.05, 0.05), (0.125, 0.05, 0.13), (0.80, 0.66, 0.28), 0.2)
        ph_.box((0.10, -0.11, 0.0), (0.19, 0.11, 0.022), (0.10, 0.10, 0.11)); ph2 = Geo(); I.add(ph2, ph_, I.sc(0.82, 0.82, 0.82)); self.m_pickel = R.mesh(ph2)                                 # Pickelhaube (fehlt – wird nur als Schemen gezeigt)
        self.koenig = (px_, py_ + 0.6, 0.7 + 1.66)
        self.m_hof = R.mesh(g)
        k = Geo(); c_ = (ox, oy); hz = lambda az: 14.0 + 16.0 * (front._rausch(np.array(az * 30.0), np.array(0.0), 9.0, 31) > 0.5) + 10.0 * front._rausch(np.array(az * 30.0), np.array(9.0), 31.0, 32)     # Daecher der Stadt
        kamm(k, c_, 520.0, 0, 360, lambda az: float(hz(az)), (0.62, 0.60, 0.60), col_oben=(0.56, 0.46, 0.44), n=420)
        def turm(az, d_, b_, h_, haube, col=(0.52, 0.42, 0.40)):
            x_, y_ = ox + math.sin(math.radians(az)) * d_, oy + math.cos(math.radians(az)) * d_; k.box((x_ - b_ / 2, y_ - b_ / 2, 0), (x_ + b_ / 2, y_ + b_ / 2, h_), col)
            if haube == "welsch": k.sphere((x_, y_, h_ + b_ * 0.25), b_ * 0.62, (0.36, 0.48, 0.44), 0.0, 14, 8); k.revolve([(b_ * 0.2, 0.0), (0.02, b_ * 0.7)], 8, (0.36, 0.48, 0.44), 0.0, (x_, y_, h_ + b_ * 0.8))
            else: k.revolve([(b_ * 0.62, 0.0), (0.02, b_ * 2.6)], 4, (0.36, 0.44, 0.42), 0.0, (x_, y_, h_))
        turm(-22.0, 640.0, 11.0, 88.0, "welsch"); turm(-19.3, 640.0, 11.0, 88.0, "welsch"); k.box((ox + math.sin(math.radians(-20.6)) * 600 - 22, oy + math.cos(math.radians(-20.6)) * 600 - 12, 0), (ox + math.sin(math.radians(-20.6)) * 600 + 22, oy + math.cos(math.radians(-20.6)) * 600 + 40, 46), (0.52, 0.40, 0.38))   # Frauenkirche (Sinnbild)
        turm(14.0, 600.0, 9.0, 70.0, "spitz"); turm(38.0, 560.0, 8.0, 56.0, "spitz"); turm(-48.0, 590.0, 8.0, 62.0, "spitz", (0.60, 0.56, 0.50)); turm(150.0, 560.0, 8.0, 60.0, "spitz"); turm(205.0, 600.0, 9.0, 64.0, "spitz")
        self.m_hkul = R.mesh(k); self.tint = np.clip(1.0 + r.normal(0, 0.05, (3000, 1)) + r.normal(0, 0.02, (3000, 3)), 0.86, 1.14); self.sway = r.uniform(0, 6.28, 3000)
        # 12 Kompanien je 250 Mann (25 Rotten x 10 Glieder), Blick nach Sueden (zum Podest); 3 Bataillone nebeneinander, 4 Kompanien hintereinander
        P = []; komp = []
        for b in range(3):
            for k in range(4):
                cx = ox + (b - 1) * 33.0; cy = oy - 44.0 + k * 17.5
                for gl in range(10):
                    for ro in range(25): P.append((cx + (ro - 12) * 1.05 + r.uniform(-0.05, 0.05), cy + gl * 1.25 + r.uniform(-0.05, 0.05))); komp.append(b * 4 + k)
        self.P = np.array(P); self.komp = np.array(komp); n = len(P); self.los = r.random(n); self.los2 = r.random(n); self.gr = r.uniform(0.93, 1.05, n)
        self.i_wenzl = int(np.where(self.komp == 1)[0][12]); self.gr[self.i_wenzl] = 0.99                                    # 2. Kompanie, erstes Glied, Mitte
        f = front.soldat(arms=((0.05, 0.1), (0.05, 0.1))); self.m_mann = R.mesh(fleck(gedreht(f, -math.pi / 2)), instances=np.zeros((n, 7), np.float32))
        w = front.soldat(wenzl=True, h=1.72 * 0.99, arms=((0.05, 0.1), (0.05, 0.1))); p = self.P[self.i_wenzl]; self.h_wenzl = (float(p[0]), float(p[1]), 1.62); self.m_hwenzl = (R.mesh(w), I.place(p[0], p[1], 0.0, -math.pi / 2))

    def hof_licht(self):
        import gemein; gemein.licht(self.R, sonne=(150.0, 30.0)); e = self.R.env; e["skyCol"] = tuple(c * 1.35 for c in e["skyCol"]); e["gndCol"] = tuple(c * 2.3 for c in e["gndCol"]); self.R.lights = []
    def hof_schatten(self):
        if not hasattr(self, "m_hsch"): self.m_hsch = self.R.mesh(schattenkoerper(self.P))
        self.R.sonne([self.m_hof, self.m_hsch], center=(HOF[0], HOF[1], 0), radius=150.0, soft=0.25)
    def hof_bild(self, cam, gruppe=None, staerke=0.0, farbe=(1.9, 1.35, 0.45), wenzl=1.0, t=0.0):
        """gruppe = Wahrheitsfeld (Laenge 3000): diese Maenner leuchten in farbe, die anderen treten zurueck (staerke 0..1)."""
        R = self.R; n = len(self.P); T = self.tint.copy()
        if gruppe is not None and staerke > 0: T = T * np.where(gruppe[:, None], 1.0 + (np.array(farbe) - 1.0) * staerke, 1.0 - 0.45 * staerke)
        gr = self.gr.copy(); gr[self.i_wenzl] = 0.0
        Pw = self.P + 0.012 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1)                       # kaum merkliches Schwanken der Reihen
        inst = np.concatenate([Pw, np.zeros((n, 1)), gr[:, None], T], 1); m = R.instances(self.m_mann, inst)
        R.shadow(None); R.begin(cam, fog=0.0009); self.himmel(cam, self.m_wolken, 0.8); R.draw(self.m_hkul, lit=0.0); R.draw(self.m_hof); R.draw(m); R.draw(*self.m_hwenzl); k = int(round(t * 30))
        for i, (fx, fy) in enumerate(self.fahnen): R.draw(self.m_fahne[(k + i * 17) % self.NF], I.place(fx, fy, 0.0))

    # ---------------------------------------------------------------------------------------- Lechfeld (Oktober 1914)
    def _lech(self):
        R = self.R; r = self.r; g = Geo(); ox, oy = LECH
        boden(g, ox - 900, oy - 700, ox + 900, oy - 4.0, (0.33, 0.36, 0.22), 12.0, 0.0, r, 0.07, col2=(0.44, 0.40, 0.25), col3=(0.27, 0.31, 0.19)); boden(g, ox - 900, oy + 4.0, ox + 900, oy + 700, (0.33, 0.36, 0.22), 12.0, 0.0, r, 0.07, col2=(0.44, 0.40, 0.25), col3=(0.27, 0.31, 0.19))
        boden(g, ox - 900, oy - 4.0, ox + 900, oy + 4.0, (0.34, 0.28, 0.21), 1.0, 0.03, r, 0.10, col2=(0.27, 0.22, 0.17))
        for yy in (-1.6, 1.6): boden(g, ox - 900, oy + yy - 0.35, ox + 900, oy + yy + 0.35, (0.24, 0.20, 0.16), 2.0, 0.04, r, 0.10)        # Fahrspuren                                # Feldweg, aufgeweicht
        for i in range(90):                                                                                                    # Pfuetzen
            x, y = ox + r.uniform(-300, 300), oy + r.uniform(-3.2, 3.2); a = r.uniform(0.4, 1.3); b = a * r.uniform(0.4, 0.8); n = 12
            Pp = [(x + math.cos(t_) * a, y + math.sin(t_) * b, 0.045) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]; g.tris([[(x, y, 0.045), Pp[k], Pp[(k + 1) % n]] for k in range(n)], (0.40, 0.44, 0.50))
        for i in range(14):                                                                                                    # Barackenlager am Rand
            x = ox - 260 + (i % 7) * 46.0; y = oy + 150 + (i // 7) * 34.0; ort.haus(g, x, y, 0.0, 9.0, 36.0, 3.2, 90.0, (0.50, 0.42, 0.30), (0.22, 0.22, 0.23), fenster=False)
        for i in range(60): x, y = ox + r.uniform(-650, 650), oy + r.choice([-1, 1]) * r.uniform(90, 480); I.limb(g, (x, y, 0), (x, y, 2.6), 0.2, 0.14, (0.25, 0.19, 0.13), 8); g.sphere((x, y, 4.6), r.uniform(2.2, 3.4), np.array((0.34, 0.33, 0.15)) * r.uniform(0.8, 1.15), 0.0, 10, 7)
        # Gewehrausgabe: Kisten mit Gewehren, Feldwebel, Reihe
        gx, gy = ox + 40.0, oy + 34.0; self.gewehr = (gx, gy, 1.0)
        def gew(gg, p, ang, kip=0.0):
            s_ = Geo(); s_.box((-0.62, -0.025, -0.03), (0.0, 0.025, 0.05), (0.30, 0.19, 0.11)); s_.box((-0.2, -0.02, 0.0), (0.62, 0.02, 0.045), (0.32, 0.21, 0.12)); s_.box((0.05, -0.011, 0.045), (0.64, 0.011, 0.068), (0.10, 0.10, 0.11)); I.add(gg, s_, I.tr(*p) @ I.rz(ang) @ I.ry(kip))
        for k in range(4):
            x0 = gx - 3.2 + k * 2.1; g.box((x0, gy - 0.3, 0.0), (x0 + 1.5, gy + 0.3, 0.42), (0.44, 0.34, 0.20)); g.box((x0 + 0.04, gy - 0.26, 0.42), (x0 + 1.46, gy + 0.26, 0.425), (0.20, 0.15, 0.10))
            if k < 3:
                for j in range(5): gew(g, (x0 + 0.75, gy - 0.2 + j * 0.1, 0.46), 0.0)
            g.box((x0 + 0.1, gy + 0.36, 0.0), (x0 + 1.4, gy + 0.9, 0.05), (0.42, 0.33, 0.20))                                   # abgenommener Deckel
        fw = front.soldat(h=1.80, arms=((1.1, 0.5), (1.1, 0.5))); I.put(g, fw, gx - 0.3, gy + 1.3, 0.0, -math.pi / 2); gew(g, (gx - 0.3, gy + 0.85, 1.18), 0.0)
        for k in range(16):
            f = front.soldat(h=r.uniform(1.66, 1.82), arms=((1.0, 0.7), (1.0, 0.7)) if k == 0 else ((0.05, 0.1), (0.05, 0.1))); I.put(g, f, gx - 0.3 + (0.0 if k == 0 else 0.15 * math.sin(k)), gy - 1.3 - k * 0.95, 0.0, math.pi / 2)
        for k in range(9):
            f = front.soldat(h=r.uniform(1.66, 1.82), arms=((0.3, 1.6), (0.2, 1.5))); x_, y_ = gx + 6.0 + (k % 3) * 1.4, gy - 2.0 - (k // 3) * 1.5; I.put(g, f, x_, y_, 0.0, math.pi * 0.9 + r.uniform(-0.3, 0.3)); gew(g, (x_ - 0.12, y_ + 0.1, 1.05), 0.3, -1.25)
        # Unterricht: Tafel „Der Feind“ (rot), Offizier, sitzende Mannschaft; daneben der Schiessstand – leer
        ux, uy = ox + 104.0, oy + 52.0; self.unterricht = (ux, uy, 1.4)
        g.box((ux - 1.5, uy + 4.0, 0.9), (ux + 1.5, uy + 4.08, 2.5), (0.10, 0.12, 0.11)); g.box((ux - 1.56, uy + 4.02, 0.84), (ux + 1.56, uy + 4.1, 2.56), (0.40, 0.28, 0.16))
        for sd in (-1.3, 1.3): I.limb(g, (ux + sd, uy + 4.12, 0.0), (ux + sd, uy + 4.12, 2.5), 0.04, 0.04, (0.36, 0.26, 0.16), 8)
        schrift(g, "Der Feind", 0.5, (ux, uy + 3.99, 1.75), (1, 0, 0), (0, 0, 1), (0.95, 0.25, 0.20), 0.6, font="LiberationSerif-Bold.ttf"); g.box((ux - 1.0, uy + 3.985, 1.55), (ux + 1.0, uy + 3.995, 1.6), (0.95, 0.25, 0.20), 0.6)
        I.put(g, front.soldat(h=1.80, arms=((0.1, 0.2), (1.9, 0.3))), ux + 2.3, uy + 3.3, 0.0, -math.pi * 0.62)
        for a in range(6):
            for b in range(9): I.put(g, front.soldat(h=r.uniform(1.66, 1.8), sit=True, seat=0.14, legs_fwd=0.3, arms=((0.5, 1.2), (0.5, 1.2))), ux - 4.4 + b * 1.1 + r.uniform(-0.1, 0.1), uy + 0.6 - a * 1.25, 0.0, math.pi / 2 + r.uniform(-0.1, 0.1))
        sx, sy = ux + 18.0, uy - 4.0; self.stand = (sx + 12, sy + 30, 1.0)
        g.box((sx - 2, sy + 60, 0.0), (sx + 26, sy + 62, 4.5), (0.34, 0.30, 0.20))                                             # Kugelfang (Erdwall)
        for k in range(6):
            x_ = sx + k * 4.8; I.limb(g, (x_, sy + 58, 0.0), (x_, sy + 58, 1.0), 0.04, 0.04, (0.36, 0.26, 0.16), 8); g.box((x_ - 0.6, sy + 57.97, 1.0), (x_ + 0.6, sy + 58.0, 2.2), (0.92, 0.90, 0.84))
            for rr, cc in ((0.42, (0.10, 0.10, 0.10)), (0.28, (0.92, 0.90, 0.84)), (0.14, (0.10, 0.10, 0.10))):
                Pp = [(x_ + math.cos(t_) * rr, sy + 57.96 - 0.004 * (0.5 - rr), 1.6 + math.sin(t_) * rr) for t_ in np.linspace(0, 2 * math.pi, 16, endpoint=False)]; g.tris([[(x_, sy + 57.96 - 0.004 * (0.5 - rr), 1.6), Pp[(j + 1) % 16], Pp[j]] for j in range(16)], cc)
            g.box((x_ - 0.5, sy - 0.2, 0.0), (x_ + 0.5, sy + 1.6, 0.12), (0.40, 0.32, 0.20))                                    # Schuetzenpritschen, unbenutzt
        # Feldgottesdienst: Altar (Tisch mit weissem Tuch, Kreuz, zwei Kerzen), Feldgeistlicher, Mannschaft im offenen Viereck, Muetze ab
        ax_, ay_ = ox + 205.0, oy + 62.0; self.altar = (ax_, ay_ + 0.3, 1.9)
        g.box((ax_ - 1.4, ay_ + 1.0, 0.0), (ax_ + 1.4, ay_ + 1.9, 1.0), (0.92, 0.91, 0.88)); g.box((ax_ - 1.5, ay_ + 0.9, 1.0), (ax_ + 1.5, ay_ + 2.0, 1.04), (0.95, 0.94, 0.90)); g.box((ax_ - 0.05, ay_ + 1.5, 1.04), (ax_ + 0.05, ay_ + 1.58, 2.35), (0.62, 0.48, 0.22)); g.box((ax_ - 0.36, ay_ + 1.5, 1.86), (ax_ + 0.36, ay_ + 1.58, 1.96), (0.62, 0.48, 0.22))
        for sd in (-0.95, 0.95): I.limb(g, (ax_ + sd, ay_ + 1.45, 1.04), (ax_ + sd, ay_ + 1.45, 1.5), 0.03, 0.025, (0.92, 0.90, 0.84), 8); g.sphere((ax_ + sd, ay_ + 1.45, 1.56), 0.04, (1.0, 0.75, 0.35), 1.5, 8, 6)
        pf = I.figur(h=1.78, coat=(0.09, 0.09, 0.10), legs=(0.08, 0.08, 0.09), skirt=1, long_hair=False, style="kurz", arms=((1.9, 0.5), (1.9, 0.5)), spread=0.5, hair=(0.5, 0.5, 0.5)); front.augen(pf, art=5); st = Geo(); st.box((0.10, -0.06, 0.95), (0.125, 0.06, 1.42), (0.55, 0.20, 0.50)); I.add(pf, st, np.eye(4))
        I.put(g, pf, ax_, ay_ + 0.3, 0.0, -math.pi / 2); self.pfarrer = (ax_, ay_ + 0.3, 1.7)
        for a in range(8):
            for b in range(30):
                x_ = ax_ - 16.0 + b * 1.1; y_ = ay_ - 4.5 - a * 1.2
                I.put(g, front.soldat(h=r.uniform(1.66, 1.82), muetze=False, nod=0.35, arms=((0.35, 1.5), (0.35, 1.5)), hair=tuple(np.array((0.25, 0.20, 0.14)) * r.uniform(0.6, 1.5))), x_ + r.uniform(-0.06, 0.06), y_ + r.uniform(-0.06, 0.06), 0.0, math.pi / 2)
        for sd in (-1, 1):
            for a in range(4):
                for b in range(10): I.put(g, front.soldat(h=r.uniform(1.66, 1.82), muetze=False, nod=0.35, arms=((0.35, 1.5), (0.35, 1.5))), ax_ + sd * (18.5 + a * 1.2), ay_ - 3.0 + b * 1.1, 0.0, math.pi / 2 - sd * math.pi / 2)
        # Lagerleben entlang des Wegs: Zeltreihen, Gewehrpyramiden, uebende Gruppen, Wagen, Fahnenmast – damit die Fahrt von Station zu Station nie durch Leere fuehrt
        def zelt(x, y, ang=0.0):
            b_, l_, h_ = 1.5, 2.3, 1.9; c1 = np.array((0.80, 0.78, 0.68)) * r.uniform(0.9, 1.04); c2 = c1 * 0.8; z = Geo()
            z.tris([[(-b_, -l_, 0), (b_, -l_, 0), (0, -l_, h_)], [(b_, l_, 0), (-b_, l_, 0), (0, l_, h_)]], c2 * 0.85); z.quads([[(-b_, l_, 0), (-b_, -l_, 0), (0, -l_, h_), (0, l_, h_)]], c1); z.quads([[(b_, -l_, 0), (b_, l_, 0), (0, l_, h_), (0, -l_, h_)]], c2); I.add(g, z, I.tr(x, y, 0) @ I.rz(ang))
        # Lager Lechfeld war ein fester Truppenuebungsplatz: Barackenreihen, Wasserturm, Wache am Lagertor (schematisch) – kein Zelt in der Schussbahn
        for a in range(3):
            for b in range(9):
                bx_ = ox - 40.0 + b * 15.0; by_ = oy + 118.0 + a * 16.0
                if ux + 8.0 < bx_ < ux + 56.0: continue
                ort.haus(g, bx_, by_, 0.0, 11.0, 8.0, 3.0, 0.0, tuple(np.array((0.55, 0.47, 0.34)) * r.uniform(0.92, 1.06)), (0.24, 0.23, 0.24), fenster=True)
        tx_, ty_ = ox + 62.0, oy + 104.0; I.limb(g, (tx_, ty_, 0), (tx_, ty_, 13.0), 1.6, 1.3, (0.62, 0.58, 0.52), 12); I.limb(g, (tx_, ty_, 13.0), (tx_, ty_, 17.0), 2.6, 2.6, (0.50, 0.46, 0.42), 14); g.revolve([(2.7, 0.0), (0.0, 2.0)], 14, (0.26, 0.25, 0.26), 0.0, (tx_, ty_, 17.0))
        # die Schuetzen: sechs Mann liegen auf den Pritschen und zielen auf die Scheiben, ein Unteroffizier steht dahinter und sieht zu
        self.schuetzen = []
        for k_ in range(6):
            x_ = sx + k_ * 4.8; f = front.soldat(h=r.uniform(1.68, 1.8), arms=((2.75, 0.25), (2.6, 0.5)), nod=-0.55); gw_ = Geo(); gw_.box((-0.03, -0.12, 1.55), (0.03, -0.06, 2.75), (0.30, 0.20, 0.12)); gw_.box((-0.012, -0.10, 2.2), (0.012, -0.075, 2.95), (0.10, 0.10, 0.11)); I.add(f, gw_, np.eye(4))
            I.add(g, f, I.tr(x_, sy + 0.2, 0.30) @ I.rz(math.pi / 2) @ I.ry(math.pi / 2 - 0.10)); self.schuetzen.append((x_ + 0.09, sy + 0.2 + 2.95, 0.52))
        I.put(g, front.soldat(h=1.80, arms=((0.25, 1.4), (0.25, 1.4))), sx + 13.0, sy - 2.2, 0.0, math.pi / 2); I.put(g, front.soldat(h=1.76, arms=((0.05, 0.1), (1.3, 1.6))), sx - 2.6, sy - 0.6, 0.0, math.pi / 2 - 0.5)
        g.box((sx - 6, sy + 61, 0.0), (sx + 30, sy + 67, 5.5), (0.36, 0.32, 0.22)); g.box((sx - 8, sy + 60, 0.0), (sx + 32, sy + 62, 2.8), (0.38, 0.35, 0.24))                 # hoeherer Kugelfang
        fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.5), 3.0, 8, 6); self.m_blitz = R.mesh(fl); self.m_rauch = R.dampf(0.86)
        for b in range(20): zelt(ox - 30.0 + b * 12.0, oy - 26.0 - (b % 2) * 8.0, 0.2)
        def pyramide(x, y):
            for k_ in range(3): a_ = k_ * 2.094; I.limb(g, (x + math.cos(a_) * 0.32, y + math.sin(a_) * 0.32, 0.0), (x, y, 1.15), 0.03, 0.018, (0.30, 0.20, 0.12), 6)
        for i in range(40): pyramide(ox + 30.0 + i * 5.0 + r.uniform(-0.5, 0.5), oy + 16.0 + r.uniform(-0.6, 0.6))
        for (qx, qy, nx_, ny_, ang) in ((ox + 68.0, oy + 40.0, 8, 3, 0.0), (ox + 76.0, oy + 66.0, 6, 4, math.pi / 2), (ox + 150.0, oy + 34.0, 10, 3, 0.0), (ox + 168.0, oy + 74.0, 8, 3, -math.pi / 2), (ox + 10.0, oy + 58.0, 8, 3, 0.4)):   # uebende Zuege
            ca, sa = math.cos(ang), math.sin(ang)
            for a in range(nx_):
                for b in range(ny_):
                    u_, v_ = (a - nx_ / 2) * 1.0, b * 1.3; ph = r.random(); I.put(g, front.soldat(h=r.uniform(1.66, 1.82), walk=ph, arms=((0.3, 1.6), (0.2, 1.5))), qx + ca * u_ - sa * v_, qy + sa * u_ + ca * v_, 0.0, ang)
            I.put(g, front.soldat(h=1.8, arms=((0.1, 0.2), (1.5, 0.4))), qx + ca * (nx_ / 2 + 2.0) - sa * 1.3, qy + sa * (nx_ / 2 + 2.0) + ca * 1.3, 0.0, ang + math.pi)
        for (wx_, wy_) in ((ox + 58.0, oy + 22.0), (ox + 128.0, oy + 24.0), (ox + 186.0, oy + 30.0)):
            g.box((wx_ - 2.0, wy_ - 0.9, 0.75), (wx_ + 2.0, wy_ + 0.9, 0.9), (0.38, 0.28, 0.17)); g.box((wx_ - 1.8, wy_ - 0.8, 0.9), (wx_ + 1.8, wy_ + 0.8, 1.5), (0.44, 0.40, 0.30))
            for sx_ in (-1.4, 1.4):
                for sy_ in (-1.0, 0.94): I.limb(g, (wx_ + sx_, wy_ + sy_, 0.55), (wx_ + sx_, wy_ + sy_ + 0.06, 0.55), 0.55, 0.55, (0.22, 0.16, 0.10), 16)
        I.limb(g, (ox + 120.0, oy + 78.0, 0.0), (ox + 120.0, oy + 78.0, 11.0), 0.09, 0.05, (0.85, 0.85, 0.82), 8)
        for k_ in range(5):
            for j_ in range(8): g.box((ox + 120.05 + j_ * 0.3, oy + 77.98, 9.0 + k_ * 0.36), (ox + 120.35 + j_ * 0.3, oy + 78.02, 9.36 + k_ * 0.36), (0.92, 0.93, 0.95) if (k_ + j_) % 2 else (0.30, 0.52, 0.82))
        boden(g, ox + 20.0, oy + 4.0, ox + 215.0, oy + 80.0, (0.40, 0.36, 0.25), 4.0, 0.02, r, 0.08, col2=(0.36, 0.37, 0.24), col3=(0.44, 0.39, 0.27))   # zertretener Lagerplatz
        for i in range(900):                                                                                                   # Heidebueschel
            x, y = ox + r.uniform(-320, 320), oy + r.choice([-1, 1]) * r.uniform(5, 130)
            if ox + 15.0 < x < ox + 235.0 and oy < y < oy + 90.0: continue
            g.sphere((x, y, 0.05), r.uniform(0.25, 0.6), np.array((0.40, 0.36, 0.20)) * r.uniform(0.7, 1.15), 0.0, 6, 4)
        self.m_lech = R.mesh(g)
        k = Geo(); c_ = (ox, oy); kamm(k, c_, 950.0, 0, 360, lambda az: 9.0 + 14.0 * float(front._rausch(np.array(az * 16.0), np.array(0.0), 23.0, 41)), (0.47, 0.52, 0.50), col_oben=(0.40, 0.46, 0.44), n=300)
        alp = lambda az: max(0.0, 1 - ((az - 180.0) / 75.0) ** 2) * (150.0 + 260.0 * float(front._rausch(np.array(az * 40.0), np.array(0.0), 130.0, 42)) + 120.0 * float(front._rausch(np.array(az * 40.0), np.array(7.0), 31.0, 43)))
        ka = Geo(); kamm(ka, c_, 3300.0, 100, 260, alp, (0.58, 0.63, 0.70), col_oben=(0.80, 0.83, 0.88), n=300); self.m_lkul = R.mesh(k); self.m_alpen = R.mesh(ka)
        la = Geo(); la.box((-0.07, -0.07, 0.0), (0.07, 0.07, 0.2), (1.0, 0.78, 0.40), 2.5); la.box((-0.09, -0.09, 0.2), (0.09, 0.09, 0.24), (0.1, 0.1, 0.1)); self.m_laterne = R.mesh(la)
        # Marschkolonne: 4 Mann breit, 70 Reihen, im Gleichschritt nach Osten (+x); N Phasen eines Schritts als Netze
        self.NP = 32; self.schritt = I.zyklus(None, "walk", 1.74); self.m_gang = []; n = 4 * 70; P = []
        for k in range(self.NP):
            f = front.soldat(h=1.74, walk=k / self.NP, lean=0.08, nod=0.12); ge = Geo(); ge.box((-0.16, -0.17, 0.98), (-0.02, 0.17, 1.38), (0.36, 0.28, 0.18)); ge.box((-0.2, -0.2, 1.38), (-0.02, 0.2, 1.47), (0.40, 0.40, 0.36)); I.add(f, ge, np.eye(4))   # Tornister mit Mantelrolle
            self.m_gang.append(R.mesh(fleck(f), instances=np.zeros((n, 7), np.float32)))
        for a in range(70):
            for b in range(4): P.append((-a * 1.25 + r.uniform(-0.05, 0.05), (b - 1.5) * 0.95 + r.uniform(-0.05, 0.05), r.uniform(0.95, 1.04)))
        self.kol = np.array(P)

    def lech_schatten(self): self.R.sonne([self.m_lech], center=(LECH[0] + 120.0, LECH[1] + 45.0, 0), radius=150.0, soft=0.3)
    def lech_licht(self, nacht=0.0, tag=0.0):
        """Verhangener Oktobertag, Dauerregen: kaum Sonne, graues Himmelslicht; nacht 0..1 = Nachtmarsch; tag = 1: der Morgen danach, blasse Sonne bricht durch."""
        k = 1.0 - 0.5 * nacht; b = 1.0 + 0.25 * nacht
        if tag > 0:
            self.R.env = dict(sunDir=(-0.55, -0.45, 0.50), sunCol=(1.05, 0.92, 0.72), skyCol=(0.62, 0.68, 0.78), gndCol=(0.34, 0.33, 0.30), fogCol=(0.74, 0.76, 0.78), zenith=(0.56, 0.62, 0.72), stars=0.0); self.R.lights = []; return
        self.R.env = dict(sunDir=(0.3, -0.5, 0.81), sunCol=tuple(c * k for c in (0.38, 0.38, 0.40)), skyCol=tuple(c * k * (b if i == 2 else 1) for i, c in enumerate((0.60, 0.64, 0.70))), gndCol=tuple(c * k for c in (0.30, 0.31, 0.32)),
                          fogCol=tuple(c * (1.0 - 0.80 * nacht) for c in (0.62, 0.65, 0.69)), zenith=tuple(c * (1.0 - 0.80 * nacht) for c in (0.50, 0.54, 0.60)), stars=0.0); self.R.lights = []
    def lech_bild(self, cam, t=None, weg=0.0, fog=0.004, nacht=0.0, tag=None):
        """t gesetzt: die Kolonne marschiert; ihre Spitze steht bei x = LECH.x + weg + Schrittfolge."""
        R = self.R; R.shadow(None); x = LECH[0] + weg + ((t or 0.0) * 30 / self.NP) * self.schritt; lat = [(x - 3.0 - 34.0 * i, LECH[1] + 2.4 * (1 if i % 2 == 0 else -1), 1.25) for i in range(3)]
        R.lights = [(p, 9.0, tuple(c * 2.2 * nacht for c in (1.0, 0.70, 0.36))) for p in lat] if (t is not None and nacht > 0.01) else []
        R.begin(cam, fog=fog); self.himmel(cam, self.m_decke, 0.5 * (1 - 0.9 * nacht)); R.draw(self.m_alpen, lit=0.0, alpha=0.75 * (1 - nacht)); R.draw(self.m_lkul, lit=0.0, alpha=1 - 0.85 * nacht); R.draw(self.m_lech)
        if t is None and tag is not None:                                                                                      # Schiessstand: Muendungsblitz (2 Bilder) und ein Woelkchen, jeder Schuetze in eigenem Takt
            for i, p in enumerate(self.schuetzen):
                d_ = (tag + i * 1.37) % (3.1 + 0.4 * i)
                if d_ < 0.07: R.draw(self.m_blitz, I.place(p[0], p[1], p[2], 0.0, 0.16), emis=1.0, lit=0.0)
                if d_ < 1.2: R.draw(self.m_rauch, I.place(p[0] + 0.25 * d_, p[1] + 0.3 + 0.5 * d_, p[2] + 0.35 * d_, 0.0, 0.14 + 0.38 * d_), alpha=0.32 * (1 - d_ / 1.2), depth_write=False)
        if t is not None:
            dauer = self.NP / 30.0; k = int(round(t * 30)) % self.NP
            if nacht > 0.01:
                for p in lat: R.draw(self.m_laterne, I.place(*p), emis=nacht)
            n = len(self.kol); inst = np.concatenate([self.kol[:, :1] + x, self.kol[:, 1:2] + LECH[1], np.zeros((n, 1)), self.kol[:, 2:3], np.ones((n, 3))], 1); R.draw(R.instances(self.m_gang[k], inst)); self.spitze = (x, LECH[1], 1.6)
