"""Kopf, Haar, Gesicht und Muetze der Nahfiguren (Runde 6, Rueckmeldung: "mit den Gesichtern ueberhaupt nicht zufrieden").
Alles liegt AUF einer gemeinsamen Kopfform (oben rund, Kiefer schmaler, flaches Kinn) – nichts schwebt davor, nichts steht als Kugel heraus.
Koordinaten: Kopfmitte = Ursprung, +x = Blickrichtung, Einheit = Kopfradius hr. Stil bleibt Holzfigur, aber mit Hals, Kinn, Augen mit Glanzpunkt, einem Mund als Linie.
ANNAHMEN: kurzer Haarschnitt der Rekruten (Seiten und Nacken kurz); Gesichtszuege frei gestaltet, kein Abbild wirklicher Personen."""
import math
import numpy as np
from drei import Geo
SX, SY, SZ = 0.96, 0.87, 1.12
def r(z):
    """Halbmesser der Kopfform in der Hoehe z (-1 Kinn … +1 Scheitel)."""
    z = float(np.clip(z, -1.0, 1.0))
    return math.sqrt(max(0.0, 1 - z * z)) if z >= 0 else max(0.0, 1 - (-z) ** 3.2) ** (1 / 2.2) * (1.0 - 0.33 * (-z) ** 1.5)
def pt(hr, phi, z, k=1.0, aus=0.0):
    """Punkt auf der Kopfform: phi = Grad von vorn (+ = links), z = Hoehe; k = Massstab, aus = zusaetzlich nach aussen (in hr)."""
    a = math.radians(phi); n = nrm(phi, z); rr = r(z) * k
    return np.array((SX * rr * math.cos(a), SY * rr * math.sin(a), SZ * z * k)) * hr + n * aus * hr
def nrm(phi, z):
    a = math.radians(phi); d = 1e-3; dr = (r(z + d) - r(z - d)) / (2 * d); n = np.array((math.cos(a) / SX, math.sin(a) / SY, -dr / SZ)); return n / np.linalg.norm(n)
def flaeche(hr, col, k=1.0, drin=None, nphi=48, zs=None):
    """Stueck der Kopfform als glattes Netz: drin(phi, z) -> True, wo es liegen soll (None = ueberall). Fuer Kopf und Haarkappe."""
    zs = np.concatenate([-np.cos(np.linspace(0, math.pi / 2, 16)), np.sin(np.linspace(0, math.pi / 2, 15))[1:]]) if zs is None else zs; ph = np.linspace(-180, 180, nphi + 1); P, N = [], []
    for i in range(len(zs) - 1):
        for j in range(nphi):
            if drin is not None and not drin((ph[j] + ph[j + 1]) / 2, (zs[i] + zs[i + 1]) / 2): continue
            q = [(ph[j], zs[i]), (ph[j + 1], zs[i]), (ph[j + 1], zs[i + 1]), (ph[j], zs[i + 1])]; p = [pt(hr, a, z, k) for a, z in q]; n = [nrm(a, float(np.clip(z, -0.985, 0.985))) for a, z in q]
            P += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]; N += [[n[0], n[1], n[2]], [n[0], n[2], n[3]]]
    g = Geo()
    if P: g.tris(np.array(P), np.asarray(col, np.float32), N=np.array(N, np.float32))
    return g
def kopf(hr, skin): return flaeche(hr, skin)
def haarrand(z):
    """Kurzer Schnitt: ab welchem Winkel (Grad von vorn) in der Hoehe z Haar liegt. Oberkopf ganz, Stirn frei, Kotelette vor dem Ohr, hinter dem Ohr schraeg in den Nacken.
    Stetig in z – der Rand ist eine glatte Linie (als Rasterzellen gezeichnet war er eine Treppe)."""
    return float(np.interp(z, [-0.56, -0.15, -0.07, 0.16, 0.60, 0.72, 1.0], [136.0, 105.0, 77.0, 71.0, 52.0, 0.0, 0.0]))
def haar(hr, col, k=1.035):
    zs = np.linspace(-0.56, 0.995, 56); ts = np.linspace(0.0, 1.0, 22); P, N = [], []
    for sd in (1, -1):
        G = [[(sd * (haarrand(z) + t * (180.0 - haarrand(z))), z) for t in ts] for z in zs]
        for i in range(len(zs) - 1):
            for j in range(len(ts) - 1):
                q = [G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]]; q = q if sd > 0 else q[::-1]; p = [pt(hr, a, z, k) for a, z in q]; n = [nrm(a, min(z, 0.985)) for a, z in q]
                P += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]; N += [[n[0], n[1], n[2]], [n[0], n[2], n[3]]]
    g = Geo(); g.tris(np.array(P), np.asarray(col, np.float32), N=np.array(N, np.float32)); return g
def _bogen(g, I, hr, pts, rad, col, aus=0.0):
    """Linie auf dem Kopf: pts = [(phi, z), …]; liegt halb in der Haut."""
    P = [pt(hr, a, z, 1.0, aus) for a, z in pts]
    for a, b in zip(P[:-1], P[1:]): I.limb(g, tuple(a), tuple(b), hr * rad, hr * rad, col, 6)
def _scheibe(g, I, hr, phi, z, aus, ry, rz, dicke, col, seg=(12, 8)):
    """Flaches Oval auf dem Kopf (Augapfel, Iris, Pupille): liegt in der Tangentialebene."""
    n = nrm(phi, z); o = pt(hr, phi, z, 1.0, aus); u = np.cross((0, 0, 1.0), n); u /= np.linalg.norm(u); w = np.cross(n, u); M = np.eye(4); M[:3, 0] = n * hr * dicke; M[:3, 1] = u * hr * ry; M[:3, 2] = w * hr * rz; M[:3, 3] = o
    s = Geo(); s.sphere((0, 0, 0), 1.0, col, 0.0, *seg); I.add(g, s, M)
def gesicht(I, hr, skin, art=1, bart=None, haarfarbe=(0.20, 0.15, 0.10), wenzl=False):
    """Gesicht auf der Kopfform. art = feste Spielart je Mann (nie je Bild wechseln)."""
    e = Geo(); v = lambda k: math.sin(art * 2.399 * (k + 1.3)); haut = np.array(skin, float); br = tuple(np.asarray(haarfarbe, float) * (0.95 if wenzl else 0.80))
    pe = 23.0 + 1.2 * v(1); ze = 0.06                                                                                             # Augen: Abstand, Hoehe
    iris = (0.30, 0.42, 0.52) if wenzl else ((0.22, 0.14, 0.08), (0.26, 0.33, 0.40), (0.20, 0.24, 0.15), (0.14, 0.10, 0.07))[int(abs(v(7)) * 3.99)]
    for sd in (1, -1):
        _scheibe(e, I, hr, sd * pe, ze, -0.012, 0.150, 0.088, 0.040, (0.93, 0.92, 0.88))                                           # Augapfel, in die Haut eingelassen
        _scheibe(e, I, hr, sd * (pe - 1.0), ze + 0.004, 0.016, 0.076, 0.080, 0.020, iris)
        _scheibe(e, I, hr, sd * (pe - 1.0), ze + 0.004, 0.030, 0.040, 0.042, 0.012, (0.03, 0.03, 0.03))
        _scheibe(e, I, hr, sd * (pe - 1.0) + 2.2, ze + 0.024, 0.040, 0.015, 0.015, 0.008, (1.0, 1.0, 0.98), (6, 4))              # Glanzpunkt: macht das Auge lebendig
        _bogen(e, I, hr, [(sd * (pe - 10), ze + 0.040), (sd * (pe - 4.5), ze + 0.074), (sd * (pe + 3.5), ze + 0.074), (sd * (pe + 10), ze + 0.036)], 0.022, tuple(haut * 0.56), 0.018)   # Oberlid
        k = 0.018 * v(3) + (0.012 if wenzl else 0.0)
        _bogen(e, I, hr, [(sd * (pe - 11), ze + 0.185 + k), (sd * (pe - 2), ze + 0.215), (sd * (pe + 8), ze + 0.205), (sd * (pe + 15), ze + 0.165 - k)], 0.027, br, 0.008)                 # Braue
        o = Geo(); o.sphere((0, 0, 0), 1.0, tuple(haut * 0.95), 0.0, 10, 8); p = pt(hr, sd * 90, -0.02, 1.0, 0.0); I.add(e, o, I.tr(p[0] - hr * 0.04, p[1], p[2]) @ I.sc(hr * 0.125, hr * 0.058, hr * 0.190))   # Ohr
    nl = 0.30 + 0.04 * v(4); a = pt(hr, 0, 0.09, 1.0, -0.03); b = pt(hr, 0, 0.13 - nl, 1.0, 0.095 + 0.02 * v(5))                                                                      # Nase: Keil, unten breiter
    I.limb(e, tuple(a), tuple(b), hr * 0.040, hr * 0.072, tuple(haut * 0.955), 8)
    for sd in (1, -1): n_ = Geo(); n_.sphere((0, 0, 0), 1.0, tuple(haut * 0.94), 0.0, 8, 6); p = pt(hr, sd * 5.2, 0.13 - nl + 0.01, 1.0, 0.045); I.add(e, n_, I.tr(*p) @ I.sc(hr * 0.050, hr * 0.045, hr * 0.040))
    zm = -0.385; mw = 15.5 + 1.5 * v(6); h = 0.010 * v(2) + (0.012 if wenzl else 0.0)                                                                                                # Mund: EINE Linie, Winkel leicht gehoben oder gesenkt
    _bogen(e, I, hr, [(-mw, zm + h), (-mw * 0.45, zm - 0.004), (mw * 0.45, zm - 0.004), (mw, zm + h)], 0.022, (0.40, 0.19, 0.17), 0.004)
    _bogen(e, I, hr, [(-mw * 0.55, zm - 0.052), (0, zm - 0.060), (mw * 0.55, zm - 0.052)], 0.030, tuple(haut * (0.93, 0.80, 0.78)), -0.012)                                           # Unterlippe: nur ein Hauch
    if bart == "schnauz":
        for sd in (1, -1): I.limb(e, tuple(pt(hr, 0, zm + 0.105, 1.0, 0.03)), tuple(pt(hr, sd * 19, zm + 0.045, 1.0, 0.012)), hr * 0.058, hr * 0.024, br, 6)
    if wenzl:                                                                                                                      # blonde Straehne unter dem Muetzenrand (sein Erkennungszeichen)
        h_ = np.asarray(haarfarbe, float); I.limb(e, tuple(pt(hr, -34, 0.42, 1.0, 0.03)), tuple(pt(hr, -17, 0.24, 1.0, 0.03)), hr * 0.075, hr * 0.030, tuple(h_), 6); I.limb(e, tuple(pt(hr, -24, 0.42, 1.0, 0.035)), tuple(pt(hr, -8, 0.29, 1.0, 0.035)), hr * 0.062, hr * 0.026, tuple(h_ * 1.06), 6)
    return e
def muetze(I, hr, gr=(0.50, 0.50, 0.45)):
    """Wachstuchmuetze mit grauem Ueberzug: weicher und niedriger als der alte Zylinder, folgt dem schmaleren Kopf; kleiner, nach unten geneigter Schirm."""
    m = Geo(); m.revolve([(1.005, 0.40), (1.02, 0.47), (1.035, 0.80), (1.05, 0.95), (1.00, 1.05), (0.70, 1.115), (0.30, 1.14), (0.004, 1.145)], 28, gr); m.revolve([(1.012, 0.395), (1.030, 0.43), (1.030, 0.55), (1.024, 0.57)], 28, tuple(c * 0.86 for c in gr))
    o = Geo(); I.add(o, m, I.sc(hr * SX * 1.02, hr * SY * 1.045, hr)); P = []; dk = (0.09, 0.09, 0.10); ph = np.linspace(-62, 62, 17)
    def kante(a, t):                                                                                                               # t = 0 am Kopf, 1 Aussenkante; der Schirm faellt nach vorn ab
        c = math.radians(a); w = 0.36 * math.cos(math.radians(a * 90 / 62)) ** 0.8; rr = 1.03 + w * t; return np.array((SX * 1.02 * rr * math.cos(c), SY * 1.045 * rr * math.sin(c), 0.435 - 0.13 * w * t / 0.36)) * hr
    for a0, a1 in zip(ph[:-1], ph[1:]):
        for dz in (0.0, -0.028 * hr):
            p = [kante(a0, 0), kante(a1, 0), kante(a1, 1), kante(a0, 1)]; p = [q + np.array((0, 0, dz)) for q in p]; P += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]] if dz == 0 else [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]
        a, b = kante(a0, 1), kante(a1, 1); d = np.array((0, 0, -0.028 * hr)); P += [[a, b, b + d], [a, b + d, a + d]]
    o.tris(np.array(P), np.asarray(dk, np.float32)); return o
