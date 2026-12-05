#!/usr/bin/env python3
"""Konzeptbild: schraege Ansicht (2,5D) der Uferstrasse aus den eigenen Kartendaten. Gebaeudehoehen sind NICHT in den
Daten; alle Haeuser bekommen dieselbe angenommene Hoehe. Aufruf: python3 ausgabe/code/konzept_schraeg.py bild.png"""
import sys, random
from sarajevo import *

CX, CY, CW = 2118.0, 398.0, 250.0     # Bildmitte und Bildbreite (Einheiten)
TILT, LIFT, HGT = 0.58, 0.80, 11.0    # Stauchung nach hinten, Anteil der Hoehe im Bild, angenommene Haushoehe (m)
S2 = 2                                # Ueberabtastung


def main():
    feats = load(DATA)
    skip = set()
    for ln in open(SKIP_1912, encoding="utf-8"):
        p = ln.strip().split(";")
        if len(p) > 1 and p[1] == "unbebaut":
            skip.add(int(p[0]))
    w = World()
    s = W / (CW * MX)

    def P(ux, uy, h=0.0):
        return ((W / 2 + (ux - CX) * MX * s) * S2, (H * 0.56 - (uy - CY) * MY * s * TILT - h * s * LIFT) * S2)

    im = Image.new("RGB", (W * S2, H * S2), BG)
    d = ImageDraw.Draw(im)
    for k, e, pts, no in feats:
        if k == "h":
            d.line([P(*p) for p in pts], fill=STREET, width=int(7 * s * TILT * S2), joint="curve")
    for k, e, pts, no in feats:
        if k == "w" and e.startswith("river"):
            d.line([P(*p) for p in pts], fill=RIVER_EDGE, width=int(31 * s * TILT * S2), joint="curve")
            d.line([P(*p) for p in pts], fill=RIVER, width=int(28 * s * TILT * S2), joint="curve")
    for k, e, pts, no in feats:
        parts = e.split("|")
        if k == "h" and len(parts) > 1 and parts[1] == "B":
            d.line([P(*p) for p in pts], fill=BRIDGE, width=int(6 * s * TILT * S2))
    # leuchtende Uferstrasse am Boden
    glow = Image.new("L", im.size, 0)
    dg = ImageDraw.Draw(glow)
    quay = [(x, w.quay_y(x)) for x in range(1900, 2400, 4)]
    dg.line([P(*p) for p in quay], fill=255, width=int(22 * s * TILT * S2), joint="curve")
    glow = glow.filter(ImageFilter.GaussianBlur(9 * s * TILT * S2 / 1.4)).point(lambda v: int(v * 0.6))
    im.paste(Image.new("RGB", im.size, WARM), (0, 0), glow)
    d.line([P(*p) for p in quay], fill=WARM, width=int(5.5 * s * TILT * S2), joint="curve")
    # alles Aufrechte von hinten nach vorn: Haeuser, Zuschauer, Maenner, Wagen
    items = []
    for k, e, pts, no in feats:
        if k == "b" and len(pts) > 2 and no not in skip:
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            if max(xs) < CX - CW * 0.7 or min(xs) > CX + CW * 0.7 or max(ys) < CY - 170 or min(ys) > CY + 240:
                continue
            items.append((min(ys), "b", pts))
    rnd = random.Random(1914)
    for ux, off, rm, val in w.crowd_points():
        if CX - CW * 0.6 < ux < CX + CW * 0.6:
            items.append((w.quay_y(ux) + off / MY, "c", (ux, w.quay_y(ux) + off / MY, val, rnd.uniform(1.5, 1.85))))
    for i, (ux, off) in enumerate(MEN[:4]):
        items.append((w.quay_y(ux) + off, "m", (i, ux, w.quay_y(ux) + off)))
    for j in range(6):
        sx = w.s_of_x(1990) + j * CAR_GAP_M
        ux, uy = w.along(sx)
        items.append((uy, "a", (5 - j, ux, uy)))
    items.sort(key=lambda it: -it[0])
    wall_lit, wall_dark, roof = (44, 56, 78), (22, 30, 46), (34, 45, 65)
    for _, kind, v in items:
        if kind == "b":
            base, top = [P(*p) for p in v], [P(p[0], p[1], HGT) for p in v]
            n = len(v)
            for i in range(n):
                a, b = v[i], v[(i + 1) % n]
                south = (b[0] - a[0])                      # Kante laeuft nach Osten oder Westen: Wand zeigt nach Sueden/Norden
                colr = wall_lit if abs(south) > abs(b[1] - a[1]) else wall_dark
                d.polygon([base[i], base[(i + 1) % n], top[(i + 1) % n], top[i]], fill=colr)
            d.polygon(top, fill=roof)
            d.line(top + top[:1], fill=BUILD_LINE, width=S2)
        elif kind == "c":
            ux, uy, val, hh = v
            x0, y0 = P(ux, uy)
            x1, y1 = P(ux, uy, hh)
            c = int(110 + val * 0.45)
            d.line([(x0, y0), (x1, y1)], fill=(c, c + 4, c + 12), width=int(0.55 * s * S2))
            r = 0.34 * s * S2
            d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=(c + 20, c + 24, c + 30))
        elif kind == "m":
            i, ux, uy = v
            x0, y0 = P(ux, uy)
            x1, y1 = P(ux, uy, 15.0)
            d.ellipse([x0 - 16, y0 - 7, x0 + 16, y0 + 7], fill=(60, 44, 18))
            d.line([(x0, y0), (x1, y1)], fill=AMBER, width=5)
            r = 23 * S2
            d.ellipse([x1 - r - 5, y1 - r - 5, x1 + r + 5, y1 + r + 5], fill=INK)
            d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=AMBER)
            d.text((x1, y1 + 1), str(i + 1), font=font("Inter-Bold.otf", 27 * S2), fill=INK, anchor="mm")
        else:
            i, ux, uy = v
            big = i == ARCHDUKE
            L, B, hh = (5.2, 2.0, 1.6) if big else (4.4, 1.8, 1.5)
            box = [(ux - L / 2 / MX, uy - B / 2 / MY), (ux + L / 2 / MX, uy - B / 2 / MY), (ux + L / 2 / MX, uy + B / 2 / MY), (ux - L / 2 / MX, uy + B / 2 / MY)]
            base, top = [P(*p) for p in box], [P(p[0], p[1], hh) for p in box]
            d.polygon([base[0], base[1], top[1], top[0]], fill=(150, 156, 170))
            d.polygon(top, fill=CAR)
            d.line(top + top[:1], fill=INK, width=S2)
            if big:
                x, y = P(ux, uy, hh)
                d.ellipse([x - 40, y - 24, x + 40, y + 24], outline=CAR, width=4)
    out = im.resize((W, H), Image.LANCZOS).convert("RGBA")
    out.alpha_composite(vignette())
    d = ImageDraw.Draw(out)
    d.text((W - 84, 60), "10:00", font=font("InterDisplay-Bold.otf", 76), fill=(255, 240, 214), anchor="ra")
    d.text((W / 2, H - 122), "Six men standing in the crowd along this street,", font=font("Inter-Medium.otf", 38), fill=(246, 248, 252), anchor="mm")
    out.convert("RGB").save(sys.argv[1])


if __name__ == "__main__":
    main()
