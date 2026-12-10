"""Gemeinsames der Kaiphas-Szenen: Licht (Morgen/Nacht), die Uhr der Woche, Hilfen fuer Wege und Boegen."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
import drei
from drei import ramp, pulse

def licht(R, art="morgen", saz=84.0, sel=25.0):
    if art == "nacht":
        R.env = dict(sunDir=(0.55, -0.45, 0.60), sunCol=(0.34, 0.43, 0.64), skyCol=(0.065, 0.09, 0.16), gndCol=(0.02, 0.025, 0.04),
                     fogCol=(0.040, 0.058, 0.105), zenith=(0.010, 0.018, 0.045), stars=1.0)   # Vollmond (Pessach = 14. Nisan)
    else:                                         # Morgen im April: Sonne tief im Osten, warm; Schatten kuehl
        a, e = math.radians(saz), math.radians(sel)
        R.env = dict(sunDir=(math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)), sunCol=(1.20, 0.96, 0.70),
                     skyCol=(0.25, 0.31, 0.47), gndCol=(0.14, 0.13, 0.14), fogCol=(0.74, 0.68, 0.64), zenith=(0.24, 0.37, 0.62), stars=0.0)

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


def schild(o, p3, s, alpha=1.0, dx=70, dy=-60, size=30, fill=drei.TEXT, sub=None, subfill=None, dot=True):
    """Beschriftung an einem Weltpunkt auf dunkler Tafel (gut lesbar ueber hellem Stein). subfill: Farbe der zweiten Zeile (fett)."""
    if alpha <= 0.004: return
    q = o.cam.px(p3)
    if q is None: return
    x, y = q[0], q[1]; tx, ty = x + dx, y + dy; QS = drei.QS
    f1 = drei.font("Inter-Bold.otf", size); w1 = (sum(f1.getlength(c) for c in s) + 1.5 * QS * (len(s) - 1)) / QS; ss = size * 0.74; w2 = 0
    if sub: f2 = drei.font("Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss); w2 = (sum(f2.getlength(c) for c in sub) + 0.8 * QS * (len(sub) - 1)) / QS
    w = max(w1, w2) + 36; h = size * 1.5 + (ss * 1.45 if sub else 0) + 8; bx = tx if dx >= 0 else tx - w
    o.line([(x, y), (tx, ty)], fill, 2.0, alpha * 0.9)
    if dot: o.dot((x, y), 5.0, fill, alpha)
    o.plate((bx, ty - h / 2, bx + w, ty + h / 2), 0.9 * alpha)
    o.text((bx + 18, ty - h / 2 + size * 0.22 + 4), s, "Inter-Bold.otf", size, fill, alpha, "l", 1.5, shadow=False)
    if sub: o.text((bx + 18, ty - h / 2 + size * 1.42 + 4), sub, "Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss, subfill or drei.TEXT_DIM, alpha, "l", 0.8, shadow=False)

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
def gewandfigur(h=1.72, kleid=(0.93, 0.91, 0.84), kopf=None, bart=(0.30, 0.26, 0.22), guertel=None, mantel=None, arms=None, turn=0.0, nod=0.0, walk=None, skin=None, haar=(0.20, 0.16, 0.12), zorn=0.0, sitz=None, reach=None, lean=0.0):
    """Stehende Figur im langen Gewand (Blick nach +x, Fuesse auf z = 0). kopf: Farbe von Kopftuch/Turban (None = Haar), guertel: Farbe der
    Schaerpe, mantel: Farbe eines Ueberwurfs ueber die Schultern. Gibt Geo zurueck (g.head = Kopfmitte)."""
    import innen; from drei import Geo
    s = h / 1.75; kw = dict(h=h, coat=kleid, legs=kleid, skirt=0, collar=False, hair=haar, style="kurz", shoes=(0.42, 0.30, 0.20), turn=turn, nod=nod)
    if arms is not None: kw["arms"] = arms
    if walk is not None: kw["walk"] = walk
    if zorn > 0: sk = skin or innen.SKIN; skin = tuple(a_ + (b_ - a_) * zorn for a_, b_ in zip(sk, (0.86, 0.22, 0.16)))   # zorn 0..1: der Kopf wird rot
    if skin is not None: kw["skin"] = skin
    if reach is not None: kw["reach"] = reach
    if lean: kw["lean"] = lean
    if sitz is not None: kw.update(sit=True, seat=sitz, skirt=1)                # sitz = Sitzhoehe in m (z. B. 0.46 Hocker, 0.30 Polster)
    g = innen.figur(**kw); rock = Geo(); d = tuple(c * 0.90 for c in kleid)
    if sitz is None: rock.revolve(innen._chaikin([(0.19 * s, 1.02 * s), (0.215 * s, 0.80 * s), (0.25 * s, 0.45 * s), (0.30 * s, 0.07 * s), (0.27 * s, 0.05 * s)], 2), 20, d); innen.add(g, rock, innen.sc(0.80, 1, 1))
    if guertel is not None: gt = Geo(); gt.revolve([(0.222 * s, 1.00 * s), (0.228 * s, 1.03 * s), (0.228 * s, 1.08 * s), (0.220 * s, 1.11 * s)], 20, guertel); innen.add(g, gt, innen.sc(0.72, 1, 1))
    if mantel is not None: mt = Geo(); mt.revolve(innen._chaikin([(0.10 * s, 1.50 * s), (0.25 * s, 1.44 * s), (0.275 * s, 1.20 * s), (0.27 * s, 0.75 * s), (0.25 * s, 0.72 * s)], 2), 20, mantel); innen.add(g, mt, innen.sc(0.72, 1.02, 1))
    if sitz is not None: guertel = mantel = None
    hd = np.asarray(g.head); hr = g.hr
    if bart is not None: innen.add(g, Geo().sphere((0, 0, 0), 1.0, bart, 0.0, 14, 8), innen.tr(hd[0] + hr * 0.42, hd[1], hd[2] - hr * 0.62) @ innen.sc(hr * 0.62, hr * 0.74, hr * 0.62))
    if kopf is not None: innen.add(g, Geo().sphere((0, 0, 0), 1.0, kopf, 0.0, 18, 10), innen.tr(hd[0] - hr * 0.10, hd[1], hd[2] + hr * 0.52) @ innen.sc(hr * 1.12, hr * 1.12, hr * 0.80))
    return g

def kaiphas_figur(nod=-0.22, turn=0.0, **kw):
    """Am Werktag weisses Leinen mit bunter Schaerpe und Kopfbund (der Ornat liegt in der Antonia). nod < 0 = Kopf gehoben, turn = Kopf gedreht."""
    if "sitz" not in kw: kw.setdefault("arms", ((0.05, 0.35), (0.05, 0.35)))
    return gewandfigur(1.74, (0.95, 0.94, 0.88), kopf=(0.97, 0.96, 0.92), bart=(0.36, 0.33, 0.30), guertel=(0.42, 0.22, 0.50), nod=nod, turn=turn, **kw)

def soldat_figur():
    """Hilfstruppen-Soldat: rote Tunika (Rot = Rom), Kettenhemd, Helm, ovaler Schild am linken Arm (die Hand liegt HINTER dem Schild),
    Lanze senkrecht in der rechten Faust. Blick nach +x."""
    import innen; from drei import Geo
    rot = (0.72, 0.12, 0.09); sx, sy = 0.24, -0.27
    g = innen.figur(h=1.74, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17),
                    reach=((0.17, 0.30, 1.06), (sx - 0.045, sy, 1.12)))
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, innen.sc(0.74, 1, 1))     # Tunika bis ans Knie
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))        # Kettenhemd
    hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.56), 0.0, 18, 10), innen.tr(hd[0] - hr * 0.08, hd[1], hd[2] + hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))   # Helm
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.58, 0.16, 0.10), 0.0, 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))                          # ovaler Schild vor Arm und Hand
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.70, 0.62, 0.36), 0.0, 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))                           # Schildbuckel
    innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)   # Lanze in der Faust
    return g

def lupe(o, bild, mitte, r, anker=None, alpha=1.0, col=None, titel=None, unter=None, seite="r", unterfarbe=None):
    """Lupe wie im Sarajevo-Film: runder, vergroesserter Ausschnitt (bild = quadratisches PIL-Bild aus Welt.lupenbild) mit Ring;
    Fuehrungslinie zum Bildpunkt anker (wo die Sache im grossen Bild steht), dort ein kleiner Ring. titel/unter: Tafel neben der Lupe."""
    if alpha <= 0.004: return
    col = col or drei.AMBER; QS = drei.QS; cx, cy = mitte; D = int(2 * r * QS)
    if anker is not None:
        dx, dy = anker[0] - cx, anker[1] - cy; L = math.hypot(dx, dy)
        if L > r + 14:
            o.line([(cx + dx / L * r, cy + dy / L * r), (anker[0] - dx / L * 13, anker[1] - dy / L * 13)], col, 2.2, alpha * 0.9)
            lay = o._layer(); d = ImageDraw.Draw(lay); d.ellipse([(anker[0] - 13) * QS, (anker[1] - 13) * QS, (anker[0] + 13) * QS, (anker[1] + 13) * QS], outline=(*col, int(255 * alpha)), width=int(2.4 * QS)); o.im.alpha_composite(lay)
    sm = bild.resize((D, D), Image.LANCZOS).convert("RGBA"); mask = Image.new("L", (D * 2, D * 2), 0); ImageDraw.Draw(mask).ellipse((2, 2, 2 * D - 3, 2 * D - 3), fill=int(255 * alpha)); sm.putalpha(mask.resize((D, D), Image.LANCZOS))
    lay = o._layer(); d = ImageDraw.Draw(lay); X, Y = int((cx - r) * QS), int((cy - r) * QS)
    d.ellipse((X - 9 * QS, Y - 3 * QS, X + D + 9 * QS, Y + D + 15 * QS), fill=(2, 4, 9, int(110 * alpha)))                                                         # weicher Schatten
    lay.alpha_composite(sm, (X, Y)); d.ellipse((X - 2 * QS, Y - 2 * QS, X + D + 2 * QS, Y + D + 2 * QS), outline=(*col, int(255 * alpha)), width=int(4 * QS))
    o.im.alpha_composite(lay); o.used = True
    if titel:
        f1 = drei.font("Inter-Bold.otf", 30); w1 = (sum(f1.getlength(c) for c in titel) + 1.5 * QS * (len(titel) - 1)) / QS; w2 = 0
        if unter: f2 = drei.font("Inter-Medium.otf", 21); w2 = (sum(f2.getlength(c) for c in unter) + 0.8 * QS * (len(unter) - 1)) / QS
        w = max(w1, w2) + 36; h = 52 + (32 if unter else 0); bx = cx + r + 22 if seite == "r" else cx - r - 22 - w; by = cy - h / 2
        if seite == "u": bx = cx - w / 2; by = cy + r + 18
        o.plate((bx, by, bx + w, by + h), 0.9 * alpha); o.text((bx + 18, by + 9), titel, "Inter-Bold.otf", 30, col, alpha, "l", 1.5, shadow=False)
        if unter: o.text((bx + 18, by + 49), unter, "Inter-Medium.otf", 21, unterfarbe or drei.TEXT_DIM, alpha, "l", 0.8, shadow=False)

MORGEN = None
def licht_misch(R, nacht):
    """Zwischen Morgen (0) und Nacht (1) ueberblenden (Abend)."""
    licht(R); a = dict(R.env)
    if nacht <= 0: return
    licht(R, "nacht"); b = dict(R.env)
    R.env = {k: (tuple(x + (y - x) * nacht for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else a[k] + (b[k] - a[k]) * nacht) for k in a}
    R.env["sunDir"] = a["sunDir"]                                            # Schattenkarte bleibt die des Morgens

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
        self.wt = pal[r.integers(0, len(pal), nw)]; g = Geo(); kisten(g, 0.0, 0.0, 0.30, 0.22, 0.0, 0.0, 1.5, (1, 1, 1)); oktaeder(g, np.array([0.0]), np.array([0.0]), 1.64, 0.15, 0.16, (0.8, 0.62, 0.5))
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

    def menge_um(self, p, r_nah=13.0, r_frei=1.5, blick=None, n_max=44, frei=()):
        """Fuer die Lupe mitten im vollen Hof: (Netz der Klotz-Menge OHNE die Figuren naeher als r_nah an p, Netz mit schoenen Pilgerfiguren
        an deren Stelle). blick: Punkt, zu dem die Nahen schauen (Vorgabe p). frei: weitere Kreise (x, y, r), die leer bleiben (Tisch, Weg).
        Aufruf: W.lupenbild(cam, t, menge=W.menge_um(p)) – der Hof hinter der Lupe ist dann voll, aber keine Kloetze stehen im Vordergrund."""
        import stadt, innen; from drei import Geo
        key = (round(p[0]), round(p[1]), r_nah, None if blick is None else (round(blick[0]), round(blick[1])), tuple(frei))
        if key not in self._sn:
            v = self.S.volk; d = np.hypot(v[:, 0] - p[0], v[:, 1] - p[1]); fern = d > r_nah; nah = (~fern) & (d > r_frei)
            for (fx, fy, fr) in frei: nah &= np.hypot(v[:, 0] - fx, v[:, 1] - fy) > fr
            g = Geo(); stadt.figuren(g, v[fern, 0], v[fern, 1], np.full(int(fern.sum()), self.HOF), np.random.default_rng(7)); stadt.markt(g); m_fern = self.R.mesh(g)
            idx = np.where(nah)[0]; idx = idx[np.argsort(d[idx])][:n_max]; r = np.random.default_rng(5); bl = p if blick is None else blick
            F = [pilger_figur(i, h=1.60 + 0.03 * i, frau=(i % 3 == 1), kind=(i == 5)) for i in range(6)]; g = Geo()
            for j, i in enumerate(idx):
                w = math.atan2(bl[1] - v[i, 1], bl[0] - v[i, 0]) + r.normal(0, 0.35); innen.put(g, F[int(r.integers(0, 6))], v[i, 0], v[i, 1], self.HOF, w)
            self._sn[key] = (m_fern, self.R.mesh(g) if len(idx) else None, (p[0], p[1], r_nah))
        return self._sn[key]

    def marke(self, p, groesse, col, emis=1.0):
        """Leuchtender Wuerfel als Wegpunkt (Farbe col 0..1)."""
        R = self.R; R.draw(R.instances(self.m_pk, np.array([[p[0], p[1], p[2], groesse, *col]], np.float32)), emis=emis)

    def hell(self, f):
        P = self.R.prog
        for k_ in ("sunCol", "skyCol", "gndCol"): P[k_].value = tuple(v * f for v in self.e0[k_])

    def bild(self, cam, t, dk=1.0, vk=1.0, sold=0.0, nacht=0.0, fog=0.00016, kaiphas=True, volk=True, lichter=0.0, nah=None, ohne_klotz=False, menge=None):
        """dk: Helligkeit der Welt, vk: der Menschen (0..1). sold: Soldaten rot leuchtend (0..1). nacht: 0 Morgen … 1 Nacht.
        lichter: Lichter ueber der Menge. nah: Netz aus soldaten_nah() statt der Klotz-Soldaten (nur fuer die Lupe, mit ohne_klotz=True)."""
        R = self.R; S = self.S
        licht_misch(R, nacht); e0 = self.e0 = dict(R.env)
        if dk < 1.0:
            for k_ in ("sunCol", "skyCol", "gndCol"): R.env[k_] = tuple(v * dk for v in e0[k_])
            R.env["fogCol"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["fogCol"]); R.env["zenith"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["zenith"])
        R.begin(cam, fog=fog); S.draw(volk=0.0, rauch=0.0, nacht=nacht)
        if volk:
            self.hell(vk); H_ = self.hofgang(t)
            if menge is None: R.draw(S.m_volk, emis=1.0 + 0.5 * (1 - dk) * vk)
            else:                                                             # Lupe im vollen Hof: ferne Kloetze, nahe als Figuren (etwas aufgehellt)
                R.draw(menge[0]); H_ = H_[np.hypot(H_[:, 0] - menge[2][0], H_[:, 1] - menge[2][1]) > menge[2][2] + 2.0]
                if menge[1] is not None: self.hell(vk * 1.5); R.draw(menge[1]); self.hell(vk)
            R.draw(R.instances(self.m_hw, H_))
        self.hell(max(dk, sold))
        if not ohne_klotz:
            R.draw(S.m_sold)
            if sold > 0: R.ctx.depth_func = "<="; R.draw(S.m_sold, emis=1.0 + 15.0 * sold, glow=(0.5 * sold, 0.05 * sold, 0.03 * sold)); R.ctx.depth_func = "<"
        if nah is not None: self.hell(2.4); R.draw(nah, glow=(0.05 * sold, 0.0, 0.0))
        self.hell(dk); R.draw(R.instances(self.m_w, self.walker(t)))
        if kaiphas and float(np.linalg.norm(cam.eye - np.array(self.kp))) > 3.0: self.hell(dk * (1.0 if kaiphas is True else kaiphas)); R.draw(self.m_kp, M=self.kp_M()); self.hell(dk)
        if lichter > 0: self.hell(1.0); R.draw(self.m_li, emis=lichter); self.hell(dk)
        return self.hell

    def schluss(self, cam, t, staerke=0.42):
        R = self.R; ar = np.array(self.altar); ra = staerke * float(np.clip((np.linalg.norm(cam.eye - ar) - 140) / 120, 0, 1))
        if ra > 0: m = R.instances(self.m_rk, self.rauch(t)); R.draw(m, depth_only=True); R.ctx.depth_func = "<="; R.draw(m, alpha=ra); R.ctx.depth_func = "<"

    def lupenbild(self, cam, t, extra=None, **kw):
        """Rendert die Welt aus der Lupenkamera und gibt das mittlere Quadrat als Bild zurueck. extra(hell): zeichnet Eigenes dazu.
        VOR dem Hauptbild aufrufen (benutzt dieselben Puffer)."""
        hell = self.bild(cam, t, **kw)
        if extra is not None: extra(hell)
        a = self.R.end(None, bloom=0.3, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

def lupencam(p, az, el=8.0, dist=7.0, hoch=1.05, fov=24.0):
    """Kamera fuer die Lupe: schaut aus Richtung az (Grad, 0 = von Sueden nach Norden blickend) auf den Punkt p (Fuss der Figur)."""
    return drei.Cam((p[0], p[1], p[2] + hoch), dist, az, el, fov)

BLAU = (0.36, 0.62, 1.0)                                                      # Blau = Jesus und die Juenger (Marken, Linien); BLAU_T fuer Schrift
BLAU_T = (110, 170, 255)

def jesus_figur(walk=None, zorn=0.0, **kw):
    """Schlichtes ungefaerbtes Wollgewand, kein Kopftuch, dunkler Bart (kein Portraet; Gesicht nur angedeutet). zorn 0..1 = roter Kopf."""
    return gewandfigur(1.70, (0.80, 0.74, 0.62), bart=(0.20, 0.15, 0.11), guertel=(0.46, 0.34, 0.22), haar=(0.18, 0.13, 0.09), walk=walk, zorn=zorn, **kw)

def pilger_figur(i=0, h=1.68, walk=None, frau=False, kind=False):
    """Pilger in gedeckten Farben (i waehlt die Farbe). frau: Kopftuch und kein Bart; kind: klein, kein Bart."""
    pal = [(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)]; c = pal[i % len(pal)]
    if kind: return gewandfigur(h if h < 1.4 else 1.2, c, bart=None, walk=walk)
    if frau: return gewandfigur(h - 0.08, c, kopf=tuple(min(1.0, x * 1.15) for x in c), bart=None, mantel=tuple(x * 0.8 for x in c), walk=walk)
    return gewandfigur(h, c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), walk=walk)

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
