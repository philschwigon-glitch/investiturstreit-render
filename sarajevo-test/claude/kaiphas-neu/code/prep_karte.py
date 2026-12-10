"""Kuesten, Fluesse, Seen fuer die Landkarte (Aegypten–Syrien) aus Natural Earth 1:10 Mio. (gemeinfrei) ausschneiden.
python3 -I code/prep_karte.py ORDNER_MIT_GEOJSON  ->  data/karte-mittelmeer.json   (Kuesten sind die heutigen)"""
import json, os, sys
B = (-8.0, 16.0, 50.0, 52.0)          # lon0, lat0, lon1, lat1: Mittelmeer von Spanien bis Mesopotamien (Pilgerwege, Rom, Aegypten)
src = sys.argv[1]; out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "karte-mittelmeer.json")
def drin(ring): return any(B[0] <= x <= B[2] and B[1] <= y <= B[3] for x, y in ring)
def schnitt(ring):
    """Ring am Rechteck B abschneiden (Sutherland-Hodgman)."""
    for ax, v, innen in ((0, B[0], 1), (0, B[2], -1), (1, B[1], 1), (1, B[3], -1)):
        neu = []
        for p, q in zip(ring, ring[1:] + ring[:1]):
            ip, iq = (p[ax] - v) * innen >= 0, (q[ax] - v) * innen >= 0
            if ip != iq:
                u = (v - p[ax]) / (q[ax] - p[ax]); s = [p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])]
            if ip and iq: neu.append(q)
            elif ip and not iq: neu.append(s)
            elif iq: neu.append(s); neu.append(q)
        ring = neu
        if len(ring) < 3: return []
    return ring
def polys(name, namen=None):
    """Auf den Ausschnitt zugeschnitten. namen: nur diese (Seen: keine Stauseen von heute wie den Nassersee)."""
    res = []
    for f in json.load(open(os.path.join(src, name)))["features"]:
        g = f["geometry"]
        if not g or (namen is not None and (f["properties"].get("name") or "") not in namen): continue
        for p in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            r = schnitt([list(q[:2]) for q in p[0]])
            if len(r) < 3: continue
            xs = [q[0] for q in r]; ys = [q[1] for q in r]
            if namen is None and (max(xs) - min(xs)) * (max(ys) - min(ys)) < 0.004: continue      # kleinste Inseln weglassen
            r2 = []
            for x, y in r:
                q = [round(x, 2), round(y, 2)]
                if not r2 or q != r2[-1]: r2.append(q)
            if len(r2) >= 3: res.append(r2)
    return res
def linien(name, namen):
    res = []
    for f in json.load(open(os.path.join(src, name)))["features"]:
        g = f["geometry"]; n = (f["properties"].get("name") or "")
        if not g or n not in namen: continue
        for L in ([g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]):
            if drin(L): res.append([[round(p[0], 3), round(p[1], 3)] for p in L])
    return res
d = dict(land=polys("ne_10m_land.geojson"), seen=polys("ne_10m_lakes.geojson", {"Dead Sea", "Sea of Galilee", "Lake Tiberias", "Buhayrat Tabariya"}),
         fluss=linien("ne_10m_rivers_lake_centerlines.geojson", {"Nile", "Jordan", "Damietta Branch", "Rosetta Branch", "Nil"}))
json.dump(d, open(out, "w"), separators=(",", ":")); print({k: len(v) for k, v in d.items()}, os.path.getsize(out))
