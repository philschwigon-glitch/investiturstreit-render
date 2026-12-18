"""EIN Zug fuer die ganze Fahrt an die Front (21.–23. Oktober 1914) – Rueckmeldung des Auftraggebers: „bei 3:30 sah der Zug noch braun aus und bei 3:36 ist er
ploetzlich gruen“. Dieselbe Lok, dieselbe Wagenfolge und dieselben Farben bei der Verladung am Lechfeld, am Rhein, vor Aachen, in Belgien und in Loewen:
    Schlepptenderlok (schwarz, rote Raeder) – 3 Personenwagen 3. Klasse (gruen, 4 Abteile) – 16 gedeckte Gueterwagen (braun, Schiebetuer offen).
ANNAHME (begruendet): Truppentransporte liefen 1914 ueberwiegend in gedeckten Gueterwagen („40 Mann oder 6 Pferde“), die Mannschaften sassen in den offenen
Schiebetueren; fuer Offiziere und Stab liefen einige Personenwagen mit. Belegt ist nur die Abfahrt vom Gueterbahnhof Lager Lechfeld am 21.10.; Zahl und Reihung der
Wagen, die gruene Farbe der Personenwagen (bayerische Staatsbahn), dass der Mann der 1. Kompanie in einem Abteil 3. Klasse schrieb und dass Wenzl im ersten
Gueterwagen fuhr, sind angenommen. Die 16 Gueterwagen sind dieselben, die im Lechfeld-Modell abgestellt stehen (dort als Huelle ueber den festen Kloetzen).
Zugmass: s = Abstand von der Lokspitze nach hinten (lokal +x; der Zug faehrt nach -x), Tuerseite = lokal -y (Sueden). M0 setzt den Zug in die Welt.
Figuren: lechfeld.landser mit Gesicht (halten der Naheinstellung stand); aus der Ferne (> 160 m) einfache Mengenfiguren."""
import math
import bahn, drei
import volk as VK                                                               # volk.landser = lechfeld.landser mit geschlossener Muetze (kein Loch im Deckel, Haar unter der Muetze)
import numpy as np
from drei import Geo
import innen as I, reise, lechfeld as LF, abteil

GRUEN = reise.GRUEN; BRAUN = (0.42, 0.24, 0.18); NPW = 3; NGW = 16; NAB = 4; S0 = 17.2; TP = 10.0; TG = 9.6; SG = S0 + NPW * TP; LG = reise.LG
AB = reise.LW / NAB; SCHAU = (1, 2)                                             # Schauwagen: Personenwagen 1, Abteil 2 ist aufgeschnitten
MUETZE = (0.50, 0.50, 0.45)
LAY = (((3.72, "s", 3), (4.42, "t", 2), (5.02, "s", 17), (3.50, "h", 23)), ((3.62, "t", 5), (4.22, "s", 8), (4.86, "s", 14), (5.06, "h", 21)), ((3.66, "s", 7), (4.28, "t", 12), (4.98, "s", 19), (4.66, "h", 26)))

def _mund(f, auf):
    """Singender Mund: dunkle Oeffnung, auf = 0..1."""
    hr = f.hr; m = Geo(); m.sphere((0, 0, 0), 1.0, (0.17, 0.07, 0.06), 0.0, 8, 6); I.add(f, m, f.Hd @ I.tr(hr * 0.905, 0.0, -hr * 0.47) @ I.sc(hr * 0.07, hr * 0.15, hr * (0.05 + 0.11 * auf)))

def _kappe(f, hand):
    m = Geo(); m.revolve([(0.0, -0.02), (0.105, -0.02), (0.115, 0.05), (0.0, 0.065)], 12, MUETZE, 0.0, tuple(np.asarray(hand, float) + (0.0, 0.0, 0.07))); I.add(f, m, np.eye(4))

def mann(kind, art, mode, ph=0.0, wenzl=False, strick=False):
    """Ein Mann in der Tuer (Blick +x, Fuesse bzw. Sitz bei z = 0): kind s = sitzt auf der Kante (Beine haengen hinaus), t = steht vorn, h = steht dahinter.
    mode guck | sing | gewehr; ph = Phase (Bogenmass) des Wiegens beim Singen. Wenzl: blond, 1,64 m, schmal, ohne Wangenscheiben (art 2 wie bei der Verladung)."""
    sing = mode == "sing"; sw = math.sin(ph) if sing else 0.0; hb = -0.13 + 0.05 * math.sin(2 * ph) if sing else 0.0; ru = (0.20 * math.sin(ph + art * 2.1) + 0.10 * math.sin(2.3 * ph + art)) if mode in ("guck", "gewehr") else 0.0; h = 1.64 if wenzl else 1.68 + 0.012 * (art % 9); bart = "schnauz" if (art % 4 == 1 and not wenzl) else None
    kw = dict(art=art, bart=bart, h=h); dr = 0.45 * math.sin(art * 1.7) + ru
    if kind == "s":
        if mode == "gewehr":
            f = VK.landser(None, False, wenzl, True, sit=True, seat=0.46, lean=0.10, turn=dr, reach=((0.33, 0.05, 1.04), (0.33, -0.05, 0.82)), **kw); reise.gewehr(f, I.tr(0.35, 0.0, 0.98) @ I.ry(-1.40) @ I.sc(1.5, 1.5, 1.5))
        else: f = VK.landser(None, False, wenzl, True, sit=True, seat=0.46, lean=0.06 + 0.05 * sw, turn=dr * (0.6 if sing else 1.0) + 0.12 * sw, nod=hb if sing else 0.03, arms=((0.15, 0.6), (0.15, 0.6)), **kw)
    elif mode == "gewehr":
        f = VK.landser(None, False, wenzl, True, lean=0.16, turn=dr * 0.5, arms=((1.35, 0.5), (1.1, 1.3)), **kw); reise.gewehr(f, I.tr(0.50, -0.10, 1.30 * h / 1.70) @ I.ry(-0.06) @ I.sc(1.55, 1.6, 1.6))
    elif sing and art % 2 == 1 and not wenzl:                                                # schwenkt die Muetze
        f = VK.landser(None, False, wenzl, True, muetze=False, lean=0.10 + 0.04 * sw, turn=0.10 * sw, nod=hb - 0.02, arms=((2.3 + 0.10 * math.sin(ph + art), 0.42 + 0.10 * math.sin(ph + art + 1.2)), (0.5, 1.0)), spread=0.12, **kw); _kappe(f, f.hands[0])
    else: f = VK.landser(None, strick, wenzl, True, lean=(0.10 if kind == "t" else 0.04) + 0.04 * sw, turn=(0.0 if strick else dr * 0.7) + 0.10 * sw, nod=hb if sing else 0.0, arms=((0.75, 1.5), (0.12, 0.25)) if kind == "t" else ((0.10, 0.2), (0.6, 1.3)), **kw)
    if wenzl: f = VK.schmal(VK.stolz(f))                                                     # Wenzl: kleiner und schmaler als die Nachbarn, kleines Laecheln (wie volk.wenzl_soldat)
    if sing: _mund(f, 0.5 + 0.5 * math.sin(ph * 2 + art * 2.1))
    if strick:                                                                               # fertiger Strick am Rucksack (Hanf, leicht leuchtend: im Dunkeln lesbar)
        rg = Geo(); reise.ring(rg, (0, 0, 0), 0.135, 0.026, reise.HANF, 0.55); I.add(f, rg, f.T @ I.tr(-0.215, -0.20, 0.36) @ I.rx(math.pi / 2)); reise.seil(f, [tuple((f.T @ np.array((-0.215, -0.20, 0.50, 1.0)))[:3]), tuple((f.T @ np.array((-0.215, -0.16, 0.56, 1.0)))[:3])], 0.02, reise.HANF, 0.55)
    return f

def tuergruppe(lay, mode, ph=0.0, wenzl=False, strick=False):
    """Vier Mann in der offenen Schiebetuer eines Gueterwagens (Wagen lokal x = 0..LG, Tuer in der Mitte, Sueden = -y, Wagenboden z = 1,12)."""
    g = Geo(); sing = mode == "sing"
    for i, (x, kind, art) in enumerate(LAY[lay]):
        w = wenzl and kind == "t"; st = strick and kind == "h"; pi_ = ph - 0.45 * x if sing else ph; f = mann(kind, 2 if w else art, mode, pi_, w, st)   # Singen: alle wiegen im selben Liedtakt, je Platz leicht versetzt
        R_ = I.rx(0.075 * math.sin(pi_)) if sing else np.eye(4)                                 # Pruefer-Runde: seitliches Wiegen (+-4 Grad um Fuss bzw. Sitz) – vorher standen die Saenger still
        if kind == "s": I.add(g, f, I.place(x, -1.23, 0.66, -math.pi / 2) @ R_)
        elif st: I.put(g, f, x + 0.10, -1.02, 1.12, 0.0)                                      # der Mann mit dem Strick steht seitlich in der Tuer: Rucksack und Strick im Profil
        else: I.add(g, f, I.place(x, -0.98 if kind == "t" else -0.52, 1.12, -math.pi / 2 + 0.25 * math.sin(art)) @ R_)
    return g

def ferngruppe(lay):
    g = Geo()
    for (x, kind, art) in LAY[lay]: I.put(g, LF.mann(None, gepaeck=False, gewehr=False), x, -1.0 if kind != "h" else -0.55, 1.12, -math.pi / 2)
    return g

def fenstermann(mode, ph, art):
    sing = mode == "sing"; sw = math.sin(ph + art) if sing else 0.0
    if sing and art % 2: f = VK.landser(None, False, False, True, muetze=False, art=art, h=1.70, lean=0.30, arms=((2.3 + 0.10 * math.sin(ph + art), 0.40 + 0.10 * math.sin(ph + art + 1.2)), (0.9, 1.2)), spread=0.12); _kappe(f, f.hands[0])
    else: f = VK.landser(None, False, False, True, art=art, bart="schnauz" if art % 3 == 0 else None, h=1.70, lean=0.30 + 0.03 * sw, turn=0.45 * math.sin(art * 1.9) + 0.1 * sw, arms=((0.75, 1.5), (0.75, 1.5)))
    if mode == "gewehr": reise.gewehr(f, I.tr(0.52, -0.10, 1.32) @ I.ry(-0.06) @ I.sc(1.5, 1.6, 1.6))
    if sing: _mund(f, 0.5 + 0.5 * math.sin(ph * 2 + art * 2.1))
    return reise.gedreht(f, -math.pi / 2)

class Transport:
    WJ = 0; NS = 8; HZ = 0.72                                                   # Wenzls Wagen = erster Gueterwagen; Singen: NS Phasen je Wiegen (fern), nah je Bild neu gebaut
    def __init__(self, R):
        self.R = R; self.m_lok = R.mesh(reise._lok(not drei.LOOK)); self.fw = bahn.Fahrwerk(R) if drei.LOOK else None; self.m_pw = R.mesh(reise._wagen(GRUEN, NAB)); self.m_gw = R.mesh(reise._gwagen(BRAUN)); self._schau = None; self.c = {}; self.tmp = {}
        self.m_dampf = R.dampf(0.87)
        d = Geo(); m = LG / 2; d.box((m - 1.0, 1.42, 1.17), (m + 1.0, 1.44, 3.30), (0.035, 0.03, 0.028)); self.m_dunkel = R.mesh(d)          # dunkle Tueroeffnung der Wagenhuellen am Lechfeld (Ostseite)
        self.fen = [(i, c) for i in range(NPW) for c in range(NAB) if reise._los(i * 4 + c, 3) < 0.62 and (i, c) != SCHAU]
    # ---- Orte im Zugmass
    def tuer_s(self, j=None): return SG + (self.WJ if j is None else j) * TG + LG / 2
    def abteil_s(self): return S0 + SCHAU[0] * TP + (SCHAU[1] + 0.5) * AB
    def _frei(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M)
    def _c(self, key, bau):
        if key not in self.c: self.c[key] = self.R.mesh(bau())
        return self.c[key]

    def bild(self, M0, t=0.0, v=0.0, mode="guck", cam=None, dampf=0.5, rate=7.0, schau=False, teile="lpg", strick=False, nahbau=14.0, hell=0.8, weg=None):
        """M0 = Ort der Lokspitze in der Welt (4x4; reise-Welten: I.tr(xf, y, z)). teile: l = Lok, p = Personenwagen, g = Gueterwagen. mode None = ohne Leute.
        schau: das aufgeschnittene Abteil (nur am Rhein) samt Schreiber. v = Fahrt in m/s (fuer die Rauchfahne), strick: der Mann mit dem Strick in Wenzls Wagen."""
        R = self.R; e = None if cam is None else np.asarray(cam.eye, float); ph0 = 2 * math.pi * self.HZ * t; k0 = int(math.floor(self.HZ * t * self.NS)) % self.NS
        def ab(s):
            if e is None: return 50.0
            p = M0 @ np.array((s, 0.0, 2.0, 1.0)); return float(np.linalg.norm(p[:3] - e))
        if "l" in teile:
            R.draw(self.m_lok, M0)
            if self.fw is not None: self.fw.zeichne(M0, -float(np.asarray(M0)[0, 3]) if weg is None else weg)          # reise-Welten: der Zug faehrt laengs -x, der Ort der Lokspitze ist der Weg
            if dampf > 0: p = M0 @ np.array((1.2, 0.0, 4.1, 1.0)); reise.rauch(R, self.m_dampf, tuple(p[:3]), -v, t, dampf, rate=rate, hell=hell)
        if "p" in teile:
            for i in range(NPW):
                M = M0 @ I.tr(S0 + i * TP, 0, 0)
                if schau and i == SCHAU[0]:
                    if self._schau is None: self._schau = (R.mesh(reise._wagen(GRUEN, NAB, SCHAU[1], (0.56, 0.45, 0.30))), R.mesh(abteil.innen_geo(False)), None)
                    MA = M0 @ I.tr(self.abteil_s(), 0.0, 1.15) @ I.sc(AB / 2.5, 1.0, 1.0); R.draw(self._schau[0], M); R.draw(self._schau[1], MA); self._frei("leute", abteil.leute_geo(t if abs(v) > 0 else None), MA); self._frei("schreiber", abteil.schreiber(t), MA @ I.place(-0.86, -0.30, 0.0, 0.0))
                else: R.draw(self.m_pw, M)
            if mode and ab(S0 + 15.0) < 160.0:
                for (i, c) in self.fen:
                    art = 4 + i * 4 + c; md = "guck" if (mode == "strick") else mode; key = ("fen", art, md, k0 if md == "sing" else 0)
                    R.draw(self._c(key, lambda: fenstermann(md, 2 * math.pi * key[3] / self.NS, art)), M0 @ I.tr(S0 + i * TP + (c + 0.5) * AB, -1.12, 1.0))
        if "g" in teile:
            a_ = min(1.0, abs(v) / 3.5)
            for j in range(NGW):
                s = SG + j * TG; M = M0 @ I.tr(s, 0, 0); R.draw(self.m_gw, M)
                if not mode: continue
                if a_ > 0.0:                                                                    # Pruefer-Runde: die Leute in der Tuer schaukeln und ruetteln gemeinsam mit dem fahrenden Wagen (Rollen um die
                    ro = a_ * (0.038 * math.sin(2 * math.pi * 0.83 * t + 1.7 * j) + 0.015 * math.sin(2 * math.pi * 2.2 * t + 2.9 * j))   # Bodenkante der Tuer, ~2,5 Grad; kleines Stossen nach oben)
                    M = M @ I.tr(0.0, -1.0, 1.12 + a_ * 0.008 * max(0.0, math.sin(2 * math.pi * 1.6 * t + 0.8 * j)) ** 3) @ I.rx(ro) @ I.tr(0.0, 1.0, -1.12)
                d = ab(s + LG / 2); lay = (j * 7) % 3 if j != self.WJ else 0; wz = j == self.WJ; st = strick and wz
                if d > 160.0: R.draw(self._c(("fern", lay), lambda: ferngruppe(lay)), M)
                elif mode == "sing" and d < nahbau: self._frei("g%d" % j, tuergruppe(lay, mode, ph0 + j * 1.3, wz), M)               # nah: je Bild neu, stetig
                elif drei.LOOK and mode in ("guck", "gewehr") and d < nahbau: self._frei("g%d" % j, tuergruppe(lay, mode, 2 * math.pi * 0.11 * t + j * 1.3, wz, st), M)   # Runde 7c: Schauende nah – Koepfe wandern langsam
                else:
                    k = (k0 + j * 3) % self.NS if mode == "sing" else 0
                    R.draw(self._c((lay, mode, k, wz, st), lambda: tuergruppe(lay, mode, 2 * math.pi * k / self.NS + j * 1.3 * 0, wz, st)), M)

    def lechfeld(self, t, bahn_x, y_lok=599.8, y0=400.0, dampf=0.35):
        """Der Zug steht am Gueterbahnhof Lager Lechfeld: Lok im Norden, Personenwagen am Bahnsteig, die 16 Gueterwagen = die abgestellten Wagen des Modells
        (als Huelle 4,5 % breiter und 11 % hoeher ueber den festen Kloetzen, damit nichts deckungsgleich liegt); Ostseite: dunkle Tueroeffnung."""
        R = self.R; M0 = I.tr(bahn_x, y_lok, 0.0) @ I.rz(-math.pi / 2); self.bild(M0, t, 0.0, None, None, dampf, 3.0, teile="lp")
        for j in range(NGW): M = M0 @ I.tr(SG + j * TG, 0, 0); R.draw(self.m_gw, M @ I.sc(1.0, 1.045, 1.11)); R.draw(self.m_dunkel, M)
        return M0
