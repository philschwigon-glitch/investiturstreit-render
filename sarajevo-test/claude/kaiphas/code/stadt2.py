"""Stadt um 30 n. Chr. auf dem echten Gelaende: Erste und Zweite Mauer (keine Dritte), Oberstadt, Unterstadt/Davidsstadt, Vorstadt,
Herodespalast mit drei Tuermen, Siloah- und Bethesda-Teich, Kidron-Graeber, Oelbaeume, Pilgerzelte.
Mauerverlaeufe: Erste Mauer nach Josephus (Bell. 5,142-145) und den Grabungen (Zitadelle, Zionsberg, Davidsstadt); die Zweite Mauer ist
archaeologisch nicht gesichert – ANNAHME (Gennath-Tor -> Antonia, Golgota bleibt draussen). Einzelne Haeuser sind frei verteilt (ANNAHME);
nur Dichte und Bauart (Flachdach, heller Kalkstein, Hofhaeuser in der Oberstadt) folgen den Befunden."""
import math
import numpy as np
from drei import Geo
import lage as L
import berg as B

KALK = (0.84, 0.79, 0.68)


def _r(pts):
    return [tuple(float(v) for v in L.rahmen(lo, la)) for lo, la in pts]


# Linienzuege (lon, lat), von Hand nach Plaenen (Geva; Ritmeyer; Bahat-Atlas) gesetzt – Genauigkeit etwa +-40 m
ERSTE = _r([(35.23430, 31.77672), (35.2318, 31.7766), (35.2296, 31.7767), (35.2284, 31.7768), (35.2281, 31.7750), (35.2282, 31.7722), (35.2286, 31.7702), (35.2298, 31.7689),
            (35.2318, 31.7683), (35.2340, 31.7684), (35.2356, 31.7690), (35.2364, 31.7702), (35.2369, 31.7722), (35.2372, 31.7742), (35.23750, 31.77605)])
ZWEITE = _r([(35.2302, 31.7767), (35.2300, 31.7781), (35.2304, 31.7794), (35.2316, 31.7802), (35.2330, 31.7806), (35.23375, 31.78045)])
PALAST = _r([(35.2283, 31.7765), (35.2292, 31.7765), (35.2292, 31.7734), (35.2283, 31.7734)])
TUERME = [((35.22865, 31.77665), 45.0, 20.0, "Phasael"), ((35.22905, 31.77668), 40.0, 13.0, "Hippicus"), ((35.2293, 31.77655), 27.0, 11.0, "Mariamne")]
SILOAH = _r([(35.2347, 31.7703), (35.2353, 31.7703), (35.2354, 31.7708), (35.2348, 31.7708)])
BETHESDA = _r([(35.2356, 31.7811), (35.2362, 31.7811), (35.2362, 31.7819), (35.2356, 31.7819)])
GRAEBER = [((35.23893, 31.77700), "kegel"), ((35.23900, 31.77655), "halle"), ((35.23903, 31.77633), "pyramide")]     # "Absalom", Bene Hezir, "Zacharias"
GOLGOTA = tuple(float(v) for v in L.rahmen(35.2296, 31.7784))


def _poly(*teile):
    return np.array([p for t in teile for p in t])


STADT_S = _poly(ERSTE, [L.SO, L.SW])                                   # Oberstadt + Unterstadt (suedlich der Nordlinie der Ersten Mauer)
STADT_N = _poly(ZWEITE, [L.NW, (L.SW[0], ERSTE[0][1])], ERSTE[1:2])   # Vorstadt innerhalb der Zweiten Mauer


def drin(x, y, P):
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.zeros(x.shape, bool); n = len(P)
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        c = ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0 + 1e-12) + x0); r ^= c
    return r


def _z(x, y):
    return B.hoehe(np.asarray(x, float), np.asarray(y, float))


def mauer(pts, h=9.0, d=2.6, turm=55.0, col=KALK):
    """Stadtmauer folgt dem Gelaende; Tuerme in Abstaenden."""
    g = Geo(); P = np.array(pts, float); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)]); n = int(s[-1] / 4.0)
    t = np.linspace(0, s[-1], n + 1); X = np.interp(t, s, P[:, 0]); Y = np.interp(t, s, P[:, 1]); Z = _z(X, Y); c = np.array(col)
    for i in range(n):
        u = np.array([X[i + 1] - X[i], Y[i + 1] - Y[i]]); u /= np.linalg.norm(u); nr = np.array([-u[1], u[0]]) * d / 2; z1 = max(Z[i], Z[i + 1]) + h; z0 = min(Z[i], Z[i + 1]) - 4.0
        a, b = np.array([X[i], Y[i]]), np.array([X[i + 1], Y[i + 1]])
        v = np.array([[*(a - nr), z0], [*(b - nr), z0], [*(b + nr), z0], [*(a + nr), z0], [*(a - nr), z1], [*(b - nr), z1], [*(b + nr), z1], [*(a + nr), z1]])
        g.quads(v[[[4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]]], c * (0.97 + 0.05 * ((i * 7) % 5) / 5))
        if i % 2 == 0: g.box((a[0] - 0.9, a[1] - 0.9, z1), (a[0] + 0.9, a[1] + 0.9, z1 + 1.3), col)              # Zinnen (grob)
    for sd in np.arange(turm / 2, s[-1], turm):
        x, y = float(np.interp(sd, s, P[:, 0])), float(np.interp(sd, s, P[:, 1])); z = float(_z(x, y)); g.box((x - 4.5, y - 4.5, z - 5), (x + 4.5, y + 4.5, z + h + 4.5), tuple(c * 0.98))
    return g


def haus(w=1.0, d=1.0, h=0.5, hof=False, stock2=False, dreh=0.0):
    """Einheitshaus (wird je Exemplar gleichmaessig skaliert): Flachdach mit Bruestung, kleine dunkle Fenster, Tuer; optional Innenhof / Aufbau.
    dreh: Drehung um die Hochachse (fest im Netz, weil Exemplare nur verschoben und skaliert werden)."""
    g = Geo(); c = (1.0, 1.0, 1.0); dk = (0.20, 0.17, 0.14)
    g.box((-w / 2, -d / 2, -0.6), (w / 2, d / 2, h), c)
    for (a, b) in (((-w / 2, -d / 2), (w / 2, -d / 2 + 0.03)), ((-w / 2, d / 2 - 0.03), (w / 2, d / 2)), ((-w / 2, -d / 2), (-w / 2 + 0.03, d / 2)), ((w / 2 - 0.03, -d / 2), (w / 2, d / 2))):
        g.box((a[0], a[1], h), (b[0], b[1], h + 0.07), c)
    if hof: g.box((-w * 0.22, -d * 0.22, h - 0.30), (w * 0.22, d * 0.22, h + 0.005), (0.55, 0.52, 0.46)); g.box((-w * 0.22, -d * 0.22, h + 0.004), (w * 0.22, d * 0.22, h + 0.006), (0.42, 0.40, 0.36))
    if stock2: g.box((-w / 2, -d / 2, h), (0.0, 0.05, h + 0.30), c)
    for sx in (-0.25, 0.2):
        g.box((w * sx, -d / 2 - 0.004, h * 0.55), (w * sx + 0.06, -d / 2, h * 0.55 + 0.09), dk); g.box((w / 2, d * sx, h * 0.55), (w / 2 + 0.004, d * sx + 0.06, h * 0.55 + 0.09), dk)
    g.box((-0.04, -d / 2 - 0.004, 0.0), (0.05, -d / 2, 0.19), dk)
    if dreh:
        from innen import put
        g2 = Geo(); put(g2, g, 0, 0, 0, dreh); return g2
    return g


# Hausformen (Verhaeltnisse je Einheit Grundmass): niedrig, mit Aufbau, Hofhaus, hoch und schmal, lang, grosses Hofhaus mit Aufbau, Wuerfel
_FORMEN = [dict(w=1.0, d=0.8, h=0.36), dict(w=0.8, d=1.0, h=0.52, stock2=True), dict(w=1.0, d=1.0, h=0.40, hof=True), dict(w=0.7, d=0.75, h=0.82, stock2=True),
           dict(w=1.35, d=0.6, h=0.34), dict(w=1.0, d=0.9, h=0.55, hof=True, stock2=True), dict(w=0.8, d=0.8, h=0.60)]
_DREH = (0.0, 0.33, -0.42, 0.79)
HAUSTYPEN = [dict(f, dreh=dr) for f in _FORMEN for dr in _DREH]


STRASSE = np.array([(-176, -921), (-176, -884), (-184, -800), (-190, -700), (-198, -610), (-197, -520), (-196, -455), (-185, -390), (-172, -335), (-166, -296)], float)
STRASSE_B = 8.0                                   # Stufenstrasse Siloah -> Tempelberg: 8 m breit (Grabung Reich/Shukron); Verlauf im Einzelnen ANNAHME


def strasse_ab(x, y):
    """Abstand von der Achse der Stufenstrasse."""
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.full(x.shape, 9e9)
    for a, b in zip(STRASSE, STRASSE[1:]):
        u = b - a; t = np.clip(((x - a[0]) * u[0] + (y - a[1]) * u[1]) / (u @ u), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - u[0] * t, y - a[1] - u[1] * t))
    return d


_SP = None


def strasse_profil():
    """-> (P Achspunkte alle ~5 m, S Bogenlaenge, q Querrichtung, zz Hoehe des Absatzes je Abschnitt)."""
    global _SP
    if _SP is None:
        P = [STRASSE[0]]
        for a, b in zip(STRASSE, STRASSE[1:]):
            n = max(1, int(np.linalg.norm(b - a) / 5.0)); P += [a + (b - a) * k / n for k in range(1, n + 1)]
        P = np.array(P); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; q = np.stack([-t[:, 1], t[:, 0]], 1)
        L_, R_ = P + q * STRASSE_B / 2, P - q * STRASSE_B / 2; z = np.maximum(np.maximum(_z(L_[:, 0], L_[:, 1]), _z(R_[:, 0], R_[:, 1])), _z(P[:, 0], P[:, 1])) + 0.25
        zz = np.maximum(z[:-1], z[1:]); zz = np.maximum.accumulate(zz); S = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        _SP = (P, S, q, zz)
    return _SP


def _stufen(i):
    """Stufen am Ende des Abschnitts i: (Anzahl, Tiefe, Steigung gesamt)."""
    P, S, q, zz = strasse_profil(); h = float(zz[i + 1] - zz[i]) if i + 1 < len(zz) else 0.0; n = int(math.ceil(h / 0.2)) if h > 0.01 else 0
    return n, (min(0.36, 3.6 / n) if n else 0.0), h


def strasse_ort(s, o=0.0):
    """Punkt der Stufenstrasse bei Bogenlaenge s, seitlich um o versetzt: -> x, y, z (Trittflaeche), Richtung."""
    P, S, q, zz = strasse_profil(); s = np.clip(np.asarray(s, float), 0.0, S[-1] - 1e-6); i = np.clip(np.searchsorted(S, s, side="right") - 1, 0, len(S) - 2)
    u = (s - S[i]) / (S[i + 1] - S[i]); p = P[i] * (1 - u)[..., None] + P[i + 1] * u[..., None]; qq = q[i] * (1 - u)[..., None] + q[i + 1] * u[..., None]
    z = np.empty(s.shape)
    for k in np.ndindex(s.shape):
        n, dp, h = _stufen(int(i[k])); z[k] = zz[i[k]] + (h * min(n, max(0, int((s[k] - (S[i[k] + 1] - n * dp)) // dp) + 1)) / n if n else 0.0)
    d = P[i + 1] - P[i]
    return p[..., 0] + qq[..., 0] * o, p[..., 1] + qq[..., 1] * o, z, np.arctan2(d[..., 1], d[..., 0])


def strasse():
    """Gepflastertes Band: Absaetze von ~5 m, dazwischen Stufen von hoechstens 20 cm; Wangen bis in den Hang."""
    g = Geo(); P, S, q, zz = strasse_profil(); rng = np.random.default_rng(6); hb = STRASSE_B / 2
    def stueck(sa, sb, z, c):
        (xa, ya, _, _), (xb, yb, _, _) = strasse_ort(np.array(sa)), strasse_ort(np.array(sb)); i = min(int(np.searchsorted(S, (sa + sb) / 2, side="right") - 1), len(q) - 2); qa = q[i] * hb
        A, B_, C, D = (xa + qa[0], ya + qa[1], z), (xa - qa[0], ya - qa[1], z), (xb - qa[0], yb - qa[1], z), (xb + qa[0], yb + qa[1], z)
        g.quads([[A, B_, C, D]], c)
        for p1, p2 in ((A, D), (C, B_), (B_, A), (D, C)): g.quads([[p1, p2, (p2[0], p2[1], z - 6.0), (p1[0], p1[1], z - 6.0)]], tuple(v * 0.86 for v in c))
    for i in range(len(zz)):
        n, dp, h = _stufen(i); c = tuple(v * rng.uniform(0.94, 1.04) for v in (0.74, 0.69, 0.58)); stueck(S[i], S[i + 1] - n * dp, zz[i], c)
        for j in range(n): stueck(S[i + 1] - (n - j) * dp, S[i + 1] - (n - j - 1) * dp, zz[i] + h * (j + 1) / n, c)
    return g


def haeuser(seed=5):
    """-> Liste von Exemplarfeldern je Haustyp: [x, y, z, groesse, r, g, b].
    Unregelmaessig gestreut (kein Raster): Grundmasse von 6 bis 20 m, Hoehen von 2 bis 12 m, vier Drehungen; gewundene Gassen bleiben frei.
    Oberstadt (Westhuegel): grosse Hofhaeuser, weiter gestellt; Unterstadt, Ophel und Vorstadt: klein und dicht. Einzelne Haeuser sind ANNAHME."""
    rng = np.random.default_rng(seed); out = [[] for _ in HAUSTYPEN]; n = 26000
    X = rng.uniform(-900, 300, n); Y = rng.uniform(-950, 420, n)
    s_, n_ = drin(X, Y, STADT_S), drin(X, Y, STADT_N); pal = drin(X, Y, np.array(PALAST)); frei = ~L.in_plattform(X, Y, -24.0) & ~pal
    for P in (SILOAH, BETHESDA): frei &= ~drin(X, Y, np.array(P))
    (ax, ay), (bx, by) = L.SW, L.SO; u = np.array([bx - ax, by - ay]); lg = float(np.linalg.norm(u)); u /= lg
    frei &= ~((((X - ax) * u[1] - (Y - ay) * u[0]) < 58.0) & (((X - ax) * u[0] + (Y - ay) * u[1]) > -12.0) & (((X - ax) * u[0] + (Y - ay) * u[1]) < lg + 12.0) & (Y < ay + 20))    # Vorplatz der Suedtreppen bleibt frei
    (ax, ay), (bx, by) = L.SW, L.NW; u = np.array([bx - ax, by - ay]); lg = float(np.linalg.norm(u)); u /= lg
    wd = (X - ax) * (-u[1]) + (Y - ay) * u[0]; sw = (X - ax) * u[0] + (Y - ay) * u[1]; frei &= ~((wd > -5.0) & (wd < 30.0) & (sw > -60.0) & (sw < lg + 40.0))                # Talstrasse vor der Westmauer (wd = Abstand westlich der Mauer)
    # gewundene Gassen: Nulllinien zweier verbogener Wellenfelder bleiben frei
    f1 = np.sin(X / 23.0 + 1.9 * np.sin(Y / 61.0) + 0.7 * np.sin(Y / 17.0)); f2 = np.sin(Y / 27.0 + 1.7 * np.sin(X / 53.0) + 0.6 * np.sin(X / 19.0))
    gasse = (np.abs(f1) < 0.11) | (np.abs(f2) < 0.10)
    ok = (s_ | n_) & frei & ~gasse; X, Y = X[ok], Y[ok]; ober = X < -330
    gr = np.where(ober, rng.uniform(9.0, 20.0, len(X)), np.exp(rng.normal(math.log(8.6), 0.26, len(X))).clip(5.5, 15.0))
    px, py, pr = [], [], []; gitter = {}
    for i in np.argsort(-gr * rng.uniform(0.6, 1.0, len(gr))):                                                    # grosse zuerst, kleine fuellen die Luecken
        x, y, r = X[i], Y[i], gr[i] * 0.56; cx, cy = int(x // 12), int(y // 12); frei_ = True
        for dx in (-2, -1, 0, 1, 2):
            for dy in (-2, -1, 0, 1, 2):
                for j in gitter.get((cx + dx, cy + dy), ()):
                    if (px[j] - x) ** 2 + (py[j] - y) ** 2 < (pr[j] + r + (1.2 if ober[i] else 0.5)) ** 2: frei_ = False; break
                if not frei_: break
            if not frei_: break
        if not frei_: continue
        gitter.setdefault((cx, cy), []).append(len(px)); px.append(x); py.append(y); pr.append(r)
        f = int(rng.choice((2, 5, 5, 1, 6), p=(0.34, 0.30, 0.12, 0.14, 0.10))) if ober[i] else int(rng.choice(7, p=(0.26, 0.18, 0.10, 0.12, 0.14, 0.04, 0.16)))
        k = f * len(_DREH) + int(rng.integers(len(_DREH))); t = rng.uniform(0.80, 1.0) * (1.06 if rng.random() < 0.12 else 1.0)
        c = (KALK[0] * t * 1.08, KALK[1] * t * 1.08, KALK[2] * t * rng.uniform(0.98, 1.12)); z = float(_z(x, y)); out[k].append((x, y, z, gr[i] * (0.82 if f == 4 else 1.0), *c))
    out = [np.array(o, np.float32).reshape(-1, 7) for o in out]                                                   # Strasse vom Suedtor nach Norden bleibt frei (nachtraeglich, damit die uebrige Stadt gleich bleibt)
    return [o[strasse_ab(o[:, 0], o[:, 1]) > STRASSE_B / 2 + 1.0 + o[:, 3] * 0.6] for o in out]


def sonderbauten():
    """Herodespalast (Lage nach den Grabungen in Zitadelle/Kischle; Gestalt ANNAHME), drei Tuerme (Bell. 5,161-175), Teiche, Kidron-Graeber."""
    g = Geo(); P = np.array(PALAST); x0, x1, y0, y1 = P[:, 0].min(), P[:, 0].max(), P[:, 1].min(), P[:, 1].max(); z = float(_z((x0 + x1) / 2, (y0 + y1) / 2)) + 2.0
    g.box((x0, y0, z - 14), (x1, y1, z), (0.72, 0.68, 0.58))                                                         # Podium
    for (a, b) in (((x0 + 4, y0 + 6), (x1 - 4, y0 + 70)), ((x0 + 4, y1 - 110), (x1 - 4, y1 - 40))): g.box((a[0], a[1], z), (b[0], b[1], z + 14), (0.88, 0.86, 0.80)); g.box((a[0] + 10, a[1] + 12, z + 13.6), (b[0] - 10, b[1] - 12, z + 14.05), (0.62, 0.58, 0.50))
    g.box((x0 + 8, y0 + 78, z), (x1 - 8, y1 - 118, z + 0.3), (0.34, 0.44, 0.27))                                     # Gaerten zwischen den Fluegeln
    for (lo, la), h, w, _ in TUERME:
        x, y = L.rahmen(lo, la); x, y = float(x), float(y); zz = float(_z(x, y)); g.box((x - w / 2, y - w / 2, zz - 6), (x + w / 2, y + w / 2, zz + h * 0.6), KALK); g.box((x - w / 2 + 1.5, y - w / 2 + 1.5, zz + h * 0.6), (x + w / 2 - 1.5, y + w / 2 - 1.5, zz + h), (0.90, 0.87, 0.80))
    for P_, tief in ((SILOAH, 3.0), (BETHESDA, 3.0)):
        Q = np.array(P_); z = float(_z(Q[:, 0].mean(), Q[:, 1].mean())); a, b = Q.min(0), Q.max(0)
        for k in range(5): g.box((a[0] - 1 - (4 - k) * 1.2, a[1] - 1 - (4 - k) * 1.2, z - 8), (b[0] + 1 + (4 - k) * 1.2, b[1] + 1 + (4 - k) * 1.2, z - (4 - k) * 0.6 + 2.4), KALK)
        g.box((a[0], a[1], z - 6), (b[0], b[1], z + 0.45), (0.22, 0.36, 0.42))
    for (lo, la), art in GRAEBER:
        x, y = L.rahmen(lo, la); x, y = float(x), float(y); z = float(_z(x, y)); hell = (0.90, 0.86, 0.76)
        g.box((x - 3.4, y - 3.4, z - 2), (x + 3.4, y + 3.4, z + 7.5), hell)
        if art == "kegel": g.revolve([(3.0, z + 7.5), (2.6, z + 10.5), (0.9, z + 15.0), (1.4, z + 17.0), (0.05, z + 19.5)], 16, hell, 0.0, (x, y, 0))
        elif art == "pyramide": g.revolve([(4.8, z + 7.5), (0.05, z + 12.0)], 4, hell, 0.0, (x, y, 0), smooth=False)
    return g


def baum():
    """Oelbaum (Einheitshoehe 1): knorriger Stamm, silbergruene Krone aus drei Ballen."""
    g = Geo(); g.revolve([(0.07, 0.0), (0.05, 0.25), (0.035, 0.45)], 6, (0.36, 0.30, 0.22), smooth=False)
    for (cx, cy, cz, r) in ((0.0, 0.0, 0.66, 0.34), (0.22, 0.08, 0.58, 0.25), (-0.18, -0.12, 0.60, 0.27)): g.sphere((cx, cy, cz), r, (1.0, 1.0, 1.0), 0.0, 7, 5)
    return g


def baeume(seed=9, n=5200):
    """Oelbaumhaine am Oelberg und in den Taelern (dichter Bestand bis 70 n. Chr., Bell. 6,5-8), Gaerten im Norden."""
    rng = np.random.default_rng(seed); X = rng.uniform(190, 1500, n * 3); Y = rng.uniform(-1300, 1200, n * 3)
    dichte = np.clip((X - 205) / 140.0, 0, 1) * (0.55 + 0.45 * np.sin(X / 61.0) * np.cos(Y / 47.0))                # Haine schon im Talgrund des Kidron; ok = rng.random(len(X)) < dichte; X, Y = X[ok][:n], Y[ok][:n]
    X2 = rng.uniform(-1000, 150, 1500); Y2 = rng.uniform(300, 1100, 1500); ok = ~drin(X2, Y2, STADT_N) & ~L.in_plattform(X2, Y2, -60); X = np.concatenate([X, X2[ok]]); Y = np.concatenate([Y, Y2[ok]])
    Z = _z(X, Y); gr = rng.uniform(4.5, 7.5, len(X)); t = rng.uniform(0.8, 1.1, len(X))
    return np.stack([X, Y, Z - 0.2, gr, 0.42 * t, 0.50 * t, 0.36 * t], 1).astype(np.float32)


def zelt():
    g = Geo(); g.revolve([(0.62, 0.0), (0.5, 0.42), (0.03, 1.0)], 6, (1.0, 1.0, 1.0), smooth=False); return g


def zelte(seed=4, n=900):
    """Pilgerzelte vor der Stadt (Ant. 17,217: Pilger lagern in Zelten ausserhalb des Tempels/der Stadt) – Lage frei (ANNAHME)."""
    rng = np.random.default_rng(seed); out = []
    for (cx, cy, rx, ry, m) in ((-250, 620, 260, 140, 0.5), (330, 120, 70, 260, 0.25), (-700, 560, 180, 120, 0.25)):
        k = int(n * m); X = cx + rng.normal(0, rx / 2, k); Y = cy + rng.normal(0, ry / 2, k); ok = ~drin(X, Y, STADT_N) & ~drin(X, Y, STADT_S) & ~L.in_plattform(X, Y, -40)
        for x, y in zip(X[ok], Y[ok]):
            t = rng.uniform(0.75, 1.0); c = rng.choice([0, 1]); col = (0.86 * t, 0.82 * t, 0.72 * t) if c else (0.42 * t, 0.36 * t, 0.30 * t); out.append((x, y, float(_z(x, y)), rng.uniform(2.2, 3.2), *col))
    return np.array(out, np.float32)


class Stadt:
    """Alles zusammen als Netze im Renderer. draw() zwischen R.begin und R.end; schatten = Liste fuer R.sonne()."""
    def __init__(self, R):
        self.R = R; g = mauer(ERSTE); from innen import add
        add(g, mauer(ZWEITE)); add(g, sonderbauten()); add(g, strasse()); self.fest = R.mesh(g)
        self.h = [R.mesh(haus(**kw), inst) for kw, inst in zip(HAUSTYPEN, haeuser()) if len(inst)]
        self.baeume = R.mesh(baum(), baeume()); self.zelte = R.mesh(zelt(), zelte()); self.schatten = [self.fest] + self.h

    def draw(self):
        R = self.R; R.draw(self.fest)
        for m in self.h: R.draw(m)
        R.draw(self.baeume); R.draw(self.zelte)
