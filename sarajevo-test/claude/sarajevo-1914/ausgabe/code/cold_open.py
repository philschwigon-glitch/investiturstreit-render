#!/usr/bin/env python3
"""Sarajevo 1914 - Cold Open. Look A2 auf den echten OpenStreetMap-Daten.

Aufruf (aus dem Projektordner sarajevo-1914):
  python3 ausgabe/code/cold_open.py stills data/sarajevo-osm.txt ausgabe 5.5 30 51   -> PNG-Standbilder
  python3 ausgabe/code/cold_open.py video  data/sarajevo-osm.txt ausgabe/cold-open.mp4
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
    pts = sorted({p for seg in quay for p in seg})
    qx = np.array([p[0] for p in pts], dtype=float)
    qy = np.array([p[1] for p in pts], dtype=float)
    return base, lit, mask, (qx, qy)


# ---------------------------------------------------------------- Zeitplan
WPS = 2.6          # Woerter je Sekunde (156 pro Minute)
LEAD, PAUSE, TAIL = 0.7, 0.4, 0.9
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
for _text, _end in SCRIPT:
    _dur = len(_text.split()) / WPS
    CAPTIONS.append((_t, _t + _dur, _text))
    _t += _dur + (PAUSE if _end else 0.0)
DUR = math.ceil((_t - PAUSE + TAIL) * FPS) / FPS
C = [c[0] for c in CAPTIONS]          # Startzeiten
T_MEN, MEN_DT = C[1] + 0.2, 0.75      # "Six men ..."
T_CAR = C[4] - 0.4                    # "And one car ..."
T_PULSE_MEN, T_PULSE_CAR = C[7], C[8]
T_PULL, PULL_DUR = C[10] - 0.5, 6.5   # "You can only see it from above."

# Standorte nach CLAUDE.md / code/render_real.py: (x, Versatz zur Mittellinie in y-Einheiten; + = Nordseite)
MEN = [(2138, 8), (2160, 8), (2168, -7), (2222, 8), (2396, -7), (2552, 8)]
CAR_GAP = 13                          # Einheiten zwischen den Wagen (rund 10 m)

CAM_A = (2322.0, 462.0, 985.0)        # Anfang: Mitte x, Mitte y, Bildbreite in x-Einheiten
CAM_B = (2302.0, 452.0, 865.0)        # nahe Einstellung (wie Referenzbild)
CAM_C = (1850.0, 545.0, 2400.0)       # Totale: ganze Uferstrasse
REF_W = 880.0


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


def car_head(t):
    a = t - T_CAR
    return 1836 + 160 * (1 - math.exp(-max(a, 0) / 3.2)) + 1.1 * a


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
    for c, w in zip(text, ws):
        d.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing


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
    base, lit, mask, (qx, qy) = G["world"]
    cx, cy, cw = camera(t)
    s = W / (cw * MX)                      # Bildpixel je Meter
    ch_m = H / s
    bx0 = wx(cx) - (W / 2) / s * PPM
    by0 = wy(cy) - (H / 2) / s * PPM
    box = (bx0, by0, bx0 + W / s * PPM, by0 + H / s * PPM)

    # Uferstrasse leuchtet von West nach Ost auf
    T0, T1 = 0.9, 4.6
    if t >= T1:
        frame = lit.resize((W, H), Image.LANCZOS, box=box)
    else:
        frame = base.resize((W, H), Image.LANCZOS, box=box)
        if t > T0:
            m = np.asarray(mask.resize((W, H), Image.LANCZOS, box=box), dtype=np.float32)
            head = 1760 + (2990 - 1760) * smooth(T0, T1, t)          # x-Einheiten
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
    head = car_head(t)
    pc = smooth(T_PULSE_CAR, T_PULSE_CAR + 0.3, t) * (1 - smooth(T_PULSE_CAR + 2.2, T_PULSE_CAR + 2.7, t))
    for i in range(6):
        ux = head - i * CAR_GAP
        x, y = quay(ux)
        if x < -40 or t < T_CAR:
            continue
        the_car = i == 2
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
    pm = smooth(T_PULSE_MEN, T_PULSE_MEN + 0.3, t) * (1 - smooth(T_PULSE_MEN + 1.6, T_PULSE_MEN + 2.0, t))
    fs = 17 * z
    na = min(1.0, max(0.0, (fs - 8.5) / 2.5))           # Ziffern blenden aus, wenn sie zu klein wuerden
    for i, (ux, off) in enumerate(MEN):
        ta = T_MEN + i * MEN_DT
        if t < ta:
            continue
        x, y = quay(ux, off)
        age = t - ta
        k = ease_out_back(age / 0.45)
        r = 14.5 * z * k
        glow_dot(frame, x, y, 44 * z, AMBER, 70 * min(1.0, age / 0.4))
        if age < 1.2:
            ring(frame, x, y, r + 62 * z * (age / 1.2), 2.2, AMBER, 200 * (1 - age / 1.2))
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
    ha = smooth(1.0, 2.2, t)
    if ha > 0:
        a = int(255 * ha)
        d.text((W - 84, 60), "10:00", font=font("InterDisplay-Bold.otf", 76), fill=(255, 240, 214, a), anchor="ra")
        spaced(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", font("Inter-SemiBold.otf", 21), (198, 208, 226, int(0.92 * a)), 3, "r")
        d.text((84, H - 50), "Map data © OpenStreetMap contributors", font=font("Inter-Medium.otf", 16),
               fill=(150, 160, 180, int(0.75 * a)), anchor="ls")

    # ---- Untertitel
    cap = font("Inter-Medium.otf", 38)
    for a0, a1, text in CAPTIONS:
        if a0 - 0.05 <= t <= a1 + 0.05:
            al = smooth(a0, a0 + 0.25, t) * (1 - smooth(a1 - 0.25, a1, t))
            lines = text.split("\n")
            y = H - 122 - (len(lines) - 1) * 26
            for ln in lines:
                d.text((W / 2 + 2, y + 2), ln, font=cap, fill=(0, 0, 0, int(210 * al)), anchor="mm")
                d.text((W / 2, y), ln, font=cap, fill=(246, 248, 252, int(255 * al)), anchor="mm")
                y += 52

    out = frame.convert("RGB")
    f = smooth(0.0, 0.9, t)
    if f < 1:
        out = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), out, f)
    return out


def _bytes(i):
    return render_frame(i / FPS).tobytes()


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
