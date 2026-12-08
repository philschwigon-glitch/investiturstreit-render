"""Pruefszene fuer den Baukasten (innen.py, orte.py) – kein Teil des Films.
t 0–3 Wohnzimmer (Innenlicht mit Schatten), 3–5 Dachkammer, 5–7 Auto/Haus/Motorrad aussen, 7–9 Figurenreihe (Frisuren, Haltungen,
Greifen), 9–11 Gehzyklus (Peter geht, Sohn laeuft, einer schleicht), 11–12 Wohnzimmer nah, 12–13 dasselbe mit altem Licht (Vergleich),
13–14 Lichtung: Figuren und Gespann mit Bodenschatten (I.schatten)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I, orte

class T:
    name, out, DUR = "t-kit", "t-kit.mp4", 14.0
    def __init__(s):
        s.R = R = Renderer(); g, s.an = orte.wohnzimmer(gedeck=True); F, s.kopf = orte.familie_am_tisch(s.an)
        for f in F.values(): I.add(g, f)
        x, y, a = s.an["sofa"][1]; I.put(g, I.cast("frank", sit=True, seat=0.47, arms=((0.6, 1.2), (0.6, 1.2)), nod=0.3), x, y, 0, a)
        x, y, a = s.an["sofa"][0]; I.put(g, I.cast("baby", sit=True, seat=0.47, legs_fwd=0.30, arms=((0.5, 0.6), (0.5, 0.6))), x - 0.12, y, 0, a)
        I.put(g, I.cast("sohn", kneel=True, reach=((0.33, 0.10, 0.16), (0.30, -0.12, 0.14)), nod=0.4), 2.02, 0.98, 0.012, 0.1)
        I.put(g, I.cast("andreas", sit=True, seat=0.46, reach=(None, I.lokal((2.15, 1.60, 0.50), 2.62, 1.55, 0, math.pi)), turn=0.3), 2.62, 1.55, 0, math.pi); I.put(g, I.chair(), 2.68, 1.55, 0, math.pi)
        s.room = R.mesh(g); g, s.an2 = orte.dachkammer(); x, y, a = s.an2["stuhl"]; mx, my, mz = s.an2["maschine"]
        I.put(g, I.cast("guenter", sit=True, reach=(I.lokal((mx - 0.30, my - 0.20, 0.83), x, y, 0, a), I.lokal((mx + 0.28, my - 0.22, 0.83), x, y, 0, a)), lean=0.22, nod=0.35), x, y, 0, a); s.attic = R.mesh(g)
        g = Geo(); g.quads([[(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)]], (0.14, 0.17, 0.16)); I.add(g, orte.gespann()); I.put(g, I.house(garage=True), 3, 12); I.put(g, I.motorbike(), 6, -3, 0, 0.5)
        I.put(g, I.cast("peter", arms=((0.3, 0.5), (1.3, 0.3)), step=0.7), 3.5, -2.2, 0, 2.6); s.out_ = R.mesh(g); s.beam = R.mesh(I.beams())
        g = Geo(); g.quads([[(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)]], (0.30, 0.24, 0.18))                       # Figurenreihe
        for i, k in enumerate(I.CAST): I.put(g, I.cast(k), 0, i * 0.75 - 2.6, 0, 0.0)
        for i, st in enumerate(("kurz", "scheitel", "topf", "lang", "bob", "dutt", "zopf", "flaum")): I.put(g, I.figur(1.70, coat=I.BUCH[i], hair=(0.15 + 0.07 * i, 0.12 + 0.05 * i, 0.08 + 0.03 * i), style=st, turn=0.5 * (i % 3 - 1), skirt=i in (3, 5)), -1.5, i * 0.75 - 2.6, 0, 0.0)
        I.put(g, I.cast("doris", sit=True, reach=((0.38, 0.12, 0.80), None)), 1.4, -2.0, 0, 0.6); I.put(g, I.chair(), 1.34, -2.04, 0, 0.6); I.put(g, I.cast("peter", kneel=True, arms=((0.9, 0.6), (0.9, 0.6))), 1.4, -0.6)
        I.put(g, I.cast("petra", arms=((2.6, 0.2), (0.2, 0.3)), lean=-0.1), 1.4, 0.6); I.put(g, I.cast("guenter", reach=((0.45, 0.25, 1.45), (0.45, -0.25, 1.05)), lean=0.1), 1.4, 1.8)
        s.row = R.mesh(g)
        s.zy = {}; s.walk = {}
        for k, tp in (("peter", "walk"), ("sohn", "jog"), ("guenter", "schleichen")): zy, gs = I.gangphasen(k, 12, tp); s.zy[k] = zy; s.walk[k] = [R.mesh(x) for x in gs]
        g = Geo(); g.quads([[(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)]], (0.30, 0.24, 0.18))
        for x in range(-12, 13): g.box((x - 0.02, -3, 0.0), (x + 0.02, 3, 0.004), (0.5, 0.4, 0.3))                              # Meterstriche: Fuesse rutschen nicht
        s.gnd = R.mesh(g)
        g = Geo(); g.quads([[(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)]], (0.16, 0.22, 0.15)); s.wiese = R.mesh(g)        # Lichtung
        s.leute = [("peter", 0.0, 0.0, 0.3), ("doris", 0.9, 0.7, -2.6), ("guenter", -1.2, 1.0, -0.4), ("petra", -0.3, 1.9, -1.6), ("frank", 1.8, -0.6, 2.6), ("andreas", 1.2, 1.9, -2.0), ("sohn", -1.0, 2.4, -1.2)]
        g = Geo()
        for k, x, y, a in s.leute: I.put(g, I.cast(k, arms=((0.2 + 0.2 * (len(k) % 3), 0.4), (0.15, 0.3))), x, y, 0, a)
        I.put(g, orte.gespann(people=0), -5.0, -2.5, 0, 0.35); s.licht_ = R.mesh(g)
    def frame(s, t):
        R = s.R; R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), stars=1.0); R.shadow(None)
        if t >= 13:
            cam = Cam((-2.6, -0.4, 0.8) if t < 13.5 else (0.2, 0.9, 0.7), 17.0 if t < 13.5 else 7.5, 20, 20 if t < 13.5 else 14); R.lights = [((0.5, 0.8, 4.0), 22.0, (0.80, 0.74, 0.60))]; R.begin(cam, fog=0.004); R.draw(s.wiese)
            c, sn = math.cos(0.35), math.sin(0.35); I.schatten(R, cam, [(x, y, 0, 0.38 * I.CAST[k]["h"] / 1.75) for k, x, y, a in s.leute] + [(-5.0 - 2.0 * c, -2.5 - 2.0 * sn, 0, 4.6, 1.15, 0.35)], 0.6)
            R.draw(s.licht_); return R.end(None)
        if t < 3 or t >= 11:
            cam = Cam(s.an["mitte"], 9.5 - t, -30 - 15 * t, 20) if t < 3 else Cam((3.6, 1.9, 0.9), 4.6, -62, 16)
            if t >= 12: R.lights = [(s.an["lampe"], 9.0, orte.WARM)]; R.begin(cam, fog=0.0); R.draw(s.room); return R.end(None)
            orte.licht(R, s.an, [s.room]); R.begin(cam, fog=0.0, innen=True); R.draw(s.room); return R.end(None)
        if t < 5:
            cam = Cam(s.an2["mitte"], 7.5, -30 - 10 * (t - 3), 18); orte.licht(R, s.an2, [s.attic]); R.begin(cam, fog=0.0, innen=True); R.draw(s.attic); return R.end(None)
        if t < 7:
            cam = Cam((0, 3, 1.0), 22.0, -40 + 30 * (t - 5), 12) if t < 6.5 else Cam((-1.5, 0, 0.8), 9.0, 140, 14); R.lights = [((0, -4, 4), 30.0, (1.0, 0.8, 0.55))]; R.begin(cam, fog=0.002); R.draw(s.out_); R.draw(s.beam, alpha=0.12, lit=0); return R.end(None)
        if t < 9:
            cam = Cam((0, 0, 0.9) if t < 8 else (-0.6, -0.6 + 2.4 * (t - 8), 1.25), 7.5 if t < 8 else 3.6, -90 - 25 * (t - 7) if t < 8 else -70, 10); R.lights = [((4, 0, 3.5), 14.0, orte.WARM)]; R.shadow((4, 0, 3.5), [s.row], dir=(-0.75, 0, -0.66), fov=120); R.begin(cam, fog=0.0, innen=True); R.draw(s.row); return R.end(None)
        u = t - 9; cam = Cam((0, 0, 0.8), 8.0, 0, 8); R.lights = [((0, -3, 4.0), 16.0, orte.WARM)]; ms = [s.gnd]; dr = []
        for (k, v, y, x0) in (("peter", 1.4, 0.0, -2.5), ("sohn", 2.6, -1.2, -3.0), ("guenter", 0.7, 1.2, -1.0)):
            weg = v * u; m = s.walk[k][int(weg / s.zy[k] * 12) % 12]; M = I.place(x0 + weg, y, 0, 0.0); dr.append((m, M))
        R.shadow((0, -3, 4.0), [s.gnd] + dr, dir=(0, 0.6, -0.8), fov=120); R.begin(cam, fog=0.0, innen=True); R.draw(s.gnd)
        for m, M in dr: R.draw(m, M)
        return R.end(None)
if __name__ == "__main__": run(T())
