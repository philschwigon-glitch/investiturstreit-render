"""r_hand_feld · Zusatz zur Tagwelt graben.Graben fuer r_hand (graben.py bleibt unveraendert): das Netz m_feld2 wird beim Bau abgefangen und daraus
(1) die breiten Ackerfurchen im Niemandsland entfernt (wirkten wie Fahrbahnen), (2) das Gehoeft aus Wuerfeln zwischen den Linien entfernt und durch eine
lesbare Ruine ersetzt (Mauerreste mit Fensterhoehlen, Giebelrest, Kaminstumpf, verkohlte Sparren, Schutt, Schnee auf den Kanten, gedeckter Ziegel),
(3) Trittspuren im Schnee ergaenzt (schmale, unregelmaessige Pfade von beiden Graeben zur Mitte, zertretener Schnee um Baum und Treffpunkt).
Aufruf: G = r_hand_feld.graben_r(R, F) -> wie graben.Graben, zusaetzlich G.m_feld2_r (statt G.m_feld2 zeichnen) und G.m_spuren.
ANNAHMEN: Aussehen der Ruine und Verlauf der Trittspuren sind frei gestaltet (wie das Gehoeft in graben.py selbst)."""
import math
import numpy as np
import graben, innen as I
from drei import Geo

SCHNEE = np.array((0.86, 0.89, 0.95)); ZIEGEL = np.array((0.31, 0.24, 0.22))

def ruine(g, ax, ay, z, r):
    def wand(p0, p1, prof, fenster=(), dick=0.42):
        (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L / 0.55)); ps, ph = zip(*prof)
        for i in range(n):
            a, b = i / n, (i + 1) / n; sm = (a + b) / 2 * L; h = float(np.interp(sm, ps, ph)) + r.uniform(-0.16, 0.16); c = tuple(ZIEGEL * r.uniform(0.94, 1.06))
            xa, xb = sorted((ax + x0 + (x1 - x0) * a, ax + x0 + (x1 - x0) * b)); ya, yb = sorted((ay + y0 + (y1 - y0) * a, ay + y0 + (y1 - y0) * b)); d = dick / 2
            f = next((F for F in fenster if F[0] < sm < F[1]), None)
            teile = [(-0.4, h)] if f is None else ([(-0.4, f[2])] if f[2] > 0 else []) + ([(f[3], h)] if h > f[3] + 0.35 else [])
            for (u_, o_) in teile:
                if o_ <= u_: continue
                g.box((xa - d, ya - d, z + u_), (xb + d, yb + d, z + o_), c); g.box((xa - d - 0.03, ya - d - 0.03, z + o_), (xb + d + 0.03, yb + d + 0.03, z + o_ + 0.08), tuple(SCHNEE))
    wand((-6, -4.5), (6, -4.5), ((0, 3.3), (2, 3.4), (4, 2.6), (5.6, 1.5), (7.5, 2.9), (10, 3.2), (11, 2.0), (12, 1.1)), ((1.4, 2.5, 0.95, 2.2), (5.0, 6.1, 0.0, 2.3), (8.3, 9.4, 0.95, 2.2)))
    wand((-6, -4.5), (-6, 4.5), ((0, 3.3), (2.2, 4.9), (4.5, 6.3), (6.2, 4.6), (7.6, 2.8), (9, 1.5)), ((1.3, 2.3, 0.95, 2.2), (4.0, 4.9, 3.6, 4.7)))
    wand((6, -4.5), (6, 1.5), ((0, 1.1), (2, 2.3), (4, 1.3), (6, 0.5)))
    wand((-6, 4.5), (1.0, 4.5), ((0, 1.5), (3, 2.9), (5, 1.3), (7, 0.5)), ((2.0, 3.1, 0.95, 2.2),))
    g.box((ax + 1.4, ay - 0.5, z - 0.3), (ax + 2.4, ay + 0.5, z + 4.6), tuple(ZIEGEL * 0.92)); g.box((ax + 1.55, ay - 0.35, z + 4.6), (ax + 2.25, ay + 0.35, z + 5.4), tuple(ZIEGEL * 0.86)); g.box((ax + 1.5, ay - 0.4, z + 5.4), (ax + 2.3, ay + 0.4, z + 5.49), tuple(SCHNEE))   # Kaminstumpf
    kohle = (0.14, 0.115, 0.10)
    for k in range(5):                                                                                # verkohlte Sparren, vom Giebel heruntergebrochen
        y = ay - 3.6 + 1.8 * k; e = (ax - 1.6 + r.uniform(-1.2, 1.2), y + r.uniform(-0.5, 0.5), z + 0.25); I.limb(g, (ax - 5.7, y, z + 3.0 + (1.6 if k in (1, 2, 3) else 0.0)), e, 0.09, 0.08, kohle, 6)
    I.limb(g, (ax - 5.8, ay - 4.2, z + 3.2), (ax + 0.5, ay - 4.3, z + 2.3), 0.10, 0.09, kohle, 6)
    for k in range(46):                                                                               # Schutt am Mauerfuss, halb unter Schnee
        w = r.uniform(0, 6.283); d = r.uniform(0.0, 1.0); x = ax + (6.4 + 1.6 * d) * math.cos(w) * 0.95; y = ay + (4.9 + 1.4 * d) * math.sin(w)
        if k % 3 == 0: x, y = ax + r.uniform(-5, 5), ay + r.uniform(-3.8, 3.8)
        s = r.uniform(0.22, 0.5); b = Geo(); b.box((-s, -s * 0.7, -s * 0.5), (s, s * 0.7, s * 0.5), tuple((ZIEGEL * r.uniform(0.85, 1.05)) if k % 2 else SCHNEE * 0.99)); I.add(g, b, I.tr(x, y, z + s * 0.2) @ I.rz(r.uniform(0, 3.1)) @ I.rx(r.uniform(-0.4, 0.4)))

def spuren(G, ziele, r):
    """Trittspuren: je Ziel ein Pfad vom deutschen und einer vom britischen Graben, dazu zertretener Schnee um die Ziele (Halbmesser je Ziel)."""
    g = Geo(); Q = []; x0, y0 = G.x0, G.y0; col = tuple(SCHNEE * np.array((0.80, 0.83, 0.90)))
    def tritt(u, v, w, seite):
        c, s = math.cos(w), math.sin(w); u += -s * 0.11 * seite; v += c * 0.11 * seite; z = G.z(u, v) + 0.032; a, b = 0.135, 0.065
        Q.append([(x0 + u + c * a * k1 - s * b * k2, y0 + v + s * a * k1 + c * b * k2, z) for k1, k2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for (zu, zv, rad) in ziele:
        for seite in (0, 1):
            for nr in range(2 if rad > 1.5 else 1):
                v_s = zv + r.uniform(-28, 28); u_s = (float(G.uc(v_s)) - 4.0) if seite == 0 else (float(G.ub(v_s)) + 4.0); L = math.hypot(zu - u_s, zv - v_s); n = int(L / 0.68); p1, p2 = r.uniform(0, 6.28), r.uniform(0, 6.28); A1, A2 = r.uniform(1.0, 2.6), r.uniform(0.3, 0.9)
                nx, ny = -(zv - v_s) / L, (zu - u_s) / L; pv = None
                for i in range(n):
                    a = i / n; e = math.sin(math.pi * a); q = (A1 * math.sin(a * 4.0 + p1) + A2 * math.sin(a * 13.0 + p2)) * e; u = u_s + (zu - u_s) * a + nx * q; v = v_s + (zv - v_s) * a + ny * q
                    if pv is not None and math.hypot(zu - u, zv - v) > rad * 0.6: tritt(u, v, math.atan2(v - pv[1], u - pv[0]), 1 if i % 2 else -1)
                    pv = (u, v)
        for k in range(int(60 * rad)):
            w = r.uniform(0, 6.283); d = rad * (0.35 + 0.75 * r.random() ** 0.7); tritt(zu + d * math.cos(w), zv + d * math.sin(w), r.uniform(0, 6.283), 0)
    g.quads(Q, col); return g

def graben_r(R, F, ziele=((-78.0, 6.0, 1.3), (-80.0, 25.0, 3.0))):
    fang = []; alt = R.mesh
    def mesh(geo, *a, **k): m = alt(geo, *a, **k); fang.append((geo, m)); return m
    R.mesh = mesh
    try: G = graben.Graben(R, F)
    finally: del R.mesh
    geo = next(g_ for g_, m in fang if m is G.m_feld2); D = np.array(geo.data(), np.float32).reshape(-1, 3, 10); x0, y0, ab = G.x0, G.y0, G.ab
    X, Y, Z = D[..., 0].astype(float), D[..., 1].astype(float), D[..., 2].astype(float); U, V = X - x0, Y - y0; grund = F.h(X, Y) + G.rel(U, V) * G._rand(U, V); C = D[..., 6:9]
    schnee = C.min(-1) > 0.80                                                      # beide Flanken der Schneerippen (weiss bis blaeulich weiss)
    furche = (schnee & (Z - grund < 0.10) & (U > -ab + 10) & (U < -9)).all(1)
    ax, ay = x0 - ab * 0.52, y0 + 62.0; hof = ((np.abs(X - ax) < 6.8) & (np.abs(Y - ay) < 5.3)).all(1)
    g = Geo(); I.add(g, D[~(furche | hof)].reshape(-1, 10)); ruine(g, ax, ay, float(F.h(ax, ay)), np.random.default_rng(62)); G.m_feld2_r = R.mesh(g)
    G.m_spuren = R.mesh(spuren(G, ziele, np.random.default_rng(27)))
    return G
