#!/usr/bin/env python3
"""Sarajevo 1914 - Cold Open. Look A2 auf den echten OpenStreetMap-Daten.

Aufruf (aus dem Projektordner sarajevo-1914):
  python3 ausgabe/code/cold_open.py stills data/sarajevo-osm.txt ausgabe 5.5 30 51   -> PNG-Standbilder
  python3 ausgabe/code/cold_open.py check  data/sarajevo-osm.txt                       -> Pruefung Texte/Punkte/Rand
  python3 ausgabe/code/cold_open.py video  data/sarajevo-osm.txt ausgabe/cold-open.mp4
Alle Zeitpunkte stehen im Abschnitt "Zeitplan" (fuer den Schnitt auf die Sprachaufnahme).
Benoetigt: Pillow, numpy, ffmpeg, Schrift Inter (Pfad in INTER).
"""
import math, os, subprocess, sys, time
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1920, 1080, 30
INTER = "/usr/share/fonts/opentype/inter/"

# ---- Look A2
BG, BUILD, BUILD_LINE, COURT = (10, 15, 25), (30, 40, 58), (52, 66, 90), (13, 19, 31)
WORSHIP, WORSHIP_LINE = (44, 57, 80), (72, 90, 120)
RIVER, RIVER_EDGE, BRIDGE, GREEN = (20, 44, 70), (40, 72, 106), (78, 90, 110), (14, 28, 32)
STREET = (19, 27, 41)
WARM, AMBER, INK, CAR = (255, 222, 168), (255, 184, 70), (14, 18, 28), (236, 240, 248)

# ---- Welt: Dateneinheiten (1e-5 Grad) -> Meter -> Weltpixel
MX = 111320 * math.cos(math.radians(43.858)) * 1e-5   # m je x-Einheit
MY = 110950 * 1e-5                                     # m je y-Einheit
UX0, UX1, UY0, UY1 = -60, 3560, -60, 1215              # gerasterter Ausschnitt
PPM = 2.4 / MX                                         # Weltpixel je Meter (2,4 px je x-Einheit)
WW, WH = int((UX1 - UX0) * MX * PPM), int((UY1 - UY0) * MY * PPM)
SS = 2


def wx(ux):
    return (ux - UX0) * MX * PPM


def wy(uy):
    return (UY1 - uy) * MY * PPM


def load(path):
    feats = []
    for ln in open(path, encoding="utf-8").read().split("\n"):
        if not ln.strip():
            continue
        k, extra, c = ln.split(";", 2)
        nums = list(map(int, c.split(",")))
        pts, x, y = [], 0, 0
        for i in range(0, len(nums), 2):
            x += nums[i]
            y += nums[i + 1]
            pts.append((x, y))
        feats.append((k, extra, pts))
    return feats


def build_world(feats):
    """Statische Karte (dunkel) und Maske fuer das Leuchten der Uferstrasse."""
    im = Image.new("RGB", (WW * SS, WH * SS), BG)
    d = ImageDraw.Draw(im)
    P = lambda pts: [(wx(x) * SS, wy(y) * SS) for x, y in pts]
    wpx = lambda m: max(1, int(round(m * PPM * SS)))

    for k, e, pts in feats:
        if k == "g" and len(pts) > 2:
            d.polygon(P(pts), fill=GREEN)
    for k, e, pts in feats:
        if k == "gi" and len(pts) > 2:
            d.polygon(P(pts), fill=BG)
    widths = {"primary": 11, "secondary": 10, "tertiary": 8, "residential": 6, "living_street": 5,
              "pedestrian": 5, "unclassified": 6, "secondary_link": 6, "tertiary_link": 6}
    for k, e, pts in feats:
        if k == "h":
            d.line(P(pts), fill=STREET, width=wpx(widths.get(e.split("|")[0], 5)), joint="curve")
    for k, e, pts in feats:
        if k == "w" and e.startswith("river"):
            d.line(P(pts), fill=RIVER_EDGE, width=wpx(31), joint="curve")
            d.line(P(pts), fill=RIVER, width=wpx(28), joint="curve")
        elif k == "w" and e.startswith("stream"):
            d.line(P(pts), fill=RIVER, width=wpx(3), joint="curve")
    for k, e, pts in feats:
        if k == "W" and len(pts) > 2:
            d.polygon(P(pts), fill=RIVER)
    for k, e, pts in feats:
        parts = e.split("|")
        if k == "h" and len(parts) > 1 and parts[1] == "B":
            d.line(P(pts), fill=BRIDGE, width=wpx(widths.get(parts[0], 5) + 1))
    for k, e, pts in feats:
        if k == "b" and len(pts) > 2:
            d.polygon(P(pts), fill=WORSHIP if e else BUILD)
            d.line(P(pts), fill=WORSHIP_LINE if e else BUILD_LINE, width=SS, joint="curve")
    for k, e, pts in feats:
        if k == "bi" and len(pts) > 2:
            d.polygon(P(pts), fill=COURT)
            d.line(P(pts), fill=BUILD_LINE, width=SS, joint="curve")
    base = im.resize((WW, WH), Image.LANCZOS)
    del im, d

    quay = [pts for k, e, pts in feats if k == "h" and e.endswith("Obala Kulina bana")]
    core = Image.new("L", (WW * SS, WH * SS), 0)
    dc = ImageDraw.Draw(core)
    for pts in quay:
        dc.line(P(pts), fill=255, width=wpx(5), joint="curve")
        for p in P(pts):
            r = wpx(5) / 2
            dc.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=255)
    core = core.resize((WW, WH), Image.LANCZOS)
    halo = Image.new("L", (WW, WH), 0)
    dh = ImageDraw.Draw(halo)
    for pts in quay:
        dh.line([(wx(x), wy(y)) for x, y in pts], fill=255, width=int(22 * PPM), joint="curve")
    halo = halo.filter(ImageFilter.GaussianBlur(13 * PPM / 1.36))
    mask = np.maximum(np.asarray(core, dtype=np.float32), np.asarray(halo, dtype=np.float32) * 0.6)
    mask = Image.fromarray(mask.astype(np.uint8), "L")
    lit = base.copy()
    lit.paste(Image.new("RGB", (WW, WH), WARM), (0, 0), mask)

    # Mittellinie der Uferstrasse: y als Funktion von x (die Strasse laeuft monoton nach Osten)
    # Bei zwei Fahrspuren: Mitte zwischen der noerdlichsten und der suedlichsten Spur an jedem x.
    segs = [(a, b) for pts in quay for a, b in zip(pts, pts[1:]) if a[0] != b[0]]
    x_lo = min(min(a[0], b[0]) for a, b in segs)
    x_hi = max(max(a[0], b[0]) for a, b in segs)
    qx = np.arange(x_lo, x_hi + 0.5, 1.0)
    qy = np.full(len(qx), np.nan)
    for j, x in enumerate(qx):
        ys = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in segs
              if min(a[0], b[0]) <= x <= max(a[0], b[0])]
        if ys:
            qy[j] = (min(ys) + max(ys)) / 2
    ok = ~np.isnan(qy)
    qy = np.interp(qx, qx[ok], qy[ok])
    qs = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(qx) * MX, np.diff(qy) * MY))])  # Meter entlang der Strasse
    return base, lit, mask, (qx, qy, qs)


# ---------------------------------------------------------------- Zeitplan
# ALLE Zeitpunkte des Films stehen in diesem Abschnitt (Sekunden).
# Fuer den Schnitt auf die Sprachaufnahme: CAPTION_TIMES mit (Start, Ende) je Untertitel fuellen;
# alle Bildereignisse haengen an den Untertitel-Starts C[n] und ziehen automatisch mit.
WPS = 2.6          # Platzhalter-Tempo: Woerter je Sekunde (156 pro Minute)
LEAD, PAUSE, TAIL = 0.7, 0.4, 0.9      # Vorlauf, Pause zwischen Absaetzen, Nachlauf
CAPTION_TIMES = None                   # z. B. [(0.7, 6.1), (6.5, 10.3), ...] aus der Aufnahme
# (Text, Absatzende?)
SCRIPT = [
    ("This is one street in Sarajevo. The date is June 28th, 1914. A Sunday.", True),
    ("Six men are standing in the crowd along this street.", False),
    ("Each of them has a bomb or a pistol.", False),
    ("Each has a capsule of cyanide in his pocket.", True),
    ("And one car is about to drive past all six.", True),
    ("What happens on this street in the next hour will bring down four empires\nand cost more than sixteen million lives.", True),
    ("But almost nothing about it goes to plan.", False),
    ("Not for the six men.", False),
    ("Not for the man in the car.", False),
    ("And the ending most of us were taught\nleaves out its most important detail.", True),
    ("You can only see it from above.", True),
    ("So let's watch. One street, one hour, minute by minute.", True),
]
CAPTIONS = []
_t = LEAD
for _i, (_text, _end) in enumerate(SCRIPT):
    if CAPTION_TIMES:
        CAPTIONS.append((CAPTION_TIMES[_i][0], CAPTION_TIMES[_i][1], _text))
        _t = CAPTION_TIMES[_i][1] + PAUSE
        continue
    _dur = len(_text.split()) / WPS
    CAPTIONS.append((_t, _t + _dur, _text))
    _t += _dur + (PAUSE if _end else 0.0)
DUR = math.ceil((_t - PAUSE + TAIL) * FPS) / FPS
C = [c[0] for c in CAPTIONS]          # Startzeiten der Untertitel
CAP_FADE = 0.25                       # Ein-/Ausblenden der Untertitel
FADE_IN = 0.9                         # Aufblende aus Schwarz
T_LIGHT0, T_LIGHT1 = 0.9, 4.6         # Uferstrasse leuchtet von West nach Ost auf
T_HUD0, T_HUD1 = 1.0, 2.2             # Uhr, Datum und Kartenhinweis blenden ein
T_MEN, MEN_DT = C[1] + 0.2, 0.75      # "Six men ...": erster Punkt, Abstand zwischen den Punkten
MEN_POP, MEN_RING = 0.45, 1.2         # Dauer Aufploppen, Dauer Ankunftsring
T_CAR = C[4] - 0.4                    # "And one car ...": Kolonne faehrt ins Bild
CAR_TAU, CAR_IN_M, CAR_CREEP = 3.2, 128.0, 0.9   # Abbremsen (s), Einfahrtsweg (m), danach Schritttempo (m/s)
T_PULSE_MEN, PULSE_MEN_LEN = C[7], 2.0           # "Not for the six men."
T_PULSE_CAR, PULSE_CAR_LEN = C[8], 2.7           # "Not for the man in the car."
T_PULL, PULL_DUR = C[10] - 0.5, 6.5   # "You can only see it from above.": Kamera faehrt hinaus

# Standorte (x, Versatz zur Mittellinie in y-Einheiten; + = Nordseite, - = Flussseite).
# Quelle: amtlicher Lageplan von 1914 (Drz. arhiv NR BiH IV-15-2, aus Bogicevic 1954), eingepasst mit abgleich_1914.py.
# Nr. 2 bis 5 sind im Plan eingezeichnet. Nr. 1 und 6 stehen nur in der Anmerkung des Plans:
# Mehmedbasic "links von der Kanzlei Dimovic", Grabez "zwischen Rathaus und Kaiserbruecke" (hier Mitte, +-70 m, Seite unbekannt).
# Der Versatz ist Zeichenkonvention (Punkt neben der Leuchtlinie), keine gemessene Entfernung.
MEN = [(2088, 8), (2105, 8), (2123, -7), (2145, 8), (2374, -7), (2700, 8)]
# Vergleich "--standorte=alt": Werte der ersten Uebergabe (aus schriftlichen Berichten geschaetzt).
MEN_ALT = [(2138, 8), (2160, 8), (2168, -7), (2222, 8), (2396, -7), (2552, 8)]
if "--standorte=alt" in sys.argv:
    sys.argv.remove("--standorte=alt")
    MEN = MEN_ALT
CAR_GAP_M = 10.4                      # Meter zwischen den Wagen
ARCHDUKE = 2                          # dritter Wagen (Index ab 0, vom Kopf der Kolonne gezaehlt)

# Kamera: Mitte x, Mitte y, Bildbreite in x-Einheiten (1 Einheit = 0,803 m)
CAM_A = (2318.0, 464.0, 1195.0)       # Anfang: 960 m Bildbreite
CAM_B = (2300.0, 457.0, 1096.0)       # nahe Einstellung: 880 m Bildbreite (PLAN.md G: rund 900 m)
CAM_C = (1850.0, 545.0, 2400.0)       # Totale: ganze Uferstrasse
REF_W = 880.0
MARGIN = 40                           # Mindestabstand von Texten zum Bildrand (Pruefung)


def smooth(a, b, t):
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    x = (t - a) / (b - a)
    return x * x * (3 - 2 * x)


def smoother(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (x * 6 - 15) + 10)


def ease_out_back(x):
    x = max(0.0, min(1.0, x))
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2


def camera(t):
    k = smooth(0.0, T_PULL, t)
    cx = CAM_A[0] + (CAM_B[0] - CAM_A[0]) * k
    cy = CAM_A[1] + (CAM_B[1] - CAM_A[1]) * k
    lw = math.log(CAM_A[2]) + (math.log(CAM_B[2]) - math.log(CAM_A[2])) * k
    if t > T_PULL:
        u = (t - T_PULL) / PULL_DUR
        p = smoother(u)
        cx += (CAM_C[0] - CAM_B[0]) * p
        cy += (CAM_C[1] - CAM_B[1]) * p
        lw += (math.log(CAM_C[2]) - math.log(CAM_B[2])) * p
        lw += 0.022 * (u * u if u < 1 else 2 * u - 1)     # treibt am Ende langsam weiter hinaus
    return cx, cy, math.exp(lw)


def car_head_m(t):
    """Weg des ersten Wagens in Metern ab dem linken Bildrand zum Zeitpunkt T_CAR."""
    a = max(t - T_CAR, 0.0)
    return -12.0 + CAR_IN_M * (1 - math.exp(-a / CAR_TAU)) + CAR_CREEP * a


# ------------------------------------------------------------------ Zeichnen
_fonts = {}


def font(name, size):
    key = (name, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(INTER + name, size)
    return _fonts[key]


K = 4  # Ueberabtastung der beweglichen Elemente (Subpixel-genau, kein Ruckeln)


def patch(frame, cx, cy, half, fn):
    """Zeichnet fn(d, x, y, K) K-fach vergroessert um (cx, cy) und setzt es subpixelgenau ins Bild."""
    half = int(math.ceil(half)) + 2
    ix, iy = int(math.floor(cx)) - half, int(math.floor(cy)) - half
    n = 2 * half + 1
    big = Image.new("RGBA", (n * K, n * K), (0, 0, 0, 0))
    fn(ImageDraw.Draw(big), (cx - ix) * K, (cy - iy) * K, K)
    small = big.reduce(K)
    x0, y0 = max(ix, 0), max(iy, 0)
    x1, y1 = min(ix + n, W), min(iy + n, H)
    if x1 <= x0 or y1 <= y0:
        return
    frame.alpha_composite(small.crop((x0 - ix, y0 - iy, x1 - ix, y1 - iy)), (x0, y0))


def disc(frame, x, y, r, fill, alpha=255):
    patch(frame, x, y, r, lambda d, a, b, k: d.ellipse([a - r * k, b - r * k, a + r * k, b + r * k], fill=fill + (int(alpha),)))


def ring(frame, x, y, r, width, color, alpha):
    if alpha < 2 or r < 1:
        return
    wd = max(1, int(round(width * K)))
    patch(frame, x, y, r + width, lambda d, a, b, k: d.ellipse([a - r * k, b - r * k, a + r * k, b + r * k],
                                                                outline=color + (int(alpha),), width=wd))


def glow_dot(frame, x, y, r, color, alpha):
    """Weicher Schein; r in Zehntelpixeln gerastert, Position subpixelgenau ueber Verschiebung im Raster."""
    r = max(3.0, r)
    n = int(math.ceil(r)) + 1
    ix, iy = int(math.floor(x)), int(math.floor(y))
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1].astype(np.float32)
    dd = np.sqrt((xx - (x - ix)) ** 2 + (yy - (y - iy)) ** 2) / r
    a = np.clip(1 - dd, 0, 1) ** 2.2 * alpha
    arr = np.zeros((2 * n + 1, 2 * n + 1, 4), dtype=np.uint8)
    arr[..., :3] = color
    arr[..., 3] = a.astype(np.uint8)
    spr = Image.fromarray(arr, "RGBA")
    x0, y0 = ix - n, iy - n
    bx0, by0, bx1, by1 = max(x0, 0), max(y0, 0), min(x0 + 2 * n + 1, W), min(y0 + 2 * n + 1, H)
    if bx1 > bx0 and by1 > by0:
        frame.alpha_composite(spr.crop((bx0 - x0, by0 - y0, bx1 - x0, by1 - y0)), (bx0, by0))


def spaced(d, xy, text, fnt, fill, spacing=0.0, anchor="l"):
    ws = [d.textlength(c, font=fnt) for c in text]
    total = sum(ws) + spacing * (len(text) - 1)
    x, y = xy
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    x_start = x
    for c, w in zip(text, ws):
        d.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing
    bb = d.textbbox((0, y), text, font=fnt)
    return (x_start, bb[1], x_start + total, bb[3])


_vig = None


def vignette():
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W]
        dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((dd - 0.62) / 0.8, 0, 1) ** 1.6 * 180
        band = np.clip((yy - (H - 240)) / 240, 0, 1) ** 1.3 * 150      # dunkler Streifen fuer Untertitel
        arr = np.zeros((H, W, 4), dtype=np.uint8)
        arr[..., :3] = (4, 7, 13)
        arr[..., 3] = np.clip(a + band, 0, 235).astype(np.uint8)
        _vig = Image.fromarray(arr, "RGBA")
    return _vig


G = {}  # Welt, wird vor dem Fork gefuellt


def render_frame(t):
    base, lit, mask, (qx, qy, qs) = G["world"]
    col = G.get("collect")
    cx, cy, cw = camera(t)
    s = W / (cw * MX)                      # Bildpixel je Meter
    ch_m = H / s
    bx0 = wx(cx) - (W / 2) / s * PPM
    by0 = wy(cy) - (H / 2) / s * PPM
    box = (bx0, by0, bx0 + W / s * PPM, by0 + H / s * PPM)

    # Uferstrasse leuchtet von West nach Ost auf
    T0, T1 = T_LIGHT0, T_LIGHT1
    if t >= T1:
        frame = lit.resize((W, H), Image.LANCZOS, box=box)
    else:
        frame = base.resize((W, H), Image.LANCZOS, box=box)
        if t > T0:
            m = np.asarray(mask.resize((W, H), Image.LANCZOS, box=box), dtype=np.float32)
            ca, cb = camera(T0), camera(T1)
            h0, h1 = ca[0] - ca[2] / 2 - 20, cb[0] + cb[2] / 2 + 130
            head = h0 + (h1 - h0) * smooth(T0, T1, t)                # x-Einheiten
            ux = cx + (np.arange(W) - W / 2) / s / MX
            ramp = np.clip((head - ux) / 110.0, 0, 1)
            ramp = ramp * ramp * (3 - 2 * ramp)
            m = Image.fromarray((m * ramp[None, :]).astype(np.uint8), "L")
            frame.paste(Image.new("RGB", (W, H), WARM), (0, 0), m)
    frame = frame.convert("RGBA")

    def scr(ux, uy):
        return W / 2 + (ux - cx) * MX * s, H / 2 - (uy - cy) * MY * s

    def quay(ux, off=0.0):
        return scr(ux, float(np.interp(ux, qx, qy)) + off)

    z = (REF_W / cw) ** 0.72               # Punktgroesse folgt dem Zoom nur gedaempft

    # ---- Wagenkolonne: sechs Punkte, der dritte groesser mit Ring
    cc = camera(T_CAR)
    s_edge = float(np.interp(cc[0] - cc[2] / 2, qx, qs))             # linker Bildrand bei T_CAR, als Bogenlaenge
    head = s_edge + car_head_m(t)
    pc = smooth(T_PULSE_CAR, T_PULSE_CAR + 0.3, t) * (1 - smooth(T_PULSE_CAR + PULSE_CAR_LEN - 0.5, T_PULSE_CAR + PULSE_CAR_LEN, t))
    for i in range(6):
        sm = head - i * CAR_GAP_M
        x, y = scr(float(np.interp(sm, qs, qx)), float(np.interp(sm, qs, qy)))
        if x < -40 or t < T_CAR:
            continue
        the_car = i == ARCHDUKE
        if col is not None:
            col["dots"].append(("Wagen %d" % (i + 1), x, y, (16.5 if the_car else 7.8) * z))
        r = (7.5 if the_car else 5.6) * z
        glow_dot(frame, x, y, 24 * z, CAR, 70)
        disc(frame, x, y, r + 2.2 * z, INK)
        disc(frame, x, y, r, CAR)
        if the_car:
            ring(frame, x, y, 14.5 * z, 2.0 * z, CAR, 245)
            if pc > 0:
                ph = ((t - T_PULSE_CAR) * 1.1) % 1.0
                ring(frame, x, y, (14.5 + 44 * ph) * z, 2.0, (255, 255, 255), 200 * (1 - ph) * pc)

    # ---- die sechs Maenner
    pm = smooth(T_PULSE_MEN, T_PULSE_MEN + 0.3, t) * (1 - smooth(T_PULSE_MEN + PULSE_MEN_LEN - 0.4, T_PULSE_MEN + PULSE_MEN_LEN, t))
    fs = 17 * z
    na = min(1.0, max(0.0, (fs - 8.5) / 2.5))           # Ziffern blenden aus, wenn sie zu klein wuerden
    for i, (ux, off) in enumerate(MEN):
        ta = T_MEN + i * MEN_DT
        if t < ta:
            continue
        x, y = quay(ux, off)
        age = t - ta
        k = ease_out_back(age / MEN_POP)
        r = 14.5 * z * k
        if col is not None:
            col["dots"].append(("Punkt %d" % (i + 1), x, y, 17 * z))
        glow_dot(frame, x, y, 44 * z, AMBER, 70 * min(1.0, age / 0.4))
        if age < MEN_RING:
            ring(frame, x, y, r + 62 * z * (age / MEN_RING), 2.2, AMBER, 200 * (1 - age / MEN_RING))
        if pm > 0:
            ph = ((t - T_PULSE_MEN) * 1.2 - i * 0.08) % 1.0
            ring(frame, x, y, r + 42 * z * ph, 2.2, AMBER, 190 * (1 - ph) * pm)

        def man(d, a, b, kk, r=r, i=i, k=k):
            ro = r + 2.5 * z
            d.ellipse([a - ro * kk, b - ro * kk, a + ro * kk, b + ro * kk], fill=INK + (255,))
            d.ellipse([a - r * kk, b - r * kk, a + r * kk, b + r * kk], fill=AMBER + (255,))
            if k > 0.6 and na > 0:
                d.text((a, b + 0.5 * kk), str(i + 1), font=font("Inter-Bold.otf", max(8, int(round(fs * kk)))),
                       fill=INK + (int(255 * na),), anchor="mm")
        patch(frame, x, y, r + 3 * z, man)

    frame.alpha_composite(vignette())
    d = ImageDraw.Draw(frame)

    # ---- feste Elemente
    def note(name, box):
        if col is not None:
            col["texts"].append((name, box))

    ha = smooth(T_HUD0, T_HUD1, t)
    if ha > 0:
        a = int(255 * ha)
        fc, fd, fo = font("InterDisplay-Bold.otf", 76), font("Inter-SemiBold.otf", 21), font("Inter-Medium.otf", 16)
        d.text((W - 84, 60), "10:00", font=fc, fill=(255, 240, 214, a), anchor="ra")
        note("Uhr", d.textbbox((W - 84, 60), "10:00", font=fc, anchor="ra"))
        note("Datum", spaced(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", fd, (198, 208, 226, int(0.92 * a)), 3, "r"))
        osm = "Map data © OpenStreetMap contributors"
        d.text((84, H - 50), osm, font=fo, fill=(150, 160, 180, int(0.75 * a)), anchor="ls")
        note("Kartenhinweis", d.textbbox((84, H - 50), osm, font=fo, anchor="ls"))

    # ---- Untertitel
    cap = font("Inter-Medium.otf", 38)
    for a0, a1, text in CAPTIONS:
        if a0 - 0.05 <= t <= a1 + 0.05:
            al = smooth(a0, a0 + CAP_FADE, t) * (1 - smooth(a1 - CAP_FADE, a1, t))
            lines = text.split("\n")
            y = H - 122 - (len(lines) - 1) * 26
            for ln in lines:
                d.text((W / 2 + 2, y + 2), ln, font=cap, fill=(0, 0, 0, int(210 * al)), anchor="mm")
                d.text((W / 2, y), ln, font=cap, fill=(246, 248, 252, int(255 * al)), anchor="mm")
                if al > 0.02:
                    note("Untertitel", d.textbbox((W / 2, y), ln, font=cap, anchor="mm"))
                y += 52

    out = frame.convert("RGB")
    f = smooth(0.0, FADE_IN, t)
    if f < 1:
        out = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), out, f)
    return out


def _bytes(i):
    return render_frame(i / FPS).tobytes()


def _check(i):
    """Prueft ein Bild: Texte im Bild (mit Rand), Texte ueberdecken keine Punkte und einander nicht."""
    t = i / FPS
    G["collect"] = {"texts": [], "dots": []}
    render_frame(t)
    col, bad = G["collect"], []
    for name, (x0, y0, x1, y1) in col["texts"]:
        if x0 < MARGIN or y0 < MARGIN / 2 or x1 > W - MARGIN or y1 > H - MARGIN / 2:
            bad.append(f"{t:6.2f} s  {name}: zu nah am Bildrand oder abgeschnitten")
        for dn, x, y, r in col["dots"]:
            nx, ny = min(max(x, x0), x1), min(max(y, y0), y1)
            if (nx - x) ** 2 + (ny - y) ** 2 < (r + 6) ** 2:
                bad.append(f"{t:6.2f} s  {name} ueberdeckt {dn}")
    tx = col["texts"]
    for a in range(len(tx)):
        for b in range(a + 1, len(tx)):
            (n1, (a0, b0, a1, b1)), (n2, (c0, d0, c1, d1)) = tx[a], tx[b]
            if n1 != n2 and a0 < c1 and c0 < a1 and b0 < d1 and d0 < b1:
                bad.append(f"{t:6.2f} s  {n1} ueberdeckt {n2}")
    return bad


def main():
    mode, data = sys.argv[1], sys.argv[2]
    t0 = time.time()
    G["world"] = build_world(load(data))
    print(f"Karte {WW}x{WH} in {time.time() - t0:.1f} s, Dauer {DUR:.2f} s", flush=True)
    for a0, a1, text in CAPTIONS:
        print(f"  {a0:5.2f}-{a1:5.2f}  {text.splitlines()[0][:60]}")
    if mode == "stills":
        outdir = sys.argv[3]
        for a in sys.argv[4:]:
            name, _, sec = a.rpartition("=")
            t = float(sec)
            fn = os.path.join(outdir, (name or f"still_{sec.replace('.', '_')}") + ".png")
            render_frame(t).save(fn)
            print("gespeichert", fn)
        return
    if mode == "check":
        n = int(round(DUR * FPS))
        with Pool(os.cpu_count()) as pool:
            res = [b for bad in pool.imap(_check, range(0, n, 3), chunksize=8) for b in bad]
        print(f"Pruefung: {len(range(0, n, 3))} Bilder, {len(res)} Verstoesse")
        for b in res[:30]:
            print("  " + b)
        sys.exit(1 if res else 0)
    out = sys.argv[3]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round(DUR * FPS))
    with Pool(os.cpu_count()) as pool:
        for i, b in enumerate(pool.imap(_bytes, range(n), chunksize=8)):
            p.stdin.write(b)
            if i % 150 == 0:
                print(f"Bild {i}/{n}  {time.time() - t0:.0f} s", flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("ffmpeg fehlgeschlagen")
    print(f"fertig {out}, {n} Bilder, {time.time() - t0:.0f} s gesamt")


if __name__ == "__main__":
    main()
