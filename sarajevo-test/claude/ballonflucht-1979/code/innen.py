"""Baukasten fuer Nahszenen: Zimmer im Stil der DDR der 1970er (aufgeschnitten wie ein Puppenhaus), Moebel, Naehmaschine,
Ofen, Figuren mit Haltung (sitzen, stehen, Arme), Auto mit Haenger. Alles allgemeine Modelle – keine Portraets, keine
bestimmten Fabrikate. Masse in Metern; Modelle stehen im Ursprung, Blick/Front nach +x; versetzen mit put() oder place()."""
import math
import numpy as np
from drei import Geo

SKIN = (0.82, 0.64, 0.52)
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

def add(g, sub, M=None):
    """Teilnetz mit Matrix M in g einfuegen."""
    d = sub.data() if isinstance(sub, Geo) else sub
    if len(d) == 0: return g
    P = d[:, :3]; N = d[:, 3:6]
    if M is not None:
        A = M[:3, :3]; P = P @ A.T + M[:3, 3]; N = N @ np.linalg.inv(A); N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    g.p.append(P.astype(np.float32)); g.n.append(N.astype(np.float32)); g.c.append(d[:, 6:9]); g.e.append(d[:, 9]); return g

def put(g, sub, x, y, z=0.0, ang=0.0, s=1.0):
    return add(g, sub, place(x, y, z, ang, s))

def limb(g, p0, p1, r0, r1, col, seg=10, emi=0.0):
    """Kegelstumpf von p0 nach p1."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); v = p1 - p0; L = float(np.linalg.norm(v))
    if L < 1e-6: return
    sub = Geo().revolve([(r0, 0.0), (r1, L)], seg, col, emi, cap=True) if "cap" in Geo.revolve.__code__.co_varnames else Geo().revolve([(0.0, 0.0), (r0, 0.0), (r1, L), (0.0, L)], seg, col, emi)
    z = v / L; a = np.array([0, 1.0, 0]) if abs(z[1]) < 0.9 else np.array([1.0, 0, 0]); x = np.cross(a, z); x /= np.linalg.norm(x); y = np.cross(z, x)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, p0; add(g, sub, M)

# ------------------------------------------------------------------------------------------------ Figuren
def figur(h=1.75, coat=(0.36, 0.38, 0.46), legs=(0.20, 0.20, 0.24), hair=(0.25, 0.20, 0.14), skirt=0, sit=False, seat=0.46,
          arms=((0.08, 0.15), (0.08, 0.15)), lean=0.0, nod=0.0, turn=0.0, spread=0.0, long_hair=None, kneel=False, step=0.0):
    """Figur im Ursprung, Blick nach +x, Fuesse auf z=0.
    arms: je Arm (links = +y, rechts = -y) (Schulterwinkel, Ellbogenbeuge) im Bogenmass; 0 = haengt, 1.57 = waagrecht nach vorn.
    lean = Rumpf nach vorn geneigt, nod = Kopf gesenkt, turn = Kopf gedreht (+ = nach links), spread = Arme seitlich abgespreizt,
    sit: sitzt auf Hoehe seat (Oberschenkel waagrecht nach vorn); kneel: kniet; step = Schrittweite (gehend, -1..1)."""
    s = h / 1.75; g = Geo(); dark = tuple(c * 0.72 for c in coat); long_hair = skirt if long_hair is None else long_hair
    hip_z = (seat + 0.09 * s) if sit else (0.50 * s if kneel else 0.88 * s)
    for side in (-1, 1):
        hy = side * 0.105 * s; hipp = np.array([0.0, hy, hip_z])
        if sit:
            knee = hipp + np.array([0.43 * s, 0, -0.02 * s]); foot = np.array([knee[0] + 0.03 * s, hy, 0.07 * s])
        elif kneel:
            knee = np.array([0.30 * s, hy, 0.06 * s]) if side > 0 else np.array([0.16 * s, hy, 0.46 * s]); foot = np.array([-0.12 * s, hy, 0.06 * s]) if side > 0 else np.array([0.20 * s, hy, 0.07 * s])
        else:
            a = side * step * 0.38; knee = hipp + np.array([math.sin(a) * 0.42 * s, 0, -math.cos(a) * 0.42 * s]); foot = knee + np.array([math.sin(a * 0.5 - (0.25 * abs(step) if side * step < 0 else 0)) * 0.42 * s, 0, 0]); foot[2] = 0.07 * s + (0.06 * s * abs(step) if side * step < 0 else 0)
        limb(g, hipp, knee, 0.098 * s, 0.078 * s, legs); limb(g, knee, foot, 0.078 * s, 0.062 * s, legs); g.sphere(tuple(knee), 0.078 * s, legs, 0.0, 8, 6)
        sh = Geo().sphere((0, 0, 0), 1.0, (0.09, 0.08, 0.08), 0.0, 8, 6); add(g, sh, tr(foot[0] + 0.05 * s, hy, foot[2] - 0.02 * s) @ sc(0.14 * s, 0.065 * s, 0.055 * s))
    T = tr(0, 0, hip_z) @ ry(lean)                                                    # Rumpf (im Hueftgelenk geneigt)
    body = Geo()
    if skirt and not sit: body.revolve([(0.25 * s, -0.40 * s), (0.235 * s, -0.26 * s), (0.20 * s, 0.06 * s)], 16, dark)
    if skirt and sit: add(g, Geo().box((-0.05 * s, -0.20 * s, hip_z - 0.10 * s), (0.42 * s, 0.20 * s, hip_z + 0.07 * s), dark))
    body.revolve([(0.0, -0.10 * s), (0.17 * s, -0.09 * s), (0.19 * s, -0.02 * s), (0.185 * s, 0.10 * s), (0.20 * s, 0.28 * s), (0.225 * s, 0.46 * s), (0.215 * s, 0.53 * s), (0.15 * s, 0.585 * s), (0.075 * s, 0.62 * s)], 16, coat)
    body.revolve([(0.085 * s, 0.59 * s), (0.092 * s, 0.635 * s), (0.07 * s, 0.655 * s)], 12, dark)
    body.revolve([(0.052 * s, 0.59 * s), (0.050 * s, 0.70 * s)], 10, tuple(c * 0.92 for c in SKIN))
    add(g, body, T @ sc(0.66, 1, 1))
    hands = []
    for k, side in enumerate((1, -1)):
        sp, eb = arms[k]; sh_ = np.array([0.0, side * 0.245 * s, 0.50 * s]); out = side * spread
        d1 = np.array([math.sin(sp), out * 0.6, -math.cos(sp)]); d1 /= np.linalg.norm(d1); d2 = np.array([math.sin(sp + eb), out * 0.2, -math.cos(sp + eb)]); d2 /= np.linalg.norm(d2)
        el = sh_ + d1 * 0.30 * s; ha = el + d2 * 0.27 * s; arm = Geo()
        limb(arm, sh_, el, 0.066 * s, 0.054 * s, dark); limb(arm, el, ha, 0.054 * s, 0.042 * s, dark); arm.sphere(tuple(el), 0.054 * s, dark, 0.0, 8, 6); arm.sphere(tuple(sh_), 0.068 * s, dark, 0.0, 8, 6)
        arm.sphere(tuple(ha + d2 * 0.03 * s), 0.047 * s, SKIN, 0.0, 8, 6); add(g, arm, T)
        hands.append((T @ np.append(ha + d2 * 0.05 * s, 1.0))[:3])
    hr = 0.108 * s + 0.014; Hd = T @ tr(0, 0, 0.785 * s) @ rz(turn) @ ry(nod)
    add(g, Geo().sphere((0, 0, 0), 1.0, SKIN, 0.0, 16, 10), Hd @ sc(hr * 0.96, hr * 0.92, hr * 1.12))
    cap = Geo().sphere((0, 0, 0), 1.0, hair, 0.0, 16, 10); d = cap.data(); keep = ~((d[:, 0] > 0.25) & (d[:, 2] < 0.30)); tri = keep.reshape(-1, 3).all(1); d = d[np.repeat(tri, 3)]
    add(g, d, Hd @ tr(-0.016 * s, 0, 0.012 * s) @ sc(hr * 1.10, hr * 1.06, hr * 1.22))
    if long_hair: add(g, Geo().sphere((0, 0, 0), 1.0, hair, 0.0, 12, 8), Hd @ tr(-0.07 * s, 0, -0.10 * s) @ sc(hr * 0.62, hr * 1.02, hr * 1.25))
    add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * 0.9 for c in SKIN), 0.0, 6, 4), Hd @ tr(hr * 0.95, 0, -0.01 * s) @ sc(0.02 * s, 0.016 * s, 0.024 * s))     # Nase
    g.hands = hands; g.head = (Hd @ np.array([0, 0, 0, 1.0]))[:3]
    return g

# Besetzung (allgemeine Figuren; Groessen und Farben wie in modelle.PEOPLE): Schluessel -> Argumente fuer figur()
CAST = dict(peter=dict(h=1.80, coat=(0.30, 0.36, 0.50), legs=(0.16, 0.17, 0.22), hair=(0.22, 0.17, 0.12)),
            doris=dict(h=1.66, coat=(0.62, 0.34, 0.30), legs=(0.20, 0.18, 0.20), hair=(0.34, 0.22, 0.12), skirt=1),
            guenter=dict(h=1.76, coat=(0.34, 0.44, 0.34), legs=(0.20, 0.20, 0.22), hair=(0.16, 0.13, 0.10)),
            petra=dict(h=1.64, coat=(0.66, 0.56, 0.30), legs=(0.20, 0.18, 0.20), hair=(0.20, 0.14, 0.10), skirt=1),
            frank=dict(h=1.62, coat=(0.62, 0.46, 0.20), legs=(0.18, 0.20, 0.30), hair=(0.30, 0.22, 0.13)),
            andreas=dict(h=1.36, coat=(0.30, 0.44, 0.64), legs=(0.18, 0.18, 0.24), hair=(0.34, 0.25, 0.14)),
            sohn=dict(h=1.08, coat=(0.74, 0.34, 0.30), legs=(0.18, 0.20, 0.30), hair=(0.40, 0.30, 0.16)),
            baby=dict(h=0.80, coat=(0.80, 0.78, 0.66), legs=(0.70, 0.68, 0.58), hair=(0.45, 0.35, 0.20)))

def cast(key, **kw):
    a = dict(CAST[key]); a.update(kw); return figur(**a)

# ------------------------------------------------------------------------------------------------ Zimmer
def room(w=5.2, d=4.2, h=2.55, wall=(0.62, 0.56, 0.42), floor=(0.36, 0.25, 0.16), open_=("s", "e"), pattern=(0.52, 0.44, 0.28), window=None, door=None, base=0.35):
    """Zimmer von (0,0) bis (w,d). open_: weggelassene Waende ('s' = y=0, 'n' = y=d, 'w' = x=0, 'e' = x=w) fuer den Einblick.
    pattern = Tapetenmuster (Rauten) oder None. window = (wand, mitte, breite) mit Vorhang und Nachtblau; door = (wand, mitte)."""
    g = Geo(); t = 0.12
    g.box((-t, -t, -base), (w + t, d + t, 0.0), (0.16, 0.15, 0.15))
    for i in range(int(w / 0.14) + 1):                                             # Dielen
        x0 = i * 0.14; g.box((x0, 0, 0.0), (min(x0 + 0.13, w), d, 0.012), tuple(c * (0.9 + 0.2 * ((i * 7) % 5) / 5) for c in floor))
    def wallq(side):
        if side == "n": P0, U, n_ = np.array([0, d, 0.0]), np.array([1.0, 0, 0]), np.array([0, -1.0, 0]); L = w
        elif side == "s": P0, U, n_ = np.array([w, 0, 0.0]), np.array([-1.0, 0, 0]), np.array([0, 1.0, 0]); L = w
        elif side == "w": P0, U, n_ = np.array([0, 0, 0.0]), np.array([0, 1.0, 0]), np.array([1.0, 0, 0]); L = d
        else: P0, U, n_ = np.array([w, d, 0.0]), np.array([0, -1.0, 0]), np.array([-1.0, 0, 0]); L = d
        return P0, U, n_, L
    for side in "nswe":
        if side in open_: continue
        P0, U, n_, L = wallq(side); Z = np.array([0, 0, 1.0])
        def rect(u0, u1, z0, z1, col, off=0.0, emi=0.0):
            a = P0 + U * u0 + n_ * off; b = P0 + U * u1 + n_ * off; g.quads([[a + Z * z0, b + Z * z0, b + Z * z1, a + Z * z1]], col, emi)
        rect(0, L, 0, h, wall); g.box(tuple(np.minimum(P0, P0 + U * L) - np.abs(n_) * t + np.array([0, 0, 0.0])), tuple(np.maximum(P0, P0 + U * L) + np.array([0, 0, h])), tuple(c * 0.55 for c in wall)) if False else None
        rect(0, L, 0, 0.09, WOOD_D, 0.012)
        if pattern is not None:
            for i in range(int(L / 0.36)):
                for j in range(int((h - 0.3) / 0.36)):
                    u = 0.18 + i * 0.36 + (0.18 if j % 2 else 0); z = 0.34 + j * 0.36
                    if u > L - 0.1: continue
                    a = P0 + U * u + n_ * 0.006; g.quads([[a + Z * (z - 0.07), a + U * 0.05 + Z * z, a + Z * (z + 0.07), a - U * 0.05 + Z * z]], pattern)
        if window and window[0] == side:
            c, ww = window[1], window[2]; rect(c - ww / 2 - 0.06, c + ww / 2 + 0.06, 0.84, 2.12, (0.82, 0.80, 0.74), 0.014); rect(c - ww / 2, c + ww / 2, 0.90, 2.06, (0.05, 0.08, 0.16), 0.02, 0.15)
            rect(c - 0.02, c + 0.02, 0.90, 2.06, (0.82, 0.80, 0.74), 0.03); rect(c - ww / 2, c + ww / 2, 1.50, 1.54, (0.82, 0.80, 0.74), 0.03)
            for k in (-1, 1):
                for f in range(5):
                    u0 = c + k * (ww / 2 + 0.16) - 0.16 + f * 0.064; rect(u0, u0 + 0.066, 0.70, 2.22, tuple(x * (0.85 + 0.25 * (f % 2)) for x in (0.70, 0.52, 0.22)), 0.05 + 0.02 * (f % 2))
            rect(c - ww / 2 - 0.4, c + ww / 2 + 0.4, 2.22, 2.27, WOOD_D, 0.08)
        if door and door[0] == side:
            c = door[1]; rect(c - 0.50, c + 0.50, 0, 2.06, WOOD_D, 0.012); rect(c - 0.43, c + 0.43, 0, 2.0, (0.70, 0.66, 0.56), 0.02); rect(c + 0.30, c + 0.36, 0.98, 1.04, (0.25, 0.25, 0.27), 0.04)
    return g

def table(w=1.4, d=0.85, h=0.74, col=WOOD, cloth=None):
    g = Geo(); g.box((-w / 2, -d / 2, h - 0.04), (w / 2, d / 2, h), col)
    for sx in (-1, 1):
        for sy in (-1, 1): g.box((sx * (w / 2 - 0.08) - 0.03, sy * (d / 2 - 0.08) - 0.03, 0), (sx * (w / 2 - 0.08) + 0.03, sy * (d / 2 - 0.08) + 0.03, h - 0.04), tuple(c * 0.8 for c in col))
    if cloth: g.box((-w / 2 - 0.03, -d / 2 - 0.03, h), (w / 2 + 0.03, d / 2 + 0.03, h + 0.008), cloth); g.box((-w / 2 - 0.035, -d / 2 - 0.035, h - 0.16), (w / 2 + 0.035, -d / 2 - 0.03, h), cloth); g.box((-w / 2 - 0.035, d / 2 + 0.03, h - 0.16), (w / 2 + 0.035, d / 2 + 0.035, h), cloth)
    return g

def chair(col=WOOD_L, seat=0.46):
    g = Geo(); g.box((-0.21, -0.21, seat - 0.04), (0.21, 0.21, seat), col)
    for sx in (-1, 1):
        for sy in (-1, 1): g.box((sx * 0.18 - 0.02, sy * 0.18 - 0.02, 0), (sx * 0.18 + 0.02, sy * 0.18 + 0.02, seat - 0.04 if sx > 0 else 0.92), tuple(c * 0.8 for c in col))
    g.box((-0.205, -0.20, 0.66), (-0.165, 0.20, 0.90), col); return g

def sofa(w=1.9, col=OLIVE):
    g = Geo(); dk = tuple(c * 0.75 for c in col)
    g.box((-0.42, -w / 2, 0.10), (0.40, w / 2, 0.42), col); g.box((-0.48, -w / 2, 0.10), (-0.28, w / 2, 0.86), dk)
    for sy in (-1, 1): g.box((-0.48, sy * w / 2 - (0.16 if sy > 0 else 0), 0.10), (0.40, sy * w / 2 + (0.16 if sy < 0 else 0), 0.60), dk)
    n = max(2, int(w / 0.62))
    for i in range(n): y0 = -w / 2 + 0.03 + i * (w - 0.06) / n; g.box((-0.26, y0, 0.42), (0.40, y0 + (w - 0.06) / n - 0.03, 0.47), tuple(c * 1.08 for c in col))
    for sx in (-0.40, 0.32):
        for sy in (-1, 1): g.box((sx, sy * (w / 2 - 0.1) - 0.03, 0), (sx + 0.06, sy * (w / 2 - 0.1) + 0.03, 0.10), WOOD_D)
    return g

def armchair(col=ORANGE):
    return sofa(0.78, col)

def wall_unit(w=3.2, h=1.9, tv=True, col=WOOD):
    """Schrankwand mit Faechern, Buechern, Glaesern und Fernseher; Rueckseite bei x=0, Front nach +x."""
    g = Geo(); dk = tuple(c * 0.7 for c in col); dep = 0.42; n = max(3, int(round(w / 0.8))); cw = w / n; rng = np.random.default_rng(5)
    g.box((0, -w / 2, 0), (0.03, w / 2, h), dk); g.box((0, -w / 2, 0), (dep, w / 2, 0.08), dk); g.box((0, -w / 2, h - 0.03), (dep, w / 2, h), col)
    for i in range(n + 1): y = -w / 2 + i * cw; g.box((0, y - 0.015, 0), (dep, y + 0.015, h), col)
    for i in range(n):
        y0 = -w / 2 + i * cw + 0.015; y1 = y0 + cw - 0.03
        g.box((dep - 0.02, y0, 0.08), (dep, y1, 0.66), col); g.box((dep, (y0 + y1) / 2 - 0.05, 0.36), (dep + 0.015, (y0 + y1) / 2 + 0.05, 0.38), (0.75, 0.70, 0.5))
        for z in (0.66, 1.10, 1.50): g.box((0, y0, z - 0.012), (dep, y1, z + 0.012), col)
        if tv and i == n // 2:
            g.box((0.06, y0 + 0.06, 0.70), (0.40, y1 - 0.06, 1.08), (0.20, 0.17, 0.14)); g.box((0.40, y0 + 0.10, 0.74), (0.405, y1 - 0.20, 1.04), (0.55, 0.66, 0.80), 0.9); g.box((0.40, y1 - 0.17, 0.80), (0.41, y1 - 0.09, 0.84), (0.6, 0.6, 0.6))
        else:
            for z in (0.68, 1.12, 1.52):
                kind = rng.integers(3); y = y0 + 0.03
                if z > 1.5 and h - z < 0.3: continue
                while y < y1 - 0.06 and kind < 2:
                    bw = rng.uniform(0.025, 0.05); bh = rng.uniform(0.20, 0.30); g.box((0.10, y, z), (0.32, y + bw, z + bh), tuple(rng.uniform(0.25, 0.75, 3) * np.array((1.0, 0.8, 0.6)))); y += bw + 0.004
                    if rng.uniform() < 0.12: y += 0.12
                if kind == 2:
                    for k in range(3): g.revolve([(0.0, 0.0), (0.035, 0.0), (0.04, 0.11), (0.0, 0.11)], 8, (0.75, 0.82, 0.85), 0.15, center=(0.22, y0 + 0.12 + k * 0.14, z))
    return g

def lamp_ceiling(z=2.55, col=(1.0, 0.72, 0.36), drop=0.55):
    g = Geo(); g.box((-0.008, -0.008, z - drop), (0.008, 0.008, z), (0.15, 0.15, 0.15)); g.revolve([(0.05, z - drop), (0.24, z - drop - 0.20), (0.22, z - drop - 0.21), (0.04, z - drop - 0.02)], 16, col, 0.9)
    g.sphere((0, 0, z - drop - 0.14), 0.06, (1.0, 0.92, 0.7), 4.0, 8, 6); return g

def lamp_floor(col=(1.0, 0.74, 0.40)):
    g = Geo(); g.revolve([(0.0, 0.0), (0.16, 0.0), (0.14, 0.03), (0.015, 0.04), (0.015, 1.35)], 12, (0.3, 0.25, 0.2)); g.revolve([(0.22, 1.30), (0.13, 1.62)], 16, col, 0.9); g.sphere((0, 0, 1.44), 0.06, (1.0, 0.92, 0.7), 4.0, 8, 6); return g

def rug(w=2.4, d=1.6, col=(0.50, 0.22, 0.16)):
    g = Geo(); g.box((-w / 2, -d / 2, 0.012), (w / 2, d / 2, 0.022), col); g.box((-w / 2 + 0.15, -d / 2 + 0.15, 0.022), (w / 2 - 0.15, d / 2 - 0.15, 0.026), tuple(c * 1.25 for c in col))
    g.box((-w / 2 + 0.4, -d / 2 + 0.4, 0.026), (w / 2 - 0.4, d / 2 - 0.4, 0.029), (0.66, 0.52, 0.30)); return g

def stove():
    """Kachelofen mit offener Feuertuer (Front nach +x)."""
    g = Geo(); til = (0.36, 0.42, 0.32)
    g.box((-0.35, -0.45, 0), (0.35, 0.45, 0.12), (0.2, 0.2, 0.2)); g.box((-0.33, -0.42, 0.12), (0.33, 0.42, 1.55), til); g.box((-0.36, -0.45, 1.55), (0.36, 0.45, 1.62), tuple(c * 0.8 for c in til)); g.box((-0.28, -0.36, 1.62), (0.28, 0.36, 1.95), til)
    for z in np.arange(0.36, 1.5, 0.24): g.box((0.33, -0.42, z), (0.336, 0.42, z + 0.012), tuple(c * 0.6 for c in til))
    for y in np.arange(-0.21, 0.3, 0.21): g.box((0.33, y, 0.12), (0.336, y + 0.012, 1.55), tuple(c * 0.6 for c in til))
    g.box((0.33, -0.16, 0.30), (0.345, 0.16, 0.56), (0.08, 0.07, 0.07)); g.box((0.335, -0.13, 0.33), (0.35, 0.13, 0.53), (1.0, 0.50, 0.12), 2.5)
    g.box((0.34, 0.16, 0.30), (0.56, 0.18, 0.56), (0.14, 0.13, 0.13)); g.revolve([(0.07, 1.95), (0.07, 2.55)], 10, (0.2, 0.2, 0.22), center=(-0.1, 0, 0)); return g

def sewing_machine():
    """Alte Naehmaschine mit Handrad (auf einen Tisch stellen: z = Tischhoehe)."""
    g = Geo(); bl = (0.07, 0.07, 0.08); gold = (0.75, 0.58, 0.22)
    g.box((-0.20, -0.09, 0), (0.20, 0.09, 0.03), bl); g.box((0.10, -0.06, 0.03), (0.19, 0.06, 0.26), bl); g.box((-0.19, -0.045, 0.19), (0.19, 0.045, 0.27), bl); g.box((-0.19, -0.04, 0.09), (-0.12, 0.04, 0.27), bl)
    g.box((-0.158, -0.004, 0.035), (-0.152, 0.004, 0.10), (0.8, 0.8, 0.82), 0.3); g.box((-0.17, -0.02, 0.03), (-0.14, 0.02, 0.036), (0.7, 0.7, 0.72))
    wheel = Geo().revolve([(0.0, -0.015), (0.075, -0.015), (0.075, 0.015), (0.0, 0.015)], 16, (0.5, 0.5, 0.52)); add(g, wheel, tr(0.215, 0, 0.21) @ ry(math.pi / 2))
    g.box((-0.10, -0.046, 0.215), (0.08, -0.045, 0.245), gold, 0.2); g.revolve([(0.012, 0.27), (0.012, 0.33)], 6, (0.8, 0.8, 0.8), center=(0.02, 0, 0)); g.revolve([(0.022, 0.30), (0.022, 0.34)], 8, (0.85, 0.80, 0.70), center=(0.02, 0, 0)); return g

def cloth(w=3.0, d=1.2, col=(0.70, 0.66, 0.56), amp=0.05, seed=1, nx=26, ny=12, stripes=None):
    """Stoffbahn mit Falten, liegt von x=0..w, y=-d/2..d/2 auf z=0 (stripes = Liste von Farben laengs)."""
    rng = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(0, w, nx), np.linspace(-d / 2, d / 2, ny))
    Z = amp * (np.sin(X * 5.1 + rng.uniform(0, 6)) * np.cos(Y * 4.3 + rng.uniform(0, 6)) + 0.6 * np.sin(X * 11.0 + Y * 6.0)) + amp * 1.6
    P = np.stack([X, Y, Z], -1); g = Geo()
    for j in range(ny - 1):
        c = col if stripes is None else stripes[j % len(stripes)]
        Q = np.stack([P[j, :-1], P[j, 1:], P[j + 1, 1:], P[j + 1, :-1]], 1); g.quads(Q, c)
    return g

def book(col=(0.45, 0.20, 0.16), w=0.16, d=0.23, t=0.035, open_=False):
    g = Geo()
    if not open_: g.box((-w / 2, -d / 2, 0), (w / 2, d / 2, t), col); g.box((-w / 2 + 0.006, -d / 2 + 0.004, 0.004), (w / 2 + 0.002, d / 2 - 0.004, t - 0.004), (0.86, 0.83, 0.74))
    else:
        g.box((-w, -d / 2, 0), (w, d / 2, 0.012), col)
        for k in (-1, 1): g.quads([[(0, -d / 2 + 0.006, 0.03), (k * (w - 0.008), -d / 2 + 0.006, 0.016), (k * (w - 0.008), d / 2 - 0.006, 0.016), (0, d / 2 - 0.006, 0.03)][::k]], (0.90, 0.87, 0.78), 0.12)
    return g

def paper(w=0.21, d=0.30, col=(0.90, 0.88, 0.80), emi=0.15):
    return Geo().box((-w / 2, -d / 2, 0), (w / 2, d / 2, 0.003), col, emi)

def plate_set():
    g = Geo(); g.revolve([(0.0, 0.0), (0.11, 0.0), (0.13, 0.018), (0.0, 0.012)], 14, (0.88, 0.86, 0.80)); g.revolve([(0.0, 0.0), (0.035, 0.0), (0.04, 0.09), (0.0, 0.085)], 10, (0.80, 0.84, 0.86), 0.1, center=(0.10, 0.17, 0)); return g

def bottle(col=(0.25, 0.40, 0.22)):
    return Geo().revolve([(0.0, 0.0), (0.035, 0.0), (0.035, 0.17), (0.013, 0.23), (0.013, 0.29), (0.0, 0.29)], 10, col, 0.1)

def crate(w=0.6, d=0.4, h=0.35, col=WOOD_L):
    g = Geo(); g.box((-w / 2, -d / 2, 0), (w / 2, d / 2, h), col)
    for z in (0.08, h - 0.08): g.box((-w / 2 - 0.006, -d / 2 - 0.006, z - 0.03), (w / 2 + 0.006, d / 2 + 0.006, z + 0.03), tuple(c * 0.7 for c in col))
    return g

def gas_bottle(h=1.0, col=(0.62, 0.20, 0.14)):
    g = Geo(); r = 0.15; g.revolve([(0.0, 0.0), (r, 0.0), (r, h * 0.82), (r * 0.7, h * 0.92), (0.04, h * 0.95), (0.04, h), (0.0, h)], 14, col); g.revolve([(r + 0.01, 0.02), (r + 0.01, 0.06)], 14, (0.2, 0.2, 0.2)); return g

# ------------------------------------------------------------------------------------------------ Haus von aussen
def house(w=9.0, d=8.0, h=5.6, col=(0.56, 0.52, 0.44), roof=(0.30, 0.17, 0.14), lit=((0, 0), (1, 1)), garage=False):
    """Einfamilienhaus (Front nach -y). lit = erleuchtete Fenster als (Spalte, Geschoss)."""
    g = Geo(); g.box((-w / 2, -d / 2, 0), (w / 2, d / 2, h), col); r = h + w * 0.40
    P = np.array([[-w / 2 - 0.3, -d / 2 - 0.3, h], [w / 2 + 0.3, -d / 2 - 0.3, h], [w / 2 + 0.3, d / 2 + 0.3, h], [-w / 2 - 0.3, d / 2 + 0.3, h], [0, -d / 2 - 0.3, r], [0, d / 2 + 0.3, r]])
    g.quads([P[[0, 4, 5, 3]], P[[1, 2, 5, 4]]], roof); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], tuple(c * 0.9 for c in col))
    g.box((w / 4 - 0.3, -0.3, h + 1.0), (w / 4 + 0.3, 0.3, r + 0.5), (0.36, 0.24, 0.20))
    for fl in range(2):
        for c in range(3):
            x = -w / 2 + (c + 0.5) * w / 3; z = 1.0 + fl * 2.7
            if fl == 0 and c == 1: g.box((x - 0.5, -d / 2 - 0.05, 0), (x + 0.5, -d / 2, 2.1), WOOD_D); continue
            on = (c, fl) in lit; g.box((x - 0.62, -d / 2 - 0.04, z - 0.06), (x + 0.62, -d / 2, z + 1.36), (0.80, 0.78, 0.72))
            g.box((x - 0.55, -d / 2 - 0.06, z), (x + 0.55, -d / 2 - 0.04, z + 1.3), (1.0, 0.78, 0.44) if on else (0.05, 0.07, 0.11), 1.6 if on else 0.0); g.box((x - 0.02, -d / 2 - 0.07, z), (x + 0.02, -d / 2 - 0.05, z + 1.3), (0.80, 0.78, 0.72))
    g.box((-0.02, -d / 2 - 0.06, h + 0.9), (0.9 - 0.02, -d / 2 - 0.04, h + 1.9), (0.05, 0.07, 0.11))                    # Dachfenster im Giebel
    if garage: g.box((w / 2, -d / 2 + 1.0, 0), (w / 2 + 3.4, d / 2 - 1.0, 2.5), tuple(c * 0.85 for c in col)); g.box((w / 2 + 0.3, -d / 2 + 0.94, 0), (w / 2 + 3.1, -d / 2 + 1.0, 2.1), WOOD_D)
    return g

# ------------------------------------------------------------------------------------------------ Auto, Haenger
def wheel(r=0.29, wd=0.17):
    g = Geo(); sub = Geo().revolve([(0.0, -wd / 2), (r, -wd / 2), (r, wd / 2), (0.0, wd / 2)], 14, (0.06, 0.06, 0.07)); sub.revolve([(0.0, wd / 2), (r * 0.55, wd / 2 + 0.01), (0.0, wd / 2 + 0.012)], 10, (0.62, 0.62, 0.64))
    sub.revolve([(0.0, -wd / 2 - 0.012), (r * 0.55, -wd / 2 - 0.01), (0.0, -wd / 2)], 10, (0.62, 0.62, 0.64)); add(g, sub, rx(math.pi / 2)); return g

def car(col=(0.36, 0.52, 0.62), lights=True, people=2):
    """Kleine Limousine der 1970er (allgemeines Modell, kein bestimmtes Fabrikat); Front nach +x, Raeder auf z=0."""
    g = Geo(); L, Wd = 4.1, 1.56; dk = tuple(c * 0.75 for c in col); gl = (0.10, 0.14, 0.20)
    def hull(xs, z0, z1, w0, w1, c, emi=0.0):
        x0, x1 = xs; P = np.array([[x0, -w0 / 2, z0], [x1, -w0 / 2, z0], [x1, w0 / 2, z0], [x0, w0 / 2, z0], [x0 + (x1 - x0) * 0.0, -w1 / 2, z1], [x1, -w1 / 2, z1], [x1, w1 / 2, z1], [x0, w1 / 2, z1]])
        g.quads([P[[0, 1, 5, 4]], P[[1, 2, 6, 5]], P[[2, 3, 7, 6]], P[[3, 0, 4, 7]], P[[4, 5, 6, 7]], P[[3, 2, 1, 0]]], c, emi)
    hull((-L / 2, L / 2), 0.26, 0.86, Wd, Wd - 0.06, col)                                   # Unterbau
    hull((L / 2 - 0.02, L / 2 + 0.06), 0.30, 0.50, Wd - 0.1, Wd - 0.1, (0.7, 0.7, 0.72)); hull((-L / 2 - 0.06, -L / 2 + 0.02), 0.30, 0.50, Wd - 0.1, Wd - 0.1, (0.7, 0.7, 0.72))
    # Kabine: Trapez, Glas rundum
    x0, x1, xt0, xt1 = -1.25, 0.72, -0.95, 0.38; z0, z1 = 0.86, 1.40; w0, w1 = Wd - 0.08, Wd - 0.34
    P = np.array([[x0, -w0 / 2, z0], [x1, -w0 / 2, z0], [x1, w0 / 2, z0], [x0, w0 / 2, z0], [xt0, -w1 / 2, z1], [xt1, -w1 / 2, z1], [xt1, w1 / 2, z1], [xt0, w1 / 2, z1]])
    g.quads([P[[0, 1, 5, 4]], P[[1, 2, 6, 5]], P[[2, 3, 7, 6]], P[[3, 0, 4, 7]]], gl, 0.05); g.quads([P[[4, 5, 6, 7]]], col)
    for a, b in ((0, 4), (1, 5), (2, 6), (3, 7)): limb(g, P[a], P[b], 0.035, 0.035, dk, 6)
    for sy in (-1, 1): limb(g, (-0.22, sy * w0 / 2, z0), (-0.26, sy * w1 / 2, z1), 0.03, 0.03, dk, 6)
    for i in range(people):                                                               # Koepfe hinter dem Glas
        sy = (0.34, -0.34, 0.30, -0.30)[i]; x = 0.0 if i < 2 else -0.75; g.sphere((x, sy, 1.20), 0.11, SKIN, 0.0, 10, 6); g.box((x - 0.14, sy - 0.2, 0.86), (x + 0.10, sy + 0.2, 1.08), (0.30, 0.32, 0.40))
    for sx in (-1.22, 1.28):
        for sy in (-1, 1): add(g, wheel(), tr(sx, sy * (Wd / 2 - 0.06), 0.29))
    if lights:
        for sy in (-1, 1):
            g.sphere((L / 2 + 0.01, sy * 0.56, 0.62), 0.09, (1.0, 0.93, 0.70), 5.0, 8, 6); g.box((-L / 2 - 0.02, sy * 0.60 - 0.09, 0.56), (-L / 2, sy * 0.60 + 0.09, 0.68), (1.0, 0.12, 0.08), 2.2)
    return g

def beams(L=28.0):
    """Lichtkegel der Scheinwerfer (mit alpha um 0.12 und lit=0 zeichnen), an die Wagenfront x=2.06 ansetzen."""
    g = Geo()
    for sy in (-1, 1):
        a = np.array([2.08, sy * 0.56, 0.62]); P = [a, np.array([2.08 + L, sy * 0.56 - 3.2, 0.05]), np.array([2.08 + L, sy * 0.56 + 3.2, 0.05])]; g.tris([P], (1.0, 0.92, 0.70), 1.0)
    return g

def trailer(tarp=(0.34, 0.36, 0.30), load=0.55):
    """Einachsiger Haenger mit Plane (Kupplung bei x=+1.9; an das Autoheck x=-2.1 setzen)."""
    g = Geo(); g.box((-1.1, -0.72, 0.42), (1.1, 0.72, 0.80), (0.30, 0.31, 0.33)); P = np.array([[-1.12, -0.74, 0.80], [1.12, -0.74, 0.80], [1.12, 0.74, 0.80], [-1.12, 0.74, 0.80], [-0.9, -0.5, 0.80 + load], [0.9, -0.5, 0.80 + load], [0.9, 0.5, 0.80 + load], [-0.9, 0.5, 0.80 + load]])
    g.quads([P[[0, 1, 5, 4]], P[[1, 2, 6, 5]], P[[2, 3, 7, 6]], P[[3, 0, 4, 7]], P[[4, 5, 6, 7]]], tarp)
    limb(g, (1.1, 0, 0.46), (1.9, 0, 0.46), 0.03, 0.03, (0.2, 0.2, 0.22), 6)
    for sy in (-1, 1): add(g, wheel(0.27, 0.15), tr(-0.1, sy * 0.80, 0.27)); g.box((-1.12, sy * 0.55 - 0.07, 0.50), (-1.10, sy * 0.55 + 0.07, 0.60), (1.0, 0.12, 0.08), 1.8)
    return g

def motorbike(col=(0.5, 0.12, 0.10)):
    g = Geo()
    for sx in (-0.68, 0.68): add(g, wheel(0.30, 0.09), tr(sx, 0, 0.30))
    limb(g, (-0.68, 0, 0.30), (0.0, 0, 0.45), 0.04, 0.05, (0.2, 0.2, 0.22), 6); limb(g, (0.68, 0, 0.30), (0.42, 0, 0.95), 0.03, 0.03, (0.6, 0.6, 0.62), 6)
    g.box((-0.15, -0.14, 0.62), (0.38, 0.14, 0.84), col); g.box((-0.62, -0.13, 0.70), (-0.12, 0.13, 0.80), (0.10, 0.10, 0.11)); g.box((-0.1, -0.12, 0.30), (0.25, 0.12, 0.60), (0.35, 0.35, 0.37))
    limb(g, (0.42, -0.30, 0.98), (0.42, 0.30, 0.98), 0.016, 0.016, (0.6, 0.6, 0.62), 6); g.sphere((0.52, 0, 0.86), 0.085, (1.0, 0.93, 0.70), 5.0, 8, 6); return g
