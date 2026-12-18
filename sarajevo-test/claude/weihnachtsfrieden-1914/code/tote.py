"""Gefallene und Fallende fuer Mengen (Runde 12, Rueckmeldung A5: „Tote liegen falsch – wie zielend. Fuer den ganzen Film: schlaff, verdreht, nicht in
Schuetzenhaltung. Fallen weniger steif.“). Gewalt stilisiert: kein Blut, keine Wunden.

Figur aus Gelenken (wie gheluvelt.kerl: runder Rumpf, Kegel-Glieder, Kugelhaende, Kopf ohne Gesicht mit Kopfbedeckung), aber jedes Gelenk frei gesetzt:
  tot(var, ...)   liegt still, eine von VAR Haltungen (baeuchlings mit ausgebreiteten Armen und angezogenem Knie; auf der Seite gekruemmt; auf dem Ruecken,
                  ein Arm ueber dem Kopf; baeuchlings, ein Arm unter dem Leib; vornueber auf die Knie gesunken). Gewehr liegt NEBEN dem Mann, die Muetze teils daneben.
  fall(u, var)    u = 0..1: aus dem Laufschritt getroffen – kurzer Ruck zurueck, Arme fliegen, Gewehr faellt, die Knie knicken ein, der Leib sackt in die Endhaltung var.
Alles Blick/Kopf nach +x (Laufrichtung), Boden z = 0; der Aufrufer dreht (ang) und setzt. kopf = "muetze" | "pickel" | "brit" | "bar"."""
import math
import numpy as np
from drei import Geo
import drei
import innen as I, front

FG = np.array(front.FELDGRAU); KH = np.array(front.KHAKI); HAUT = np.array(I.SKIN); LED = (0.30, 0.20, 0.12); HOLZ = (0.26, 0.17, 0.10)
VAR = 5
NF = 19                                                                                   # Nacht-Runde: Zwischenbilder eines Sturzes (vorher 7 – der Fall wirkte ruckhaft)
def _n(v): v = np.asarray(v, float); return v / max(float(np.linalg.norm(v)), 1e-9)
def _sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

# ---- Endhaltungen (Kopf nach +x): Becken, Rumpfachse, linke Seite, Haende L/R + Ellbogenpole, Fuesse L/R + Kniepole, Zehen L/R, Gewehr, Kopf (Mitte, Gesicht, Scheitel), Muetze ab
def _halt(var):
    if var == 0:      # baeuchlings, Arme ausgebreitet, rechtes Knie seitlich angezogen, Kopf zur Seite
        return dict(P=(0.0, 0.0, 0.13), u=(1.0, 0.12, -0.03), s=(-0.12, 1.0, 0.0), H=[(0.62, 0.70, 0.05), (0.18, -0.52, 0.05)], HP=[(0.2, 0.4, 1.0), (0.0, -0.3, 1.0)],
                    F=[(-0.86, 0.22, 0.08), (-0.40, -0.46, 0.09)], FP=[(0, 0, 1.0), (0.2, -1.0, 0.25)], Z=[(-0.8, 0.1, -0.55), (-0.5, -0.6, -0.4)], G=((0.55, -0.80, 0.035), (1.78, -0.52, 0.035)),
                    K=(0.69, 0.10, 0.115), KF=(0.0, 0.8, -0.6), KS=(1.0, 0.1, 0.0), ab=False)
    if var == 1:      # auf der rechten Seite gekruemmt, Knie angezogen, Arme vor dem Leib
        return dict(P=(0.0, 0.0, 0.21), u=(1.0, -0.05, 0.02), s=(0.0, 0.20, 1.0), H=[(0.50, 0.46, 0.12), (0.64, 0.30, 0.05)], HP=[(0.0, 1.0, 0.5), (0.0, 1.0, -0.2)],
                    F=[(-0.38, 0.46, 0.21), (-0.52, 0.32, 0.07)], FP=[(0.1, 1.0, 0.1), (0.1, 1.0, 0.0)], Z=[(0.2, 0.3, 0.9), (0.1, 0.2, 0.95)], G=((-0.25, 0.95, 0.035), (0.98, 0.80, 0.035)),
                    K=(0.67, 0.05, 0.16), KF=(0.0, 1.0, -0.1), KS=(1.0, 0.25, 0.0), ab=True)
    if var == 2:      # auf dem Ruecken, linker Arm ueber dem Kopf, rechtes Bein seitlich gefallen, Kopf zur Seite
        return dict(P=(0.0, 0.0, 0.14), u=(1.0, -0.08, 0.03), s=(0.0, -1.0, 0.0), H=[(1.02, -0.40, 0.05), (0.05, 0.44, 0.05)], HP=[(0.0, -0.4, 1.0), (0.0, 0.4, 1.0)],
                    F=[(-0.86, -0.26, 0.08), (-0.56, 0.34, 0.08)], FP=[(0, 0, 1.0), (0.0, 0.8, 0.6)], Z=[(0.1, -0.5, 0.85), (0.1, 0.8, 0.5)], G=((0.30, 0.78, 0.035), (1.52, 1.00, 0.035)),
                    K=(0.67, -0.05, 0.12), KF=(0.0, 0.85, 0.5), KS=(1.0, 0.0, 0.0), ab=True)
    if var == 3:      # baeuchlings, linker Arm unter dem Leib, rechter nach hinten, Beine leicht gekreuzt, Kopf zur anderen Seite
        return dict(P=(0.0, 0.0, 0.15), u=(1.0, -0.15, -0.03), s=(0.10, 1.0, 0.25), H=[(0.36, 0.04, 0.05), (-0.12, -0.36, 0.05)], HP=[(0.0, 1.0, 0.0), (0.0, -0.4, 1.0)],
                    F=[(-0.86, -0.12, 0.08), (-0.83, -0.33, 0.10)], FP=[(0, 0, 1.0), (0, -0.3, 1.0)], Z=[(-0.8, 0.0, -0.55), (-0.6, -0.3, -0.7)], G=((-0.55, 0.62, 0.035), (0.68, 0.80, 0.035)),
                    K=(0.69, -0.13, 0.115), KF=(0.0, -0.8, -0.6), KS=(1.0, -0.1, 0.0), ab=False)
    # var 4: vornueber auf die Knie gesunken, Gesicht am Boden, Arme schlaff neben dem Kopf
    return dict(P=(0.0, 0.0, 0.47), u=(0.80, 0.0, -0.62), s=(0.0, 1.0, 0.0), H=[(0.60, 0.40, 0.05), (0.66, -0.30, 0.05)], HP=[(0.3, 1.0, 0.6), (0.3, -1.0, 0.6)],
                F=[(-0.36, 0.14, 0.07), (-0.34, -0.15, 0.07)], FP=[(1.0, 0.1, -0.3), (1.0, -0.1, -0.3)], Z=[(-1.0, 0.0, -0.1), (-1.0, 0.0, -0.1)], G=((0.15, -0.78, 0.035), (1.36, -0.60, 0.035)),
                K=(0.57, 0.04, 0.12), KF=(-0.3, 0.3, -0.9), KS=(0.9, 0.0, -0.4), ab=False)

def _lauf():
    """Laufschritt mit vorgehaltenem Gewehr (wie kerl "sturm")."""
    return dict(P=(0.0, 0.0, 0.88), u=(0.28, 0.0, 1.0), s=(0.0, 1.0, 0.0), H=[(0.50, 0.06, 1.16), (0.20, -0.17, 0.98)], HP=[(-0.3, 0.8, -1.0), (-0.3, -0.8, -1.0)],
                F=[(0.36, 0.09, 0.07), (-0.34, -0.09, 0.20)], FP=[(1.0, 0, 0), (1.0, 0, 0)], Z=[(1.0, 0, -0.1), (0.6, 0, -0.8)], G=None, K=None, KF=None, KS=None, ab=False)
def _ruck():
    """Getroffen: Ruck zurueck, Arme fliegen auf, das Gewehr ist los."""
    return dict(P=(-0.04, 0.0, 0.86), u=(-0.12, 0.05, 1.0), s=(0.0, 1.0, 0.0), H=[(0.25, 0.46, 1.30), (0.10, -0.50, 1.18)], HP=[(-0.3, 1.0, -0.6), (-0.3, -1.0, -0.6)],
                F=[(0.30, 0.10, 0.07), (-0.28, -0.10, 0.10)], FP=[(1.0, 0, 0), (1.0, 0, 0)], Z=[(1.0, 0, -0.1), (1.0, 0, -0.3)], G=None, K=None, KF=None, KS=None, ab=False)
def _knick(var):
    """Die Knie geben nach, der Leib sackt vor- oder seitwaerts (je nach Endhaltung)."""
    sd = {0: 0.10, 1: 0.35, 2: -0.05, 3: -0.10, 4: 0.0}[var]; rueck = var == 2
    return dict(P=(0.12 if not rueck else -0.10, sd * 0.4, 0.50), u=((0.55 if not rueck else -0.45), sd, 0.85), s=(0.0, 1.0, 0.0) if var != 1 else (0.0, 0.8, 0.6),
                H=[(0.45, 0.30, 0.50), (0.40, -0.32, 0.46)], HP=[(0.2, 1.0, -0.5), (0.2, -1.0, -0.5)],
                F=[(0.30, 0.13, 0.07), (-0.12, -0.13, 0.07)], FP=[(1.0, 0.1, 0.0), (1.0, -0.1, 0.0)], Z=[(1.0, 0, -0.2), (0.2, 0, -0.9)], G=None, K=None, KF=None, KS=None, ab=False)

def _mix(A, B, w):
    C = {}
    for k in ("P", "u", "s"): C[k] = tuple(np.asarray(A[k], float) * (1 - w) + np.asarray(B[k], float) * w)
    for k in ("H", "HP", "F", "FP", "Z"): C[k] = [tuple(np.asarray(a, float) * (1 - w) + np.asarray(b, float) * w) for a, b in zip(A[k], B[k])]
    if all(X.get(k) is None for X in (A, B) for k in ("K", "KF", "KS")): C["K"] = C["KF"] = C["KS"] = None
    else:                                                                                 # Kopf im Rumpf-Rahmen mischen (vorher absolut: wechselte er von „am Hals" zur Endlage am Boden,
        la, lb = _kopf_lokal(A), _kopf_lokal(B); P, f, s, u = _rahmen(C)                  #  sprang der Kopf sofort dorthin und der Hals wurde zur rumpflangen Stange, Pruefung 523,8 s)
        k_, kf, ks = [np.asarray(a, float) * (1 - w) + np.asarray(b, float) * w for a, b in zip(la, lb)]
        C["K"] = tuple(P + f * k_[0] + s * k_[1] + u * k_[2]); C["KF"] = tuple(f * kf[0] + s * kf[1] + u * kf[2]); C["KS"] = tuple(f * ks[0] + s * ks[1] + u * ks[2])
    C["G"] = B["G"]; C["ab"] = B["ab"]; return C

def _rahmen(J):
    """Rumpf-Rahmen wie in _figur: Becken P, vorn f, links s, Rumpfachse u."""
    P = np.array(J["P"], float); u = _n(J["u"]); s = np.array(J["s"], float); s = _n(s - u * float(s @ u)); f = _n(np.cross(s, u)); return P, f, s, u
def _kopf_lokal(J):
    """Kopfmitte, Gesicht und Scheitel im Rumpf-Rahmen (fehlt K: Kopf aufrecht auf dem Hals wie in _figur)."""
    P, f, s, u = _rahmen(J); R = np.stack([f, s, u])
    if J.get("K") is None: return np.array((0.02, 0.0, 0.68)), np.array((1.0, 0.0, 0.0)), np.array((0.0, 0.0, 1.0))
    return R @ (np.array(J["K"], float) - P), R @ np.array(J["KF"], float), R @ np.array(J["KS"], float)

def _figur(J, col=None, kopf="muetze", gepaeck=True, gewehr=None, ab=False, muetze_ab=None, muetze_w=1.0):
    """Gelenke J -> Geo. gewehr = (a, b) Endpunkte (oder None); muetze_ab = Lage der abgefallenen Muetze (x, y, z) oder None; muetze_w = 0..1: die Muetze faellt
    vom Kopf (0) zu dieser Lage (1)."""
    import gheluvelt as GH
    g = Geo(); col = FG if col is None else np.asarray(col, float); hose = col * 0.84; brit = kopf == "brit"
    P = np.array(J["P"], float); u = _n(J["u"]); s = np.array(J["s"], float); s = _n(s - u * float(s @ u)); f = _n(np.cross(s, u))
    W = lambda p: P + f * p[0] + s * p[1] + u * p[2]
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = f, s, u, P
    b = Geo(); b.revolve([(0.0, 0.0), (0.150, 0.02), (0.168, 0.16), (0.186, 0.42), (0.170, 0.56), (0.075, 0.63), (0.0, 0.64)], 10, col); I.add(g, b, M @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))
    r_ = Geo(); r_.revolve([(0.172, 0.13), (0.178, 0.155), (0.172, 0.18)], 10, LED); I.add(g, r_, M @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))
    for i, sd in enumerate((1, -1)):                                                                       # Beine
        hp = W((0.0, sd * 0.085, 0.0)); kn, fu = I._ik(hp, np.array(J["F"][i], float), 0.45, 0.41, J["FP"][i]); fu[2] = max(fu[2], 0.06)
        I.limb(g, tuple(hp), tuple(kn), 0.088, 0.076, hose, 6); I.limb(g, tuple(kn), tuple(fu), 0.074, 0.066, col * 0.72 if brit else hose, 6)
        z_ = _n(J["Z"][i]); I.limb(g, tuple(kn + (fu - kn) * 0.3), tuple(fu), 0.076, 0.068, LED, 6); I.limb(g, tuple(fu - z_ * 0.03), tuple(fu + z_ * 0.15), 0.062, 0.05, LED, 5)
    for i, sd in enumerate((1, -1)):                                                                       # Arme
        S = W((0.0, sd * 0.225, 0.50)); el, ha = I._ik(S, np.array(J["H"][i], float), 0.30, 0.27, J["HP"][i]); ha[2] = max(ha[2], 0.045)
        I.limb(g, tuple(S), tuple(el), 0.056, 0.048, col, 5); I.limb(g, tuple(el), tuple(ha), 0.048, 0.042, col, 5); g.sphere(tuple(ha), 0.044, HAUT, 0.0, 5, 3)
    nk = W((0.02, 0.0, 0.56)); kc = np.array(J["K"], float) if J.get("K") is not None else W((0.02, 0.0, 0.68))
    zs = _n(J["KS"]) if J.get("KS") is not None else u; fx = np.array(J["KF"], float) if J.get("KF") is not None else f; fx = _n(fx - zs * float(fx @ zs)); ys = np.cross(zs, fx)
    Hd = np.eye(4); Hd[:3, 0], Hd[:3, 1], Hd[:3, 2], Hd[:3, 3] = fx, ys, zs, kc
    h_ = Geo(); h_.sphere((0, 0, 0), 0.108, HAUT, 0.0, 8, 6); I.add(g, h_, Hd); I.limb(g, tuple(nk), tuple(kc - zs * 0.06), 0.055, 0.05, HAUT, 5)
    if muetze_ab is not None and kopf in ("muetze", "brit", "pickel"):
        hm = Geo(); GH.kopfzeug(hm, np.eye(4), kopf); c = np.array(muetze_ab, float)
        Mg = I.tr(c[0], c[1], c[2] - 0.035) @ I.rz(0.7) @ I.rx(0.35)                                          # die Muetze liegt daneben, etwas gekippt
        if muetze_w < 1.0:                                                                                 # faellt vom Kopf: Ort waagrecht gleichmaessig, senkrecht beschleunigt, Drehung gemischt
            w = max(0.0, muetze_w); Mm = np.eye(4); Mm[:2, 3] = Hd[:2, 3] * (1 - w) + Mg[:2, 3] * w; Mm[2, 3] = Hd[2, 3] * (1 - w * w) + Mg[2, 3] * w * w
            U_, _, V_ = np.linalg.svd(Hd[:3, :3] * (1 - w) + Mg[:3, :3] * w); Mm[:3, :3] = U_ @ V_; Mg = Mm
        I.add(g, hm, Mg)
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.25, 0.20, 0.14), 0.0, 8, 5); I.add(g, d, Hd @ I.tr(-0.012, 0, 0.028) @ I.sc(0.108, 0.110, 0.095))   # Haar
    else: GH.kopfzeug(g, Hd, kopf)
    if gepaeck:                                                                                            # Tornister / Pack auf dem Ruecken (-f)
        p_ = Geo(); p_.sphere((0, 0, 0), 1.0, (0.44, 0.42, 0.33) if not brit else KH * 0.8, 0.0, 7, 5); I.add(g, p_, M @ I.tr(-0.20, 0, 0.37) @ I.sc(0.10, 0.17, 0.20))
        if not brit and drei.LOOK:
            mr = (0.52, 0.53, 0.50); Q = [(-0.165, 0.22), (-0.165, 0.50)] + [(-0.165 + 0.075 * (1 - math.cos(a)), 0.50 + 0.075 * math.sin(a)) for a in (0.5, 1.0, math.pi / 2)]; Q = Q + [(-y, z) for y, z in reversed(Q)]
            for (y0, z0), (y1, z1) in zip(Q[:-1], Q[1:]): I.limb(g, tuple(W((-0.215, y0, z0))), tuple(W((-0.215, y1, z1))), 0.050, 0.050, mr, 6)
            I.limb(g, tuple(W((-0.315, 0.0, 0.33))), tuple(W((-0.315, 0.0, 0.45))), 0.062, 0.062, (0.24, 0.24, 0.25), 7)
    if gewehr is not None: I.limb(g, tuple(gewehr[0]), tuple(gewehr[1]), 0.024, 0.014, HOLZ, 5)
    return g

def _jitter(J, seed):
    if not seed: return J
    r = np.random.default_rng(seed); J = dict(J)
    J["H"] = [tuple(np.array(h) + (r.uniform(-0.08, 0.08), r.uniform(-0.08, 0.08), 0.0)) for h in J["H"]]; J["F"] = [tuple(np.array(h) + (r.uniform(-0.06, 0.06), r.uniform(-0.06, 0.06), 0.0)) for h in J["F"]]
    return J

def tot(var=0, kopf="muetze", col=None, gepaeck=True, gewehr=True, seed=0):
    """Liegender Gefallener in Endhaltung var (0..VAR-1)."""
    J = _jitter(_halt(var % VAR), seed); mab = None
    if J["ab"] and kopf != "bar": k = np.array(J["K"], float); mab = (k[0] + 0.30, k[1] + (0.28 if var != 2 else -0.30), 0.0)
    return _figur(J, col, kopf, gepaeck, J["G"] if gewehr else None, muetze_ab=mab)

def fall(u, var=0, kopf="muetze", col=None, gepaeck=True, gewehr=True, seed=0):
    """Sturz aus dem Laufschritt, u = 0..1 (etwa 1,1 s): 0–0,18 Ruck, 0,18–0,55 Knie knicken, 0,55–1 sackt in die Endhaltung (Beschleunigung zum Boden hin)."""
    var = var % VAR; E = _jitter(_halt(var), seed); L, Rk, Kn = _lauf(), _ruck(), _knick(var)
    if var == 2: E = dict(E)                                                                              # nach hinten gefallen: Endhaltung um 180 Grad gedreht, etwas hinter dem Laeufer
    rot = {0: 0.0, 1: 0.55, 2: math.pi, 3: -0.25, 4: 0.0}[var]; c, s_ = math.cos(rot), math.sin(rot); dx = {0: 0.55, 1: 0.25, 2: -0.75, 3: 0.55, 4: 0.30}[var]
    def dreh(v, pos=True): v = np.asarray(v, float); w = np.array((c * v[0] - s_ * v[1], s_ * v[0] + c * v[1], v[2])); return tuple(w + (dx, 0.0, 0.0)) if pos else tuple(w)
    E2 = dict(E); E2["P"] = dreh(E["P"]); E2["u"] = dreh(E["u"], False); E2["s"] = dreh(E["s"], False); E2["H"] = [dreh(h) for h in E["H"]]; E2["HP"] = [dreh(h, False) for h in E["HP"]]
    E2["F"] = [dreh(h) for h in E["F"]]; E2["FP"] = [dreh(h, False) for h in E["FP"]]; E2["Z"] = [dreh(h, False) for h in E["Z"]]; E2["K"] = dreh(E["K"]); E2["KF"] = dreh(E["KF"], False); E2["KS"] = dreh(E["KS"], False)
    E2["G"] = (dreh(E["G"][0]), dreh(E["G"][1]))
    if u < 0.18: J = _mix(L, Rk, _sm(u / 0.18))
    elif u < 0.55: J = _mix(Rk, Kn, _sm((u - 0.18) / 0.37))
    elif u < 0.84: w = (u - 0.55) / 0.29; J = _mix(Kn, E2, (w * w * (3 - 2 * w) * 0.35 + w * w * 0.65) * 1.05)     # sackt mit Schwung zu Boden, etwas ueber die Endhaltung hinaus
    else: w = (u - 0.84) / 0.16; J = _mix(Kn, E2, 1.05 - 0.05 * w * w * (3 - 2 * w))                                   # Aufprall: setzt sich in die Endhaltung (Nachfedern)
    if u >= 0.999: J = E2
    gw = None
    if gewehr:                                                                                            # Gewehr: in den Haenden, ab dem Ruck los, faellt bis 0,6 auf den Boden neben ihn
        h0, h1 = np.array(L["H"][1], float), np.array(L["H"][0], float); d = _n(h1 - h0); A0, B0 = h0 - d * 0.32, h0 + d * 0.92; A1, B1 = np.array(E2["G"][0]), np.array(E2["G"][1])
        w = _sm((u - 0.12) / 0.50); fz = 1 - (1 - w) ** 2; A = A0 * (1 - w) + A1 * w; B = B0 * (1 - w) + B1 * w; A[2] = A0[2] * (1 - fz) + A1[2] * fz; B[2] = B0[2] * (1 - fz) + B1[2] * fz; gw = (A, B)
    mab = None; mw = _sm((u - 0.30) / 0.36)                                                               # Muetze faellt 0,30–0,66 vom Kopf (vorher sprang sie bei 0,5 auf den Boden)
    if E2["ab"] and kopf != "bar" and mw > 0.0: k = np.array(E2["K"], float); mab = (k[0] + 0.30 * c, k[1] + 0.30 * s_ + (0.28 if var != 2 else -0.30), 0.0)
    return _figur(J, col, kopf, gepaeck, gw, muetze_ab=mab, muetze_w=mw)
