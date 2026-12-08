"""Gemeinsames fuer die Schlussszenen c17-c19: Welt (Startplatz aus c00 + Umlandkarte), gleitender Ursprung (kein Zittern fern
vom Kartenursprung), Ueberblendungen, Landeplatz bei Naila mit Wald, Figurengruppen (allgemeine Modelle, keine Portraets),
Gehfolgen, Umarmung der acht, Suchtrupps an der Grenze, Baeume, Stromleitung. Keine Staedtelichter mehr (Regel C).
Wald, Lichtung, Stromleitung und alle Figuren am Landeplatz sind schematisch (nicht vermessen)."""
import math, types
import numpy as np
from drei import *
from welt import LL, ZIEL
import modelle as mo
import innen as I
import c00_cold_open

AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
NAILA = LL(11.7077, 50.3299); LOB = LL(11.640, 50.452)
MOON = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.40, 0.46, 0.62), skyCol=(0.17, 0.20, 0.29), gndCol=(0.05, 0.055, 0.075), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))

def welt(R=None):
    """Welt aus c00 (Startplatz, ground(d)) samt deren Umlandkarte (Strassen, EINE Grenzlinie) auf einem Renderer."""
    if R is not None:
        alt = c00_cold_open.Renderer; c00_cold_open.Renderer = lambda: R
        try: co = c00_cold_open.ColdOpen()
        finally: c00_cold_open.Renderer = alt
    else: co = c00_cold_open.ColdOpen()
    einrichten(co.R)
    return co, co.um

# ------------------------------------------------------------------------------------------------ gleitender Ursprung, Ueberblendung
def einrichten(R):
    """Gleitender Ursprung gegen das Flimmern weit weg vom Kartenursprung: Der Landeplatz liegt 17,8 km vom Ursprung; dort loest
    float32 nur noch 2 mm auf, und in VP * M * p heben sich grosse Zahlen auf -> Ecken zittern um bis zu 1 Bildpunkt, eng
    benachbarte Flaechen (Haarkappe/Kopf) kaempfen. Abhilfe: begin() unten verschiebt Kamera und alle Netze so, dass das
    Kameraziel im Ursprung liegt (R.draw haengt die Verschiebung an jede Modellmatrix)."""
    if getattr(R, "_fg", False): return
    R._fg = True; R.off = None; draw0 = R.draw
    def draw(mesh, M=None, *a, **kw):
        if R.off is not None: M = R.off if M is None else R.off @ M
        return draw0(mesh, M, *a, **kw)
    R.draw = draw

def begin(R, cam, **kw):
    """Wie R.begin(cam, ...), aber mit gleitendem Ursprung (R.lights in Weltkoordinaten VORHER setzen). Linien behalten die
    Weltkamera; Linien mit Modellmatrix wie bisher: R.lprog["VP"].write((cam.VP @ M)...)."""
    einrichten(R); zs = kw.get("zs", 1.0); t = np.round(np.asarray(cam.target, float)); off = np.array([t[0], t[1], t[2] if zs == 1.0 else 0.0])
    cs = Cam(cam.target - off, cam.dist, cam.az, cam.el, cam.fov); cs.near, cs.far, cs.P = cam.near, cam.far, cam.P; cs.VP = cs.P @ cs.V
    L = R.lights; R.lights = [((p[0] - off[0], p[1] - off[1], p[2] - off[2]), r, c) for p, r, c in L]
    R.off = None; R.begin(cs, **kw); R.lights = L
    R.off = I.tr(*(-off)); R.cam = cam                                    # R.cam: der Schnitt um die Sichtlinie (hide) rechnet mit den Weltorten der Exemplare
    R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())

def blende(bild, ta, schnitte, halb=0.3):
    """Ueberblendung statt Schwarzblende/Aufploppen: um jeden Schnitt c (oder (c, halbe Dauer)) werden die alte Einstellung
    (bei c angehalten) und die neue (bei c beginnend) ineinander geblendet. bild(ta) -> RGB-Feld."""
    for c in schnitte:
        c, h = c if isinstance(c, tuple) else (c, halb)
        if c - h < ta < c + h:
            u = ease((ta - (c - h)) / (2 * h)); A = np.array(bild(min(ta, c - 1e-3)), np.float32); B = np.asarray(bild(max(ta, c)), np.float32)
            return (A * (1 - u) + B * u + 0.5).astype(np.uint8)
    return bild(ta)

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
    """Fichte als Holzspielzeug: Stamm und drei Kegel, die sich deutlich durchdringen (keine deckungsgleichen Flaechen). Hoehe 1."""
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.022, 0.0), (0.018, 0.30)], 8, (0.17, 0.13, 0.10), smooth=False)
    for k, (r, z0, z1) in enumerate(((0.25, 0.16, 0.52), (0.20, 0.36, 0.76), (0.14, 0.60, 1.0))):
        tg.revolve([(r, z0), (r * 0.42, z0 + (z1 - z0) * 0.55), (0.0, z1)], 9, tuple(c * (1.0 + 0.10 * k) for c in col), smooth=False)
    return tg

def tree_inst(rng, x, y, z, lo=13.0, hi=20.0):
    return [x, y, z, rng.uniform(lo, hi), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))]

def bush(rng, r=0.8, col=(0.07, 0.15, 0.12)):
    g = Geo()
    for _ in range(7):
        a, q = rng.uniform(0, 6.28), rng.uniform(0, r * 0.6); s = rng.uniform(0.35, 0.6) * r
        I.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * rng.uniform(0.8, 1.25) for c in col), 0.0, 10, 7), I.tr(q * math.cos(a), q * math.sin(a), s * 0.8) @ I.sc(s, s, s * 1.1))
    return g

# ------------------------------------------------------------------------------------------------ Figuren
SEIL = [(sx * 0.70 + (mo.MOUTH_R * math.cos(math.atan2(sy, sx)) - sx * 0.70) * 0.16, sy * 0.70 + (mo.MOUTH_R * math.sin(math.atan2(sy, sx)) - sy * 0.70) * 0.16) for sx, sy in ((-1, -1), (1, 1), (-1, 1), (1, -1))]

def gruppe_plattform(duck=0.0):
    """Acht Menschen auf der Plattform (1,4 m): die Erwachsenen an den Ecken, je eine Hand am Eckseil (reach=), die andere bei
    einem Kind; die Kinder kauern in der Mitte bei den Gasflaschen. duck = 0..1: alle ducken sich (Sturz). Haltung und Platz
    angenommen. Rueckgabe: (Erwachsene, Kinder) als Geo in Koordinaten der Plattform."""
    z = 0.16; ad = Geo(); ki = Geo(); q = math.pi / 4; d = duck
    def seil(x, y, a, k, h=1.42):                                                    # Griff am Eckseil k in Figurkoordinaten
        u = (h - 1.12) / (mo.MOUTH_Z - 1.12); sx, sy = ((-1, -1), (1, 1), (-1, 1), (1, -1))[k]; an = math.atan2(sy, sx)
        return I.lokal((sx * 0.70 + (mo.MOUTH_R * math.cos(an) - sx * 0.70) * u, sy * 0.70 + (mo.MOUTH_R * math.sin(an) - sy * 0.70) * u, h + z), x, y, z, a)
    # Vaeter stehen (Blick zur Mitte/nach vorn), Muetter knien und halten die Kleinen
    x, y, a = -0.46, -0.46, q; I.put(ad, I.cast("peter", reach=(seil(x, y, a, 0, 1.55 - 0.25 * d), (0.30, -0.16, 1.02 - 0.1 * d)), lean=0.10 + 0.25 * d, nod=0.25 + 0.2 * d, turn=-0.5), x, y, z, a)
    x, y, a = 0.46, 0.46, q + math.pi; I.put(ad, I.cast("guenter", reach=(seil(x, y, a, 1, 1.50 - 0.25 * d), (0.32, -0.12, 1.18 - 0.1 * d)), lean=0.08 + 0.25 * d, nod=-0.35 + 0.6 * d), x, y, z, a)
    x, y, a = -0.50, 0.48, -q; I.put(ad, I.cast("doris", kneel=True, reach=((0.26, 0.20, 0.62), seil(x, y, a, 2, 1.20)), lean=0.18 + 0.2 * d, nod=0.3 + 0.2 * d, turn=0.4), x, y, z, a)
    x, y, a = 0.50, -0.50, 3 * q; I.put(ad, I.cast("petra", kneel=True, reach=((0.30, 0.10, 0.80), (0.30, -0.12, 0.66)), lean=0.25 + 0.2 * d, nod=0.45), x, y, z, a)
    I.put(ki, I.cast("baby", reach=((0.16, 0.10, 0.48), (0.16, -0.10, 0.48)), sit=True, seat=0.0, nod=0.3, legs_fwd=0.30), 0.30, -0.30, z + 0.30, 3 * q + math.pi)
    I.put(ki, I.cast("frank", kneel=True, arms=((1.5, 0.7), (0.7, 1.5)), lean=0.35 + 0.2 * d, nod=0.4), -0.56, 0.02, z, 0.0)
    I.put(ki, I.cast("andreas", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.55, nod=0.6), 0.02, -0.56, z, math.pi / 2)
    I.put(ki, I.cast("sohn", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.5, nod=0.6), 0.04, 0.56, z, -math.pi / 2)
    return ad, ki

def gang(R, key, n=4, run=False, **kw):
    """Alte Gehfolge (nur noch fuer die unveraenderte Strassenszene in c18): n Netze mit wechselndem Schritt."""
    out = []
    for k in range(n):
        ph = math.sin(2 * math.pi * k / n); sw = 0.55 if run else 0.3; a = dict(arms=((0.35 + sw * ph * (2.2 if run else 1), 0.9 if run else 0.25), (0.35 - sw * ph * (2.2 if run else 1), 0.9 if run else 0.25)), step=(1.0 if run else 0.75) * ph); a.update(kw)
        out.append(R.mesh(I.cast(key, **a)))
    return out

def schritt(folge, s, weit=1.5):
    return folge[int(s / weit * len(folge)) % len(folge)]

class Geher:
    """Gehende Figur mit echtem Gehzyklus (I.gangphasen, 16 Phasen: Fuesse rutschen nicht, kein Springen zwischen wenigen
    Haltungen). netz(weg) -> Netz zum zurueckgelegten Weg in Metern. key = Name aus I.CAST oder None (dann kw fuer I.figur).
    extra(geo, phase) darf jeder Phase etwas mitgeben (Hut, Lampe)."""
    def __init__(s, R, key, tempo="walk", n=16, extra=None, **kw):
        s.zy, gs = I.gangphasen(key, n, tempo, **kw); s.n = n; s.geo = gs
        if extra is not None:
            for k, g in enumerate(gs): extra(g, k / n)
        s.m = [R.mesh(g) for g in gs]
    def netz(s, weg):
        return s.m[int(round(weg / s.zy * s.n)) % s.n]

def crowd_geo():
    """Sehr einfache Figur fuer Menschenmengen (Exemplare): Hoehe 1."""
    g = Geo(); g.revolve([(0.0, 0.0), (0.11, 0.0), (0.13, 0.45), (0.16, 0.78), (0.06, 0.86)], 7, (1, 1, 1), smooth=False); g.sphere((0, 0, 0.93), 0.075, (0.95, 0.78, 0.66), 0.0, 6, 4); return g

# ---- die acht liegen sich in den Armen (c18 Schluss, c19): Gruppenkoordinaten G (x = den heimkehrenden Maennern entgegen)
G_ORT, G_WINKEL = (7.0, -3.9), -0.32
# Name: (Ort am Schluss, Blick am Schluss, Ort am Anfang, Blick am Anfang, Ziele der Haende links/rechts in G, Haltung am Schluss)
_ACHT = dict(
    doris=((0.00, 0.00), 0.0, (0.00, 0.00), 0.0, ((0.53, 0.25, 1.13), (0.53, -0.15, 1.10)), dict(lean=0.13, nod=0.25, turn=0.5)),
    peter=((0.41, 0.05), math.pi, (1.25, 0.10), math.pi, ((-0.15, -0.08, 1.40), (-0.14, 0.17, 1.38)), dict(lean=0.11, nod=0.35, turn=0.45)),
    frank=((0.17, 0.60), -math.pi / 2, (0.05, 1.05), -0.5, ((0.47, 0.25, 1.43), (-0.10, 0.20, 1.33)), dict(lean=0.10, nod=0.22)),
    andreas=((0.14, -0.47), math.pi / 2, (-0.25, -0.75), 0.4, ((-0.14, -0.13, 1.04), (0.50, -0.12, 1.02)), dict(lean=0.14, nod=0.15, turn=0.3)),
    petra=((-0.02, -1.06), 0.0, (-0.02, -1.06), 0.0, ((0.50, -0.86, 1.14), (0.17, -1.31, 0.98)), dict(lean=0.10, nod=0.2, turn=0.45)),
    guenter=((0.39, -1.03), math.pi, (1.30, -1.25), math.pi, ((-0.05, -1.38, 1.22), (-0.16, -0.90, 1.36)), dict(lean=0.11, nod=0.35, turn=0.4)),
    sohn=((0.22, -1.54), math.pi / 2 + 0.25, (-0.20, -1.85), 0.3, ((0.02, -1.20, 0.80), (0.42, -1.20, 0.78)), dict(lean=0.10, nod=-0.15)),
)

def frisch(R, platz, geo):
    """Netz, das sich je Bild aendert (Haltung im Uebergang): das vorige Netz desselben Platzes wird freigegeben."""
    if not hasattr(R, "_frisch"): R._frisch = {}
    alt = R._frisch.get(platz)
    if alt is not None:
        try: R._vbo.pop(id(alt[0])).release(); R._svao.pop(id(alt[0]), None); alt[0].release()
        except Exception: pass
    R._frisch[platz] = m = R.mesh(geo); return m

def acht(u=1.0, weg=G_ORT, winkel=G_WINKEL, wer=None):
    """Die acht in den Armen: zwei Familiengruppen dicht beieinander – die Paare umarmen sich (reach= auf Ruecken/Schultern des
    anderen), die Grossen legen die Arme um die Eltern, die Kleinen haengen an ihnen, das Juengste auf dem Arm der Mutter.
    u = 0: die Frauen und Kinder stehen und sehen den Maennern entgegen, die Maenner sind eben angekommen (offene Arme);
    u = 1: Umarmung. Rueckgabe: Geo in Koordinaten des Landeplatzes, {Name: Kopfpunkt}. Haltung und Platz angenommen."""
    g = Geo(); kopf = {}; e = ease(min(max(u, 0.0), 1.0)); w = ease(ramp(u, 0.15, 0.95)); c, s_ = math.cos(winkel), math.sin(winkel)
    def welt_(p): return (weg[0] + c * p[0] - s_ * p[1], weg[1] + s_ * p[0] + c * p[1])
    for key, (p1, a1, p0, a0, ziel, kw) in _ACHT.items():
        if wer is not None and key not in wer: continue
        h = I.CAST[key]["h"]; s = h / 1.75; px, py = mix(p0[0], p1[0], e), mix(p0[1], p1[1], e); da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi; an = a0 + da * e
        wx, wy = welt_((px, py)); wa = an + winkel; hand = []
        for k, side in enumerate((1, -1)):
            offen = np.array([0.26 * s, side * 0.40 * s, 1.16 * s]); tz = ziel[k]; tw = welt_(tz[:2]); nah = np.array(I.lokal((tw[0], tw[1], tz[2]), wx, wy, 0.0, wa))
            hand.append(tuple(offen * (1 - w) + nah * w))
        k2 = {k_: v * e for k_, v in kw.items()}; k2["step"] = 0.45 * math.sin(math.pi * e) if (p0 != p1) else 0.0
        f = I.cast(key, reach=tuple(hand), **k2); I.put(g, f, wx, wy, 0.0, wa); kopf[key] = tuple(I.place(wx, wy, 0.0, wa) @ np.append(f.head, 1.0))[:3]
    if wer is not None and "baby" not in wer: return g, kopf
    # das Juengste auf dem rechten Arm der Mutter, die Arme um ihren Hals
    px, py = _ACHT["petra"][0]; wx, wy = welt_((px + 0.20, py - 0.25)); f = I.cast("baby", sit=True, seat=0.0, legs_fwd=0.22, lean=0.15, nod=0.1, reach=((0.20, 0.10, 0.47), (0.20, -0.06, 0.47)))
    I.put(g, f, wx, wy, 0.98, winkel + math.pi / 2 + 0.5); kopf["baby"] = (wx, wy, 0.98 + f.head[2])
    return g, kopf

# ------------------------------------------------------------------------------------------------ Suchtrupps
class Trupps:
    """Suchtrupps zu Fuss entlang der Grenze (Sinnbild, stark vergroessert): kleine Figuren in Gruppen auf der Ostseite, jede mit
    einer Taschenlampe (Lichtpunkt). Zahl, Ort und Weg angenommen. B = Grenzlinie (n, 3), ost = Punkt auf der Ostseite."""
    def __init__(s, R, B, i0, ost=(0.0, 0.0), n=46, seed=5):
        rng = np.random.default_rng(seed); s.R = R; P = []
        for k in range(n):
            i = int(np.clip(i0 + (k - n / 2) * 9 + rng.integers(-3, 4), 2, len(B) - 3)); p = B[i]; t = B[i + 2] - B[i - 2]; t = t[:2] / max(np.hypot(*t[:2]), 1e-6); nr = np.array([-t[1], t[0]])
            if np.dot(nr, np.asarray(ost) - p[:2]) < 0: nr = -nr
            c = p[:2] + nr * rng.uniform(110, 330); ri = rng.choice((-1.0, 1.0))
            for m in range(int(rng.integers(3, 7))): P.append([*(c + t * (m * 52.0 + rng.uniform(-10, 10)) + nr * rng.uniform(-30, 30)), p[2], *(t * ri), rng.uniform(0, 6.28)])
        s.P = np.array(P); s.n = len(P)
        s.fig = R.mesh(crowd_geo(), np.zeros((s.n, 7), np.float32)); s.lamp = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((s.n, 7), np.float32))
    def draw(s, ta, gross=38.0, a=1.0):
        P = s.P; R = s.R; w = 9.0 * (ta % 60.0 - 30.0); x = P[:, 0] + P[:, 3] * w; y = P[:, 1] + P[:, 4] * w; sw = np.sin(ta * 1.1 + P[:, 5])
        A = np.concatenate([np.stack([x, y, P[:, 2], np.full(s.n, gross)], 1), np.tile((0.60, 0.64, 0.50), (s.n, 1))], 1).astype(np.float32)
        Lx = x + (P[:, 3] * 1.1 - P[:, 4] * 0.7 * sw) * gross; Ly = y + (P[:, 4] * 1.1 + P[:, 3] * 0.7 * sw) * gross
        Lm = np.concatenate([np.stack([Lx, Ly, P[:, 2] + 0.10 * gross, np.full(s.n, gross * 0.16)], 1), np.tile((1.0, 0.86, 0.55), (s.n, 1))], 1).astype(np.float32)
        hd = R.hide; R.hide = 0.0; R.draw(R.instances(s.fig, A), lit=0.25, emis=0.0, alpha=a, glow=(0.10 * a, 0.11 * a, 0.09 * a)); R.draw(R.instances(s.lamp, Lm), emis=1.7, lit=0, alpha=a); R.hide = hd

class Grenznah:
    """EINE Grenzlinie fuer flache Schraegsichten: dieselbe Linie wie auf der Karte, aber mit der Entfernung von 'mitte' in Stufen
    blasser bis in den Dunst – sonst stapeln sich am Horizont die fernen Schleifen der Linie zu mehreren roten Strichen."""
    def __init__(s, R, um, mitte, stufen=((0, 7000, 1.0), (7000, 11000, 0.62), (11000, 16000, 0.34), (16000, 23000, 0.16), (23000, 32000, 0.07))):
        s.R = R; s.b = []
        for r0, r1, a in stufen:
            L = []
            for P in um.grenze_pts:
                P = np.asarray(P, np.float32); d = np.hypot(P[:, 0] - mitte[0], P[:, 1] - mitte[1]); m = (d >= r0) & (d < r1); i = 0
                while i < len(P):
                    if not m[i]: i += 1; continue
                    j = i
                    while j < len(P) and m[j]: j += 1
                    seg = P[max(i - 1, 0):min(j + 1, len(P))]
                    if len(seg) > 1: L.append(seg)
                    i = j
            if L: s.b.append((R.lines(L), a))
    def draw(s, a=1.0, breit=3.2, emis=2.2):
        for ln, k in s.b: s.R.line(ln, RED, breit, a * k, emis, depth=False)

# ------------------------------------------------------------------------------------------------ Landeplatz
LICHTUNG = (9.0, -7.0, 17.0, 14.0)                                                   # Luecke im Wald: Mitte (u, v), Halbachsen
TUCH_D = np.array([-0.976, 0.217])                                                   # Richtung, in der die Huelle ueber den Kronen liegt

class Ziel:
    """Gelaende um den Landeplatz mit schematischem Wald (weich begrenzt, kein Viereck), einer Luecke (Lichtung, damit die Kamera
    frei steht und keine Baeume vor ihr schrumpfen muessen), Bueschen, Stromleitung 300 m oestlich und der Huelle als Tuch ueber
    den Kronen. Lokale Koordinaten (u, v) = Meter vom Landeplatz; in 30 m Umkreis ist der Boden eingeebnet (Hoehe zh)."""
    def __init__(s, R, w, co, seed=81, line=True):
        s.R, s.w, s.co = R, w, co; zx, zy, _ = LL(*ZIEL); s.Z = np.array([zx, zy]); s.zh = float(w.height(zx, zy)[0]); rng = np.random.default_rng(seed)
        s.near = R.mesh(s._gel(-700, 700, 7.0)); s.mid = R.mesh(s._gel(-3500, 3500, 35.0, 693.0))
        s.far = R.mesh(w.terrain(-36000, 36000, -34000, 30000, 150.0, hole=(zx - 3460, zx + 3460, zy - 3460, zy + 3460), forest=False))
        inst = []
        for _ in range(26000):
            a, r = rng.uniform(0, 2 * math.pi), 950 * rng.uniform(0, 1) ** 0.62; u, v = r * math.cos(a), r * math.sin(a)
            if s.wald(u, v)[0] < 0.5 or rng.uniform() > 1.15 - r / 950: continue
            inst.append(tree_inst(rng, zx + u, zy + v, float(s.h(u, v)[0])))
        s.inst = np.array(inst, np.float32); s.trees = R.mesh(tree_geo(), s.inst); s.n_trees = len(inst)
        s.M = np.eye(4); s.M[:3, 3] = (zx, zy, s.zh)
        g = Geo()
        for bx, by, bs in ((4.4, -1.5, 1.2), (5.7, -0.8, 1.4), (7.0, -0.6, 1.1), (8.3, -1.0, 1.3), (9.3, -1.9, 1.0), (-3.5, -6.5, 1.3), (16.0, 2.5, 1.5), (20.0, -15.0, 1.4), (2.0, -17.0, 1.6), (13.0, -19.0, 1.2)): I.put(g, bush(rng, bs, (0.085, 0.17, 0.13)), bx, by)
        s.busch = R.mesh(g); s.tuch = Tuch(R, co.envcol, s)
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
        cu, cv, ra, rb = LICHTUNG; q = np.hypot((u - cu) / ra, (v - cv) / rb) + 0.07 * np.sin(np.arctan2(v - cv, u - cu) * 5.0 + 1.0)
        return f * np.clip((q - 1.0) / 0.12, 0, 1)                                           # Lichtung am Landeplatz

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
        hd = R.hide; R.hide = 0.0; R.draw(s.busch, s.M, alpha=a); R.hide = hd

    def leitung(s, a=1.0):
        s.R.line(s.pylons, (0.75, 0.80, 0.90), 0.45, a, 1.2, meters=True); s.R.line(s.wires, (0.75, 0.80, 0.90), 0.10, a * 0.9, 1.0, meters=True)

    def wrack(s, emis=0.4, glow=(0, 0, 0), cam=None):
        """Die Huelle liegt als Tuch ueber den Kronen westlich der Luecke, die Plattform steht schraeg am Boden, Seile haengen durch.
        cam (Weltkamera) fuer die Seile."""
        R, co = s.R, s.co; hd = R.hide; R.hide = 0.0
        R.draw(s.tuch.ruhe, s.M, emis=emis, glow=glow); R.draw(co.platform, s.M @ PLATTE); R.hide = hd
        if cam is not None:
            R.lprog["VP"].write((cam.VP @ s.M).T.astype("f4").tobytes()); R.line(s.tuch.seile, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())

PLATTE = I.tr(0.3, 0.2, -0.04) @ I.ry(0.16)                                           # Plattform nach dem Aufprall (Koordinaten des Landeplatzes)

class Tuch:
    """Die Huelle als bewegliches Tuch: dasselbe Raster und dieselben Flicken wie modelle.envelope (Ringe x Bahnen). form(u) blendet
    von der stehenden Huelle (Plattformkoordinaten, Plattform im Ursprung des Landeplatzes) zur Endlage: flach zusammengefallen,
    die Oeffnung bei der Plattform, der Scheitel 20 m weiter ueber den Baumkronen (Hoehe folgt den Kronen). Schematisch."""
    def __init__(s, R, col, zl):
        from scipy.ndimage import gaussian_filter, maximum_filter
        s.R = R; prof = mo.profile(); s.col = np.asarray(col, np.float32); rings, gores = s.col.shape[:2]; a = np.linspace(0, 2 * math.pi, gores + 1)
        s.P0 = np.stack([prof[:, None, 0] * np.cos(a)[None], prof[:, None, 0] * np.sin(a)[None], np.repeat(prof[:, None, 1], gores + 1, 1)], -1)
        s.emi = np.repeat((np.clip(1.25 - (prof[:-1, 1] - mo.MOUTH_Z) / mo.ENV_H, 0.25, 1.0))[:, None], gores, 1).astype(np.float32)
        sl = np.concatenate([[0], np.cumsum(np.hypot(np.diff(prof[:, 0]), np.diff(prof[:, 1])))]); s.sl = sl / sl[-1]
        # Kronendach als Hoehenfeld (0,5-m-Raster): Kegel der Baeume, Tuch spannt sich darueber
        st = 0.5; gu = np.arange(-45.0, 20.0, st); gv = np.arange(-28.0, 28.0, st); U, V = np.meshgrid(gu, gv); H = np.zeros(U.shape)
        T = zl.inst; du = T[:, 0] - zl.Z[0]; dv = T[:, 1] - zl.Z[1]; m = (du > -52) & (du < 26) & (np.abs(dv) < 34)
        for tu, tv, tz, ts in zip(du[m], dv[m], T[m, 2] - zl.zh, T[m, 3]):
            d = np.hypot(U - tu, V - tv); H = np.maximum(H, np.where(d < 0.25 * ts, tz + ts - d * 3.3, 0.0))
        C = gaussian_filter(maximum_filter(H, size=int(3.5 / st)), 2.0 / st); C = gaussian_filter(np.maximum(C * 0.88, H * 0.88), 0.6 / st)
        from scipy.interpolate import RegularGridInterpolator
        f = RegularGridInterpolator((gv, gu), C, bounds_error=False, fill_value=0.0)
        D = TUCH_D; Nn = np.array([-D[1], D[0]]); i = np.arange(len(prof))[:, None]; aj = a[None]
        al = 1.6 + 20.5 * s.sl[:, None] + 0.0 * aj; ac = prof[:, None, 0] * np.cos(aj) * 1.22 + 0.5 * np.sin(i * 0.7) * s.sl[:, None]
        x = 0.3 + al * D[0] + ac * Nn[0]; y = 0.2 + al * D[1] + ac * Nn[1]
        z = f(np.stack([y, x], -1)) + 0.30 + 0.38 * np.sin(aj) * np.minimum(prof[:, None, 0] / 3.0, 1.0) + 0.22 * np.sin(3.0 * aj + 0.9 * i) * np.minimum(prof[:, None, 0] / 2.0, 1.0)
        z[0] = np.maximum(z[0], 1.1 + 0.5 * np.sin(aj[0])); z[1] = np.maximum(z[1], 0.8)                # die Oeffnung haengt an den Seilen ueber der Plattform
        s.P1 = np.stack([x, y, z], -1); s.ruhe = R.mesh(s.geo(s.P1)); h = mo.PLATE / 2
        L = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                j = int(round((math.atan2(sy, sx) % (2 * math.pi)) / (2 * math.pi) * gores)) % gores; p0 = (PLATTE @ np.array([sx * h, sy * h, 1.12, 1.0]))[:3]; p1 = s.P1[0, j]; t = np.linspace(0, 1, 12)[:, None]
                L.append((p0 * (1 - t) + p1 * t - np.array([0, 0, 0.5]) * np.sin(math.pi * t)).astype(np.float32))
        s.seile = R.lines(L)

    def geo(s, P):
        du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
        q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, 3); Q, NQ = q(P), q(N); c = s.col.reshape(-1, 3); e = s.emi.reshape(-1)
        return Geo().tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0), np.concatenate([c, c], 0), np.concatenate([e, e], 0), np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]], 0))

    def form(s, u, P0=None):
        """Punkte des Tuchs: u = 0 stehende Huelle P0 (Vorgabe: ueber der Plattform), u = 1 Endlage; der Scheitel faellt zuletzt."""
        P0 = s.P0 if P0 is None else P0; e = np.clip(u * 1.7 - 0.7 * s.sl, 0, 1); e = (e * e * (3 - 2 * e))[:, None, None]
        P = P0 * (1 - e) + s.P1 * e; P[..., 2] += 2.2 * np.sin(math.pi * e[..., 0]) * s.sl[:, None]
        return P

    def netz(s, P):
        return frisch(s.R, "tuch", s.geo(P))
    
