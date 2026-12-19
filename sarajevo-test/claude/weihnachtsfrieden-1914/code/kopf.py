"""Kopf, Haar, Gesicht und Muetze der Nahfiguren (Runde 6, Rueckmeldung: "mit den Gesichtern ueberhaupt nicht zufrieden").
Alles liegt AUF einer gemeinsamen Kopfform (oben rund, Kiefer schmaler, flaches Kinn) – nichts schwebt davor, nichts steht als Kugel heraus.
Koordinaten: Kopfmitte = Ursprung, +x = Blickrichtung, Einheit = Kopfradius hr. Stil bleibt Holzfigur, aber mit Hals, Kinn, Augen mit Glanzpunkt, einem Mund als Linie.
ANNAHMEN: kurzer Haarschnitt der Rekruten (Seiten und Nacken kurz); Gesichtszuege frei gestaltet, kein Abbild wirklicher Personen."""
import math
import numpy as np
from drei import Geo
SX, SY, SZ = 0.95, 0.79, 1.12
VOR = 0.24                                                                 # um so viel (hr) sitzt das Kinn weiter vorn als die Stirn: Gesicht steht aufrecht, der Nacken zieht ein
def _vor(z): return VOR * np.clip(-np.asarray(z, float), 0, 1) ** 1.25
def r(z):
    """Halbmesser der Kopfform in der Hoehe z (-1 Kinn … +1 Scheitel): oben rund, breiter Kiefer, flaches Kinn (kein Ei)."""
    return float(_rv(np.array(float(z))))
def pt(hr, phi, z, k=1.0, aus=0.0):
    """Punkt auf der Kopfform: phi = Grad von vorn (+ = links), z = Hoehe; k = Massstab, aus = zusaetzlich nach aussen (in hr)."""
    a = math.radians(phi); n = nrm(phi, z); rr = r(z) * k
    return np.array((SX * rr * math.cos(a) + float(_vor(z)) * k, SY * rr * math.sin(a), SZ * z * k)) * hr + n * aus * hr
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
def _rv(z):
    z = np.clip(z, -1.0, 1.0); zn = np.clip(-z, 0, 1); return np.where(z >= 0, np.sqrt(np.clip(1 - z * z, 0, 1)), np.clip(1 - zn ** 3.6, 0, 1) ** (1 / 2.3) * (1.0 - 0.30 * zn ** 1.6))
def _g(x, s): return np.exp(-0.5 * (x / s) ** 2)
DZ = -0.075                                                                # das ganze Gesicht sitzt um so viel tiefer auf dem Kopf (Runde 6d: unten war zu viel leere Flaeche)
OHNE = __import__("os").environ.get("GESICHT_MIT") is None                 # Entscheidung des Nutzers 15.12.: Koepfe OHNE Gesicht (nur Form, Haar, Ohren, Muetze); GESICHT_MIT=1 zeigt die alte Fassung
def relief(PH, Z, art=1):
    """Wie weit die Haut in (phi Grad, z) ueber der Grundform liegt (in hr): Nase, Brauenwulst, Augenhoehlen, Wangenknochen, Lippen, Kinn – das Gesicht ist GEFORMT, nicht
    aufgesetzt (Runde 6b, Vorlage des Nutzers). Gerechnet in der seitlichen Lage Y (nicht im Winkel: im Winkel liefen Kinn und Lippen nach unten spitz zusammen).
    art veraendert Nase, Wangen und Kinn leicht je Mann."""
    v = lambda k: math.sin(art * 2.399 * (k + 1.3)); a = np.radians(PH); F = np.clip(np.cos(a), 0, 1) ** 0.6; Y = _rv(Z) * np.sin(a); A = np.abs(Y); nl = 0.29 + 0.03 * v(4); zt = 0.14 - nl; Z = Z - DZ
    u = np.clip((0.14 - Z) / nl, 0, 1.3); h = (0.030 + 0.140 * np.sin(np.clip(u, 0, 1) * math.pi / 2) ** 1.7) * np.where(u > 1, np.cos(np.clip((u - 1) / 0.30, 0, 1) * math.pi / 2) ** 2, 1.0) * np.clip((0.24 - Z) / 0.12, 0, 1)
    d = h * _g(Y, 0.052 + 0.034 * np.clip(u, 0, 1) ** 2 + 0.005 * v(5))                                                            # Nase: schmaler Ruecken, runde Spitze
    d += 0.046 * _g(A - 0.105, 0.034) * _g(Z - zt - 0.012, 0.034)                                                                 # Nasenfluegel
    d += 0.040 * _g(Z - 0.240, 0.050) * _g(np.clip(A - 0.36, 0, None), 0.22)                                                      # Brauenwulst
    d -= 0.055 * _g(A - 0.40, 0.135) * _g(Z - 0.060, 0.075)                                                                       # Augenhoehlen
    d += (0.030 + 0.008 * v(8)) * _g(A - 0.60, 0.15) * _g(Z + 0.10, 0.11)                                                         # Wangenknochen
    L = np.clip(1 - (Y / 0.23) ** 2, 0, 1)                                                                                         # Lippen: Linsenform, laufen zu den Mundwinkeln aus
    d += 0.030 * L * _g(Z + 0.375, 0.006 + 0.020 * np.sqrt(L)) + 0.038 * L ** 1.3 * _g(Z + 0.452, 0.006 + 0.026 * np.sqrt(L)) - 0.018 * L ** 0.5 * _g(Z + 0.412, 0.009)
    d -= 0.010 * _g(A - 0.25, 0.035) * _g(Z + 0.412, 0.03)                                                                        # Mundwinkel
    d -= 0.016 * _g(Y, 0.15) * _g(Z + 0.545, 0.035)                                                                               # Falte unter der Unterlippe
    d += (0.075 + 0.012 * v(9)) * _g(Y, 0.22) * _g(Z + 0.72, 0.12)                                                                # Kinn
    d += 0.030 * _g(Y, 0.42) * np.exp(-0.5 * ((Z + 0.52) / 0.26) ** 2)                                                            # Untergesicht tritt vor (Kiefer): im Profil faellt das Gesicht nicht mehr zurueck                                                                # Kinn
    if OHNE:                                                                                                                       # nur die grosse Form: weicher Nasenruecken (laeuft unten sanft aus, keine Kante = kein "Mundstrich"), Brauenwulst, Kinn
        hh = 0.085 * np.sin(np.clip(u, 0, 1) * math.pi / 2) ** 1.5 * np.where(u > 1, np.exp(-((u - 1) / 0.55) ** 2), 1.0) * np.clip((0.24 - Z) / 0.12, 0, 1)
        d = hh * _g(Y, 0.085 + 0.035 * np.clip(u, 0, 1.3)) + 0.034 * _g(Z - 0.240, 0.060) * _g(np.clip(A - 0.30, 0, None), 0.24) + 0.030 * _g(Y, 0.50) * _g(Z + 0.70, 0.16) + 0.075 * _g(A - 0.34, 0.22) * _g(Z + 0.66, 0.17) + 0.030 * _g(Y, 0.42) * np.exp(-0.5 * ((Z + 0.52) / 0.26) ** 2)   # breites Kinn + Kieferwinkel (von vorn kein Keil)
    return d * F
_KOPF = {}
UNTER_HAAR = float(__import__("os").environ.get("UNTER_HAAR", "0.05"))
R17 = __import__("os").environ.get("KOPF_R16") is None                     # Runde 17: Haaransatz/Muetzenband ohne nahe Doppelflaechen (KOPF_R16=1 = wie vorher)
HAUT_EMI = float(__import__("os").environ.get("HAUT_EMI", "0.20"))        # etwas Eigenleuchten: die Schattenseite der Haut wird nicht mehr flach dunkelbraun
def kopf(hr, skin, art=None):
    """Kopf als EIN glattes Netz mit Gesichtsrelief und gemalter Haut (Wangenroete, Lippen). art=None: glatte Grundform ohne Gesicht (ferne Figuren, Zivilisten)."""
    leicht = OHNE and art is None                                               # ohne Gesicht bekommen ALLE Figuren (auch Zivilisten, Mengen aus der Naehe) die geformte Grundform mit Nasenruecken und Kinn – aber mit wenigen Flaechen
    if leicht: art = 1
    key = (round(hr, 4), tuple(np.round(skin, 3)), art, leicht, R17)
    if key in _KOPF: return _KOPF[key]
    nz, nphi = ((44, 60) if leicht else (150, 200)) if art is not None else (30, 40)
    z = np.sin(np.linspace(-math.pi / 2, math.pi / 2, nz)) * 0.999; u = np.linspace(-1, 1, nphi + 1); ph = 180.0 * np.sign(u) * np.abs(u) ** (2.0 if art is not None else 1.0); PH, Z = np.meshgrid(ph, z); a = np.radians(PH); R_ = _rv(Z)
    dr = (_rv(Z + 1e-3) - _rv(Z - 1e-3)) / 2e-3; Nn = np.stack([np.cos(a) / SX, np.sin(a) / SY, -dr / SZ], -1); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True)
    D = relief(PH, Z, art) if art is not None else np.zeros_like(Z); P = (np.stack([SX * R_ * np.cos(a) + _vor(Z), SY * R_ * np.sin(a), SZ * Z], -1) + Nn * D[..., None]) * hr
    if UNTER_HAAR > 0:                                                                     # Runde 12 (Nutzer: Haare flimmern fast ueberall): unter der Haarkappe liegt die Haut um UNTER_HAAR tiefer.
        hrd = np.vectorize(haarrand)(Z); w = np.clip((np.abs(PH) - hrd - 3.0) / 10.0, 0, 1) * np.clip((Z + 0.40) / 0.10, 0, 1)    # vorher lag das Haar nur ~2 % ueber der Haut -> aus der Ferne schien die Haut fleckig durch
        if R17: w = np.clip((np.abs(PH) - hrd + 4.0) / 7.0, 0, 1) * np.clip((Z + 0.46) / 0.06, 0, 1)   # Runde 17 (Nutzer: Haare aller im Hintergrund flimmern, r 10:16; p 6:31): die Absenkung begann erst 3 Grad HINTER dem Haaransatz und war erst bei +13 Grad voll – auf diesem Streifen lag das Haar nur 0–1,5 mm ueber der Haut; aus 30–60 m reicht die Tiefengenauigkeit dafuer nicht (Z-Kampf, Sprenkel an Stirn/Schlaefen/Nacken). Jetzt voll ab 3 Grad hinter dem Ansatz, Beginn 4 Grad davor (unter der Ansatzkante).
        w = w * w * (3 - 2 * w); P = P * (1.0 - UNTER_HAAR * w)[..., None]
    C = np.broadcast_to(np.asarray(skin, np.float32), P.shape).copy()
    if art is not None:
        Y_ = R_ * np.sin(a); A = np.abs(Y_); Zo = Z; Z = Z - DZ; Fr = (np.clip(np.cos(a), 0, 1) ** 0.6); rot = np.array((0.90, 0.52, 0.46), np.float32); lip = np.array((0.70, 0.38, 0.35), np.float32); L_ = np.clip(1 - (Y_ / 0.23) ** 2, 0, 1)
        w = (Fr * (0.22 * _g(A - 0.62, 0.14) * _g(Z + 0.16, 0.10) + 0.08 * _g(Y_, 0.08) * _g(Z + 0.15, 0.05)))[..., None]; C = C * (1 - w) + rot * w                    # Wangenroete, Nasenspitze
        w = (Fr * 0.80 * np.clip(L_ ** 0.7 * (_g(Z + 0.380, 0.005 + 0.018 * np.sqrt(L_)) + _g(Z + 0.448, 0.005 + 0.024 * np.sqrt(L_))) * 1.4 - 0.15, 0, 1))[..., None]; C = C * (1 - w) + lip * w   # Lippen
        w = (Fr * 0.14 * _g(A - 0.40, 0.14) * _g(Z - 0.075, 0.07))[..., None]; C = C * (1 - w * np.array((1.0, 1.1, 1.2), np.float32))                                   # Augenhoehle etwas dunkler/waermer
        Z = Zo
        if OHNE: C = np.broadcast_to(np.asarray(skin, np.float32), P.shape).copy()
        Nn = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); l = np.linalg.norm(Nn, axis=-1, keepdims=True); Nn = np.where(l > 1e-12, Nn / np.maximum(l, 1e-12), np.array((0, 0, 1.0)))
        Nn[0] = (0, 0, -1); Nn[-1] = (0, 0, 1)
    q = lambda X: np.stack([X[:-1, :-1], X[:-1, 1:], X[1:, 1:], X[1:, :-1]], 2).reshape(-1, 4, 3); Q, CQ, NQ = q(P), q(C), q(Nn)
    g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]), emi=HAUT_EMI, N=np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]]).astype(np.float32)); _KOPF[key] = g; return g
def auf(hr, phi, z, art, aus=0.0):
    """Punkt auf der GEFORMTEN Haut (mit Relief)."""
    return pt(hr, phi, z, 1.0, float(relief(np.array(float(phi)), np.array(float(z)), art)) + aus)
def haarrand(z):
    """Kurzer Schnitt: ab welchem Winkel (Grad von vorn) in der Hoehe z Haar liegt. Oberkopf ganz, Stirn frei, an der Schlaefe schaut es unter der Muetze hervor,
    Kotelette vor dem Ohr, hinter dem Ohr schraeg in den Nacken. Stetig in z – der Rand ist eine glatte Linie."""
    return float(np.interp(z, [-0.60, -0.20, -0.11, 0.14, 0.36, 0.50, 1.0], [140.0, 106.0, 76.0, 66.0, 46.0, 0.0, 0.0]))
_HAAR = {}
def haar(hr, col, k=1.022):                                                                          # Runde 10 (Nutzer 9:41: grosser Knubbel hinten): duenner (vorher 1,04) und kuerzer im Nacken
    """Haarkappe mit etwas Volumen; am Rand zieht eine Kante zur Haut hinunter (kein Spalt)."""
    key = (round(hr, 4), tuple(np.round(col, 3)), k, R17)
    if key in _HAAR: return _HAAR[key]
    zs = np.linspace(-0.46, 0.995, 60); ts = np.linspace(0.0, 1.0, 24); P, N, C = [], [], []; col = np.asarray(col, np.float32)
    ki = 0.965 if R17 else 0.995                                                                       # Runde 17: Kante endet sicher IN der Haut (dort ist die Haut jetzt schon leicht abgesenkt) – kein Streifen, auf dem Kante und Haut zusammenfallen
    for sd in (1, -1):
        G = [[(sd * (haarrand(z) + t * (180.0 - haarrand(z))), z) for t in ts] for z in zs]
        def vier(q, kk, f):
            q = q if sd > 0 else q[::-1]; kk = kk if sd > 0 else kk[::-1]; p = [pt(hr, a, z, k_) for (a, z), k_ in zip(q, kk)]; n = [nrm(a, min(z, 0.985)) for a, z in q]
            P.extend([[p[0], p[1], p[2]], [p[0], p[2], p[3]]]); N.extend([[n[0], n[1], n[2]], [n[0], n[2], n[3]]]); C.extend([col * f, col * f])
        for i in range(len(zs) - 1):
            for j in range(len(ts) - 1):
                f = 0.97 + 0.05 * math.sin(zs[i] * 23.0)                                          # leichte Straehnen (hell/dunkel), damit die Kappe nicht wie Lack wirkt
                vier([G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]], [k] * 4, f)
            vier([G[i + 1][0], G[i + 1][0], G[i][0], G[i][0]], [k, ki, ki, k], 0.82)                                               # Kante am Haaransatz
        for j in range(len(ts) - 1): vier([G[0][j], G[0][j], G[0][j + 1], G[0][j + 1]], [k, ki, ki, k], 0.82)                     # Kante im Nacken
    g = Geo(); g.tris(np.array(P), np.array(C, np.float32), N=np.array(N, np.float32)); _HAAR[key] = g; return g
def _bogen(g, I, hr, pts, rad, col, aus=0.0, art=None):
    """Linie auf der Haut: pts = [(phi, z), …]; rad = Zahl oder Liste (ein Wert je Punkt)."""
    rr = rad if isinstance(rad, (list, tuple)) else [rad] * len(pts); n = len(pts); t = np.linspace(0, n - 1, (n - 1) * 5 + 1); i0 = np.arange(n)       # fein unterteilt: eine glatte Linie, keine sichtbaren Gelenke
    from scipy.interpolate import PchipInterpolator as Pc
    A_, Z_, R_ = Pc(i0, [p[0] for p in pts])(t), Pc(i0, [p[1] for p in pts])(t), Pc(i0, rr)(t)
    P = [(auf(hr, a, z, art, aus) if art is not None else pt(hr, a, z, 1.0, aus)) for a, z in zip(A_, Z_)]
    for i in range(len(P) - 1): I.limb(g, tuple(P[i]), tuple(P[i + 1]), hr * R_[i], hr * R_[i + 1], col, 10)
def _scheibe(g, I, hr, phi, z, aus, ry, rz, dicke, col, seg=(14, 10), art=None):
    """Flaches Oval auf der Haut (Augapfel, Iris, Pupille): liegt in der Tangentialebene der Grundform."""
    n = nrm(phi, z); o = auf(hr, phi, z, art, aus) if art is not None else pt(hr, phi, z, 1.0, aus); u = np.cross((0, 0, 1.0), n); u /= np.linalg.norm(u); w = np.cross(n, u); M = np.eye(4); M[:3, 0] = n * hr * dicke; M[:3, 1] = u * hr * ry; M[:3, 2] = w * hr * rz; M[:3, 3] = o
    s = Geo(); s.sphere((0, 0, 0), 1.0, col, 0.0, *seg); I.add(g, s, M)
def gesicht(I, hr, skin, art=1, bart=None, haarfarbe=(0.20, 0.15, 0.10), wenzl=False, geformt=True):
    """Augen, Brauen, Ohren, Mundlinie, Nasenloecher, Bart auf der geformten Haut. art = feste Spielart je Mann (nie je Bild wechseln).
    geformt=False: der Kopf darunter ist die glatte Grundform (Figuren, die ihren Kopf ohne art bekommen haben)."""
    e = Geo(); v = lambda k: math.sin(art * 2.399 * (k + 1.3)); haut = np.array(skin, float); br = tuple(np.asarray(haarfarbe, float) * (0.62 if wenzl else 0.70)); ar = art if geformt else None
    for sd in (1, -1):
        p = pt(hr, sd * 90, -0.06, 1.0, 0.0); o = Geo(); o.sphere((0, 0, 0), 1.0, tuple(haut * 0.97), 0.0, 12, 8); I.add(e, o, I.tr(p[0] - hr * 0.03, p[1] + sd * hr * 0.022, p[2]) @ I.rz(sd * 0.30) @ I.sc(hr * 0.120, hr * 0.050, hr * 0.180))   # Ohr, angelegt
    if OHNE: return e
    pe = 23.5; ze = 0.065 + DZ; lid = tuple(haut * 0.97)
    iris = (0.26, 0.44, 0.62) if wenzl else ((0.30, 0.19, 0.10), (0.30, 0.40, 0.48), (0.26, 0.30, 0.18), (0.20, 0.13, 0.08))[int(abs(v(7)) * 3.99)]
    for sd in (1, -1):
        _scheibe(e, I, hr, sd * pe, ze, 0.020, 0.135, 0.082, 0.045, (0.95, 0.94, 0.91), art=ar)                                    # Augapfel in der Hoehle
        _scheibe(e, I, hr, sd * (pe - 0.6), ze + 0.004, 0.058, 0.078, 0.082, 0.014, iris, art=ar)
        _scheibe(e, I, hr, sd * (pe - 0.6), ze + 0.004, 0.066, 0.038, 0.040, 0.011, (0.03, 0.03, 0.03), art=ar)
        _scheibe(e, I, hr, sd * (pe - 0.6) + 1.9, ze + 0.018, 0.075, 0.014, 0.014, 0.007, (1.0, 1.0, 0.98), (6, 4), art=ar)        # Glanzpunkt
        _scheibe(e, I, hr, sd * pe, ze + 0.092, 0.036, 0.140, 0.036, 0.042, lid, art=ar)                                           # Oberlid: Haut deckt den oberen Rand von Weiss und Iris (ruhiger Blick statt Puppenstarre)
        _bogen(e, I, hr, [(sd * (pe - 10.5), ze + 0.020), (sd * (pe - 5), ze + 0.054), (sd * (pe + 2), ze + 0.058), (sd * (pe + 10.5), ze + 0.022)], [0.008, 0.014, 0.015, 0.008], tuple(haut * 0.36), 0.082, ar)   # Lidkante
        k = 0.014 * v(3) + (0.012 if wenzl else 0.0)
        _bogen(e, I, hr, [(sd * (pe - 13), ze + 0.170 + k), (sd * (pe - 4), ze + 0.200), (sd * (pe + 8), ze + 0.192), (sd * (pe + 18), ze + 0.145 - k)], [0.036, 0.038, 0.030, 0.014], br, 0.006, ar)   # Braue
    nl = 0.29 + 0.03 * v(4)
    for sd in (1, -1): _scheibe(e, I, hr, sd * 4.0, 0.14 - nl - 0.050 + DZ, 0.006, 0.020, 0.013, 0.016, tuple(haut * (0.42, 0.30, 0.27)), (8, 6), art=ar)   # Nasenloecher
    if not geformt: I.limb(e, tuple(pt(hr, 0, 0.09 + DZ, 1.0, -0.03)), tuple(pt(hr, 0, 0.13 - nl + DZ, 1.0, 0.095)), hr * 0.040, hr * 0.072, tuple(haut * 0.955), 8)
    zm = -0.410 + DZ; mw = 13.5 + 1.2 * v(6); h = 0.010 * v(2) + (0.016 if wenzl else 0.006)                                        # Mundspalt: EINE Linie in der Rille zwischen den Lippen
    _bogen(e, I, hr, [(-mw, zm + h), (-mw * 0.5, zm + 0.002), (0, zm - 0.003), (mw * 0.5, zm + 0.002), (mw, zm + h)], [0.007, 0.012, 0.013, 0.012, 0.007], (0.33, 0.14, 0.13), -0.002, ar)
    if bart == "schnauz":
        for sd in (1, -1): _bogen(e, I, hr, [(0, zm + 0.088), (sd * 10, zm + 0.070), (sd * 21, zm + 0.020)], [0.058, 0.052, 0.018], br, 0.022, ar)
    return e
def muetze(I, hr, gr=(0.50, 0.50, 0.45)):
    """Wachstuchmuetze mit grauem Ueberzug: weicher und niedriger als der alte Zylinder, folgt dem schmaleren Kopf; kleiner, nach unten geneigter Schirm."""
    m = Geo()
    if R17:                                                                                                                         # Runde 17 (Nutzer: Wenzls Muetze flimmert, r 10:16): das Band war eine zweite Schale ~1 mm vor der Wand
        m.revolve([(1.012, 0.515), (1.026, 0.545), (1.028, 0.60), (1.026, 0.665), (1.022, 0.68)], 32, tuple(c * 0.84 for c in gr))   # -> Z-Kampf aus der Ferne. Jetzt EINE Wand: unten das dunklere Band, darueber der Bezug (gleiche Form, keine Doppelflaeche)
        m.revolve([(1.022, 0.68), (1.03, 0.86), (1.045, 0.98), (0.99, 1.07), (0.70, 1.125), (0.30, 1.145), (0.004, 1.15)], 32, gr)
    else: m.revolve([(1.005, 0.52), (1.015, 0.58), (1.03, 0.86), (1.045, 0.98), (0.99, 1.07), (0.70, 1.125), (0.30, 1.145), (0.004, 1.15)], 32, gr); m.revolve([(1.012, 0.515), (1.028, 0.545), (1.028, 0.66), (1.020, 0.68)], 32, tuple(c * 0.84 for c in gr))
    o = Geo(); I.add(o, m, I.sc(hr * SX * 1.05, hr * SY * 1.075, hr)); P = []; dk = (0.09, 0.09, 0.10); ph = np.linspace(-62, 62, 17)
    def kante(a, t):                                                                                                               # t = 0 am Kopf, 1 Aussenkante; der Schirm faellt nach vorn ab
        c = math.radians(a); w = 0.30 * math.cos(math.radians(a * 90 / 62)) ** 0.8; rr = 1.03 + w * t; return np.array((SX * 1.05 * rr * math.cos(c), SY * 1.075 * rr * math.sin(c), 0.555 - 0.13 * w * t / 0.30)) * hr
    for a0, a1 in zip(ph[:-1], ph[1:]):
        for dz in (0.0, -0.028 * hr):
            p = [kante(a0, 0), kante(a1, 0), kante(a1, 1), kante(a0, 1)]; p = [q + np.array((0, 0, dz)) for q in p]; P += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]] if dz == 0 else [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]
        a, b = kante(a0, 1), kante(a1, 1); d = np.array((0, 0, -0.028 * hr)); P += [[a, b, b + d], [a, b + d, a + d]]
    o.tris(np.array(P), np.asarray(dk, np.float32)); return o
