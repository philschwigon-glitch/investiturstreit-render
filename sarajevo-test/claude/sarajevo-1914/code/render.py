#!/usr/bin/env python3
"""Sarajevo 1914, first minute. Draft animatic: schematic map, burnt-in captions, no sound.

Usage:
  render.py frames 12 21 38 50 58     -> PNG stills at those seconds
  render.py video out.mp4             -> full 60 s render
"""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, DUR = 1920, 1080, 30, 60.0
WW, WH = 2880, 1620          # world size in px
SS = 2                        # supersampling for the static map
FD = "/usr/share/fonts/opentype/inter/"

BG = (11, 16, 26)
BLOCK = (20, 27, 41)
BLOCK2 = (24, 32, 47)
BANK = (17, 24, 37)
RIVER = (22, 46, 72)
RIVER_EDGE = (36, 66, 98)
BRIDGE = (70, 80, 98)
QUAY_DIM = (52, 60, 76)
WARM = (255, 222, 168)
AMBER = (255, 184, 70)
CAR = (236, 240, 248)
INK = (14, 18, 28)


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def smooth(a, b, t):
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    x = (t - a) / (b - a)
    return x * x * (3 - 2 * x)


def ease_out_back(x):
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def qy(x):
    """y of the quay centre line at world x."""
    return 800 + 46 * math.sin(x / WW * math.pi * 1.6 + 0.5) + 0.012 * (x - 1440)


def quay_pt(s, off=0.0):
    x = s * WW
    return x, qy(x) + off


# ---------------------------------------------------------------- static map
BRIDGES = [0.14, 0.36, 0.58, 0.74, 0.915]   # schematic; 0.58 = Latin Bridge


def build_world():
    rnd = random.Random(1914)
    im = Image.new("RGB", (WW * SS, WH * SS), BG)
    d = ImageDraw.Draw(im)

    def P(pts):
        return [(x * SS, y * SS) for x, y in pts]

    # city blocks, in rows that follow the curve of the river
    def rows(direction, start_off):
        off = start_off
        while True:
            hgt = rnd.uniform(58, 118)
            x = -60 + rnd.uniform(-40, 0)
            while x < WW + 60:
                old_town = direction < 0 and x > 2050
                wdt = rnd.uniform(44, 88) if old_town else rnd.uniform(84, 190)
                gap = 10 if old_town else 15
                x1 = x + wdt
                if rnd.random() > 0.12:
                    h2 = hgt * (rnd.uniform(0.45, 0.6) if old_town and rnd.random() < 0.5 else 1)
                    ya0, ya1 = qy(x) + direction * off, qy(x1) + direction * off
                    yb0, yb1 = ya0 + direction * h2, ya1 + direction * h2
                    col = BLOCK if rnd.random() < 0.7 else BLOCK2
                    d.polygon(P([(x, ya0), (x1, ya1), (x1, yb1), (x, yb0)]), fill=col)
                x = x1 + gap
            off += hgt + (12 if direction < 0 else 15)
            if off > WH:
                break

    rows(-1, 30)     # north of the quay
    rows(+1, 124)    # south of the river

    xs = list(range(-40, WW + 41, 8))
    # embankment and river
    d.polygon(P([(x, qy(x) + 13) for x in xs] + [(x, qy(x) + 42) for x in reversed(xs)]), fill=BANK)
    d.polygon(P([(x, qy(x) + 42) for x in xs] + [(x, qy(x) + 98) for x in reversed(xs)]), fill=RIVER)
    d.line(P([(x, qy(x) + 42) for x in xs]), fill=RIVER_EDGE, width=2 * SS)
    d.line(P([(x, qy(x) + 98) for x in xs]), fill=RIVER_EDGE, width=2 * SS)
    d.polygon(P([(x, qy(x) + 98) for x in xs] + [(x, qy(x) + 112) for x in reversed(xs)]), fill=BANK)
    # faint current lines
    for k in (58, 72, 84):
        for x0 in range(-40, WW, 150):
            a = x0 + rnd.uniform(0, 80)
            seg = [(x, qy(x) + k) for x in range(int(a), int(a + rnd.uniform(30, 70)), 6)]
            if len(seg) > 1:
                d.line(P(seg), fill=(30, 58, 88), width=SS)
    # bridges
    for s in BRIDGES:
        x = s * WW
        d.rectangle([(x - 9) * SS, (qy(x) + 30) * SS, (x + 9) * SS, (qy(x) + 112) * SS], fill=BRIDGE)
    # the quay, unlit
    d.line(P([(x, qy(x)) for x in xs]), fill=QUAY_DIM, width=11 * SS, joint="curve")
    im = im.resize((WW, WH), Image.LANCZOS)

    # lit quay: sharp core + soft glow, on its own layer
    core = Image.new("L", (WW * SS, WH * SS), 0)
    ImageDraw.Draw(core).line(P([(x, qy(x)) for x in xs]), fill=255, width=7 * SS, joint="curve")
    core = core.resize((WW, WH), Image.LANCZOS)
    halo = Image.new("L", (WW, WH), 0)
    ImageDraw.Draw(halo).line([(x, qy(x)) for x in xs], fill=255, width=30, joint="curve")
    halo = halo.filter(ImageFilter.GaussianBlur(20))
    a = np.maximum(np.asarray(core, dtype=np.float32), np.asarray(halo, dtype=np.float32) * 0.62)
    glow = np.zeros((WH, WW, 4), dtype=np.uint8)
    glow[..., 0], glow[..., 1], glow[..., 2] = WARM
    glow[..., 3] = np.clip(a, 0, 255).astype(np.uint8)
    glow = Image.fromarray(glow, "RGBA")

    # crowd along the quay, on its own layer
    crowd = Image.new("RGBA", (WW * SS, WH * SS), (0, 0, 0, 0))
    dc = ImageDraw.Draw(crowd)
    for _ in range(2000):
        x = rnd.uniform(-20, WW + 20)
        o = rnd.choice([rnd.uniform(-17, -8), rnd.uniform(8, 15)])
        y = qy(x) + o
        r = rnd.uniform(1.3, 2.4)
        c = rnd.choice([(214, 222, 236), (190, 200, 220), (236, 214, 190)])
        dc.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c + (rnd.randint(90, 165),))
    crowd = crowd.resize((WW, WH), Image.LANCZOS)
    return im, glow, crowd


# ------------------------------------------------------------------- sprites
_cache = {}


def disc(r, color, alpha=255):
    key = ("d", round(r * 2), color, alpha)
    if key not in _cache:
        r = round(r * 2) / 2
        n = int(r * 2 + 6)
        big = Image.new("RGBA", (n * 4, n * 4), (0, 0, 0, 0))
        c = n * 2
        ImageDraw.Draw(big).ellipse([c - r * 4, c - r * 4, c + r * 4, c + r * 4], fill=color + (alpha,))
        _cache[key] = big.resize((n, n), Image.LANCZOS)
    return _cache[key]


def ring(r, width, color, alpha):
    key = ("r", round(r), round(width * 2), color, round(alpha / 8))
    if key not in _cache:
        r = round(r)
        n = int(r * 2 + 10)
        big = Image.new("RGBA", (n * 4, n * 4), (0, 0, 0, 0))
        c = n * 2
        ImageDraw.Draw(big).ellipse([c - r * 4, c - r * 4, c + r * 4, c + r * 4],
                                    outline=color + (int(alpha),), width=max(1, int(width * 4)))
        _cache[key] = big.resize((n, n), Image.LANCZOS)
    return _cache[key]


def halo(r, color, alpha):
    key = ("h", round(r), color, round(alpha / 6))
    if key not in _cache:
        r = max(4, round(r))
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        dd = np.sqrt(xx ** 2 + yy ** 2) / r
        a = np.clip(1 - dd, 0, 1) ** 2.2 * alpha
        arr = np.zeros((2 * r + 1, 2 * r + 1, 4), dtype=np.uint8)
        arr[..., 0], arr[..., 1], arr[..., 2] = color
        arr[..., 3] = a.astype(np.uint8)
        _cache[key] = Image.fromarray(arr, "RGBA")
    return _cache[key]


def put(frame, spr, x, y):
    frame.alpha_composite(spr, (int(round(x - spr.width / 2)), int(round(y - spr.height / 2))))


def spaced_text(draw, xy, text, fnt, fill, spacing=0.0, anchor="l"):
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + spacing
    return total


# ------------------------------------------------------------------ timeline
CAPTIONS = [
    (0.6, 6.4, "This is one street in Sarajevo. The date is June 28th, 1914. A Sunday."),
    (7.2, 11.0, "Six men are standing in the crowd along this street."),
    (11.2, 14.2, "Each of them has a bomb or a pistol."),
    (14.4, 17.8, "Each has a capsule of cyanide in his pocket."),
    (18.6, 22.4, "And one car is about to drive past all six."),
    (23.2, 30.6, "What happens on this street in the next hour will bring down four empires\nand cost more than sixteen million lives."),
    (31.4, 34.6, "But almost nothing about it goes to plan."),
    (34.8, 36.8, "Not for the six men."),
    (37.0, 39.4, "Not for the man in the car."),
    (40.0, 45.2, "And the ending most of us were taught\nleaves out its most important detail."),
    (45.8, 48.2, "You can only see it from above."),
    (48.8, 52.6, "So let's watch. One street, one hour, minute by minute."),
    (53.4, 56.4, "Ten o'clock. This street is the Appel Quay."),
    (56.6, 59.7, "It runs along a shallow river through the middle of Sarajevo."),
]

# (s along quay, offset from centre line): schematic positions, to be replaced from a historical map
MEN = [(0.300, -21), (0.322, -21), (0.343, 12), (0.455, -21), (0.555, -21), (0.715, -21)]
MEN_T0, MEN_DT = 7.5, 0.72

CAM = [  # t, cx, cy, crop width
    (0.0, 1440, 800, 2300),
    (17.0, 1440, 800, 2140),
    (22.0, 1140, 800, 2240),
    (30.5, 1200, 800, 2150),
    (39.6, 1200, 800, 2100),
    (45.6, 1440, 800, 1980),
    (48.6, 1440, 810, 2880),
    (53.0, 1440, 810, 2880),
    (60.0, 1480, 800, 2700),
]


def camera(t):
    for (t0, *a), (t1, *b) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = smooth(t0, t1, t)
            cx, cy, cw = (a[i] + (b[i] - a[i]) * k for i in range(3))
            break
    else:
        cx, cy, cw = CAM[-1][1:]
    ch = cw * H / W
    x0 = min(max(cx - cw / 2, 0), WW - cw)
    y0 = min(max(cy - ch / 2, 0), WH - ch)
    return x0, y0, cw, ch


def car_s(t, i):
    """Position of car i (0 = lead) along the quay."""
    head = -0.03 + 0.165 * smooth(18.4, 22.8, t) + 0.012 * smooth(22.8, 60, t)
    return head - i * 0.0105


VIGNETTE = None


def vignette():
    global VIGNETTE
    if VIGNETTE is None:
        yy, xx = np.mgrid[0:H, 0:W]
        dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((dd - 0.55) / 0.85, 0, 1) ** 1.6 * 190
        # darker band at the bottom for captions
        band = np.clip((yy - (H - 250)) / 250, 0, 1) ** 1.3 * 150
        arr = np.zeros((H, W, 4), dtype=np.uint8)
        arr[..., 0:3] = (5, 8, 14)
        arr[..., 3] = np.clip(a + band, 0, 235).astype(np.uint8)
        VIGNETTE = Image.fromarray(arr, "RGBA")
    return VIGNETTE


def render_frame(t, base, glow, crowd, F):
    x0, y0, cw, ch = camera(t)
    s = W / cw
    box = (int(x0), int(y0), int(x0 + cw), int(y0 + ch))
    world = base.crop(box)

    # the quay lights up from west to east
    lit = smooth(0.7, 4.2, t)
    if lit > 0:
        px = int(lit * (WW + 80)) - box[0]
        if px > 0:
            g = glow.crop((box[0], box[1], min(box[0] + px, box[2]), box[3]))
            # soft leading edge
            if lit < 1 and g.width > 4:
                edge = min(160, g.width)
                a = np.asarray(g.getchannel("A"), dtype=np.float32).copy()
                ramp = np.ones(g.width, dtype=np.float32)
                ramp[-edge:] = np.linspace(1, 0, edge)
                a *= ramp[None, :]
                g.putalpha(Image.fromarray(a.astype(np.uint8)))
            world.paste(g, (0, 0), g)

    # crowd fades in with chapter 1
    ca = smooth(54.0, 58.5, t)
    if ca > 0:
        c = crowd.crop(box)
        if ca < 1:
            c.putalpha(c.getchannel("A").point(lambda v: int(v * ca)))
        world.paste(c, (0, 0), c)

    frame = world.resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(frame)

    def scr(wx, wy):
        return (wx - x0) * s, (wy - y0) * s

    z = s / 0.83   # 1.0 at the opening framing

    # ---- map labels (chapter 1)
    la = smooth(53.6, 55.0, t)
    if la > 0:
        col = (255, 236, 205, int(235 * la))
        x, y = scr(*quay_pt(0.635, -72))
        spaced_text(d, (x, y), "APPEL QUAY", F["label"], col, spacing=7, anchor="m")
    lr = smooth(56.8, 58.2, t)
    if lr > 0:
        x, y = scr(*quay_pt(0.47, 121))
        spaced_text(d, (x, y), "Miljacka", F["river"], (150, 190, 228, int(230 * lr)), spacing=3, anchor="m")
        # Town Hall marker at the east end, station arrow at the west edge
        x, y = scr(*quay_pt(0.935, -34))
        k = 9 * z
        d.rectangle([x - k, y - k, x + k, y + k], fill=(226, 232, 244, int(235 * lr)))
        spaced_text(d, (x + k, y - k - 34), "TOWN HALL", F["small"], (226, 232, 244, int(235 * lr)), spacing=3, anchor="r")
        x, y = scr(*quay_pt(0.045, -58))
        spaced_text(d, (max(x, 60), y), "← STATION", F["small"], (226, 232, 244, int(220 * lr)), spacing=3)

    # ---- the six men
    pulse_all = smooth(34.8, 35.2, t) * (1 - smooth(36.6, 37.0, t))
    for i, (ms, off) in enumerate(MEN):
        ta = MEN_T0 + i * MEN_DT
        if t < ta:
            continue
        x, y = scr(*quay_pt(ms, off))
        k = ease_out_back((t - ta) / 0.45)
        r = 15.5 * z * k
        # expanding ring on arrival
        age = t - ta
        if age < 1.2:
            put(frame, ring(r + 70 * z * (age / 1.2), 2.2, AMBER, 200 * (1 - age / 1.2)), x, y)
        if pulse_all > 0:
            ph = ((t - 34.8) * 1.3 - i * 0.09) % 1.0
            put(frame, ring(r + 46 * z * ph, 2.2, AMBER, 190 * (1 - ph) * pulse_all), x, y)
        breathe = 0.5 + 0.5 * math.sin(t * 2.1 + i)
        put(frame, halo(46 * z, AMBER, 70 + 30 * breathe), x, y)
        put(frame, disc(r + 3 * z, INK), x, y)
        put(frame, disc(r, AMBER), x, y)
        if k > 0.6:
            d.text((x, y + 0.5), str(i + 1), font=F["num_z"](z), fill=INK + (255,), anchor="mm")

    # ---- the motorcade: six cars, one of them marked
    for i in range(6):
        cs = car_s(t, i)
        if cs < -0.02:
            continue
        x, y = scr(*quay_pt(cs, 0))
        the_car = i == 2
        r = (8.0 if the_car else 6.0) * z
        put(frame, halo(26 * z, CAR, 90), x, y)
        put(frame, disc(r + 2.5 * z, INK), x, y)
        put(frame, disc(r, CAR), x, y)
        if the_car:
            ra = smooth(19.4, 20.2, t)
            if ra > 0:
                put(frame, ring(17 * z, 2.2, (255, 255, 255), 235 * ra), x, y)
            # pulse on "the man in the car"
            pc = smooth(37.0, 37.3, t) * (1 - smooth(39.0, 39.4, t))
            if pc > 0:
                ph = ((t - 37.0) * 1.3) % 1.0
                put(frame, ring(17 * z + 50 * z * ph, 2.2, (255, 255, 255), 200 * (1 - ph) * pc), x, y)

    frame.alpha_composite(vignette())
    d = ImageDraw.Draw(frame)

    # ---- title card
    ta = smooth(49.0, 49.9, t) * (1 - smooth(52.2, 53.0, t))
    if ta > 0:
        veil = Image.new("RGBA", (W, H), (6, 9, 16, int(150 * ta)))
        frame.alpha_composite(veil)
        d = ImageDraw.Draw(frame)
        spaced_text(d, (W / 2, 392), "SARAJEVO", F["title"], (255, 240, 214, int(255 * ta)), spacing=26, anchor="m")
        d.line([(W / 2 - 150, 548), (W / 2 + 150, 548)], fill=(255, 222, 168, int(220 * ta)), width=2)
        spaced_text(d, (W / 2, 574), "28 JUNE 1914", F["sub"], (226, 232, 244, int(240 * ta)), spacing=9, anchor="m")

    # ---- clock and date
    ha = smooth(1.2, 2.4, t)
    if ha > 0:
        a = int(255 * ha)
        d.text((W - 84, 62), "10:00", font=F["clock"], fill=(255, 240, 214, a), anchor="ra")
        spaced_text(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", F["small"], (198, 208, 226, int(0.9 * a)), spacing=3, anchor="r")
        spaced_text(d, (84, H - 62), "DRAFT · SCHEMATIC MAP", F["tiny"], (150, 160, 180, int(0.55 * a)), spacing=3)

    # ---- captions
    for a0, a1, text in CAPTIONS:
        if a0 - 0.05 <= t <= a1 + 0.05:
            al = smooth(a0, a0 + 0.28, t) * (1 - smooth(a1 - 0.28, a1, t))
            lines = text.split("\n")
            y = H - 118 - (len(lines) - 1) * 26
            for ln in lines:
                d.text((W / 2 + 2, y + 2), ln, font=F["cap"], fill=(0, 0, 0, int(200 * al)), anchor="mm")
                d.text((W / 2, y), ln, font=F["cap"], fill=(246, 248, 252, int(255 * al)), anchor="mm")
                y += 52

    out = frame.convert("RGB")
    # fade in / out
    f = smooth(0.0, 0.9, t) * (1 - smooth(DUR - 0.5, DUR, t))
    if f < 1:
        out = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), out, f)
    return out


def fonts():
    numc = {}

    def num_z(z):
        k = round(18 * z)
        if k not in numc:
            numc[k] = font("Inter-Bold.otf", max(8, k))
        return numc[k]

    return {
        "cap": font("Inter-Medium.otf", 38),
        "clock": font("InterDisplay-Bold.otf", 76),
        "small": font("Inter-SemiBold.otf", 21),
        "tiny": font("Inter-SemiBold.otf", 16),
        "label": font("Inter-Bold.otf", 30),
        "river": font("Inter-MediumItalic.otf", 26),
        "title": font("InterDisplay-Bold.otf", 132),
        "sub": font("Inter-SemiBold.otf", 34),
        "num_z": num_z,
    }


def main():
    mode = sys.argv[1]
    base, glow, crowd = build_world()
    F = fonts()
    here = os.path.dirname(os.path.abspath(__file__))
    if mode == "frames":
        for a in sys.argv[2:]:
            t = float(a)
            render_frame(t, base, glow, crowd, F).save(os.path.join(here, f"still_{a.replace('.', '_')}.png"))
        return
    out = sys.argv[2]
    tmp = out + ".part.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        p.stdin.write(render_frame(i / FPS, base, glow, crowd, F).tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{n}", flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("ffmpeg failed")
    os.replace(tmp, out)
    print("done", out)


if __name__ == "__main__":
    main()
