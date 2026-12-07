"""Bereitet die Rohdaten auf (einmalig). Aufruf: python3 code/prep.py ROHORDNER
Ergebnis in data/: dem-region.npz, dem-start.npz, grenze-th-by.json, laender-1960.json
Projektion: mittabstandstreue Azimutalprojektion um den Startplatz (Meter, x Ost, y Nord)."""
import sys, os, json, math, glob, numpy as np, xml.etree.ElementTree as ET
from PIL import Image
ROH = sys.argv[1] if len(sys.argv) > 1 else ""
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LON0, LAT0 = 11.59139, 50.48306            # Startplatz September (Angabe des Nutzers)
R = 6371008.8

def proj(lon, lat):
    lon, lat = np.radians(np.asarray(lon, float)), np.radians(np.asarray(lat, float))
    l0, p0 = math.radians(LON0), math.radians(LAT0)
    c = np.arccos(np.clip(math.sin(p0) * np.sin(lat) + math.cos(p0) * np.cos(lat) * np.cos(lon - l0), -1, 1))
    k = np.where(c < 1e-9, 1.0, c / np.maximum(np.sin(c), 1e-12))
    return R * k * np.cos(lat) * np.sin(lon - l0), R * k * (math.cos(p0) * np.sin(lat) - math.sin(p0) * np.cos(lat) * np.cos(lon - l0))

def dem(z, name):
    T = sorted(glob.glob(f"{ROH}/dem_{z}_*.png"))
    xs = sorted({int(t.split("_")[-2]) for t in T}); ys = sorted({int(t.split("_")[-1][:-4]) for t in T})
    if z == 13 and name == "start": xs = [x for x in xs if x <= 4361]; ys = [y for y in ys if y <= 2762]
    if z == 13 and name == "ziel": xs = [x for x in xs if x >= 4360]; ys = [y for y in ys if y >= 2764]
    A = np.zeros((len(ys) * 256, len(xs) * 256), np.float32)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            p = f"{ROH}/dem_{z}_{x}_{y}.png"
            if not os.path.exists(p): continue
            a = np.asarray(Image.open(p).convert("RGB"), np.float32)
            A[j * 256:(j + 1) * 256, i * 256:(i + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    n = 2 ** z
    lon_w = xs[0] / n * 360 - 180; lon_e = (xs[-1] + 1) / n * 360 - 180
    my = lambda y: math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    # Zeilen liegen in Mercator-Breite; die Breite je Zeile mitgeben
    lat_rows = np.array([my(ys[0] + (r + 0.5) / 256) for r in range(A.shape[0])], np.float64)
    lon_cols = lon_w + (np.arange(A.shape[1]) + 0.5) / A.shape[1] * (lon_e - lon_w)
    np.savez_compressed(f"{ROOT}/data/dem-{name}.npz", h=np.maximum(A, 0).astype(np.float16), lat=lat_rows, lon=lon_cols)
    print("dem", name, A.shape, float(A.min()), float(A.max()))

def ways_of(path):
    nodes, ways = {}, {}
    for ev, el in ET.iterparse(path):
        if el.tag == "node": nodes[el.get("id")] = (float(el.get("lon")), float(el.get("lat"))); el.clear()
        elif el.tag == "way": ways[el.get("id")] = [nd.get("ref") for nd in el.findall("nd")]; el.clear()
    return nodes, ways

def grenze():
    n1, w1 = ways_of(f"{ROH}/th.xml"); n2, w2 = ways_of(f"{ROH}/by.xml")
    common = [w1[k] for k in w1 if k in w2]
    # zu Linienzuegen verketten
    segs = [list(c) for c in common]; lines = []
    while segs:
        cur = segs.pop()
        grown = True
        while grown:
            grown = False
            for i, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                elif s[-1] == cur[0]: cur = s[:-1] + cur
                elif s[0] == cur[0]: cur = s[::-1][:-1] + cur
                else: continue
                segs.pop(i); grown = True; break
        lines.append([[round(n1[r][0], 6), round(n1[r][1], 6)] for r in cur])
    lines.sort(key=len, reverse=True)
    json.dump(lines, open(f"{ROOT}/data/grenze-th-by.json", "w"), separators=(",", ":"))
    L = lines[0]; print("grenze", len(lines), [len(l) for l in lines[:5]], L[0], L[-1])

def laender():
    d = json.load(open(f"{ROH}/world_1960.geojson")); out = []
    for f in d["features"]:
        g = f["geometry"]; nm = f["properties"].get("NAME") or ""
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        keep = []
        for p in polys:
            ring = np.array(p[0])
            if ring[:, 0].max() < -12 or ring[:, 0].min() > 42 or ring[:, 1].max() < 34 or ring[:, 1].min() > 72: continue
            keep.append([[[round(x, 4), round(y, 4)] for x, y in r] for r in p])
        if keep: out.append([nm, keep])
    json.dump(out, open(f"{ROOT}/data/laender-1960.json", "w"), separators=(",", ":"))
    print("laender", len(out), [n for n, _ in out if "erman" in n])

OST = {"Sachsen", "Brandenburg", "Mecklenburg-Vorpommern", "Thüringen", "Sachsen-Anhalt"}

def deutschland():
    """Ost/West aus den heutigen Bundeslaendern (Natural Earth 10m, gemeinfrei). Berlin getrennt.
    Abweichung: Amt Neuhaus (seit 1993 Niedersachsen) gehoerte zur DDR und liegt hier im Westen."""
    d = json.load(open(f"{ROH}/ne_10m_admin_1_states_provinces.geojson")); out = {"ost": [], "west": [], "berlin": []}
    for f in d["features"]:
        if f["properties"].get("iso_a2") != "DE": continue
        nm = f["properties"]["name"]; g = f["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        key = "berlin" if nm == "Berlin" else "ost" if nm in OST else "west"
        for p in polys: out[key].append([[[round(x, 5), round(y, 5)] for x, y in r] for r in p])
    json.dump(out, open(f"{ROOT}/data/deutschland-ne.json", "w"), separators=(",", ":"))
    print("deutschland", {k: len(v) for k, v in out.items()})

def zonen():
    """Besatzungszonen 1945 aus heutigen Bundeslaendern (Natural Earth), Baden-Wuerttemberg entlang einer von Hand
    gesetzten Linie geteilt (ungefaehrer Verlauf der Zonengrenze suedlich der Autobahn Karlsruhe-Stuttgart-Ulm).
    Abweichungen: Kreis Lindau (franz.), Bremen als US-Enklave ist enthalten, Amt Neuhaus, Gebietstausche.
    Berlin: vier Sektoren aus den heutigen Ortsteilen (Geoportal Berlin / LOR-Ortsteile)."""
    from shapely.geometry import shape, Polygon, mapping
    from shapely.ops import unary_union
    Z = {"us": {"Bayern", "Hessen", "Bremen"}, "uk": {"Schleswig-Holstein", "Hamburg", "Niedersachsen", "Nordrhein-Westfalen"},
         "fr": {"Rheinland-Pfalz", "Saarland"}, "su": OST}
    d = json.load(open(f"{ROH}/ne_10m_admin_1_states_provinces.geojson")); parts = {k: [] for k in Z}
    line = [(8.10, 48.93), (8.45, 48.83), (8.60, 48.80), (8.85, 48.72), (8.92, 48.58), (9.15, 48.58), (9.45, 48.55), (9.70, 48.50), (9.85, 48.42), (10.00, 48.36), (10.05, 48.30)]
    north = Polygon([(5, 48.93)] + line + [(12, 48.30), (12, 56), (5, 56)])
    for f in d["features"]:
        if f["properties"].get("iso_a2") != "DE": continue
        nm = f["properties"]["name"]; g = shape(f["geometry"]).buffer(0)
        if nm == "Baden-Württemberg": parts["us"].append(g.intersection(north)); parts["fr"].append(g.difference(north)); continue
        if nm == "Berlin": continue
        if nm == "Brandenburg": g = Polygon(max(g.geoms, key=lambda q: q.area).exterior) if g.geom_type == "MultiPolygon" else Polygon(g.exterior)
        for k, names in Z.items():
            if nm in names: parts[k].append(g)
    def dump(g, nd=5):
        polys = [g] if g.geom_type == "Polygon" else [q for q in g.geoms if q.geom_type == "Polygon"]
        return [[[[round(x, nd), round(y, nd)] for x, y in r.coords] for r in [q.exterior, *q.interiors]] for q in polys if q.area > 1e-7]
    out = {k: dump(unary_union([q.buffer(1e-4) for q in v]).buffer(-1e-4)) for k, v in parts.items()}
    from shapely.ops import linemerge
    U0 = {k: unary_union([q.buffer(1e-4) for q in v]).buffer(-1e-4) for k, v in parts.items()}
    west0 = unary_union([U0[k].buffer(2e-4) for k in ("us", "uk", "fr")])
    gl = west0.boundary.intersection(U0["su"].buffer(3e-3)); gl = linemerge(gl) if gl.geom_type != "LineString" else gl
    gls = [gl] if gl.geom_type == "LineString" else list(gl.geoms)
    gls = sorted([[[round(x, 5), round(y, 5)] for x, y in g.coords] for g in gls if g.length > 0.02], key=lambda L: -max(p[1] for p in L))
    out["grenze"] = [L if L[0][1] > L[-1][1] else L[::-1] for L in gls]; print("grenze innen", [len(L) for L in out["grenze"]])
    json.dump(out, open(f"{ROOT}/data/zonen.json", "w"), separators=(",", ":")); print("zonen", {k: len(v) for k, v in out.items()})
    S = {"su": {"Pankow", "Lichtenberg", "Marzahn-Hellersdorf", "Treptow-Köpenick", "Mitte", "Friedrichshain"},
         "fr": {"Reinickendorf", "Wedding", "Gesundbrunnen"},
         "uk": {"Charlottenburg-Wilmersdorf", "Spandau", "Tiergarten", "Moabit", "Hansaviertel"},
         "us": {"Steglitz-Zehlendorf", "Tempelhof-Schöneberg", "Neukölln", "Kreuzberg"}}
    b = json.load(open(f"{ROH}/lor_ortsteile.geojson")); sp = {k: [] for k in S}
    for f in b["features"]:
        ot, bz = f["properties"]["OTEIL"], f["properties"]["BEZIRK"]
        hit = [k for k, v in S.items() if ot in v] if bz in ("Mitte", "Friedrichshain-Kreuzberg") else [k for k, v in S.items() if bz in v]
        assert len(hit) == 1, (ot, bz, hit)
        sp[hit[0]].append(shape(f["geometry"]).buffer(0))
    U = {k: unary_union([q.buffer(2e-5) for q in v]).buffer(-2e-5).simplify(3e-5) for k, v in sp.items()}
    out = {k: dump(g, 6) for k, g in U.items()}
    west = unary_union([U[k].buffer(3e-5) for k in ("us", "uk", "fr")]).buffer(-3e-5); west = max(west.geoms, key=lambda q: q.area) if west.geom_type == "MultiPolygon" else west
    ring = list(west.exterior.coords); east = U["su"].buffer(2e-4)
    from shapely.geometry import Point
    out["mauer"] = [[round(x, 6), round(y, 6), int(east.contains(Point(x, y)))] for x, y in ring]
    json.dump(out, open(f"{ROOT}/data/berlin.json", "w"), separators=(",", ":")); print("berlin", {k: len(v) for k, v in out.items()})

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "zonen": zonen(); sys.exit()
    deutschland(); dem(8, "weit")
    dem(11, "region"); dem(13, "start"); dem(13, "ziel"); grenze(); laender()
