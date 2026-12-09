"""Gelaende aus echten Hoehen und Umfassungsmauer des Tempelbergs (Trapez, Quaderlagen, Pilaster).
Rahmen siehe lage.py. Annahmen: antike Taltiefe (tal_antik), Blockteilung der Quader (zufaellig, Lagenhoehe 1,1 m belegt),
Pilasterteilung nach dem erhaltenen Rest an der Nordwestecke und nach Hebron (1,5 m breit, 2,7 m Abstand)."""
import math
import numpy as np
from drei import Geo
import lage as L

STEIN = (0.86, 0.80, 0.68)          # frischer Meleke-Kalkstein (hell, leicht honigfarben)
HALLE_Z = 15.6                      # Oberkante der Umfassungsmauer ueber dem Hof (Rueckwand der Hallen, begehbares Dach)
HALLE_Z_O = 10.9                    # Ostmauer niedriger (Middot 2,4: alle Mauern hoch, ausser der oestlichen); das Mass ist ANNAHME (Halle mit 16 statt 25 Ellen)


def tal_antik(x, y):
    """Vertiefung gegenueber heute (m, >= 0). Tyropoion vor der Westmauer: Strasse lag an der SW-Ecke ~ 20 m unter dem Hof,
    heute ist das Tal fast eben aufgefuellt; Kidron: Sohle ~ 10–15 m tiefer als heute (Warren-Schaechte). Annahme."""
    ty = np.exp(-((x + 190.0) / 42.0) ** 2) * (1 / (1 + np.exp(-(200.0 - y) / 70.0)))      # Rinne westlich der Westmauer, laeuft nach Norden aus
    tief_ty = 4.0 + 9.0 * np.clip((-y + 250.0) / 500.0, 0, 1.6)
    kd = np.exp(-((x - 255.0 - 0.10 * (y + 100.0)) / 45.0) ** 2)
    return ty * tief_ty + kd * 11.0


def strasse_z(y):
    """Hoehe der Talstrasse am Fuss der Westmauer (herodianisches Pflaster): ~ 17 m unter dem Hof an der SW-Ecke (Robinson-Bogen),
    steigt nach Norden; noerdlich von y ~ +120 liegt der Fels hoeher als der Hof."""
    return np.interp(y, [-400.0, -243.0, -60.0, 60.0, 130.0], [-24.0, -17.0, -9.0, -3.5, 0.5])


def hoehe(x, y):
    """Antikes Gelaende im Rahmen (z relativ zum Hof)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    z = L.hoehe_heute(x, y) - L.Z0 - tal_antik(x, y)
    (ax, ay), (bx, by) = L.SW, L.NW; u = np.array([bx - ax, by - ay]); lg = float(np.linalg.norm(u)); u /= lg
    s = (x - ax) * u[0] + (y - ay) * u[1]; d = -((x - ax) * (-u[1]) + (y - ay) * u[0])        # d > 0: westlich vor der Mauer
    w = np.clip(1.0 - (d - 16.0) / 30.0, 0, 1) * (d > -8.0) * (s > -120.0) * (s < lg - 110.0)   # Strasse 16 m breit, danach laeuft der Hang aus
    z = np.where(w > 0, z * (1 - w) + np.minimum(z, strasse_z(y)) * w, z)
    (ax, ay), (bx, by) = L.SW, L.SO; u = np.array([bx - ax, by - ay]); lg = float(np.linalg.norm(u)); u /= lg
    s = (x - ax) * u[0] + (y - ay) * u[1]; d = (x - ax) * u[1] - (y - ay) * u[0]              # d > 0: suedlich vor der Mauer
    w = np.clip(1.0 - (d - 92.0) / 25.0, 0, 1) * (d > -8.0) * np.clip((s + 5.0) / 20.0, 0, 1) * np.clip((lg + 5.0 - s) / 20.0, 0, 1)
    return np.where(w > 0, z * (1 - w) + np.minimum(z, -19.4) * w, z)                          # Vorplatz der Suedtreppen (Ophel)


def _glatt(Z, n=1):
    for _ in range(n):
        P = np.pad(Z, 1, mode="edge"); Z = (P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] + 4 * Z) / 8
    return Z


def gelaende(x0, x1, y0, y1, step, seed=3, loch=None, glatt=1):
    """Netz mit weichen Normalen. loch=(x0,x1,y0,y1): Zellen ganz darin werden ausgelassen (dort liegt ein feineres Netz)."""
    xs = np.arange(x0, x1 + 0.1, step); ys = np.arange(y0, y1 + 0.1, step); X, Y = np.meshgrid(xs, ys); Z = _glatt(hoehe(X, Y), glatt)
    inn = L.in_plattform(X, Y, 2.0); Z = np.where(inn, np.minimum(Z, -3.0), Z)                 # unter der Plattform verschwindet das Gelaende
    gy, gx = np.gradient(Z, step); N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    steil = np.clip(np.hypot(gx, gy) * 2.2, 0, 1); rng = np.random.default_rng(seed); nz = _glatt(rng.normal(0, 1, X.shape), 1)
    # Fruehling Anfang April: Haenge gruen, steile Stellen heller Fels; Oelberg (Osten) mit Oelbaumhainen dunkler gruen
    gras = np.array((0.42, 0.47, 0.27)); erde = np.array((0.60, 0.54, 0.40)); fels = np.array((0.78, 0.73, 0.62)); hain = np.array((0.33, 0.40, 0.26))
    g = np.clip(0.62 + 0.25 * nz, 0, 1)[..., None]; C = erde * (1 - g) + gras * g
    ost = np.clip((X - 330.0) / 160.0, 0, 1)[..., None] * np.clip(0.75 + 0.3 * np.sin(X / 37.0) * np.cos(Y / 29.0), 0, 1)[..., None]
    C = C * (1 - 0.65 * ost) + hain * 0.65 * ost
    C = C * (1 - steil[..., None]) + fels * steil[..., None]; C *= (1 + 0.05 * nz[..., None])
    # Lesbarkeit der Haenge (Rueckmeldung 17 e): Terrassenmauern als dunkle Hoehenlinien alle 4 m, darueber ein heller Absatz; Talgrund des Kidron gruener
    neig = np.clip((np.hypot(gx, gy) - 0.10) * 5.0, 0, 1); ph = (Z / 4.0 + 0.35 * nz) % 1.0
    C = C * (1 - 0.26 * neig * (ph < 0.16))[..., None]; C = C * (1 + 0.07 * neig * ((ph > 0.16) & (ph < 0.42)))[..., None]
    grund = (np.exp(-((X - 255.0 - 0.10 * (Y + 100.0)) / 34.0) ** 2) * np.clip((-Z - 30.0) / 20.0, 0, 1))[..., None]; C = C * (1 - 0.55 * grund) + np.array((0.36, 0.44, 0.25)) * 0.55 * grund
    i, j = np.meshgrid(np.arange(len(ys) - 1), np.arange(len(xs) - 1), indexing="ij"); i, j = i.ravel(), j.ravel()
    if loch is not None:
        a0, a1, b0, b1 = loch; drin = (xs[j] >= a0 - 1e-6) & (xs[j + 1] <= a1 + 1e-6) & (ys[i] >= b0 - 1e-6) & (ys[i + 1] <= b1 + 1e-6); i, j = i[~drin], j[~drin]
    P = np.stack([X, Y, Z], -1)
    def tri(a, b, c): return np.stack([a, b, c], 1)
    q = lambda A: (A[i, j], A[i, j + 1], A[i + 1, j + 1], A[i + 1, j])
    p, n, c = q(P), q(N), q(C)
    g = Geo()
    g.tris(np.concatenate([tri(p[0], p[1], p[2]), tri(p[0], p[2], p[3])]), np.concatenate([tri(c[0], c[1], c[2]), tri(c[0], c[2], c[3])]), 0.0,
           np.concatenate([tri(n[0], n[1], n[2]), tri(n[0], n[2], n[3])]))
    return g


def quadermauer(g, a, b, z_unten, z_oben, rng, lage_h=1.0, block=(1.6, 4.2), ton=STEIN, pilaster_ab=None, aussen=1.0, ruecksprung=0.04, streu=0.018, luecken=()):
    """Mauer von a nach b (Rahmen-xy), Aussenseite links der Laufrichtung * aussen. z_unten: Funktion(x, y) -> Fusshoehe (Gelaende).
    Jede Lage ist ein Band aus einzelnen Bloecken (eigener Ton), jede Lage springt 4 cm zurueck (3-6 cm belegt). Ab pilaster_ab flache Pilaster."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Lg = float(np.linalg.norm(d)); u = d / Lg; nrm = np.array([-u[1], u[0]]) * aussen
    ton = np.array(ton); z_min = float(min(z_unten(*(a + d * s)) for s in np.linspace(0, 1, 40))) - 1.5
    lagen = np.arange(z_oben, z_min - lage_h, -lage_h)[::-1]
    Q, C = [], []
    for k, z0 in enumerate(lagen[:-1]):
        z1 = lagen[k + 1]; off = (z_oben - z1) * ruecksprung / lage_h * 1.0; s = -rng.uniform(0, block[0])
        hell = 1.0 - 0.10 * np.clip((0.0 - z1) / 40.0, 0, 1)                                    # unten etwas dunkler (Schatten/Schmutz)
        teile = []
        while s < Lg:
            w = rng.uniform(*block); s0, s1 = max(s, 0.0), min(s + w, Lg); s += w
            for la, lb, lz0, lz1 in luecken:                                                   # Toroeffnung (luecken: von, bis entlang der Mauer, z unten, z oben): Bloecke dort kappen
                if lz0 - 0.5 < 0.5 * (z0 + z1) < lz1 and s0 < lb and s1 > la:
                    if s0 < la: teile.append((s0, la))
                    s0 = lb
            if s1 > s0: teile.append((s0, s1))
        for s0, s1 in teile:
            if s1 <= s0: continue
            p0, p1 = a + u * s0 + nrm * off, a + u * s1 + nrm * off
            if max(z_unten(*p0), z_unten(*p1)) - 2.0 > z1 and z1 < -1.0: continue               # Block ganz im Boden
            Q.append([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z1), (p0[0], p0[1], z1)] if aussen > 0 else
                     [(p1[0], p1[1], z0), (p0[0], p0[1], z0), (p0[0], p0[1], z1), (p1[0], p1[1], z1)])
            c = ton * hell * (1 + rng.normal(0, streu)) * (1.0 + 0.01 * (-1) ** k) * np.array([1.0, 1.0 - rng.uniform(0, 0.01), 1.0 - rng.uniform(0, 0.025)])   # ruhiger (Rueckmeldung 29): aus der Ferne liest man Lagen, kein Ziegelmuster
            C.append(c * 0.94)                                                                 # der Block selbst ist der glatte Randschlag (dunkler, tiefer)
            if s1 - s0 > 0.5:                                                                   # Spiegel: leicht erhabene Flaeche, 9 cm Rand, 5 cm vor, mit gefasten Kanten (Randschlag 5-12 cm, belegt ist eine Bosse von 1-1,5 cm; 5 cm als lesbare Form ist ANNAHME, Rueckmeldung 17)
                r, v = 0.09, 0.05; i0, i1 = p0 + u * r, p1 - u * r; o0, o1 = i0 + nrm * v, i1 + nrm * v; za, zb = z0 + r, z1 - r; e = u * 0.02
                S_ = [[(o0[0] + e[0], o0[1] + e[1], za + 0.02), (o1[0] - e[0], o1[1] - e[1], za + 0.02), (o1[0] - e[0], o1[1] - e[1], zb - 0.02), (o0[0] + e[0], o0[1] + e[1], zb - 0.02)],
                      [(i0[0], i0[1], za), (i1[0], i1[1], za), (o1[0] - e[0], o1[1] - e[1], za + 0.02), (o0[0] + e[0], o0[1] + e[1], za + 0.02)],
                      [(o0[0] + e[0], o0[1] + e[1], zb - 0.02), (o1[0] - e[0], o1[1] - e[1], zb - 0.02), (i1[0], i1[1], zb), (i0[0], i0[1], zb)],
                      [(i0[0], i0[1], za), (o0[0] + e[0], o0[1] + e[1], za + 0.02), (o0[0] + e[0], o0[1] + e[1], zb - 0.02), (i0[0], i0[1], zb)],
                      [(o1[0] - e[0], o1[1] - e[1], za + 0.02), (i1[0], i1[1], za), (i1[0], i1[1], zb), (o1[0] - e[0], o1[1] - e[1], zb - 0.02)]]
                if aussen > 0: S_ = [q[::-1] for q in S_]
                Q += S_; C += [c * 1.02, c * 0.92, c * 1.05, c * 0.97, c * 0.97]
    g.quads(np.array(Q), np.array(C))
    if pilaster_ab is not None:                                                                # Pilaster 1,5 m breit, 2,7 m Abstand, 0,3 m vor der Wand
        s = 2.0
        while s + 1.5 < Lg - 1.0:
            p0, p1 = a + u * s, a + u * (s + 1.5); q0, q1 = p0 + nrm * 0.32, p1 + nrm * 0.32; z0, z1 = pilaster_ab, z_oben - 1.3
            c = ton * 1.03
            quads = [[(q0[0], q0[1], z0), (q1[0], q1[1], z0), (q1[0], q1[1], z1), (q0[0], q0[1], z1)], [(p0[0], p0[1], z0), (q0[0], q0[1], z0), (q0[0], q0[1], z1), (p0[0], p0[1], z1)],
                     [(q1[0], q1[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z1), (q1[0], q1[1], z1)]]
            if aussen < 0: quads = [qq[::-1] for qq in quads]
            g.quads(np.array(quads), c); s += 4.2
        # Gesims ueber den Pilastern und Schraege am Fuss der Pilasterzone
        for (za, zb, vor) in ((z_oben - 1.3, z_oben, 0.40), (pilaster_ab - 0.5, pilaster_ab, 0.32)):
            p0, p1 = a, b; q0, q1 = a + nrm * vor, b + nrm * vor
            quads = [[(q0[0], q0[1], za), (q1[0], q1[1], za), (q1[0], q1[1], zb), (q0[0], q0[1], zb)], [(q0[0], q0[1], zb), (q1[0], q1[1], zb), (p1[0], p1[1], zb), (p0[0], p0[1], zb)],
                     [(p0[0], p0[1], za), (p1[0], p1[1], za), (q1[0], q1[1], za), (q0[0], q0[1], za)]]
            if aussen < 0: quads = [qq[::-1] for qq in quads]
            g.quads(np.array(quads), ton * 0.97)
    return g


HULDA_Z = -12.4                     # Schwelle der Hulda-Tore unter dem Hof (Doppeltor heute 725,6 m)
HULDA = tuple((s0 + (j - (tn - 1) / 2) * (tb / tn + 0.6), tb / tn) for s0, tb, tn in ((91.0, 12.8, 2), (199.0, 15.0, 3)) for j in range(tn))   # (Mitte entlang der Suedmauer ab SW-Ecke, Breite): Doppeltor, Dreifachtor
HULDA_H = 6.0


def umfassung(seed=11):
    """Die vier Umfassungsmauern: vom Gelaende bis HALLE_Z, Pilasterzone ab Hofhoehe. In der Suedmauer die Oeffnungen der Hulda-Tore."""
    g = Geo(); rng = np.random.default_rng(seed); E = L.ECKEN
    for i, (a, b) in enumerate(zip(E, E[1:] + E[:1])):
        quadermauer(g, a, b, lambda x, y: float(hoehe(np.array([x]), np.array([y]))[0]), HALLE_Z_O if i == 1 else HALLE_Z, rng, pilaster_ab=0.0, aussen=-1.0,
                    luecken=[(c - w / 2, c + w / 2, HULDA_Z, HULDA_Z + HULDA_H) for c, w in HULDA] if i == 0 else ())
    return g


if __name__ == "__main__":
    import sys
    from drei import *
    class S:
        name, out, DUR = "t-berg", "t-berg.mp4", 10.0
        def __init__(self):
            self.R = R = Renderer(); self.nah = R.mesh(gelaende(-900, 1100, -1100, 900, 10.0, loch=None)); self.fern = R.mesh(gelaende(-3200, 3400, -3200, 3000, 50.0, loch=(-900, 1100, -1100, 900), glatt=2))
            self.um = R.mesh(umfassung()); g = Geo(); E = L.ECKEN; g.tris(np.array([[(*E[0], 0), (*E[1], 0), (*E[2], 0)], [(*E[0], 0), (*E[2], 0), (*E[3], 0)]]), (0.80, 0.76, 0.66)); self.hof = R.mesh(g)
            sx, sy = L.OST; nx, ny = L.NORD; s = np.array([sx * 0.93 + nx * 0.10, sy * 0.93 + ny * 0.10, 0.36]); s /= np.linalg.norm(s)
            R.env.update(dict(sunDir=tuple(s), sunCol=(1.10, 0.92, 0.70), skyCol=(0.42, 0.50, 0.62), gndCol=(0.20, 0.18, 0.15), fogCol=(0.62, 0.68, 0.76), zenith=(0.22, 0.36, 0.60), stars=0.0))
        def frame(self, t):
            R = self.R
            def von(e, z, fov=40):
                e, z = np.array(e, float), np.array(z, float); d = z - e; l = float(np.linalg.norm(d)); return Cam(z, l, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / l)), fov)
            cams = [von((500, -900, 520), (0, 0, 0)), von((-330, -420, 30), (-150, -200, 0)), von((520, -150, 40), (140, 0, 0)), von((0, -520, 30), (0, -245, 0)), von((1500, -3300, 1900), (0, 0, 0), 38),
                    von((-215, -330, -14), (-158, -180, 4), 50)]
            cam = cams[int(t) % len(cams)]; R.begin(cam, fog=0.9 / 9000.0)
            R.draw(self.fern); R.draw(self.nah); R.draw(self.um); R.draw(self.hof)
            return R.end(None, bloom=0.3)
    run(S())
