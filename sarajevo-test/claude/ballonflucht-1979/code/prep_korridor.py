"""Wald im Korridor Poessneck–Startplatz (Luecke zwischen data/osm-poessneck.json und data/osm-start.json) aus OpenStreetMap
(heutiger Stand) -> data/wald-korridor.json {"wald": [[[lon, lat], …], …], "wald_loch": […]}.
Aufruf: python3 code/prep_korridor.py ROHORDNER   (laedt fehlende Kacheln 0,02 x 0,03 Grad ueber die API 0.6, eine je Sekunde)."""
import json, os, subprocess, sys, time
import xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep import ROOT
from welt import inv

BOX = (-5600.0, 5000.0, 5200.0, 20600.0)      # x0, x1, y0, y1 in Metern um den Startplatz
WALD = lambda t: t.get("landuse") == "forest" or t.get("natural") == "wood"

def kacheln():
    lo, la = inv([BOX[0], BOX[1], BOX[0], BOX[1]], [BOX[2], BOX[2], BOX[3], BOX[3]])
    for a in np.arange(np.floor(la.min() / 0.02) * 0.02, la.max(), 0.02):
        for o in np.arange(np.floor(lo.min() / 0.03) * 0.03, lo.max(), 0.03): yield round(float(o), 2), round(float(a), 2)

def laden(roh):
    os.makedirs(roh, exist_ok=True); out = []
    for o, a in kacheln():
        p = f"{roh}/k_{o:.2f}_{a:.2f}.xml"; out.append(p)
        if os.path.exists(p) and os.path.getsize(p) > 200: continue
        url = f"https://api.openstreetmap.org/api/0.6/map?bbox={o:.2f},{a:.2f},{o + 0.03:.2f},{a + 0.02:.2f}"
        subprocess.run(["curl", "-sS", "--fail", "-A", "HistoricalMapResearch/1.0 curl", "-o", p, url], check=False); print(p, os.path.getsize(p) if os.path.exists(p) else "FEHLT", flush=True); time.sleep(1.0)
    return out

def ketten(segs):
    """Wegstuecke (Knotenlisten) zu geschlossenen Ringen verketten; offene Reste entfallen."""
    segs = [list(s) for s in segs if len(s) > 1]; rings = []
    while segs:
        cur = segs.pop(); grown = True
        while grown and cur[0] != cur[-1]:
            grown = False
            for i, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                else: continue
                segs.pop(i); grown = True; break
        if cur[0] == cur[-1] and len(cur) > 3: rings.append(cur)
    return rings

def main(roh):
    nodes, ways, wald, loch, rels = {}, {}, {}, [], {}
    for p in laden(roh):
        try: it = ET.iterparse(p)
        except Exception: continue
        try:
            for ev, el in it:
                if el.tag == "node": nodes[el.get("id")] = (round(float(el.get("lon")), 6), round(float(el.get("lat")), 6)); el.clear()
                elif el.tag == "way":
                    ways[el.get("id")] = [nd.get("ref") for nd in el.findall("nd")]
                    if WALD({t.get("k"): t.get("v") for t in el.findall("tag")}): wald[el.get("id")] = 1
                    el.clear()
                elif el.tag == "relation":
                    if WALD({t.get("k"): t.get("v") for t in el.findall("tag")}):
                        rels[el.get("id")] = [(m.get("ref"), m.get("role")) for m in el.findall("member") if m.get("type") == "way"]
                    el.clear()
        except ET.ParseError: print("unlesbar:", p)
    R = lambda ids: [list(nodes[i]) for i in ids if i in nodes]
    out = [R(ways[k]) for k in wald if ways[k][0] == ways[k][-1] and len(ways[k]) > 3]
    for mem in rels.values():
        for r in ketten([ways[i] for i, role in mem if role != "inner" and i in ways]): out.append(R(r))
        for r in ketten([ways[i] for i, role in mem if role == "inner" and i in ways]): loch.append(R(r))
    json.dump({"wald": out, "wald_loch": loch}, open(f"{ROOT}/data/wald-korridor.json", "w"), separators=(",", ":"))
    print("wald", len(out), "loecher", len(loch), "relationen", len(rels))

if __name__ == "__main__": main(sys.argv[1])
