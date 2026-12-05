#!/usr/bin/env python3
"""Four look alternatives for the Sarajevo map, as stills. Same scene, same (schematic) city."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.spatial import Voronoi
from shapely.geometry import Polygon, box, Point
from shapely import affinity

W, H, SS = 1920, 1080, 2
INTER = "/usr/share/fonts/opentype/inter/"
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
HERE = os.path.dirname(os.path.abspath(__file__))


def F(path, size):
    return ImageFont.truetype(path, int(size * SS))


def qy(x):
    return 560 + 34 * math.sin(x / W * math.pi * 1.6 + 0.5) + 0.012 * (x - W / 2)


MEN = [(0.300, -15), (0.328, -15), (0.356, 10), (0.500, -15), (0.625, -15), (0.800, -15)]
CARS = [0.130 - i * 0.0125 for i in range(6)]
BRIDGES = [0.17, 0.39, 0.655, 0.83, 0.955]


# ------------------------------------------------------------------ the city
def build_city(seed=1914):
    rnd = random.Random(seed)
    pts = []
    sp = 80
    for gx in range(-3, W // sp + 4):
        for gy in range(-3, H // sp + 4):
            pts.append((gx * sp + rnd.uniform(-26, 26), gy * sp + rnd.uniform(-26, 26)))
    # denser old town north-east of the river
    for _ in range(170):
        x = rnd.uniform(1180, W + 40)
        y = qy(x) - rnd.uniform(30, 300)
        pts.append((x, y))
    vor = Voronoi(np.array(pts))
    xs = list(range(-80, W + 81, 16))
    north = Polygon([(x, qy(x) - 13) for x in xs] + [(W + 80, -80), (-80, -80)])
    south = Polygon([(x, qy(x) + 96) for x in xs] + [(W + 80, H + 80), (-80, H + 80)])
    frame = box(-60, -60, W + 60, H + 60)
    blocks = []
    for reg in vor.regions:
        if not reg or -1 in reg:
            continue
        cell = Polygon(vor.vertices[reg])
        if not cell.is_valid or not cell.intersects(frame):
            continue
        for land in (north, south):
            p = cell.intersection(land).buffer(-6.5).buffer(2.0)
            if p.is_empty:
                continue
            for g in getattr(p, "geoms", [p]):
                if g.area < 260:
                    continue
                c = g.centroid
                d = abs(c.y - (qy(c.x) + 42))
                edge = 300 + 50 * math.sin(c.x / 210.0) + (40 if land is south else 0)
                hill = d > edge
                far = d > edge + 150
                blocks.append({"poly": g, "hill": hill, "far": far, "d": d, "h": rnd.uniform(7, 15)})
    buildings = []   # shapely polygons, may have holes
    for b in blocks:
        g = b["poly"]
        if b["hill"]:
            n = rnd.randint(0, 2) if b["far"] else rnd.randint(2, 5)
            minx, miny, maxx, maxy = g.bounds
            for _ in range(n):
                for _try in range(8):
                    px, py = rnd.uniform(minx, maxx), rnd.uniform(miny, maxy)
                    w, h = rnd.uniform(11, 20), rnd.uniform(9, 15)
                    r = affinity.rotate(box(px - w / 2, py - h / 2, px + w / 2, py + h / 2), rnd.uniform(-35, 35))
                    if g.contains(r):
                        buildings.append({"poly": r, "h": rnd.uniform(4, 7), "house": True})
                        break
        else:
            if rnd.random() < 0.05:
                b["park"] = True
                continue
            inner = g.buffer(-rnd.uniform(13, 19))
            if g.area > 3600 and not inner.is_empty and inner.area > 500:
                ring = g.difference(inner)
                for r in getattr(ring, "geoms", [ring]):
                    buildings.append({"poly": r, "h": b["h"], "house": False})
            else:
                buildings.append({"poly": g, "h": b["h"], "house": False})
    buildings.sort(key=lambda b: b["poly"].bounds[3])
    # domes in the old town, schematic
    domes = []
    for _ in range(4):
        x = rnd.uniform(1260, 1840)
        domes.append((x, qy(x) - rnd.uniform(70, 250), rnd.uniform(9, 13)))
    trees = []
    for x in range(-10, W + 10, 13):
        if rnd.random() < 0.8:
            trees.append((x + rnd.uniform(-3, 3), qy(x) + 21 + rnd.uniform(-2, 2), rnd.uniform(3.2, 4.6)))
    parks = [b["poly"] for b in blocks if b.get("park")]
    return {"blocks": blocks, "buildings": buildings, "domes": domes, "trees": trees, "parks": parks, "rnd": rnd}


def contours(side, rnd):
    """Contour lines for the valley slopes: families of offset curves."""
    out = []
    for k in range(12):
        d = 330 + k * 34
        pts = []
        ph = rnd.uniform(0, 6)
        for x in range(-40, W + 41, 10):
            wob = 26 * math.sin(x / 170.0 + ph + k * 0.5) + 14 * math.sin(x / 61.0 + k)
            y = qy(x) + 42 + side * (d + wob + 50 * math.sin(x / 210.0))
            pts.append((x, y))
        out.append(pts)
    return out


# ------------------------------------------------------------------- helpers
def S(pts):
    return [(x * SS, y * SS) for x, y in pts]


def draw_poly(d, poly, fill, hole_fill, outline=None, width=1, off=(0, 0)):
    ox, oy = off
    ext = [(x + ox, y + oy) for x, y in poly.exterior.coords]
    d.polygon(S(ext), fill=fill)
    for r in poly.interiors:
        d.polygon(S([(x + ox, y + oy) for x, y in r.coords]), fill=hole_fill)
    if outline:
        d.line(S(ext), fill=outline, width=int(width * SS), joint="curve")
        for r in poly.interiors:
            d.line(S([(x + ox, y + oy) for x, y in r.coords]), fill=outline, width=int(width * SS), joint="curve")


def band(a, b, step=8):
    xs = list(range(-40, W + 41, step))
    return [(x, qy(x) + a) for x in xs] + [(x, qy(x) + b) for x in reversed(xs)]


def curve(a, step=8):
    return [(x, qy(x) + a) for x in range(-40, W + 41, step)]


def spaced(d, xy, text, fnt, fill, spacing=0, anchor="l"):
    ws = [d.textlength(c, font=fnt) for c in text]
    total = sum(ws) + spacing * SS * (len(text) - 1)
    x, y = xy[0] * SS, xy[1] * SS
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    for c, w in zip(text, ws):
        d.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing * SS


def circle(d, x, y, r, **kw):
    d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], **kw)


def actors(d, dot, dot_ink, ring, car, car_edge, numfont, r_dot=14.5):
    for i, s in enumerate(CARS):
        x = s * W
        y = qy(x)
        r = 7.5 if i == 2 else 5.6
        circle(d, x, y, r + 2.2, fill=car_edge)
        circle(d, x, y, r, fill=car)
        if i == 2:
            circle(d, x, y, 15, outline=car, width=int(2 * SS))
    for i, (s, off) in enumerate(MEN):
        x = s * W
        y = qy(x) + off
        circle(d, x, y, r_dot + 2.6, fill=ring)
        circle(d, x, y, r_dot, fill=dot)
        d.text((x * SS, (y + 0.5) * SS), str(i + 1), font=numfont, fill=dot_ink, anchor="mm")


def finish(im, name, tag):
    im = im.resize((W, H), Image.LANCZOS)
    im.save(os.path.join(HERE, name), quality=93)
    print("saved", name)


def glow_line(im, pts, color, core, halo_w, blur, strength):
    """Additive-looking glow along a polyline on an RGB image (at SS scale)."""
    L = Image.new("L", im.size, 0)
    ImageDraw.Draw(L).line(S(pts), fill=255, width=int(halo_w * SS), joint="curve")
    L = L.filter(ImageFilter.GaussianBlur(blur * SS)).point(lambda v: int(v * strength))
    im.paste(Image.new("RGB", im.size, color), (0, 0), L)
    ImageDraw.Draw(im).line(S(pts), fill=color, width=int(core * SS), joint="curve")


# ------------------------------------------------------------ A: night city
def style_a(city, lamps_on=True, name="Look A - Nachtstadt.jpg"):
    rnd = random.Random(7)
    im = Image.new("RGB", (W * SS, H * SS), (10, 15, 25))
    d = ImageDraw.Draw(im)
    for side in (-1, 1):
        for pts in contours(side, rnd):
            d.line(S(pts), fill=(22, 31, 46), width=SS)
    for p in city["parks"]:
        draw_poly(d, p, (15, 30, 34), None)
    for b in city["buildings"]:
        fill = (30, 40, 58) if not b["house"] else (34, 44, 62)
        draw_poly(d, b["poly"], fill, (14, 20, 32), outline=(52, 66, 90), width=1)
    d.polygon(S(band(13, 30)), fill=(16, 23, 35))
    d.polygon(S(band(30, 80)), fill=(20, 44, 70))
    d.line(S(curve(30)), fill=(40, 72, 106), width=2 * SS)
    d.line(S(curve(80)), fill=(40, 72, 106), width=2 * SS)
    d.polygon(S(band(80, 94)), fill=(16, 23, 35))
    for x, y, r in city["trees"]:
        circle(d, x, y, r, fill=(22, 44, 46))
    for s in BRIDGES:
        x = s * W
        d.rectangle([(x - 7) * SS, (qy(x) + 20) * SS, (x + 7) * SS, (qy(x) + 94) * SS], fill=(78, 90, 110))
    for x, y, r in city["domes"]:
        circle(d, x, y, r, fill=(60, 76, 102), outline=(110, 130, 160), width=SS)
        circle(d, x + r + 6, y - r, 2.2, fill=(150, 170, 200))
    # warm street lamps scattered through the dense city
    lamps = Image.new("L", im.size, 0)
    dl = ImageDraw.Draw(lamps)
    for b in city["blocks"]:
        if b["hill"]:
            continue
        for x, y in list(b["poly"].exterior.coords)[::2]:
            if rnd.random() < 0.3:
                dl.ellipse([(x - 1.6) * SS, (y - 1.6) * SS, (x + 1.6) * SS, (y + 1.6) * SS], fill=200)
    if lamps_on:
        soft = lamps.filter(ImageFilter.GaussianBlur(5 * SS)).point(lambda v: min(255, int(v * 2.2)))
        im.paste(Image.new("RGB", im.size, (255, 196, 120)), (0, 0), soft)
        im.paste(Image.new("RGB", im.size, (255, 226, 180)), (0, 0), lamps)
    glow_line(im, curve(0), (255, 222, 168), 5.5, 26, 15, 0.62)
    im = vignette(im, (4, 7, 13), 0.6, 185)
    d = ImageDraw.Draw(im)
    actors(d, (255, 184, 70), (14, 18, 28), (14, 18, 28), (236, 240, 248), (14, 18, 28), F(INTER + "Inter-Bold.otf", 17))
    spaced(d, (1370, qy(1370) - 66), "APPEL QUAY", F(INTER + "Inter-Bold.otf", 26), (255, 236, 205), 7, "m")
    spaced(d, (960, qy(960) + 104), "Miljacka", F(INTER + "Inter-MediumItalic.otf", 23), (140, 184, 226), 3, "m")
    d.text(((W - 84) * SS, 60 * SS), "10:00", font=F(INTER + "InterDisplay-Bold.otf", 76), fill=(255, 240, 214), anchor="ra")
    spaced(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", F(INTER + "Inter-SemiBold.otf", 21), (198, 208, 226), 3, "r")
    finish(im, name, "A")


def vignette(im, color, start, strength):
    w, h = im.size
    yy, xx = np.mgrid[0:h:4, 0:w:4]
    dd = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = (np.clip((dd - start) / (1.42 - start), 0, 1) ** 1.6 * strength).astype(np.uint8)
    mask = Image.fromarray(a, "L").resize((w, h), Image.BILINEAR)
    im.paste(Image.new("RGB", im.size, color), (0, 0), mask)
    return im


# ---------------------------------------------------- B: 1914 printed plan
def style_b(city):
    rnd = random.Random(11)
    paper = (232, 219, 190)
    ink = (64, 48, 36)
    im = Image.new("RGB", (W * SS, H * SS), paper)
    d = ImageDraw.Draw(im)
    for side in (-1, 1):
        for pts in contours(side, rnd):
            d.line(S(pts), fill=(196, 176, 142), width=SS)
    for p in city["parks"]:
        draw_poly(d, p, (201, 205, 160), None, outline=(150, 150, 110), width=1)
    # buildings: hatched fill + ink outline
    mask = Image.new("L", im.size, 0)
    dm = ImageDraw.Draw(mask)
    for b in city["buildings"]:
        draw_poly(dm, b["poly"], 255, 0)
    hatch = Image.new("L", im.size, 0)
    dh = ImageDraw.Draw(hatch)
    for k in range(-H * SS, W * SS, int(4.2 * SS)):
        dh.line([(k, 0), (k + H * SS, H * SS)], fill=255, width=SS)
    tint = Image.new("RGB", im.size, (214, 190, 156))
    im.paste(tint, (0, 0), mask)
    from PIL import ImageChops
    im.paste(Image.new("RGB", im.size, (150, 112, 84)), (0, 0), ImageChops.multiply(mask, hatch))
    d = ImageDraw.Draw(im)
    for b in city["buildings"]:
        draw_poly(d, b["poly"], None, None, outline=ink, width=1.2)
    d.polygon(S(band(30, 80)), fill=(176, 200, 204))
    for k in (42, 55, 68):
        pts = [(x, qy(x) + k + 1.6 * math.sin(x / 9.0 + k)) for x in range(-40, W + 41, 4)]
        d.line(S(pts), fill=(120, 150, 160), width=SS)
    d.line(S(curve(30)), fill=ink, width=int(1.6 * SS))
    d.line(S(curve(80)), fill=ink, width=int(1.6 * SS))
    for x, y, r in city["trees"]:
        circle(d, x, y, r, fill=(150, 160, 112), outline=(96, 104, 70), width=SS)
    for s in BRIDGES:
        x = s * W
        d.rectangle([(x - 7) * SS, (qy(x) + 22) * SS, (x + 7) * SS, (qy(x) + 90) * SS], fill=paper, outline=ink, width=int(1.4 * SS))
    for x, y, r in city["domes"]:
        circle(d, x, y, r, fill=(120, 92, 70), outline=ink, width=SS)
    # the quay: white road with ink edges, route in red
    d.line(S(curve(0)), fill=ink, width=int(13 * SS), joint="curve")
    d.line(S(curve(0)), fill=(246, 238, 218), width=int(10 * SS), joint="curve")
    d.line(S(curve(0)), fill=(176, 36, 30), width=int(3.4 * SS), joint="curve")
    actors(d, (176, 36, 30), (250, 242, 224), ink, ink, (246, 238, 218), F(GF + "crimsontext/CrimsonText-Bold.ttf", 21))
    lx, ly = 1370, qy(1370) - 78
    d.rectangle([(lx - 148) * SS, (ly - 2) * SS, (lx + 148) * SS, (ly + 42) * SS], fill=(238, 227, 200), outline=ink, width=SS)
    spaced(d, (lx, ly), "APPEL QUAY", F(GF + "crimsontext/CrimsonText-SemiBold.ttf", 34), ink, 8, "m")
    spaced(d, (960, qy(960) + 100), "Miljacka", F(GF + "crimsontext/CrimsonText-Italic.ttf", 30), (64, 96, 110), 4, "m")
    # cartouche for clock
    d.rectangle([(W - 372) * SS, 48 * SS, (W - 62) * SS, 196 * SS], fill=(238, 227, 200), outline=ink, width=int(2 * SS))
    d.rectangle([(W - 365) * SS, 55 * SS, (W - 69) * SS, 189 * SS], outline=ink, width=SS)
    d.text(((W - 217) * SS, 104 * SS), "10:00", font=F(GF + "crimsontext/CrimsonText-Bold.ttf", 78), fill=ink, anchor="mm")
    spaced(d, (W - 217, 150), "SARAJEVO · 28 JUNE 1914", F(GF + "crimsontext/CrimsonText-SemiBold.ttf", 19), ink, 2.5, "m")
    # paper grain and stains
    w, h = im.size
    rs = np.random.RandomState(3)
    grain = rs.normal(0, 6.5, (h // 2, w // 2)).astype(np.float32)
    stain = Image.fromarray((rs.rand(h // 160 + 2, w // 160 + 2) * 255).astype(np.uint8)).resize((w // 2, h // 2), Image.BICUBIC)
    stain = (np.asarray(stain, dtype=np.float32) - 128) * 0.11
    tex = Image.fromarray(np.clip(grain + stain + 128, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
    arr = np.asarray(im, dtype=np.float32) + (np.asarray(tex, dtype=np.float32)[..., None] - 128)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    im = vignette(im, (120, 96, 66), 0.72, 120)
    finish(im, "Look B - Stadtplan 1914.jpg", "B")


# ------------------------------------------------------ C: dusk, 2.5D relief
def style_c(city):
    rnd = random.Random(5)
    im = Image.new("RGB", (W * SS, H * SS), (46, 40, 58))
    d = ImageDraw.Draw(im)
    for side in (-1, 1):
        for pts in contours(side, rnd):
            d.line(S(pts), fill=(58, 50, 70), width=SS)
    for p in city["parks"]:
        draw_poly(d, p, (52, 72, 66), None)
    d.polygon(S(band(13, 30)), fill=(60, 52, 72))
    d.polygon(S(band(30, 80)), fill=(40, 86, 108))
    d.line(S(curve(31)), fill=(26, 58, 78), width=int(5 * SS))   # bank shadow
    for k in (46, 60, 70):
        for x0 in range(-40, W, 120):
            a = x0 + rnd.uniform(0, 70)
            seg = [(x, qy(x) + k) for x in range(int(a), int(a + rnd.uniform(26, 60)), 5)]
            d.line(S(seg), fill=(70, 124, 146), width=SS)
    d.polygon(S(band(80, 94)), fill=(60, 52, 72))
    d.line(S(curve(0)), fill=(84, 74, 96), width=int(11 * SS), joint="curve")
    # long evening shadows first
    sh = Image.new("L", im.size, 0)
    ds = ImageDraw.Draw(sh)
    for b in city["buildings"]:
        k = b["h"] * 1.5
        for t in (0.35, 0.7, 1.0):
            draw_poly(ds, b["poly"], 255, 0, off=(k * t, k * t * 0.8))
    for s in BRIDGES:
        x = s * W
        ds.rectangle([(x - 7 + 5) * SS, (qy(x) + 20 + 4) * SS, (x + 7 + 5) * SS, (qy(x) + 94 + 4) * SS], fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(1.2 * SS)).point(lambda v: int(v * 0.5))
    im.paste(Image.new("RGB", im.size, (20, 16, 32)), (0, 0), sh)
    d = ImageDraw.Draw(im)
    for x, y, r in city["trees"]:
        circle(d, x + 2, y + 2, r, fill=(30, 30, 44))
        circle(d, x, y, r, fill=(70, 104, 84))
    for s in BRIDGES:
        x = s * W
        d.rectangle([(x - 7) * SS, (qy(x) + 20) * SS, (x + 7) * SS, (qy(x) + 94) * SS], fill=(190, 172, 160))
    roofs = [(196, 112, 84), (184, 100, 78), (206, 126, 92), (172, 96, 80), (210, 138, 102)]
    for b in city["buildings"]:
        hgt = b["h"]
        roof = rnd.choice(roofs) if not b["house"] else rnd.choice(roofs[1:4])
        wall = tuple(int(c * 0.52) for c in roof)
        for k in range(0, int(hgt) + 1):
            draw_poly(d, b["poly"], wall, None, off=(0, -k))
        draw_poly(d, b["poly"], roof, (58, 46, 62), off=(0, -hgt))
        ext = [(x, y - hgt) for x, y in b["poly"].exterior.coords]
        d.line(S(ext), fill=tuple(min(255, int(c * 1.18)) for c in roof), width=SS)
    for x, y, r in city["domes"]:
        circle(d, x + 4, y + 3, r, fill=(24, 20, 36))
        circle(d, x, y - 10, r, fill=(132, 170, 172), outline=(190, 220, 216), width=SS)
        d.line(S([(x + r + 7, y), (x + r + 7, y - 30)]), fill=(226, 214, 200), width=int(2.4 * SS))
    glow_line(im, curve(0), (255, 226, 176), 4.5, 20, 11, 0.5)
    im = vignette(im, (18, 12, 26), 0.62, 170)
    d = ImageDraw.Draw(im)
    actors(d, (255, 204, 84), (38, 28, 40), (38, 28, 40), (250, 246, 240), (38, 28, 40), F(INTER + "Inter-Bold.otf", 17))
    spaced(d, (1370, qy(1370) - 78), "APPEL QUAY", F(INTER + "Inter-Bold.otf", 26), (255, 240, 220), 7, "m")
    spaced(d, (960, qy(960) + 104), "Miljacka", F(INTER + "Inter-MediumItalic.otf", 23), (176, 216, 226), 3, "m")
    d.text(((W - 84) * SS, 60 * SS), "10:00", font=F(INTER + "InterDisplay-Bold.otf", 76), fill=(255, 240, 220), anchor="ra")
    spaced(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", F(INTER + "Inter-SemiBold.otf", 21), (226, 214, 222), 3, "r")
    finish(im, "Look C - Relief im Abendlicht.jpg", "C")


# ------------------------------------------------- D: figure-ground, light
def style_d(city):
    rnd = random.Random(9)
    bg = (240, 236, 226)
    im = Image.new("RGB", (W * SS, H * SS), bg)
    d = ImageDraw.Draw(im)
    for side in (-1, 1):
        for pts in contours(side, rnd):
            d.line(S(pts), fill=(218, 212, 198), width=SS)
    for p in city["parks"]:
        draw_poly(d, p, (206, 216, 190), None)
    for b in city["buildings"]:
        draw_poly(d, b["poly"], (34, 36, 42), bg)
    d.polygon(S(band(30, 80)), fill=(128, 176, 204))
    for x, y, r in city["trees"]:
        circle(d, x, y, r, fill=(140, 166, 128))
    for s in BRIDGES:
        x = s * W
        d.rectangle([(x - 7) * SS, (qy(x) + 22) * SS, (x + 7) * SS, (qy(x) + 88) * SS], fill=bg, outline=(34, 36, 42), width=int(1.5 * SS))
    for x, y, r in city["domes"]:
        circle(d, x, y, r + 2, fill=bg)
        circle(d, x, y, r, fill=(34, 36, 42))
    d.line(S(curve(0)), fill=bg, width=int(15 * SS), joint="curve")
    d.line(S(curve(0)), fill=(214, 40, 40), width=int(6 * SS), joint="curve")
    actors(d, (214, 40, 40), (255, 255, 255), bg, (34, 36, 42), bg, F(INTER + "Inter-Bold.otf", 17))
    blk = F(GF + "archivoblack/ArchivoBlack-Regular.ttf", 30)
    # label on a paper chip so it reads over the black blocks
    lx, ly = 1370, qy(1370) - 80
    d.rectangle([(lx - 150) * SS, (ly - 6) * SS, (lx + 150) * SS, (ly + 42) * SS], fill=bg)
    spaced(d, (lx, ly), "APPEL QUAY", blk, (34, 36, 42), 5, "m")
    spaced(d, (960, qy(960) + 44), "MILJACKA", F(INTER + "Inter-Bold.otf", 17), (255, 255, 255), 9, "m")
    d.rectangle([(W - 372) * SS, 44 * SS, (W - 60) * SS, 190 * SS], fill=bg)
    d.text(((W - 84) * SS, 50 * SS), "10:00", font=F(GF + "archivoblack/ArchivoBlack-Regular.ttf", 80), fill=(34, 36, 42), anchor="ra")
    spaced(d, (W - 86, 150), "SARAJEVO · 28 JUNE 1914", F(INTER + "Inter-Bold.otf", 20), (214, 40, 40), 3, "r")
    finish(im, "Look D - Schwarzplan.jpg", "D")


if __name__ == "__main__":
    city = build_city()
    print(len(city["blocks"]), "blocks,", len(city["buildings"]), "buildings")
    style_a(city)
    style_a(city, lamps_on=False, name="Look A2 - Nachtstadt ohne Laternen.jpg")
    style_b(city)
    style_c(city)
    style_d(city)
