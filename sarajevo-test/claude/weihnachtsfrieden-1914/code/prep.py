"""Baut die Daten des Projekts aus Rohdaten (liegen NICHT im Repository):
  python3 -I code/prep.py holen ROH      Hoehenkacheln (AWS/Mapzen Terrarium) fuer Front und Schwandorf nach ROH laden
  python3 -I code/prep.py bauen ROH      -> data/gelaende-front.npz, data/gelaende-schwandorf.npz, data/europa-1914.json
ROH braucht ausserdem: w1914.geojson (historical-basemaps, world_1914; GPL-3.0), ne_10m_admin_1_states_provinces.geojson,
ne_10m_rivers_lake_centerlines.geojson, ne_10m_lakes.geojson (Natural Earth, gemeinfrei).
Projektion der Gelaende: Meter um einen Mittelpunkt, x Ost, y Nord (wie in den frueheren Projekten)."""
import json, math, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# name: (lat0, lon0, halbe Kantenlaenge m, Raster m, Zoom)
GEBIETE = {"front": (50.7560, 2.8950, 9000.0, 20.0, 12),          # Mesen/Messines – Wijtschate – St. Yvon – Ploegsteert
           "schwandorf": (49.3270, 12.1090, 4000.0, 10.0, 13)}
def kachel(lat, lon, z):
    n = 2 ** z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
def bereich(lat0, lon0, R, z):
    my = 110900.0; mx = 111320.0 * math.cos(math.radians(lat0)); x0, y1 = kachel(lat0 - R / my, lon0 - R / mx, z); x1, y0 = kachel(lat0 + R / my, lon0 + R / mx, z)
    return range(int(x0) - 0, int(x1) + 1), range(int(y0), int(y1) + 1)
def holen(roh):
    for nm, (la, lo, R, D, z) in GEBIETE.items():
        xs, ys = bereich(la, lo, R * 1.05, z)
        for x in xs:
            for y in ys:
                f = os.path.join(roh, f"dem_{z}_{x}_{y}.png")
                if not os.path.exists(f): subprocess.run(["curl", "-sf", "--retry", "3", "-A", "render-tool", "-o", f, f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"], check=True)
        print(nm, len(xs) * len(ys), "Kacheln")
def gelaende(roh, nm):
    from PIL import Image
    la0, lo0, R, D, z = GEBIETE[nm]; xs, ys = bereich(la0, lo0, R * 1.05, z); n = 2 ** z
    big = np.concatenate([np.concatenate([(lambda a: a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)(np.asarray(Image.open(os.path.join(roh, f"dem_{z}_{x}_{y}.png")).convert("RGB"), float)) for x in xs], 1) for y in ys], 0)
    g = np.arange(-R, R + 1, D); X, Y = np.meshgrid(g, g); lat = la0 + Y / 110900.0; lon = lo0 + X / (111320.0 * math.cos(math.radians(la0)))
    u = (lon + 180) / 360 * n * 256 - xs[0] * 256; v = (1 - np.arcsinh(np.tan(np.radians(lat))) / math.pi) / 2 * n * 256 - ys[0] * 256
    u0 = np.floor(u).astype(int); v0 = np.floor(v).astype(int); fu = u - u0; fv = v - v0
    Z = big[v0, u0] * (1 - fu) * (1 - fv) + big[v0, u0 + 1] * fu * (1 - fv) + big[v0 + 1, u0] * (1 - fu) * fv + big[v0 + 1, u0 + 1] * fu * fv
    out = os.path.join(ROOT, "data", f"gelaende-{nm}.npz"); np.savez_compressed(out, z=Z.astype(np.float32), r=R, d=D, lat0=la0, lon0=lo0); print(out, Z.shape, round(float(Z.min()), 1), round(float(Z.max()), 1))
B = (-13.0, 33.0, 48.0, 64.0)
def ringe(g, rund=2, klein=0.02):
    res = []
    for p in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
        r = [(x, y) for x, y in (q[:2] for q in p[0])]
        if not any(B[0] <= x <= B[2] and B[1] <= y <= B[3] for x, y in r): continue
        xs = [q[0] for q in r]; ys = [q[1] for q in r]
        if (max(xs) - min(xs)) * (max(ys) - min(ys)) < klein: continue
        r2 = []
        for x, y in r:
            q = [round(min(max(x, B[0] - 2), B[2] + 2), rund), round(min(max(y, B[1] - 2), B[3] + 2), rund)]
            if not r2 or q != r2[-1]: r2.append(q)
        if len(r2) >= 3: res.append(r2)
    return res
def karte(roh):
    L = {}
    for f in json.load(open(os.path.join(roh, "w1914.geojson")))["features"]:
        nm = f["properties"].get("NAME") or "?"
        if f["geometry"]: 
            r = ringe(f["geometry"])
            if r: L.setdefault(nm, []).extend(r)
    bay = []
    for f in json.load(open(os.path.join(roh, "ne_10m_admin_1_states_provinces.geojson")))["features"]:
        if f["properties"].get("name") == "Bayern": bay = ringe(f["geometry"], 3, 0.0)
    fl = {}
    for f in json.load(open(os.path.join(roh, "ne_10m_rivers_lake_centerlines.geojson")))["features"]:
        nm = f["properties"].get("name") or ""; g = f["geometry"]
        if g and nm in ("Rhine", "Rhein", "Danube", "Donau", "Naab", "Main", "Seine", "Meuse", "Maas", "Elbe", "Lys", "Leie", "Schelde", "Scheldt"):
            for Ln in ([g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]):
                fl.setdefault(nm, []).append([[round(p[0], 3), round(p[1], 3)] for p in Ln])
    out = os.path.join(ROOT, "data", "europa-1914.json"); json.dump(dict(laender=L, bayern=bay, fluss=fl), open(out, "w"), separators=(",", ":"))
    print(out, os.path.getsize(out), sorted(L)[:60], len(bay), sorted(fl))
if __name__ == "__main__":
    if sys.argv[1] == "holen": holen(sys.argv[2])
    else:
        for nm in GEBIETE: gelaende(sys.argv[2], nm)
        karte(sys.argv[2])
