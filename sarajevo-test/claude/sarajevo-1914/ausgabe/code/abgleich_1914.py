#!/usr/bin/env python3
"""Legt den amtlichen Lageplan von 1914 ueber die OSM-Daten und rechnet die Standorte um.

Aufruf (im Ordner sarajevo-1914):
  python3 ausgabe/code/abgleich_1914.py data/sarajevo-osm.txt "quellen/Lageplan 1914 amtlich (Bogicevic 1954).jpg" ausgabe/abgleich-1914
Quelle des Plans: "Sluzbeno rekonstruisana situacija prilikom prvog i drugog atentata 28 VI 1914",
Drz. arhiv NR BiH IV-15-2, aus V. Bogicevic, Sarajevski atentat (1954); Wikimedia Commons, gemeinfrei.
"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

MX = 111320 * math.cos(math.radians(43.858)) * 1e-5
MY = 110950 * 1e-5
INTER = "/usr/share/fonts/opentype/inter/"

# Passpunkte: Planpixel (Scan 3840 px breit) <-> OSM-Einheiten. Jeweils Achse x Mittellinie der Uferstrasse.
CONTROL = [
    ("Cumurija-Bruecke", (1011, 1561), (2160, 421)),
    ("Hadzi-Ristica-Strasse", (1881, 1225), (2260, 452)),
    ("Lateinerbruecke", (2910, 860), (2385, 482)),
]
# Im Plan eingezeichnete Punkte (Planpixel) mit Legendentext
MARKS = [
    ("Cabrinovic (Nr. 1: Mast, an dem er die Bombe anschlug, und sein Standort)", (704, 1740)),
    ("Bombe (Nr. 2: Einschlag hinter dem Wagen)", (647, 1718)),
    ("Cubrilovic (Nr. 3)", (555, 1718)),
    ("Popovic (Nr. 4)", (895, 1574)),
    ("Ilic (Nr. 5)", (927, 1558)),
    ("Princip beim Bombenwurf (Nr. 6)", (2827, 945)),
    ("Princip beim Schuss (Nr. 7)", (2910, 825)),
    ("Wagen beim Halt (Nr. 8)", (2945, 850)),
]
# Bisherige Standorte aus CLAUDE.md / render_real.py
OLD = [("1 Mehmedbasic", 2138, 8), ("2 Cubrilovic", 2160, 8), ("3 Cabrinovic", 2168, -7),
       ("4 Popovic", 2222, 8), ("5 Princip", 2396, -7), ("6 Grabez", 2552, 8)]


def load(path):
    feats = []
    for ln in open(path, encoding="utf-8").read().split("\n"):
        if not ln.strip():
            continue
        k, e, c = ln.split(";", 2)
        n = list(map(int, c.split(",")))
        pts, x, y = [], 0, 0
        for i in range(0, len(n), 2):
            x += n[i]; y += n[i + 1]
            pts.append((x, y))
        feats.append((k, e, pts))
    return feats


def fit():
    """Aehnlichkeitsabbildung Planpixel -> Meter (Ost, Nord), kleinste Quadrate. Plan-y zeigt nach unten."""
    A, b = [], []
    for _, (px, py), (ux, uy) in CONTROL:
        A.append([px, py, 1, 0]); b.append(ux * MX)
        A.append([-py, px, 0, 1]); b.append(uy * MY)       # Nord = c*px - a*py + ty (Plan-y zeigt nach unten)
    a, c, tx, ty = np.linalg.lstsq(np.array(A, float), np.array(b, float), rcond=None)[0]
    def to_units(px, py):
        e = a * px + c * py + tx
        n = c * px - a * py + ty
        return e / MX, n / MY
    scale = 1 / math.hypot(a, c)                           # Planpixel je Meter
    res = [math.hypot((to_units(*p)[0] - u[0]) * MX, (to_units(*p)[1] - u[1]) * MY) for _, p, u in CONTROL]
    return to_units, (a, c, tx, ty), scale, res


def main():
    feats = load(sys.argv[1]); plan = Image.open(sys.argv[2]).convert("L"); out = sys.argv[3]
    to_units, (a, c, tx, ty), scale, res = fit()
    q = sorted({p for k, e, pts in feats if k == "h" and e.endswith("Obala Kulina bana") for p in pts})
    qx, qy = [p[0] for p in q], [p[1] for p in q]
    lines = [f"Massstab des Plans: {scale:.2f} px je Meter; Restfehler der Passpunkte: " +
             ", ".join(f"{n} {r:.1f} m" for (n, _, _), r in zip(CONTROL, res)), ""]
    lines.append("Standort laut Plan | x | y | Versatz zur Mittellinie (m, + = Nordseite)")
    marks = []
    for name, p in MARKS:
        ux, uy = to_units(*p)
        off = (uy - float(np.interp(ux, qx, qy))) * MY
        marks.append((name, ux, uy))
        lines.append(f"{name} | {ux:.0f} | {uy:.0f} | {off:+.1f}")
    lines.append("")
    lines.append("Bisheriger Standort | x | Abstand zum Planwert (m)")
    pairs = {"2 Cubrilovic": 2, "3 Cabrinovic": 0, "4 Popovic": 3, "5 Princip": 5}
    for name, ux, off in OLD:
        if name in pairs:
            m = marks[pairs[name]]
            uy = float(np.interp(ux, qx, qy)) + off
            lines.append(f"{name} | {ux} | {math.hypot((ux - m[1]) * MX, (uy - m[2]) * MY):.0f}")
        else:
            lines.append(f"{name} | {ux} | im Plan nicht eingezeichnet (nur Anmerkung)")
    open(out + "/standorte-laut-plan.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))

    # ---- Vergleichsbild: OSM heute (blau), Plan 1914 (schwarz), Standorte alt (grau) und laut Plan (rot)
    X0, X1, Y0, Y1, PPM = 2030, 2470, 370, 590, 5.0
    Wd, Hd = int((X1 - X0) * MX * PPM), int((Y1 - Y0) * MY * PPM)
    P = lambda ux, uy: ((ux - X0) * MX * PPM, (Y1 - uy) * MY * PPM)
    im = Image.new("RGB", (Wd, Hd), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for k, e, pts in feats:
        if k == "b" and len(pts) > 2:
            d.polygon([P(*p) for p in pts], fill=(214, 228, 246), outline=(90, 130, 190))
    for k, e, pts in feats:
        if k == "bi" and len(pts) > 2:
            d.polygon([P(*p) for p in pts], fill=(255, 255, 255), outline=(90, 130, 190))
    for k, e, pts in feats:
        if k == "w" and e.startswith("river"):
            d.line([P(*p) for p in pts], fill=(170, 205, 235), width=int(28 * PPM), joint="curve")
    # Plan einpassen: Ausgabepixel -> Planpixel (Umkehrung der Aehnlichkeitsabbildung)
    det = a * a + c * c
    def inv(e, n):
        return (a * (e - tx) + c * (n - ty)) / det, (c * (e - tx) - a * (n - ty)) / det
    o = inv(X0 * MX, Y1 * MY); ox = inv(X0 * MX + 1 / PPM, Y1 * MY); oy = inv(X0 * MX, Y1 * MY - 1 / PPM)
    coef = (ox[0] - o[0], oy[0] - o[0], o[0], ox[1] - o[1], oy[1] - o[1], o[1])
    warped = plan.transform((Wd, Hd), Image.AFFINE, coef, Image.BICUBIC, fillcolor=255)
    ink = warped.point(lambda v: 255 if v < 110 else 0)
    im.paste(Image.new("RGB", (Wd, Hd), (20, 20, 20)), (0, 0), ink)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(INTER + "Inter-Bold.otf", 20)
    for name, ux, off in OLD:
        if X0 < ux < X1:
            x, y = P(ux, float(np.interp(ux, qx, qy)) + off)
            d.ellipse([x - 11, y - 11, x + 11, y + 11], outline=(120, 120, 120), width=4)
            d.text((x, y - 26), name.split()[0], font=f, fill=(110, 110, 110), anchor="mm")
    OFFS = [(12, 22), (-4, 26), (-40, -22), (-58, -26), (16, -22), (14, 24), (-30, -26), (18, -4)]
    SHORT = ["Cabrinovic", "Bombe", "Cubrilovic", "Popovic", "Ilic", "Princip (Bombenwurf)", "Princip (Schuss)", "Wagen (Halt)"]
    for i, (name, ux, uy) in enumerate(marks):
        x, y = P(ux, uy)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(225, 40, 40))
        tx_, ty_ = x + OFFS[i][0], y + OFFS[i][1]
        bb = d.textbbox((tx_, ty_), SHORT[i], font=f, anchor="lm" if OFFS[i][0] > 0 else "rm")
        d.rectangle([bb[0] - 3, bb[1] - 2, bb[2] + 3, bb[3] + 2], fill=(255, 255, 255))
        d.text((tx_, ty_), SHORT[i], font=f, fill=(190, 20, 20), anchor="lm" if OFFS[i][0] > 0 else "rm")
    d.rectangle([0, 0, Wd, 44], fill=(255, 255, 255))
    d.text((14, 22), "Schwarz: amtlicher Lageplan 1914   Blau: OSM heute   Rot: Standorte laut Plan   Graue Ringe: bisherige Standorte (Nr.)",
           font=f, fill=(0, 0, 0), anchor="lm")
    im.save(out + "/lageplan-1914-ueber-osm.png")
    print("gespeichert", out + "/lageplan-1914-ueber-osm.png", im.size)


if __name__ == "__main__":
    main()
