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
        import lechfeld; self.LF = lechfeld; self.W = W; self.R = W.R; self.tmp = {}; self.gew = gewehr98(); self.sch = schuessel(); self.aus = set()                    # aus: Namen der Handlungen, die die Szene selbst zeichnet (z. B. mit eigenem Schatten)
    def _mesh(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M)
    # ---------------------------------------------------------------- Gewehrausgabe: der Feldwebel nimmt ein Gewehr vom Tisch und reicht es hinueber, Wenzl uebernimmt es, besieht es, nimmt es bei Fuss
    FX, WX = -0.66, 0.62                                                                                                              # Standorte beiderseits des 0,8 m tiefen Tischs (beide beugen sich bei der Uebergabe leicht vor)
    def _gewehr_bahn(self, u):
        """Zwei Punkte auf dem Gewehr (P1 = 20 cm kolbenwaerts, P2 = 20 cm muendungswaerts der Mitte) und der Bezug fuer 'oben' – die Bahn des Gewehrs.
        Die Haende werden an diese Bahn gefuehrt; gezeichnet wird das Gewehr danach aus den TATSAECHLICHEN Haenden (nichts schwebt)."""
        heb = sm(1.0, 2.2, u); geben = sm(2.2, 3.4, u); zieh = sm(4.5, 5.6, u); schau = sm(5.4, 6.2, u) * (1 - sm(7.0, 7.6, u)); fuss = sm(7.2, 8.7, u)
        p1 = mix(mix((-0.24, -0.20, 0.93), (-0.30, -0.18, 1.15), heb), (0.03, -0.18, 1.17), geben); p2 = mix(mix((-0.24, 0.20, 0.93), (-0.30, 0.19, 1.30), heb), (0.03, 0.19, 1.32), geben)   # flach genug, dass der Kolben ueber der Tischplatte bleibt (Pruefung: werkzeug-Messung in CLAUDE.md)
        w = 0.012 * math.sin(u * 4.0) * schau; p1 = mix(p1, (0.50, -0.19, 1.15 + w), zieh); p2 = mix(p2, (0.47, 0.18, 1.27 - w), zieh)
        p1 = mix(p1, (0.66, 0.27, 0.42), fuss); p2 = mix(p2, (0.66, 0.27, 0.82), fuss); return np.array(p1), np.array(p2), fuss
    @staticmethod
    def _lage(p1, p2, fuss=0.0):
        d = p2 - p1; d = d / np.linalg.norm(d); ref = np.array((-0.25 * (1 - fuss) - fuss, 0.0, 1.0 - fuss)); z = ref - d * float(ref @ d); z = z / np.linalg.norm(z); y = np.cross(z, d)
        M = np.eye(4); M[:3, 0] = d; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = (p1 + p2) / 2; return M
    def ausgabe(self, u, pruef=None, leute=(5, 2, True)):
        """Lokal: Ursprung Tischmitte, Feldwebel bei -x (Blick +x), Wenzl bei +x (Blick -x). Ablauf 12 s (Fenster einer Szene darf nicht ueber den Umlauf reichen):
        0–1 greift der Feldwebel das Gewehr auf dem Tisch, 1–2,2 hebt er es schraeg vor die Brust, 2,2–3,4 reicht er es ueber den Tisch, 3–3,8 fasst Wenzl zu,
        3,8–4,5 laesst der Feldwebel los, 4,5–5,6 zieht Wenzl es an sich, bis 7 besieht er es, 7,2–8,7 Gewehr ab (bei Fuss), danach steht er still."""
        LF = self.LF; u = u % 12.0; g = Geo(); FX, WX = self.FX, self.WX; p1, p2, fuss = self._gewehr_bahn(u); G = self._lage(p1, p2, fuss); P = lambda s: (G @ np.array([s, 0.0, 0.0, 1.0]))[:3]
        greif = sm(0.0, 1.0, u); los = sm(3.8, 4.5, u); heb = sm(1.0, 2.2, u); geben = sm(2.2, 3.4, u); k = greif * (1 - los); wink = sm(5.0, 5.7, u) * (1 - sm(6.6, 7.3, u))
        fl = mix(mix((-0.50, 0.24, 0.93), (-0.46, 0.25, 0.90), los), P(0.20), k); fr = mix(mix(mix((-0.50, -0.24, 0.93), (-0.46, -0.25, 0.90), los), (-0.30, -0.46, 1.16), wink), P(-0.20), k)
        fw = LF.landser(None, rucksack=False, h=1.78, nah=True, art=leute[0], bart="schnauz", hair=(0.30, 0.20, 0.12), reach=(I.lokal(fl, FX, 0, 0, 0), I.lokal(fr, FX, 0, 0, 0)), nod=0.30 * greif * (1 - heb) + 0.06 + 0.16 * sm(4.3, 4.7, u) * (1 - sm(4.8, 5.3, u)), lean=0.20 * greif * (1 - heb) + 0.24 * geben * (1 - los) + 0.010 * math.sin(u * 1.3), turn=-0.45 * wink)   # nickt knapp, wenn das Gewehr uebergeben ist; weist dann den Naechsten heran
        ba = Geo(); sc = fw.s; ba.sphere((0, 0, 0), 1.0, LF.FG, 0.0, 12, 8); I.add(fw, ba, fw.T @ I.tr(0.04 * sc, 0, 0.30 * sc) @ I.sc(0.19 * sc, 0.21 * sc, 0.23 * sc)); I.put(g, fw, FX, 0, 0, 0)          # stattlicher Feldwebel (Typ ANGENOMMEN)
        da = sm(3.0, 3.8, u); ab = sm(7.0, 7.5, u); zieh = sm(4.5, 5.6, u); schau = sm(5.4, 6.2, u) * (1 - sm(7.0, 7.6, u))
        wl = mix(mix((0.50, -0.24, 0.90), P(-0.36), da), (0.60, -0.25, 0.84), ab); wr = mix((0.50, 0.24, 0.90), P(0.20 if fuss > 0.5 else 0.20 + 0.12 * (1 - fuss)), da)
        we = LF.landser(None, rucksack=False, h=1.72 if leute[2] else 1.77, wenzl=leute[2], nah=True, art=leute[1], reach=(I.lokal(wl, WX, 0, 0, math.pi), I.lokal(wr, WX, 0, 0, math.pi)), nod=0.30 * schau + 0.04 + 0.20 * sm(2.9, 3.5, u) * (1 - sm(4.2, 4.8, u)) + 0.16 * sm(6.75, 7.0, u) * (1 - sm(7.05, 7.4, u)), lean=0.22 * sm(2.6, 3.4, u) * (1 - zieh) + 0.03 * schau + 0.010 * math.sin(u * 1.1 + 1.0), turn=0.12 * schau)   # Blick: erst zum Feldwebel, beim Zufassen aufs Gewehr, wieder auf, dann besieht er es
        I.put(g, we, WX, 0, 0, math.pi)
        # das Gewehr sitzt in den Haenden, die es gerade halten: Feldwebel (bis er loslaesst), dann Wenzl; beim Wechsel halten beide
        hf = [np.array(q) + (FX, 0, 0) for q in fw.hands]; hw = [np.array(q) * (-1, -1, 1) + (WX, 0, 0) for q in we.hands]; sr = 0.20 if fuss > 0.5 else 0.20 + 0.12 * (1 - fuss); S1, S2 = P(-0.20), P(0.20)
        def aus(ha, sa, hb, sb): d = (hb - ha) / np.linalg.norm(hb - ha); return ha + d * (-0.20 - sa), ha + d * (0.20 - sa)
        F1, F2 = aus(hf[1], -0.20, hf[0], 0.20); wf = greif ** 8; F1 = S1 * (1 - wf) + F1 * wf; F2 = S2 * (1 - wf) + F2 * wf                  # aus den Haenden des Feldwebels
        if ab < 0.02: W1, W2 = aus(hw[0], -0.36, hw[1], sr)                                                                              # aus Wenzls Haenden (beide) bzw. nur der rechten (bei Fuss)
        else: d = G[:3, 0]; W1, W2 = hw[1] + d * (-0.20 - sr), hw[1] + d * (0.20 - sr)
        q = sm(0.0, 0.12, los)                                                                                                         # sobald Wenzl gefasst hat, fuehren SEINE Haende (sonst zog die sich loesende Hand des Feldwebels das Gewehr kurz zurueck)
        I.add(g, self.gew, self._lage(F1 * (1 - q) + W1 * q, F2 * (1 - q) + W2 * q, fuss))
        if pruef is not None:
            pruef.append((u, k, float(np.linalg.norm(hf[0] - P(0.20))) if k > 0.98 else 0.0, float(np.linalg.norm(hf[1] - P(-0.20))) if k > 0.98 else 0.0, float(np.linalg.norm(hw[0] - P(-0.36))) if (da > 0.98 and ab < 0.02) else 0.0, float(np.linalg.norm(hw[1] - np.array(wr))) if da > 0.98 else 0.0))
        return g
    # ---------------------------------------------------------------- Quartier in Graben: die Baeuerin reicht eine Schuessel, der Soldat nimmt sie mit beiden Haenden und dankt
    def quartier(self, u, pruef=None):
        """Lokal: Ursprung am Hofrand, +x zum Haus. Baeuerin bei +x (Blick -x), drei Mann bei -x (Blick +x). Die Schuessel wird aus den tatsaechlichen Haenden
        berechnet (sie schwebt nie): erst haelt die Baeuerin, bei der Uebergabe beide, dann der Soldat. Ablauf 10 s (Fenster nicht ueber den Umlauf legen)."""
        LF = self.LF; u = u % 10.0; g = Geo(); BX, SX = 0.62, -0.64; reichen = sm(0.8, 2.2, u); da = sm(1.6, 2.6, u); los = sm(2.8, 3.5, u); zieh = sm(3.2, 4.3, u); dank = sm(3.8, 4.5, u) * (1 - sm(5.6, 6.4, u))
        c = np.array(mix(mix((0.30, 0.0, 1.04), (0.0, 0.0, 1.10), reichen), (-0.33, 0.0, 1.12), zieh))
        OB = np.array((0.085, 0.135, 0.035)); OS = np.array((-0.095, 0.11, 0.0))                                                     # Griffpunkte relativ zur Schuesselmitte: Baeuerin am hinteren Rand, Soldat vorn unter dem Rand
        bl = mix(c + OB * (1, -1, 1), (0.42, -0.07, 0.93), los); br_ = mix(c + OB, (0.42, 0.07, 0.93), los)                              # nach dem Loslassen: Haende vor der Schuerze gefaltet
        b = LF.gesicht(I.figur(h=1.62, coat=(0.30, 0.24, 0.22), legs=(0.22, 0.20, 0.20), skirt=1, style="dutt", hair=(0.35, 0.26, 0.18), reach=(I.lokal(bl, BX, 0, 0, math.pi), I.lokal(br_, BX, 0, 0, math.pi)), lean=0.16 * reichen * (1 - los), nod=0.14 * dank + 0.04), art=7, haar=(0.35, 0.26, 0.18))
        sch = Geo(); sc = b.s; sch.revolve([(0.20 * sc, 0.30 * sc), (0.26 * sc, 0.10 * sc), (0.30 * sc, -0.30 * sc)], 14, (0.78, 0.76, 0.70)); I.add(b, sch, b.T @ I.tr(0.012, 0, 0) @ I.sc(0.5, 0.9, 1.0))                # Schuerze
        I.put(g, b, BX, 0, 0, math.pi)
        sl = mix((-0.44, 0.22, 0.92), c + OS, da); sr = mix((-0.44, -0.22, 0.92), c + OS * (1, -1, 1), da)
        s_ = LF.landser(None, rucksack=False, nah=True, art=11, reach=(I.lokal(sl, SX, 0, 0, 0), I.lokal(sr, SX, 0, 0, 0)), nod=0.30 * dank + 0.10 * zieh * (1 - dank), lean=0.16 * da * (1 - zieh) + 0.08 * dank); I.put(g, s_, SX, 0, 0, 0)
        hb = [np.array(q) * (-1, -1, 1) + (BX, 0, 0) for q in b.hands]; hs = [np.array(q) + (SX, 0, 0) for q in s_.hands]; cb = (hb[0] + hb[1]) / 2 - OB * (1, 0, 1); cs = (hs[0] + hs[1]) / 2 - OS * (1, 0, 1)
        cz = cb if da < 0.98 else (cs if los > 0.02 else (cb + cs) / 2); I.add(g, self.sch, I.tr(*cz))
        if pruef is not None: pruef.append((u, float(np.linalg.norm(cb - c)) if los < 0.02 else 0.0, float(np.linalg.norm(cs - c)) if da > 0.98 else 0.0))
        for j in (-1, 1):                                                                                                                # die Kameraden: einer schaut zu, der andere legt gruessend die Hand an die Muetze
            gr = sm(4.0, 4.7, u) * (1 - sm(6.2, 7.0, u)) if j == 1 else 0.0
            f = LF.landser(None, rucksack=(j == -1), nah=True, art=13 + j, turn=-0.12 * j, nod=0.12 * gr, reach=(None, mix((0.10, -0.25, 0.88), (0.13, -0.15, 1.585), gr)) if j == 1 else None, arms=((0.15, 0.3), (0.15, 0.3)))
            I.put(g, f, SX - 0.95 - 0.15 * j, j * 0.48, 0, 0.10 * -j)
        return g
    # ---------------------------------------------------------------- Schaefer auf der Heide: stuetzt sich auf den Stab, pfeift dem Hund, weist ihm die Richtung
    def schaefer(self, u):
        u = u % 9.0; g = Geo(); pf = sm(1.0, 1.7, u) * (1 - sm(3.0, 3.6, u)); weis = sm(3.6, 4.4, u) * (1 - sm(6.4, 7.4, u)); hh = 1.74
        hand = mix(mix((0.16, -0.22, 0.86), (0.155, -0.035, hh * 0.868), pf), (0.52, -0.42, 1.38), weis)
        f = self.LF.gesicht(I.figur(h=hh, coat=(0.22, 0.24, 0.31), legs=(0.20, 0.19, 0.18), skirt=0, style="kurz", hair=(0.52, 0.50, 0.46), reach=((0.30, 0.27, 1.12), hand), turn=-0.45 * weis, nod=-0.06 * pf, lean=0.04), art=3, bart="schnauz", haar=(0.52, 0.50, 0.46))
        hr = f.hr; hut = Geo(); hut.revolve([(hr * 1.75, hr * 0.42), (hr * 1.0, hr * 0.50), (hr * 0.92, hr * 1.05), (0.004, hr * 1.12)], 18, (0.17, 0.15, 0.14)); hut.revolve([(hr * 1.75, hr * 0.42), (hr * 0.9, hr * 0.44)], 18, (0.13, 0.12, 0.11)); I.add(f, hut, f.Hd)
        ma = Geo(); sc = f.s; ma.revolve([(0.20 * sc, 0.34 * sc), (0.27 * sc, 0.18 * sc), (0.30 * sc, -0.42 * sc)], 16, (0.20, 0.22, 0.29)); I.add(f, ma, f.T)                          # langer Schaefermantel
        I.limb(f, (0.34, 0.29, 0.0), (0.27, 0.26, 1.95), 0.018, 0.016, (0.36, 0.26, 0.16), 6); I.limb(f, (0.27, 0.26, 1.95), (0.33, 0.26, 2.02), 0.014, 0.012, (0.30, 0.30, 0.32), 5)   # Schaeferstab mit Schippe
        I.put(g, f, 0, 0, 0, 0); return g
    def zeichne(self, cam, t):
        W = self.W; e = np.asarray(cam.eye, float)
        def nah(p, d=500.0): return float(np.hypot(e[0] - p[0], e[1] - p[1])) < d
        gx, gy = W.ausgabe[0] - 0.5, W.ausgabe[1]
        if "ausgabe" not in self.aus and nah((gx, gy)): self._mesh("ausgabe", self.ausgabe(t), I.place(gx, gy, 0.0, 0.0))
        if nah(W.hof_p): self._mesh("quartier", self.quartier(t + 1.0), I.place(W.hof_p[0], W.hof_p[1], 0.0, W.hof_wk))
        sp = W.leben.schaefer_ort(t)
        if nah(sp, 700.0): self._mesh("schaefer", self.schaefer(t), I.place(sp[0], sp[1], 0.0, sp[2]))
