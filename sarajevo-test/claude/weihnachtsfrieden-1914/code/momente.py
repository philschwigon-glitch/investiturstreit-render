"""Kleine Handlungen fuer die Lupen: Nahfiguren, die je Bild neu gebaut werden (das alte Netz wird freigegeben, siehe CLAUDE.md „Flimmern“).
Alle drei Momente sind ANGENOMMENE Alltagsszenen an belegten Orten/Anlaessen (Gewehrausgabe drei Tage vor Abfahrt, Privatquartier in Graben,
Wanderschaeferei auf der Lechfeldheide). u = Sekunden im Ablauf; die Szene kann u frei waehlen, sonst laeuft er als Schleife."""
import math, numpy as np
from drei import Geo
import innen as I, front

def sm(a, b, x):
    x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def mix(p, q, k): return tuple(np.asarray(p, float) * (1 - k) + np.asarray(q, float) * k)
def gewehr98():
    """Gewehr 98, 1,25 m: Kolben bei -x, Muendung bei +x; Schaft, Lauf, Schloss, Riemen."""
    w = Geo(); ho = (0.33, 0.21, 0.12); st = (0.11, 0.11, 0.12)
    w.box((-0.62, -0.022, -0.075), (-0.30, 0.022, 0.035), ho); w.box((-0.32, -0.02, -0.03), (0.40, 0.02, 0.035), ho); w.box((-0.10, -0.011, 0.035), (0.63, 0.011, 0.058), st)
    w.box((-0.16, -0.016, 0.03), (-0.02, 0.016, 0.07), st); w.box((-0.12, 0.016, 0.045), (-0.09, 0.06, 0.06), st); w.box((0.38, -0.024, -0.035), (0.41, 0.024, 0.04), st); w.box((-0.08, -0.008, -0.062), (0.30, 0.008, -0.045), (0.36, 0.25, 0.14)); return w
def schuessel():
    s = Geo(); s.revolve([(0.0, 0.0), (0.09, 0.0), (0.15, 0.085), (0.142, 0.085), (0.085, 0.02), (0.0, 0.02)], 14, (0.80, 0.76, 0.66)); s.revolve([(0.0, 0.07), (0.135, 0.07)], 14, (0.74, 0.60, 0.34))
    for k in range(5): s.sphere((0.07 * math.cos(k * 1.3), 0.07 * math.sin(k * 1.3), 0.085), 0.035, (0.84, 0.74, 0.46), 0.0, 6, 4)        # Kartoffeln
    return s

class Momente:
    def __init__(self, W):
        import lechfeld; self.LF = lechfeld; self.W = W; self.R = W.R; self.tmp = {}; self.gew = gewehr98(); self.sch = schuessel()
    def _mesh(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M)
    # ---------------------------------------------------------------- Gewehrausgabe: der Feldwebel reicht das Gewehr ueber den Tisch, Wenzl nimmt es und wiegt es
    def ausgabe(self, u):
        """Lokal: Ursprung Tischmitte (Tisch 0,8 m tief), Feldwebel bei -x (Blick +x), Wenzl bei +x (Blick -x). Ablauf 12 s:
        Feldwebel nimmt ein Gewehr vom Tisch, reicht es hinueber; Wenzl greift zu, wiegt es, dreht es, stellt es bei Fuss und steht stramm."""
        LF = self.LF; u = u % 12.0; g = Geo()
        heb = sm(0.3, 1.3, u); geben = sm(1.3, 2.6, u); nehmen = sm(2.6, 3.4, u); wiegen = sm(3.4, 4.2, u) * (1 - sm(6.4, 7.2, u)); dreh = sm(5.0, 5.8, u) * (1 - sm(6.4, 7.2, u)); fuss = sm(7.0, 8.4, u); ende = sm(11.2, 12.0, u)
        c_t = (-0.05, 0.0, 0.90); c_fw = (-0.40, 0.0, 1.12); c_gib = (0.08, 0.0, 1.20); c_we = (0.50, 0.0, 1.14 + 0.03 * math.sin(u * 4.4) * wiegen); c_fu = (0.62, -0.26, 0.64)
        c = mix(mix(mix(mix(c_t, c_fw, heb), c_gib, geben), c_we, nehmen), c_fu, fuss)
        G = I.tr(*c) @ I.rz(math.pi / 2) @ I.ry(-1.52 * fuss) @ I.rx(0.20 * heb * (1 - fuss) + 0.9 * dreh + 0.10 * wiegen * math.sin(u * 2.2))
        I.add(g, self.gew, G) if ende < 0.5 else I.add(g, self.gew, I.tr(*c_t) @ I.rz(math.pi / 2))
        h = lambda q: tuple((G @ np.array([q, 0.0, 0.0, 1.0]))[:3]); fx, wx = -0.92, 0.98
        los = sm(2.9, 3.7, u); hf = heb * (1 - los)                                                                                # Feldwebel: Haende am Gewehr, danach zurueck (eine Hand weist weiter)
        rf = (I.lokal(mix((-0.62, 0.24, 0.96), h(0.26), hf), fx, 0, 0, 0), I.lokal(mix(mix((-0.62, -0.24, 0.96), h(-0.26), hf), (-0.50, -0.42, 1.18), sm(4.2, 4.9, u) * (1 - sm(6.0, 6.8, u))), fx, 0, 0, 0))
        fw = LF.landser(None, rucksack=False, h=1.78, nah=True, reach=rf, nod=0.22 * heb * (1 - geben) + 0.05, lean=0.16 * heb * (1 - geben) + 0.08 * geben * (1 - los), turn=0.5 * sm(4.2, 4.9, u) * (1 - sm(6.0, 6.8, u)))
        ba = Geo(); sc = fw.s; ba.sphere((0, 0, 0), 1.0, LF.FG, 0.0, 12, 8); I.add(fw, ba, fw.T @ I.tr(0.055 * sc, 0, 0.30 * sc) @ I.sc(0.20 * sc, 0.215 * sc, 0.24 * sc))                         # stattlicher Bauch, Schnauzbart (Typ ANGENOMMEN)
        hr = fw.hr; sb_ = Geo()
        for sd in (-1, 1): I.limb(sb_, (hr * 0.92, 0, -hr * 0.30), (hr * 0.80, sd * hr * 0.55, -hr * 0.40), hr * 0.10, hr * 0.03, (0.30, 0.20, 0.12), 5)
        I.add(fw, sb_, fw.Hd); I.put(g, fw, fx, 0, 0, 0)
        da = sm(1.9, 2.8, u); st = fuss                                                                                           # Wenzl: greift zu; am Ende Gewehr bei Fuss (rechte Hand am Lauf), linke Hand an der Hosennaht
        li = mix(mix((0.80, -0.22, 0.92), h(-0.24), da), (0.84, -0.26, 0.84), st); re = mix(mix((0.80, 0.22, 0.92), h(0.24), da), (0.80, 0.27, 0.86), st)
        rw = (I.lokal(mix(li, h(0.30), st) if False else (li if st < 0.99 else li), wx, 0, 0, math.pi), I.lokal(re, wx, 0, 0, math.pi))
        rw = (I.lokal(re if st > 0.5 else li, wx, 0, 0, math.pi) if False else I.lokal(mix(li, (0.76, -0.25, 0.86), st), wx, 0, 0, math.pi), I.lokal(mix(re, h(0.36), st) if st > 0 else re, wx, 0, 0, math.pi))
        we = LF.landser(None, rucksack=False, h=1.72, wenzl=True, nah=True, reach=rw, nod=0.34 * wiegen * (1 - 0.5 * dreh) - 0.06 * st, lean=0.10 * (da - nehmen) + 0.04 * wiegen - 0.03 * st, turn=-0.25 * dreh)
        I.put(g, we, wx, 0, 0, math.pi); return g
    # ---------------------------------------------------------------- Quartier in Graben: die Baeuerin reicht eine Schuessel, der Soldat nimmt sie und dankt
    def quartier(self, u):
        """Lokal: Ursprung am Hofrand, +x zum Haus. Baeuerin bei +x (Blick -x), drei Mann bei -x (Blick +x)."""
        LF = self.LF; u = u % 10.0; g = Geo(); reichen = sm(0.8, 2.4, u); nehmen = sm(2.4, 3.2, u); dank = sm(3.4, 4.0, u) * (1 - sm(5.0, 5.8, u)); ende = sm(9.0, 10.0, u)
        c = mix(mix((0.62, 0.0, 1.05), (0.02, 0.0, 1.12), reichen), (-0.60, 0.0, 1.10), nehmen); c = mix(c, (0.62, 0.0, 1.05), ende) if ende > 0 else c
        I.add(g, self.sch, I.tr(*c)); los = sm(2.8, 3.6, u) * (1 - ende); bx = 0.95
        rb = (I.lokal(mix((c[0], -0.15, c[2] + 0.03), (0.74, -0.10, 0.95), los), bx, 0, 0, math.pi), I.lokal(mix((c[0], 0.15, c[2] + 0.03), (0.74, 0.10, 0.95), los), bx, 0, 0, math.pi))
        b = front.augen(I.figur(h=1.62, coat=(0.30, 0.24, 0.22), legs=(0.22, 0.20, 0.20), skirt=1, style="dutt", hair=(0.35, 0.26, 0.18), reach=rb, lean=0.10 * reichen * (1 - los), nod=0.10 * dank), False, nah=True)
        I.put(g, b, bx, 0, 0, math.pi); da = sm(1.6, 2.6, u) * (1 - ende); sx = -0.98
        rs = (I.lokal(mix((-0.72, 0.22, 0.92), (c[0], 0.15, c[2] + 0.03), da), sx, 0, 0, 0), I.lokal(mix((-0.72, -0.22, 0.92), (c[0], -0.15, c[2] + 0.03), da), sx, 0, 0, 0))
        I.put(g, LF.landser(None, rucksack=False, nah=True, reach=rs, nod=0.32 * dank + 0.12 * nehmen * (1 - dank), lean=0.08 * (da - nehmen) + 0.10 * dank), sx, 0, 0, 0)
        for j in (-1, 1):                                                                                                                # die Kameraden: einer schaut zu, einer zieht die Muetze
            zieht = sm(3.6, 4.4, u) * (1 - sm(6.0, 6.8, u)) if j == 1 else 0.0
            f = LF.landser(None, rucksack=(j == -1), nah=True, muetze=(zieht < 0.3), turn=-0.35 * j * (1 - 0.5 * nehmen), nod=0.25 * zieht, arms=((0.15, 0.3), (0.15 + 1.1 * zieht, 0.3 + 0.9 * zieht)))
            I.put(g, f, sx - 0.12, j * 0.85, 0, 0.12 * -j)
        return g
    # ---------------------------------------------------------------- Schaefer auf der Heide: stuetzt sich auf den Stab, pfeift dem Hund, weist ihm die Richtung
    def schaefer(self, u):
        u = u % 9.0; g = Geo(); pf = sm(1.0, 1.7, u) * (1 - sm(3.0, 3.6, u)); weis = sm(3.6, 4.4, u) * (1 - sm(6.4, 7.4, u)); hh = 1.74
        hand = mix(mix((0.16, -0.22, 0.86), (0.155, -0.035, hh * 0.868), pf), (0.52, -0.42, 1.38), weis)
        f = front.augen(I.figur(h=hh, coat=(0.22, 0.24, 0.31), legs=(0.20, 0.19, 0.18), skirt=0, style="kurz", hair=(0.52, 0.50, 0.46), reach=((0.30, 0.27, 1.12), hand), turn=-0.45 * weis, nod=-0.06 * pf, lean=0.04), False, nah=True)
        hr = f.hr; hut = Geo(); hut.revolve([(hr * 1.75, hr * 0.42), (hr * 1.0, hr * 0.50), (hr * 0.92, hr * 1.05), (0.004, hr * 1.12)], 18, (0.17, 0.15, 0.14)); hut.revolve([(hr * 1.75, hr * 0.42), (hr * 0.9, hr * 0.44)], 18, (0.13, 0.12, 0.11)); I.add(f, hut, f.Hd)
        ma = Geo(); sc = f.s; ma.revolve([(0.20 * sc, 0.34 * sc), (0.27 * sc, 0.18 * sc), (0.30 * sc, -0.42 * sc)], 16, (0.20, 0.22, 0.29)); I.add(f, ma, f.T)                          # langer Schaefermantel
        I.limb(f, (0.34, 0.29, 0.0), (0.27, 0.26, 1.95), 0.018, 0.016, (0.36, 0.26, 0.16), 6); I.limb(f, (0.27, 0.26, 1.95), (0.33, 0.26, 2.02), 0.014, 0.012, (0.30, 0.30, 0.32), 5)   # Schaeferstab mit Schippe
        I.put(g, f, 0, 0, 0, 0); return g
    def zeichne(self, cam, t):
        W = self.W; e = np.asarray(cam.eye, float)
        def nah(p, d=500.0): return float(np.hypot(e[0] - p[0], e[1] - p[1])) < d
        gx, gy = W.ausgabe[0] - 0.5, W.ausgabe[1]
        if nah((gx, gy)): self._mesh("ausgabe", self.ausgabe(t), I.place(gx, gy, 0.0, 0.0))
        if nah(W.hof_p): self._mesh("quartier", self.quartier(t + 1.0), I.place(W.hof_p[0], W.hof_p[1], 0.0, W.hof_wk))
        sp = W.leben.schaefer_ort(t)
        if nah(sp, 700.0): self._mesh("schaefer", self.schaefer(t), I.place(sp[0], sp[1], 0.0, sp[2]))
