#!/usr/bin/env python3
"""Look A2 on real OpenStreetMap geometry (today's Sarajevo). Usage: render_real.py data.txt out.jpg"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, SS = 1920, 1080, 2
INTER = "/usr/share/fonts/opentype/inter/"
# frame in data units (1e-5 deg from lon 18.4050 / lat 43.8530)
CX, CY, WIDTH_U = 2320.0, 470.0, 880.0
MX = 111320 * math.cos(math.radians(43.858)) * 1e-5   # metres per lon unit
MY = 110950 * 1e-5                                     # metres per lat unit
PXM = W / (WIDTH_U * MX)                               # px per metre


def proj(x, y):
    return ((x - CX) * MX * PXM + W / 2) * SS, (H / 2 - (y - CY) * MY * PXM) * SS


def F(name, size):
    return ImageFont.truetype(INTER + name, int(size * SS))


def load(path):
    feats = []
    for ln in open(path, encoding="utf-8").read().split("\n"):
        k, extra, c = ln.split(";", 2)
        nums = list(map(int, c.split(",")))
        pts, x, y = [], 0, 0
        for i in range(0, len(nums), 2):
            x += nums[i]
            y += nums[i + 1]
            pts.append((x, y))
        feats.append((k, extra, pts))
    return feats


def spaced(d, xy, text, fnt, fill, spacing=0, anchor="l"):
    ws = [d.textlength(c, font=fnt) for c in text]
    total = sum(ws) + spacing * SS * (len(text) - 1)
    x, y = xy[0] * SS, xy[1] * SS
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    x = min(max(x, 40 * SS), (W - 40) * SS - total)
    for c, w in zip(text, ws):
        d.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing * SS


def main():
    feats = load(sys.argv[1])
    im = Image.new("RGB", (W * SS, H * SS), (10, 15, 25))
    d = ImageDraw.Draw(im)
    P = lambda pts: [proj(x, y) for x, y in pts]
    wpx = lambda metres: max(1, int(metres * PXM * SS))

    for k, extra, pts in feats:
        if k == "g" and len(pts) > 2:
            d.polygon(P(pts), fill=(14, 28, 32))
    # streets, slightly lighter than the ground
    widths = {"primary": 11, "secondary": 10, "tertiary": 8, "residential": 6, "living_street": 5,
              "pedestrian": 5, "unclassified": 6, "secondary_link": 6, "tertiary_link": 6}
    for k, extra, pts in feats:
        if k == "h":
            t = extra.split("|")[0]
            d.line(P(pts), fill=(19, 27, 41), width=wpx(widths.get(t, 5)), joint="curve")
    # river
    for k, extra, pts in feats:
        if k == "w" and extra.startswith("river"):
            d.line(P(pts), fill=(40, 72, 106), width=wpx(31), joint="curve")
            d.line(P(pts), fill=(20, 44, 70), width=wpx(28), joint="curve")
        elif k == "w" and extra.startswith("stream"):
            d.line(P(pts), fill=(20, 44, 70), width=wpx(3), joint="curve")
    for k, extra, pts in feats:
        if k == "W" and len(pts) > 2:
            d.polygon(P(pts), fill=(20, 44, 70))
    # bridges: street segments flagged as bridge
    for k, extra, pts in feats:
        parts = extra.split("|")
        if k == "h" and len(parts) > 1 and parts[1] == "B":
            d.line(P(pts), fill=(78, 90, 110), width=wpx(widths.get(parts[0], 5) + 1))
    # buildings, courtyards, places of worship
    for k, extra, pts in feats:
        if k == "b" and len(pts) > 2:
            worship = extra != ""
            d.polygon(P(pts), fill=(58, 74, 102) if worship else (30, 40, 58))
            d.line(P(pts), fill=(104, 124, 156) if worship else (52, 66, 90), width=SS, joint="curve")
    for k, extra, pts in feats:
        if k == "bi" and len(pts) > 2:
            d.polygon(P(pts), fill=(13, 19, 31))
            d.line(P(pts), fill=(52, 66, 90), width=SS, joint="curve")

    # the quay: glow along today's Obala Kulina bana
    quay = [pts for k, extra, pts in feats if k == "h" and extra.endswith("Obala Kulina bana")]
    L = Image.new("L", im.size, 0)
    dl = ImageDraw.Draw(L)
    for pts in quay:
        dl.line(P(pts), fill=255, width=wpx(22), joint="curve")
    L = L.filter(ImageFilter.GaussianBlur(13 * SS)).point(lambda v: int(v * 0.6))
    im.paste(Image.new("RGB", im.size, (255, 222, 168)), (0, 0), L)
    d = ImageDraw.Draw(im)
    for pts in quay:
        d.line(P(pts), fill=(255, 222, 168), width=wpx(5), joint="curve")

    # vignette
    w, h = im.size
    yy, xx = np.mgrid[0:h:4, 0:w:4]
    dd = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = (np.clip((dd - 0.62) / 0.8, 0, 1) ** 1.6 * 180).astype(np.uint8)
    im.paste(Image.new("RGB", im.size, (4, 7, 13)), (0, 0), Image.fromarray(a, "L").resize((w, h), Image.BILINEAR))
    d = ImageDraw.Draw(im)

    # one centre line for the quay: mean of the carriageways at each x
    segs = [(a, b) for pts in quay for a, b in zip(pts, pts[1:]) if a[0] != b[0]]

    def quay_y(x):
        ys = []
        for (x0, y0), (x1, y1) in segs:
            lo, hi = min(x0, x1), max(x0, x1)
            if lo <= x <= hi:
                ys.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
        if not ys:
            a, b = min(segs, key=lambda sg: min(abs(sg[0][0] - x), abs(sg[1][0] - x)))
            return (a[1] + b[1]) / 2
        return (min(ys) + max(ys)) / 2

    def circle(x, y, r, **kw):
        d.ellipse([x - r * SS, y - r * SS, x + r * SS, y + r * SS], **kw)

    # motorcade and the six men: positions approximate, from written accounts only
    for i in range(6):
        ux = 1985 - i * 13
        x, y = proj(ux, quay_y(ux))
        r = 7.5 if i == 2 else 5.6
        circle(x, y, r + 2.2, fill=(14, 18, 28))
        circle(x, y, r, fill=(236, 240, 248))
        if i == 2:
            circle(x, y, 15, outline=(236, 240, 248), width=2 * SS)
    # nach dem amtlichen Lageplan von 1914, siehe CLAUDE.md und ausgabe/code/abgleich_1914.py
    men = [(2088, 8), (2105, 8), (2123, -7), (2145, 8), (2374, -7), (2700, 8)]
    nf = F("Inter-Bold.otf", 17)
    for i, (ux, off) in enumerate(men):
        x, y = proj(ux, quay_y(ux) + off)
        circle(x, y, 17, fill=(14, 18, 28))
        circle(x, y, 14.5, fill=(255, 184, 70))
        d.text((x, y + SS * 0.5), str(i + 1), font=nf, fill=(14, 18, 28), anchor="mm")

    # labels
    x, y = proj(2290, quay_y(2290))
    spaced(d, (x / SS, y / SS - 66), "APPEL QUAY", F("Inter-Bold.otf", 26), (255, 236, 205), 7, "m")
    x, y = proj(2300, quay_y(2300) - 34)
    spaced(d, (x / SS, y / SS + 30), "Miljacka", F("Inter-MediumItalic.otf", 23), (140, 184, 226), 3, "m")
    d.text(((W - 84) * SS, 60 * SS), "10:00", font=F("InterDisplay-Bold.otf", 76), fill=(255, 240, 214), anchor="ra")
    spaced(d, (W - 86, 148), "SARAJEVO · 28 JUNE 1914", F("Inter-SemiBold.otf", 21), (198, 208, 226), 3, "r")
    spaced(d, (84, H - 62), "DRAFT · MAP DATA © OPENSTREETMAP CONTRIBUTORS · TODAY'S CITY, POSITIONS APPROXIMATE",
           F("Inter-SemiBold.otf", 15), (150, 160, 180), 2.5)
    im.resize((W, H), Image.LANCZOS).save(sys.argv[2], quality=93)
    print("saved", sys.argv[2])


if __name__ == "__main__":
    main()
