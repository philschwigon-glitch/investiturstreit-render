"""Pruefszene fuer Karte, Fahrten und Zeitstrahl (umland.py, zeit.py) – kein Teil des Films.
0–3 Fernkarte · 3–6 Mittelkarte (Gera/Leipzig) · 6–10 Nahkarte Poessneck · 10–16 Fahrt Poessneck -> Startplatz (Uebersicht) ·
16–22 dieselbe Fahrt in der Nahsicht · 22–26 Zeitstrahl Jahrzehnte · 26–30 Zeitstrahl Monate (wandernde Jetzt-Marke)."""
import math, sys, os, types
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import umland, orte, zeit as Z

class T:
    name, out, DUR = "t-karte", "t-karte.mp4", 30.0
    def __init__(s):
        s.R = R = Renderer(); s.w = w = Welt("poessneck"); s.U = U = umland.Umland(R, w)
        s.stadt = R.mesh(Welt.houses(types.SimpleNamespace(osm=w.osm, height=U.hz)))
        s.fern = umland.Fahrt(U, orte.PN, orte.START, 10.0, 16.0, vor=0.25)
        s.nah = umland.Fahrt(U, orte.PN, orte.START, 16.0, 22.0, vor=float(os.environ.get("VOR", "0.45")), kmh=70)
        print("Strecke %.1f km · Uebersicht %.0f km/h (Zeitraffer) · nah %.0f km/h" % (s.fern.len / 1000, s.fern.kmh, s.nah.kmh), flush=True)
        s.hp = float(U.hz(orte.PN[0], orte.PN[1])[0])
    def frame(s, t):
        R, U = s.R, s.U; px, py = orte.PN[:2]; o = Overlay()
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05)); R.lights = []; R.hide = 0.0
        K = [(0.0, (-40e3, 60e3, 0, 1000e3, 0, 86)), (3.0, (-20e3, 60e3, 0, 600e3, 0, 80)), (3.0, (px + 25e3, py + 20e3, 0, 150e3, 10, 55)), (6.0, (px + 15e3, py + 8e3, 0, 80e3, 20, 45)),
             (6.0, (px, py - 12000, s.hp, 42000, 182, 34)), (8.0, (px, py - 3000, s.hp, 14000, 200, 32)), (9.0, (px, py - 800, s.hp, 5200, 215, 30)), (10.0, (px + 300, py - 1500, s.hp, 2200, 225, 28))]
        if t < 10 or t >= 22: cam = campath(K, t if t < 10 else 7.0)
        elif t < 16: cam = s.fern.cam_fern(t)
        else: cam = s.nah.cam(t, dist=float(os.environ.get("DIST", "70")), el=float(os.environ.get("EL", "18")), seite=30)
        d = cam.dist; ld = math.log10(d); far = ramp(ld, 4.85, 5.45); o.cam = cam
        if 16 <= t < 22: R.hide = 12.0; R.lights = [s.nah.licht(t)]
        R.begin(cam, sky=1.0 - far); U.ground(); na = 1 - ramp(ld, 3.78, 4.05)
        if na > 0: R.draw(s.stadt, alpha=na)
        U.draw(cam, ta=t, tint=0.16 if t < 6 else 0.13, lights=1.0 if 4.5 <= t < 6 else 0.0)
        if 10 <= t < 16: s.fern.draw(cam, t, a=ramp(t, 10.0, 10.5))
        if 16 <= t < 22: s.nah.draw(cam, t)
        R.hide = 0.0
        if t < 3: U.labels(o, cam)
        elif t < 6: U.labels(o, cam, big=("Gera",), only=("Pößneck",))
        elif t < 10: U.labels(o, cam, nah=True, big=("Pößneck",))
        elif t < 16: U.labels(o, cam, big=("Pößneck",)); o.tag((0, 0, float(U.hz(0, 0)[0])), "LAUNCH SITE", 1.0, 90, -60, 24, AMBER)
        if 22 <= t < 26:
            Z.zeitstrahl(o, t, 22.0, 26.0, [(1961, "1961", 22.6, TEXT), (1989, "1989", 22.3, TEXT_DIM)], jetzt=(1979, "1979 · NOW"), von=1961, bis=1989, balken=(1961, 1979, 23.0, 24.5, "18 YEARS"))
        if 26 <= t < 30:
            Z.zeitstrahl(o, t, 26.0, 30.0, [Z.M("idee", 26.3), Z.M("ballon1", 26.8), Z.M("flug2", 27.3), Z.M("fund", 27.6), Z.M("flucht", 28.0, RED)], von=Z.dez(1978, 1), bis=Z.dez(1979, 11),
                         jetzt=(Z.D["ballon1"], Z.D["flucht"], 27.0, 29.2, "NOW"))
        o.note("roads, villages, forest: today's map (© OpenStreetMap contributors) · houses and trees schematic", 1.0)
        return R.end(o.im if o.used else None, bloom=1.0)
if __name__ == "__main__": run(T())
