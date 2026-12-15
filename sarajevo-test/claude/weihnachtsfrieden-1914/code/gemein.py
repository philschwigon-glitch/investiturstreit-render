"""Gemeinsames der Szenen (Weihnachtsfrieden 1914): Licht, Karte von 1914, Schilder, Lupe, Kamerahilfen. Die allgemeinen Teile stammen
unveraendert aus kaiphas-neu/code/k_gemein.py."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import drei
from drei import ramp, pulse, ease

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
def lupencam(p, az, el=8.0, dist=7.0, hoch=1.05, fov=24.0):
    """Kamera fuer die Lupe: schaut aus Richtung az (Grad, 0 = von Sueden nach Norden blickend) auf den Punkt p (Fuss der Figur)."""
    return drei.Cam((p[0], p[1], p[2] + hoch), dist, az, el, fov)

BLAU = (0.36, 0.62, 1.0)                                                      # Blau = Jesus und die Juenger (Marken, Linien); BLAU_T fuer Schrift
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



# ------------------------------------------------------------------------------------------------ Karte Europa 1914
ROT_T = (255, 84, 70); FELDGRAU_T = (132, 156, 150); KHAKI_T = (196, 170, 112)
def _weich(A, sig):
    """Weichzeichnen eines Zahlenfelds (PIL kann GaussianBlur nicht auf Gleitkomma): verkleinern (Mittelwert) und glatt wieder vergroessern."""
    h, w = A.shape; s = max(1.0, sig * 1.6); im = Image.fromarray(np.ascontiguousarray(A, np.float32), "F")
    return np.asarray(im.resize((max(2, int(round(w / s))), max(2, int(round(h / s)))), Image.BOX).resize((w, h), Image.BICUBIC), np.float32)

class Karte1914:
    """Europa mit den Staatsgrenzen von 1914 (historical-basemaps world_1914, GPL-3.0; Bayern: heutiger Umriss aus Natural Earth als
    Naeherung). bild(lon0, lat0, breite, farben={Name: (rgb, anteil)}) -> (Bild, px). Namen wie in data/europa-1914.json."""
    D = "German Empire"; A = "Austro-Hungarian Empire"; RU = "Russian Empire"; F = "France"; GB = "United Kingdom of Great Britain and Ireland"; S = "Serbia"; B = "Belgium"
    def __init__(self):
        d = json.load(open(os.path.join(drei.ROOT, "data", "europa-1914.json")))
        self.land = {k: [np.array(r, float) for r in v] for k, v in d["laender"].items()}
        self.bayern = [np.array(r, float) for r in d["bayern"]]; self.fluss = {k: [np.array(r, float) for r in v] for k, v in d["fluss"].items()}
    def _relief(self, im, lon0, lat0, c, k):
        """Schummerung aus dem Hoehenraster data/europa-hoehe.npz (Mapzen/AWS Terrain Tiles, Zoom 6, ~1,5 km; Quellen: SRTM, GMTED u. a., offen lizenziert –
        siehe quellen/daten-quellen.md). Licht aus Nordwest. Die Staerke haengt an der echten Hangneigung, nicht am Bildausschnitt: beim Zoomen pumpt nichts."""
        if not hasattr(self, "_dem"):
            pf = os.path.join(drei.ROOT, "data", "europa-hoehe.npz")
            if not os.path.exists(pf): self._dem = None
            else: d = np.load(pf); self._dem = (d["h"].astype(np.float32), float(d["lon0"]), float(d["lon1"]), float(d["lat0"]), float(d["lat1"]))
        if self._dem is None: return im
        Hh, a0, a1, b0, b1 = self._dem; Wp, Hp = im.size; f = 4; w, h = Wp // f, Hp // f
        lonA = lon0 - (Wp / 2) / (c * k); lonB = lon0 + (Wp / 2) / (c * k); latT = lat0 + (Hp / 2) / k; latB = lat0 - (Hp / 2) / k
        sx = Hh.shape[1] / (a1 - a0); sy = Hh.shape[0] / (b1 - b0); box = ((lonA - a0) * sx, (b1 - latT) * sy, (lonB - a0) * sx, (b1 - latB) * sy)
        if not hasattr(self, "_dem_im"): self._dem_im = Image.fromarray(Hh, "F")
        Z = np.asarray(self._dem_im.transform((w, h), Image.EXTENT, box, Image.BILINEAR), np.float32)
        if (box[2] - box[0]) > 1.5 * w:                                                                    # weit herausgezoomt: vorher glaetten, sonst flimmern einzelne Gipfel
            Z = _weich(Z, (box[2] - box[0]) / w * 0.35)
        zf = w / max(box[2] - box[0], 1e-6); st = 1.0                                                      # Bildpunkte (Viertelraster) je Rasterzelle
        if zf > 1.2: Z = _weich(Z, zf * 0.9); st = 1.0 / (1.0 + 0.10 * (zf - 1.2))                         # tief hineingezoomt: das Raster ist groeber als das Bild – glaetten (sonst Webmuster) und zuruecknehmen
        pm = 111000.0 / k * f; zy, zx = np.gradient(Z); bb = (zx + zy) / (1.414 * pm)
        land = np.clip(Z / 4.0, 0.0, 1.0); fak = 1.0 + land * st * (0.34 * np.tanh(bb * 13.0) + 0.10 * np.clip(Z / 2400.0, 0.0, 1.0))
        saum = _weich(land, max(2.0, w / 55.0)) * (1.0 - land)      # Meer: heller Saum vor der Kueste
        F = np.asarray(Image.fromarray(fak, "F").resize((Wp, Hp), Image.BICUBIC), np.float32)[..., None]; S_ = np.asarray(Image.fromarray(saum, "F").resize((Wp, Hp), Image.BILINEAR), np.float32)[..., None]
        A = np.asarray(im, np.float32) * F + S_ * np.array((10.0, 17.0, 27.0), np.float32)
        return Image.fromarray(np.clip(A, 0, 255).astype(np.uint8), "RGB")
    def bild(self, lon0, lat0, breite, farben=None, bayern=0.0, grenzen=1.0, fluesse=()):
        W, H, QS = drei.W, drei.H, drei.QS; c = math.cos(math.radians(lat0)); k = W * QS / (breite * c); farben = farben or {}
        def P(A): return np.stack([(A[:, 0] - lon0) * c * k + W * QS / 2, (lat0 - A[:, 1]) * k + H * QS / 2], 1)
        im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im); gr = (34, 42, 58)
        def sichtbar(Q): return Q[:, 0].max() > 0 and Q[:, 0].min() < W * QS and Q[:, 1].max() > 0 and Q[:, 1].min() < H * QS
        zeichnen = []
        for nm, R_ in self.land.items():
            f, a = farben.get(nm, (gr, 0.0)); col = tuple(int(round(g + (x * 0.42 - g) * a)) for g, x in zip(gr, f)); rand = tuple(int(round(104 + (x - 104) * a)) for x in f) if a > 0 else None
            for A in R_:
                Q = P(A)
                if sichtbar(Q): zeichnen.append((Q, col, rand))
        for Q, col, _ in zeichnen: dr.polygon([tuple(q) for q in Q], fill=col)
        if drei.LOOK: im = self._relief(im, lon0, lat0, c, k); dr = ImageDraw.Draw(im)                    # Runde 7c: Gelaende als weiche Schummerung, heller Saum im Meer vor der Kueste
        w = max(1, int(round(1.3 * QS)))
        for Q, _, rand in zeichnen:
            if rand is None and grenzen > 0: dr.line([tuple(q) for q in Q] + [tuple(Q[0])], fill=tuple(int(34 + (v - 34) * grenzen) for v in (92, 108, 136)), width=w)
        for Q, _, rand in zeichnen:
            if rand is not None: dr.line([tuple(q) for q in Q] + [tuple(Q[0])], fill=rand, width=max(2, int(round(2.2 * QS))))
        for nm in fluesse:
            for A in self.fluss.get(nm, []):
                Q = P(A); wb = max(2, int(1.6 * QS))
                if drei.LOOK and sichtbar(Q):                                                             # Runde 7d: im tiefen Zoom bekommt der Strom seine echte Breite (Rhein/Donau ~350 m, sonst ~150 m) und runde Boegen statt Knicke
                    wr = (0.35 if nm in ("Rhine", "Rhein", "Danube", "Donau") else 0.15) * k / 111.0; wr = min(wr, 7.0 * QS)                                    # gedeckelt: die Flussdaten sind grob, ein breites Band wuerde den Fehler zeigen
                    if wr > wb:
                        for _ in range(3): Q = np.concatenate([Q[:1], np.stack([0.75 * Q[:-1] + 0.25 * Q[1:], 0.25 * Q[:-1] + 0.75 * Q[1:]], 1).reshape(-1, 2), Q[-1:]])
                        dr.line([tuple(q) for q in Q], fill=(40, 60, 92), width=int(wr + 2 * QS), joint="curve"); wb = int(wr)
                dr.line([tuple(q) for q in Q], fill=(58, 84, 122), width=wb, joint="curve")
        if bayern > 0:
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay)
            for A in self.bayern:
                Q = [tuple(q) for q in P(A)]; d2.polygon(Q, fill=(255, 184, 70, int(70 * bayern))); d2.line(Q + [Q[0]], fill=(255, 184, 70, int(255 * bayern)), width=max(2, int(2.2 * QS)))
            im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
        return im, (lambda lon, lat: (((lon - lon0) * c * k + W * QS / 2) / QS, ((lat0 - lat) * k + H * QS / 2) / QS))

def km(a, b):
    """Grosskreis-Entfernung zweier (lon, lat) in km."""
    la1, la2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0] - a[0])
    return 6371.0 * math.acos(min(1.0, math.sin(la1) * math.sin(la2) + math.cos(la1) * math.cos(la2) * math.cos(dl)))

# ---- Weg auf der Karte (Weihnachtsfrieden, sechste Fassung): weicher Schein, laufender Kopf, Ankunft mit Ringen; Karten-Zoom
def auf_weg(P, u):
    """Punkt bei Anteil u (0..1) der Bogenlaenge – stetig, nicht auf Stuetzpunkte gerastet."""
    P = np.asarray(P, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); e = s[-1] * float(np.clip(u, 0, 1))
    return (float(np.interp(e, s, P[:, 0])), float(np.interp(e, s, P[:, 1])))
def weg(o, P, u, col, alpha=1.0, breite=4.0, kopf=True):
    """Weglinie bis Anteil u: breiter schwacher Schein darunter, Linie, heller Kopf (solange unterwegs)."""
    if alpha <= 0.004 or u <= 0: return
    strich(o, P, u, col, breite * 3.4, alpha * 0.16); strich(o, P, u, col, breite * 1.9, alpha * 0.22); strich(o, P, u, col, breite, alpha)
    if kopf and u < 1.0: q = auf_weg(P, u); o.dot(q, breite * 3.6, col, alpha * 0.28); o.dot(q, breite * 1.5, (255, 255, 255), alpha)
def ankunft(o, p, t, t0, col, alpha=1.0, r=44.0):
    """Zwei auslaufende Ringe am Ziel ab t0 (je 0,8 s)."""
    from PIL import ImageDraw
    for k in (0.0, 0.32):
        v = (t - t0 - k) / 0.8
        if 0.0 < v < 1.0 and alpha > 0.004:
            lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; rr = (9.0 + r * (1 - (1 - v) ** 2)) * QS; x, y = p[0] * QS, p[1] * QS
            d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(*col, int(255 * alpha * (1 - v) ** 1.5)), width=max(1, int(3 * QS))); o.im.alpha_composite(lay); o.used = True
def zoom(o, p, sc, nach=None):
    """Den bisherigen Auftrag um den Bildpunkt p mit Faktor sc vergroessern; p erscheint bei `nach` (Vorgabe: bleibt, wo er ist)."""
    from PIL import Image
    if not o.used or abs(sc - 1.0) < 1e-4 and nach is None: return
    k = o.im.width / 1920.0; px_, py_ = p[0] * k, p[1] * k; dx, dy = (px_, py_) if nach is None else (nach[0] * k, nach[1] * k)
    o.im = o.im.transform(o.im.size, Image.AFFINE, (1 / sc, 0, px_ - dx / sc, 0, 1 / sc, py_ - dy / sc), Image.BICUBIC)

# ---- Kartenflug (Stilmittel ab 13.12., Wunsch des Auftraggebers: „genuesslich“ von der Karte in die Szene und zurueck, ohne Schnitt)
# Karte und Welt haben in jedem Bild DENSELBEN Mittelpunkt und DIESELBE Sichtbreite; die Karte wird je Bild neu als Vektor gezeichnet
# (nichts wird aufgeblasen), die Kamera steht anfangs senkrecht mit Norden oben und kippt erst unten in die Schraegsicht.
def sanft(u, ein=1.25, aus=2.2):
    """0..1 -> 0..1: weich anfahren, lange ausrollen (fuer Hineinfluege; fuer Hinausfluege 1 - sanft(1 - u))."""
    u = min(1.0, max(0.0, u)); return 1.0 - (1.0 - u ** ein) ** aus
def breite_m(dist, fov=38.0): return 2.0 * dist * math.tan(math.radians(fov) / 2) * drei.W / drei.H
def dist_m(breite, fov=38.0): return breite / (2.0 * math.tan(math.radians(fov) / 2) * drei.W / drei.H)
class Kartenflug:
    """ort_ll = (lon, lat) des Zielorts; ort_xyz = derselbe Punkt in der Welt; karte_ll/karte_b = Mittelpunkt und Breite (Grad Laenge) der ruhenden Karte;
    unten = (ziel_xyz, dist, az, el, fov) der Kamera am Boden; nord = Azimut der Welt, bei dem Norden im Bild oben liegt (Lechfeld-Raster: 18.8);
    ost = Weltazimut der Ostrichtung-Verschiebung wird daraus abgeleitet. stand(s) mit s = 0 (Karte) .. 1 (unten) -> (Cam, (lon0, lat0, breite_grad), karten_alpha)."""
    def __init__(self, ort_ll, ort_xyz, karte_ll, karte_b, unten, nord=0.0, b_karte=(9000.0, 3200.0), b_kipp=(5200.0, 500.0)):
        self.ll, self.o, self.kll, self.kb, self.unten, self.nord, self.bk, self.bkp = ort_ll, np.asarray(ort_xyz, float), karte_ll, karte_b, unten, nord, b_karte, b_kipp
        self.c = math.cos(math.radians(ort_ll[1])); self.b0 = karte_b * 111320.0 * self.c; self.b1 = breite_m(unten[1], unten[4])
    def stand(self, s):
        s = min(1.0, max(0.0, s)); b = math.exp(math.log(self.b0) + (math.log(self.b1) - math.log(self.b0)) * s); f = (b / self.b0) * (1.0 - s)
        lon0 = self.ll[0] + (self.kll[0] - self.ll[0]) * f; lat0 = self.ll[1] + (self.kll[1] - self.ll[1]) * f
        ost = (lon0 - self.ll[0]) * 111320.0 * self.c; nrd = (lat0 - self.ll[1]) * 111320.0; a = math.radians(self.nord)       # Kartenversatz in die Welt drehen
        oben = self.o + np.array((ost * math.cos(a) + nrd * math.sin(a), -ost * math.sin(a) + nrd * math.cos(a), 0.0))
        k = (math.log(self.bkp[0]) - math.log(b)) / (math.log(self.bkp[0]) - math.log(self.bkp[1])); k = min(1.0, max(0.0, k)); k = k * k * (3 - 2 * k)
        zt, dist, az, el, fov = self.unten; ziel = oben + (np.asarray(zt, float) - oben) * k
        cam = drei.Cam(tuple(ziel), dist_m(b, fov), self.nord + (az - self.nord) * k, 89.0 + (el - 89.0) * k, fov)
        ka = (math.log(b) - math.log(self.bk[1])) / (math.log(self.bk[0]) - math.log(self.bk[1])); ka = min(1.0, max(0.0, ka)); ka = ka * ka * (3 - 2 * ka)
        return cam, (lon0, lat0, b / (111320.0 * self.c)), ka

def karte_legen(o, im, a, loch=None):
    """Kartenbild mit Deckkraft a auflegen. loch = (x, y, r_px, a_innen): runde, weich auslaufende Oeffnung um den Zielort (logische Pixel) –
    die echte Landschaft waechst aus dem Punkt heraus, der Modellrand bleibt verdeckt."""
    if a <= 0.004: return
    im = im.convert("RGBA")
    if loch is None or loch[3] >= 0.996: im.putalpha(int(round(255 * min(1.0, a))))
    else:
        k = im.width / 1920.0; w, h = im.width // 8, im.height // 8; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx * 8 / k - loch[0], yy * 8 / k - loch[1]) / max(1.0, loch[2])
        u = np.clip((d - 0.35) / 0.65, 0, 1); u = u * u * (3 - 2 * u); m = (loch[3] + (1 - loch[3]) * u) * min(1.0, a)
        im.putalpha(Image.fromarray((m * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR))
    o.im.alpha_composite(im); o.used = True
