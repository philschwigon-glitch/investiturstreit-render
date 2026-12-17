"""Herausklettern aus dem Graben als stetiger Ablauf (Runde 12, Nutzer 5:32 / 7:25 / 9:14: „Herausklettern natuerlich und besser“).

pose(c, H, s) liefert fuer innen.figur(pose=..., reach=..., lean=0) eine Haltung im Figursystem (Blick +x, Fuesse des Startstandes auf z=0):
  0,00 steht auf dem Auftritt · 0,16 Haende auf die Sandsaecke · 0,36 rechter Fuss in die Grabenwand · 0,56 stemmt sich hoch, Oberkoerper weit vor ·
  0,76 hockt auf der Deckung · 1,00 steht oben (Hoehe H ueber dem Auftritt, 1,15 m weiter vorn).
H = Hoehe der Deckungskrone ueber dem Auftritt (im Wintergraben ~1,2–1,4 m). Danach steigt die Figur im Gehen auf den Boden davor hinab (abstieg()).
Alles stetig in c (weiche Uebergaenge zwischen den Stuetzpunkten) – keine Posenspruenge. Die Haende liegen auf der Krone, solange sie stuetzen.
ANNAHME: Ablauf und Griffe sind gestellt (ein Mann ohne Gewehr und ohne Gepaeck, ueber eine Brustwehr aus Sandsaecken)."""
import math
import numpy as np

# (c, Huefte x, Huefte z (ueber H: Wert + H*kz), kz, lean, FussL (x, z, kz), FussR (x, z, kz), Hand (x, z, kz), Hand-Gewicht)
_K = [(0.00, 0.00, 0.88, 0.0, 0.04, (0.00, 0.00, 0.0), (0.00, 0.00, 0.0), (0.10, 0.78, 0.0), 0.0),
      (0.16, 0.06, 0.85, 0.0, 0.30, (0.00, 0.00, 0.0), (0.00, 0.00, 0.0), (0.80, 0.05, 1.0), 1.0),
      (0.36, 0.18, 0.86, 0.0, 0.52, (0.00, 0.00, 0.0), (0.60, 0.70, 0.0), (0.86, 0.04, 1.0), 1.0),
      (0.56, 0.70, 0.40, 1.0, 0.80, (0.45, 0.95, 0.0), (0.88, 0.00, 1.0), (1.10, 0.03, 1.0), 1.0),
      (0.76, 1.00, 0.52, 1.0, 0.55, (0.86, 0.00, 1.0), (1.05, 0.00, 1.0), (1.40, 0.28, 1.0), 0.6),
      (1.00, 1.15, 0.88, 1.0, 0.06, (1.05, 0.00, 1.0), (1.25, 0.00, 1.0), (1.22, 0.78, 1.0), 0.0)]

def _sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def werte(c, H):
    """Interpolierte Stuetzwerte bei c: (Huefte (x, z), lean, FussL (x, z), FussR (x, z), Hand (x, z), Handgewicht)."""
    c = min(1.0, max(0.0, c))
    for a, b in zip(_K, _K[1:]):
        if c <= b[0]:
            w = _sm((c - a[0]) / (b[0] - a[0])); L = lambda p, q: p + (q - p) * w
            hx = L(a[1], b[1]); hz = L(a[2] + H * a[3], b[2] + H * b[3]); le = L(a[4], b[4])
            f = [tuple(L(p[i] + (H * p[2] if i == 1 else 0), q[i] + (H * q[2] if i == 1 else 0)) for i in (0, 1)) for p, q in ((a[5], b[5]), (a[6], b[6]))]
            hd = (L(a[7][0], b[7][0]), L(a[7][1] + H * a[7][2], b[7][1] + H * b[7][2])); return (hx, hz), le, f[0], f[1], hd, L(a[8], b[8])
    return werte(1.0, H)

def pose(c, H, s=1.0):
    """-> (pose-dict fuer innen.figur, lean, reach). Die Figur steht im Ursprung (Auftritt), Blick +x."""
    (hx, hz), le, fl, fr, hd, gw = werte(c, H)
    w = np.array((hx * s, 0.0, hz * s)); P = dict(wur=w, huefte=[w + (0, 0.10 * s, 0), w + (0, -0.10 * s, 0)], fuss=[], pol=[], pitch=[0.0, 0.0])
    for (fx, fz), sd in ((fl, 1), (fr, -1)):
        P["fuss"].append(np.array((fx * s, sd * 0.10 * s, fz * s + 0.07 * s))); P["pol"].append(np.array((1.0, 0.0, 0.35)))
    T = np.eye(4); T[:3, 3] = w; P["T"] = T; P["kopf"] = np.eye(4); P["ob"] = [np.array((0.0, 0.0, -1.0))] * 2; P["un"] = [np.array((0.0, 0.0, -1.0))] * 2
    # Haende: an der Seite haengend (Gewicht 0) bzw. auf der Krone (Gewicht 1)
    seite = lambda sd: (hx * s + 0.08 * s, sd * 0.24 * s, hz * s - 0.10 * s)
    reach = tuple(tuple(np.array(seite(sd)) * (1 - gw) + np.array((hd[0] * s, sd * 0.22 * s, hd[1] * s)) * gw) for sd in (1, -1))
    return P, le, reach

def kopfnicken(c):
    """Kopf: beim Hochstemmen gehoben (Blick nach vorn ueber die Deckung), sonst leicht gesenkt."""
    return 0.10 - 0.55 * math.sin(math.pi * min(1.0, max(0.0, (c - 0.25) / 0.6)))

def krone(G, u0, v, richtung=-1.0):
    """Hoehe der Deckungskrone ueber dem Auftritt bei u0 (Blick in richtung * u): hoechster Gelaendepunkt 0,8–1,4 m voraus + Sandsack (0,18 m)."""
    z0 = G.z(u0, v); return max(G.z(u0 + richtung * d, v) for d in (0.8, 0.95, 1.1, 1.25, 1.4)) - z0 + 0.18

def blend(A, B, w):
    """Zwei Figuren gleicher Bauart weich ueberblenden (Eckpunkte); bei ungleicher Bauart die naehere."""
    a, b = A.data(), B.data()
    if a.shape == b.shape: return a * (1 - w) + b * w
    return b if w > 0.5 else a
