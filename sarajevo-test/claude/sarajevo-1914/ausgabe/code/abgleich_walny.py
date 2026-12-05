#!/usr/bin/env python3
"""Prueft die heutigen OSM-Gebaeude an der Uferstrasse gegen Walnys Plan von Sarajevo (Neuauflage 1912, 1:10 000).

Aufruf (im Ordner sarajevo-1914):
  python3 ausgabe/code/abgleich_walny.py data/sarajevo-osm.txt "quellen/Walnys Plan von Sarajevo 1912 (3840px).jpg" \
      data/gebaeude-1912.txt ausgabe/abgleich-1914
Der Plan zeigt bebaute Flaeche (rot) blockweise, nicht jedes Haus. Geprueft wird deshalb nur:
Steht das heutige Gebaeude auf Flaeche, die 1912 bebaut war? Aufloesung des Scans rund 2 m je Pixel.
"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

MX = 111320 * math.cos(math.radians(43.858)) * 1e-5
MY = 110950 * 1e-5
INTER = "/usr/share/fonts/opentype/inter/"
STRIP_M = 150.0                    # Streifen beidseits der Uferstrasse
# Passpunkte: Brueckenmitten, Planpixel <-> OSM-Einheiten
CONTROL = [
    ("Drvenija-Bruecke", (2288.4, 1425.6), (1876.5, 353.5)),
    ("Cumurija-Bruecke", (2408.0, 1397.6), (2169.0, 406.0)),
    ("Lateinerbruecke", (2496.8, 1365.0), (2393.5, 463.0)),
    ("Kaiserbruecke", (2566.2, 1345.0), (2565.0, 499.0)),
]


def load(path):
    feats = []
    for no, ln in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not ln.strip():
            continue
        k, e, c = ln.split(";", 2)
        n = list(map(int, c.split(",")))
        pts, x, y = [], 0, 0
        for i in range(0, len(n), 2):
            x += n[i]; y += n[i + 1]
            pts.append((x, y))
        feats.append((no, k, e, pts))
    return feats


def fit():
    A, b = [], []
    for _, (px, py), (ux, uy) in CONTROL:
        A.append([px, py, 1, 0]); b.append(ux * MX)
        A.append([-py, px, 0, 1]); b.append(uy * MY)
    a, c, tx, ty = np.linalg.lstsq(np.array(A, float), np.array(b, float), rcond=None)[0]
    det = a * a + c * c
    to_px = lambda ux, uy: ((a * (ux * MX - tx) + c * (uy * MY - ty)) / det, (c * (ux * MX - tx) - a * (uy * MY - ty)) / det)
    to_u = lambda px, py: ((a * px + c * py + tx) / MX, (c * px - a * py + ty) / MY)
    res = [math.hypot((to_u(*p)[0] - u[0]) * MX, (to_u(*p)[1] - u[1]) * MY) for _, p, u in CONTROL]
    return to_px, math.sqrt(det), res


def main():
    feats = load(sys.argv[1])
    plan = Image.open(sys.argv[2]).convert("RGB")
    arr = np.asarray(plan).astype(int)
    to_px, mpp, res = fit()
    print(f"Plan: {mpp:.2f} m je Pixel; Restfehler " + ", ".join(f"{n} {r:.1f} m" for (n, _, _), r in zip(CONTROL, res)))
    R, Gc, Bc = arr[..., 0], arr[..., 1], arr[..., 2]
    built = (R - Gc > 40) & (R - Bc > 30) & (R > 150)          # rote Flaeche = bebaut
    known = (R + Gc + Bc) > 300                                # dunkle Schrift/Linien zaehlen nicht

    quay = [p for no, k, e, pts in feats if k == "h" and e.endswith("Obala Kulina bana") for p in pts]
    q = np.array(sorted(set(quay)), float)
    qm = np.column_stack([q[:, 0] * MX, q[:, 1] * MY])

    def dist_quay(ux, uy):
        p = np.array([ux * MX, uy * MY]); best = 1e9
        for a_, b_ in zip(qm, qm[1:]):
            ab = b_ - a_; t = np.clip(np.dot(p - a_, ab) / np.dot(ab, ab), 0, 1)
            best = min(best, float(np.hypot(*(p - a_ - t * ab))))
        return best

    rows, status = [], {}
    for no, k, e, pts in feats:
        if k != "b" or len(pts) < 3:
            continue
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        if dist_quay(cx, cy) > STRIP_M:
            continue
        pp = [to_px(*p) for p in pts]
        x0, y0 = int(min(p[0] for p in pp)) - 1, int(min(p[1] for p in pp)) - 1
        x1, y1 = int(max(p[0] for p in pp)) + 2, int(max(p[1] for p in pp)) + 2
        S = 4
        m = Image.new("L", ((x1 - x0) * S, (y1 - y0) * S), 0)
        ImageDraw.Draw(m).polygon([((x - x0) * S, (y - y0) * S) for x, y in pp], fill=255)
        w = np.asarray(m.resize((x1 - x0, y1 - y0), Image.BOX), float) / 255
        kn = known[y0:y1, x0:x1] * w
        frac = float((built[y0:y1, x0:x1] * kn).sum() / kn.sum()) if kn.sum() > 0.5 else float("nan")
        st = "unklar" if math.isnan(frac) or 0.2 <= frac < 0.5 else ("bebaut" if frac >= 0.5 else "unbebaut")
        status[no] = st
        rows.append((no, st, frac, cx, cy))
    cnt = {s: sum(1 for r in rows if r[1] == s) for s in ("bebaut", "unklar", "unbebaut")}
    print("Gebaeude im Streifen:", len(rows), cnt)
    with open(sys.argv[3], "w", encoding="utf-8") as f:
        f.write("# Heutige OSM-Gebaeude im Streifen von 150 m um die Uferstrasse, geprueft gegen Walnys Plan 1912.\n")
        f.write("# zeile;status;anteil_bebaut;x;y   (zeile = Zeilennummer in sarajevo-osm.txt)\n")
        f.write("# unbebaut = Flaeche war 1912 nicht bebaut, Gebaeude wird nicht gezeichnet. unklar = bleibt, nicht entscheidbar.\n")
        for no, st, frac, cx, cy in rows:
            f.write(f"{no};{st};{frac:.2f};{cx:.0f};{cy:.0f}\n")

    # Vergleichsbild: Plan 1912 als Grund, heutige Gebaeude darueber (gruen bebaut, gelb unklar, rot unbebaut)
    X0, X1, Y0, Y1, PPM = 1450, 2950, 230, 700, 1.6
    Wd, Hd = int((X1 - X0) * MX * PPM), int((Y1 - Y0) * MY * PPM)
    o = to_px(X0, Y1); ox = to_px(X0 + 1 / (MX * PPM), Y1); oy = to_px(X0, Y1 - 1 / (MY * PPM))
    im = plan.transform((Wd, Hd), Image.AFFINE, (ox[0] - o[0], oy[0] - o[0], o[0], ox[1] - o[1], oy[1] - o[1], o[1]), Image.BICUBIC)
    ov = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    P = lambda ux, uy: ((ux - X0) * MX * PPM, (Y1 - uy) * MY * PPM)
    col = {"bebaut": (20, 120, 60), "unklar": (200, 150, 0), "unbebaut": (215, 20, 20)}
    for no, k, e, pts in feats:
        if k == "b" and no in status:
            c = col[status[no]]
            d.polygon([P(*p) for p in pts], fill=c + ((150,) if status[no] == "unbebaut" else (0,)), outline=c + (255,))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im); f = ImageFont.truetype(INTER + "Inter-Bold.otf", 20)
    d.rectangle([0, 0, Wd, 40], fill=(255, 255, 255))
    d.text((12, 20), "Grund: Walnys Plan 1912.  Umrisse = heutige Gebaeude im 150-m-Streifen: gruen auf 1912 bebauter Flaeche, gelb unklar, rot gefuellt 1912 unbebaut (entfaellt)",
           font=f, fill=(0, 0, 0), anchor="lm")
    im.save(sys.argv[4] + "/walny-1912-gebaeudepruefung.jpg", quality=90)
    print("gespeichert", im.size)


if __name__ == "__main__":
    main()
