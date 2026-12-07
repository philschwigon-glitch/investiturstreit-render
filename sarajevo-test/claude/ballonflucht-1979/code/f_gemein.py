"""Gemeinsames fuer die Schlussszenen c17-c19: Welt (Startplatz aus c00 + Umlandkarte), Landeplatz bei Naila mit Wald,
Figurengruppen (allgemeine Modelle, keine Portraets), Gehfolgen, Baeume, Stromleitung.
Wald, Lichtung, Stromleitung und alle Figuren am Landeplatz sind schematisch (nicht vermessen)."""
import math, types
import numpy as np
from drei import *
from welt import LL, ZIEL
import modelle as mo
import innen as I
import c00_cold_open
from umland import Umland

AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
NAILA = LL(11.7077, 50.3299); LOB = LL(11.640, 50.452)
MOON = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.40, 0.46, 0.62), skyCol=(0.17, 0.20, 0.29), gndCol=(0.05, 0.055, 0.075), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))

def welt(R=None):
    """Welt aus c00 (Startplatz, ground(d)) und Umlandkarte (Staedte, Strassen, Grenze) auf einem Renderer."""
    if R is not None:
        alt = c00_cold_open.Renderer; c00_cold_open.Renderer = lambda: R
        try: co = c00_cold_open.ColdOpen()
        finally: c00_cold_open.Renderer = alt
    else: co = c00_cold_open.ColdOpen()
    return co, Umland(co.R, co.w, terrain=False)

# Kleinere Orte beiderseits der Flugbahn (Lage aus heutigen Karten, auf rund 1 km genau; nur Lichter und kleine Namen)
ORTE = [("Wurzbach", 11.537, 50.463, 1), ("Saalburg", 11.733, 50.503, 1), ("Ebersdorf", 11.668, 50.490, 0), ("Remptendorf", 11.650, 50.530, 0), ("Hirschberg", 11.817, 50.408, 1),
        ("Bad Steben", 11.643, 50.365, 1), ("Lichtenberg", 11.675, 50.384, 1), ("Blankenstein", 11.697, 50.403, 0), ("Lehesten", 11.450, 50.475, 0), ("Leutenberg", 11.455, 50.563, 0),
        ("Tanna", 11.857, 50.494, 0), ("Schwarzenbach a. Wald", 11.620, 50.283, 0), ("Selbitz", 11.750, 50.317, 0), ("Geroldsgrün", 11.595, 50.337, 0), ("Helmbrechts", 11.717, 50.235, 0)]

class Lichter:
    """Orte als Lichter, auch aus der Naehe (Groesse frei): Staedte der Umlandkarte plus kleinere Orte an der Flugbahn."""
    def __init__(s, R, w, um, seed=6):
        rng = np.random.default_rng(seed); P = [um.lp[:, :4]]; s.orte = []
        for name, lo, la, lab in ORTE:
            x, y, _ = LL(lo, la); q = rng.normal(0, 1, (9, 2)) * 170.0; z = w.height(x + q[:, 0], y + q[:, 1]); s.orte.append((name, x, y, float(w.height(x, y)[0]), lab))
            P.append(np.stack([x + q[:, 0], y + q[:, 1], z + 12.0, rng.uniform(0.6, 1.2, 9)], 1))
        s.P = np.concatenate(P).astype(np.float32); s.R = R
        s.mesh = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((len(s.P), 7), np.float32))
    def draw(s, size, ta=0.0, a=1.0, emis=1.5):
        P = s.P; tw = 0.82 + 0.18 * np.sin(ta * 2.2 + P[:, 0] * 0.01)
        A = np.concatenate([P[:, :3], P[:, 3:4] * size, np.tile((1.0, 0.80, 0.50), (len(P), 1)) * tw[:, None]], 1).astype(np.float32)
        hd = s.R.hide; s.R.hide = 0.0; s.R.draw(s.R.instances(s.mesh, A), emis=emis, lit=0, alpha=a); s.R.hide = hd
    def labels(s, o, cam, a=1.0, zs=1.0):
        for name, x, y, z, lab in s.orte:
            q = cam.px((x, y, z * zs)) if lab else None
            if q and 60 < q[0] < W - 60 and 80 < q[1] < H - 70: o.text((q[0], q[1] - 20), name.upper(), "Inter-SemiBold.otf", 15, TEXT_DIM, a * 0.85, "m", 1.5)

def kegel(L=1500.0, n=3):
    """Lichtkegel eines Suchscheinwerfers entlang +z in n Abschnitten (nach oben blasser zeichnen)."""
    out = []
    for k in range(n):
        z0, z1 = L * k / n, L * (k + 1) / n; out.append(Geo().revolve([(3.0 + 0.045 * z0, z0), (3.0 + 0.045 * z1, z1)], 14, (1.0, 0.95, 0.78), 1.0))
    return out

def fern(d):
    """Ersatzkamera fuer Umland.draw (nur der Abstand zaehlt): Lichter/Strassen auch in Nahaufnahmen aus der Hoehe."""
    return types.SimpleNamespace(dist=d)

def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

def tree_inst(rng, x, y, z, lo=13.0, hi=20.0):
    return [x, y, z, rng.uniform(lo, hi), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))]

def bush(rng, r=0.8, col=(0.07, 0.15, 0.12)):
    g = Geo()
    for _ in range(7):
        a, q = rng.uniform(0, 6.28), rng.uniform(0, r * 0.6); s = rng.uniform(0.35, 0.6) * r
        I.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * rng.uniform(0.8, 1.25) for c in col), 0.0, 7, 5), I.tr(q * math.cos(a), q * math.sin(a), s * 0.8) @ I.sc(s, s, s * 1.1))
    return g

# ------------------------------------------------------------------------------------------------ Figuren
def gruppe_plattform():
    """Acht Menschen auf der Plattform (1,4 m): Erwachsene an den Ecken, halten sich an den Seilen fest, Kinder kauern in der
    Mitte bei den Gasflaschen. Haltung und Platz angenommen. Rueckgabe: (Erwachsene, Kinder) als Geo, Koordinaten der Plattform."""
    z = 0.16; ad = Geo(); ki = Geo(); q = math.pi / 4
    I.put(ad, I.cast("peter", arms=((0.25, 0.3), (2.75, 0.25)), turn=0.5, step=0.25), -0.50, -0.50, z, -3 * q)
    I.put(ad, I.cast("guenter", arms=((2.5, 0.5), (2.5, 0.5)), nod=-0.45), 0.47, 0.47, z, -3 * q)
    I.put(ad, I.cast("doris", kneel=True, arms=((1.9, 0.9), (0.9, 1.3)), lean=0.2, nod=0.3), -0.50, 0.50, z, -q)
    I.put(ad, I.cast("petra", kneel=True, arms=((1.0, 1.3), (1.0, 1.3)), lean=0.25, nod=0.45), 0.52, -0.50, z, 3 * q)
    I.put(ki, I.cast("baby", arms=((1.2, 0.6), (1.2, 0.6)), sit=True, seat=0.0, nod=0.3), 0.36, -0.34, z + 0.42, 3 * q)
    I.put(ki, I.cast("frank", kneel=True, arms=((1.5, 0.7), (0.7, 1.5)), lean=0.35, nod=0.4), -0.56, 0.0, z, 0.0)
    I.put(ki, I.cast("andreas", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.55, nod=0.6), 0.0, -0.54, z, math.pi / 2)
    I.put(ki, I.cast("sohn", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.5, nod=0.6), 0.02, 0.55, z, -math.pi / 2)
    return ad, ki

def gang(R, key, n=4, run=False, **kw):
    """Gehfolge: n Netze mit wechselndem Schritt (geduckt: lean=...). Auswahl mit schritt(folge, s) nach zurueckgelegtem Weg s."""
    out = []
    for k in range(n):
        ph = math.sin(2 * math.pi * k / n); sw = 0.55 if run else 0.3; a = dict(arms=((0.35 + sw * ph * (2.2 if run else 1), 0.9 if run else 0.25), (0.35 - sw * ph * (2.2 if run else 1), 0.9 if run else 0.25)), step=(1.0 if run else 0.75) * ph); a.update(kw)
        out.append(R.mesh(I.cast(key, **a)))
    return out

def schritt(folge, s, weit=1.5):
    return folge[int(s / weit * len(folge)) % len(folge)]

def crowd_geo():
    """Sehr einfache Figur fuer Menschenmengen (Exemplare): Hoehe 1."""
    g = Geo(); g.revolve([(0.0, 0.0), (0.11, 0.0), (0.13, 0.45), (0.16, 0.78), (0.06, 0.86)], 7, (1, 1, 1), smooth=False); g.sphere((0, 0, 0.93), 0.075, (0.95, 0.78, 0.66), 0.0, 6, 4); return g

# ------------------------------------------------------------------------------------------------ Landeplatz
class Ziel:
    """Gelaende um den Landeplatz mit schematischem Wald (weich begrenzt, kein Viereck), Baeumen, Stromleitung 300 m oestlich.
    Lokale Koordinaten (u, v) = Meter vom Landeplatz; in 30 m Umkreis ist der Boden eingeebnet (Hoehe zh)."""
    def __init__(s, R, w, co, seed=81, line=True):
        s.R, s.w, s.co = R, w, co; zx, zy, _ = LL(*ZIEL); s.Z = np.array([zx, zy]); s.zh = float(w.height(zx, zy)[0]); rng = np.random.default_rng(seed)
        s.near = R.mesh(s._gel(-700, 700, 7.0)); s.mid = R.mesh(s._gel(-3500, 3500, 35.0, 693.0))
        s.far = R.mesh(w.terrain(-36000, 36000, -34000, 30000, 150.0, hole=(zx - 3460, zx + 3460, zy - 3460, zy + 3460), forest=False))
        inst = []
        for _ in range(26000):
            a, r = rng.uniform(0, 2 * math.pi), 950 * rng.uniform(0, 1) ** 0.62; u, v = r * math.cos(a), r * math.sin(a)
            if s.wald(u, v)[0] < 0.5 or rng.uniform() > 1.15 - r / 950: continue
            inst.append(tree_inst(rng, zx + u, zy + v, float(s.h(u, v)[0])))
        s.trees = R.mesh(tree_geo(), np.array(inst, np.float32)); s.n_trees = len(inst)
        s.M = np.eye(4); s.M[:3, 3] = (zx, zy, s.zh)
        if line:                                                                          # Stromleitung: laeuft in beide Richtungen aus dem Bild
            P = []; ys = np.arange(-5200.0, 5201.0, 260.0)
            for yy in ys:
                x0, y0 = zx + 300.0, zy + yy; g0 = float(s.h(300.0, yy)[0])
                P += [np.array([[x0 - 4, y0, g0], [x0 - 1, y0, g0 + 34], [x0 + 1, y0, g0 + 34], [x0 + 4, y0, g0]], np.float32), np.array([[x0 - 9, y0, g0 + 26], [x0 + 9, y0, g0 + 26]], np.float32), np.array([[x0 - 6, y0, g0 + 31], [x0 + 6, y0, g0 + 31]], np.float32)]
            s.pylons = R.lines(P[30:-30]); W_ = []
            for dx, hz in ((-9, 26), (9, 26), (-6, 31), (6, 31)):
                vv = np.arange(ys[0], ys[-1] + 1, 13.0); g0 = np.interp(vv, ys, [float(s.h(300.0, y)[0]) for y in ys]); sag = 4.5 * np.sin(math.pi * ((vv - ys[0]) % 260.0) / 260.0)
                W_.append(np.stack([np.full(len(vv), zx + 300.0 + dx), zy + vv, g0 + hz - sag], 1).astype(np.float32))
            s.wires = R.lines(W_)

    def wald(s, u, v):
        u, v = np.atleast_1d(np.asarray(u, float)), np.atleast_1d(np.asarray(v, float)); r = np.hypot(u, v)
        f = 0.5 * np.sin(u / 210 + 0.7) * np.cos(v / 170 - 0.4) + 0.35 * np.sin((u - v) / 120 + 2.0) + 1.3 * np.exp(-(r / 330) ** 2) - 0.22
        f = np.clip(f / 0.3 + 0.5, 0, 1) * (1 - np.clip((r - 2200) / 1000, 0, 1))
        f = f * np.clip((np.abs(u - 300.0) - 16) / 14, 0, 1)                                 # Schneise unter der Leitung
        f = f * np.clip((np.hypot((u - 3.5) / 11.0, (v + 2.0) / 8.0) - 1.0) / 0.25, 0, 1)   # kleine Luecke am Landeplatz
        return f

    def h(s, u, v):
        u, v = np.atleast_1d(np.asarray(u, float)), np.atleast_1d(np.asarray(v, float)); k = np.exp(-(np.hypot(u, v) / 30.0) ** 2)
        return s.w.height(s.Z[0] + u, s.Z[1] + v) * (1 - k) + s.zh * k

    def _gel(s, a, b, step, hole=None):
        from scipy.ndimage import gaussian_filter
        xs = np.arange(a, b + step * 0.5, step); U, V = np.meshgrid(xs, xs); Z = s.h(U, V).reshape(U.shape); F = s.wald(U, V).reshape(U.shape)
        rng = np.random.default_rng(3); nz = gaussian_filter(rng.normal(0, 1, U.shape), 1.2)
        field = np.array([0.24, 0.33, 0.30]); wood = np.array([0.045, 0.10, 0.09])
        C = (field[None, None] * (1 - F[..., None]) + wood[None, None] * F[..., None]) * (1 + 0.10 * nz[..., None]) * (0.86 + 0.28 * np.clip((Z[..., None] - 350) / 450, 0, 1))
        P = np.stack([U + s.Z[0], V + s.Z[1], Z], -1); gy, gx = np.gradient(Z, step); N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
        q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
        QP, QN, QC = q(P), q(N), q(C)
        if hole:
            c = QP.mean(1) - np.array([s.Z[0], s.Z[1], 0]); keep = ~((np.abs(c[:, 0]) < hole) & (np.abs(c[:, 1]) < hole)); QP, QN, QC = QP[keep], QN[keep], QC[keep]
        T = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
        return Geo().tris(T(QP), T(QC), 0.0, T(QN))

    def ground(s, a=1.0):
        R = s.R; R.draw(s.co.t_wide, alpha=a); R.draw(s.far, alpha=a); R.draw(s.mid, alpha=a); R.draw(s.near, alpha=a); R.draw(s.trees, alpha=a)

    def leitung(s, a=1.0):
        s.R.line(s.pylons, (0.75, 0.80, 0.90), 0.45, a, 1.2, meters=True); s.R.line(s.wires, (0.75, 0.80, 0.90), 0.10, a * 0.9, 1.0, meters=True)

    def wrack(s, emis=0.4, fall=1.0, glow=(0, 0, 0)):
        """Huelle haengt zusammengefallen in den Baumkronen westlich der Luecke, Plattform schraeg am Boden."""
        R, co = s.R, s.co; k = fall
        Me = s.M @ I.tr(-9.0 * k, 2.0 * k, mix(0.0, 13.5, k) - mo.MOUTH_Z * mix(1.0, 0.13, k)) @ I.ry(-0.42 * k) @ I.sc(1.0 + 0.2 * k, 1.0 + 0.12 * k, mix(1.0, 0.13, k))
        hd = R.hide; R.hide = 0.0
        for e in co.env: R.draw(e, Me, emis=emis, glow=glow)
        R.draw(co.platform, s.M @ I.tr(0.3, 0.2, -0.04) @ I.ry(0.16 * k)); R.hide = hd
