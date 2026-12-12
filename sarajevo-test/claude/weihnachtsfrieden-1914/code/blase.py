"""Sprechblasen mit Symbol statt Text (Rueckmeldung 7, Block 2: "camping club" -> Zelt, Antwort -> Haken).

    import blase
    blase.zeichne(o, cam, kopfpunkt3d, "zelt", a, seite="l", gross=1.0)

o = drei.Overlay, cam = drei.Cam, kopfpunkt3d = Weltpunkt knapp ueber dem Scheitel der sprechenden Figur,
a = Deckkraft 0..1 (z. B. drei.pulse(ta, t0, t1, 0.25, 0.3)), seite = "l"/"r": die Blase steht links/rechts
versetzt ueber dem Kopf (Zipfel zeigt auf den Kopfpunkt), gross = Massstab (1.0 = 92 x 74 Bildpunkte bei 1080p).
Symbole: zelt, haken, frage, ruf, telefon, ballon, nein, auge, segel.  Kein Text.

Die Blase wird beim Einblenden leicht groesser (kein Aufploppen). Liegt der Punkt hinter der Kamera oder
ausserhalb des Bildes, wird nichts gezeichnet. `blase.zeichne_px(o, (x, y), ...)` nimmt Bildpunkte statt 3D.
`blase.wechsel(o, cam, ta, [(t0, t1, punkt3d, symbol, seite), ...])` = mehrere Blasen im Takt.

Rueckmeldung 4 (Kaiphas): Blasen an Weltpunkten ruckeln nicht mehr – die Kachel wird auf Bruchteile eines Bildpunkts genau eingesetzt
(`einsetzen`), der Rand klemmt weich (die Blase gleitet an den Bildrand und blendet aus, wenn der Punkt das Bild verlaesst).
form="gedanke" = Gedankenblase (Wolke, drei Blaeschen statt Zipfel). gross < 1 ist sauber lesbar (ab etwa 0.45).
`einsetzen(o, kachel, x, y)` und `fein(o, x0, y0, x1, y1, fn)` sind auch fuer andere bewegte Tafeln da (KG.lupe, KG.schild).
"""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei
from drei import QS, W, H, pulse

GRUND = (238, 232, 218)          # helles, warmes Papier (passt zu Bernstein, nicht reinweiss)
RAND = (255, 184, 70)            # Bernstein (drei.AMBER)
TINTE = (22, 30, 48)             # dunkles Nachtblau fuer die Zeichnung
ROT = (214, 62, 50)
GRUEN = (38, 132, 84)
BERN = (214, 138, 30)            # Bernstein, auf hellem Grund dunkler
SYMBOLE = ("zelt", "haken", "frage", "ruf", "telefon", "ballon", "nein", "auge", "segel")
SS = 4                           # Ueberabtastung der Kachel

_cache = {}
EXTRA = {}                       # eigene Symbole einer Szene: EXTRA["krone"] = fn(d, P, linie, s)  (P(x, y) -> Bildpunkt, Feld -1..1; d = ImageDraw)


def _sym(d, name, cx, cy, s):
    """Symbol in ein Feld mit Mittelpunkt (cx, cy) und halber Hoehe s zeichnen."""
    lw = max(2, int(round(s * 0.17)))
    P = lambda x, y: (cx + x * s, cy + y * s)
    def linie(pts, col=TINTE, w=lw):
        pts = [P(*p) for p in pts]; d.line(pts, fill=col, width=w, joint="curve")
        r = w / 2
        for x, y in (pts[0], pts[-1]): d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    if name in EXTRA: EXTRA[name](d, P, linie, s); return
    if name == "zelt":
        d.polygon([P(-1.15, 0.78), P(0, -0.82), P(1.15, 0.78)], fill=BERN)
        d.polygon([P(-0.30, 0.78), P(0, -0.05), P(0.30, 0.78)], fill=TINTE)                      # Eingang
        linie([(-1.15, 0.78), (0, -0.82), (1.15, 0.78)]); linie([(-1.35, 0.78), (1.35, 0.78)])
        linie([(-0.14, -1.0), (0, -0.82), (0.14, -1.0)], w=max(2, lw * 2 // 3))                  # gekreuzte Stangen
    elif name == "haken":
        linie([(-0.85, 0.05), (-0.25, 0.68), (0.95, -0.72)], GRUEN, int(lw * 1.6))
    elif name == "nein":
        linie([(-0.72, -0.72), (0.72, 0.72)], ROT, int(lw * 1.6)); linie([(-0.72, 0.72), (0.72, -0.72)], ROT, int(lw * 1.6))
    elif name == "frage":
        w = int(lw * 1.5); r = 0.50
        d.arc((cx - r * s, cy - 0.95 * s, cx + r * s, cy - 0.95 * s + 2 * r * s), 180, 90, fill=TINTE, width=w)
        linie([(0, 0.03), (0, 0.33)], w=w)
        e = P(-r, -0.45); d.ellipse((e[0], e[1] - w / 2, e[0] + w, e[1] + w / 2), fill=TINTE)
        q = P(0, 0.80); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=TINTE)
    elif name == "ruf":
        w = int(lw * 1.7)
        d.polygon([P(-0.17, -0.95), P(0.17, -0.95), P(0.09, 0.30), P(-0.09, 0.30)], fill=BERN)
        q = P(0, 0.76); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=BERN)
    elif name == "telefon":
        # Hoerer: Bogen mit zwei Muscheln, schraeg
        im = Image.new("RGBA", (int(s * 3.2), int(s * 3.2)), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); m = im.size[0] / 2
        w = int(lw * 2.0)
        dd.arc((m - 0.95 * s, m - 0.55 * s, m + 0.95 * s, m + 1.35 * s), 200, 340, fill=TINTE, width=w)
        for sx in (-1, 1):
            dd.rounded_rectangle((m + sx * 0.80 * s - 0.36 * s, m - 0.04 * s, m + sx * 0.80 * s + 0.36 * s, m + 0.62 * s), int(0.16 * s), fill=TINTE)
        im = im.rotate(-28, resample=Image.BICUBIC)
        d._image.alpha_composite(im, (int(cx - m), int(cy - m - 0.12 * s)))
    elif name == "ballon":
        d.ellipse((cx - 0.72 * s, cy - 1.0 * s, cx + 0.72 * s, cy + 0.30 * s), fill=BERN, outline=TINTE, width=lw)
        d.polygon([P(-0.50, 0.12), P(0.50, 0.12), P(0.17, 0.62), P(-0.17, 0.62)], fill=BERN)
        linie([(-0.52, 0.10), (-0.17, 0.62)], w=max(2, lw * 2 // 3)); linie([(0.52, 0.10), (0.17, 0.62)], w=max(2, lw * 2 // 3))
        d.arc((cx - 0.30 * s, cy - 1.0 * s, cx + 0.30 * s, cy + 0.30 * s), 0, 360, fill=TINTE, width=max(1, lw // 2))   # Bahnen
        d.rectangle((cx - 0.20 * s, cy + 0.66 * s, cx + 0.20 * s, cy + 0.98 * s), fill=TINTE)                          # Plattform
    elif name == "auge":
        pts_o = [P(math.cos(math.pi * u) * -1.2, -math.sin(math.pi * u) * 0.62) for u in [i / 16 for i in range(17)]]
        pts_u = [P(math.cos(math.pi * u) * 1.2, math.sin(math.pi * u) * 0.62) for u in [i / 16 for i in range(17)]]
        d.polygon(pts_o + pts_u, fill=(250, 248, 242)); d.line(pts_o + pts_u + [pts_o[0]], fill=TINTE, width=lw, joint="curve")
        d.ellipse((cx - 0.42 * s, cy - 0.42 * s, cx + 0.42 * s, cy + 0.42 * s), fill=TINTE)
        d.ellipse((cx - 0.02 * s, cy - 0.28 * s, cx + 0.20 * s, cy - 0.06 * s), fill=(250, 248, 242))
    elif name == "segel":
        d.polygon([P(-0.06, -1.0), P(-0.06, 0.38), P(-0.95, 0.38)], fill=BERN)                    # Grosssegel
        d.polygon([P(0.10, -0.70), P(0.10, 0.38), P(0.78, 0.38)], fill=(250, 248, 242), outline=TINTE)   # Fock
        linie([(0.02, -1.05), (0.02, 0.50)], w=max(2, lw * 2 // 3))
        d.polygon([P(-1.15, 0.52), P(1.15, 0.52), P(0.78, 0.95), P(-0.82, 0.95)], fill=TINTE)     # Rumpf
    else:
        raise ValueError(f"blase: unbekanntes Symbol {name!r} (bekannt: {', '.join(SYMBOLE)})")


def einsetzen(o, kachel, x, y, alpha=1.0):
    """RGBA-Kachel (in Overlay-Aufloesung) so einsetzen, dass ihre linke obere Ecke am Bildpunkt (x, y) liegt – logische Pixel, Bruchteile
    erlaubt: die Kachel wird um den Bruchteil verschoben neu abgetastet (bilinear, mit vormultipliziertem Alpha). Nichts springt um ganze
    Pixel, wenn (x, y) einem Weltpunkt folgt. Teile ausserhalb des Bildes werden abgeschnitten."""
    if alpha <= 0.004: return
    X, Y = x * QS, y * QS; ix, iy = int(math.floor(X)), int(math.floor(Y)); fx, fy = X - ix, Y - iy
    A = np.asarray(kachel.convert("RGBA"), np.float32) / 255.0; A[..., :3] *= A[..., 3:4]; h, w = A.shape[:2]
    B = np.zeros((h + 1, w + 1, 4), np.float32)
    for dy, dx, g in ((0, 0, (1 - fx) * (1 - fy)), (0, 1, fx * (1 - fy)), (1, 0, (1 - fx) * fy), (1, 1, fx * fy)):
        if g > 1e-4: B[dy:dy + h, dx:dx + w] += A * g
    if alpha < 0.999: B *= alpha
    x0, y0 = max(0, -ix), max(0, -iy); x1, y1 = min(w + 1, o.im.size[0] - ix), min(h + 1, o.im.size[1] - iy)
    if x1 <= x0 or y1 <= y0: return
    B = B[y0:y1, x0:x1]; box = (ix + x0, iy + y0, ix + x1, iy + y1)
    D = np.asarray(o.im.crop(box), np.float32) / 255.0; D[..., :3] *= D[..., 3:4]; D = B + D * (1.0 - B[..., 3:4])
    D[..., :3] /= np.maximum(D[..., 3:4], 1e-6); o.im.paste(Image.fromarray(np.clip(D * 255.0 + 0.5, 0, 255).astype(np.uint8), "RGBA"), box[:2]); o.used = True


def fein(o, x0, y0, x1, y1, fn, alpha=1.0, ss=4):
    """Geglaettet und auf Bruchteile genau zeichnen: fn(d, P) malt mit ImageDraw d in eine ss-fach ueberabgetastete Kachel ueber dem
    Rechteck (x0, y0)-(x1, y1) (logische Pixel); P(x, y) rechnet logische Bildpunkte in Kachelpunkte um, P.k = Massstab (fuer Breiten).
    Fuer Linien, Ringe und Punkte, die einem Weltpunkt folgen (PIL allein zeichnet ungeglaettet auf ganzen Pixeln)."""
    if alpha <= 0.004: return
    k = QS * ss; X0, Y0 = int(math.floor(x0 * QS)), int(math.floor(y0 * QS)); w = int(math.ceil(x1 * QS)) - X0 + 1; h = int(math.ceil(y1 * QS)) - Y0 + 1
    if w <= 0 or h <= 0 or w > 4 * W * QS or h > 4 * H * QS: return
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0)); P = lambda x, y: (x * k - X0 * ss, y * k - Y0 * ss); P.k = k
    fn(ImageDraw.Draw(im), P); einsetzen(o, im.resize((w, h), Image.BOX), X0 / QS, Y0 / QS, alpha)


def weich_klemmen(v, lo, hi, k=60.0):
    """v in [lo, hi] halten, aber ohne Knick: ab k vor der Grenze wird der Weg immer kuerzer (stetig, mit stetiger Geschwindigkeit)."""
    if v < lo + k: v = lo + k * math.exp((v - lo) / k - 1.0)
    if v > hi - k: v = hi - k * math.exp((hi - v) / k - 1.0)
    return v


def _kachel(symbol, seite, gross, form="sprech"):
    """Fertige Blase als RGBA-Kachel in Ausgabeaufloesung; dazu der Ankerpunkt (Zipfelspitze) in der Kachel."""
    key = (symbol, seite, round(gross, 2), QS, form)
    if key in _cache: return _cache[key]
    k = gross * QS * SS; form_ = form
    bw, bh, zh, pad = 92 * k, 66 * k, 17 * k, 10 * k           # Blase, Zipfelhoehe, Rand fuer den Schatten
    Wk, Hk = int(bw + 2 * pad), int(bh + zh + 2 * pad)
    im = Image.new("RGBA", (Wk, Hk), (0, 0, 0, 0))
    x0, y0, x1, y1 = pad, pad, pad + bw, pad + bh; r = 20 * k
    zx = x0 + bw * (0.74 if seite == "l" else 0.26)            # Zipfel sitzt auf der Seite der Figur
    tip = (zx + (9 * k if seite == "l" else -9 * k), y1 + zh)
    zipfel = [(zx - 9 * k, y1 - 2 * k), (zx + 9 * k, y1 - 2 * k), tip]
    def wolke(d, dx, dy, fill, grow=0.0):                        # Gedankenblase: Wolke aus Kreisen, drei Blaeschen zum Kopf hin
        d.rounded_rectangle((x0 + dx + 8 * k, y0 + dy + 8 * k, x1 + dx - 8 * k, y1 + dy - 8 * k), 14 * k, fill=fill)
        B = [(0.14, 0.26, 15), (0.36, 0.14, 17), (0.60, 0.13, 16), (0.84, 0.25, 15), (0.90, 0.55, 15), (0.82, 0.80, 14), (0.60, 0.88, 15), (0.37, 0.87, 16), (0.15, 0.78, 14), (0.09, 0.52, 14)]
        for u, v, rr in B:
            cx_, cy_, rr = x0 + bw * u + dx, y0 + bh * v + dy, rr * k + grow; d.ellipse((cx_ - rr * 1.25, cy_ - rr, cx_ + rr * 1.25, cy_ + rr), fill=fill)
        for u, rr in ((0.30, 6.2), (0.62, 4.4), (0.90, 3.0)):
            cx_ = zx + (tip[0] - zx) * u + dx; cy_ = y1 + 1 * k + (tip[1] - y1 - 4 * k) * u + dy; rr = rr * k + grow * 0.8; d.ellipse((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), fill=fill)
    def form(d, dx, dy, fill, grow=0.0):
        if form_ == "gedanke": wolke(d, dx, dy, fill, grow); return
        d.rounded_rectangle((x0 + dx - grow, y0 + dy - grow, x1 + dx + grow, y1 + dy + grow), r + grow, fill=fill)
        if grow:
            g = grow * 1.9; z = [(zx - 9 * k - g, y1 - 2 * k), (zx + 9 * k + g, y1 - 2 * k), (tip[0] + (g * 0.5 if seite == "l" else -g * 0.5), tip[1] + g * 1.5)]
        else: z = zipfel
        d.polygon([(x + dx, y + dy) for x, y in z], fill=fill)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); form(ImageDraw.Draw(sh), 0, 3 * k, (2, 4, 10, 120), 2 * k); im.alpha_composite(sh)   # Schatten
    d = ImageDraw.Draw(im)
    form(d, 0, 0, (*RAND, 255), 2.2 * k)                         # Bernsteinrand
    form(d, 0, 0, (*GRUND, 255))
    _sym(d, symbol, (x0 + x1) / 2, (y0 + y1) / 2, bh * (0.335 if form_ != "gedanke" else 0.30) * (1.0 + 0.16 * min(max(1.0 - gross, 0.0), 0.5)))
    out = im.resize((max(1, Wk // SS), max(1, Hk // SS)), Image.LANCZOS)
    _cache[key] = (out, (tip[0] / SS, tip[1] / SS))
    return _cache[key]


def zeichne_px(o, xy, symbol, a, seite="l", gross=1.0, form="sprech"):
    """Blase mit der Zipfelspitze am Bildpunkt xy (logische Pixel 1920x1080, Bruchteile erlaubt – kein Springen)."""
    if a <= 0.01: return
    a = min(1.0, float(a)); g = gross * (0.86 + 0.14 * a)       # waechst beim Einblenden leicht
    g = round(g * 100) / 100 if a < 0.995 else gross            # wenige Groessenstufen im Speicher
    im, (ax, ay) = _kachel(symbol, seite, g, form)
    einsetzen(o, im, xy[0] - ax / QS, xy[1] - ay / QS, a)


def zeichne(o, cam, punkt3d, symbol, a, seite="l", gross=1.0, form="sprech"):
    """Blase ueber einem Weltpunkt (Scheitel der Figur). Die Spitze endet 10 Bildpunkte ueber dem Punkt. Am Bildrand gleitet sie weich an
    die Kante; liegt der Punkt ausserhalb, blendet sie aus (nichts springt, nichts ploppt weg)."""
    if a <= 0.01: return
    q = cam.px(punkt3d)
    if q is None: return
    raus = max(-q[0], q[0] - W, 20 - q[1], q[1] - H - 20, 0.0); a = a * (1.0 - min(raus / 90.0, 1.0))
    if a <= 0.01: return
    x = weich_klemmen(q[0], 56 * gross, W - 56 * gross, 50.0); y = max(q[1] - 10, 0.0); y = y if y > 94 * gross + 50 else 94 * gross + 50 * math.exp((y - 94 * gross) / 50.0 - 1.0)
    zeichne_px(o, (x, y), symbol, a, seite, gross, form)


def wechsel(o, cam, ta, folge, fi=0.22, fo=0.30, gross=1.0, form="sprech"):
    """Wortwechsel im Takt: folge = [(t0, t1, punkt3d, symbol, seite), ...] (Zeiten wie ta)."""
    for t0, t1, p, sym, seite in folge:
        zeichne(o, cam, p, sym, pulse(ta, t0, t1, fi, fo), seite, gross, form)


if __name__ == "__main__":      # Pruefbild: python3 blase.py /pfad/bild.png
    import sys
    im = Image.new("RGBA", (W * QS, H * QS), (10, 15, 25, 255))
    class O: pass
    o = O(); o.im = im; o.used = False
    for i, s in enumerate(SYMBOLE):
        zeichne_px(o, (150 + i * 200, 300), s, 1.0, "l" if i % 2 == 0 else "r", 1.0)
        zeichne_px(o, (150 + i * 200, 520), s, 1.0, "r" if i % 2 == 0 else "l", 0.75)
        zeichne_px(o, (150 + i * 200, 760), s, 0.5, "l", 1.3)
    im.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "/tmp/blase.png")
