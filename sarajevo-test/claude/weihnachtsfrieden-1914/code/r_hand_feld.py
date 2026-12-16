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

ruine = graben.ruine                                                                                  # Runde 9b: die Ruine baut jetzt graben.py selbst (alle Gehoefte)

def spuren(G, ziele, r):
    """Trittspuren: je Ziel ein Pfad vom deutschen und einer vom britischen Graben, dazu zertretener Schnee um die Ziele (Halbmesser je Ziel)."""
    g = Geo(); Q = []; x0, y0 = G.x0, G.y0; col = tuple(SCHNEE * np.array((0.88, 0.90, 0.95)))
    def tritt(u, v, w, seite):
        c, s = math.cos(w), math.sin(w); u += -s * 0.11 * seite; v += c * 0.11 * seite; z = G.z(u, v) + 0.032; a, b = 0.12, 0.055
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
        for k in range(int(22 * rad)):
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
    g = Geo(); I.add(g, D[~furche].reshape(-1, 10)); G.m_feld2_r = R.mesh(g)                      # Ruine steckt schon in m_feld2 (graben.ruine)
    G.m_spuren = R.mesh(spuren(G, ziele, np.random.default_rng(27)))
    return G
