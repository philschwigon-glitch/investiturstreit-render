"""Gemeinsames der Kaiphas-Szenen: Licht (Morgen/Nacht), die Uhr der Woche, Hilfen fuer Wege und Boegen."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
import drei
from drei import ramp, pulse

# Licht nach Sonnenhoehe (Grad): sunCol, skyCol, gndCol, fogCol (Horizont), zenith. Dazwischen wird gemischt.
_SONNE = [(-6.0, (0.00, 0.00, 0.00), (0.100, 0.120, 0.200), (0.035, 0.040, 0.055), (0.100, 0.100, 0.160), (0.015, 0.025, 0.060)),
          (-3.0, (0.00, 0.00, 0.00), (0.150, 0.160, 0.250), (0.060, 0.055, 0.065), (0.420, 0.250, 0.210), (0.045, 0.065, 0.150)),
          (-1.5, (0.06, 0.025, 0.01), (0.190, 0.190, 0.290), (0.080, 0.070, 0.075), (0.700, 0.380, 0.250), (0.075, 0.110, 0.260)),
          (1.5, (0.95, 0.45, 0.18), (0.260, 0.260, 0.380), (0.120, 0.105, 0.105), (0.900, 0.520, 0.300), (0.130, 0.200, 0.420)),
          (8.0, (1.20, 0.72, 0.38), (0.270, 0.300, 0.440), (0.140, 0.125, 0.125), (0.860, 0.660, 0.500), (0.200, 0.310, 0.560)),
          (25.0, (1.20, 0.96, 0.70), (0.250, 0.310, 0.470), (0.140, 0.130, 0.140), (0.740, 0.680, 0.640), (0.240, 0.370, 0.620)),
          (60.0, (1.26, 1.16, 1.00), (0.300, 0.350, 0.480), (0.170, 0.160, 0.150), (0.720, 0.740, 0.780), (0.200, 0.380, 0.700))]
_NACHT = dict(sunCol=(0.34, 0.43, 0.64), skyCol=(0.065, 0.09, 0.16), gndCol=(0.02, 0.025, 0.04), fogCol=(0.040, 0.058, 0.105), zenith=(0.010, 0.018, 0.045))

def _richtung(az, el):
    a, e = math.radians(az), math.radians(el); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))

def _licht_el(el):
    E = [k[0] for k in _SONNE]; i = int(np.clip(np.searchsorted(E, el) - 1, 0, len(E) - 2)); u = float(np.clip((el - E[i]) / (E[i + 1] - E[i]), 0, 1)); a, b = _SONNE[i], _SONNE[i + 1]
    return {k: tuple(x + (y - x) * u for x, y in zip(a[j], b[j])) for j, k in enumerate(("sunCol", "skyCol", "gndCol", "fogCol", "zenith"), 1)}

def licht(R, art="morgen", saz=84.0, sel=25.0, sonne=None):
    """Licht setzen. art = "morgen" (Sonne bei Azimut saz, Hoehe sel; Vorgabe wie bisher) oder "nacht" (Vollmond, Sterne).
    sonne = (az, el) in Grad (az 90 = Osten, 180 = Sueden, 270 = Westen; el = Hoehe ueber dem Horizont, auch negativ): Farbe, Helligkeit und
    Himmel folgen der Sonnenhoehe (tief = warm und rot, unter dem Horizont = Daemmerung, unter -6 Grad Nacht mit Mond). Merkt sich den Stand in
    R.himmel = dict(sonne=(az, el), mond=(az, el), nacht=0..1) – himmel(R, cam) zeichnet daraus Sonnenscheibe, Mond; die Sterne macht der Himmel."""
    if sonne is not None:
        az, el = float(sonne[0]), float(sonne[1]); e = _licht_el(el); n = float(np.clip((-el - 3.0) / 4.5, 0, 1)); n = n * n * (3 - 2 * n); maz, mel = az + 180.0, max(-el, -30.0)
        if n > 0:                                                             # Nacht: der Vollmond steht der Sonne gegenueber
            mh = float(np.clip((mel - 1.0) / 12.0, 0.15, 1.0))
            for k in e: e[k] = tuple(x + ((y * (mh if k == "sunCol" else 1.0)) - x) * n for x, y in zip(e[k], _NACHT[k]))
        e["sunDir"] = _richtung(az, max(el, 2.0)) if el > -3.0 else _richtung(maz, max(mel, 9.0)); e["stars"] = float(np.clip((-el - 2.0) / 7.0, 0, 1))
        R.env = e; R.himmel = dict(sonne=(az, el), mond=(maz, mel), nacht=n); return
    if art == "nacht":
        R.env = dict(sunDir=(0.55, -0.45, 0.60), stars=1.0, **_NACHT)         # Vollmond (Pessach = 14. Nisan)
        R.himmel = dict(sonne=(309.3, -40.0), mond=(129.3, 40.2), nacht=1.0)
    else:                                         # Morgen im April: Sonne tief im Osten, warm; Schatten kuehl
        R.env = dict(sunDir=_richtung(saz, sel), sunCol=(1.20, 0.96, 0.70),
                     skyCol=(0.25, 0.31, 0.47), gndCol=(0.14, 0.13, 0.14), fogCol=(0.74, 0.68, 0.64), zenith=(0.24, 0.37, 0.62), stars=0.0)
        R.himmel = dict(sonne=(saz, sel), mond=(saz + 180.0, -sel), nacht=0.0)

def sonnenstand(u, hoch=58.0):
    """Tagesbruchteil u (0 = Mitternacht, 0.25 = Aufgang im Osten, 0.5 = Mittag im Sueden, 0.75 = Untergang im Westen) -> (az, el) in Grad.
    hoch = Mittagshoehe (Jerusalem im April ~ 68, im Bild wirkt 55-60 besser). u darf weiterlaufen (3.6 = vierter Tag)."""
    return 90.0 + 360.0 * (u - 0.25), hoch * math.sin(2 * math.pi * (u - 0.25))

def tageslauf(R, u, hoch=58.0):
    """Licht, Himmel und Sonnenrichtung fuer den Tagesbruchteil u (siehe sonnenstand). Fuer den Zeitraffer vieler Tage u = tage * anteil
    durchlaufen lassen; fuer einen Sonnenuntergang u von 0.70 nach 0.79. Gibt den Nachtanteil 0..1 zurueck (fuer Lampen und Fackeln).
    In der Welt: W.bild(cam, t, tag=u) macht alles (Licht, Schattenkarte, Scheibe am Himmel)."""
    licht(R, sonne=sonnenstand(u, hoch)); return R.himmel["nacht"]

def himmel(R, cam, staerke=1.0):
    """Sonnenscheibe (mit Gluehen, am Horizont gross und rot) und Vollmond an den Himmel zeichnen – nach R.begin(), VOR allem anderen
    (ohne Tiefe; Berge und Bauten, die danach kommen, verdecken sie richtig). Stand aus R.himmel (licht(sonne=...), tageslauf)."""
    hm = getattr(R, "himmel", None)
    if hm is None or staerke <= 0: return
    from drei import Geo
    if not hasattr(R, "_scheibe"):
        g = Geo(); a = np.linspace(0, 2 * math.pi, 49); g.tris([[(0, 0, 0), (math.cos(a[i]), math.sin(a[i]), 0), (math.cos(a[i + 1]), math.sin(a[i + 1]), 0)] for i in range(48)], (1, 1, 1), 1.0); R._scheibe = R.mesh(g)
    eye = np.asarray(cam.eye, float); D = cam.far * 0.82
    def scheibe(az, el, grad, col, alpha, emis, dx=0.0, dy=0.0):
        d = np.array(_richtung(az, el)); r = np.cross(d, (0, 0, 1.0)); r /= max(np.linalg.norm(r), 1e-9); u = np.cross(r, d); rad = D * math.tan(math.radians(grad))
        M = np.eye(4); M[:3, 0] = r * rad; M[:3, 1] = u * rad; M[:3, 2] = -d * rad; M[:3, 3] = eye + d * D + (r * dx + u * dy) * D * math.tan(math.radians(1.0))
        R.draw(R._scheibe, M=M, alpha=min(alpha, 0.998), emis=emis, lit=0.0, tint=(*col, 1.0), depth_write=False)
    az, el = hm["sonne"]; vis = float(np.clip((el + 2.6) / 2.4, 0, 1)) * staerke * (1.0 - hm["nacht"])
    if vis > 0:
        tief = float(np.clip(1.0 - el / 14.0, 0, 1)); col = tuple(a_ + (b_ - a_) * tief for a_, b_ in zip((1.0, 0.95, 0.80), (1.0, 0.44, 0.13))); gr = 1.25 + 0.85 * tief
        for k in np.geomspace(24.0, 1.35, 16): scheibe(az, el, gr * k * (1 + 0.4 * tief * (k > 6)), col, (0.014 + 0.085 / k ** 0.75) * vis * (0.55 + 0.75 * tief), 0.15)
        scheibe(az, el, gr, tuple(min(1.0, c + 0.25 * (1 - tief)) for c in col), vis, 2.2 + 2.5 * (1 - tief))
    maz, mel = hm["mond"]; mv = float(np.clip((mel + 1.5) / 3.0, 0, 1)) * hm["nacht"] * staerke
    if mv > 0:
        for k, al in ((6.0, 0.035), (3.2, 0.06), (1.8, 0.10)): scheibe(maz, mel, 1.5 * k, (0.60, 0.70, 0.95), al * mv, 0.0)
        scheibe(maz, mel, 1.5, (0.93, 0.93, 0.86), mv, 0.9)
        for dx, dy, gr_, al in ((-0.45, 0.35, 0.36, 0.22), (0.30, 0.50, 0.26, 0.18), (0.15, -0.35, 0.44, 0.16), (-0.50, -0.30, 0.20, 0.15)): scheibe(maz, mel, gr_, (0.55, 0.57, 0.60), al * mv, 0.0, dx, dy)

TAGE = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
UX0, UY, UDX = 1920 - 70 - 7 * 84, 64, 84

def _mix(a, b, u): return tuple(int(round(x + (y - x) * u)) for x, y in zip(a, b))

def uhr(o, tag, alpha=1.0, zusatz=None, marke=None, spanne=None, rot=0.0):
    """rot (0..1): Klammer und Marke in Rot und etwas groesser (der Blick soll kurz nach oben gehen).
    Die Uhr der Woche: der laufende Tag in Bernstein. marke = (tag, "TEXT", alpha) beschriftet einen anderen Tag;
    spanne = (tag_a, tag_b, "TEXT", alpha, anteil) zieht eine Klammer von a nach b (anteil 0..1 = wie weit gezogen)."""
    if alpha <= 0.004: return
    x0, y = UX0, UY; HV = _mix(drei.AMBER, drei.RED, rot)
    tief = max(marke[2] if marke is not None else 0.0, spanne[3] if spanne is not None else 0.0, 1.0 if zusatz else 0.0)
    o.plate((x0 - 26, y - 22, 1920 - 44, y + 46 + 58 * tief), 0.88 * alpha)                    # Tafel waechst mit: nichts schwebt frei
    o.line([(x0, y + 28), (x0 + 7 * UDX, y + 28)], drei.TEXT_DIM, 1.2, 0.5 * alpha)
    for i, s in enumerate(TAGE):
        x = x0 + i * UDX; on = i == tag; mk = marke is not None and marke[0] == i and marke[2] > 0.5
        col = drei.AMBER if on else (drei.TEXT if mk else drei.TEXT_DIM)
        o.text((x, y - 8), s, "Inter-Bold.otf" if on or mk else "Inter-Medium.otf", 19, col, alpha, "m", 1.0, shadow=False)
        o.dot((x, y + 28), 5.5 if on else (4.5 if mk else 3.0), col, alpha)
    if zusatz: o.text((x0 + tag * UDX, y + 58), zusatz, "Inter-Medium.otf", 15, drei.AMBER, alpha, "m", 1.0)
    if spanne is not None and spanne[3] > 0.004:
        a, b, txt, al, u = spanne; xa, xb = x0 + a * UDX, x0 + a * UDX + (b - a) * UDX * u; yy = y + 28
        o.line([(xa, yy), (xb, yy)], HV, 3.0 + 2.0 * rot, al * alpha)
        if u > 0.6: o.text(((xa + x0 + b * UDX) / 2 - 20, y + 44), txt, "Inter-Bold.otf", 15 + 3 * rot, HV, al * alpha * ramp(u, 0.6, 1.0), "m", 1.5)
    if marke is not None and marke[2] > 0.004:
        xm = x0 + marke[0] * UDX; o.line([(xm, y + 34), (xm, y + 70)], HV, 2.0 + rot, alpha * marke[2]); o.dot((xm, y + 28), 6.5 + 3 * rot, HV, alpha * marke[2])
        o.text((xm, y + 76), marke[1], "Inter-Bold.otf", 17 + 4 * rot, HV, alpha * marke[2], "m", 2.0, shadow=False)

def weg(L, schritt=5.0):
    """Linienzug -> dichte Punkte (gleichmaessig) und Bogenlaenge."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], max(2, int(s[-1] / schritt)) + 1)
    return np.stack([np.interp(u, s, L[:, k]) for k in range(L.shape[1])], 1), u

def bogen(a, b, hoch, n=48):
    """Bogen von a nach b (3D), in der Mitte um `hoch` angehoben."""
    a, b = np.asarray(a, float), np.asarray(b, float); u = np.linspace(0, 1, n)[:, None]
    P = a + (b - a) * u; P[:, 2] += hoch * 4 * u[:, 0] * (1 - u[:, 0]); return P


class _Kachel(drei.Overlay):
    """Kleines Overlay (Tafel mit Schrift), das danach mit blase.einsetzen() auf Bruchteile genau ins Bild kommt."""
    def __init__(self, w, h):
        self.im = Image.new("RGBA", (int(math.ceil(w * drei.QS)) + 2, int(math.ceil(h * drei.QS)) + 2), (0, 0, 0, 0)); self.cam = None; self.used = False

_schilder = {}
def schild(o, p3, s, alpha=1.0, dx=70, dy=-60, size=30, fill=drei.TEXT, sub=None, subfill=None, dot=True):
    """Beschriftung an einem Weltpunkt auf dunkler Tafel (gut lesbar ueber hellem Stein). subfill: Farbe der zweiten Zeile (fett).
    Tafel, Linie und Punkt folgen dem Weltpunkt auf Bruchteile eines Bildpunkts genau (kein Zittern bei Kamerafahrt)."""
    if alpha <= 0.004: return
    import blase
    q = o.cam.px(p3)
    if q is None: return
    x, y = q[0], q[1]; tx, ty = x + dx, y + dy; QS = drei.QS; key = (s, sub, size, tuple(fill), None if subfill is None else tuple(subfill), QS)
    if key not in _schilder:
        f1 = drei.font("Inter-Bold.otf", size); w1 = (sum(f1.getlength(c) for c in s) + 1.5 * QS * (len(s) - 1)) / QS; ss = size * 0.74; w2 = 0
        if sub: f2 = drei.font("Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss); w2 = (sum(f2.getlength(c) for c in sub) + 0.8 * QS * (len(sub) - 1)) / QS
        w = max(w1, w2) + 36; h = size * 1.5 + (ss * 1.45 if sub else 0) + 8; k = _Kachel(w, h)
        k.plate((0, 0, w, h), 0.9); k.text((18, size * 0.22 + 4), s, "Inter-Bold.otf", size, fill, 1.0, "l", 1.5, shadow=False)
        if sub: k.text((18, size * 1.42 + 4), sub, "Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss, subfill or drei.TEXT_DIM, 1.0, "l", 0.8, shadow=False)
        _schilder[key] = (k.im, w, h)
    im, w, h = _schilder[key]; bx = tx if dx >= 0 else tx - w
    def strich(d, P):
        d.line([P(x, y), P(tx, ty)], fill=(*fill, int(230 * alpha)), width=max(1, int(round(2.0 * P.k))))
        if dot: r = 5.0 * P.k; c = P(x, y); d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(*fill, int(255 * alpha)))
    blase.fein(o, min(x, tx) - 8, min(y, ty) - 8, max(x, tx) + 8, max(y, ty) + 8, strich)
    blase.einsetzen(o, im, bx, ty - h / 2, alpha)

class Karte:
    """Landkarte im Kanalstil (dunkel, helle Kuestenlinie). Kuesten von heute (Natural Earth 1:10 Mio.). bild() zeichnet einen Ausschnitt."""
    def __init__(self):
        d = json.load(open(os.path.join(drei.ROOT, "data", "karte-mittelmeer.json")))
        self.land = [np.array(r, float) for r in d["land"]]; self.seen = [np.array(r, float) for r in d["seen"]]; self.fluss = [np.array(r, float) for r in d["fluss"]]
    def bild(self, lon0, lat0, breite):
        """Mitte (lon0, lat0), Bildbreite in Laengengraden. Gibt (Bild RGB in Overlay-Aufloesung, px(lon, lat) in Bildschirm-Pixeln 1920x1080)."""
        W, H, QS = drei.W, drei.H, drei.QS; c = math.cos(math.radians(lat0)); k = W * QS / (breite * c)
        def P(A): return np.stack([(A[:, 0] - lon0) * c * k + W * QS / 2, (lat0 - A[:, 1]) * k + H * QS / 2], 1)
        im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im); kueste = (104, 122, 152)
        def sichtbar(Q): return Q[:, 0].max() > 0 and Q[:, 0].min() < W * QS and Q[:, 1].max() > 0 and Q[:, 1].min() < H * QS
        Ls = [Q for Q in (P(A) for A in self.land) if sichtbar(Q)]
        for Q in Ls: dr.polygon([tuple(q) for q in Q], fill=(34, 42, 58))
        for Q in Ls: dr.line([tuple(q) for q in Q] + [tuple(Q[0])], fill=kueste, width=max(2, int(1.6 * QS)))
        for A in self.seen: dr.polygon([tuple(q) for q in P(A)], fill=(9, 14, 25), outline=kueste)
        for A in self.fluss: dr.line([tuple(q) for q in P(A)], fill=(70, 100, 142), width=max(2, int(1.6 * QS)))
        return im, (lambda lon, lat: (((lon - lon0) * c * k + W * QS / 2) / QS, ((lat0 - lat) * k + H * QS / 2) / QS))

def glatt(L, n=3):
    """Linienzug runden (Chaikin)."""
    L = np.asarray(L, float)
    for _ in range(n):
        Q = np.empty((2 * len(L) - 2, L.shape[1])); Q[0::2] = 0.75 * L[:-1] + 0.25 * L[1:]; Q[1::2] = 0.25 * L[:-1] + 0.75 * L[1:]; L = np.concatenate([L[:1], Q, L[-1:]])
    return L

def strich(o, P, anteil, col, breite=3.0, alpha=1.0, luecke=0.0):
    """Linie in Bildschirm-Pixeln bis `anteil` (0..1) ziehen; luecke > 0 = gestrichelt (Pixel)."""
    if alpha <= 0.004 or anteil <= 0: return None
    P = np.asarray(P, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); e = s[-1] * min(1.0, anteil)
    f = lambda u: (float(np.interp(u, s, P[:, 0])), float(np.interp(u, s, P[:, 1])))
    if luecke <= 0:
        k = s < e; o.line([tuple(p) for p in P[k]] + [f(e)], col, breite, alpha)
    else:
        u = 0.0
        while u < e: o.line([f(u), f(min(e, u + luecke * 1.4))], col, breite, alpha); u += luecke * 2.4
    return f(e)


def fahrt(keys, t):
    """Kamerafahrt OHNE Halt an den Schluesselbildern (kubische Hermite-Kurve; Abstand logarithmisch). keys wie campath."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) + [38.0] * (7 - len(k[1])) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
    M = np.zeros_like(V); M[1:-1] = (V[2:] - V[:-2]) / (T[2:] - T[:-2])[:, None]
    h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * h * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * h * M[i + 1]
    return drei.Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])

def blick(auge, az, el, d=20.0, fov=38.0):
    """Schluesselbild aus Augpunkt und Blickrichtung (el > 0 = nach unten, wie bei Cam)."""
    a, e = math.radians(az), math.radians(el)
    return (auge[0] + math.sin(a) * math.cos(e) * d, auge[1] + math.cos(a) * math.cos(e) * d, auge[2] - math.sin(e) * d, d, az, el, fov)


# ---------------------------------------------------------------------------------------------------------
# Figuren fuer Nahsichten (Lupe): Holzspielzeug-Stil aus innen.py, Gesichter nur angedeutet (glatter Kopf).
def _trafo(g, M):
    """Ganze Figur mit Matrix M versetzen/drehen; die Anhaenge (.hands, .head, .Hd, .T, .knees, .feet, .halt) wandern mit."""
    import innen; from drei import Geo
    q = innen.add(Geo(), g, M); pt = lambda p: None if p is None else (M @ np.append(np.asarray(p, float), 1.0))[:3]
    for k in ("hr", "s", "hip_z"):
        if hasattr(g, k): setattr(q, k, getattr(g, k))
    q.hands = [pt(p) for p in g.hands]; q.head = pt(g.head); q.Hd = M @ g.Hd; q.T = M @ g.T
    q.knees = [pt(p) for p in g.knees]; q.feet = [pt(p) for p in g.feet]; q.halt = pt(getattr(g, "halt", None))
    return q

def _rumpf_r(z):
    """Halbe Rumpfbreite (m bei 1,75) in der Hoehe z ueber dem Hueftgelenk (wie das Profil in innen.figur); nach vorn/hinten mal 0,66."""
    return np.interp(z, [-0.07, -0.02, 0.10, 0.28, 0.44, 0.52, 0.582, 0.615, 0.72], [0.170, 0.192, 0.187, 0.200, 0.225, 0.222, 0.170, 0.110, 0.100])

def _gewand(g, pfad, masse, col, saum=None, falten=0.045, seg=30, nf=9, ph=0.0, fein=4):
    """Stoffschlauch entlang eines Pfads in der x-z-Ebene (Taille -> Huefte -> Knie -> Knoechel): je Punkt (x, z) und (a, b) = halbe Tiefe
    und halbe Breite. Weiche Laengsfalten (zum Saum hin staerker), Saumstreifen in der Farbe saum."""
    import innen
    A = np.array([[p[0], p[1], m[0], m[1]] for p, m in zip(pfad, masse)], float); B = [A[0]]
    for a, b in zip(A[:-1], A[1:]):
        for u in np.linspace(0, 1, fein + 1)[1:]: B.append(a + (b - a) * u)
    B = innen._chaikin(np.array(B), 2); m = len(B); t = np.gradient(B[:, :2], axis=0); L = np.linalg.norm(t, axis=1); t /= np.maximum(L, 1e-9)[:, None]
    u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(B[:, :2], axis=0), axis=1))]); u /= max(u[-1], 1e-9)
    th = np.linspace(0, 2 * math.pi, seg, endpoint=False); P = np.zeros((m, seg, 3)); wel = np.sin(nf * th + ph) * (0.62 + 0.38 * np.sin(2 * th + 1.0 + ph))
    for i in range(m):
        f = 1.0 + falten * u[i] ** 1.4 * wel; a, b = B[i, 2] * f, B[i, 3] * f
        P[i, :, 0] = B[i, 0] - t[i, 1] * a * np.cos(th); P[i, :, 1] = b * np.sin(th); P[i, :, 2] = B[i, 1] + t[i, 0] * a * np.cos(th)
    c = np.asarray(col, float); C = np.zeros((m - 1, seg, 3)); sm = c * 0.80 if saum is None else np.asarray(saum, float)
    for i in range(m - 1):
        um = (u[i] + u[i + 1]) / 2; C[i] = c[None] * (0.955 + 0.045 * (1 - um) + 0.05 * um * wel)[:, None]
        if um > 0.955: C[i] = sm[None]
    innen.gitter(g, P, np.clip(C, 0, 1), wrap=True); return g

def _ueberwurf(g, T, s, col, unten=-0.52, arm_frei=True, bahnen=True):
    """Mantel (Himation) ueber der LINKEN Schulter: schraeges Band von der linken Schulter zur rechten Huefte und zurueck ueber den Ruecken,
    dazu eine Stoffbahn, die von der Schulter den Ruecken hinab faellt, und ein kurzes Ende vorn. T = Rumpfmatrix, unten = Saum (m ueber Huefte)."""
    import innen; from drei import Geo
    q = Geo(); c = np.asarray(col, float); n = 40; th = np.linspace(0, 2 * math.pi, n, endpoint=False); V = np.linspace(-1, 1, 7)
    zc = 0.335 + 0.235 * np.sin(th); hw = 0.082 + 0.026 * np.maximum(np.sin(th), 0); P = np.zeros((len(V), n, 3))
    def ort(tha, z, off):
        r = _rumpf_r(z); schulter = 0.088 * np.maximum(np.sin(tha), 0) ** 3 * np.clip((z - 0.36) / 0.10, 0, 1)
        return np.stack([(r * 0.66 + off + schulter * 0.25) * np.cos(tha) * s, (r + off + schulter) * np.sin(tha) * s, z * s], -1)
    for i, v in enumerate(V): P[i] = ort(th, zc + v * hw, 0.014 + 0.024 * (1 - v * v))
    C = np.repeat((c[None] * (0.93 + 0.07 * np.cos(5 * th + 0.6))[:, None])[None], len(V) - 1, 0)
    innen.gitter(q, P, np.clip(C, 0, 1), wrap=True)
    def bahn(t0, t1, z_oben, zu, weit, nfal, m=11, k=13):                      # haengende Stoffbahn zwischen den Winkeln t0..t1
        ta = np.linspace(math.radians(t0), math.radians(t1), k); B = np.zeros((m, k, 3)); Cb = np.zeros((m - 1, k - 1, 3))
        for i, w in enumerate(np.linspace(0, 1, m)):
            z = z_oben(ta) + (zu - z_oben(ta)) * w; r = np.maximum(_rumpf_r(np.maximum(z, 0.0)), 0.19) + 0.034 + weit * w + 0.012 * w * np.sin(nfal * ta + 0.8)
            sch = 0.088 * np.maximum(np.sin(ta), 0) ** 3 * np.clip((z - 0.36) / 0.10, 0, 1)
            B[i, :, 0] = (r * 0.70 + sch * 0.25) * np.cos(ta) * s; B[i, :, 1] = (r + sch) * np.sin(ta) * s; B[i, :, 2] = z * s
            if i < m - 1: Cb[i] = c[None] * (0.90 + 0.08 * np.cos(nfal * (ta[:-1] + ta[1:]) / 2 + 0.8))[:, None] * (0.80 if w > 0.90 else 1.0)
        innen.gitter(q, B, np.clip(Cb, 0, 1), wrap=False, out=(0, 0, 0.2 * s))
    zo = lambda ta: 0.335 + 0.235 * np.sin(ta)
    if bahnen: bahn(98, 205, zo, unten, 0.075, 7.0)                            # ueber den Ruecken hinab
    if arm_frei and bahnen: bahn(28, 74, lambda ta: zo(ta) - 0.02, max(unten, -0.30), 0.045, 9.0, k=8)   # kurzes Ende vorn links
    innen.add(g, q, T); return g

GANG = (0.70, 0.62, 0.075, 0.045, 0.30, 0.22, 0.04)     # Gehen im langen Gewand (wie innen.GAITS): Schritt 0,70 m (Doppelschritt 1,40 m = Geher.schritt: die Fuesse
                                                        # rutschen nicht mehr), Fuss weniger hoch, Armschwung kleiner (0,30 statt 0,45 rad) und Ellbogen lockerer
BAERTE = ((0.36, 0.26, 0.17), (0.25, 0.19, 0.14), (0.44, 0.33, 0.23), (0.56, 0.54, 0.51), (0.30, 0.22, 0.15), (0.25, 0.19, 0.14), (0.40, 0.29, 0.19),
          (0.70, 0.69, 0.66), (0.33, 0.25, 0.18), (0.48, 0.45, 0.42), (0.13, 0.11, 0.10))    # Braun, Dunkelbraun, Hellbraun, Grau …; Schwarz nur einmal unter elf
def bartfarbe(i): return BAERTE[(int(i) * 7 + 3) % len(BAERTE)]

def gewandfigur(h=1.72, kleid=(0.93, 0.91, 0.84), kopf=None, bart=(0.30, 0.26, 0.22), guertel=None, mantel=None, arms=None, turn=0.0, nod=0.0, walk=None, skin=None,
                haar=(0.20, 0.16, 0.12), zorn=0.0, sitz=None, reach=None, lean=None, liegend=None, kniend=False, gelagert=False, haltend=None, reiten=None,
                ueberwurf=None, kopfart="bund", sandalen=None, haarstil="kurz", saum=None, schaerpe=False, falten=0.045, nase=True, pole=None, tempo="walk", _pose=None):
    """Figur im langen Gewand (Blick nach +x, Fuesse auf z = 0). Gibt Geo zurueck mit .head (Kopfmitte), .hands (links, rechts), .Hd (Kopfmatrix),
    .halt (Punkt zwischen den Haenden bzw. die haltende Hand), .hr (Kopfradius).
    Kleidung: kleid = Farbe; guertel = Farbe der Schaerpe (schaerpe=True: zwei Enden haengen vorn herab); mantel = Ueberwurf ueber BEIDE Schultern;
      ueberwurf = Mantel ueber der LINKEN Schulter (Himation: Band schraeg ueber die Brust, Bahn den Ruecken hinab); saum = Farbe des Saumstreifens;
      sandalen = Farbe (Fuss hautfarben mit Sohle und Riemen); falten = Staerke der Laengsfalten im Rock.
    Kopf: kopf = Farbe der Kopfbedeckung, kopfart = "bund" (Kappe), "tuch" (bis in den Nacken) oder "turban"; bart = Farbe oder None;
      haar, haarstil ("kurz", "nacken", "lang" ...); nase = kleine Nase (zeigt die Kopfdrehung). Bart, Tuch, Turban und Nase sitzen an der
      Kopfmatrix und drehen mit turn (+ = nach links) und nod (+ = gesenkt). zorn 0..1 faerbt NUR den Kopf rot (Haende und Fuesse nicht).
    Posen (hoechstens eine; mit arms=/reach=/turn/nod kombinierbar):
      walk    = Phase des Gehzyklus 0..1 (wie innen.figur; der Rock folgt den Beinen).
      sitz    = Sitzhoehe in m (0.46 Hocker, 0.30 Polster): Guertel und Ueberwurf sitzen am Rumpf; ohne arms/reach liegen die Unterarme auf
                den Oberschenkeln; lean = Neigung nach vorn (Vorgabe im Sitzen 0.10, sonst 0).
      kniend  = True (aufrecht auf beiden Knien), "fersen" (sitzt auf den Fersen), "einbein" (ein Knie am Boden).
      liegend = "ruecken" | "seite" (schlafend, Knie angezogen, Gesicht nach +y) | "bauch": liegt auf z = 0, Fuesse bei x = 0, Kopf bei x ~ +h.
      gelagert = True oder Neigung zur Seite in Grad (Vorgabe 30): liegt zu Tisch wie in der Antike – Beine nach +x ausgestreckt, Rumpf zurueck-
                gelehnt und auf den LINKEN Ellbogen gestuetzt (links = +y), z = 0 ist die Liegeflaeche, das Becken liegt bei x = 0. Der rechte Arm
                ist frei (arms[1]); der Tisch steht also auf der Seite -y … +x.
      haltend = True (beide Unterarme vor dem Koerper, traegt etwas: Gegenstand an g.halt setzen), "l" oder "r" (ein Arm); auch im Gehen.
      reiten  = Sitzhoehe in m (Tierruecken, z. B. esel().sitz[2]): rittlings, Beine haengen beidseits herab. Tier und Reiter an denselben
                Ort setzen (Reiter um esel().sitz[0] nach vorn) – oder gleich esel_mit_reiter() nehmen."""
    import innen; from drei import Geo
    if tempo == "walk": tempo = GANG
    s = h / 1.75; sk = skin or innen.SKIN; hk = None
    if zorn > 0: hk = tuple(a_ + (b_ - a_) * zorn for a_, b_ in zip(sk, (0.86, 0.22, 0.16)))
    kw = dict(h=h, coat=kleid, legs=kleid, skirt=0, collar=False, hair=haar, style=haarstil, shoes=(0.42, 0.30, 0.20), turn=turn, nod=nod, skin=sk, skin_head=hk, sandalen=sandalen, tempo=tempo)
    if pole is not None: kw["pole"] = pole
    pose = "steh"; roll = 0.0
    if liegend: pose = "lieg_" + (liegend if isinstance(liegend, str) else "ruecken")
    elif gelagert: pose = "gelagert"; roll = math.radians(30.0 if gelagert is True else float(gelagert))
    elif reiten is not None: pose = "reiten"
    elif kniend: pose = "knie_" + (kniend if isinstance(kniend, str) else "auf")
    elif sitz is not None: pose = "sitz"
    if lean is None: lean = 0.10 if pose == "sitz" else 0.0
    if pose == "sitz": kw.update(sit=True, seat=sitz)
    elif pose == "reiten": kw.update(sit=True, seat=reiten, beine=((0.25, -0.30), (0.20, -0.70), 0.15), gratsche=0.17)
    elif pose == "knie_auf": kw.update(sit=True, seat=0.41 * s, beine=((0.12, -0.40), (-0.30, -0.43), math.pi))
    elif pose == "knie_fersen": kw.update(sit=True, seat=0.16 * s, beine=((0.40, -0.19), (0.02, -0.19), math.pi))
    elif pose == "knie_einbein": kw.update(kneel=True)
    elif pose == "lieg_seite": kw.update(sit=True, seat=0.79 * s, beine=((0.30, -0.30), (0.12, -0.66), 0.3)); kw["nod"] = nod + 0.15
    elif pose == "gelagert": kw.update(sit=True, seat=0.02 * s, beine=((0.405, 0.085), (0.80, -0.03), -0.9)); lean = lean - 0.82; kw["nod"] = nod + 0.68
    elif walk is not None: kw["walk"] = walk
    kw["lean"] = lean
    if _pose is not None: pose = "misch"; kw.pop("walk", None); kw.update(_pose["kw"])          # stufenlos zwischen zwei Posen (pose_misch)
    hip = (kw["seat"] + 0.09 * s) if kw.get("sit") else None
    # Arme: Vorgaben je Pose, wenn die Szene nichts verlangt
    if reach is not None: kw["reach"] = reach
    if arms is not None: kw["arms"] = arms
    if haltend:
        A = list(arms) if arms is not None else [None, None]
        for k_, nm in enumerate("lr"):
            if haltend is True or haltend == nm: A[k_] = (0.22, 1.42)
            elif A[k_] is None: A[k_] = (0.08, 0.15)
        kw["arms"] = tuple(A)
    elif arms is None and reach is None:
        if pose == "sitz": kw["reach"] = ((0.31 * s, 0.115 * s, hip + 0.125 * s), (0.31 * s, -0.115 * s, hip + 0.125 * s)); kw["pole"] = ((-0.2, 0.9, -0.5), (-0.2, -0.9, -0.5))
        elif pose == "reiten": kw["arms"] = ((0.45, 1.15), (0.45, 1.15))
        elif pose == "knie_auf": kw["arms"] = ((0.75, 1.55), (0.75, 1.55))                       # Haende vor der Brust
        elif pose == "knie_fersen": kw["arms"] = ((0.30, 0.75), (0.30, 0.75))
        elif pose == "lieg_ruecken": kw["arms"] = ((0.02, 0.10), (0, 0)); kw["spread"] = 0.12; kw["reach"] = (None, (0.150 * s, -0.03 * s, 1.03 * s)); kw["pole"] = (None, (0.1, -1.0, -0.2))   # eine Hand auf dem Bauch
        elif pose == "lieg_bauch": kw["arms"] = ((2.75, 0.25), (0.10, 0.20)); kw["spread"] = 0.25     # ein Arm nach oben geworfen
        elif pose == "lieg_seite": kw["arms"] = ((0.75, 0.95), (1.05, 1.90))
    if pose == "gelagert" and (reach is None or reach[0] is None):                              # der linke Ellbogen stuetzt auf der Liege
        c_, s_ = math.cos(roll), math.sin(roll); T0 = innen.tr(0, 0, hip) @ innen.ry(lean); S = (T0 @ np.array([0, 0.245 * s, 0.50 * s, 1.0]))[:3]
        ab = np.array([0.0, s_, -c_]); l1 = 0.30 * s                                               # ab = "unten" in Figurkoordinaten
        D = float(-ab @ S) - (float(-ab @ np.array([0, 0.20 * s, hip])) - 0.09 * s) - 0.062 * s; D = min(max(D, 0.05 * s), l1)   # Schulter ueber der Liege
        el = S + ab * D + np.array([-0.85, 0.53 * c_, 0.53 * s_]) * math.sqrt(max(l1 * l1 - D * D, 0.0)); ha = el + np.array([0.90, -0.42 * c_, -0.42 * s_]) * 0.30 * s
        A = kw.get("arms") or (None, None); kw["arms"] = ((0, 0), A[1] if A[1] is not None else (0.30, 0.55))
        kw["reach"] = (tuple(ha), None if reach is None else reach[1]); kw["pole"] = (tuple(ab), None)
    g = innen.figur(**kw); Tm = g.T; hip = g.hip_z; d = tuple(c * 0.90 for c in kleid); kn = (g.knees[0] + g.knees[1]) / 2; fu = (g.feet[0] + g.feet[1]) / 2
    wt = (Tm @ np.array([0, 0, 0.11 * s, 1.0]))[:3]; top = ((wt[0], wt[2]), (0.134 * s, 0.196 * s)); dkn = abs(g.knees[0][0] - g.knees[1][0]) / 2; dfu = abs(g.feet[0][0] - g.feet[1][0]) / 2
    # Rock: Stoffschlauch von der Taille an den Beinen entlang
    if pose == "misch":
        (pa, ma, fa), (pb, mb, fb) = [_rock_pfad(q_, top, hip, kn, fu, s, dkn, dfu) for q_ in _pose["rock"]]; u_ = _pose["u"]; L_ = lambda a_, b_: [tuple(np.asarray(x_, float) + (np.asarray(y_, float) - np.asarray(x_, float)) * u_) for x_, y_ in zip(a_, b_)]
        _gewand(g, L_(pa, pb), L_(ma, mb), d, saum, falten * (fa + (fb - fa) * u_))
    elif pose in ("steh", "lieg_ruecken", "lieg_bauch"):
        fl = 0.80 if pose != "steh" else 1.0                                                    # liegend faellt der Stoff flacher
        _gewand(g, [top[0], (0.0, hip - 0.02 * s), (kn[0], kn[2]), (fu[0], 0.045 * s)], [top[1], (0.160 * s * fl, 0.212 * s), ((0.196 * fl) * s + dkn * 0.8, 0.250 * s), ((0.236 * fl) * s + dfu * 0.75, 0.296 * s)], d, saum, falten)
    elif pose in ("sitz", "lieg_seite"):
        e = (g.feet[0] + g.feet[1]) / 2 - kn; e = e / max(np.linalg.norm(e), 1e-9); en = fu + e * 0.01 * s
        _gewand(g, [top[0], (-0.02 * s, hip + 0.01 * s), (kn[0] + 0.01 * s, kn[2] + 0.012 * s), (en[0], en[2])], [top[1], (0.150 * s, 0.215 * s), (0.122 * s, 0.224 * s), (0.132 * s, 0.240 * s)], d, saum, falten * 0.7)
    elif pose == "gelagert":
        _gewand(g, [top[0], (-0.03 * s, hip), (kn[0], kn[2] + 0.01 * s), (fu[0] - 0.04 * s, fu[2] + 0.01 * s)], [top[1], (0.150 * s, 0.215 * s), (0.120 * s, 0.220 * s), (0.118 * s, 0.215 * s)], d, saum, falten * 0.7)
    elif pose == "reiten":
        _gewand(g, [top[0], (-0.02 * s, hip), (kn[0] + 0.03 * s, kn[2] - 0.02 * s)], [top[1], (0.155 * s, 0.250 * s), (0.125 * s, 0.335 * s)], d, saum, falten * 0.5, fein=5)
        for k_ in (0, 1): innen.capsule(g, g.knees[k_] + np.array([0, 0, 0.03 * s]), g.knees[k_] + (g.feet[k_] - g.knees[k_]) * 0.62, 0.098 * s, 0.108 * s, d, 14)
    elif pose == "knie_fersen":
        _gewand(g, [top[0], (-0.03 * s, hip), (0.22 * s, 0.14 * s), (0.50 * s, 0.085 * s)], [top[1], (0.185 * s, 0.230 * s), (0.150 * s, 0.245 * s), (0.110 * s, 0.240 * s)], d, saum, falten * 0.5)
    else:                                                                                       # aufrecht kniend / ein Knie: Zelt bis zum Boden
        _gewand(g, [top[0], (0.0, hip), (-0.085 * s, 0.035 * s)], [top[1], (0.170 * s, 0.218 * s), (0.325 * s, 0.275 * s)], d, saum, falten)
    kurz = pose in ("sitz", "reiten", "knie_fersen", "gelagert", "lieg_seite"); kz = 1.0 if kurz else 0.0
    if pose == "misch": kz = float(_pose["kurz"]); kurz = kz > 0.5
    if guertel is not None:
        gt = Geo(); gt.revolve(innen._chaikin([(0.196 * s, 0.085 * s), (0.209 * s, 0.105 * s), (0.211 * s, 0.185 * s), (0.200 * s, 0.215 * s), (0.188 * s, 0.218 * s)], 1), 24, guertel); innen.add(g, gt, Tm @ innen.sc(0.715, 1, 1))
        if schaerpe and not kurz:                                                               # zwei Enden der Schaerpe, vorn links, mit Fransenrand
            for yo, zl, w_ in ((0.045, 0.40, 0.050), (0.098, 0.33, 0.044)):
                M_ = Tm @ innen.tr(0.146 * s, yo * s, 0.10 * s) @ innen.ry(-0.135); innen.rbox(g, (M_ @ np.array([0, -w_ * s / 2, -zl * s, 1]))[:3], (M_ @ np.array([0.014 * s, w_ * s / 2, 0.0, 1]))[:3], guertel, 0.004)
                innen.rbox(g, (M_ @ np.array([-0.001, -w_ * s / 2, -(zl + 0.03) * s, 1]))[:3], (M_ @ np.array([0.015 * s, w_ * s / 2, -zl * s, 1]))[:3], tuple(c * 0.7 for c in guertel), 0.004)
    if mantel is not None:
        zu = -0.16 * (1.0 - kz); mt = Geo(); mt.revolve(innen._chaikin([(0.10 * s, 0.62 * s), (0.25 * s, 0.56 * s), (0.275 * s, 0.32 * s), (0.272 * s, (zu + 0.03) * s), (0.25 * s, zu * s)], 2), 22, mantel); innen.add(g, mt, Tm @ innen.sc(0.72, 1.02, 1))
    if ueberwurf is not None: _ueberwurf(g, Tm, s, ueberwurf, unten=-0.52 + 0.47 * kz, arm_frei=(reach is None and "reach" not in kw) or pose == "sitz", bahnen=pose not in ("gelagert", "lieg_seite", "lieg_ruecken", "lieg_bauch"))
    Hd = g.Hd; hr = g.hr; E = lambda *a: Geo().sphere((0, 0, 0), 1.0, a[0], 0.0, a[1] if len(a) > 1 else 16, a[2] if len(a) > 2 else 10)
    if nase: innen.add(g, E(tuple(c * 0.97 for c in (hk or sk)), 10, 6), Hd @ innen.tr(hr * 0.93, 0, -hr * 0.10) @ innen.sc(hr * 0.15, hr * 0.12, hr * 0.20))
    if bart is not None:                                                                        # Kinnbart + Backenbart, sitzt am Kopf
        innen.add(g, E(bart, 18, 10), Hd @ innen.tr(hr * 0.20, 0, -hr * 0.68) @ innen.sc(hr * 0.72, hr * 0.63, hr * 0.36))          # 5. Runde: an den Wangen schmaler (keine 'Maske')
        innen.add(g, E(tuple(c * 0.92 for c in bart), 16, 10), Hd @ innen.tr(hr * 0.36, 0, -hr * 0.98) @ innen.sc(hr * 0.52, hr * 0.50, hr * 0.42))
    if nase:                                                                                    # Augen: zwei kleine dunkle Punkte (Gesicht nur angedeutet)
        for sy in (1, -1): innen.add(g, E((0.10, 0.08, 0.07), 8, 6), Hd @ innen.tr(hr * 0.885, sy * hr * 0.34, hr * 0.12) @ innen.sc(hr * 0.055, hr * 0.068, hr * 0.082))
    if kopf is not None:
        if kopfart == "turban":
            tb = Geo(); tb.revolve(innen._chaikin([(0.80, 0.16), (1.17, 0.28), (1.24, 0.56), (1.12, 0.86), (0.80, 1.09), (0.40, 1.21), (1e-3, 1.23)], 2), 26, kopf)
            tb.revolve(innen._chaikin([(1.16, 0.26), (1.27, 0.36), (1.27, 0.47), (1.20, 0.56)], 1), 26, guertel if guertel is not None else tuple(c * 0.8 for c in kopf))
            innen.add(g, tb, Hd @ innen.ry(-0.14) @ innen.sc(hr * 0.98, hr * 0.96, hr))
        else:
            innen.add(g, E(kopf, 18, 10), Hd @ innen.tr(-hr * 0.10, 0, hr * 0.52) @ innen.sc(hr * 1.12, hr * 1.12, hr * 0.80))
            if kopfart == "tuch": innen.add(g, E(tuple(c * 0.94 for c in kopf), 18, 10), Hd @ innen.tr(-hr * 0.42, 0, -hr * 0.30) @ innen.sc(hr * 0.80, hr * 1.04, hr * 1.10))
    hh = [np.asarray(p, float) for p in g.hands]; g.halt = hh[0] if haltend == "l" else hh[1] if haltend == "r" else (hh[0] + hh[1]) / 2
    # Lage im Raum
    M = None
    if pose == "lieg_ruecken": M = innen.rz(math.pi) @ innen.ry(-math.pi / 2)
    elif pose == "lieg_bauch": M = innen.ry(math.pi / 2)
    elif pose == "lieg_seite": M = np.array([[0, 0, 1.0, 0], [1.0, 0, 0, 0], [0, 1.0, 0, 0], [0, 0, 0, 1.0]])
    elif pose == "gelagert": M = innen.rx(roll)
    if M is not None:
        if pose == "gelagert" and (M @ np.array([0, 1, 0, 0]))[2] > 0: M = innen.rx(-roll)        # links (+y) muss nach unten
        g = _trafo(g, M); zmin = float(g.data()[:, 2].min()); x0 = 0.0
        if pose.startswith("lieg"): x0 = -float(g.data()[:, 0].min())
        g = _trafo(g, innen.tr(x0, 0, -zmin))
    return g

def _rock_pfad(pose, top, hip, kn, fu, s, dkn, dfu):
    """Rockpfad (4 Punkte) und Masse fuer eine Pose am GEGEBENEN Skelett (wie die Zweige in gewandfigur) -> (pfad, masse, Faltenfaktor)."""
    if pose == "sitz":
        e = fu - kn; e = e / max(np.linalg.norm(e), 1e-9); en = fu + e * 0.01 * s
        return [top[0], (-0.02 * s, hip + 0.01 * s), (kn[0] + 0.01 * s, kn[2] + 0.012 * s), (en[0], en[2])], [top[1], (0.150 * s, 0.215 * s), (0.122 * s, 0.224 * s), (0.132 * s, 0.240 * s)], 0.7
    if pose == "fersen": return [top[0], (-0.03 * s, hip), (0.22 * s, 0.14 * s), (0.50 * s, 0.085 * s)], [top[1], (0.185 * s, 0.230 * s), (0.150 * s, 0.245 * s), (0.110 * s, 0.240 * s)], 0.5
    if pose == "knie": return [top[0], (0.0, hip), (-0.0425 * s, (hip + 0.035 * s) / 2), (-0.085 * s, 0.035 * s)], [top[1], (0.170 * s, 0.218 * s), (0.2475 * s, 0.2465 * s), (0.325 * s, 0.275 * s)], 1.0
    return [top[0], (0.0, hip - 0.02 * s), (kn[0], kn[2]), (fu[0], 0.045 * s)], [top[1], (0.160 * s, 0.212 * s), (0.196 * s + dkn * 0.8, 0.250 * s), (0.236 * s + dfu * 0.75, 0.296 * s)], 1.0

_POSEN = {"steh": dict(hip=0.88, knie=(0.0, -0.42), fuss=(0.0, -0.81), zehen=0.0, lean=0.0, arms=((0.08, 0.15), (0.08, 0.15)), kurz=0.0, nod=0.0),
          "sitz": dict(hip=None, knie=(0.43, -0.02), fuss=(0.46, None), zehen=0.0, lean=0.10, arms=((-0.05, 1.25), (-0.05, 1.25)), kurz=1.0, nod=0.0),
          "knie": dict(hip=0.50, knie=(0.12, -0.40), fuss=(-0.30, -0.43), zehen=math.pi, lean=0.0, arms=((0.75, 1.55), (0.75, 1.55)), kurz=0.0, nod=0.0),
          "fersen": dict(hip=0.25, knie=(0.40, -0.19), fuss=(0.02, -0.19), zehen=math.pi, lean=0.0, arms=((0.30, 0.75), (0.30, 0.75)), kurz=1.0, nod=0.0)}

def pose_misch(a="steh", b="sitz", u=0.5, figur=None, fest="b", **kw):
    """STUFENLOSE POSEN (6. Runde): eine Figur irgendwo ZWISCHEN zwei Posen. u = 0 ist Pose a, u = 1 Pose b; dazwischen werden die Gelenk-
    winkel (Oberschenkel, Unterschenkel, Fuss, Rumpfneigung, Arme, Kopf) gemischt – die Glieder behalten ihre Laenge, die Fuesse bleiben am
    Boden, die Huefte senkt sich von selbst, der Rock folgt den Beinen, und in der Mitte beugt sich der Rumpf etwas vor (wie beim Hinsetzen).
        a, b   = "steh" | "sitz" | "knie" (aufrecht auf beiden Knien) | "fersen" (Fersensitz) – oder ein dict mit pose= und eigenen Werten:
                 dict(pose="sitz", sitz=0.30, arms=((0.2, 1.0), (0.2, 1.0)), nod=0.3, turn=0.0, lean=0.15)   (sitz = Sitzhoehe in m)
        figur  = pilger_figur (Vorgabe) | jesus_figur | kaiphas_figur | gewandfigur ...; kw gehen dorthin (i=3, frau=True, h=1.7 ...)
        fest   = "b": die Fuesse stehen dort, wo sie in Pose b stehen (die Figur setzt sich an Ort und Stelle; bei u = 1 liegt die Huefte
                 bei x = 0 wie bei gewandfigur(sitz=...)); "a": Fuesse wie in Pose a; None: Huefte bleibt bei x = 0.
    Aufruf je Bild (u weich fuehren, z. B. u = drei.ease(ramp(ta, t0, t0 + 1.6))):
        g = KG.pose_misch("steh", "sitz", u, i=2);  R.draw(R.mesh(g), M=innen.place(x, y, z, ang))        # einfach, aber baut je Bild ein Netz
        F = KG.PosenFolge(W, "steh", "knie", n=24, i=2);  F.draw(u, x, y, z, ang)                        # besser: 25 Stufen einmal bauen
    Fuer die Ruhelage davor/danach dieselbe Folge mit u = 0 bzw. 1 zeichnen (nicht auf gewandfigur(sitz=..) umschalten: dort liegen die Haende
    per Greifziel auf den Oberschenkeln, hier per Winkel – ein kleiner Sprung). Schaerpen-Enden (Kaiphas) schalten bei u = 0,5.
    Allgemeiner Weg fuer ZWEI NETZE GLEICHER BAUART (gleiche Eckpunktzahl): netz_misch(g0, g1, u) mischt Eckpunkt fuer Eckpunkt."""
    import innen
    A = dict(_POSEN[a if isinstance(a, str) else a.get("pose", "steh")]); B = dict(_POSEN[b if isinstance(b, str) else b.get("pose", "steh")])
    na = a if isinstance(a, str) else a.get("pose", "steh"); nb = b if isinstance(b, str) else b.get("pose", "steh")
    if not isinstance(a, str): A.update({k_: v_ for k_, v_ in a.items() if k_ != "pose"})
    if not isinstance(b, str): B.update({k_: v_ for k_, v_ in b.items() if k_ != "pose"})
    u = float(np.clip(u, 0.0, 1.0)); fn = figur or pilger_figur; L = lambda x_, y_: x_ + (y_ - x_) * u
    h = kw.get("h", 1.74 if fn in (jesus_figur, kaiphas_figur) else 1.72 if fn is gewandfigur else 1.68)
    if fn is pilger_figur: h = (h if h < 1.4 else 1.2) if kw.get("kind") else h - 0.08 if kw.get("frau") else h
    s = h / 1.75
    def skel(P):                                                              # -> Winkel/Laengen von Ober- und Unterschenkel, Fusshoehe (m bei 1,75)
        hip = P["hip"] if P["hip"] is not None else P.get("sitz", 0.46) / s + 0.09; kx, kz = P["knie"]; fx, fz = P["fuss"]
        if fz is None: fz = 0.07 - hip
        return dict(w1=math.atan2(kx, -kz), l1=math.hypot(kx, kz), w2=math.atan2(fx - kx, -(fz - kz)), l2=math.hypot(fx - kx, fz - kz), fz=hip + fz, fx=fx)
    Sa, Sb = skel(A), skel(B); w1 = L(Sa["w1"], Sb["w1"]); w2 = L(Sa["w2"], Sb["w2"]); l1 = L(Sa["l1"], Sb["l1"]); l2 = L(Sa["l2"], Sb["l2"]); uz = float(np.clip((u - 0.55) / 0.45, 0, 1)) if B["zehen"] > A["zehen"] else float(np.clip(u / 0.45, 0, 1)); uz = uz * uz * (3 - 2 * uz)
    ze = A["zehen"] + (B["zehen"] - A["zehen"]) * uz                    # der Fuss kippt erst, wenn das Knie fast unten ist (bzw. gleich beim Aufstehen)
    kx, kz = l1 * math.sin(w1), -l1 * math.cos(w1); fx, fz = kx + l2 * math.sin(w2), kz - l2 * math.cos(w2)
    hip = max(L(Sa["fz"], Sb["fz"]) + 0.13 * max(0.0, math.sin(ze)) - fz, 0.085 - kz)   # Fuss am Boden (auf den Zehen etwas hoeher), Knie nie unter dem Boden -> Hueftgelenk
    bogen_ = math.sin(math.pi * u); vor = 0.22 if "sitz" in (na, nb) else 0.12 if na != nb else 0.0
    arms = tuple((L(A["arms"][k_][0], B["arms"][k_][0]), L(A["arms"][k_][1], B["arms"][k_][1])) for k_ in (0, 1))
    pk = dict(kw=dict(sit=True, seat=(hip - 0.09) * s, beine=((kx, kz), (fx, fz), ze)), rock=(na, nb), u=u, kurz=L(A["kurz"], B["kurz"]))
    kw2 = dict(kw); kw2.pop("walk", None)
    kw2.update(arms=arms, lean=L(A["lean"], B["lean"]) + vor * bogen_, nod=L(A["nod"], B["nod"]) + 0.5 * vor * bogen_, turn=L(A.get("turn", 0.0), B.get("turn", 0.0)), _pose=pk)
    g = fn(**kw2); dx = 0.0 if fest is None else ((Sb["fx"] if fest == "b" else Sa["fx"]) - fx) * s
    if abs(dx) > 1e-6: g = _trafo(g, innen.tr(dx, 0, 0))
    g.dx = dx; g.u = u; return g

def netz_misch(g0, g1, u):
    """Zwei Netze GLEICHER Bauart (dieselbe Funktion, dieselben Teile, nur andere Winkel/Masse -> gleiche Eckpunktzahl) Eckpunkt fuer Eckpunkt
    mischen: Orte und Farben linear, Normalen neu genormt. Gibt Eckpunktdaten (n, 10) zurueck -> R.mesh(...). Gut fuer kleine Aenderungen
    (Kopf heben, Arm heben um < 40 Grad, Tuer, Deckel); bei grossen Drehungen schrumpfen die Glieder unterwegs – dann pose_misch nehmen
    oder ueber eine Zwischenpose gehen. Beispiel: d = KG.netz_misch(KG.pilger_figur(1, nod=0.4), KG.pilger_figur(1, nod=-0.2), u)."""
    d0 = g0.data() if hasattr(g0, "data") else np.asarray(g0, np.float32); d1 = g1.data() if hasattr(g1, "data") else np.asarray(g1, np.float32)
    if d0.shape != d1.shape: raise ValueError("netz_misch: Netze haben verschiedene Bauart (%d / %d Eckpunkte)" % (len(d0), len(d1)))
    u = float(np.clip(u, 0, 1)); d = d0 + (d1 - d0) * u; n = np.linalg.norm(d[:, 3:6], axis=1, keepdims=True); d[:, 3:6] /= np.maximum(n, 1e-9); return d.astype(np.float32)

class PosenFolge:
    """n + 1 Stufen von pose_misch(a, b, ...) als Netze (beim ersten Gebrauch gebaut). F = KG.PosenFolge(W, "steh", "sitz", n=24, i=2)
    F.draw(u, x, y, z, ang, **kw)   zeichnet die Stufe zu u (0..1); kw wie R.draw (emis, glow ...). F.figur(u) = das Geo (Haende, Kopf ...)."""
    def __init__(self, W, a="steh", b="sitz", n=24, **kw):
        self.R = W.R if hasattr(W, "R") else W; self.a, self.b, self.n, self.kw = a, b, int(n), kw; self._g = {}; self._m = {}
    def _k(self, u): return int(round(float(np.clip(u, 0, 1)) * self.n))
    def figur(self, u):
        k = self._k(u)
        if k not in self._g: self._g[k] = pose_misch(self.a, self.b, k / self.n, **self.kw)
        return self._g[k]
    def netz(self, u):
        k = self._k(u)
        if k not in self._m: self._m[k] = self.R.mesh(self.figur(u))
        return self._m[k]
    def draw(self, u, x, y, z, ang, **kw):
        import innen; self.R.draw(self.netz(u), M=innen.place(x, y, z, ang), **kw)

def ruhe_M(i, t, staerke=1.0, hoch=0.0):
    """LEBEN IM STEHEN (6. Runde): kleine Zusatzmatrix fuer eine stehende/sitzende Figur – sie verlagert langsam das Gewicht (neigt sich um
    etwa 1 Grad aus den Fuessen) und dreht sich ein wenig um die Hochachse (+-2,5 Grad); jede Figur i mit eigener Phase und eigenem Tempo
    (0,2–0,45 Hz). Die Fuesse (z = hoch in Figurkoordinaten) bleiben stehen, nichts durchdringt etwas.
        R.draw(netz, M=innen.place(x, y, z, ang) @ KG.ruhe_M(i, t))            # i = Nummer der Figur, t = Szenenzeit in s
    staerke 0..2 (0 = still). Fuer Sitzende hoch = Sitzhoehe (dann schwankt nur der Oberkoerper sichtbar)."""
    r = np.random.default_rng(1000 + int(i)); f1, f2, f3 = r.uniform(0.20, 0.45, 3); p1, p2, p3 = r.uniform(0, 6.283, 3); st = float(staerke)
    sx = 0.016 * st * math.sin(6.283 * f1 * t + p1) + 0.006 * st * math.sin(6.283 * f1 * 2.3 * t + p2); sy = 0.020 * st * math.sin(6.283 * f2 * t + p2)
    w = 0.045 * st * math.sin(6.283 * f3 * 0.7 * t + p3); c, s_ = math.cos(w), math.sin(w)
    M = np.array([[c, -s_, sx, -sx * hoch], [s_, c, sy, -sy * hoch], [0, 0, 1.0, 0], [0, 0, 0, 1.0]]); return M

def _ruhe_gruppe(k, t, z0, staerke=1.0):
    """Wie ruhe_M, aber fuer ein ganzes Teilnetz in Weltkoordinaten (viele Figuren auf Hoehe z0): nur Neigen aus den Fuessen (Scherung)."""
    r = np.random.default_rng(2000 + int(k)); f1, f2 = r.uniform(0.20, 0.45, 2); p1, p2, p3 = r.uniform(0, 6.283, 3); st = float(staerke)
    sx = 0.017 * st * math.sin(6.283 * f1 * t + p1) + 0.007 * st * math.sin(6.283 * f2 * 2.1 * t + p3); sy = 0.017 * st * math.sin(6.283 * f2 * t + p2) + 0.007 * st * math.sin(6.283 * f1 * 1.7 * t + p3)
    M = np.eye(4); M[0, 2] = sx; M[0, 3] = -sx * z0; M[1, 2] = sy; M[1, 3] = -sy * z0; return M

def kaiphas_figur(nod=-0.22, turn=0.0, **kw):
    """Am Werktag weisses Leinen mit bunter Schaerpe (zwei Enden haengen vorn) und gewickeltem Kopfbund mit farbigem Band (der Ornat liegt in
    der Antonia). nod < 0 = Kopf gehoben, turn = Kopf gedreht (Bart und Kopfbund drehen mit). Alle Posen von gewandfigur() moeglich."""
    if "sitz" not in kw and not any(kw.get(k_) for k_ in ("liegend", "kniend", "gelagert", "haltend", "reiten")) and kw.get("walk") is None: kw.setdefault("arms", ((0.05, 0.35), (0.05, 0.35)))
    a = dict(kopf=(0.97, 0.96, 0.92), kopfart="turban", bart=(0.42, 0.40, 0.38), guertel=(0.42, 0.22, 0.50), schaerpe=True, saum=(0.36, 0.30, 0.56), sandalen=(0.30, 0.20, 0.13)); a.update(kw)
    return gewandfigur(1.74, (0.95, 0.94, 0.88), nod=nod, turn=turn, **a)

def soldat_figur(walk=None, fern=False, speer=True, schild=True, tempo="walk", **kw):
    """Hilfstruppen-Soldat: rote Tunika (Rot = Rom), Kettenhemd, Helm, ovaler Schild am linken Arm (die Hand liegt HINTER dem Schild),
    Lanze senkrecht in der rechten Faust. Blick nach +x. Ohne Argumente wie bisher.
    walk = Phase des Gehzyklus (die Arme halten Schild und Lanze still). fern=True: fuer die Vogelperspektive und kleine Abbildung – roter
    Helmbusch quer, roter Mantel (sagum) auf den Schultern, groesserer, heller Schild, der oben etwas nach aussen kippt (von oben als Oval zu
    sehen), dickere Lanze mit heller Spitze: auch 12 Bildpunkte gross noch Helm, Schild, Speer. speer/schild=False: ohne (z. B. mit Hammer, Geissel)."""
    import innen; from drei import Geo
    rot = (0.72, 0.12, 0.09); sx, sy = 0.24, -0.27
    if tempo == "walk": tempo = GANG
    g = innen.figur(h=1.74, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17),
                    reach=kw.pop("reach", ((0.17, 0.30, 1.06) if schild else None, (sx - 0.045, sy, 1.12) if speer else None)), walk=walk, tempo=tempo, **kw)
    T = g.T @ innen.tr(0, 0, -0.88)                                                                   # Tunika, Kettenhemd, Mantel sitzen am Rumpf (heben sich im Gehen mit)
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, T @ innen.sc(0.74, 1, 1))     # Tunika bis ans Knie
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, T @ innen.sc(0.70, 1.02, 1))        # Kettenhemd
    hr = g.hr; E = lambda c, a_=18, b_=10: Geo().sphere((0, 0, 0), 1.0, c, 0.0, a_, b_)
    innen.add(g, E((0.66, 0.64, 0.60) if fern else (0.62, 0.60, 0.56)), g.Hd @ innen.tr(-hr * 0.08, 0, hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))            # Helm
    if fern:
        innen.add(g, E((0.80, 0.14, 0.10), 14, 8), g.Hd @ innen.tr(-hr * 0.08, 0, hr * 1.30) @ innen.sc(hr * 0.22, hr * 1.25, hr * 0.42))                                # Helmbusch quer
        innen.add(g, E((0.66, 0.11, 0.09), 14, 8), T @ innen.tr(-0.10, 0, 1.36) @ innen.sc(0.20, 0.30, 0.16))                                                            # Mantel auf den Schultern
        innen.rbox(g, (-0.26, -0.24, 0.62), (-0.15, 0.24, 1.38), (0.62, 0.10, 0.08), 0.04)                                                                               # … und den Ruecken hinab
    if schild:
        if fern:
            M = innen.tr(0.30, 0.40, 1.00) @ innen.rx(-0.45)
            innen.add(g, E((0.80, 0.20, 0.12), 24, 12), M @ innen.sc(0.075, 0.42, 0.66)); innen.add(g, E((0.92, 0.80, 0.40), 12, 6), M @ innen.tr(0.07, 0, 0) @ innen.sc(0.06, 0.12, 0.12))
            innen.add(g, E((0.92, 0.80, 0.40), 20, 6), M @ innen.sc(0.068, 0.445, 0.69))                                                                                 # heller Rand
        else:
            innen.add(g, E((0.58, 0.16, 0.10), 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))                          # ovaler Schild vor Arm und Hand
            innen.add(g, E((0.70, 0.62, 0.36), 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))                           # Schildbuckel
    if speer:
        rr = 0.034 if fern else 0.017
        innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), rr, rr, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62 + 0.2 * fern), 0.035 + 0.035 * fern, 0.004, (0.86, 0.86, 0.88) if fern else (0.78, 0.78, 0.80), 8)   # Lanze in der Faust
    return g

def geisselfigur(h=1.74, striemen=0.0, kranz=False, tuch=(0.86, 0.82, 0.74), skin=None, haar=(0.19, 0.13, 0.09), bart=(0.20, 0.15, 0.11), walk=None, tempo="walk", seed=3, **kw):
    """Mann mit nacktem Oberkoerper und Lendentuch (Geisselung, Weg zum Kreuz, am Kreuz). Blick nach +x, Fuesse auf z = 0, barfuss.
    striemen = 0..1: stilisierte Spuren der Geisselung – duenne dunkelrote Streifen schraeg ueber Ruecken, Schultern und (weniger) Brust; kein
    Blut, keine Wunden. kranz=True: Dornenkranz (dunkler Reif) um den Kopf. Weitere Argumente wie innen.figur: lean (vorgebeugt), arms, reach,
    nod, turn, kneel, sit/seat, pole. Gibt Geo zurueck mit .head .hands .Hd .T .hr (wie innen.figur)."""
    import innen; from drei import Geo
    sk = skin or innen.SKIN; s = h / 1.75
    if tempo == "walk": tempo = GANG
    g = innen.figur(h=h, coat=sk, legs=sk, collar=False, hair=haar, style="nacken", shoes=sk, skin=sk, walk=walk, tempo=tempo, **kw)
    lt = Geo(); lt.revolve([(0.150 * s, 0.13 * s), (0.212 * s, 0.10 * s), (0.226 * s, -0.04 * s), (0.215 * s, -0.20 * s), (0.17 * s, -0.215 * s)], 18, tuch); innen.add(g, lt, g.T @ innen.sc(0.78, 1, 1))   # Lendentuch
    innen.rbox(g, (0.10 * s, -0.05 * s, g.hip_z - 0.36 * s), (0.17 * s, 0.07 * s, g.hip_z + 0.06 * s), tuple(c * 0.93 for c in tuch), 0.02 * s)                                                # Zipfel vorn
    hr = g.hr; E = lambda c, a_=16, b_=8: Geo().sphere((0, 0, 0), 1.0, c, 0.0, a_, b_)
    if bart is not None:
        innen.add(g, E(bart, 18, 10), g.Hd @ innen.tr(hr * 0.20, 0, -hr * 0.68) @ innen.sc(hr * 0.72, hr * 0.63, hr * 0.36)); innen.add(g, E(tuple(c * 0.92 for c in bart)), g.Hd @ innen.tr(hr * 0.36, 0, -hr * 0.98) @ innen.sc(hr * 0.52, hr * 0.50, hr * 0.42))
    if kranz:
        kr = Geo(); kr.revolve([(hr * 1.02, -hr * 0.07), (hr * 1.13, 0.0), (hr * 1.02, hr * 0.07)], 14, (0.30, 0.22, 0.13)); innen.add(g, kr, g.Hd @ innen.tr(0, 0, hr * 0.42) @ innen.ry(-0.12))
    n = int(round(22 * float(np.clip(striemen, 0, 1))))
    if n:
        r = np.random.default_rng(seed); rot = (0.46, 0.10, 0.08)
        for i in range(n):
            vorn = i % 4 == 3; z0 = r.uniform(0.16, 0.46) * s; y0 = r.uniform(-0.15, 0.03) * s; dy = r.uniform(0.10, 0.17) * s; dz = r.uniform(-0.07, 0.09) * s; x = (0.118 if vorn else -0.112) * s * (1.0 if z0 < 0.36 * s else 0.93)
            a = (g.T @ np.array([x, y0, z0, 1.0]))[:3]; b = (g.T @ np.array([x, y0 + dy, z0 + dz, 1.0]))[:3]; innen.limb(g, tuple(a), tuple(b), 0.0085 * s, 0.006 * s, tuple(c * r.uniform(0.85, 1.1) for c in rot), 6)
    return g

def kniende_figur(i=0, art="fersen", beten=True, **kw):
    """Kniende Figur im Gewand (pilger_figur i): art = "fersen" (sitzt auf den Fersen), True/"auf" (aufrecht auf beiden Knien) oder "einbein".
    beten=True: Unterarme vor dem Koerper, Kopf gesenkt. Weitere Argumente wie gewandfigur (frau=, kopf=, bart=, turn= …)."""
    kw.setdefault("nod", 0.30 if beten else 0.0)
    if beten: kw.setdefault("haltend", True)
    return pilger_figur(i, kniend=True if art in (True, "auf") else art, **kw)

def lesende_figur(i=0, modern=False, sitz=0.46, buch=(0.30, 0.16, 0.12), **kw):
    """Sitzende Figur, die liest (Blick nach +x, Sitzflaeche auf z = sitz, Kopf gesenkt). modern=False: antik, im Gewand (pilger_figur i), haelt eine
    offene Schriftrolle (zwei Staebe, heller Bogen dazwischen). modern=True: heutige Kleidung, aufgeschlagenes Buch (Bibel) in beiden Haenden.
    Weitere Argumente: antik wie gewandfigur, modern wie innen.figur (coat=, legs=, hair=, style=, skirt= …)."""
    import innen; from drei import Geo
    if not modern:
        kw.setdefault("nod", 0.42); g = pilger_figur(i, sitz=sitz, haltend=True, **kw); p = np.asarray(g.halt, float); perg = (0.90, 0.85, 0.70)
        innen.rbox(g, (p[0] - 0.085, p[1] - 0.15, p[2] + 0.012), (p[0] + 0.085, p[1] + 0.15, p[2] + 0.022), perg, 0.004)
        for sg in (-1, 1): innen.limb(g, (p[0] - 0.10, p[1] + sg * 0.165, p[2] + 0.03), (p[0] + 0.10, p[1] + sg * 0.165, p[2] + 0.03), 0.022, 0.022, perg, 8); innen.limb(g, (p[0] - 0.13, p[1] + sg * 0.165, p[2] + 0.03), (p[0] + 0.13, p[1] + sg * 0.165, p[2] + 0.03), 0.008, 0.008, (0.36, 0.26, 0.17), 6)
        return g
    a = dict(h=1.74, coat=(0.30, 0.38, 0.50), legs=(0.22, 0.24, 0.30), hair=(0.24, 0.18, 0.12), nod=0.45, lean=0.12); a.update(kw); s = a["h"] / 1.75; z = sitz + 0.30 * s
    g = innen.figur(sit=True, seat=sitz, reach=((0.33 * s, 0.11 * s, z), (0.33 * s, -0.11 * s, z)), **a); hl, hr_ = [np.asarray(q, float) for q in g.hands]; m = (hl + hr_) / 2
    innen.add(g, innen.book(buch, 0.30, 0.22, 0.03, open_=True), innen.tr(m[0] + 0.02, m[1], m[2] + 0.025) @ innen.ry(-0.45) @ innen.rz(math.pi / 2)); return g

def tuer(b=0.95, h=2.05, winkel=0.0, col=None, zwei=False, dicke=0.055):
    """Holztuer mit Drehwinkel als Geo: Angel bei (0, 0), geschlossen liegt das Blatt entlang +x (in der Wandflucht y = 0), winkel (Bogenmass) oeffnet
    es zur Seite +y. zwei=True: zwei Fluegel fuer eine Oeffnung der Breite 2 b (Angeln bei x = 0 und x = 2 b), beide oeffnen nach +y.
    Bewegte Tuer: je Bild neu bauen ist teuer – besser EIN Blatt als Netz (m = R.mesh(KG.tuer(b, h))) und mit M=KG.tuer_M(x, y, z, richtung, winkel)
    zeichnen. Die Wandoeffnung selbst dunkel hinterlegen; das Blatt 2 cm vor/hinter der Wandebene anschlagen (nie deckungsgleich)."""
    import innen; from drei import Geo
    g = Geo(); t = innen.tuer_antik(b, h, col, dicke) if col is not None else innen.tuer_antik(b, h, dicke=dicke); innen.add(g, t, innen.rz(winkel))
    if zwei: innen.add(g, t, innen.tr(2 * b, 0, 0) @ innen.rz(math.pi - winkel))
    return g

def tuer_M(x, y, z, richtung, winkel=0.0, rechts=False, b=0.95):
    """Matrix fuer ein Tuerblatt aus tuer(): Angel am Punkt (x, y, z), Wandflucht in Richtung 'richtung' (Bogenmass), um 'winkel' geoeffnet.
    rechts=True: der zweite Fluegel einer Doppeltuer (Angel 2 b weiter in Wandrichtung, oeffnet zur selben Seite)."""
    import innen
    if rechts: return innen.place(x + 2 * b * math.cos(richtung), y + 2 * b * math.sin(richtung), z, richtung) @ innen.rz(math.pi - winkel)
    return innen.place(x, y, z, richtung + winkel)

def lupe(o, bild, mitte, r, anker=None, alpha=1.0, col=None, titel=None, unter=None, seite="r", unterfarbe=None, ein=None):
    """Lupe wie im Sarajevo-Film: runder, vergroesserter Ausschnitt (bild = quadratisches PIL-Bild aus Welt.lupenbild) mit Ring;
    Fuehrungslinie zum Bildpunkt anker (wo die Sache im grossen Bild steht), dort ein kleiner Ring. titel/unter: Tafel neben der Lupe.
    mitte, r und anker duerfen Bruchteile haben und sich bewegen (alles wird geglaettet und subpixelgenau eingesetzt – kein Zittern).
    ein = 0..1 (statt alpha): die Lupe waechst weich aus ihrem Anker heraus bzw. zieht sich dorthin zurueck (Radius, Ort und Deckkraft)."""
    import blase
    cx, cy = float(mitte[0]), float(mitte[1])
    if ein is not None:
        e = drei.ease(float(np.clip(ein, 0, 1))); alpha = alpha * min(1.0, e * 1.6); r = r * (0.35 + 0.65 * e)
        if anker is not None: cx = anker[0] + (cx - anker[0]) * (0.25 + 0.75 * e); cy = anker[1] + (cy - anker[1]) * (0.25 + 0.75 * e)
    if alpha <= 0.004: return
    col = col or drei.AMBER; QS = drei.QS
    if anker is not None:
        dx, dy = anker[0] - cx, anker[1] - cy; L = math.hypot(dx, dy)
        if L > r + 14:
            ax, ay = anker[0], anker[1]; p0 = (cx + dx / L * r, cy + dy / L * r); p1 = (ax - dx / L * 13, ay - dy / L * 13)
            def fuehrung(d, P):
                d.line([P(*p0), P(*p1)], fill=(*col, int(230 * alpha)), width=max(1, int(round(2.2 * P.k)))); c = P(ax, ay); rr = 13 * P.k
                d.ellipse((c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr), outline=(*col, int(255 * alpha)), width=max(1, int(round(2.4 * P.k))))
            blase.fein(o, min(p0[0], ax - 14) - 4, min(p0[1], ay - 14) - 4, max(p0[0], ax + 14) + 4, max(p0[1], ay + 14) + 4, fuehrung, ss=3)
    k = 2; pad = 18.0; T = int(math.ceil((2 * r + 2 * pad) * QS)); big = Image.new("RGBA", (T * k, T * k), (0, 0, 0, 0)); d = ImageDraw.Draw(big); c = T * k / 2.0; Rr = r * QS * k; q = QS * k
    d.ellipse((c - Rr - 9 * q, c - Rr - 3 * q, c + Rr + 9 * q, c + Rr + 15 * q), fill=(2, 4, 9, 110))                                       # weicher Schatten
    D = max(2, int(round(2 * Rr))); sm = bild.resize((D, D), Image.LANCZOS).convert("RGBA"); mask = Image.new("L", (D, D), 0); ImageDraw.Draw(mask).ellipse((0, 0, D - 1, D - 1), fill=255); sm.putalpha(mask)
    big.alpha_composite(sm, (int(round(c - D / 2)), int(round(c - D / 2)))); d.ellipse((c - Rr - 2 * q, c - Rr - 2 * q, c + Rr + 2 * q, c + Rr + 2 * q), outline=(*col, 255), width=int(4 * q))
    blase.einsetzen(o, big.resize((T, T), Image.LANCZOS), cx - T / (2.0 * QS), cy - T / (2.0 * QS), alpha)
    if titel:
        f1 = drei.font("Inter-Bold.otf", 30); w1 = (sum(f1.getlength(ch) for ch in titel) + 1.5 * QS * (len(titel) - 1)) / QS; w2 = 0
        if unter: f2 = drei.font("Inter-Medium.otf", 21); w2 = (sum(f2.getlength(ch) for ch in unter) + 0.8 * QS * (len(unter) - 1)) / QS
        w = max(w1, w2) + 36; h = 52 + (32 if unter else 0); bx = cx + r + 22 if seite == "r" else cx - r - 22 - w; by = cy - h / 2
        if seite == "u": bx = cx - w / 2; by = cy + r + 18
        key = ("lupe", titel, unter, tuple(col), None if unterfarbe is None else tuple(unterfarbe), QS)
        if key not in _schilder:
            kt = _Kachel(w, h); kt.plate((0, 0, w, h), 0.9); kt.text((18, 9), titel, "Inter-Bold.otf", 30, col, 1.0, "l", 1.5, shadow=False)
            if unter: kt.text((18, 49), unter, "Inter-Medium.otf", 21, unterfarbe or drei.TEXT_DIM, 1.0, "l", 0.8, shadow=False)
            _schilder[key] = kt.im
        blase.einsetzen(o, _schilder[key], bx, by, alpha)

MORGEN = None
def licht_misch(R, nacht, sonne=None):
    """Zwischen Morgen (0) und Nacht (1) ueberblenden (Abend). sonne = (az, el): statt des festen Morgens der Sonnenstand (siehe licht);
    nacht mischt dann zusaetzlich zur festen Nacht. Die Lichtrichtung (Schattenkarte) bleibt die des Tages."""
    licht(R, sonne=sonne) if sonne is not None else licht(R); a = dict(R.env); hm = dict(R.himmel)
    if nacht <= 0: return
    licht(R, "nacht"); b = dict(R.env)
    R.env = {k: (tuple(x + (y - x) * nacht for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else a[k] + (b[k] - a[k]) * nacht) for k in a}
    R.env["sunDir"] = a["sunDir"]                                            # Schattenkarte bleibt die des Morgens
    hm["nacht"] = max(hm["nacht"], nacht); R.himmel = hm
    if sonne is None: R.himmel["mond"] = (129.3, 40.2)

class _Menge(tuple):
    """Rueckgabe von Welt.menge_um: wie bisher ein Tupel (fern, nah, (x, y, r)), dazu .klotz (Netz der ersetzten Kloetze)."""
    klotz = None

def nah_anteil(cam, p, d_nah=70.0, d_fern=140.0):
    """Fuer W.bild(menge_a=...): 1, wenn die Kamera naeher als d_nah (m) am Punkt p ist, 0 ab d_fern – beim Heranfahren wachsen die Figuren."""
    q = np.array([p[0], p[1], p[2] if len(p) > 2 else cam.target[2]], float); return 1.0 - ramp(float(np.linalg.norm(np.asarray(cam.eye, float) - q)), d_nah, d_fern)

class Liegende:
    """Siehe Welt.liegende()."""
    def __init__(self, W, P, seed=1, farben=None, gross=1.0):
        import innen; from drei import Geo
        self.W = W; R = self.R = W.R; P = np.atleast_2d(np.asarray(P, float)); n = len(P); r = np.random.default_rng(seed)
        if P.shape[1] == 2:
            z = np.asarray(W.G.h(P[:, 0], P[:, 1]), float) + 0.02; ih = self._im_hof(P)
            z = np.where(ih, W.HOF + 0.02, z); P = np.concatenate([P, z[:, None]], 1)
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]) if farben is None else np.asarray(farben, float)
        self.P = P; self.col = pal[r.integers(0, len(pal), n)] * r.uniform(0.85, 1.08, (n, 1)); self.gr = r.uniform(0.90, 1.06, n) * gross
        self.var = r.integers(0, 24, n)
        if W._lieg is None:                                                   # 3 Lagen x 8 Richtungen, je ein leichtes Netz (~170 Dreiecke)
            W._lieg = []; haut = (0.80, 0.62, 0.50)
            for lage in range(3):
                g = Geo()
                if lage == 0:      # Ruecken: gestreckt, Arme neben dem Koerper
                    teile = [((0.10, 0, 0.11), (1.34, 0, 0.13), 0.125, 0.185), ((1.08, 0.27, 0.07), (0.60, 0.33, 0.06), 0.05, 0.045), ((1.10, -0.27, 0.07), (0.72, -0.20, 0.17), 0.05, 0.045)]; kopf = (1.58, 0.0, 0.13)
                elif lage == 1:    # Seite: Knie angezogen
                    teile = [((0.62, 0.02, 0.13), (1.32, 0, 0.16), 0.15, 0.175), ((0.66, 0.0, 0.12), (0.30, 0.36, 0.11), 0.13, 0.11), ((0.30, 0.36, 0.10), (0.02, 0.10, 0.09), 0.10, 0.085), ((1.15, 0.12, 0.15), (0.92, 0.42, 0.06), 0.05, 0.045)]; kopf = (1.56, 0.04, 0.13)
                else:              # Bauch: ein Arm nach vorn geworfen, ein Bein abgewinkelt
                    teile = [((0.55, 0, 0.11), (1.34, 0, 0.12), 0.14, 0.185), ((0.60, 0.07, 0.10), (0.04, 0.12, 0.08), 0.12, 0.09), ((0.60, -0.08, 0.10), (0.22, -0.42, 0.08), 0.12, 0.09), ((1.22, 0.26, 0.07), (1.72, 0.36, 0.05), 0.05, 0.045), ((1.20, -0.27, 0.07), (0.86, -0.42, 0.06), 0.05, 0.045)]; kopf = (1.57, -0.03, 0.11)
                for (p0, p1, r0, r1) in teile:
                    q = Geo(); innen.capsule(q, p0, p1, r0, r1, (1, 1, 1), 7); d = q.data().copy(); d[:, 2] *= 0.72; innen.add(g, d)                    # flacher: Stoff liegt auf
                q = Geo(); q.sphere(kopf, 0.115, haut, 0.0, 7, 5); innen.add(g, q); q = Geo(); q.sphere((kopf[0] + 0.062, kopf[1], kopf[2] + 0.004), 0.082, (0.26, 0.21, 0.17), 0.0, 7, 4); innen.add(g, q)
                for k in range(8): W._lieg.append((innen.add(Geo(), g, innen.rz(k * math.pi / 4 + 0.2 * lage) @ innen.tr(-0.85, 0, 0)), {}))
        self.m = []
        for v in range(24):
            idx = np.where(self.var == v)[0]; geo, cache = W._lieg[v]
            self.m.append((idx, R.mesh(geo, instances=np.zeros((max(1, len(idx)), 7), np.float32))))
        self.rang = np.arange(n)                                               # Reihenfolge des Hinfallens = Reihenfolge von P

    def _im_hof(self, P):
        try:
            import stadt; return stadt.inpoly(P[:, 0], P[:, 1], stadt.PLATT)
        except Exception: return np.zeros(len(P), bool)

    def draw(self, anteil=1.0, emis=1.0, rot=0.0, alpha=1.0, farbe=None):
        n = len(self.P); k = float(np.clip(anteil, 0, 1)) * n; gr = self.gr * np.clip(k - self.rang, 0, 1)
        col = self.col if farbe is None else np.broadcast_to(np.asarray(farbe, float), self.col.shape)
        if rot > 0: col = col + (np.array([0.62, 0.10, 0.08]) - col) * rot
        for idx, m in self.m:
            if len(idx) == 0: continue
            sel = idx[gr[idx] > 0.01]
            if len(sel): self.R.draw(self.R.instances(m, np.concatenate([self.P[sel], gr[sel, None], col[sel]], 1)), emis=emis, alpha=alpha)

class Welt:
    """Was alle Szenen brauchen: Renderer, Stadt, Kaiphas an seinem Platz, Pilger auf den Wegen und im Hof (bewegt), Rauch, Lichter der Menge.
    bild(cam, t, ...) zeichnet die Welt und gibt hell(f) zurueck (Helligkeit fuer das, was die Szene danach selbst zeichnet);
    schluss(cam, t) zeichnet den Rauch (durchscheinend, zuletzt). lupenbild(cam, t) rendert einen Ausschnitt fuer KG.lupe."""
    def __init__(self):
        import stadt; from stadt import HOF, TA, Rahmen, kisten, oktaeder; from drei import Renderer, Geo; import innen
        self.R = R = Renderer(); licht(R); self.S = S = stadt.Stadt(R); S.schatten(); self.G = S.G; self.HOF = HOF
        # Kaiphas: Suedostecke der Terrasse um den inneren Bezirk (oben an den Stufen): freie Sicht in den Suedhof, zum Osttor und zu den Daechern
        T = self.T = Rahmen((0, 0), TA); self.kp = kp = (*T.P(160.6, -43.6), HOF + 3.0)
        Rs_, Ls_ = stadt.kante(stadt.SW, stadt.SO); self.jp = (*Rs_.P(Ls_ / 2, 100.0), HOF)          # Jesus im Suedhof (ab der Tischszene)
        self.kp_az = math.degrees(math.atan2(self.jp[0] - kp[0], self.jp[1] - kp[1]))                # wohin er schaut (Grad, 0 = Nord): Vorgabe zu Jesus; je Bild setzbar
        self._kpf = {}; self.kp_kopf = (-0.05, 0.0)                                                  # (nod, turn) des Kopfs; je Bild setzbar (nod < 0 = hinauf)
        a = np.linspace(0, 2 * math.pi, 49); self.l_kp = R.lines(np.stack([kp[0] + 2.4 * np.cos(a), kp[1] + 2.4 * np.sin(a), np.full(49, kp[2] + 0.12)], 1))
        r = np.random.default_rng(3); self.wege = []
        for L, n in zip(stadt.WEGE[:6] + [stadt.TAL_STRASSE[::-1]], (800, 520, 640, 640, 300, 520, 520)):
            P, u = weg(L, 4.0); k = u <= 1500.0; P, u = P[k], u[k]
            self.wege.append((P, u, r.uniform(0, u[-1], n), r.normal(0, 1.5, n), r.uniform(0.9, 1.4, n)))
        nw = sum(len(w_[2]) for w_ in self.wege); pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]])
        self.wt = pal[r.integers(0, len(pal), nw)]; g = stadt.mensch_form(h=1.76, tuch=(0.80, 0.78, 0.74))                # Menschenform (6. Runde) statt Klotz; Exemplarfarbe faerbt das Gewand
        self.g_fig = g; self.m_w = R.mesh(g, instances=np.zeros((nw, 7), np.float32))
        nh = 2600; k = r.choice(len(S.volk), nh, replace=False); self.h0 = S.volk[k].copy(); w = r.uniform(0, 6.283, nh); self.hd = np.stack([np.cos(w), np.sin(w)], 1)   # Bewegung im Hof
        self.hA = r.uniform(4, 9, nh); self.hv = r.uniform(0.5, 1.1, nh); self.hp = r.uniform(0, 4, nh); self.ht = pal[r.integers(0, len(pal), nh)]
        self.m_hw = R.mesh(g, instances=np.zeros((nh, 7), np.float32))
        g = Geo(); v = S.volk; kisten(g, v[:, 0], v[:, 1], 0.13, 0.13, 0.0, HOF + 1.95, HOF + 2.2, (1.0, 0.74, 0.34), 3.0); self.m_li = R.mesh(g)        # Lichter der Menge
        g = Geo(); stadt.kugeln(g, np.array([0.0]), np.array([0.0]), np.array([0.0]), np.array([1.0]), np.array([0.9]), np.array([[0.74, 0.72, 0.70]], np.float32), seg=10, ringe=7)
        self.nr = 340; self.m_rk = R.mesh(g, instances=np.zeros((self.nr, 7), np.float32)); rr = np.random.default_rng(11); self.r_ph = rr.random(self.nr); self.r_xy = rr.normal(0, 1.0, (self.nr, 2)); self.r_g = rr.uniform(0.85, 1.2, self.nr)
        self.altar = (*T.P(81.4 - 38 * stadt.ELLE, 0), HOF + 11.5)
        g = Geo(); kisten(g, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 1.0, (1, 1, 1), 3.0); self.m_pk = R.mesh(g, instances=np.zeros((1, 7), np.float32)); self._pk = {}
        self.karte = Karte(); self._sn = {}; self.e0 = dict(R.env)
        self.hleer = np.random.default_rng(17).random(nh); self._vdat = None; self._vgr = None; self._lieg = None
        self._sch = dict(volk=True, dir=np.array(R.env["sunDir"], float))                             # Stand der Schattenkarte

    @property
    def m_kp(self):
        k = (round(self.kp_kopf[0], 1), round(self.kp_kopf[1], 1))
        if k not in self._kpf: self._kpf[k] = self.R.mesh(kaiphas_figur(nod=k[0], turn=k[1]))
        return self._kpf[k]

    def kp_M(self):
        import innen; return innen.place(self.kp[0], self.kp[1], self.kp[2], math.radians(90 - self.kp_az))

    def kaiphas_lupe(self, t, seite=150.0, el=10.0, dist=9.0, hell=1.6, voll=True, **kw):
        """Lupenbild von Kaiphas. seite = Grad neben seiner Blickrichtung: 150 = ueber die Schulter, er schaut ueber den vollen Hof (Vorgabe);
        70 = von vorn-seitlich (Gesicht, aber Mauer im Hintergrund). voll: die Menge vor ihm als Figuren statt Kloetze. VOR bild() aufrufen."""
        if voll and "menge" not in kw:
            a = math.radians(self.kp_az); q = (self.kp[0] + 14 * math.sin(a), self.kp[1] + 14 * math.cos(a))
            kw["menge"] = self.menge_um(q, r_nah=24.0, r_frei=0.0, blick=self.jp, n_max=150)
        return self.lupenbild(lupencam(self.kp, self.kp_az + 180 + seite, el, dist, 1.02), t, kaiphas=hell, **kw)

    def walker(self, t):
        G = self.G; out = []
        for (P, u, s0, lat, v) in self.wege:
            s = (s0 - v * t) % u[-1]                                                 # zur Stadt hin (Wege sind von der Stadt weg angelegt)
            x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1]); i = np.clip(np.searchsorted(u, s), 1, len(u) - 1); d = P[i] - P[i - 1]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
            x = x - d[:, 1] * lat; y = y + d[:, 0] * lat
            sc = 1.5 * np.clip(s / 12.0, 0, 1) * np.clip((u[-1] - s) / 40.0, 0, 1)   # am Tor und am fernen Ende klein werden (kein Springen)
            out.append(np.stack([x, y, G.h(x, y) + 0.3, sc], 1))
        return np.concatenate([np.concatenate(out), self.wt], 1)

    def hofgang(self, t):
        """Ein Teil der Menge im Hof geht langsam hin und her (jeder auf seiner kurzen Strecke)."""
        ph = (self.hp + t * self.hv / self.hA) % 4.0; tri = np.where(ph < 2, ph - 1, 3 - ph); tri = np.sin(tri * math.pi / 2)
        xy = self.h0 + self.hd * (self.hA * tri)[:, None]; return np.concatenate([xy, np.full((len(xy), 1), self.HOF + 0.02), np.full((len(xy), 1), 1.12), self.ht], 1)

    def rauch(self, t):
        u = (self.r_ph + t / 34.0) % 1.0; ax, ay, az = self.altar                                    # ein Ballen braucht 34 s bis oben
        x = ax - 34 * u ** 1.6 + self.r_xy[:, 0] * (0.8 + 4 * u); y = ay + 10 * u ** 1.6 + self.r_xy[:, 1] * (0.8 + 4 * u); z = az + 2 + 150 * u ** 1.05
        rad = (4.2 + 6.5 * u ** 0.8) * self.r_g * np.clip(u / 0.03, 0, 1) * np.clip((1 - u) / 0.35, 0, 1) ** 0.6
        gr = (0.42 + 0.62 * u ** 0.7)[:, None] * np.ones(3)[None]; return np.concatenate([np.stack([x, y, z, rad], 1), gr], 1)

    def soldaten_nah(self, k, n=4):
        """Netz mit schoenen Soldaten (Figur statt Klotz) um den Soldaten k – fuer die Lupe. Sie schauen in den Hof."""
        import innen; from drei import Geo
        if k not in self._sn:
            g = Geo(); f = soldat_figur(); sd = self.S.sold; c = np.array(self.kp[:2])
            for i in range(max(0, k - n), min(len(sd), k + n + 1)):
                if abs(sd[i, 2] - sd[k, 2]) > 1.0: continue
                d = c * 0.25 - sd[i, :2]; innen.put(g, f, sd[i, 0], sd[i, 1], sd[i, 2], math.atan2(d[1], d[0]))
            self._sn[k] = self.R.mesh(g)
        return self._sn[k]

    def _volkdaten(self):
        """Die Klotz-Menge des Hofs noch einmal, aber je Person greifbar: (Eckpunktdaten wie S.m_volk, Personennummer je Eckpunkt; -1 = Markt
        u. a.). Daraus entstehen Teilnetze, die GENAU wie S.m_volk aussehen (kein Springen beim Wechsel). False, wenn es nicht passt."""
        if self._vdat is None:
            import stadt; from drei import Geo
            self._vdat = False
            try:
                g = Geo(); v, _ = stadt.menge(g, self.G, gs=Geo()); stadt.markt(g); D = g.data(); n = len(v)
                if n == len(self.S.volk) and np.allclose(v, self.S.volk) and len(D) >= 54 * n:
                    P = np.full(len(D), -1, np.int32); q = np.repeat(np.arange(n), 5); P[:30 * n] = np.repeat(np.concatenate([q, q]), 3); P[30 * n:54 * n] = np.repeat(np.tile(np.arange(n), 8), 3)
                    ve = getattr(g, "volk_extra", None)                                             # 6. Runde: Rumpf/Schultern der Hofmenge stehen am Ende, Person fuer Person
                    if ve and ve[1] == n: P[ve[0]:ve[0] + n * ve[2]] = np.repeat(np.arange(n), ve[2])
                    k = np.random.default_rng(1).integers(0, n, 400); ok = True
                    for i in k[:40]: ok &= bool(np.abs(D[P == i][:, :2].mean(0) - v[i]).max() < 0.6)
                    if ok: self._vdat = (D, P)
            except Exception as e: print("k_gemein: Menge je Person nicht verfuegbar (%s) – alter Weg" % e)
        return self._vdat

    def menge_um(self, p, r_nah=13.0, r_frei=1.5, blick=None, n_max=44, frei=(), rand=6.0):
        """Fuer die Lupe mitten im vollen Hof: (Netz der Klotz-Menge OHNE die Figuren naeher als r_nah an p, Netz mit schoenen Pilgerfiguren
        an deren Stelle, (x, y, r_nah)). blick: Punkt, zu dem die Nahen schauen (Vorgabe p). frei: weitere Kreise (x, y, r), die leer bleiben.
        Aufruf: W.lupenbild(cam, t, menge=W.menge_um(p)) – der Hof hinter der Lupe ist dann voll, aber keine Kloetze stehen im Vordergrund.
        Die fernen Kloetze sind dieselben wie in S.m_volk (nichts springt beim Umschalten); die Rueckgabe traegt ausserdem .klotz = Netz der
        ersetzten Kloetze: W.bild(..., menge=m, menge_a=a) blendet damit weich um (a = 0: alles Kloetze wie ohne menge, 1: Figuren).
        rand (5. Runde): im Ring r_nah … r_nah + rand werden – solange n_max nicht erreicht ist – zufaellig immer weniger Leute zu Figuren
        (aussen fast keine): der Rand der Zone ist dann keine Reihe Kloetze neben Figuren mehr, sondern laeuft aus. Wer am Rand der Zone
        Kloetze dicht an der Kamera hat, nimmt r_nah groesser und n_max hoeher. rand=0: scharfer Rand wie bis zur 4. Runde."""
        import stadt, innen; from drei import Geo
        key = (round(p[0]), round(p[1]), r_nah, None if blick is None else (round(blick[0]), round(blick[1])), tuple(frei), r_frei, n_max, rand)
        if key not in self._sn:
            v = self.S.volk; d = np.hypot(v[:, 0] - p[0], v[:, 1] - p[1]); fern = d > r_nah; nah = (~fern) & (d > r_frei)
            for (fx, fy, fr) in frei: nah &= np.hypot(v[:, 0] - fx, v[:, 1] - fy) > fr
            vd = self._volkdaten(); m_klotz = None
            if rand > 0 and n_max > 0 and vd:                                                           # auslaufender Rand: einzelne Figuren jenseits von r_nah
                ring_ = fern & (d < r_nah + rand) & (np.random.default_rng(23).random(len(v)) > np.clip((d - r_nah) / rand, 0, 1) ** 0.7)
                for (fx, fy, fr) in frei: ring_ &= np.hypot(v[:, 0] - fx, v[:, 1] - fy) > fr
                frei_n = n_max - int(nah.sum())
                if frei_n > 0:
                    ir = np.where(ring_)[0]; ir = ir[np.argsort(d[ir])][:frei_n]; nah[ir] = True; fern[ir] = False
            if vd:
                D, P = vd; weg = np.zeros(len(v) + 1, bool); weg[:len(v)] = ~fern; w_ = weg[P]; m_fern = self.R.mesh(D[~w_]); m_klotz = self.R.mesh(D[w_]) if w_.any() else None
            else: g = Geo(); stadt.figuren(g, v[fern, 0], v[fern, 1], np.full(int(fern.sum()), self.HOF), np.random.default_rng(7)); stadt.markt(g); m_fern = self.R.mesh(g)
            idx = np.where(nah)[0]; idx = idx[np.argsort(d[idx])][:n_max]; r = np.random.default_rng(5); bl = p if blick is None else blick
            F = [pilger_figur(i, h=1.60 + 0.03 * i, frau=(i % 3 == 1), kind=(i == 5)) for i in range(6)]; NG = 8; gg = [Geo() for _ in range(NG)]   # 8 Teilnetze: jedes schwankt fuer sich (ruhe)
            for j, i in enumerate(idx):
                w = math.atan2(bl[1] - v[i, 1], bl[0] - v[i, 0]) + r.normal(0, 0.35); innen.put(gg[(j * 5 + 3) % NG], F[int(r.integers(0, 6))], v[i, 0], v[i, 1], self.HOF, w)
            teile = [(k_, self.R.mesh(q_)) for k_, q_ in enumerate(gg) if q_.p]
            m = _Menge((m_fern, teile[0][1] if teile else None, (p[0], p[1], r_nah))); m.klotz = m_klotz; m.teile = teile; self._sn[key] = m
        return self._sn[key]

    def _zs(self, f):
        """Matrix: alles ueber dem Hofboden in der Hoehe auf f stauchen (Kloetze schrumpfen in den Boden, Figuren wachsen heraus)."""
        M = np.eye(4); M[2, 2] = max(f, 1e-3); M[2, 3] = self.HOF * (1 - max(f, 1e-3)); return M

    def _volk_leer(self, lz, em):
        """Die Hofmenge duennt aus: 24 zufaellige Gruppen schrumpfen nacheinander weg (lz 0..1). Marktstaende bleiben."""
        R = self.R; vd = self._volkdaten()
        if not vd: R.draw(self.S.m_volk, M=self._zs(1 - lz), emis=em); return
        if self._vgr is None:
            D, P = vd; K = 24; n = len(self.S.volk); gr = np.random.default_rng(23).integers(0, K, n + 1); gr[n] = K; G_ = gr[P]
            self._vgr = [R.mesh(D[G_ == k]) for k in range(K)] + [R.mesh(D[G_ == K]) if (G_ == K).any() else None]
        K = len(self._vgr) - 1
        for k in range(K):
            a0 = k / K * 0.84; f = 1.0 - drei.ease(ramp(lz, a0, a0 + 0.16))
            if f > 0.012: R.draw(self._vgr[k], M=None if f > 0.999 else self._zs(f), emis=em)
        if self._vgr[K] is not None: R.draw(self._vgr[K], emis=em)

    def schatten(self, volk=True):
        """Schattenkarte der Sonne neu rechnen (nach geaendertem Sonnenstand; volk=False: ohne die Schatten der Hofmenge). bild() ruft das
        selbst auf, wenn sich die Sonne mit tag=/sonne= um mehr als 1,5 Grad bewegt hat oder der Hof mit leer= leer ist."""
        import inspect
        S = self.S; kw = {k: v.default for k, v in inspect.signature(S.schatten).parameters.items() if v.default is not inspect.Parameter.empty}
        netze = [m for m in S.netze() if volk or m is not S.m_volk]
        self.R.sonne(netze, kw.get("center", (-150, -250, 30)), kw.get("radius", 1500.0), kw.get("size", 8192), kw.get("soft", 1.0))
        self._sch = dict(volk=volk, dir=np.array(self.R.env["sunDir"], float))

    def liegende(self, P, seed=1, farben=None, gross=1.0):
        """Viele am Boden liegende Menschen (Tote, Schlafende) als leichte Exemplar-Netze: P = Feld (n, 2) oder (n, 3) der Orte (ohne z: auf
        dem Gelaende bzw. im Hof). Jeder bekommt zufaellig eine von drei Lagen (Ruecken, Seite, Bauch), eine von acht Richtungen und eine
        gedeckte Gewandfarbe (farben = eigene Palette (k, 3)). Einige Tausend sind kein Problem.
            L = W.liegende(P)                    einmal anlegen (Reihenfolge von P = Reihenfolge des Hinfallens)
            L.draw(anteil=1.0, emis=1.0)         je Bild NACH W.bild(): die ersten anteil*n liegen (der letzte waechst gerade heraus)
            L.draw(anteil, rot=0.6)              rot 0..1 faerbt zum Rot hin (Blut/Hervorhebung); alpha, hell wie ueblich"""
        return Liegende(self, P, seed, farben, gross)

    def im_hof(self, x, y):
        """True, wenn (x, y) auf der Tempelplattform liegt (Hoehe HOF statt Gelaende)."""
        try:
            import stadt; return bool(stadt.inpoly(np.atleast_1d(float(x)), np.atleast_1d(float(y)), stadt.PLATT)[0])
        except Exception: return False

    def marke(self, p, groesse, col, emis=1.0):
        """Leuchtender Wuerfel als Wegpunkt (Farbe col 0..1)."""
        R = self.R; R.draw(R.instances(self.m_pk, np.array([[p[0], p[1], p[2], groesse, *col]], np.float32)), emis=emis)

    def hell(self, f):
        P = self.R.prog
        for k_ in ("sunCol", "skyCol", "gndCol"): P[k_].value = tuple(v * f for v in self.e0[k_])

    def bild(self, cam, t, dk=1.0, vk=1.0, sold=0.0, nacht=0.0, fog=0.00016, kaiphas=True, volk=True, lichter=0.0, nah=None, ohne_klotz=False, menge=None,
             wege=True, leer=0.0, menge_a=1.0, tag=None, sonne=None, himmel_=None, ruhe=1.0):
        """dk: Helligkeit der Welt, vk: der Menschen (0..1). sold: Soldaten rot leuchtend (0..1). nacht: 0 Morgen … 1 Nacht.
        lichter: Lichter ueber der Menge. nah: Netz aus soldaten_nah() statt der Klotz-Soldaten (nur fuer die Lupe, mit ohne_klotz=True).
        NEU (Rueckmeldung 4):
        wege    = False: keine Klotz-Pilger auf den Wegen vor der Stadt; Zahl 0..1 = Groesse (weich ein- und ausblenden).
        leer    = 0..1: der Hof leert sich weich – die Menge duennt in 24 Gruppen aus, die Hofgaenger einzeln (statt volk=False schlagartig).
                  Ab 0.6 fallen auch die Schatten der Menge weg. volk=False bleibt der harte Schalter (z. B. fuer leer >= 1).
        menge_a = 0..1 zu menge=W.menge_um(...): 0 = alle als Kloetze (genau wie ohne menge), 1 = die Nahen als Figuren; dazwischen schrumpfen die
                  Kloetze und die Figuren wachsen. Ueber Zeit (ramp) oder ueber Entfernung fuehren: menge_a=KG.nah_anteil(cam, p).
        tag     = Tagesbruchteil (0.25 Aufgang, 0.5 Mittag, 0.75 Untergang, siehe tageslauf): Licht, Himmel, Sonnenscheibe/Mond und die
                  Schattenkarte folgen; nacht wird daraus bestimmt. sonne = (az, el) setzt den Stand direkt. himmel_ = True zeichnet Sonne/Mond
                  auch ohne tag/sonne (Morgensonne im Osten; bei nacht der Vollmond), False unterdrueckt sie.
        NEU (6. Runde): ruhe = 0..2: die nahen Figuren aus menge_um() verlagern langsam das Gewicht (8 Gruppen, jede mit eigener Phase,
                  0,2–0,45 Hz, Kopf bewegt sich ~3 cm; Fuesse bleiben stehen). 0 = still wie bisher. Eigene Figuren: KG.ruhe_M(i, t)."""
        R = self.R; S = self.S
        if tag is not None: sonne = sonnenstand(tag)
        (licht_misch(R, nacht) if sonne is None else licht_misch(R, nacht, sonne)); e0 = self.e0 = dict(R.env)
        if sonne is not None:
            nacht = max(nacht, R.himmel["nacht"]); d0 = self._sch["dir"]; d1 = np.array(e0["sunDir"], float)
            if float(d0 @ d1) / (np.linalg.norm(d0) * np.linalg.norm(d1)) < 0.99966: self.schatten(self._sch["volk"])
        lz = float(np.clip(leer, 0, 1))
        if leer is not None and (lz < 0.6) != self._sch["volk"] and (lz >= 0.6 or volk): self.schatten(lz < 0.6)
        if dk < 1.0:
            for k_ in ("sunCol", "skyCol", "gndCol"): R.env[k_] = tuple(v * dk for v in e0[k_])
            R.env["fogCol"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["fogCol"]); R.env["zenith"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["zenith"])
        R.begin(cam, fog=fog)
        if himmel_ or (himmel_ is None and sonne is not None): himmel(R, cam, dk)
        if nacht > 0.02 and hasattr(S, "m_bau"):                              # nachts leuchtet das Gold der Tempelfront nicht von selbst
            zeichne = R.draw
            def gedimmt(mesh, *a, **k):
                if mesh is S.m_bau: k["emis"] = k.get("emis", 1.0) * (1.0 - 0.92 * nacht)
                return zeichne(mesh, *a, **k)
            R.draw = gedimmt
            try: S.draw(volk=0.0, rauch=0.0, nacht=nacht)
            finally: del R.draw
        else: S.draw(volk=0.0, rauch=0.0, nacht=nacht)
        if volk:
            self.hell(vk); H_ = self.hofgang(t); em = 1.0 + 0.5 * (1 - dk) * vk
            if lz > 0: H_[:, 3] *= 1.0 - np.clip((lz - self.hleer * 0.84) / 0.16, 0, 1)
            if menge is None:
                if lz <= 0: R.draw(S.m_volk, emis=em)
                else: self._volk_leer(lz, em)
            else:                                                             # Lupe im vollen Hof: ferne Kloetze, nahe als Figuren (etwas aufgehellt)
                kl = getattr(menge, "klotz", None); a_ = float(np.clip(menge_a, 0, 1)) if kl is not None else 1.0; a_ = a_ * a_ * (3 - 2 * a_)
                R.draw(menge[0], M=None if lz <= 0 else self._zs(1 - lz))
                if kl is not None and a_ < 0.995: R.draw(kl, M=self._zs((1 - a_) * (1 - lz)))
                dH = np.hypot(H_[:, 0] - menge[2][0], H_[:, 1] - menge[2][1]) - (menge[2][2] + 2.0)             # Hofgaenger (Kloetze) am Rand der Figuren-Zone: ueber 4 m weich
                H_[:, 3] *= (1 - a_) + a_ * np.clip(dH / 4.0, 0.0, 1.0); H_ = H_[H_[:, 3] > 0.02]                # schrumpfen statt schalten ('Mensch aus dem Nichts', 5. Runde)
                if menge[1] is not None and a_ > 0.005:
                    self.hell(vk * (1.0 + 0.5 * a_)); Mz = None if (a_ >= 0.995 and lz <= 0) else self._zs(a_ * (1 - lz))
                    for k_, mt_ in (getattr(menge, "teile", None) or [(0, menge[1])]):
                        Mr = _ruhe_gruppe(k_, t, self.HOF, ruhe) if ruhe else None; R.draw(mt_, M=Mz if Mr is None else Mr if Mz is None else Mz @ Mr)
                    self.hell(vk)
            R.draw(R.instances(self.m_hw, H_))
        self.hell(max(dk, sold))
        if not ohne_klotz:
            R.draw(S.m_sold)
            if sold > 0: R.ctx.depth_func = "<="; R.draw(S.m_sold, emis=1.0 + 15.0 * sold, glow=(0.5 * sold, 0.05 * sold, 0.03 * sold)); R.ctx.depth_func = "<"
        if nah is not None: self.hell(2.4); R.draw(nah, glow=(0.05 * sold, 0.0, 0.0))
        self.hell(dk)
        if wege:
            Wk = self.walker(t)
            if wege is not True: Wk[:, 3] *= float(np.clip(wege, 0, 1))
            R.draw(R.instances(self.m_w, Wk))
        if kaiphas and float(np.linalg.norm(cam.eye - np.array(self.kp))) > 3.0: self.hell(dk * (1.0 if kaiphas is True else kaiphas)); R.draw(self.m_kp, M=self.kp_M()); self.hell(dk)
        if lichter > 0: self.hell(1.0); R.draw(self.m_li, emis=lichter); self.hell(dk)
        return self.hell

    def schluss(self, cam, t, staerke=0.42):
        R = self.R; ar = np.array(self.altar); ra = staerke * float(np.clip((np.linalg.norm(cam.eye - ar) - 140) / 120, 0, 1))
        if ra > 0: m = R.instances(self.m_rk, self.rauch(t)); R.draw(m, depth_only=True); R.ctx.depth_func = "<="; R.draw(m, alpha=ra); R.ctx.depth_func = "<"

    def lupenbild(self, cam, t, extra=None, **kw):
        """Rendert die Welt aus der Lupenkamera und gibt das mittlere Quadrat als Bild zurueck. extra(hell): zeichnet Eigenes dazu.
        VOR dem Hauptbild aufrufen (benutzt dieselben Puffer).
        MUSTER "Lupe = Hauptbild" (Rueckmeldung 4: was die Lupe zeigt, muss im grossen Bild an derselben Stelle geschehen):
            B = KG.Buehne(W)                                             # einmal: die Darsteller der Szene
            B.rolle("jesus", KG.Geher(W, lambda ph: KG.jesus_figur(walk=ph)), farbe=KG.BLAU)
            B.rolle("haendler", W.R.mesh(KG.pilger_figur(2)))
            # je Bild – EIN Ort fuer beide Ansichten:
            B.stelle("jesus", x, y, ang=w, strecke=s); B.stelle("haendler", x2, y2, ang=w2)
            m = W.menge_um(p, ...)                                       # dieselbe Menge in beiden Aufrufen
            L = W.lupenbild(lc, t, extra=B.nah, menge=m)                 # Lupe: die Figuren
            hell = W.bild(cam, t, menge=m, menge_a=a); B.fern(hell)      # Hauptbild: dieselben Orte als Klotzfigur/Marke
            KG.lupe(o, L, (1500, 330), 210, anker=B.px(cam, "jesus"), ein=a_lupe)
        Die Lupe weich oeffnen/schliessen mit ein=0..1; die Menge im Hauptbild weich umschalten mit menge_a (nie menge an/aus von einem
        Bild zum naechsten)."""
        hell = self.bild(cam, t, **kw)
        if extra is not None: extra(hell)
        a = self.R.end(None, bloom=0.3, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

class Buehne:
    """Darsteller einer Szene mit EINEM Ort je Bild – gezeichnet als Figur in der Lupe (nah) und als Klotzfigur/Marke im Hauptbild (fern).
    Siehe Muster in Welt.lupenbild. rolle(name, nah, farbe, groesse, fern): nah = Netz, KG.Geher oder Funktion (x, y, z, ang, **kw);
    fern = "figur" (Klotzfigur in farbe), "marke" (leuchtender Wuerfel) oder None (im Hauptbild nichts)."""
    def __init__(self, W):
        self.W = W; self.r = {}; self.o = {}; self._pf = Punkte(W, 64, figur=True); self._pm = Punkte(W, 64)
    def rolle(self, name, nah, farbe=(0.80, 0.74, 0.62), groesse=1.1, fern="figur"):
        self.r[name] = (nah, tuple(farbe), groesse, fern)
    def stelle(self, name, x, y, z=None, ang=0.0, **kw):
        """Ort dieses Bildes (z = None: Hofhoehe bzw. Gelaende). kw gehen an das Zeichnen der Figur (strecke=, stehend= beim Geher)."""
        if z is None: z = self.W.HOF if self.W.im_hof(x, y) else float(self.W.G.h(x, y))
        self.o[name] = (float(x), float(y), float(z), float(ang), kw)
    def weg(self, name):
        self.o.pop(name, None)
    def ort(self, name, hoch=0.0):
        x, y, z = self.o[name][:3]; return (x, y, z + hoch)
    def px(self, cam, name, hoch=1.0):
        q = cam.px(self.ort(name, hoch)); return None if q is None else (q[0], q[1])
    def nah(self, hell=None, heller=1.0):
        import innen
        if hell is not None and heller != 1.0: hell(heller)
        for name, (x, y, z, ang, kw) in self.o.items():
            nah = self.r[name][0]
            if isinstance(nah, Geher): nah.draw(x, y, z, ang, **kw)
            elif callable(nah): nah(x, y, z, ang, **kw)
            else: self.W.R.draw(nah, M=innen.place(x, y, z, ang))
    def fern(self, hell=None, emis=1.0, heller=1.0):
        if hell is not None and heller != 1.0: hell(heller)
        for art, pk in (("figur", self._pf), ("marke", self._pm)):
            L = [(self.o[n][:3], self.r[n]) for n in self.o if self.r[n][3] == art]
            if L: pk.draw([(p[0], p[1], p[2] + (0.0 if art == "figur" else 2.6)) for p, _ in L], np.array([r_[2] for _, r_ in L]), np.array([r_[1] for _, r_ in L]), emis=emis if art == "figur" else 1.0)

def lupencam(p, az, el=8.0, dist=7.0, hoch=1.05, fov=24.0):
    """Kamera fuer die Lupe: schaut aus Richtung az (Grad, 0 = von Sueden nach Norden blickend) auf den Punkt p (Fuss der Figur)."""
    return drei.Cam((p[0], p[1], p[2] + hoch), dist, az, el, fov)

BLAU = (0.36, 0.62, 1.0)                                                      # Blau = Jesus und die Juenger (Marken, Linien); BLAU_T fuer Schrift
BLAU_T = (110, 170, 255)

JESUS_MANTEL = (0.34, 0.44, 0.62)                                            # gedecktes Blau (Farbcode: Blau = Jesus und die Juenger)

def jesus_figur(walk=None, zorn=0.0, **kw):
    """Jesus (kein Portraet, Gesicht nur angedeutet): ungefaerbtes Wollgewand mit Falten und Saum, Guertel, Mantel ueber der linken Schulter
    (gedecktes Blau; ueberwurf=None laesst ihn weg), Sandalen, Haar bis in den Nacken, dunkler Bart. zorn 0..1 = roter Kopf (nur der Kopf).
    Alle Posen von gewandfigur(): walk, sitz, kniend, liegend, gelagert, haltend, reiten."""
    a = dict(bart=(0.20, 0.15, 0.11), guertel=(0.46, 0.34, 0.22), haar=(0.19, 0.13, 0.09), haarstil="nacken", ueberwurf=JESUS_MANTEL, sandalen=(0.32, 0.22, 0.14), saum=(0.62, 0.56, 0.45), falten=0.055)
    a.update(kw); return gewandfigur(1.74, (0.84, 0.79, 0.68), walk=walk, zorn=zorn, **a)

def pilger_figur(i=0, h=1.68, walk=None, frau=False, kind=False, **kw):
    """Pilger in gedeckten Farben (i waehlt die Farbe). frau: Kopftuch und kein Bart; kind: klein, kein Bart. kw: Posen wie gewandfigur()."""
    pal = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)]; c = pal[i % len(pal)]
    if kind: return gewandfigur(h if h < 1.4 else 1.2, c, bart=None, walk=walk, **kw)
    if frau: return gewandfigur(h - 0.08, c, kopf=tuple(min(1.0, x * 1.15) for x in c), kopfart="tuch", bart=None, mantel=tuple(x * 0.8 for x in c), walk=walk, **kw)
    kw.setdefault("bart", bartfarbe(i)); return gewandfigur(h, c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, walk=walk, **kw)

# ------------------------------------------------------------------------------------------------ Tiere
def _ell(g, col, M, seg=18, ringe=10):
    import innen; from drei import Geo
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, seg, ringe), M)

def _vierbeiner(walk, L, zb, rb, zt, bein, col, bein_col, huf, hals, kopf, schritt=0.30, hub=0.10):
    """Rumpf und vier Beine eines Vierbeiners (Blick nach +x, Hufe auf z = 0). L = Rumpflaenge, zb = Hoehe der Rumpfmitte, rb = (halbe Breite,
    halbe Hoehe), zt = Hoehe der Beinansaetze, bein = (Radius oben, unten), hals = (Laenge, Winkel, Radius unten, oben), kopf = (Laenge, Dicke, Neigung).
    Gang: diagonale Beinpaare gemeinsam (Schritt/Trab), walk = Phase 0..1 oder None (steht). Rueckgabe: Geo, Kopfmatrix, Halsansatz."""
    import innen; from drei import Geo
    g = Geo(); ph = None if walk is None else 2 * math.pi * walk; wip = 0.0 if ph is None else 0.012 * L * math.sin(2 * ph)
    _ell(g, col, innen.tr(0, 0, zb + wip) @ innen.sc(L / 2, rb[0], rb[1]), 22, 12)
    _ell(g, col, innen.tr(0.30 * L, 0, zb + wip + 0.02 * L) @ innen.sc(L * 0.24, rb[0] * 0.98, rb[1] * 1.04), 18, 10)       # Brust/Widerrist
    _ell(g, col, innen.tr(-0.30 * L, 0, zb + wip + 0.015 * L) @ innen.sc(L * 0.23, rb[0] * 1.0, rb[1] * 1.0), 18, 10)       # Kruppe
    for i, (xo, vorn) in enumerate(((0.34 * L, True), (-0.36 * L, False))):
        for side in (1, -1):
            pz = 0.0 if ph is None else ph + (0.0 if (vorn == (side > 0)) else math.pi); sw = 0.0 if ph is None else math.sin(pz); up = 0.0 if ph is None else max(0.0, math.cos(pz))
            top = np.array([xo, side * rb[0] * 0.62, zt + wip]); fu = np.array([xo + schritt * sw * zt, side * rb[0] * 0.62, 0.035 * zt + hub * zt * up])
            kn, fu = innen._ik(top, fu, 0.53 * zt, 0.53 * zt, (1.0, 0, 0.15) if vorn else (-1.0, 0, 0.3))
            innen.capsule(g, top, kn, bein[0], bein[0] * 0.72, col, 10); innen.capsule(g, kn, fu, bein[0] * 0.70, bein[1], bein_col, 10)
            _ell(g, huf, innen.tr(fu[0] + bein[1] * 0.25, fu[1], fu[2] - 0.004) @ innen.sc(bein[1] * 1.35, bein[1] * 1.15, 0.032 * zt + bein[1] * 0.5), 10, 6)
    hl, hw, r0, r1 = hals; nick = 0.0 if ph is None else 0.05 * math.sin(2 * ph + 0.6); hw = hw + nick
    a = np.array([0.40 * L, 0, zb + rb[1] * 0.45 + wip]); b = a + np.array([math.cos(hw), 0, math.sin(hw)]) * hl
    innen.capsule(g, a, b, r0, r1, col, 14)
    kl, kd, kn_ = kopf; Hd = innen.tr(*b) @ innen.ry(kn_ - nick)                                # Kopf: +x = Schnauze
    return g, Hd, (a, b)

def esel(walk=None, gross=1.0, col=(0.52, 0.47, 0.42), decke=None):
    """Esel (Stockmass ~1,05 m), Blick nach +x, Hufe auf z = 0. walk = Gehphase 0..1 (None = steht). decke = Farbe einer Satteldecke.
    Rueckgabe: Geo mit .sitz = (x, y, z) der Sitzflaeche fuer gewandfigur(reiten=g.sitz[2]) und .kopf (Kopfmitte)."""
    import innen; from drei import Geo
    hell = (0.80, 0.76, 0.70); dk = tuple(c * 0.55 for c in col)
    g, Hd, (a, b) = _vierbeiner(walk, 1.12, 0.80, (0.215, 0.235), 0.72, (0.072, 0.046), col, tuple(c * 0.9 for c in col), (0.20, 0.17, 0.15), (0.40, 0.95, 0.135, 0.095), (0.30, 0.10, 0.55))
    _ell(g, hell, innen.tr(0, 0, 0.72) @ innen.sc(0.44, 0.19, 0.15))                            # heller Bauch
    _ell(g, col, Hd @ innen.tr(0.10, 0, 0.02) @ innen.sc(0.19, 0.098, 0.115), 16, 10); _ell(g, hell, Hd @ innen.tr(0.26, 0, -0.005) @ innen.sc(0.095, 0.074, 0.080), 14, 8)   # Kopf, helles Maul
    for side in (1, -1):                                                                        # lange Ohren
        _ell(g, col, Hd @ innen.tr(-0.03, side * 0.065, 0.10) @ innen.rx(-side * 0.30) @ innen.ry(-0.35) @ innen.tr(0, 0, 0.115) @ innen.sc(0.030, 0.044, 0.125), 10, 8)
        _ell(g, (0.10, 0.09, 0.08), Hd @ innen.tr(0.17, side * 0.075, 0.045) @ innen.sc(0.020, 0.012, 0.020), 8, 6)   # Auge
    innen.capsule(g, a + np.array([-0.07, 0, 0.11]), b + np.array([-0.07, 0, 0.07]), 0.030, 0.026, dk, 8)       # Stehmaehne
    innen.capsule(g, (-0.555, 0, 0.92), (-0.63, 0, 0.52), 0.024, 0.018, col, 8); _ell(g, dk, innen.tr(-0.635, 0, 0.45) @ innen.sc(0.035, 0.035, 0.095), 8, 6)   # Schwanz mit Quaste
    innen.capsule(g, (-0.50, 0, 1.035), (0.36, 0, 1.045), 0.022, 0.022, dk, 8)                  # Aalstrich
    if decke is not None:
        q = Geo(); q.revolve(innen._chaikin([(0.238, -0.20), (0.246, -0.17), (0.246, 0.17), (0.238, 0.20)], 1), 20, decke); innen.add(g, q, innen.tr(-0.02, 0, 0.81) @ innen.ry(math.pi / 2) @ innen.sc(1.02, 0.93, 1))
    if gross != 1.0: g = innen.add(Geo(), g, innen.sc(gross, gross, gross))
    g.sitz = (-0.02 * gross, 0.0, 1.035 * gross); g.kopf = (Hd @ np.array([0.1, 0, 0, 1.0]))[:3] * gross; return g

def schaf(walk=None, gross=1.0, wolle=(0.90, 0.87, 0.79), kopf=(0.42, 0.31, 0.23), lamm=False):
    """Schaf (Schulter ~0,65 m; lamm=True: Lamm, 0,42 m), wollig, dunkler Kopf (wie die Fettschwanzschafe der Gegend). walk = Gehphase 0..1."""
    import innen; from drei import Geo
    if lamm: gross = gross * 0.64; kopf = tuple(min(1.0, c * 1.9) for c in kopf)
    g, Hd, (a, b) = _vierbeiner(walk, 0.78, 0.50, (0.215, 0.215), 0.40, (0.040, 0.026), wolle, kopf, (0.16, 0.14, 0.12), (0.17, 0.55, 0.115, 0.085), (0.20, 0.08, 0.60), schritt=0.26)
    r = np.random.default_rng(4)
    for i in range(22):                                                                         # Wollbuckel
        u, w = r.uniform(-1, 1), r.uniform(0.15, math.pi - 0.15) * r.choice([-1, 1]); rr = r.uniform(0.085, 0.12)
        _ell(g, tuple(c * r.uniform(0.94, 1.03) for c in wolle), innen.tr(0.36 * u, 0.205 * math.sin(w) * math.sqrt(1 - 0.6 * u * u), 0.50 + 0.21 * math.cos(w) * math.sqrt(1 - 0.6 * u * u)) @ innen.sc(rr, rr, rr), 9, 6)
    _ell(g, kopf, Hd @ innen.tr(0.075, 0, -0.01) @ innen.sc(0.125, 0.072, 0.082), 14, 9); _ell(g, wolle, Hd @ innen.tr(-0.02, 0, 0.055) @ innen.sc(0.085, 0.085, 0.07), 10, 7)
    for side in (1, -1):
        _ell(g, kopf, Hd @ innen.tr(-0.005, side * 0.095, 0.01) @ innen.rx(side * 0.5) @ innen.sc(0.030, 0.062, 0.022), 8, 6); _ell(g, (0.08, 0.07, 0.06), Hd @ innen.tr(0.10, side * 0.058, 0.03) @ innen.sc(0.014, 0.009, 0.014), 6, 5)
    _ell(g, wolle, innen.tr(-0.41, 0, 0.47) @ innen.sc(0.065, 0.075, 0.12), 9, 6)               # Fettschwanz
    if gross != 1.0: g = innen.add(Geo(), g, innen.sc(gross, gross, gross))
    g.kopf = (Hd @ np.array([0.07, 0, 0, 1.0]))[:3] * gross; return g

def rind(walk=None, gross=1.0, col=(0.50, 0.34, 0.22), kalb=False):
    """Rind (Schulter ~1,30 m; kalb=True: 0,80 m, ohne Hoerner), Blick nach +x. walk = Gehphase 0..1."""
    import innen; from drei import Geo
    if kalb: gross = gross * 0.62
    hell = tuple(min(1.0, c * 1.45) for c in col); dk = tuple(c * 0.55 for c in col)
    g, Hd, (a, b) = _vierbeiner(walk, 1.75, 0.98, (0.33, 0.35), 0.84, (0.080, 0.050), col, tuple(c * 0.92 for c in col), (0.18, 0.15, 0.13), (0.34, 0.22, 0.21, 0.15), (0.40, 0.14, 0.50), schritt=0.24, hub=0.07)
    _ell(g, col, innen.tr(0.50, 0, 1.22) @ innen.sc(0.26, 0.17, 0.15), 14, 8)                   # Widerrist
    _ell(g, tuple(c * 0.95 for c in col), innen.tr(0.80, 0, 0.84) @ innen.sc(0.10, 0.045, 0.20), 10, 8)   # Wamme
    _ell(g, col, Hd @ innen.tr(0.13, 0, -0.02) @ innen.sc(0.25, 0.145, 0.155), 16, 10); _ell(g, hell, Hd @ innen.tr(0.33, 0, -0.045) @ innen.sc(0.105, 0.118, 0.098), 14, 8)
    for side in (1, -1):
        _ell(g, col, Hd @ innen.tr(-0.02, side * 0.185, 0.045) @ innen.rx(side * 0.25) @ innen.sc(0.045, 0.095, 0.035), 8, 6); _ell(g, (0.08, 0.07, 0.06), Hd @ innen.tr(0.20, side * 0.118, 0.06) @ innen.sc(0.024, 0.013, 0.024), 8, 6)
        if not kalb:
            P = [(Hd @ np.array([-0.03, side * yy, zz, 1.0]))[:3] for yy, zz in ((0.10, 0.13), (0.25, 0.18), (0.33, 0.30), (0.31, 0.42))]
            for (p0, p1), (r0, r1) in zip(zip(P[:-1], P[1:]), ((0.034, 0.028), (0.028, 0.020), (0.020, 0.006))): innen.capsule(g, p0, p1, r0, r1, (0.86, 0.82, 0.70), 8)
    innen.capsule(g, (-0.87, 0, 1.24), (-0.96, 0, 0.52), 0.030, 0.020, col, 8); _ell(g, dk, innen.tr(-0.965, 0, 0.42) @ innen.sc(0.045, 0.045, 0.13), 8, 6)
    if gross != 1.0: g = innen.add(Geo(), g, innen.sc(gross, gross, gross))
    g.kopf = (Hd @ np.array([0.13, 0, 0, 1.0]))[:3] * gross; g.sitz = (0.0, 0.0, 1.34 * gross); return g

def taube(walk=None, flug=None, gross=1.0, col=(0.74, 0.75, 0.79)):
    """Taube (30 cm), Blick nach +x, Fuesse auf z = 0. walk = Trippelphase 0..1 (Kopf nickt, Fuesse wechseln); flug = Fluegelschlag 0..1
    (Fluegel ausgebreitet, Fuesse angezogen; die Hoehe gibt die Szene). gross = Massstab (fuer die Totale ruhig 2-3)."""
    import innen; from drei import Geo
    g = Geo(); dk = tuple(c * 0.62 for c in col); ph = 0.0 if walk is None else 2 * math.pi * walk; zb = 0.115 if flug is None else 0.07
    B = innen.tr(0, 0, zb) @ innen.ry(-0.22 if flug is None else -0.05)
    _ell(g, col, B @ innen.sc(0.125, 0.062, 0.066), 16, 10); _ell(g, tuple(min(1.0, c * 1.08) for c in col), B @ innen.tr(0.055, 0, 0.012) @ innen.sc(0.075, 0.060, 0.062), 14, 8)
    _ell(g, dk, B @ innen.tr(-0.155, 0, 0.004) @ innen.sc(0.085, 0.045 if flug is None else 0.075, 0.012), 10, 6)             # Schwanz
    nk = 0.022 * math.sin(2 * ph) if walk is not None else 0.0
    kp = (B @ np.array([0.105 + nk, 0, 0.082, 1.0]))[:3]; innen.capsule(g, (B @ np.array([0.075, 0, 0.03, 1.0]))[:3], kp, 0.036, 0.028, (0.50, 0.56, 0.58), 10)   # Hals schillernd
    _ell(g, col, innen.tr(*kp) @ innen.sc(0.034, 0.030, 0.031), 12, 8); innen.limb(g, kp + np.array([0.028, 0, -0.004]), kp + np.array([0.060, 0, -0.012]), 0.009, 0.002, (0.30, 0.27, 0.25), 6)
    for side in (1, -1):
        _ell(g, (0.80, 0.30, 0.12), innen.tr(kp[0] + 0.016, side * 0.026, kp[2] + 0.006) @ innen.sc(0.007, 0.004, 0.007), 6, 5)
        if flug is None:
            _ell(g, dk, B @ innen.tr(-0.02, side * 0.052, 0.018) @ innen.rz(-side * 0.10) @ innen.sc(0.115, 0.016, 0.046), 12, 8)   # angelegter Fluegel
            sw = math.sin(ph + (0 if side > 0 else math.pi)) if walk is not None else 0.0
            fu = np.array([0.01 + 0.03 * sw, side * 0.028, 0.004 + 0.012 * max(0.0, -math.cos(ph + (0 if side > 0 else math.pi))) * (walk is not None)])
            innen.limb(g, (0.0, side * 0.028, zb - 0.03), fu, 0.006, 0.005, (0.78, 0.40, 0.36), 6); _ell(g, (0.78, 0.40, 0.36), innen.tr(fu[0] + 0.012, fu[1], fu[2]) @ innen.sc(0.022, 0.013, 0.004), 6, 4)
        else:
            w = 0.75 * math.sin(2 * math.pi * flug); n = 7; P = np.zeros((2, n, 3)); u = np.linspace(0, 1, n)
            for j, uu in enumerate(u):
                yy = side * (0.05 + 0.30 * uu * math.cos(w * (0.6 + 0.4 * uu))); zz = 0.03 + 0.30 * uu * math.sin(w * (0.6 + 0.4 * uu)); br = 0.105 * (1 - 0.75 * uu ** 2)
                P[0, j] = (0.05 + br * 0.5 - 0.03 * uu, yy, zz); P[1, j] = (0.05 - br * 1.1 - 0.06 * uu, yy, zz)
            innen.add(g, innen.gitter(Geo(), P, np.repeat(np.array([[col if j < 3 else dk for j in range(n - 1)]], np.float32), 1, 0), wrap=False, out=(0, 0, -1)), B)
    if gross != 1.0: g = innen.add(Geo(), g, innen.sc(gross, gross, gross))
    return g

def esel_mit_reiter(walk=None, figur=None, **kw):
    """Esel mit Reiter rittlings (Vorgabe: jesus_figur). walk = Gehphase des Esels; kw gehen an die Figur (turn, nod, arms, zorn ...).
    Eigene Figur: figur = lambda **k: KG.pilger_figur(2, **k). Rueckgabe: ein Geo (Blick nach +x, Hufe auf z = 0) mit .head des Reiters."""
    import innen; from drei import Geo
    e = esel(walk, decke=kw.pop("decke", (0.62, 0.30, 0.22))); wip = 0.0 if walk is None else 0.013 * math.sin(4 * math.pi * walk)
    f = (figur or jesus_figur)(reiten=e.sitz[2] - 0.065, **kw); M = innen.tr(e.sitz[0], 0, wip)
    g = innen.add(Geo(), e); f = _trafo(f, M); innen.add(g, f); g.head = f.head; g.hands = f.hands; g.Hd = f.Hd; g.hr = f.hr; return g

def tafel(o, titel, unter=None, alpha=1.0, farbe=None, unterfarbe=None, breite=None, gross=32):
    """Tafel unten links (Zahl, Jahr, Begriff): Titel in Bernstein (oder farbe), kleine zweite Zeile. Nur zum Benennen – nie den Sprecher nacherzaehlen."""
    if alpha <= 0.004: return
    QS = drei.QS; f1 = drei.font("Inter-Bold.otf", gross); w1 = (sum(f1.getlength(c) for c in titel) + 1.5 * QS * (len(titel) - 1)) / QS; w2 = 0
    if unter: f2 = drei.font("Inter-Medium.otf", 21); w2 = (sum(f2.getlength(c) for c in unter) + 0.8 * QS * (len(unter) - 1)) / QS
    w = breite or max(w1, w2) + 56; h = gross * 1.5 + (40 if unter else 8) + 16; y1 = 1024; y0 = y1 - h
    o.plate((70, y0, 70 + w, y1), 0.85 * alpha); o.text((96, y0 + 14), titel, "Inter-Bold.otf", gross, farbe or drei.AMBER, alpha, "l", 1.5, shadow=False)
    if unter: o.text((98, y0 + 22 + gross * 1.25), unter, "Inter-Medium.otf", 21, unterfarbe or drei.TEXT, alpha, "l", 0.8, shadow=False)

def quelle(o, text, alpha=1.0, y=1040):
    """Quellenzeile klein unten links (z. B. 'JOSEPHUS · JEWISH WAR 2.75' oder 'MARK 11:17')."""
    o.text((98, y), text, "Inter-Medium.otf", 17, drei.TEXT_DIM, alpha * 0.95, "l", 1.5)

def blende(ta, a0, a1, d=0.35):
    """Kapitelblende an den Szenengrenzen (ausser wo die Szenen nahtlos anschliessen): fade-Wert fuer R.end."""
    return ramp(ta, a0, a0 + d) * (1.0 - ramp(ta, a1 - d, a1))

class Punkte:
    """Viele leuchtende Marken (Wuerfel) oder Klotzfiguren mit eigener Farbe: P = Feld (n, 3), groesse Zahl oder Feld, farbe (3,) oder (n, 3).
    p = KG.Punkte(W, 500); p.draw(P, 1.2, (1, .7, .3), emis=1.0)      figur=True: Klotzfigur wie die Pilger (groesse 1.1 = Mensch)."""
    def __init__(self, W, n, figur=False, emi=3.0):
        from drei import Geo; from stadt import kisten
        if figur: g = W.g_fig
        else: g = Geo(); kisten(g, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 1.0, (1, 1, 1), emi)
        self.R = W.R; self.m = W.R.mesh(g, instances=np.zeros((n, 7), np.float32))
    def draw(self, P, groesse, farbe, emis=1.0, alpha=1.0):
        P = np.asarray(P, np.float32).reshape(-1, 3); n = len(P)
        if n == 0: return
        I = np.concatenate([P, np.broadcast_to(np.asarray(groesse, np.float32).reshape(-1, 1), (n, 1)), np.broadcast_to(np.asarray(farbe, np.float32).reshape(-1, 3), (n, 3))], 1)
        self.R.draw(self.R.instances(self.m, I), emis=emis, alpha=alpha)


class Geher:
    """Gehende Figur fuer die Lupe: n Phasen des Gehzyklus als Netze. g = KG.Geher(W, lambda ph: KG.jesus_figur(walk=ph)); g.draw(x, y, z, ang, strecke)
    strecke = zurueckgelegter Weg in m (bestimmt die Schrittphase; 1,4 m = ein Doppelschritt); steht er, strecke konstant lassen oder stehend=True."""
    def __init__(self, W, fn, n=12, schritt=1.4, steh=None):
        self.R = W.R; self.n = n; self.schritt = schritt; self.m = [W.R.mesh(fn(i / n)) for i in range(n)]; self.ms = W.R.mesh(steh if steh is not None else fn(None))
    def draw(self, x, y, z, ang, strecke=0.0, stehend=False, **kw):
        import innen; m = self.ms if stehend else self.m[int((strecke / self.schritt) % 1.0 * self.n) % self.n]
        self.R.draw(m, M=innen.place(x, y, z, ang), **kw)

def auf_weg(P, s):
    """Punkt und Richtung (Bogenmass, fuer innen.place) auf dem Linienzug P (n, 2|3) bei Bogenlaenge s (m)."""
    P = np.asarray(P, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))]); s = float(np.clip(s, 0, L[-1]))
    i = int(np.clip(np.searchsorted(L, s, "right") - 1, 0, len(P) - 2)); u = (s - L[i]) / max(L[i + 1] - L[i], 1e-9); q = P[i] + (P[i + 1] - P[i]) * u
    return q, math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])
