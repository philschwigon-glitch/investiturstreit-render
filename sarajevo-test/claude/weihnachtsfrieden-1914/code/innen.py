"""Baukasten fuer Nahszenen: Zimmer im Stil der DDR der 1970er (aufgeschnitten wie ein Puppenhaus), Moebel, Naehmaschine,
Ofen, Figuren mit Haltung (sitzen, stehen, gehen, greifen), Auto mit Haenger. Alles allgemeine Modelle – keine Portraets, keine
bestimmten Fabrikate. Masse in Metern; Modelle stehen im Ursprung, Blick/Front nach +x; versetzen mit put() oder place().

Stil (Rueckmeldung 5, Vorbilder quellen/vorbild/*.webp): Holzspielzeug – glatte Eikoepfe ohne Gesicht mit Haarkappe, Pullover mit
Rollkragen und Buendchen, runde Glieder, Kugelhaende. Bauregel gegen Flimmern: nie zwei sichtbare Flaechen in derselben Ebene
(Teile durchdringen sich um >= 1 cm oder stossen stumpf aneinander), keine duennen dunklen Fugen, Kanten gefast (rbox)."""
import os, math
import numpy as np
from drei import Geo, ease

SKIN = (0.86, 0.69, 0.53)
WOOD = (0.42, 0.28, 0.17); WOOD_D = (0.30, 0.19, 0.12); WOOD_L = (0.60, 0.45, 0.28)
CREAM = (0.78, 0.72, 0.60); OLIVE = (0.42, 0.44, 0.24); ORANGE = (0.80, 0.42, 0.14); BROWN = (0.36, 0.24, 0.16); MUSTARD = (0.74, 0.58, 0.20)

def rz(a):
    c, s = math.cos(a), math.sin(a); M = np.eye(4); M[0, 0], M[0, 1], M[1, 0], M[1, 1] = c, -s, s, c; return M
def ry(a):
    c, s = math.cos(a), math.sin(a); M = np.eye(4); M[0, 0], M[0, 2], M[2, 0], M[2, 2] = c, s, -s, c; return M
def rx(a):
    c, s = math.cos(a), math.sin(a); M = np.eye(4); M[1, 1], M[1, 2], M[2, 1], M[2, 2] = c, -s, s, c; return M
def tr(x, y, z):
    M = np.eye(4); M[:3, 3] = (x, y, z); return M
def sc(x, y, z):
    return np.diag([x, y, z, 1.0])
def place(x, y, z=0.0, ang=0.0, s=1.0):
    return tr(x, y, z) @ rz(ang) @ sc(s, s, s)
def lokal(p, x, y, z=0.0, ang=0.0, s=1.0):
    """Weltpunkt p in die Koordinaten einer Figur umrechnen, die mit put(g, f, x, y, z, ang, s) aufgestellt wird (fuer reach=)."""
    return tuple((np.linalg.inv(place(x, y, z, ang, s)) @ np.array([p[0], p[1], p[2], 1.0]))[:3])

def add(g, sub, M=None):
    """Teilnetz mit Matrix M in g einfuegen."""
    d = sub.data() if isinstance(sub, Geo) else sub
    if len(d) == 0: return g
    P = d[:, :3]; N = d[:, 3:6]
    if M is not None:
        A = M[:3, :3]; P = P @ A.T + M[:3, 3]; N = N @ np.linalg.inv(A); N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        if np.linalg.det(A) < 0: P = P.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3); N = N.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3); d = d.reshape(-1, 3, 10)[:, ::-1].reshape(-1, 10)
    g.p.append(P.astype(np.float32)); g.n.append(N.astype(np.float32)); g.c.append(d[:, 6:9]); g.e.append(d[:, 9]); return g

def put(g, sub, x, y, z=0.0, ang=0.0, s=1.0):
    return add(g, sub, place(x, y, z, ang, s))

def _axis(p0, p1):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); v = p1 - p0; L = float(np.linalg.norm(v))
    if L < 1e-6: return None, 0.0
    z = v / L; a = np.array([0, 1.0, 0]) if abs(z[1]) < 0.9 else np.array([1.0, 0, 0]); x = np.cross(a, z); x /= np.linalg.norm(x); y = np.cross(z, x)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, p0; return M, L

def limb(g, p0, p1, r0, r1, col, seg=12, emi=0.0):
    """Kegelstumpf von p0 nach p1 (beide Enden flach geschlossen)."""
    M, L = _axis(p0, p1)
    if M is None: return
    sub = Geo().revolve([(r0, 0.0), (r1, L)], seg, col, emi, cap=True)
    a = np.linspace(0, 2 * math.pi, seg + 1); sub.tris([[(0, 0, 0), (r0 * math.cos(a[i + 1]), r0 * math.sin(a[i + 1]), 0), (r0 * math.cos(a[i]), r0 * math.sin(a[i]), 0)] for i in range(seg)], col, emi)
    add(g, sub, M)

def capsule(g, p0, p1, r0, r1, col, seg=16, emi=0.0, ends=(True, True)):
    """Runder Stab von p0 nach p1 mit Halbkugeln an den Enden (Arme, Beine, Polster)."""
    M, L = _axis(p0, p1)
    if M is None: return
    prof = []
    if ends[0]: prof += [(max(1e-4, r0 * math.cos(t)), -r0 * math.sin(t)) for t in np.linspace(math.pi / 2, 0.0, 5)[:-1]]
    prof += [(r0, 0.0), (r1, L)]
    if ends[1]: prof += [(max(1e-4, r1 * math.cos(t)), L + r1 * math.sin(t)) for t in np.linspace(0.0, math.pi / 2, 5)[1:]]
    add(g, Geo().revolve(prof, seg, col, emi), M)

def _tris_n(g, P, N, col, emi=0.0):
    """Dreiecke mit vorgegebenen (glatten) Normalen; Umlaufsinn wird an die Normalen angepasst."""
    P = np.asarray(P, np.float32).reshape(-1, 3, 3); N = np.asarray(N, np.float32).reshape(-1, 3, 3)
    gn = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); bad = (gn * N.sum(1)).sum(1) < 0
    P[bad] = P[bad][:, ::-1]; N[bad] = N[bad][:, ::-1]
    col = np.asarray(col, np.float32)
    if col.ndim == 3: col = col.copy(); col[bad] = col[bad][:, ::-1]
    return g.tris(P, col, emi, N)

def rbox(g, c0, c1, col, r=0.015, emi=0.0):
    """Quader mit gefasten, weich schattierten Kanten (26 Flaechen). r = Breite der Fase."""
    c0, c1 = np.minimum(c0, c1).astype(float), np.maximum(c0, c1).astype(float); ctr = (c0 + c1) / 2; hf = (c1 - c0) / 2; r = float(min(r, hf.min() * 0.49))
    E = np.eye(3); P, N = [], []
    def pt(a, sa, sb, sc_):                       # Punkt auf der Flaeche a (Vorzeichen sa), Ecke (sb, sc_) der beiden anderen Achsen
        b, c = (a + 1) % 3, (a + 2) % 3; v = np.zeros(3); v[a] = sa * hf[a]; v[b] = sb * (hf[b] - r); v[c] = sc_ * (hf[c] - r); return ctr + v
    def quad(q, n):
        for i in ((0, 1, 2), (0, 2, 3)): P.append([q[j] for j in i]); N.append([n[j] for j in i])
    for a in range(3):
        for sa in (-1, 1):
            n = sa * E[a]; quad([pt(a, sa, -1, -1), pt(a, sa, 1, -1), pt(a, sa, 1, 1), pt(a, sa, -1, 1)], [n] * 4)
    for a in range(3):                            # Kanten zwischen Flaeche a und Flaeche b, entlang c
        b, c = (a + 1) % 3, (a + 2) % 3
        for sa in (-1, 1):
            for sb in (-1, 1):
                def pa(s3): return pt(a, sa, sb, s3)
                def pb(s3):
                    v = np.zeros(3); v[b] = sb * hf[b]; v[a] = sa * (hf[a] - r); v[c] = s3 * (hf[c] - r); return ctr + v
                quad([pa(-1), pa(1), pb(1), pb(-1)], [sa * E[a], sa * E[a], sb * E[b], sb * E[b]])
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                s = (sx, sy, sz); q = []
                for a in range(3):
                    v = np.array([s[k] * (hf[k] - r) for k in range(3)]); v[a] = s[a] * hf[a]; q.append(ctr + v)
                P.append(q); N.append([s[a] * E[a] for a in range(3)])
    _tris_n(g, P, N, col, emi); return g

def gitter(g, P, col, emi=0.0, wrap=True, out=None, flip=False):
    """Glatt schattiertes Netz aus einem Punktraster P[m, n, 3] (m Schnitte, n Punkte je Schnitt; wrap = Schnitte sind Ringe).
    col: eine Farbe oder je Feld (m-1, n', 3). Normalen zeigen vom Schwerpunkt (oder von out) weg."""
    P = np.asarray(P, float); m, n = P.shape[:2]
    du = (np.roll(P, -1, 1) - np.roll(P, 1, 1)) if wrap else np.gradient(P, axis=1); dv = np.gradient(P, axis=0)
    N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    c = P.reshape(-1, 3).mean(0) if out is None else np.asarray(out, float)
    if ((N * (P - c)).sum(-1).sum() < 0) != flip: N = -N
    j1 = (np.arange(n) + 1) % n if wrap else np.arange(1, n); j0 = np.arange(n) if wrap else np.arange(n - 1)
    Q = np.stack([P[:-1][:, j0], P[:-1][:, j1], P[1:][:, j1], P[1:][:, j0]], 2).reshape(-1, 4, 3); NQ = np.stack([N[:-1][:, j0], N[:-1][:, j1], N[1:][:, j1], N[1:][:, j0]], 2).reshape(-1, 4, 3)
    col = np.asarray(col, np.float32); T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0); NT = np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]], 0)
    if col.ndim == 3: col = col.reshape(-1, 3); col = np.concatenate([col, col], 0)
    e = np.asarray(emi, np.float32)
    if e.ndim >= 1: e = e.reshape(-1); e = np.concatenate([e, e], 0)
    _tris_n(g, T, NT, col, e); return g

def _chaikin(prof, it=2):
    p = np.asarray(prof, float)
    for _ in range(it):
        q = [p[0]]
        for a, b in zip(p[:-1], p[1:]): q += [0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b]
        q.append(p[-1]); p = np.array(q)
    return p

# ------------------------------------------------------------------------------------------------ Figuren
_ARMS0 = ((0.08, 0.15), (0.08, 0.15))
# Gangarten wie in c04: Schrittlaenge (m bei 1,75 m Groesse), Standanteil, Fusshub, Rumpfneigung, Armschwung, Ellbogen, Versatz
GAITS = dict(walk=(0.72, 0.60, 0.10, 0.05, 0.45, 0.30, 0.04), schleichen=(0.46, 0.68, 0.07, 0.16, 0.20, 0.55, 0.02), jog=(1.15, 0.38, 0.30, 0.15, 0.80, 1.30, -0.05), fast=(1.90, 0.24, 0.46, 0.26, 1.00, 1.50, -0.14))

MOCAP = os.environ.get("MOCAP_AUS") is None                   # echte Bewegungsaufnahmen fuer walk= (code/mocap.py); MOCAP_AUS=1 schaltet auf den gerechneten Gang zurueck
MOCAP_GANG = dict(walk="gehen", jog="joggen", fast="rennen")
GANG2 = os.environ.get("GANG_ALT") is None                     # Gang 2 (abrollender Fuss); GANG_ALT=1 zeigt zum Vergleich den alten Scherengang

def _ik(a, c, l1, l2, pole):
    """Zwei Glieder von a nach c; gibt das Gelenk und das (ggf. herangezogene) Ende zurueck. pole = wohin das Gelenk ausweicht."""
    a, c = np.asarray(a, float), np.asarray(c, float); v = c - a; d = float(np.linalg.norm(v)); mx = (l1 + l2) * 0.998; mn = abs(l1 - l2) + 0.02
    if d < 1e-6: v = np.array([0, 0, -1.0]); d = 1.0
    e = v / d; d2 = min(max(d, mn), mx); c = a + e * d2
    x = (l1 * l1 - l2 * l2 + d2 * d2) / (2 * d2); h = math.sqrt(max(l1 * l1 - x * x, 0.0))
    p = np.asarray(pole, float); p = p - e * float(p @ e); n = float(np.linalg.norm(p)); p = p / n if n > 1e-6 else np.array([0, 0, -1.0])
    return a + e * x + p * h, c

def _hair(Hd, hr, s, hair, style):
    """Haarkappe: Kugelkappe um eine nach hinten geneigte Achse (sauberer Rand = Pony vorn, Nacken hinten) + Zusaetze je Frisur."""
    g = Geo()
    def kappe(tilt, lo, side=0.0, k=1.075, zs=1.0, off=(0, 0, 0), col=hair, seg=32):
        th = np.linspace(math.radians(lo), math.pi / 2, 14); prof = [(max(1e-4, math.cos(t)) * (0.985 if i == 0 else 1.0), math.sin(t)) for i, t in enumerate(th)]
        cap = Geo().revolve(prof, seg, col); add(g, cap, Hd @ tr(*off) @ sc(hr * 0.96 * k, hr * 0.92 * k, hr * 1.12 * k * zs) @ rx(side) @ ry(-math.radians(tilt)))
    dk = tuple(c * 0.86 for c in hair)
    if style == "flaum": kappe(28, 32, k=1.035)
    elif style == "topf": kappe(25, 1)
    elif style == "scheitel": kappe(35, -3, side=0.20); kappe(16, 38, side=-0.55, k=1.115)
    elif style in ("lang", "bob", "dutt", "zopf"):
        kappe(33, -2)
        if style == "lang": kappe(100, 8, k=1.10, zs=1.55, off=(-0.012 * s, 0, -0.38 * hr))
        if style == "bob": kappe(96, 14, k=1.12, zs=1.22, off=(-0.010 * s, 0, -0.20 * hr))
        if style == "dutt": add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 16, 10), Hd @ tr(-hr * 0.80, 0, hr * 0.78) @ sc(hr * 0.42, hr * 0.42, hr * 0.38))
        if style == "zopf": capsule(g, (Hd @ np.array([-hr * 0.95, 0, hr * 0.1, 1]))[:3], (Hd @ np.array([-hr * 1.25, 0, -hr * 1.7, 1]))[:3], hr * 0.26, hr * 0.14, dk, 12)
    elif style == "nacken":                                          # antik: Haar bis in den Nacken, Stirn frei
        kappe(30, 2); kappe(98, 12, k=1.09, zs=1.30, off=(-0.012 * s, 0, -0.26 * hr))
    else: kappe(*((44, 6) if KOPF2 else (32, -6)))                   # "kurz" (Runde 6: kuerzer an den Schlaefen – der braune Fleck an der Seite)
    return g

KOERPER2 = os.environ.get("KOERPER_ALT") is None                                                           # Runde 5: Rumpf mit Taille und Schultern
SCHULTER_SEG = (28, 20)                                                                                   # Runde 15 (Nutzer r 10:04: „Uniform an den Schultern flimmert“): die Schulterkugel (r 0,074) hatte 14 x 10 Facetten – deren Durchhang (~3,7 mm) war groesser als
                                                                                                         # ihr Abstand zum Oberarm (r 0,071 = 3 mm): die Facetten stachen wechselweise durch, die Naht oben am Arm war gezackt und flimmerte bei jeder Armbewegung.
                                                                                                         # Dazu Oberarm mit 32 statt 16 Facetten (Durchhang 0,35 statt 1,4 mm; die Naht schneidet flach, jeder mm Durchhang wanderte dort ~3,5 mm)
KOPF2 = os.environ.get("KOPF_ALT") is None                                                                # Runde 6: Kopf mit Kiefer und Kinn
R17_SCHULTER = os.environ.get("SCHULTER_R16") is None                                                      # Runde 17: Schulterkugel/Oberarm schneiden steil (SCHULTER_R16=1 = wie vorher)
HAND = os.environ.get("HAND_AN") is not None                                                              # Runde 9 (Nutzer): Haende wieder wie frueher (Kugel), die Fingerhaende wirkten wie von einer Leiche; HAND_AN=1 zeigt die Fingerhaende


def _hand(g, ha, f, nin, s, skin, kr=0.45):
    """Hand am Handgelenk ha, Unterarmrichtung f, Handflaeche zeigt nach nin (zum Koerper); kr = Kruemmung der Finger (0 gestreckt, ~1.2 Griff)."""
    f = f / np.linalg.norm(f); n = nin - f * float(nin @ f); ln = np.linalg.norm(n)
    if ln < 0.2: n = np.array([0.0, 0.0, -1.0]) - f * float(f[2] * -1.0); ln = np.linalg.norm(n)
    n = n / ln; w = np.cross(n, f); M = np.eye(4); M[:3, 0] = f * 0.046 * s; M[:3, 1] = w * 0.040 * s; M[:3, 2] = n * 0.019 * s; M[:3, 3] = ha + f * 0.038 * s
    add(g, Geo().sphere((0, 0, 0), 1.0, skin, 0.0, 12, 8), M); dk = tuple(c * 0.93 for c in skin)
    for j, o in enumerate((-0.028, -0.0095, 0.0095, 0.028)):
        L = (0.86, 1.0, 0.95, 0.78)[j]; p0 = ha + f * 0.072 * s + w * o * s; c1 = kr * 0.55; c2 = kr * 1.5
        p1 = p0 + (f * math.cos(c1) + n * math.sin(c1)) * 0.040 * L * s; p2 = p1 + (f * math.cos(c2) + n * math.sin(c2)) * 0.036 * L * s
        capsule(g, p0, p1, 0.0105 * s, 0.0098 * s, skin, 6); capsule(g, p1, p2, 0.0098 * s, 0.0088 * s, dk, 6)
    p0 = ha + f * 0.022 * s + w * 0.030 * s; d = f * 0.62 + w * 0.62 + n * (0.25 + 0.35 * kr); d /= np.linalg.norm(d); p1 = p0 + d * 0.040 * s; d2 = f * 0.9 + w * 0.15 + n * (0.2 + 0.5 * kr); d2 /= np.linalg.norm(d2)
    capsule(g, p0, p1, 0.0135 * s, 0.0118 * s, skin, 6); capsule(g, p1, p1 + d2 * 0.032 * s, 0.0118 * s, 0.0100 * s, dk, 6)


def figur(h=1.75, coat=(0.36, 0.38, 0.46), legs=(0.20, 0.20, 0.24), hair=(0.25, 0.20, 0.14), skirt=0, sit=False, seat=0.46,
          arms=_ARMS0, lean=0.0, nod=0.0, turn=0.0, spread=0.0, long_hair=None, kneel=False, step=0.0,
          reach=None, walk=None, tempo="walk", style=None, kopf_art=None, skin=SKIN, shoes=(0.16, 0.11, 0.08), collar=True, legs_fwd=0.43, beine=None, pole=None,
          skin_head=None, gratsche=0.0, sandalen=None, halt=None, pose=None):
    """Figur im Ursprung, Blick nach +x, Fuesse auf z=0. Rueckgabe: Geo mit .hands (links, rechts) und .head (Kopfmitte).
    arms: je Arm (links = +y, rechts = -y) (Schulterwinkel, Ellbogenbeuge) im Bogenmass; 0 = haengt, 1.57 = waagrecht nach vorn.
    lean = Rumpf nach vorn geneigt (negativ = zurueckgelehnt), nod = Kopf gesenkt, turn = Kopf gedreht (+ = nach links),
    spread = Arme seitlich abgespreizt, sit: sitzt auf Hoehe seat (Oberschenkel waagrecht nach vorn); kneel: kniet;
    step = Schrittweite (eingefrorener Schritt, -1..1).
    halt = (links, rechts): wie reach, aber der Punkt liegt im Rumpf (Rumpfkoordinaten, Ursprung Huefte) und wandert mit dem Gang mit.
    pose = Haltung aus einer echten Bewegungsaufnahme (mocap.pose(name, u, s)); walk= nimmt sie von selbst (MOCAP, Zuordnung MOCAP_GANG).
    NEU (alles optional):
    reach = (links, rechts): je Hand ein Zielpunkt (x, y, z) in Figurkoordinaten oder None – der Arm greift per Zwei-Gelenk-Rechnung
            dorthin (Ellbogen nach unten/aussen); zu weite Ziele werden herangezogen. Weltpunkt umrechnen mit lokal(p, x, y, z, ang).
    walk  = Phase des Gehzyklus in Umlaeufen (1.0 = zwei Schritte); Fuesse gefuehrt (Stand/Schwung), Knie beugen, Arme gegenlaeufig,
            Koerper hebt und senkt sich. tempo = "walk" | "schleichen" | "jog" | "fast" (oder eigenes Tupel wie GAITS). Siehe gang().
    style = Frisur: "kurz", "scheitel", "topf", "lang", "bob", "dutt", "zopf", "flaum" (Vorgabe: nach skirt/long_hair/Groesse).
    skin, shoes = Farben; collar = Rollkragen; legs_fwd = wie weit die Oberschenkel beim Sitzen nach vorn reichen (m bei 1,75).
    pole  = (links, rechts): wohin der Ellbogen bei reach= ausweicht (Vorgabe: nach unten/aussen); z. B. (1, 0.3, -0.4) = nach vorn
            unten, wenn die Hand am Kopf liegt und der Ellbogen sich auf den Tisch stuetzt.
    beine = nur beim Sitzen: ((kx, kz), (fx, fz)) = Knie und Knoechel relativ zur Huefte (m bei 1,75; x nach vorn, z nach oben), z. B.
            ausgestreckt auf dem Polster ((0.40, -0.02), (0.80, -0.02)) oder angezogen am Boden ((0.26, 0.28), (0.50, -0.02)); ein
            drittes Feld dreht den Schuh (0 = Spitze vorn, -1.2 = Spitze oben, pi = Spitze hinten): Fersensitz mit seat=0.16*h/1.75
            und beine=((0.40, -0.19), (0.02, -0.19), math.pi).
    Koerperlogik (Rueckmeldung 7, "Beine im Sofa"): KINDER, deren Beine von der Sitzhoehe aus den Boden nicht erreichen, bekommen ohne
    beine= von selbst eine Haltung, die kein Polster durchdringt – Kleine (< 1,22 m) strecken die Beine waagrecht auf der Sitzflaeche
    aus, Groessere lassen die Unterschenkel schraeg nach vorn haengen. Frueher lief der Unterschenkel senkrecht durch das Sofa.
    Rueckmeldung 4 (Kaiphas): skin_head = eigene Hautfarbe nur fuer den Kopf (Zorn: roter Kopf, Haende bleiben); gratsche = beim Sitzen
    Knie und Fuesse um so viel (m bei 1,75) nach aussen (rittlings auf einem Tier); sandalen = Farbe von Sohle und Riemen (der Fuss
    ist dann hautfarben); style "nacken" = Haar bis in den Nacken. Die Rueckgabe traegt ausserdem .Hd (Kopfmatrix: alles, was am Kopf
    sitzt – Bart, Tuch, Helm – mit add(g, teil, g.Hd @ ...) ansetzen, dann dreht es mit turn/nod), .T (Rumpfmatrix), .hip_z,
    .knees und .feet (je links/rechts wie .hands; Knoechelmitte), .s (Massstab h/1,75)."""
    if hair is not None and len(hair) >= 3 and abs(hair[0] - 1.25 * hair[1]) < 0.008:                                   # Runde 15: Shader-Schwelle „Leder“ (r >= 1,25 g) –
        hair = (hair[0] - 0.012,) + tuple(hair[1:])                                                                   # Standardhaar (0,25/0,20) lag genau darauf: Glanz an/aus von Bild zu Bild = Haarflimmern

    s = h / 1.75; dark = tuple(c * 0.72 for c in coat); long_hair = skirt if long_hair is None else long_hair
    if style is None: style = "lang" if long_hair else ("flaum" if h < 0.95 else "topf" if h < 1.45 else "kurz")
    hip_z = (seat + 0.09 * s) if sit else (0.50 * s if kneel else 0.88 * s)
    gt = None; gang2 = None
    if pose is None and walk is not None and MOCAP and not sit and not kneel and isinstance(tempo, str) and tempo in MOCAP_GANG:
        import mocap; pose = mocap.pose(MOCAP_GANG[tempo], walk, s)
    if pose is not None: walk = None; hip_z = float(pose["wur"][2])
    if walk is not None and not sit and not kneel:
        gt = GAITS[tempo] if isinstance(tempo, str) else tuple(tempo); Ls, duty, lift, glean, amp, elbow = gt[:6]; off = (gt[6] if len(gt) > 6 else 0.04) * s; Ls *= s; lift *= s
        ph = 2 * math.pi * walk; sweep = duty * 2 * Ls; half = sweep / 2
        def foot(u):
            if u < duty: return half + off - sweep * u / duty, 0.0
            v = (u - duty) / (1 - duty); return -half + off + sweep * ease(v), lift * math.sin(math.pi * v) * (1.25 - 0.5 * v)
        F = [foot((walk + k * 0.5) % 1.0) for k in (0, 1)]
        hip_z = 0.895 * s + (0.022 + 0.05 * (duty < 0.5)) * s * math.cos(2 * (ph - math.pi * duty)) - 0.012 * s * (duty < 0.5); lean = lean + glean
        if GANG2 and duty >= 0.5:
            # Gang 2 (Rueckmeldung Video 14: "Bewegungen, wenn Menschen laufen"): der Fuss ROLLT ab – Aufsetzen mit der Ferse (Spitze oben), Sohle flach und fest am Boden,
            # Abdruecken ueber den Ballen (Ferse hebt sich); die Hueften drehen mit, das Becken senkt sich gerade so weit, dass beide Beine den Boden erreichen (frueher wurde
            # der Fuss in der Luft herangezogen = Gleiten), die Schultern drehen gegen das Becken, der Rumpf pendelt ueber das Standbein, die Arme schwingen gegenlaeufig.
            FE, BA, AH, LB = 0.06 * s, 0.11 * s, 0.07 * s, 0.835 * s; xh0 = (sweep - 0.123 * s) / 2; G2 = []
            def fuss2(u):
                if u < duty:
                    w = u / duty; xh = xh0 - sweep * w
                    if w < 0.15: th = -0.32 * (1 - ease(w / 0.15)); return xh + FE * math.cos(th) + AH * math.sin(th), -FE * math.sin(th) + AH * math.cos(th), th
                    if w < 0.60: return xh + FE, AH, 0.0
                    th = 0.80 * ease((w - 0.60) / 0.40); xb = xh + FE + BA; return xb - BA * math.cos(th) + AH * math.sin(th), BA * math.sin(th) + AH * math.cos(th), th
                v = (u - duty) / (1 - duty); a0 = fuss2(duty - 1e-9); a1 = fuss2(0.0); e_ = ease(v); th = 0.80 * (1 - ease(min(1.0, v * 1.7))) - 0.32 * ease(max(0.0, (v - 0.45) / 0.55))
                return a0[0] + (a1[0] - a0[0]) * e_, a0[1] + (a1[1] - a0[1]) * e_ + lift * 0.9 * math.sin(math.pi * v) ** 1.5, th
            hs = []
            for k in (0, 1):
                u = (walk + k * 0.5) % 1.0; xa, za, th = fuss2(u); xo = 0.035 * s * math.cos(2 * math.pi * u); G2.append((xa, za, th, xo)); hs.append(math.sqrt(max(LB * LB - (xa - xo) ** 2, 0.04 * s * s)) + za)
            tau = 0.012 * s; hip_z = min(0.888 * s, -tau * math.log(sum(math.exp(-h_ / tau) for h_ in hs))) - 0.004 * s
            F = [(G2[k][0], G2[k][1] - AH) for k in (0, 1)]; gang2 = (G2, 0.10 * math.cos(ph) * min(1.0, amp / 0.45), 0.016 * s * math.sin(ph - 0.2))
            if arms is _ARMS0: arms = tuple((-amp * G2[k][0] / (0.42 * s) + 0.06, elbow + 0.35 * max(0.0, -G2[k][0] / (0.42 * s))) for k in (0, 1))
        elif arms is _ARMS0: arms = tuple((-amp * (F[k][0] - off) / half + 0.08, elbow) for k in (0, 1))
    lg = Geo(); r_hip, r_knee, r_ank = 0.086 * s, 0.076 * s, 0.062 * s; knees = [None, None]; feet = [None, None]; sx = Geo()
    for k, side in enumerate((1, -1)) if (gt or pose is not None) else enumerate((-1, 1)):
        hy = side * 0.100 * s; hipp = np.array([gang2[0][k][3] if gang2 else 0.0, hy, hip_z])
        if pose is not None:
            hipp = pose["huefte"][k]; knee, foot_ = _ik(hipp, pose["fuss"][k], 0.42 * s, 0.42 * s, pose["pol"][k])
        elif gt:
            foot_ = np.array([F[k][0], hy, F[k][1] + 0.07 * s]); knee, foot_ = _ik(hipp, foot_, 0.42 * s, 0.42 * s, (1.0, 0, 0.25))
        elif sit:
            knee = hipp + np.array([legs_fwd * s, 0, -0.02 * s]); foot_ = np.array([knee[0] + 0.03 * s, hy, 0.07 * s]); zehen = 0.0
            if beine is not None:
                (kx, kz), (fx, fz) = beine[:2]; knee = hipp + np.array([kx * s, 0, kz * s]); foot_ = hipp + np.array([fx * s, 0, fz * s])
                zehen = beine[2] if len(beine) > 2 else -1.2 if abs(foot_[0] - knee[0]) > abs(foot_[2] - knee[2]) else 0.0
                if gratsche: knee[1] += side * gratsche * s; foot_[1] += side * gratsche * 1.08 * s
            elif s < 0.85 and knee[2] - 0.07 * s > 1.25 * 0.42 * s:                        # Kinderbeine reichen nicht bis zum Boden
                if s < 0.70: foot_ = knee + np.array([0.40 * s, 0, 0.0]); zehen = -1.2      # ausgestreckt auf der Sitzflaeche
                else: foot_ = knee + np.array([0.33 * s, 0, -0.26 * s]); zehen = -0.45      # Unterschenkel haengen schraeg nach vorn
        elif kneel:
            knee = np.array([0.30 * s, hy, 0.06 * s]) if side > 0 else np.array([0.16 * s, hy, 0.46 * s]); foot_ = np.array([-0.12 * s, hy, 0.06 * s]) if side > 0 else np.array([0.20 * s, hy, 0.07 * s])
        else:
            a = side * step * 0.38; knee = hipp + np.array([math.sin(a) * 0.42 * s, 0, -math.cos(a) * 0.42 * s]); foot_ = knee + np.array([math.sin(a * 0.5 - (0.25 * abs(step) if side * step < 0 else 0)) * 0.42 * s, 0, 0]); foot_[2] = 0.07 * s + (0.06 * s * abs(step) if side * step < 0 else 0)
        capsule(lg, hipp, knee, r_hip, r_knee, legs, 16); capsule(lg, knee, foot_, r_knee, r_ank, legs, 16)
        sd = foot_ - knee; pitch = zehen if sit and not gt else 0.0
        if gt and F[k][1] > 0: pitch = min(0.5, 2.5 * F[k][1] / max(s, 1e-6))
        if gang2: pitch = gang2[0][k][2]
        if pose is not None: pitch = float(np.clip(pose["pitch"][k], -0.6, 1.3))
        Mf = tr(foot_[0], foot_[1], foot_[2] - 0.012 * s) @ ry(pitch) @ tr(0.05 * s, 0, 0)
        add(lg, Geo().sphere((0, 0, 0), 1.0, shoes if sandalen is None else skin, 0.0, 16, 10), Mf @ sc(0.135 * s, 0.070 * s, 0.058 * s))
        if sandalen is not None:                                                     # Sohle (steht ringsum ueber) und zwei Riemen
            add(sx, Geo().sphere((0, 0, 0), 1.0, sandalen, 0.0, 16, 6), Mf @ tr(0, 0, -0.046 * s) @ sc(0.146 * s, 0.080 * s, 0.020 * s))
            for xo, rr in ((0.045, 0.071), (-0.030, 0.066)):
                add(sx, Geo().revolve([(rr * s, -0.011 * s), (rr * s + 0.004 * s, 0.0), (rr * s, 0.011 * s)], 12, sandalen), Mf @ tr(xo * s, 0, -0.004 * s) @ ry(math.pi / 2) @ sc(0.80, 1, 1))
        knees[0 if side > 0 else 1] = knee.copy(); feet[0 if side > 0 else 1] = np.array(foot_, float)
    g = Geo(); d = lg.data().reshape(-1, 3, 10)                                      # die ersten 8 Teilnetze sind die Beine (c04 verlaesst sich darauf)
    for part in np.array_split(d, 8): add(g, part.reshape(-1, 10))
    if sandalen is not None: add(g, sx)
    T = (pose["T"] @ ry(lean)) if pose is not None else (tr(0, gang2[2], hip_z) @ rz(gang2[1]) @ ry(lean)) if gang2 else tr(0, 0, hip_z) @ ry(lean)                                                    # Rumpf (im Hueftgelenk geneigt)
    body = Geo(); seg = 28
    if skirt and not sit: body.revolve(_chaikin([(0.255 * s, -0.40 * s), (0.25 * s, -0.37 * s), (0.235 * s, -0.26 * s), (0.20 * s, 0.06 * s)], 1), seg, dark)
    if skirt and sit: rbox(g, (-0.06 * s, -0.205 * s, hip_z - 0.105 * s), ((legs_fwd - 0.01) * s, 0.205 * s, hip_z + 0.075 * s), dark, 0.05 * s)
    if KOERPER2 and not skirt:                                                                                              # Runde 5: Huefte, schmalere Taille, breiter Brustkorb, eckigere Schultern (vorher eine Tonne)
        prof = _chaikin([(1e-4, -0.084 * s), (0.10 * s, -0.083 * s), (0.176 * s, -0.070 * s), (0.198 * s, -0.02 * s), (0.186 * s, 0.07 * s), (0.176 * s, 0.15 * s), (0.196 * s, 0.30 * s), (0.228 * s, 0.43 * s), (0.236 * s, 0.50 * s), (0.226 * s, 0.548 * s), (0.16 * s, 0.590 * s), (0.075 * s, 0.615 * s)], 2)
    else: prof = _chaikin([(1e-4, -0.084 * s), (0.10 * s, -0.083 * s), (0.170 * s, -0.070 * s), (0.192 * s, -0.02 * s), (0.187 * s, 0.10 * s), (0.20 * s, 0.28 * s), (0.225 * s, 0.44 * s), (0.222 * s, 0.52 * s), (0.17 * s, 0.582 * s), (0.075 * s, 0.615 * s)], 2)
    cols = np.array([legs if (a[1] + b[1]) / 2 < -0.050 * s else coat for a, b in zip(prof[:-1], prof[1:])], np.float32)
    body.revolve(prof, seg, np.repeat(cols[:, None], seg, 1))
    body.revolve(_chaikin([(0.184 * s, -0.062 * s), (0.203 * s, -0.052 * s), (0.206 * s, -0.022 * s), (0.196 * s, -0.002 * s), (0.180 * s, 0.002 * s)], 2), seg, tuple(c * 0.86 for c in coat))   # Buendchen
    add(g, body, T @ sc(0.66, 1, 1))
    neck = Geo()
    if collar: neck.revolve(_chaikin([(0.050 * s, 0.572 * s), (0.071 * s, 0.580 * s), (0.077 * s, 0.602 * s), (0.076 * s, 0.656 * s), (0.071 * s, 0.666 * s), (0.056 * s, 0.666 * s)] if KOPF2 else [(0.050 * s, 0.575 * s), (0.086 * s, 0.590 * s), (0.094 * s, 0.622 * s), (0.086 * s, 0.652 * s), (0.050 * s, 0.660 * s)], 2), 20, tuple(min(1.0, c * 1.06) for c in coat))
    hr = 0.070 * s + 0.052 if s < 1 else 0.108 * s + 0.014                             # Kinder: groesserer Kopf im Verhaeltnis
    zc = (0.676 if KOPF2 else 0.648) * s + hr * 1.12; neck.revolve([(0.062 * s, 0.58 * s), (0.058 * s, zc - hr * 0.6)] if KOPF2 else [(0.050 * s, 0.58 * s), (0.048 * s, zc - hr * 0.6)], 16, tuple(c * 0.93 for c in skin))
    add(g, neck, T @ sc(0.84, 1, 1))
    hands = []; l1, l2 = 0.30 * s, 0.27 * s
    for k, side in enumerate((1, -1)):
        sh_ = np.array([0.0, side * 0.245 * s, 0.50 * s]); out = side * spread; arm = Geo(); tgt = reach[k] if reach is not None else None
        if halt is not None and halt[k] is not None: tgt = (T @ np.append(np.asarray(halt[k], float), 1.0))[:3]            # halt = Griffpunkt im RUMPF (geht mit dem Gang mit), z. B. Gewehrkolben
        if tgt is not None:
            S = (T @ np.append(sh_, 1.0))[:3]; el, hc = _ik(S, np.asarray(tgt, float), l1, l2 + 0.03 * s, pole[k] if pole is not None and pole[k] is not None else (-0.35, side * 0.75, -1.0)); d2 = hc - el; d2 /= np.linalg.norm(d2); ha = hc - d2 * 0.03 * s; sh_w = S; Ta = None
        elif pose is not None and arms is _ARMS0:
            S = (T @ np.append(sh_, 1.0))[:3]; d2 = pose["un"][k]; el = S + pose["ob"][k] * l1; ha = el + d2 * l2; sh_w = S; Ta = None
        else:
            sp, eb = arms[k]
            d1 = np.array([math.sin(sp), out * 0.6, -math.cos(sp)]); d1 /= np.linalg.norm(d1); d2 = np.array([math.sin(sp + eb), out * 0.2, -math.cos(sp + eb)]); d2 /= np.linalg.norm(d2)
            el = sh_ + d1 * l1; ha = el + d2 * l2; sh_w = sh_; Ta = T
        if KOERPER2:                                                                                                          # Schulterkappe, kraeftigerer Oberarm, Unterarm verjuengt sich zum Handgelenk
            arm.sphere(tuple(sh_w), (0.078 if R17_SCHULTER else 0.074) * s, coat, 0.0, *SCHULTER_SEG); capsule(arm, sh_w, el, (0.064 if R17_SCHULTER else 0.071) * s, 0.059 * s, coat, 32); capsule(arm, el, ha - d2 * 0.02 * s, 0.060 * s, 0.047 * s, coat, 16)   # Runde 17 (Schulter flimmert, r Code ~1384): Kugel 0,074 gegen Oberarm 0,071 schnitten fast tangential (Naht ~3 mm) -> Kugel 0,078, Oberarm am Schulterende 0,064: schneiden steil; SCHULTER_R16=1 = wie vorher
        else: capsule(arm, sh_w, el, 0.068 * s, 0.058 * s, coat, 16); capsule(arm, el, ha - d2 * 0.02 * s, 0.058 * s, 0.050 * s, coat, 16)
        capsule(arm, ha - d2 * 0.055 * s, ha - d2 * 0.015 * s, 0.057 * s, 0.057 * s, tuple(c * 0.86 for c in coat), 16)                    # Buendchen am Handgelenk
        if HAND: _hand(arm, ha, d2, (np.array([0.0, -side, 0.0]) if Ta is not None else T[:3, :3] @ np.array([0.0, -side, 0.0])), s, skin, 1.15 if tgt is not None else 0.45)
        else: arm.sphere(tuple(ha + d2 * 0.03 * s), 0.052 * s, skin, 0.0, 16, 10)
        add(g, arm, Ta)
        hp = ha + d2 * 0.05 * s; hands.append(hp if Ta is None else (Ta @ np.append(hp, 1.0))[:3])
    Hd = T @ tr(0, 0, zc) @ (pose["kopf"] if pose is not None else np.eye(4)) @ rz(turn - (gang2[1] if gang2 else 0.0)) @ ry(nod)
    if KOPF2:                                                                                              # Runde 6 (Rueckmeldung "Gesichter"): Kopf mit Kiefer und Kinn statt Ei – oben rund, ab Wangenhoehe schmaler, Kinn als Abschluss
        import kopf; add(g, kopf.kopf(hr, skin if skin_head is None else skin_head, kopf_art), Hd); g.kopf_art = kopf_art
        if kopf.OHNE and kopf_art is None:                                      # Ohren fuer alle, die kein eigenes Gesicht gesetzt bekommen (Zivilisten); Soldaten bekommen sie aus lechfeld.gesicht
            oh = Geo()
            for sd in (1, -1): p_ = kopf.pt(hr, sd * 90, -0.06, 1.0, 0.0); o_ = Geo(); o_.sphere((0, 0, 0), 1.0, tuple(np.asarray(skin if skin_head is None else skin_head, float) * 0.97), 0.0, 8, 6); add(oh, o_, tr(p_[0] - hr * 0.03, p_[1] + sd * hr * 0.022, p_[2]) @ rz(sd * 0.30) @ sc(hr * 0.120, hr * 0.050, hr * 0.180))
            add(g, oh, Hd)
    else: add(g, Geo().sphere((0, 0, 0), 1.0, skin if skin_head is None else skin_head, 0.0, 32, 20), Hd @ sc(hr * 0.96, hr * 0.92, hr * 1.12))
    if KOPF2 and style in (None, "kurz"): import kopf; add(g, kopf.haar(hr, hair), Hd)
    else: add(g, _hair(Hd, hr, s, hair, style))
    g.hands = hands; g.head = (Hd @ np.array([0, 0, 0, 1.0]))[:3]; g.hr = hr
    g.Hd = Hd; g.T = T; g.hip_z = hip_z; g.knees = knees; g.feet = feet; g.s = s
    return g

# Besetzung (allgemeine Figuren; Groessen und Farben wie in modelle.PEOPLE): Schluessel -> Argumente fuer figur()
CAST = dict(peter=dict(h=1.80, coat=(0.30, 0.36, 0.50), legs=(0.16, 0.17, 0.22), hair=(0.22, 0.17, 0.12), style="kurz"),
            doris=dict(h=1.66, coat=(0.62, 0.34, 0.30), legs=(0.20, 0.18, 0.20), hair=(0.34, 0.22, 0.12), skirt=1, style="bob"),
            guenter=dict(h=1.76, coat=(0.34, 0.44, 0.34), legs=(0.20, 0.20, 0.22), hair=(0.16, 0.13, 0.10), style="scheitel"),
            petra=dict(h=1.64, coat=(0.66, 0.56, 0.30), legs=(0.20, 0.18, 0.20), hair=(0.20, 0.14, 0.10), skirt=1, style="lang"),
            frank=dict(h=1.62, coat=(0.62, 0.46, 0.20), legs=(0.18, 0.20, 0.30), hair=(0.30, 0.22, 0.13), style="scheitel"),
            andreas=dict(h=1.36, coat=(0.30, 0.44, 0.64), legs=(0.18, 0.18, 0.24), hair=(0.34, 0.25, 0.14), style="topf"),
            sohn=dict(h=1.08, coat=(0.74, 0.34, 0.30), legs=(0.18, 0.20, 0.30), hair=(0.40, 0.30, 0.16), style="topf"),
            baby=dict(h=0.80, coat=(0.80, 0.78, 0.66), legs=(0.70, 0.68, 0.58), hair=(0.45, 0.35, 0.20), style="flaum", shoes=(0.70, 0.68, 0.58)))

def cast(key, **kw):
    a = dict(CAST[key]); a.update(kw); return figur(**a)

def zyklus(key=None, tempo="walk", h=None):
    """Weg in Metern, den eine Figur in einem Gehzyklus (zwei Schritte) zuruecklegt – damit die Fuesse nicht rutschen."""
    hh = h if h is not None else (CAST[key]["h"] if key in CAST else 1.75); gt = GAITS[tempo] if isinstance(tempo, str) else tempo
    if MOCAP and isinstance(tempo, str) and tempo in MOCAP_GANG: import mocap; return mocap.weg(MOCAP_GANG[tempo], hh / 1.75)         # natuerliche Schrittlaenge der Aufnahme
    return 2 * gt[0] * hh / 1.75

def gang(key, weg, tempo="walk", **kw):
    """Gehende Figur: key = Name aus CAST (oder None fuer figur(**kw)), weg = bisher zurueckgelegter Weg in Metern (daraus die
    Phase; Fuesse rutschen nicht). Beispiel je Bild: f = I.gang("peter", v * t); I.put(g, f, x0 + v * t, y0, 0, 0.0).
    Fuer lange Wege besser gangphasen() einmal vorab und je Bild nur das passende Netz zeichnen."""
    a = dict(CAST[key]) if key is not None else {}; a.update(kw); return figur(walk=weg / zyklus(key, tempo, a.get("h")), tempo=tempo, **a)

def gangphasen(key, n=16, tempo="walk", **kw):
    """(Zykluslaenge in m, [n Netze (Geo) ueber einen Zyklus]). Im Bild: ms[int(weg / zyk * n) % n] an den Ort setzen."""
    a = dict(CAST[key]) if key is not None else {}; a.update(kw); zy = zyklus(key, tempo, a.get("h"))
    return zy, [figur(walk=i / n, tempo=tempo, **a) for i in range(n)]

# ------------------------------------------------------------------------------------------------ Zimmer
def room(w=5.2, d=4.2, h=2.55, wall=(0.62, 0.56, 0.42), floor=(0.36, 0.25, 0.16), open_=("s", "e"), pattern=(0.52, 0.44, 0.28), window=None, door=None, base=0.35):
    """Zimmer von (0,0) bis (w,d), Boden auf z=0. open_: weggelassene Waende ('s' = y=0, 'n' = y=d, 'w' = x=0, 'e' = x=w) fuer den Einblick.
    pattern = Tapetenmuster (Rauten, in die Wandflaeche eingelassen – keine aufgelegten Flaechen) oder None.
    window = (wand, mitte, breite) mit Vorhang und Nachtblau; door = (wand, mitte). Waende 10 cm dick, Dielen ohne Fugen."""
    g = Geo(); t = 0.10; rng = np.random.default_rng(int(w * 100 + d * 10)); bc = (0.16, 0.15, 0.15)
    x0, x1, y0, y1 = -t, w + t, -t, d + t
    g.quads([[(x0, y0, -base), (x1, y0, -base), (x1, y0, 0), (x0, y0, 0)], [(x1, y0, -base), (x1, y1, -base), (x1, y1, 0), (x1, y0, 0)], [(x1, y1, -base), (x0, y1, -base), (x0, y1, 0), (x1, y1, 0)], [(x0, y1, -base), (x0, y0, -base), (x0, y0, 0), (x0, y1, 0)]], bc)
    bw = 0.14; nb = int(math.ceil((x1 - x0) / bw)); Q, C = [], []                        # Dielen: eine Ebene, je Brett 2-3 Stuecke, nur Tonwerte
    for i in range(nb):
        a = x0 + i * bw; b = min(a + bw, x1); cuts = [y0] + sorted(rng.uniform(y0 + 0.5, y1 - 0.5, 2 if (y1 - y0) > 3 else 1).tolist()) + [y1]
        for c0, c1 in zip(cuts[:-1], cuts[1:]):
            if c1 - c0 < 0.05: continue
            Q.append([(a, c0, 0), (b, c0, 0), (b, c1, 0), (a, c1, 0)]); C.append(np.array(floor) * (0.90 + 0.20 * rng.uniform()) * np.array([1.0, 1.0 - 0.04 * rng.uniform(), 1.0]))
    g.quads(Q, np.array(C, np.float32))
    def wallq(side):
        if side == "n": P0, U, n_ = np.array([0, d, 0.0]), np.array([1.0, 0, 0]), np.array([0, -1.0, 0]); L = w
        elif side == "s": P0, U, n_ = np.array([w, 0, 0.0]), np.array([-1.0, 0, 0]), np.array([0, 1.0, 0]); L = w
        elif side == "w": P0, U, n_ = np.array([0, 0, 0.0]), np.array([0, 1.0, 0]), np.array([1.0, 0, 0]); L = d
        else: P0, U, n_ = np.array([w, d, 0.0]), np.array([0, -1.0, 0]), np.array([-1.0, 0, 0]); L = d
        return P0, U, n_, L
    Z = np.array([0, 0, 1.0]); wd = tuple(c * 0.62 for c in wall)
    for side in "nswe":
        if side in open_: continue
        P0, U, n_, L = wallq(side)
        def pt(u, z, off=0.0): return P0 + U * u + n_ * off + Z * z
        def rect(u0, u1, z0, z1, col, off=0.0, emi=0.0):
            g.quads([[pt(u0, z0, off), pt(u1, z0, off), pt(u1, z1, off), pt(u0, z1, off)]], col, emi)
        def slab(u0, u1, z0, z1, off, col, emi=0.0, th=None):                             # Platte vor der Wand: Vorderseite + Raender
            b = 0.0 if th is None else off - th
            rect(u0, u1, z0, z1, col, off, emi); dk = tuple(c * 0.8 for c in col)
            Qs = [[pt(u0, z1, b), pt(u1, z1, b), pt(u1, z1, off), pt(u0, z1, off)], [pt(u0, z0, b), pt(u0, z1, b), pt(u0, z1, off), pt(u0, z0, off)], [pt(u1, z0, b), pt(u1, z1, b), pt(u1, z1, off), pt(u1, z0, off)]]
            if z0 > 1e-4: Qs.append([pt(u0, z0, b), pt(u1, z0, b), pt(u1, z0, off), pt(u0, z0, off)])      # Unterseite nur, wenn sie NICHT in der Bodenebene liegt (flimmerte)
            g.quads(Qs, dk, emi)
        # Wandkoerper: Aussenseite, Oberkante, Stirnseiten (die Innenseite ist die Tapete). Die Ecken ueberlappen nicht:
        nbs = {"n": ("w", "e"), "s": ("e", "w"), "w": ("s", "n"), "e": ("n", "s")}[side]; ua = 0.0 if nbs[0] in open_ else -t; ub = L if nbs[1] in open_ else L + t
        g.quads([[pt(ua, 0.0, -t), pt(ub, 0.0, -t), pt(ub, h, -t), pt(ua, h, -t)]], wd)
        ta, tb = (ua, ub) if side in "ns" else (0.0, L)
        g.quads([[pt(ta, h, 0), pt(tb, h, 0), pt(tb, h, -t), pt(ta, h, -t)]], tuple(c * 0.8 for c in wall))
        for u, nb_ in ((0.0, nbs[0]), (L, nbs[1])):
            if nb_ in open_: g.quads([[pt(u, 0, 0), pt(u, h, 0), pt(u, h, -t), pt(u, 0, -t)]], tuple(c * 0.8 for c in wall))
        # Tapete: Raster ohne T-Stoesse; Rauten liegen IN der Wandebene (Zelle = Raute + 8 Dreiecke drumherum)
        if pattern is None: rect(0, L, 0, h, wall)
        else:
            cu, cz, zb = 0.18, 0.30, 0.20; nu = max(1, int(L / cu)); nz = max(1, int((h - zb - 0.05) / cz)); us = [0.0] + [(L - nu * cu) / 2 + i * cu for i in range(nu + 1)] + [L]; zs = [0.0] + [zb + j * cz for j in range(nz + 1)] + [h]
            us[1] = max(us[1], 1e-4); T_, TC = [], []
            for i in range(len(us) - 1):
                for j in range(len(zs) - 1):
                    a0, a1, b0, b1 = us[i], us[i + 1], zs[j], zs[j + 1]
                    if a1 - a0 < 1e-6 or b1 - b0 < 1e-6: continue
                    c = [pt(a0, b0), pt(a1, b0), pt(a1, b1), pt(a0, b1)]
                    if 1 <= i <= nu and 1 <= j <= nz and (i + j) % 2 == 0:
                        mu, mz = (a0 + a1) / 2, (b0 + b1) / 2; B, R_, T2, L_ = pt(mu, mz - 0.075), pt(mu + 0.052, mz), pt(mu, mz + 0.075), pt(mu - 0.052, mz)
                        T_ += [[B, R_, T2], [B, T2, L_]]; TC += [pattern, pattern]
                        T_ += [[c[0], c[1], B], [c[1], R_, B], [c[1], c[2], R_], [c[2], T2, R_], [c[2], c[3], T2], [c[3], L_, T2], [c[3], c[0], L_], [c[0], B, L_]]; TC += [wall] * 8
                    else: T_ += [[c[0], c[1], c[2]], [c[0], c[2], c[3]]]; TC += [wall, wall]
            g.tris(T_, np.array(TC, np.float32))
        if door and door[0] == side: slab(0, door[1] - 0.53, 0, 0.09, 0.018, WOOD_D); slab(door[1] + 0.53, L, 0, 0.09, 0.018, WOOD_D)   # Fussleiste endet am Tuerrahmen
        else: slab(0, L, 0, 0.09, 0.018, WOOD_D)                                         # Fussleiste
        if window and window[0] == side:
            c, ww = window[1], window[2]; fr = (0.82, 0.80, 0.74)
            slab(c - ww / 2 - 0.07, c + ww / 2 + 0.07, 0.83, 2.13, 0.03, fr); slab(c - ww / 2, c + ww / 2, 0.90, 2.06, 0.042, (0.05, 0.08, 0.16), 0.15, th=0.012)
            slab(c - 0.03, c + 0.03, 0.90, 2.06, 0.056, fr, th=0.014); slab(c - ww / 2, c - 0.03, 1.49, 1.55, 0.056, fr, th=0.014); slab(c + 0.03, c + ww / 2, 1.49, 1.55, 0.056, fr, th=0.014)
            slab(c - ww / 2 + 0.01, c + ww / 2 - 0.01, 0.79, 0.83, 0.075, fr)                                          # Fensterbank
            for k in (-1, 1):                                                                                          # Vorhang in weichen Falten
                uc = c + k * (ww / 2 + 0.17); n = 25; uu = np.linspace(uc - 0.17, uc + 0.17, n); of = 0.085 + 0.028 * np.sin(np.linspace(0, 5 * 2 * math.pi, n))
                P = np.array([[pt(u, 0.66, o) for u, o in zip(uu, of)], [pt(u, 2.23, o) for u, o in zip(uu, of * 0.9 + 0.008)]])
                gitter(g, P, (0.74, 0.56, 0.22), wrap=False, out=pt(uc, 1.4, -1.0))
            limb(g, pt(c - ww / 2 - 0.42, 2.25, 0.09), pt(c + ww / 2 + 0.42, 2.25, 0.09), 0.018, 0.018, WOOD_D, 8)
        if door and door[0] == side:
            c = door[1]; slab(c - 0.52, c + 0.52, 0, 2.07, 0.03, WOOD_D); slab(c - 0.44, c + 0.44, 0.012, 2.0, 0.062, (0.72, 0.68, 0.58), th=0.024)   # Blatt 2,4 cm dick, 8 mm vor dem Rahmen, 12 mm ueber dem Boden
            g.sphere(tuple(pt(c + 0.33, 1.02, 0.075)), 0.03, (0.25, 0.25, 0.27), 0.0, 10, 6)
    return g

# ------------------------------------------------------------------------------------------------ Antiker Raum (Kaiphas, Rueckmeldung 4)
STEIN = (0.74, 0.69, 0.60); PUTZ = (0.82, 0.77, 0.66); TON = (0.66, 0.40, 0.26); BRONZE = (0.62, 0.46, 0.22)

def _kasten(g, c0, c1, col, emi=0.0):
    """Schlichter Quader (6 Flaechen, harte Kanten) – fuer Mauerstuecke, die aneinanderstossen."""
    (x0, y0, z0), (x1, y1, z1) = np.minimum(c0, c1), np.maximum(c0, c1)
    g.quads([[(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)],
             [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], [(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)]], col, emi)
    return g

def tuer_antik(b=0.95, h=2.05, col=WOOD, dicke=0.055):
    """Tuerblatt aus senkrechten Bohlen mit zwei Querriegeln und Ring; Angel an der Kante x = 0 (y = 0 Mitte der Blattdicke), das Blatt reicht
    nach +x. Einsetzen: put(g, tuer_antik(), angel_x, angel_y, 0.02, winkel) – 0.02 = Luft zum Boden. Fuer eine Tuer, die sich im Bild
    bewegt, als EIGENES Netz zeichnen (R.draw(m, M=place(...))) und nie in derselben Ebene wie Wand oder Rahmen enden lassen."""
    g = Geo(); n = max(3, int(round(b / 0.19))); bw = b / n; r = np.random.default_rng(int(b * 100 + h * 10))
    for i in range(n): rbox(g, (i * bw + 0.003, -dicke / 2, 0.0), ((i + 1) * bw - 0.003, dicke / 2, h), tuple(c * r.uniform(0.86, 1.06) for c in col), 0.008)
    for z in (0.28 * h, 0.74 * h): rbox(g, (0.04, dicke / 2 - 0.004, z - 0.06), (b - 0.04, dicke / 2 + 0.030, z + 0.06), tuple(c * 0.74 for c in col), 0.008)
    for z in (0.28 * h, 0.74 * h):
        for x in np.linspace(0.12, b - 0.12, n): g.sphere((x, dicke / 2 + 0.032, z), 0.014, (0.22, 0.20, 0.19), 0.0, 8, 5)                 # Naegel
    add(g, Geo().revolve([(0.040, -0.006), (0.048, 0.0), (0.040, 0.006)], 14, BRONZE), tr(b - 0.13, -dicke / 2 - 0.012, 0.50 * h) @ rx(math.pi / 2))   # Ring
    return g

def raum(w=6.0, d=5.0, h=3.2, wand=PUTZ, boden=STEIN, offen=("s", "e"), tuer=None, fenster=(), nischen=(), decke=None, dicke=0.38, platte=0.62, sockel=0.35, blatt=None):
    """Antiker Raum von (0,0) bis (w,d), Boden auf z = 0: Steinplatten, dicke verputzte Mauern mit ECHTEN Oeffnungen. offen = weggelassene
    Waende ('s' y=0, 'n' y=d, 'w' x=0, 'e' x=w). Lage auf der Wand immer als Abstand u von ihrer linken Ecke (von innen gesehen).
      tuer    = (wand, mitte, breite=1.0, hoehe=2.1, auf=0.0): Durchgang mit Holzsturz; Tuerblatt aus Bohlen in der Laibung (auf = Oeffnungs-
                winkel im Bogenmass, nach innen). blatt=False: ohne Blatt (dann tuer_antik() selbst als eigenes Netz bewegen).
      fenster = [(wand, mitte, breite, z0, z1), ...]: Fensternischen durch die ganze Mauer (schraege Bank), dahinter Himmel/Nacht.
      nischen = [(wand, mitte, breite, z0, z1), ...]: Wandnischen (20 cm tief) fuer Lampen und Kruege; Boden der Nische bei z0.
      decke   = None (offen fuer den Einblick), "balken" (Holzbalken quer, dazwischen offen) oder "holz" (Balken und Bretter darueber).
    Rueckgabe: Geo mit .nischen = [(x, y, z) Standpunkt je Nische], .tuer = (angel_x, angel_y, winkel_zu) fuer ein eigenes Blatt.
    Keine zwei Flaechen liegen in derselben Ebene (Mauerstuecke stossen nur aneinander; Blatt, Sturz und Bank stehen vor oder zurueck)."""
    g = Geo(); t = dicke; r = np.random.default_rng(int(w * 100 + d * 10 + 7)); g.nischen = []; g.tuer = None
    _kasten(g, (-t, -t, -sockel), (w + t, d + t, -0.02), (0.20, 0.18, 0.17))                                                   # Sockel unter dem Boden
    nx, ny = max(1, int(round((w + 2 * t) / platte))), max(1, int(round((d + 2 * t) / platte))); xs = np.linspace(-t, w + t, nx + 1); ys = np.linspace(-t, d + t, ny + 1); Q, C = [], []
    for i in range(nx):                                                                                                         # Steinplatten: eine Ebene, Tonwerte, im Verband
        for j in range(ny):
            Q.append([(xs[i], ys[j], 0), (xs[i + 1], ys[j], 0), (xs[i + 1], ys[j + 1], 0), (xs[i], ys[j + 1], 0)]); C.append(np.array(boden) * r.uniform(0.86, 1.04) * np.array([1.0, 1.0 - 0.03 * r.random(), 1.0 - 0.05 * r.random()]))
    g.quads(Q, np.array(C, np.float32)); dk = tuple(c * 0.80 for c in wand); lb = tuple(c * 0.88 for c in wand)
    def rahmen(side):                                                         # Ursprung an der linken Innenecke, U entlang der Wand, N nach innen
        if side == "n": return np.array([0, d, 0.0]), np.array([1.0, 0, 0]), np.array([0, -1.0, 0]), w
        if side == "s": return np.array([w, 0, 0.0]), np.array([-1.0, 0, 0]), np.array([0, 1.0, 0]), w
        if side == "w": return np.array([0, 0, 0.0]), np.array([0, 1.0, 0]), np.array([1.0, 0, 0]), d
        return np.array([w, d, 0.0]), np.array([0, -1.0, 0]), np.array([-1.0, 0, 0]), d
    for side in "nswe":
        if side in offen: continue
        P0, U, N, L = rahmen(side); Z = np.array([0, 0, 1.0])
        def pt(u, z, n_=0.0): return P0 + U * u + N * n_ + Z * z
        def box(u0, u1, z0, z1, n0=-t, n1=0.0, col=wand, runde=0.0):
            if u1 - u0 < 1e-4 or z1 - z0 < 1e-4: return
            (rbox(g, pt(u0, z0, n0), pt(u1, z1, n1), col, runde) if runde else _kasten(g, pt(u0, z0, n0), pt(u1, z1, n1), col))
        nb = {"n": ("w", "e"), "s": ("e", "w"), "w": ("s", "n"), "e": ("n", "s")}[side]; ua = 0.0 if (nb[0] in offen or side in "we") else -t; ub = L if (nb[1] in offen or side in "we") else L + t
        O = []                                                                # Oeffnungen: (u0, u1, z0, z1, art)
        if tuer is not None and tuer[0] == side:
            tb = tuer[2] if len(tuer) > 2 else 1.0; th_ = tuer[3] if len(tuer) > 3 else 2.1; O.append((tuer[1] - tb / 2, tuer[1] + tb / 2, 0.0, th_, "tuer"))
        O += [(f[1] - f[2] / 2, f[1] + f[2] / 2, f[3], f[4], "fenster") for f in fenster if f[0] == side] + [(f[1] - f[2] / 2, f[1] + f[2] / 2, f[3], f[4], "nische") for f in nischen if f[0] == side]
        O.sort(); u = ua
        for (u0, u1, z0, z1, art) in O:
            box(u, u0, 0.0, h); box(u0, u1, z1, h)                           # Mauer links davon, Sturzfeld darueber
            if z0 > 0: box(u0, u1, 0.0, z0)                                   # Bruestung
            if art == "nische":
                box(u0, u1, z0, z1, -t, -0.20, lb); g.nischen.append(tuple(pt((u0 + u1) / 2, z0, -0.10)))
            elif art == "fenster":
                box(u0 - 0.04, u1 + 0.04, z0 - 0.05, z0 + 0.012, -t - 0.03, 0.045, tuple(c * 0.92 for c in boden), 0.012)      # Fensterbank, steht innen und aussen ueber
            else:
                box(u0 - 0.14, u1 + 0.14, z1 - 0.004, z1 + 0.17, -t - 0.02, 0.035, WOOD_D, 0.012)                               # Holzsturz, steht vor
                box(u0, u1, -0.019, 0.022, -t - 0.02, 0.03, tuple(c * 0.80 for c in boden), 0.010)                              # Schwelle
                auf = tuer[4] if len(tuer) > 4 else 0.0; an = pt(u0 + 0.012, 0.03, -t * 0.55); ang = math.atan2(U[1], U[0]); g.tuer = (float(an[0]), float(an[1]), ang)
                if blatt is not False:
                    kreuz = U[0] * N[1] - U[1] * N[0]; put(g, tuer_antik(u1 - u0 - 0.024, z1 - 0.045), an[0], an[1], 0.03, ang + (auf if kreuz > 0 else -auf))
            u = u1
        box(u, ub, 0.0, h)
        box(ua, ub, h, h + 0.10, -t - 0.03, 0.03, dk)                         # Mauerkrone
    if decke:
        nbk = max(2, int(round(w / 0.95))); bx = np.linspace(0.35, w - 0.35, nbk)
        for i, x in enumerate(bx): rbox(g, (x - 0.085, -t * 0.6, h - 0.20), (x + 0.085, d + t * 0.6, h - 0.005), tuple(c * (0.92 + 0.12 * ((i * 7) % 3) / 2) for c in WOOD), 0.02)
        if decke == "holz": _kasten(g, (-t, -t, h + 0.10), (w + t, d + t, h + 0.16), tuple(c * 0.9 for c in WOOD_L))
    return g

def saeule(h=3.0, r=0.20, col=STEIN, kanneluren=True):
    """Saeule: Basis, Schaft (leicht verjuengt, auf Wunsch mit angedeuteten Kanneluren), schlichtes Kapitell mit Deckplatte. Fuss auf z = 0."""
    g = Geo(); dk = tuple(c * 0.90 for c in col)
    rbox(g, (-r * 1.45, -r * 1.45, 0), (r * 1.45, r * 1.45, r * 0.42), dk, 0.012); g.revolve(_chaikin([(r * 1.30, r * 0.42), (r * 1.36, r * 0.60), (r * 1.10, r * 0.80), (r * 1.04, r * 0.95)], 2), 24, col)
    n = 24; zz = np.linspace(r * 0.95, h - r * 1.25, 8); th = np.linspace(0, 2 * math.pi, n * 2, endpoint=False); P = np.zeros((len(zz), n * 2, 3))
    for i, z in enumerate(zz):
        rr = r * (1.0 - 0.14 * (i / (len(zz) - 1)) ** 1.6) * (1.0 - (0.035 * (np.arange(n * 2) % 2) if kanneluren else 0.0)); P[i, :, 0] = rr * np.cos(th); P[i, :, 1] = rr * np.sin(th); P[i, :, 2] = z
    gitter(g, P, col, wrap=True)
    g.revolve(_chaikin([(r * 0.88, h - r * 1.25), (r * 0.98, h - r * 1.05), (r * 1.34, h - r * 0.55), (r * 1.38, h - r * 0.40)], 2), 24, col); rbox(g, (-r * 1.50, -r * 1.50, h - r * 0.40), (r * 1.50, r * 1.50, h), dk, 0.012)
    return g

def kline(l=2.0, b=0.78, h=0.42, holz=WOOD_D, polster=(0.56, 0.16, 0.14), kissen=(0.80, 0.66, 0.36)):
    """Liege (Kline/lectus) zum Speisen: gedrechselte Beine, Rahmen, Polster (Oberkante z = h), am Kopfende (-x) eine geschwungene Lehne
    und ein Kissen fuer den linken Ellbogen. Mitte bei (0, 0); eine Figur mit gelagert=True an put(g, f, 0.10, 0, h) setzen (Becken
    etwas zum Fussende, Beine nach +x)."""
    g = Geo(); hp = 0.085
    for sx in (-1, 1):
        for sy in (-1, 1): add(g, Geo().revolve(_chaikin([(0.028, 0.0), (0.045, 0.03), (0.030, 0.07), (0.048, 0.13), (0.026, 0.20), (0.044, h - hp - 0.10), (0.040, h - hp - 0.07)], 2), 14, holz), tr(sx * (l / 2 - 0.09), sy * (b / 2 - 0.07), 0))
    rbox(g, (-l / 2, -b / 2, h - hp - 0.075), (l / 2, b / 2, h - hp - 0.005), holz, 0.015)
    rbox(g, (-l / 2 + 0.015, -b / 2 + 0.015, h - hp), (l / 2 - 0.015, b / 2 - 0.015, h), polster, 0.04)
    for y0, y1 in ((-b / 2 + 0.06, -b / 2 + 0.11), (b / 2 - 0.11, b / 2 - 0.06)): rbox(g, (-l / 2 + 0.03, y0, h - 0.004), (l / 2 - 0.03, y1, h + 0.004), kissen, 0.003)    # Zierborten
    n = 9; P = np.zeros((n, 2, 3)); P2 = np.zeros((n, 2, 3))                                                                        # geschwungene Kopflehne
    for i, u in enumerate(np.linspace(0, 1, n)):
        x = -l / 2 + 0.02 - 0.16 * math.sin(u * 1.9) ; z = h - hp - 0.02 + 0.40 * u
        for j, yy in enumerate((-b / 2 + 0.02, b / 2 - 0.02)): P[i, j] = (x, yy, z); P2[i, j] = (x - 0.035, yy, z + 0.01)
    gitter(g, P, holz, wrap=False, out=(l, 0, h)); gitter(g, P2, tuple(c * 0.85 for c in holz), wrap=False, out=(-l, 0, h))
    add(g, Geo().sphere((0, 0, 0), 1.0, kissen, 0.0, 18, 10), tr(-l / 2 + 0.30, b * 0.12, h + 0.075) @ sc(0.21, 0.27, 0.085))
    add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * 0.86 for c in kissen), 0.0, 18, 10), tr(-l / 2 + 0.22, -b * 0.20, h + 0.060) @ sc(0.17, 0.17, 0.07))
    return g

def tisch_niedrig(dm=0.90, h=0.36, col=WOOD, rund=True, bronze=False):
    """Niedriger Speisetisch (mensa): rund auf drei geschwungenen Beinen, oder rund=False: Rechteck dm x 0.6*dm auf vier Beinen. Platte bis z = h."""
    g = Geo(); c2 = BRONZE if bronze else tuple(c * 0.78 for c in col)
    if rund:
        g.revolve(_chaikin([(1e-3, h - 0.035), (dm / 2 - 0.03, h - 0.035), (dm / 2, h - 0.022), (dm / 2, h - 0.008), (dm / 2 - 0.012, h), (1e-3, h)], 1), 36, col)
        for k in range(3):
            a = k * 2 * math.pi / 3 + 0.4; P = [np.array([math.cos(a) * rr, math.sin(a) * rr, z]) for rr, z in ((dm * 0.30, h - 0.035), (dm * 0.40, h * 0.55), (dm * 0.30, h * 0.20), (dm * 0.40, 0.012))]
            for p0, p1, r0, r1 in zip(P[:-1], P[1:], (0.030, 0.026, 0.022), (0.026, 0.022, 0.030)): capsule(g, p0, p1, r0, r1, c2, 10)
    else:
        rbox(g, (-dm / 2, -dm * 0.30, h - 0.04), (dm / 2, dm * 0.30, h), col, 0.012)
        for sx in (-1, 1):
            for sy in (-1, 1): add(g, Geo().revolve(_chaikin([(0.024, 0.0), (0.040, 0.03), (0.026, 0.09), (0.038, h - 0.10), (0.034, h - 0.04)], 2), 12, c2), tr(sx * (dm / 2 - 0.07), sy * (dm * 0.30 - 0.06), 0))
    return g

def schale(r=0.16, inhalt=None, col=TON, seed=0):
    """Flache Schale (Boden auf z = 0) mit Inhalt: "trauben", "feigen", "oliven", "brot", "fisch", "fleisch", "granat" oder None (leer)."""
    g = Geo(); hh = r * 0.36; rg = np.random.default_rng(seed + 3)
    g.revolve(_chaikin([(r * 0.30, 0.0), (r * 0.42, 0.006), (r * 0.80, hh * 0.55), (r, hh), (r * 0.96, hh), (r * 0.74, hh * 0.52), (r * 0.36, 0.022), (1e-3, 0.020)], 2), 24, col)
    def haufen(n, rr, farben, hoch=1.0):
        for i in range(n):
            a, q = rg.uniform(0, 6.283), r * 0.60 * math.sqrt(rg.random()); z = hh * 0.50 + rr * 0.6 + hoch * rr * 1.5 * (1 - q / (r * 0.62)) * rg.uniform(0.3, 1.0)
            g.sphere((q * math.cos(a), q * math.sin(a), z), rr * rg.uniform(0.85, 1.1), farben[int(rg.integers(0, len(farben)))], 0.0, 8, 5)
    if inhalt == "trauben": haufen(46, r * 0.115, [(0.34, 0.12, 0.30), (0.42, 0.16, 0.36), (0.26, 0.10, 0.26)], 1.3)
    elif inhalt == "feigen": haufen(12, r * 0.20, [(0.36, 0.22, 0.34), (0.46, 0.34, 0.22)])
    elif inhalt == "oliven": haufen(40, r * 0.09, [(0.22, 0.26, 0.12), (0.14, 0.13, 0.12), (0.34, 0.36, 0.16)], 0.8)
    elif inhalt == "granat": haufen(5, r * 0.32, [(0.66, 0.14, 0.12), (0.74, 0.24, 0.14)], 0.6)
    elif inhalt == "brot":
        for i in range(3): add(g, Geo().sphere((0, 0, 0), 1.0, (0.78, 0.58, 0.32) if i else (0.70, 0.48, 0.24), 0.0, 14, 8), tr(rg.uniform(-0.2, 0.2) * r, rg.uniform(-0.2, 0.2) * r, hh * 0.6 + i * r * 0.14) @ sc(r * 0.62, r * 0.62, r * 0.13))
    elif inhalt == "fisch":
        for i, yy in enumerate((-0.28, 0.24)):
            M = tr(0.0, yy * r, hh * 0.62 + 0.012) @ rz(0.25 - 0.5 * i); add(g, Geo().sphere((0, 0, 0), 1.0, (0.60, 0.62, 0.64), 0.0, 14, 8), M @ sc(r * 0.62, r * 0.17, r * 0.10))
            add(g, Geo().revolve([(r * 0.02, 0.0), (r * 0.16, r * 0.22)], 3, (0.46, 0.48, 0.52)), M @ tr(-r * 0.58, 0, 0) @ ry(-math.pi / 2) @ sc(0.35, 1, 1))
    elif inhalt == "fleisch":
        add(g, Geo().sphere((0, 0, 0), 1.0, (0.50, 0.26, 0.16), 0.0, 16, 10), tr(0, 0, hh * 0.7 + r * 0.20) @ sc(r * 0.62, r * 0.44, r * 0.30)); limb(g, (r * 0.45, 0, hh + r * 0.18), (r * 0.95, 0, hh + r * 0.34), r * 0.07, r * 0.05, (0.90, 0.86, 0.76), 8)
    return g

def krug(h=0.34, col=TON, henkel=True):
    """Tonkrug mit Henkel (Wein, Wasser); Boden auf z = 0. Gross (h = 0.6-0.9) als Vorratskrug in der Ecke."""
    g = Geo(); r = h * 0.30
    g.revolve(_chaikin([(r * 0.50, 0.0), (r * 0.78, h * 0.10), (r, h * 0.38), (r * 0.86, h * 0.62), (r * 0.40, h * 0.80), (r * 0.36, h * 0.92), (r * 0.50, h), (r * 0.40, h), (r * 0.28, h * 0.90)], 2), 20, col)
    if henkel:
        P = [np.array([x, 0, z]) for x, z in ((r * 0.42, h * 0.90), (r * 1.05, h * 0.86), (r * 1.22, h * 0.66), (r * 0.92, h * 0.50))]
        for p0, p1 in zip(P[:-1], P[1:]): capsule(g, p0, p1, h * 0.032, h * 0.032, tuple(c * 0.92 for c in col), 8)
    return g

def becher(h=0.085, col=BRONZE):
    g = Geo(); r = h * 0.42; g.revolve(_chaikin([(r * 0.55, 0.0), (r * 0.62, h * 0.06), (r * 0.30, h * 0.14), (r * 0.72, h * 0.42), (r, h), (r * 0.90, h), (r * 0.60, h * 0.45), (1e-3, h * 0.40)], 1), 14, col); return g

def oellampe(col=TON, brennt=True):
    """Kleine Oellampe (10 cm; Schnauze nach +x) mit Flamme. Rueckgabe: Geo mit .flamme = Ort der Flamme (lokal). Licht dazu: oellicht()."""
    g = Geo(); add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 16, 8), tr(0, 0, 0.022) @ sc(0.050, 0.040, 0.022)); add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 12, 6), tr(0.052, 0, 0.022) @ sc(0.030, 0.018, 0.013))
    add(g, Geo().revolve([(0.014, -0.004), (0.017, 0.0), (0.014, 0.004)], 10, tuple(c * 0.85 for c in col)), tr(-0.056, 0, 0.026) @ rx(math.pi / 2)); g.flamme = (0.074, 0.0, 0.052)
    if brennt:
        add(g, Geo().sphere((0, 0, 0), 1.0, (1.0, 0.70, 0.28), 6.0, 10, 8), tr(0.074, 0, 0.050) @ sc(0.009, 0.009, 0.022)); add(g, Geo().sphere((0, 0, 0), 1.0, (1.0, 0.92, 0.66), 9.0, 8, 6), tr(0.074, 0, 0.044) @ sc(0.005, 0.005, 0.011))
    return g

def lampenstaender(h=1.25, col=BRONZE, brennt=True):
    """Bronzener Lampenstaender mit Oellampe obenauf. .flamme = Ort der Flamme."""
    g = Geo(); g.revolve(_chaikin([(0.13, 0.0), (0.14, 0.012), (0.05, 0.04), (0.016, 0.10), (0.014, h - 0.10), (0.03, h - 0.05), (0.075, h - 0.012), (0.075, h)], 1), 16, col)
    l = oellampe(brennt=brennt); put(g, l, 0, 0, h); g.flamme = (l.flamme[0], 0.0, h + l.flamme[2]); return g

def oellicht(ort, t=0.0, staerke=1.0, weite=7.0, farbe=(1.0, 0.62, 0.30), nr=0):
    """Warmes Punktlicht einer Oellampe mit leichtem Flackern (t = Zeit in s): Eintrag fuer R.lights. Mit Schatten:
        R.lights = [I.oellicht(p, t)] + weitere (hoechstens 4);  R.shadow(R.lights[0][0], [netze], soft=0.06);  R.begin(cam, fog=0.0, innen=True)
    Der Schatten gehoert immer zum ERSTEN Licht. ort = Weltort der Flamme (lokal: lampe.flamme, mit lokal()/place umrechnen)."""
    f = 1.0 + 0.07 * math.sin(t * 9.1 + nr * 1.7) + 0.05 * math.sin(t * 23.3 + nr * 0.6) + 0.03 * math.sin(t * 3.7 + nr)
    return ((ort[0], ort[1], ort[2] + 0.05), weite, tuple(c * staerke * f for c in farbe))

def festtafel(dm=1.0, h=0.36, reich=True, seed=1):
    """Gedeckter niedriger Tisch: Schalen mit Trauben, Brot, Fisch, Fleisch, Feigen, Krug und Becher. reich=False: nur Brot, Schale, Krug."""
    g = tisch_niedrig(dm, h, bronze=reich); L = [("brot", 0.0, 0.14)] + ([("trauben", 2.1, 0.15), ("fisch", 4.2, 0.15), ("fleisch", 1.05, 0.13), ("feigen", 3.15, 0.11), ("granat", 5.2, 0.11)] if reich else [("oliven", 2.4, 0.11)])
    for i, (was, a, r_) in enumerate(L):
        q = 0.0 if (i == 0 and reich) else dm * 0.30; put(g, schale(r_ * dm, was, seed=seed + i, col=BRONZE if (reich and i % 2) else TON), q * math.cos(a), q * math.sin(a), h, a)
    put(g, krug(0.26 * max(dm, 0.8)), dm * 0.36 * math.cos(5.75 if reich else 4.6), dm * 0.36 * math.sin(5.75 if reich else 4.6), h, 0.8)
    for a in ((0.55, 2.65, 3.7) if reich else (1.0,)): put(g, becher(col=BRONZE if reich else TON), dm * 0.42 * math.cos(a), dm * 0.42 * math.sin(a), h)
    return g

def table(w=1.4, d=0.85, h=0.74, col=WOOD, cloth=None):
    """Tisch, Platte bis z=h. Mit cloth liegt die Decke als geschlossene Haube ueber der (dann etwas tieferen) Platte; Oberkante h+0.008."""
    g = Geo(); dk = tuple(c * 0.8 for c in col); top = h - (0.014 if cloth else 0.0)
    rbox(g, (-w / 2, -d / 2, top - 0.04), (w / 2, d / 2, top), col, 0.012)
    lx, ly = w / 2 - 0.08, d / 2 - 0.08
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(g, (sx * lx - 0.03, sy * ly - 0.03, 0), (sx * lx + 0.03, sy * ly + 0.03, top - 0.03), dk, 0.008)
    if h > 0.3 and lx > 0.08 and ly > 0.08:                                                # Zargen
        for sy in (-1, 1): g.box((-lx + 0.02, sy * ly - 0.012, top - 0.095), (lx - 0.02, sy * ly + 0.012, top - 0.03), dk)
        for sx in (-1, 1): g.box((sx * lx - 0.012, -ly + 0.02, top - 0.095), (sx * lx + 0.012, ly - 0.02, top - 0.03), dk)
    if cloth:
        a, b, z1, z0 = w / 2 + 0.03, d / 2 + 0.03, h + 0.008, h - 0.15; e = 0.012; c2 = tuple(c * 0.9 for c in cloth)
        g.quads([[(-a, -b, z1), (a, -b, z1), (a, b, z1), (-a, b, z1)]], cloth)
        g.quads([[(-a, -b, z1), (a, -b, z1), (a + e, -b - e, z0), (-a - e, -b - e, z0)], [(a, -b, z1), (a, b, z1), (a + e, b + e, z0), (a + e, -b - e, z0)],
                 [(a, b, z1), (-a, b, z1), (-a - e, b + e, z0), (a + e, b + e, z0)], [(-a, b, z1), (-a, -b, z1), (-a - e, -b - e, z0), (-a - e, b + e, z0)]], c2)
    return g

def chair(col=WOOD_L, seat=0.46):
    g = Geo(); dk = tuple(c * 0.8 for c in col)
    rbox(g, (-0.21, -0.21, seat - 0.04), (0.21, 0.21, seat), col, 0.012)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(g, (sx * 0.175 - 0.02, sy * 0.175 - 0.02, 0), (sx * 0.175 + 0.02, sy * 0.175 + 0.02, seat - 0.03 if sx > 0 else 0.92), dk, 0.006)
    for z0, z1 in ((0.60, 0.68), (0.76, 0.90)): rbox(g, (-0.187, -0.165, z0), (-0.163, 0.165, z1), col, 0.006)
    for sy in (-1, 1): g.box((-0.165, sy * 0.175 - 0.011, 0.17), (0.165, sy * 0.175 + 0.011, 0.20), dk)
    return g

def sofa(w=1.9, col=OLIVE):
    """Sofa, Rueckenlehne bei -x, Sitzflaeche auf 0,47 m; Teile durchdringen sich, keine deckungsgleichen Flaechen."""
    g = Geo(); dk = tuple(c * 0.78 for c in col); li = tuple(min(1.0, c * 1.07) for c in col); iw = w / 2 - 0.15
    g.box((-0.44, -w / 2 + 0.03, 0.115), (0.375, w / 2 - 0.03, 0.30), tuple(c * 0.6 for c in col))               # Kasten
    for sy in (-1, 1): rbox(g, (-0.48, sy * (w / 2 - 0.16), 0.10), (0.40, sy * w / 2, 0.60), dk, 0.035)           # Armlehnen
    rbox(g, (-0.47, -iw - 0.01, 0.12), (-0.27, iw + 0.01, 0.86), dk, 0.035)                                      # Rueckenlehne
    n = max(1, int(round(2 * iw / 0.60)))
    for i in range(n):
        ya = -iw + i * 2 * iw / n; yb = ya + 2 * iw / n
        rbox(g, (-0.29, ya, 0.29), (0.415, yb, 0.47), li, 0.03); rbox(g, (-0.30, ya + 0.004, 0.455), (-0.15, yb - 0.004, 0.80), col, 0.035)
    for sx in (-0.38, 0.32):
        for sy in (-1, 1): g.revolve([(0.022, 0.0), (0.032, 0.12)], 10, WOOD_D, center=(sx, sy * (w / 2 - 0.09), 0))
    return g

def armchair(col=ORANGE):
    return sofa(0.80, col)

BUCH = ((0.62, 0.40, 0.16), (0.24, 0.36, 0.34), (0.56, 0.22, 0.16), (0.70, 0.62, 0.44), (0.30, 0.38, 0.22), (0.66, 0.50, 0.20), (0.36, 0.26, 0.30), (0.22, 0.30, 0.44))

def wall_unit(w=3.2, h=1.9, tv=True, col=WOOD):
    """Schrankwand mit Faechern, Buechern, Dosen und Fernseher; Rueckseite bei x=0, Front nach +x."""
    g = Geo(); dk = tuple(c * 0.7 for c in col); li = tuple(c * 1.12 for c in col); dep = 0.42; n = max(3, int(round(w / 0.8))); cw = w / n; rng = np.random.default_rng(5)
    g.box((0.0, -w / 2 + 0.01, 0.02), (0.03, w / 2 - 0.01, h - 0.01), dk); g.box((0.03, -w / 2 + 0.012, 0.0), (dep - 0.03, w / 2 - 0.012, 0.085), dk)
    rbox(g, (0.0, -w / 2 - 0.012, h - 0.03), (dep + 0.012, w / 2 + 0.012, h), li, 0.008)
    for i in range(n + 1): y = -w / 2 + i * cw; y = min(max(y, -w / 2 + 0.016), w / 2 - 0.016); g.box((0.02, y - 0.016, 0.01), (dep, y + 0.016, h - 0.012), col)
    for i in range(n):
        y0 = -w / 2 + i * cw + 0.016; y1 = y0 + cw - 0.032
        if i == 0: y0 += 0.016
        if i == n - 1: y1 -= 0.016
        g.box((dep - 0.036, y0 - 0.006, 0.075), (dep - 0.012, y1 + 0.006, 0.655), li); g.sphere((dep - 0.008, (y0 + y1) / 2 + (0.05 if i % 2 else -0.05), 0.42), 0.018, (0.75, 0.70, 0.5), 0.0, 10, 6)
        for z in (0.66, 1.10, 1.50): g.box((0.025, y0 - 0.006, z - 0.012), (dep - 0.014, y1 + 0.006, z + 0.012), col)
        if tv and i == n // 2:
            rbox(g, (0.06, y0 + 0.06, 0.668), (0.39, y1 - 0.06, 1.06), (0.20, 0.17, 0.14), 0.02); rbox(g, (0.37, y0 + 0.10, 0.72), (0.402, y1 - 0.20, 1.02), (0.50, 0.60, 0.72), 0.012, 0.55)
            for zk in (0.80, 0.90): g.sphere((0.392, y1 - 0.13, zk), 0.02, (0.6, 0.6, 0.6), 0.0, 10, 6)
        else:
            for z in (0.672, 1.112, 1.512):
                kind = rng.integers(4); y = y0 + rng.uniform(0.0, 0.05)
                if h - z < 0.3: continue
                if kind < 3:
                    stop = y1 - (rng.uniform(0.10, 0.25) if kind == 2 else 0.0)
                    while y < stop - 0.06:
                        bw = rng.uniform(0.028, 0.055); bh = rng.uniform(0.20, 0.30); c = np.array(BUCH[rng.integers(len(BUCH))]) * rng.uniform(0.85, 1.1)
                        g.box((0.10, y, z - 0.004), (rng.uniform(0.29, 0.34), y + bw, z + bh), tuple(c)); y += bw
                else:
                    for k in range(3):
                        yc = y0 + 0.12 + k * 0.15
                        if yc > y1 - 0.08: break
                        g.revolve([(1e-4, -0.004), (0.045, -0.004), (0.048, 0.11), (0.050, 0.112), (0.050, 0.135), (1e-4, 0.14)], 14, (0.84, 0.80, 0.70), center=(0.22, yc, z))
    return g

def lamp_ceiling(z=2.55, col=(1.0, 0.72, 0.36), drop=0.55):
    """Haengelampe mit Kegelschirm; Lichtpunkt fuer R.lights etwa 0,25 m unter dem Schirmansatz."""
    g = Geo(); zt = z - drop; limb(g, (0, 0, zt + 0.02), (0, 0, z), 0.011, 0.011, (0.15, 0.15, 0.15), 8)
    g.revolve([(0.03, zt - 0.005), (0.035, zt + 0.05), (1e-4, zt + 0.06)], 12, (0.2, 0.18, 0.15))
    g.revolve(_chaikin([(0.045, zt), (0.15, zt - 0.10), (0.26, zt - 0.205)], 1), 28, col, 0.9); g.revolve(_chaikin([(0.245, zt - 0.205), (0.14, zt - 0.115), (0.03, zt - 0.02)], 1), 28, tuple(min(1.0, c * 1.1) for c in col), 1.3)
    g.sphere((0, 0, zt - 0.14), 0.055, (1.0, 0.92, 0.7), 4.0, 12, 8); return g

def lamp_floor(col=(1.0, 0.74, 0.40)):
    """Stehlampe, 1,62 m; Lichtpunkt bei z = 1,40."""
    g = Geo(); g.revolve(_chaikin([(1e-4, 0.0), (0.17, 0.0), (0.17, 0.02), (0.12, 0.04), (0.02, 0.05)], 1), 20, (0.3, 0.25, 0.2)); limb(g, (0, 0, 0.04), (0, 0, 1.36), 0.016, 0.016, (0.3, 0.25, 0.2), 10)
    g.revolve([(0.225, 1.30), (0.14, 1.62)], 28, col, 0.9); g.revolve([(0.21, 1.305), (0.125, 1.61)], 28, tuple(min(1.0, c * 1.1) for c in col), 1.3); g.sphere((0, 0, 1.44), 0.055, (1.0, 0.92, 0.7), 4.0, 12, 8); return g

def rug(w=2.4, d=1.6, col=(0.50, 0.22, 0.16)):
    """Teppich, 1,2 cm hoch, auf z=0 legen. Drei Farbzonen als EINE Flaeche (Ringe), nichts liegt uebereinander."""
    g = Geo(); z = 0.012; zones = [(0.0, col), (0.15, tuple(c * 1.25 for c in col)), (min(0.4, w / 4, d / 4), (0.66, 0.52, 0.30))]
    def R(i): return [(-w / 2 + i, -d / 2 + i, z), (w / 2 - i, -d / 2 + i, z), (w / 2 - i, d / 2 - i, z), (-w / 2 + i, d / 2 - i, z)]
    for (i0, c), nxt in zip(zones, zones[1:] + [None]):
        a = R(i0)
        if nxt is None: g.quads([a], c)
        else:
            b = R(nxt[0]); g.quads([[a[k], a[(k + 1) % 4], b[(k + 1) % 4], b[k]] for k in range(4)], c)
    a = R(0.0); g.quads([[(a[k][0], a[k][1], 0.0), (a[(k + 1) % 4][0], a[(k + 1) % 4][1], 0.0), a[(k + 1) % 4], a[k]] for k in range(4)], tuple(c * 0.7 for c in col)); return g

def _kacheln(g, P0, U, V, n_, nu, nv, a, b, col, lift=0.010, bev=0.014):
    """Kachelfeld: je Kachel eine erhabene Flaeche mit Fase (keine duennen Fugenstriche)."""
    P0, U, V, n_ = (np.asarray(x, float) for x in (P0, U, V, n_)); Q, Qb = [], []
    for i in range(nu):
        for j in range(nv):
            o = P0 + U * i * a + V * j * b; c = [o, o + U * a, o + U * a + V * b, o + V * b]
            k = [o + U * bev + V * bev + n_ * lift, o + U * (a - bev) + V * bev + n_ * lift, o + U * (a - bev) + V * (b - bev) + n_ * lift, o + U * bev + V * (b - bev) + n_ * lift]
            Q.append(k); Qb += [[c[m], c[(m + 1) % 4], k[(m + 1) % 4], k[m]] for m in range(4)]
    g.quads(Q, col); g.quads(Qb, tuple(x * 0.82 for x in col))

def stove():
    """Kachelofen mit offener Feuertuer (Front nach +x)."""
    g = Geo(); til = (0.36, 0.42, 0.32); dk = tuple(c * 0.75 for c in til)
    rbox(g, (-0.36, -0.46, 0), (0.36, 0.46, 0.125), (0.2, 0.2, 0.2), 0.015); g.box((-0.33, -0.42, 0.11), (0.32, 0.42, 1.55), dk)
    _kacheln(g, (0.32, -0.42, 0.12), (0, 1, 0), (0, 0, 1), (1, 0, 0), 4, 6, 0.21, 0.2383, til)
    for sy in (-1, 1): _kacheln(g, (-0.33, sy * 0.42, 0.12), (1, 0, 0), (0, 0, 1), (0, sy, 0), 3, 6, 0.65 / 3, 0.2383, til)
    rbox(g, (-0.36, -0.455, 1.54), (0.355, 0.455, 1.625), dk, 0.02); g.box((-0.28, -0.35, 1.61), (0.27, 0.35, 1.95), dk)
    _kacheln(g, (0.27, -0.35, 1.625), (0, 1, 0), (0, 0, 1), (1, 0, 0), 4, 1, 0.175, 0.315, til)
    for sy in (-1, 1): _kacheln(g, (-0.28, sy * 0.35, 1.625), (1, 0, 0), (0, 0, 1), (0, sy, 0), 2, 1, 0.275, 0.315, til)
    rbox(g, (-0.29, -0.36, 1.93), (0.28, 0.36, 1.975), dk, 0.012)
    rbox(g, (0.30, -0.17, 0.29), (0.365, 0.17, 0.57), (0.08, 0.07, 0.07), 0.01); g.box((0.34, -0.13, 0.33), (0.378, 0.13, 0.53), (1.0, 0.50, 0.12), 2.5)
    g.box((0.35, 0.17, 0.30), (0.58, 0.195, 0.56), (0.14, 0.13, 0.13)); limb(g, (-0.1, 0, 1.96), (-0.1, 0, 2.55), 0.07, 0.07, (0.2, 0.2, 0.22), 14); return g

def sewing_machine():
    """Alte Naehmaschine mit Handrad (auf einen Tisch stellen: z = Tischhoehe)."""
    g = Geo(); bl = (0.07, 0.07, 0.08); gold = (0.75, 0.58, 0.22)
    rbox(g, (-0.20, -0.09, 0), (0.20, 0.09, 0.03), bl, 0.008); rbox(g, (0.10, -0.06, 0.02), (0.185, 0.06, 0.255), bl, 0.02); rbox(g, (-0.195, -0.045, 0.19), (0.19, 0.045, 0.27), bl, 0.022); rbox(g, (-0.19, -0.04, 0.09), (-0.12, 0.04, 0.26), bl, 0.015)
    limb(g, (-0.155, 0, 0.035), (-0.155, 0, 0.10), 0.004, 0.004, (0.8, 0.8, 0.82), 6, 0.3); g.box((-0.175, -0.022, 0.028), (-0.135, 0.022, 0.037), (0.7, 0.7, 0.72))
    wheel_ = Geo().revolve([(1e-4, -0.015), (0.06, -0.015), (0.075, -0.008), (0.075, 0.008), (0.06, 0.015), (1e-4, 0.015)], 20, (0.5, 0.5, 0.52)); add(g, wheel_, tr(0.212, 0, 0.21) @ ry(math.pi / 2))
    for sy in (-1, 1): g.box((-0.10, sy * 0.040, 0.215), (0.08, sy * 0.052, 0.245), gold, 0.2)
    limb(g, (0.02, 0, 0.265), (0.02, 0, 0.33), 0.010, 0.010, (0.8, 0.8, 0.8), 8); limb(g, (0.02, 0, 0.30), (0.02, 0, 0.34), 0.022, 0.022, (0.85, 0.80, 0.70), 12); return g

def cloth(w=3.0, d=1.2, col=(0.70, 0.66, 0.56), amp=0.05, seed=1, nx=26, ny=12, stripes=None):
    """Stoffbahn mit Falten (glatt schattiert), liegt von x=0..w, y=-d/2..d/2 auf z=0 (stripes = Liste von Farben laengs)."""
    rng = np.random.default_rng(seed); nx, ny = nx * 2 - 1, ny * 2 - 1; X, Y = np.meshgrid(np.linspace(0, w, nx), np.linspace(-d / 2, d / 2, ny))
    Z = amp * (np.sin(X * 5.1 + rng.uniform(0, 6)) * np.cos(Y * 4.3 + rng.uniform(0, 6)) + 0.6 * np.sin(X * 11.0 + Y * 6.0)) + amp * 1.6
    P = np.stack([X, Y, Z], -1); g = Geo()
    if stripes is None: C = col
    else: C = np.array([[stripes[(j // 2) % len(stripes)]] * (nx - 1) for j in range(ny - 1)], np.float32)
    gitter(g, P, C, wrap=False, out=(w / 2, 0, -100.0)); return g

def book(col=(0.45, 0.20, 0.16), w=0.16, d=0.23, t=0.035, open_=False):
    g = Geo()
    if not open_:
        e = min(0.006, t * 0.2); g.box((-w / 2, -d / 2, 0), (w / 2, d / 2, e), col); g.box((-w / 2, -d / 2, t - e), (w / 2, d / 2, t), col); g.box((-w / 2, -d / 2, 0), (-w / 2 + e, d / 2, t), col)
        g.box((-w / 2 + e * 0.5, -d / 2 + 0.006, e * 0.5), (w / 2 - 0.006, d / 2 - 0.006, t - e * 0.5), (0.86, 0.83, 0.74))
    else:
        g.box((-w, -d / 2, 0), (w, d / 2, 0.012), col)
        for k in (-1, 1): g.quads([[(0, -d / 2 + 0.006, 0.03), (k * (w - 0.008), -d / 2 + 0.006, 0.018), (k * (w - 0.008), d / 2 - 0.006, 0.018), (0, d / 2 - 0.006, 0.03)][::k]], (0.90, 0.87, 0.78), 0.12)
    return g

def paper(w=0.21, d=0.30, col=(0.90, 0.88, 0.80), emi=0.15):
    return Geo().box((-w / 2, -d / 2, 0), (w / 2, d / 2, 0.004), col, emi)

def plate_set():
    g = Geo(); g.revolve(_chaikin([(1e-4, 0.006), (0.07, 0.006), (0.125, 0.022), (0.13, 0.020), (0.075, 0.0), (1e-4, 0.0)], 1), 24, (0.88, 0.86, 0.80)); g.revolve([(1e-4, 0.0), (0.033, 0.0), (0.040, 0.085), (0.036, 0.085), (0.030, 0.012), (1e-4, 0.012)], 16, (0.84, 0.80, 0.70), 0.05, center=(0.10, 0.17, 0)); return g

def bottle(col=(0.25, 0.40, 0.22)):
    return Geo().revolve(_chaikin([(1e-4, 0.0), (0.035, 0.0), (0.035, 0.16), (0.014, 0.225), (0.013, 0.285), (1e-4, 0.29)], 2), 16, col, 0.1)

def crate(w=0.6, d=0.4, h=0.35, col=WOOD_L):
    g = Geo(); g.box((-w / 2, -d / 2, 0), (w / 2, d / 2, h), col)
    for z in (0.08, h - 0.08): g.box((-w / 2 - 0.012, -d / 2 - 0.012, z - 0.03), (w / 2 + 0.012, d / 2 + 0.012, z + 0.03), tuple(c * 0.7 for c in col))
    return g

def gas_bottle(h=1.0, col=(0.62, 0.20, 0.14)):
    g = Geo(); r = 0.15; g.revolve(_chaikin([(1e-4, 0.0), (r, 0.0), (r, h * 0.80), (r * 0.72, h * 0.92), (0.04, h * 0.95), (0.04, h), (1e-4, h)], 2), 24, col); g.revolve([(r + 0.012, 0.02), (r + 0.012, 0.07)], 24, (0.2, 0.2, 0.2)); return g

def bausteine(seed=3):
    """Ein Haeufchen bunter Holzbausteine (Kinderspielzeug), um den Ursprung auf z=0."""
    g = Geo(); rng = np.random.default_rng(seed); cols = ((0.72, 0.22, 0.16), (0.24, 0.42, 0.26), (0.80, 0.62, 0.18), (0.22, 0.34, 0.58), (0.80, 0.42, 0.14))
    for k, (x, y, z) in enumerate(((0, 0, 0), (0.09, 0.02, 0), (0.04, 0.10, 0), (0.045, 0.01, 0.07), (-0.11, 0.08, 0), (0.17, -0.09, 0))):
        sub = rbox(Geo(), (-0.035, -0.035, 0), (0.035, 0.035, 0.07), cols[k % 5], 0.006); add(g, sub, tr(x, y, z) @ rz(rng.uniform(0, 1.5)))
    return g

def bild(w=0.7, h=0.5, col=(0.34, 0.40, 0.36), frame=WOOD_D):
    """Wandbild: Rueckseite bei x=0, Front nach +x, Mitte im Ursprung."""
    g = Geo(); rbox(g, (0.0, -w / 2, -h / 2), (0.03, w / 2, h / 2), frame, 0.008); g.box((0.01, -w / 2 + 0.05, -h / 2 + 0.05), (0.042, w / 2 - 0.05, h / 2 - 0.05), col, 0.08); return g

def pflanze(h=0.9):
    """Zimmerpflanze im Topf."""
    g = Geo(); g.revolve(_chaikin([(1e-4, 0.0), (0.11, 0.0), (0.15, 0.26), (0.16, 0.27), (0.13, 0.28), (1e-4, 0.25)], 1), 18, (0.55, 0.30, 0.18)); rng = np.random.default_rng(2)
    for k in range(9):
        a = k * 2.4; t = rng.uniform(0.35, 0.9); tip = np.array([math.cos(a) * t * 0.38, math.sin(a) * t * 0.38, 0.27 + (h - 0.27) * (1.1 - t * 0.6)])
        sub = Geo().sphere((0, 0, 0), 1.0, tuple(np.array((0.20, 0.36, 0.18)) * rng.uniform(0.8, 1.15)), 0.0, 10, 6); M, L = _axis((0, 0, 0.25), tip); add(g, sub, M @ tr(0, 0, L * 0.6) @ sc(0.07, 0.02, L * 0.45))
    return g

# ------------------------------------------------------------------------------------------------ Haus von aussen
def house(w=9.0, d=8.0, h=5.6, col=(0.56, 0.52, 0.44), roof=(0.30, 0.17, 0.14), lit=((0, 0), (1, 1)), garage=False, detail=True):
    """Einfamilienhaus (Front nach -y, Giebel vorn und hinten). lit = erleuchtete Fenster der Front als (Spalte, Geschoss).
    detail=False: ohne Sprossen, Seitenfenster, Sockel (fuer Fernsichten, in denen Feines nur flimmern wuerde).
    Dach als Platte mit Ueberstand, Giebel in der Wandebene, Fenster als vorstehende Kaesten – keine deckungsgleichen Flaechen."""
    g = Geo(); ov = 0.35; k = 0.40 * w / (w / 2 + ov); r = h + 0.40 * w; hw = h + ov * k - 0.03; fr = (0.80, 0.78, 0.72); dkw = tuple(c * 0.9 for c in col)
    g.quads([[(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, -d / 2, hw), (-w / 2, -d / 2, hw)], [(w / 2, -d / 2, 0), (w / 2, d / 2, 0), (w / 2, d / 2, hw), (w / 2, -d / 2, hw)],
             [(w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-w / 2, d / 2, hw), (w / 2, d / 2, hw)], [(-w / 2, d / 2, 0), (-w / 2, -d / 2, 0), (-w / 2, -d / 2, hw), (-w / 2, d / 2, hw)]], col)
    zt = r - 0.03 - 0.0; g.tris([[(-w / 2, -d / 2, hw), (w / 2, -d / 2, hw), (0, -d / 2, zt)], [(w / 2, d / 2, hw), (-w / 2, d / 2, hw), (0, d / 2, zt)]], dkw)
    th = 0.16; ye = d / 2 + ov; xe = w / 2 + ov                                              # Dachplatte: oben, unten, Raender
    for sx in (-1, 1):
        a0, a1 = np.array([sx * xe, -ye, h]), np.array([0.0, -ye, r]); b0, b1 = np.array([sx * xe, ye, h]), np.array([0.0, ye, r]); dn = np.array([0, 0, -th])
        g.quads([[a0, a1, b1, b0]], roof); g.quads([[a0 + dn, a1 + dn, b1 + dn, b0 + dn]], tuple(c * 0.6 for c in roof))
        g.quads([[a0, b0, b0 + dn, a0 + dn], [a0, a1, a1 + dn, a0 + dn], [b0, b1, b1 + dn, b0 + dn]], tuple(c * 0.75 for c in roof))
    cx = w / 4; zc = h + (xe - cx) * k; g.box((cx - 0.32, -0.32, zc - 0.6), (cx + 0.32, 0.32, r + 0.55), (0.36, 0.24, 0.20)); g.box((cx - 0.38, -0.38, r + 0.55), (cx + 0.38, 0.38, r + 0.67), (0.26, 0.18, 0.16))
    if detail: g.box((-w / 2 - 0.04, -d / 2 - 0.04, 0.0), (w / 2 + 0.04, d / 2 + 0.04, 0.45), tuple(c * 0.62 for c in col))   # Sockel
    def fenster(P0, U, n_, x, z, ww=1.1, hh=1.3, on=False):
        """Fenster als Kasten: Rahmen 5 cm vor der Wand, Glas 2 cm davor, Sprossen 2 cm davor."""
        P0, U, n_ = np.asarray(P0, float), np.asarray(U, float), np.asarray(n_, float); Z = np.array([0, 0, 1.0])
        def bx(u0, u1, z0, z1, o0, o1, c, e=0.0):
            a = P0 + U * u0 + Z * z0 + n_ * o0; b = P0 + U * u1 + Z * z1 + n_ * o1; g.box(tuple(np.minimum(a, b)), tuple(np.maximum(a, b)), c, e)
        bx(x - ww / 2 - 0.08, x + ww / 2 + 0.08, z - 0.08, z + hh + 0.08, -0.05, 0.05, fr)
        bx(x - ww / 2, x + ww / 2, z, z + hh, -0.02, 0.07, (1.0, 0.78, 0.44) if on else (0.05, 0.07, 0.11), 1.35 if on else 0.0)
        if detail: bx(x - 0.04, x + 0.04, z, z + hh, 0.0, 0.09, fr); bx(x - ww / 2, x + ww / 2, z + hh * 0.60, z + hh * 0.60 + 0.07, 0.0, 0.088, fr)
    F0, FU, Fn = (0, -d / 2, 0), (1, 0, 0), (0, -1, 0)
    for fl in range(2):
        for c in range(3):
            x = -w / 2 + (c + 0.5) * w / 3; z = 1.0 + fl * 2.7
            if z + 1.4 > hw: continue
            if fl == 0 and c == 1:
                g.box((x - 0.60, -d / 2 - 0.05, 0), (x + 0.60, -d / 2 + 0.05, 2.18), fr); g.box((x - 0.50, -d / 2 - 0.075, 0.0), (x + 0.50, -d / 2, 2.1), WOOD_D)
                if detail: g.box((x - 0.75, -d / 2 - 0.55, 0), (x + 0.75, -d / 2 - 0.03, 0.16), (0.42, 0.40, 0.38)); g.sphere((x + 0.36, -d / 2 - 0.095, 1.05), 0.04, (0.7, 0.66, 0.5), 0.0, 8, 6)
                continue
            fenster(F0, FU, Fn, x, z, on=(c, fl) in lit)
    if r - h > 2.6: fenster(F0, FU, Fn, 0.0, h + 0.75, 0.9, 1.0)                                  # Giebelfenster
    if detail:
        for sx in (-1, 1):
            for fl in range(2):
                for yy in (-d / 4, d / 4):
                    if sx > 0 and garage and fl == 0: continue
                    if 1.0 + fl * 2.7 + 1.4 < hw: fenster((sx * w / 2, 0, 0), (0, 1, 0), (sx, 0, 0), yy, 1.0 + fl * 2.7)
        for fl in range(2):
            for c in range(3):
                if 1.0 + fl * 2.7 + 1.4 < hw: fenster((0, d / 2, 0), (1, 0, 0), (0, 1, 0), -w / 2 + (c + 0.5) * w / 3, 1.0 + fl * 2.7)
    if garage:
        gc = tuple(c * 0.85 for c in col); g.box((w / 2 - 0.05, -d / 2 + 1.0, 0), (w / 2 + 3.4, d / 2 - 1.0, 2.5), gc); g.box((w / 2 - 0.02, -d / 2 + 0.85, 2.48), (w / 2 + 3.55, d / 2 - 0.85, 2.62), tuple(c * 0.55 for c in col))
        g.box((w / 2 + 0.3, -d / 2 + 0.93, 0), (w / 2 + 3.1, -d / 2 + 1.05, 2.1), WOOD_D)
    return g

# ------------------------------------------------------------------------------------------------ Bodenschatten (aussen)
def schatten(R, cam, flecken, staerke=0.5, hub=0.04, ringe=16):
    """Weiche Bodenschatten fuer Aussenszenen (Lichtung, Wiese, Strasse) – ohne Schattenkarte, flimmerfrei: je Fleck einige
    dunkle, nach innen kleiner werdende Scheiben, alpha-geblendet, OHNE Tiefenschreiben, hub Meter ueber dem Boden.
    flecken: (x, y, z, radius) fuer Figuren (radius etwa 0.38) oder (x, y, z, rx, ry, winkel) als Ellipse fuer Autos
    (Gespann: Mitte 2 m hinter der Wagenmitte, rx 4.6, ry 1.15, winkel = Fahrtrichtung). z = Bodenhoehe am Ort.
    Aufrufen NACH dem Boden und am besten VOR Figuren/Autos, zwischen R.begin() und R.end(). cam wird nicht gebraucht
    (nur der Einheitlichkeit halber). Beispiel:
        R.begin(cam); R.draw(s.boden); I.schatten(R, cam, [(x, y, 0, 0.38) for x, y in s.leute] + [(cx - 2, cy, 0, 4.6, 1.15, wa)], 0.55)
        R.draw(s.figuren); R.draw(s.auto, M)"""
    if not hasattr(R, "_schatten"):
        g = Geo(); a = np.linspace(0, 2 * math.pi, 37); g.tris([[(0, 0, 0), (math.cos(a[i]), math.sin(a[i]), 0), (math.cos(a[i + 1]), math.sin(a[i + 1]), 0)] for i in range(36)], (0.0, 0.0, 0.0)); R._schatten = R.mesh(g)
    al = 1.0 - (1.0 - min(max(staerke, 0.0), 0.95)) ** (1.0 / ringe)
    for f in flecken:
        x, y, z = f[:3]; rx_, ry_, ang = (f[3], f[3], 0.0) if len(f) == 4 else (f[3], f[4], f[5] if len(f) > 5 else 0.0)
        for k in range(ringe):
            q = 1.0 - 0.80 * (k / (ringe - 1)) ** 0.8; R.draw(R._schatten, tr(x, y, z + hub) @ rz(ang) @ sc(rx_ * q, ry_ * q, 1.0), alpha=al, lit=0.0, depth_write=False)

# ------------------------------------------------------------------------------------------------ Auto, Haenger
def wheel(r=0.29, wd=0.17):
    """Rad um die y-Achse, Mitte im Ursprung: Reifen mit runden Schultern, Felge, Radkappe (beidseitig)."""
    g = Geo(); t = (0.06, 0.06, 0.07); ch = (0.62, 0.62, 0.64); e = min(wd * 0.3, r * 0.2)
    prof = _chaikin([(r * 0.60, -wd / 2), (r - e, -wd / 2), (r, -wd / 2 + e), (r, wd / 2 - e), (r - e, wd / 2), (r * 0.60, wd / 2)], 2); sub = Geo().revolve(prof, 24, t)
    sub.revolve(_chaikin([(1e-4, wd / 2 + 0.012), (r * 0.30, wd / 2 + 0.010), (r * 0.56, wd / 2 - 0.012), (r * 0.62, wd / 2 - 0.02)], 1), 20, ch)
    sub.revolve(_chaikin([(r * 0.62, -wd / 2 + 0.02), (r * 0.56, -wd / 2 + 0.012), (r * 0.30, -wd / 2 - 0.010), (1e-4, -wd / 2 - 0.012)], 1), 20, ch)
    add(g, sub, rx(math.pi / 2)); return g

def _ring(x, hw, z0, z1, n=32, p=3.6):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False); c, s_ = np.cos(t), np.sin(t); q = 2.0 / p
    return np.stack([np.full(n, x), hw * np.sign(c) * np.abs(c) ** q, (z0 + z1) / 2 + (z1 - z0) / 2 * np.sign(s_) * np.abs(s_) ** q], 1)

def _bogen(g, c, r, rt, col, a0=-0.25, a1=math.pi + 0.25, n=18, m=8, axis="y", side=1):
    """Halbring (Radlauf, Schutzblech): Rohr mit Radius rt entlang eines Bogens mit Radius r um c in der xz-Ebene."""
    A = np.linspace(a0, a1, n); B = np.linspace(0, 2 * math.pi, m, endpoint=False); c = np.asarray(c, float)
    P = np.array([[c + np.array([math.cos(a) * (r + rt * math.cos(b)), side * rt * math.sin(b), math.sin(a) * (r + rt * math.cos(b))]) for b in B] for a in A])
    gitter(g, P, col, wrap=True, out=c + np.array([0, 0, r * 0.3])); return g

def car(col=(0.36, 0.52, 0.62), lights=True, people=2):
    """Kleine Limousine der 1970er (allgemeines Modell, kein bestimmtes Fabrikat). FRONT = +x (Scheinwerfer bei x = +2,06,
    Ruecklichter rot bei x = -2,06), Fahrerseite +y, Raeder auf z=0, Ursprung = Wagenmitte. Mit people > 0 sind die Seiten- und
    die Frontscheibe offen, damit man die Insassen (hoechstens 4) sieht; mit people = 0 ist rundum dunkles Glas."""
    g = Geo(); Wd = 1.56; dk = tuple(c * 0.72 for c in col); gl = (0.09, 0.12, 0.17); ch = (0.70, 0.70, 0.72); hw = Wd / 2
    st = [(-2.05, 0.60, 0.42, 0.74), (-2.02, 0.70, 0.34, 0.81), (-1.85, 0.765, 0.28, 0.85), (-1.20, 0.78, 0.26, 0.86), (0.75, 0.78, 0.26, 0.86), (1.55, 0.77, 0.27, 0.83), (1.97, 0.71, 0.33, 0.78), (2.05, 0.60, 0.42, 0.70)]
    P = np.array([_ring(*a) for a in st]); gitter(g, P, col, wrap=True)
    for i in (0, -1): c = P[i].mean(0); g.tris([[c, P[i][j], P[i][(j + 1) % 32]] for j in range(32)], col)
    # Kabine: Ringe; Dach und Saeulen in Wagenfarbe, Scheiben dunkel (oder offen)
    cs = [(0.84, 0.715, 0.70, 0.875), (0.40, 0.64, 0.70, 1.40), (-0.22, 0.64, 0.70, 1.40), (-0.30, 0.64, 0.70, 1.40), (-0.92, 0.64, 0.70, 1.40), (-1.34, 0.715, 0.70, 0.875)]
    C = np.array([_ring(*a) for a in cs]); n = 32; tq = (np.arange(n) + 0.5) / n * 2 * math.pi
    Q, QC = [], []; open_ = people > 0
    for i in range(len(cs) - 1):
        for j in range(n):
            sn, cn = math.sin(tq[j]), math.cos(tq[j])
            if sn < 0.05: continue                                                       # untere Haelfte steckt im Wagenkoerper
            pillar = abs(abs(cn) - 0.72) < 0.10 and sn > 0; roofq = sn > 0.69; belt = sn < 0.30
            if i in (0, 4): kind = "col" if (pillar or (sn > 0.97 and False)) else ("glass" if not belt else "col")
            elif i == 2: kind = "col"
            else: kind = "col" if (roofq or belt) else "glass"
            if i in (0, 4) and roofq and not pillar: kind = "glass"
            if kind == "glass" and open_ and i != 4: continue
            Q.append((i, j)); QC.append(col if kind == "col" else gl)
    du = np.roll(C, -1, 1) - np.roll(C, 1, 1); dv = np.gradient(C, axis=0); Nn = np.cross(du, dv); Nn /= np.maximum(np.linalg.norm(Nn, axis=2, keepdims=True), 1e-9)
    if (Nn * (C - C.reshape(-1, 3).mean(0))).sum() < 0: Nn = -Nn
    Tp, Tn, Tc = [], [], []
    for (i, j), c in zip(Q, QC):
        j1 = (j + 1) % n; q = [(i, j), (i, j1), (i + 1, j1), (i + 1, j)]
        for tri in ((0, 1, 2), (0, 2, 3)): Tp.append([C[q[k]] for k in tri]); Tn.append([Nn[q[k]] for k in tri]); Tc.append(c)
    _tris_n(g, Tp, Tn, np.array(Tc, np.float32))
    if open_:                                                                           # Innenraum: dunkle Wanne, Sitze, Insassen
        g.box((-1.20, -0.60, 0.80), (0.70, 0.60, 0.872), (0.10, 0.10, 0.11))
        for x in (0.05, -0.80): rbox(g, (x - 0.30, -0.58, 0.86), (x - 0.16, 0.58, 1.20), (0.20, 0.17, 0.15), 0.04)
        coats = ((0.30, 0.36, 0.50), (0.62, 0.34, 0.30), (0.62, 0.46, 0.20), (0.30, 0.44, 0.64)); hairs = ((0.22, 0.17, 0.12), (0.34, 0.22, 0.12), (0.30, 0.22, 0.13), (0.34, 0.25, 0.14))
        for i in range(min(people, 4)):
            sy = (0.32, -0.32, 0.30, -0.30)[i]; x = 0.02 if i < 2 else -0.82; hr = 0.105 if i < 2 else 0.095
            add(g, Geo().sphere((0, 0, 0), 1.0, coats[i], 0.0, 16, 10), tr(x, sy, 0.92) @ sc(0.13, 0.20, 0.20))
            Hd = tr(x + 0.02, sy, 1.17 if i < 2 else 1.13); add(g, Geo().sphere((0, 0, 0), 1.0, SKIN, 0.0, 20, 12), Hd @ sc(hr * 0.96, hr * 0.92, hr * 1.1)); add(g, _hair(Hd, hr, 1.0, hairs[i], "bob" if i == 1 else "kurz"))
        limb(g, (0.42, 0.32, 0.98), (0.36, 0.32, 1.02), 0.15, 0.15, (0.08, 0.08, 0.09), 14)   # Lenkrad (Fahrer links = +y)
    for sx in (-1.22, 1.28):
        for sy in (-1, 1):
            add(g, wheel(), tr(sx, sy * (hw - 0.06), 0.29)); _bogen(g, (sx, sy * (hw - 0.012), 0.29), 0.345, 0.032, dk, side=sy)
            ang = np.linspace(-0.25, math.pi + 0.25, 19); c0 = np.array([sx, sy * (hw + 0.004), 0.29])                    # dunkler Radkasten (Faecher)
            g.tris([[c0, c0 + 0.35 * np.array([math.cos(a), 0, math.sin(a)]), c0 + 0.35 * np.array([math.cos(b), 0, math.sin(b)])] for a, b in zip(ang[:-1], ang[1:])], (0.05, 0.05, 0.06))
    for sx in (-1, 1): rbox(g, (sx * 2.01 - 0.07, -0.75, 0.33), (sx * 2.01 + 0.07, 0.75, 0.445), ch, 0.03)               # Stossstangen
    rbox(g, (1.96, -0.40, 0.50), (2.055, 0.40, 0.70), (0.10, 0.10, 0.11), 0.015)                                         # Kuehlergrill
    for z in (0.55, 0.60, 0.65): g.box((2.05, -0.38, z - 0.012), (2.066, 0.38, z + 0.012), ch)
    rbox(g, (-2.10, -0.22, 0.46), (-2.07, 0.22, 0.56), (0.86, 0.84, 0.76), 0.006, 0.1)                                   # Kennzeichen hinten
    e_h, e_r = (5.0, 2.2) if lights else (0.0, 0.0)
    for sy in (-1, 1):
        add(g, Geo().sphere((0, 0, 0), 1.0, ch, 0.0, 16, 8), tr(1.97, sy * 0.56, 0.62) @ sc(0.07, 0.115, 0.115))
        add(g, Geo().sphere((0, 0, 0), 1.0, (1.0, 0.93, 0.70) if lights else (0.80, 0.80, 0.74), e_h, 16, 8), tr(2.0, sy * 0.56, 0.62) @ sc(0.065, 0.09, 0.09))
        rbox(g, (-2.075, sy * 0.60 - 0.11, 0.55), (-1.98, sy * 0.60 + 0.11, 0.69), (1.0, 0.12, 0.08) if lights else (0.50, 0.08, 0.06), 0.02, e_r)
        rbox(g, (0.52, sy * 0.80 - 0.05, 0.86), (0.58, sy * 0.80 + 0.05, 0.93), dk, 0.015)                               # Aussenspiegel
    return g

def beams(L=28.0):
    """Lichtkegel der Scheinwerfer (mit alpha um 0.12 und lit=0 zeichnen), an die Wagenfront x=2.06 ansetzen."""
    g = Geo()
    for sy in (-1, 1):
        a = np.array([2.08, sy * 0.56, 0.62])                                             # mehrere ineinanderliegende Keile: hell am Wagen, weich auslaufend
        for fl in np.linspace(1.0, 0.22, 9):
            fw = 0.35 + 0.65 * fl; P = [a, np.array([2.08 + L * fl, sy * 0.56 - 3.2 * fl * fw, 0.62 - 0.57 * fl]), np.array([2.08 + L * fl, sy * 0.56 + 3.2 * fl * fw, 0.62 - 0.57 * fl])]; g.tris([P], (0.50, 0.46, 0.35), 0.22)
    return g

def trailer(tarp=(0.34, 0.36, 0.30), load=0.55):
    """Einachsiger Haenger mit Plane. Deichsel/Kupplung bei x=+1.9 (= vorn, Fahrtrichtung +x), Ruecklichter bei x=-1.12;
    an das Autoheck setzen: put(g, trailer(), -2.1 - 1.95, 0)."""
    g = Geo(); bc = (0.30, 0.31, 0.33); rbox(g, (-1.1, -0.72, 0.42), (1.1, 0.72, 0.80), bc, 0.02)
    def rr(z, a, b, n=28, p=5.0):
        t = np.linspace(0, 2 * math.pi, n, endpoint=False); c, s_ = np.cos(t), np.sin(t); q = 2.0 / p; return np.stack([a * np.sign(c) * np.abs(c) ** q, b * np.sign(s_) * np.abs(s_) ** q, np.full(n, z)], 1)
    P = np.array([rr(0.78, 1.125, 0.745), rr(0.80 + load * 0.45, 1.10, 0.72), rr(0.80 + load * 0.86, 1.02, 0.62), rr(0.80 + load, 0.80, 0.42)]); gitter(g, P, tarp, wrap=True)
    c = P[-1].mean(0); g.tris([[c, P[-1][j], P[-1][(j + 1) % 28]] for j in range(28)], tarp)
    limb(g, (1.08, 0.45, 0.46), (1.82, 0, 0.46), 0.028, 0.028, (0.2, 0.2, 0.22), 8); limb(g, (1.08, -0.45, 0.46), (1.82, 0, 0.46), 0.028, 0.028, (0.2, 0.2, 0.22), 8); limb(g, (1.75, 0, 0.46), (1.92, 0, 0.46), 0.04, 0.04, (0.2, 0.2, 0.22), 10)
    limb(g, (1.45, 0, 0.44), (1.45, 0, 0.12), 0.02, 0.02, (0.2, 0.2, 0.22), 6)                                             # Stuetzrad-Stange
    for sy in (-1, 1):
        add(g, wheel(0.27, 0.15), tr(-0.1, sy * 0.82, 0.27)); _bogen(g, (-0.1, sy * 0.82, 0.27), 0.33, 0.035, bc, a0=0.1, a1=math.pi - 0.1, side=sy)
        P2 = np.array([[(-0.1 + math.cos(a) * 0.33, sy * (0.82 + o), 0.27 + math.sin(a) * 0.33) for o in (-0.10, 0.10)] for a in np.linspace(0.1, math.pi - 0.1, 14)]); gitter(g, P2, bc, wrap=False, out=(-0.1, sy * 0.82, 0.27))
        rbox(g, (-1.135, sy * 0.55 - 0.08, 0.49), (-1.08, sy * 0.55 + 0.08, 0.61), (1.0, 0.12, 0.08), 0.015, 1.8)
    return g

def motorbike(col=(0.5, 0.12, 0.10)):
    """Kleines Motorrad/Moped, Front nach +x (Scheinwerfer bei x = +0,55), Sitz bei x = -0,62..-0,12 auf 0,80 m."""
    g = Geo(); st = (0.2, 0.2, 0.22); ch = (0.6, 0.6, 0.62)
    for sx in (-0.68, 0.68): add(g, wheel(0.30, 0.09), tr(sx, 0, 0.30)); _bogen(g, (sx, 0, 0.30), 0.335, 0.03, col, a0=0.5 if sx > 0 else 0.3, a1=2.5 if sx > 0 else 2.9, m=6)
    limb(g, (-0.68, 0, 0.30), (0.0, 0, 0.45), 0.035, 0.045, st, 8); limb(g, (0.0, 0, 0.45), (0.30, 0, 0.74), 0.035, 0.035, st, 8); limb(g, (-0.55, 0, 0.70), (-0.68, 0, 0.30), 0.02, 0.02, st, 6)
    for sy in (-1, 1): limb(g, (0.68, sy * 0.07, 0.30), (0.42, sy * 0.07, 0.95), 0.022, 0.022, ch, 8)                       # Gabel
    add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 20, 12), tr(0.12, 0, 0.74) @ sc(0.30, 0.15, 0.13))                         # Tank
    rbox(g, (-0.62, -0.13, 0.70), (-0.12, 0.13, 0.80), (0.10, 0.10, 0.11), 0.04); rbox(g, (-0.12, -0.12, 0.30), (0.26, 0.12, 0.60), (0.35, 0.35, 0.37), 0.04)
    capsule(g, (-0.05, -0.15, 0.32), (-0.72, -0.15, 0.36), 0.035, 0.045, ch, 10)                                             # Auspuff
    limb(g, (0.42, -0.30, 0.98), (0.42, 0.30, 0.98), 0.016, 0.016, ch, 8)
    for sy in (-1, 1): capsule(g, (0.42, sy * 0.24, 0.98), (0.42, sy * 0.33, 0.98), 0.024, 0.024, (0.08, 0.08, 0.09), 8)
    add(g, Geo().sphere((0, 0, 0), 1.0, ch, 0.0, 14, 8), tr(0.47, 0, 0.86) @ sc(0.09, 0.095, 0.095)); add(g, Geo().sphere((0, 0, 0), 1.0, (1.0, 0.93, 0.70), 5.0, 14, 8), tr(0.50, 0, 0.86) @ sc(0.07, 0.078, 0.078))
    rbox(g, (-0.70, -0.04, 0.66), (-0.63, 0.04, 0.72), (1.0, 0.12, 0.08), 0.01, 1.5); return g
