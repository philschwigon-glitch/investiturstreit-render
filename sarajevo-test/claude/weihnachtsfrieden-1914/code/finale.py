"""finale · Runde 17 (Vorgabe des Nutzers quellen/runde16-finale.md): EINE echte 3D-Welt fuer den Schluss (v_augenblicke, w_kain, x_schluss) statt
Tischmodell, Flussdiagramm, Leuchten und gelber Punkte. Welt = die verschneite Stellung vom 26. 12. (graben.Graben + r_hand_feld, dieselbe wie in
r_hand und x_schluss). Alle Zeiten hier sind CODE-Zeiten der Szenen v/w/x (Film = Code + 44).

Abschnitte (Satzzeiten aus den Dateikoepfen von v/w/x, quellen/wortzeiten-v3-schluss.txt):
 1  v 1800,5–1814,4  ein einzelner Soldat in seiner Bucht, eng an der Brustwehr (Gewehr vor der Brust).
                     1810,5 „do you give in to that feeling“ -> er duckt sich in Deckung und legt das Gewehr an (1809,9–1811,8);
                     1812,2 „or do you decide against it“ -> er setzt ab und legt das Gewehr auf die Sandsaecke (1812,1–1813,8), Haende bleiben liegen.
                     Danach weiche Blende in das Feld voller Holzkreuze (j_rache, unveraendert).
 2  v 1825,2–1837,7 + w 1837,7–1852,6 (EINE Einstellung ueber die Szenengrenze; v und w rechnen dieselbe Funktion): dieselbe Bucht, kalt und eng, vier Mann
                     an der Brustwehr, Gewehre auf den Saecken; ein Unteroffizier hinter ihnen gibt den Befehl (Arm hoch 1831,5), sie legen an und
                     schiessen (Schuesse 1833,1 · 1833,8 · 1834,6 · 1835,3 · 1836,4). „But it works the other way, too“: der Mann vorn nimmt die Wange
                     vom Schaft (1840,6), hebt das Gewehr von den Saecken und stellt es neben sich an die Grabenwand (1844,2–1846,9), legt die Haende auf
                     die Saecke und hebt den Blick ueber die Grabenkante (1847,6–1851,2). Kamera: eine ruhige Fahrt vom Auftritt am Nordende der Bucht
                     bis hinter seine rechte Schulter (Drehung hoechstens ~3,5 Grad/s).
 4  w 1896,0–1914,8  EINE ununterbrochene Fahrt: nah an der Grabenkante (1896,0–1901,7) -> der Pfiff auf zwei Fingern (Hand am Mund 1902,2,
                     Pfiff 1902,4–1903,3) -> die Kamera steigt und zieht zurueck, zwei Maenner im eigenen Draht richten sich auf und gehen durch die
                     Gasse (ab 1903,9 im Bild) -> weiter hinauf in die Totale: Hunderte Soldaten beider Seiten zwischen den Graeben (ab ~1906,5).
 5  x 1954,3–1979,8  weisses Niemandsland von erhoeht, die Kamera steigt langsam; 1956,7 „a step nobody asked you to take“: EINE dunkle Fussspur
                     (einzelne Abdruecke, links/rechts im Wechsel) aus dem deutschen Graben; ab 1959,3 kommen links und rechts weitere Spuren aus beiden
                     Graeben dazu, bis das Feld durchzogen ist (24 Spuren bis ~1977).

ANNAHMEN (historisch korrekt geht vor Bildwunsch; alles Bildsprache fuer den Sprechertext):
 * Die Maenner in 1/2/4 sind namenlose Soldaten des R.I.R. 16 bzw. Sachsen (nicht Wenzl, nicht Zehmisch); Ort und Zeit sind nicht belegt –
   die Welt ist die Stellung vor Messines am Morgen (Frost, duenner Schnee), wie in r_hand/x_schluss.
 * Abschnitt 2: Befehlsgeste und Schussfolge sind gestellt (die Befehle selbst: t_befehle, Sprechertext). Kein Ziel, kein Treffer, kein Blut.
 * Abschnitt 4: Pfiff auf zwei Fingern und zwei Maenner im eigenen Draht folgen m_heiligabend/n_begegnung (Moeckel und Huss, Heiligabend bei
   St. Yvon); hier als Sinnbild am Morgen in derselben Welt – die Kette Pfiff -> zwei -> Hunderte steht im Sprechertext, nicht ihr Ort.
   „Hundreds“ = rund 300 Figuren (Zahl des Sprechers „hundreds“, Verteilung frei), ohne Waffen, in Gruppen zu zweit bis viert.
 * Abschnitt 5: die Spuren sind keine belegten Wege; Abdruck 0,29 x 0,11 m (Stiefel), Schrittlaenge 0,74 m, die Spur waechst schneller als ein
   Mensch geht (Zeitraffer, ~4 m/s), ohne Figur – Bildzeichen fuer „a step nobody asked you to take“.
Technik: Figuren je Bild gebaut, je im eigenen Raum gezeichnet (Kopf im Kopfraum, r_hand.kopfteil), alte Netze freigegeben (_mesh). Abdruecke 6 cm,
Trittband 3 cm ueber dem Boden (Regel: Flaechen >= 3 cm auseinander). Die Menge in 4 ist EIN festes Netz (wirft Schatten)."""
import math
import numpy as np
import drei, innen as I, r_hand_feld, messines as MS, lechfeld as LF, mocap
from drei import Cam, Geo, ramp, ease
from r_hand import U0, V0, kopfteil, wp

ZIELE = ((U0 - 0.2, V0 + 0.4, 1.3), (U0 - 2.0, V0 + 19.0, 3.0))            # wie x_schluss (gleiche Welt, gleiche Trittspuren)
HOLZ, STAHL = (0.28, 0.18, 0.10), (0.10, 0.10, 0.11)
KHAKI = (0.46, 0.40, 0.26)


def sm(t, a, b): return ramp(t, a, b)
def lerp(a, b, w): return tuple(float(x + (y - x) * w) for x, y in zip(a, b))
def pfad(keys, t):
    """keys [(t, wert-tupel)] -> weich (ease) zwischen den Stuetzstellen, haelt an den Enden."""
    if t <= keys[0][0]: return tuple(keys[0][1])
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1: return lerp(a, b, ease((t - t0) / (t1 - t0)))
    return tuple(keys[-1][1])
def sonne(az, el):
    a, e = math.radians(az), math.radians(el); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))


def gewehr98(hr_, hl, lang=1.25):
    """Gewehr 98 durch zwei Griffpunkte (rechte Hand am Kolbenhals, linke am Vorderschaft) -> (Geo, Kolbenende, Muendung). Wie gheluvelt.gewehr98."""
    hl = np.asarray(hl, float); hr_ = np.asarray(hr_, float); d = hl - hr_; d /= np.linalg.norm(d); a = hr_ - d * 0.34; b = a + d * lang; w = Geo()
    up = np.array((0.0, 0.0, 1.0)) - d * d[2]; up /= max(1e-6, np.linalg.norm(up))
    I.limb(w, a, a + d * 0.30, 0.032, 0.023, HOLZ, 8); I.limb(w, a + d * 0.28, a + d * (lang - 0.30), 0.021, 0.017, HOLZ, 8)
    I.limb(w, a + d * (lang - 0.34), b, 0.011, 0.010, STAHL, 6); I.limb(w, a + d * 0.36 + up * 0.01, a + d * 0.36 + up * 0.01 + np.cross(d, up) * 0.06, 0.008, 0.008, STAHL, 5)
    I.limb(w, a + d * 0.40, a + d * 0.40 - up * 0.055, 0.016, 0.014, STAHL, 6)                                      # Kastenmagazin
    return w, a, b


class Welt:
    """Die Stellung vom 26. 12. (wie r_hand/x_schluss) + Figuren dieses Schlusses. R: Renderer, F: front.Front (fuer das Gelaende)."""
    def __init__(self, R, F, G=None):
        self.R, self.F = R, F; self.G = G if G is not None else r_hand_feld.graben_r(R, F, ZIELE); self._dyn = {}; self._sonne_key = None
        self.x0, self.y0 = F.x0, F.y0
        d = np.frombuffer(R._vbo[id(self.G.m_ausbau[0])].read(), np.float32).reshape(-1, 10); self._aus = d[:, :3].astype(float)   # Sandsaecke/Pfosten (fuer Auflagehoehen)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.55), 1.0, 12, 8); self.m_blitz = R.mesh(g)
        self.m_rauch = R.dampf(0.80)
        self.bucht = Bucht(self); self.kette = None; self.spuren = None

    # ------------------------------------------------------------------------------------------- Hilfen
    def W(self, u, v, dz=0.0): return np.array((self.x0 + u, self.y0 + v, self.G.z(u, v) + dz))
    def oben(self, x, y, r=0.18):
        """Hoechster Punkt des Ausbaus (Saecke mit Schneehaube) um (x, y) – Weltkoordinaten."""
        A = self._aus; k = (np.abs(A[:, 0] - x) < r) & (np.abs(A[:, 1] - y) < r)
        return float(A[k, 2].max()) if k.any() else float(self.F.h(x, y))
    def _mesh(self, name, geo):
        R = self.R; alt = self._dyn.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
            R._vergiss(id(alt[0]))
        m = R.mesh(geo); self._dyn[name] = m; return m
    def figur(self, name, f, M, alpha=1.0):
        """Figur im eigenen Raum zeichnen, Kopf im Kopfraum (gegen Flimmern des Stoffrauschens). Ohne Kopf (Geraet): ein Netz."""
        if not hasattr(f, "Hd"): self.R.draw(self._mesh(name, f), M, alpha=alpha); return
        for j, (d, Mx) in enumerate(kopfteil(f, M)):
            if len(d): self.R.draw(self._mesh("%s_%d" % (name, j), d), Mx, alpha=alpha)
    def ao(self, cam):
        if drei.LOOK:
            R = self.R; nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_
            R.ao_rad = float(np.clip(0.22 * cam.dist, 0.05, 0.9))

    # ------------------------------------------------------------------------------------------- Licht
    def licht(self, kalt=0.0, warm=0.0):
        """Morgen Ende Dezember: Sonne im Suedosten, 7 Grad hoch (wie x_schluss). kalt 0..1 = blasser, grauer Frosttag (Abschnitte 1/2);
        warm 0..1 = die Sonne wird waermer (Abschnitte 4/5). Richtung bleibt fest (Schattenkarte nie umschalten)."""
        k = 1.0 + 0.18 * warm; sc = np.array((1.45 * k, 0.92 * k + 0.05 * warm, 0.58 * k)); sk = np.array((0.33 + 0.05 * warm, 0.37 + 0.04 * warm, 0.52))
        fo = np.array((0.82 + 0.06 * warm, 0.72 + 0.06 * warm, 0.70)); ze = np.array((0.36 + 0.04 * warm, 0.46 + 0.04 * warm, 0.72))
        sc = sc * (1 - kalt) + np.array((0.86, 0.90, 1.00)) * kalt; sk = sk * (1 - kalt) + np.array((0.40, 0.45, 0.56)) * kalt
        fo = fo * (1 - kalt) + np.array((0.74, 0.77, 0.82)) * kalt; ze = ze * (1 - kalt) + np.array((0.42, 0.48, 0.60)) * kalt
        self.R.env = dict(sunDir=sonne(127.0, 7.0), sunCol=tuple(sc), skyCol=tuple(sk), gndCol=(0.30, 0.29, 0.34), fogCol=tuple(fo), zenith=tuple(ze), stars=0.0); self.R.lights = []

    def bild(self, cam, ta, figs=(), schatten=(), center=None, radius=40.0, kalt=0.0, warm=0.0, nebel=1.0, leute=True, spuren=True, leben=True, extra=None, menge=None):
        """Welt + Figuren zeichnen (ohne R.end). figs: [(name, Geo, M)]; schatten: Geo in Weltkoordinaten (nur Schattenkarte); extra(R): danach zeichnen."""
        R, G, F = self.R, self.G, self.F; self.licht(kalt, warm); self.ao(cam)
        fest = [G.m_band, G.m_feld, G.m_ausbau, G.m_feld2_r] + ([G.m_leute] if leute else []) + ([menge] if menge is not None else [])
        dyn = self._mesh("schatten", schatten) if schatten is not None and len(schatten.data()) else None
        c = tuple(cam.target) if center is None else tuple(center)
        R.sonne(fest + ([dyn] if dyn is not None else []), center=c, radius=radius, soft=0.12 if radius < 60 else 0.25)
        R.shadow(None); R.begin(cam, fog=nebel * 0.9 / max(cam.dist * 9.0, 260.0)); e = np.array(cam.eye, float)
        R.draw(G.m_wolken, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.50, lit=0.0, tint=(1.0, 0.90 - 0.04 * kalt, 0.84, 0.5), depth_write=False)
        R.draw(G.m_um, lit=0.6); R.draw(F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(F.m_baum); R.draw(G.m_feld, lit=0.6); R.draw(G.m_band, lit=0.6); R.draw(G.m_ausbau); R.draw(G.m_feld2_r)
        if leute: R.draw(G.m_leute)
        if spuren: R.draw(G.m_spuren, lit=0.6)
        if menge is not None: R.draw(menge)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
        if a > 0.01: R.line(G.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
        if leben: G.leben(cam, ta)
        for (nm, f, M) in figs: self.figur(nm, f, M)
        if extra is not None: extra(R)

    def atem(self, p, ang, t, k=0.0, a=1.0):
        """Atemwolke in der Frostluft vor dem Mund (p = Kopfmitte, ang = Blickrichtung)."""
        u = ((t + 1.3 * k) % 3.6) / 3.6
        if u < 0.5:
            q = u / 0.5; self.R.draw(self.G.m_hauch, I.place(p[0] + (0.14 + 0.30 * q) * math.cos(ang), p[1] + (0.14 + 0.30 * q) * math.sin(ang), p[2] - 0.05 + 0.10 * q, 0.0, 0.035 + 0.10 * q),
                                     alpha=0.20 * a * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)


# =============================================================================================================================================
# Abschnitte 1 und 2: die Bucht
# Gerade Bucht des deutschen Grabens zwischen v = -86,8 und -80,2 (keine Posten aus graben.m_leute: die stehen nur bei |v| < 64).
VB = (-81.6, -82.9, -84.2, -85.5)                                        # der Mann (vorn, Abschnitt 1 allein) und seine drei Nachbarn (Abschnitt 2)
V_UO = -83.4                                                              # Unteroffizier hinter ihnen auf der Grabensohle
SCHUSS = ((1, 1833.1), (2, 1833.8), (3, 1834.6), (0, 1835.3), (1, 1836.4))   # (Mann, Zeit) – fuer den Ton
ANLEG = (1831.9, 1832.15, 1832.4, 1832.7)                                 # Beginn des Anlegens je Mann (0,8 s)
ARTEN = (44, 45, 46, 47)


class Bucht:
    def __init__(self, W):
        self.W = W; G = W.G; self.P = []
        for k, v in enumerate(VB):
            u = float(G.uc(v)) - 0.78; z = G.z(float(G.uc(v)) - 0.56, v); M = I.place(W.x0 + u, W.y0 + v, z, math.pi)    # vorn auf dem Auftritt (Saecke in Reichweite), Blick nach Westen (+x der Figur)
            loc = lambda p, M=M: (np.linalg.inv(M) @ np.append(p, 1.0))[:3]
            # Oberkante der vorderen Sackreihe vor dem Mann (lokal): Auflage fuer das Gewehr
            q = [loc(np.array((W.x0 + float(G.uc(v + dy)) - 1.42, W.y0 + v + dy, W.oben(W.x0 + float(G.uc(v + dy)) - 1.42, W.y0 + v + dy)))) for dy in (-0.25, 0.0, 0.25)]
            top = max(p[2] for p in q); xs = float(np.mean([p[0] for p in q])); dz = max(0.0, top - 1.24)
            if dz > 0: M = I.place(W.x0 + u, W.y0 + v, z + dz, math.pi); top -= dz                      # Saecke hier hoeher: er steht auf einer Munitionskiste
            self.P.append(dict(v=v, u=u, z=z, M=M, top=top, xs=xs, dz=dz, h=(1.76, 1.72, 1.79, 1.74)[k]))
        self.kisten = Geo()                                                                                    # Munitionskisten unter den Fuessen (nur wo dz > 0)
        for p in self.P:
            if p["dz"] > 0.02:
                kk = Geo(); kk.box((-0.22, -0.30, -p["dz"] - 0.05), (0.20, 0.30, -0.03), (0.33, 0.25, 0.15)); I.add(self.kisten, kk, p["M"])
        u = float(G.uc(V_UO)) + 0.25; self.M_uo = I.place(W.x0 + u, W.y0 + V_UO, G.z(u, V_UO), math.pi + 0.35)

    # --- Haltungen (Figurkoordinaten, Fuesse auf dem Auftritt, +x = Westen) ---------------------------------------------------------------
    def ruhe(self, p):
        """Gewehr liegt auf den Saecken, beide Haende daran (Abschnitt 2, vor dem Befehl)."""
        t = p["top"] + 0.045; return dict(hr=(0.30, -0.13, t + 0.02), hl=(p["xs"] - 0.06, -0.06, t), lean=0.14, nod=0.10)
    def ziel(self, p):
        """Im Anschlag: Kolben an der Schulter, Wange am Schaft, der Vorderschaft liegt auf den Saecken."""
        t = p["top"] + 0.045; return dict(hr=(0.34, -0.15, t + 0.05), hl=(p["xs"] - 0.04, -0.09, t + 0.01), lean=0.20, nod=0.26, turn=-0.08)
    def vor_brust(self, p):
        """Abschnitt 1: steht eng an der Brustwehr, das Gewehr schraeg vor der Brust (Muendung nach oben links)."""
        return dict(hr=(0.24, -0.10, 1.02), hl=(0.30, 0.10, 1.30), lean=0.04, nod=0.22)

    def haltung(self, k, ta, abschnitt):
        """-> (kw fuer die Figur, Griffpunkte (hr, hl) oder None, Gewehrlage frei (hr, hl) wenn nicht in der Hand, rueck in m)."""
        p = self.P[k]; R0, Z0 = self.ruhe(p), self.ziel(p)
        def misch(A, B, w): return {key: (lerp(A[key], B[key], w) if isinstance(A[key], tuple) else A.get(key, 0.0) + (B.get(key, 0.0) - A.get(key, 0.0)) * w) for key in set(A) | set(B)} if True else None
        def norm(D):
            for key in ("lean", "nod", "turn"): D.setdefault(key, 0.0)
            return D
        R0, Z0 = norm(dict(R0)), norm(dict(Z0)); atm = 0.010 * math.sin(2 * math.pi * ta / (3.9 + 0.3 * k) + k)
        if abschnitt == 1:                                                                                   # nur der Mann (k = 0)
            B0 = norm(self.vor_brust(p)); t = p["top"] + 0.045
            duck = norm(dict(hr=(0.30, -0.12, 0.80), hl=(0.38, 0.06, 1.00), lean=0.62, nod=0.45, turn=0.10))              # in Deckung, Kopf unter der Kante
            heben = norm(dict(hr=(0.26, -0.05, t + 0.10), hl=(0.42, -0.30, t + 0.12), lean=0.12, nod=0.10))               # Gewehr von den Saecken gehoben, quer
            lege = norm(dict(hr=(p["xs"] - 0.02, 0.22, t), hl=(p["xs"] - 0.02, -0.23, t), lean=0.30, nod=0.30))           # quer auf den Saecken (Muendung nach Sueden)
            ruh = norm(dict(hr=(p["xs"] - 0.16, 0.30, t + 0.005), hl=(p["xs"] - 0.16, -0.32, t + 0.005), lean=0.24, nod=0.36))   # Haende liegen auf den Saecken, Kopf gesenkt
            S = [(1800.0, B0), (1804.4, B0), (1805.6, dict(B0, nod=0.08, turn=0.12)), (1807.6, dict(B0, nod=0.12, turn=0.10)), (1809.0, dict(B0, nod=0.24, turn=0.0)),
                 (1809.9, B0), (1810.6, duck), (1811.0, duck), (1811.8, Z0), (1812.15, Z0), (1812.7, dict(Z0, nod=0.02, lean=0.12)), (1813.15, heben), (1813.75, lege), (1813.95, lege), (1814.6, ruh)]
            D = S[-1][1]
            for (t0, A), (t1, B) in zip(S, S[1:]):
                if ta < t1: D = misch(norm(dict(A)), norm(dict(B)), ease((ta - t0) / (t1 - t0)) if ta > t0 else 0.0); break
            frei = None
            if ta >= 1813.95: frei = (lege["hr"], lege["hl"]); hand = False
            else: hand = True
            D["lean"] += 0.5 * atm; D["nod"] += atm
            return D, hand, frei, 0.0
        # Abschnitt 2 (v 1825,2–1837,7 und w 1837,7–1852,6)
        t0 = ANLEG[k]; w = sm(ta, t0, t0 + 0.8); D = misch(R0, Z0, w); rueck = 0.0
        for (kk, ts) in SCHUSS:
            if kk == k and ts - 0.05 < ta < ts + 0.6: x = (ta - ts) / 0.6; rueck = 0.035 * math.exp(-x * 5.0) * min(1.0, (ta - ts + 0.05) / 0.05)
        D["lean"] += 0.5 * atm - 2.0 * rueck; D["nod"] += atm
        if k == 0 and ta > 1840.0:                                                                           # der Mann vorn: die andere Richtung
            t = p["top"] + 0.045; ab = dict(Z0, nod=0.02, lean=0.12)
            hoch = norm(dict(hr=(0.30, -0.05, t + 0.12), hl=(0.40, 0.18, t + 0.30), lean=0.08, nod=0.14, turn=0.25))          # vom Sack gehoben, aufrecht
            stell = norm(dict(hr=(0.28, 0.36, 0.62), hl=(0.36, 0.42, 1.02), lean=0.10, nod=0.30, turn=0.45))                  # neben sich an die Wand gestellt
            los = norm(dict(hr=(0.30, -0.12, 0.98), hl=(0.38, 0.30, 1.05), lean=0.06, nod=0.38, turn=0.20))
            sack = norm(dict(hr=(p["xs"] - 0.20, -0.22, t + 0.0), hl=(p["xs"] - 0.20, 0.20, t + 0.0), lean=0.18, nod=0.42, turn=0.0))   # Haende auf den Saecken, Kopf noch gesenkt
            blick = norm(dict(sack, nod=-0.06, lean=0.24))                                                                     # hebt den Blick ueber die Kante
            S = [(1840.0, Z0), (1840.6, Z0), (1841.6, ab), (1844.2, ab), (1845.0, hoch), (1846.1, stell), (1846.9, stell), (1847.6, los), (1848.6, sack), (1849.4, sack), (1851.2, blick)]
            D = S[-1][1]
            for (a0, A), (a1, B) in zip(S, S[1:]):
                if ta < a1: D = misch(norm(dict(A)), norm(dict(B)), ease((ta - a0) / (a1 - a0)) if ta > a0 else 0.0); break
            D = dict(D); D["lean"] += 0.5 * atm; D["nod"] += atm
            if ta >= 1846.9: return D, False, (stell["hr"], stell["hl"]), 0.0
        return D, True, None, rueck

    def figuren(self, ta, abschnitt):
        """-> (figs [(name, Geo, M)], Schatten-Geo, Muendungen [(k, Punkt Welt, Richtung)], Koepfe [(p, ang)])."""
        figs = []; sch = Geo(); mund = []; koepfe = []
        ks = (0,) if abschnitt == 1 else range(len(VB))
        for k in ks:
            p = self.P[k]; D, hand, frei, rueck = self.haltung(k, ta, abschnitt)
            q = lambda x: tuple(round(float(c), 3) for c in x)
            kw = dict(lean=round(D["lean"], 3), nod=round(D["nod"], 3), turn=round(D.get("turn", 0.0), 3))
            hr, hl = np.array(D["hr"]) + (-rueck, 0, 0), np.array(D["hl"]) + (-rueck, 0, 0)
            f = MS.landser(None, rucksack=False, nah=True, art=ARTEN[k], h=p["h"], reach=(q(hl), q(hr)), pole=((0.3, 0.9, -0.6), (-0.4, -0.9, -0.7)), **kw)
            M = p["M"]
            if hand: gw, a, b = gewehr98(f.hands[1], f.hands[0])
            else: gw, a, b = gewehr98(frei[0], frei[1])
            I.add(f, gw); I.add(sch, f, M); figs.append(("bucht%d" % k, f, M)); mund.append((k, wp(M, b), wp(M, b) - wp(M, a)))
            koepfe.append((wp(M, f.Hd[:3, 3]), math.pi))
        if abschnitt == 2 and len(self.kisten.data()): figs.append(("kisten", self.kisten, np.eye(4))); I.add(sch, self.kisten)
        if abschnitt == 2:                                                                                   # der Unteroffizier: Arm hoch -> Befehl, dann sieht er die Reihe entlang
            arm = sm(ta, 1831.4, 1831.9) * (1 - sm(ta, 1832.9, 1833.6)); ruf = sm(ta, 1831.3, 1831.8) * (1 - sm(ta, 1832.6, 1833.2))
            rh = lerp((0.06, -0.22, 0.86), (0.18, -0.30, 1.92), arm); lh = (0.08, 0.22, 0.86)
            f = MS.landser(None, rucksack=False, nah=True, art=49, h=1.78, reach=(lh, tuple(round(c, 3) for c in rh)), lean=0.0, nod=round(-0.04 - 0.08 * ruf, 3), turn=round(0.15 * math.sin(0.3 * ta) - 0.2 * ruf, 3), bart="schnauz")
            I.add(sch, f, self.M_uo); figs.append(("uo", f, self.M_uo)); koepfe.append((wp(self.M_uo, f.Hd[:3, 3]), math.pi + 0.35))
        return figs, sch, mund, koepfe

    # --- Kameras ---------------------------------------------------------------------------------------------------------------------------
    def cam1(self, ta):
        """Abschnitt 1: auf dem Auftritt nordoestlich des Mannes, Blick schraeg auf ihn und die Saecke; sehr langsam naeher, am Ende leicht hoeher."""
        p = self.P[0]; M = p["M"]; tg0 = wp(M, (0.35, 0.0, 1.30)); tg1 = wp(M, (0.50, -0.05, 1.22))
        u = ease(ramp(ta, 1800.0, 1815.0)); tg = tg0 + (tg1 - tg0) * u
        return Cam(tuple(tg), 2.45 - 0.40 * u, 168.0 + 8.0 * u, 5.0 + 4.0 * u, 36.0)
    def cam2(self, ta):
        """Abschnitt 2 (v und w): vom Nordende der Bucht ueber die Reihe -> hinter die rechte Schulter des Mannes, Blick nach Westen ueber die Kante."""
        M = self.P[0]["M"]; A = wp(self.P[2]["M"], (0.30, 0.0, 1.30)); B = wp(M, (0.45, 0.0, 1.38)); C = wp(M, (2.6, 0.05, 1.55))
        K = [(1824.6, (*A, 4.6, 192.0, 6.0)), (1830.0, (*(A + (B - A) * 0.30), 4.0, 197.0, 5.5)), (1837.7, (*(A + (B - A) * 0.72), 3.0, 212.0, 5.5)),
             (1844.0, (*B, 2.1, 232.0, 6.0)), (1849.0, (*(B + (C - B) * 0.45), 2.5, 252.0, 6.0)), (1853.2, (*C, 3.4, 262.0, 5.0))]
        return fahrt(K, ta, 36.0)

    def bild1(self, ta):
        W = self.W; cam = self.cam1(ta); figs, sch, mund, koepfe = self.figuren(ta, 1)
        def extra(R):
            for (p, ang) in koepfe: W.atem(p, ang, ta, 0.0, 0.9)
        W.bild(cam, ta, figs, sch, center=wp(self.P[0]["M"], (0, 0, 1)), radius=28.0, kalt=0.85, leute=True, spuren=False, extra=extra)
        return cam

    def bild2(self, ta):
        W = self.W; R = W.R; cam = self.cam2(ta); figs, sch, mund, koepfe = self.figuren(ta, 2)
        def extra(R):
            for i, (p, ang) in enumerate(koepfe): W.atem(p, ang, ta, i, 0.9)
            for (k, ts) in SCHUSS:
                if ts - 0.02 < ta < ts + 2.2:
                    _k, b, d = mund[k]; d = d / np.linalg.norm(d); x = ta - ts
                    if x < 0.07: R.draw(W.m_blitz, I.place(*(b + d * 0.08), 0.0, 0.07), emis=2.2, lit=0.0, alpha=0.85)            # Muendungsfeuer, 2 Bilder
                    for j in range(3):                                                                                              # Pulverrauch, verweht nach Nordwest
                        xx = x - 0.08 * j
                        if xx <= 0: continue
                        q = b + d * (0.25 + 0.5 * (1 - math.exp(-xx * 3.0))) + np.array((-0.25 * xx, 0.18 * xx, 0.10 * xx + 0.03 * j))
                        R.draw(W.m_rauch, I.place(*q, 0.0, 0.08 + 0.16 * min(1.0, xx) + 0.05 * j), alpha=0.30 * (1 - min(1.0, xx / 2.2)) * min(1.0, xx / 0.1), lit=0.7, depth_write=False)
        W.bild(cam, ta, figs, sch, center=wp(self.P[1]["M"], (0, 0, 1)), radius=28.0, kalt=1.0, leute=True, spuren=False, extra=extra)
        return cam


def fahrt(K, t, fov=38.0):
    """Kamerafahrt durch Schluesselbilder (t, (x, y, z, abstand, az, el)) – monoton (PCHIP) in jeder Groesse, Abstand logarithmisch: kein Ueberschwingen."""
    from scipy.interpolate import PchipInterpolator
    T = np.array([k[0] for k in K], float); V = np.array([list(k[1]) for k in K], float); V[:, 3] = np.log(V[:, 3])
    v = PchipInterpolator(T, V, axis=0, extrapolate=False)(float(np.clip(t, T[0], T[-1])))
    return Cam(tuple(v[:3]), math.exp(v[3]), float(v[4]), float(v[5]), fov)


# =============================================================================================================================================
# Abschnitt 4: Pfiff -> zwei im Draht -> Hunderte auf dem Feld
V_PF = -11.2                                                              # Bucht des Pfeifers (gerade Bucht 0,5+22*(-1+0,03 … 0,33)); Posten aus m_leute werden geprueft
V_GA = -6.5                                                               # Gasse im Draht (graben.GASSEN), durch die die zwei gehen
T_PF = (1901.9, 1902.4, 1903.3, 1903.9)                                   # Hand zum Mund, Pfiff, Pfiff Ende, Hand ab
T_ZW = 1903.6                                                             # die zwei im Draht: richten sich auf (1903,6–1904,8), gehen ab 1904,8 nach Westen


class Kette:
    def __init__(self, W):
        self.W = W; G = W.G; R = W.R
        u = float(G.uc(V_PF)) - 0.56; self.M_pf = I.place(W.x0 + u, W.y0 + V_PF, G.z(u, V_PF), math.pi - 0.15)
        # die zwei: in der Gasse zwischen der 2. und 3. Drahtreihe (16 m vor dem Graben), knien -> stehen -> gehen nach Westen
        self.zwei = []
        for j, (dv, du) in enumerate(((-0.55, 0.0), (0.60, -0.9))):
            v = V_GA + dv; u0 = float(G.uc(v)) - 15.5 + du; self.zwei.append((u0, v, 52 + j, (1.73, 1.78)[j]))
        self.schritt = mocap.weg("gehen", 1.0); self._gang = {}
        self.menge = R.mesh(self._menge()); R._korn.discard(id(self.menge[0]))

    def _menge(self):
        """Rund 300 Mann zwischen den Graeben, nordwestlich der Gasse; Gruppen zu zweit bis viert (deutsch/britisch gemischt), ohne Waffen. EIN Netz."""
        W = self.W; G = W.G; r = np.random.default_rng(1914); g = Geo(); orte = []; n = 0; self.anzahl = 0
        de = [LF.mann(None, gepaeck=False, gewehr=False, haar=(0.22, 0.17, 0.12)) for _ in range(2)]
        br = [MS.brite(None, gepaeck=False, gewehr=False) for _ in range(2)]
        krat = [(a, c, w + 1.2) for a, c, w in G.krater]
        while self.anzahl < 300 and n < 20000:
            n += 1; v = r.uniform(V_GA + 9.0, V_GA + 150.0); u = r.uniform(float(G.ub(v)) + 24.0, float(G.uc(v)) - 44.0)
            if any(math.hypot(u - a, v - c) < w for a, c, w in krat) or any(math.hypot(u - a, v - b) < 3.2 for a, b in orte): continue
            if math.hypot(u - (U0 - 1.0), v - (V0 + 10.0)) < 16.0: continue                                     # um die Ruine/den Baum aus r_hand frei lassen
            orte.append((u, v)); m = int(r.choice((2, 2, 3, 3, 4))); w0 = r.uniform(0, 2 * math.pi); rad = (0.48, 0.62, 0.72)[m - 2]
            for i in range(m):
                a = w0 + 2 * math.pi * i / m + r.uniform(-0.25, 0.25); x, y = u + rad * math.cos(a), v + rad * math.sin(a)
                f = (de if (i + len(orte)) % 2 else br)[int(r.integers(2))]
                I.add(g, f, I.place(W.x0 + x, W.y0 + y, G.z(x, y), a + math.pi + r.uniform(-0.3, 0.3)) @ I.sc(*(r.uniform(0.96, 1.04),) * 3)); self.anzahl += 1
        return g

    def pfeifer(self, ta):
        a = sm(ta, T_PF[0], T_PF[1]) * (1 - sm(ta, T_PF[2], T_PF[3]))
        rh = lerp((0.42, -0.20, 1.22), (0.15, -0.03, 1.545), a); lh = (0.44, 0.24, 1.22)                  # rechte Hand: zwei Finger an den Mund; linke auf der Brustwehr
        f = MS.landser(None, rucksack=False, nah=True, art=50, h=1.75, reach=(lh, tuple(round(c, 3) for c in rh)), lean=round(0.10 - 0.04 * a, 3), nod=round(0.02 - 0.10 * a, 3), turn=round(0.06 * math.sin(0.4 * ta), 3))
        if a > 0.6: f.sphere(tuple(np.array(rh) + (0.02, 0.0, 0.0)), 0.012, I.SKIN)                       # zwei Finger
        return f

    def zwei_fig(self, j, ta):
        u0, v, art, h = self.zwei[j]; t0 = T_ZW + 0.35 * j; st = sm(ta, t0, t0 + 1.2); G = self.W.G
        tw = ta - (t0 + 1.2); d = 0.0 if tw <= 0 else (1.15 * tw * tw / 1.6 if tw < 0.8 else 1.15 * (tw - 0.4))                    # weich anfahren, dann 1,15 m/s
        if d > 0.0:
            ph = (d / self.schritt) % 1.0; i = int(round(ph * 24)) % 24; key = (j, i)
            if key not in self._gang: self._gang[key] = MS.landser(None, rucksack=False, nah=True, art=art, h=h, walk=i / 24.0, nod=0.04)
            f = self._gang[key]; u = u0 - d
        else:
            k_ = round(st, 2); key = (j, "st", k_)
            f = MS.landser(None, rucksack=False, nah=True, art=art, h=h, lean=round(0.55 * (1 - st), 3), nod=round(0.25 * (1 - st), 3), reach=(None, None) if st > 0.5 else ((0.45, 0.25, 0.55 + 0.6 * st), (0.45, -0.25, 0.55 + 0.6 * st)))
            u = u0
        zz = G.z(u, v) - 0.30 * (1 - st) * (d <= 0.0)
        return f, I.place(self.W.x0 + u, self.W.y0 + v, zz, math.pi + 0.08 * (j - 0.5))

    def cam(self, ta):
        W = self.W; G = W.G; P = wp(self.M_pf, (0.0, 0.0, 1.50)); ga = W.W(float(G.uc(V_GA)) - 16.0, V_GA, 1.0); mi = W.W(-78.0, V_GA + 70.0, 0.0)
        K = [(1895.4, (*(P + (-0.2, 0.0, -0.15)), 3.6, 32.0, 4.0)), (1899.0, (*(P + (-0.1, 0.0, -0.05)), 3.3, 28.0, 4.5)), (1902.3, (*P, 3.0, 22.0, 5.0)),
             (1904.2, (*W.W(-4.0, -10.5, 1.4), 7.0, 15.0, 8.0)), (1905.7, (*W.W(-8.0, -8.0, 1.0), 20.0, 8.0, 12.0)), (1907.6, (*W.W(-30.0, 18.0, 0.5), 55.0, 1.0, 18.0)),
             (1910.8, (*W.W(-62.0, 45.0, 0.0), 120.0, -5.0, 25.0)), (1915.2, (*W.W(-82.0, 60.0, 0.0), 175.0, -8.0, 28.0))]
        return fahrt(K, ta, 38.0)

    def bild(self, ta):
        W = self.W; cam = self.cam(ta); f = self.pfeifer(ta); figs = [("pfeifer", f, self.M_pf)]; sch = Geo(); I.add(sch, f, self.M_pf)
        koepfe = [(wp(self.M_pf, f.Hd[:3, 3]), math.pi - 0.15)]
        for j in range(2):
            fz, Mz = self.zwei_fig(j, ta); figs.append(("zwei%d" % j, fz, Mz)); I.add(sch, fz, Mz); koepfe.append((wp(Mz, fz.Hd[:3, 3]), math.pi))
        warm = 0.35 + 0.65 * ramp(ta, 1896.0, 1914.8)
        def extra(R):
            for i, (p, ang) in enumerate(koepfe): W.atem(p, ang, ta, i, 1.0 - ramp(cam.dist, 20.0, 40.0))
        W.bild(cam, ta, figs, sch, center=W.W(-60.0, V_GA + 40.0), radius=150.0, warm=warm, leute=True, spuren=True, extra=extra, menge=self.menge)
        return cam


# =============================================================================================================================================
# Abschnitt 5: Spuren im Schnee
T_SP1 = 1956.73                                                           # „a step nobody asked you to take“: die erste Spur beginnt
TEMPO_SP = 4.0                                                            # m/s, mit der eine Spur waechst (Zeitraffer)


class Spuren:
    def __init__(self, W):
        self.W = W; G = W.G; R = W.R; r = np.random.default_rng(2612)
        krat = [(a, c, w + 1.0) for a, c, w in G.krater]
        # (Seite, v am Graben, Ziel u, Ziel v, Startzeit): zuerst EINE deutsche Spur, dann wechselnd links/rechts aus beiden Graeben
        plan = [("d", 26.0, -96.0, 34.0, T_SP1)]
        zeiten = [1959.4, 1960.6, 1961.6, 1962.5, 1963.3, 1964.0, 1964.7, 1965.4, 1966.0, 1966.6, 1967.2, 1967.8, 1968.4, 1969.0, 1969.6, 1970.2, 1970.8, 1971.4, 1972.0, 1972.6, 1973.2, 1973.8, 1974.4]
        vd = [10.0, 46.0, -6.0, 62.0, 34.0, -20.0, 78.0, 18.0, -34.0, 54.0, 92.0, 4.0, 70.0, -46.0, 40.0, 106.0, -12.0, 84.0, 24.0, 58.0, -28.0, 98.0, 2.0]
        for i, (t0, v) in enumerate(zip(zeiten, vd)):
            s = "b" if i % 2 == 0 else "d"; vz = v + r.uniform(-14, 14); uz = r.uniform(-118.0, -76.0)
            plan.append((s, v + r.uniform(-3, 3), uz, vz, t0))
        self.spuren = []
        for (s, v, uz, vz, t0) in plan:
            us = (float(G.uc(v)) - 2.3) if s == "d" else (float(G.ub(v)) + 2.4)
            L = math.hypot(uz - us, vz - v); n = int(L / 0.37); p1, p2 = r.uniform(0, 6.28), r.uniform(0, 6.28); A1, A2 = r.uniform(1.0, 3.0), r.uniform(0.3, 0.8)
            nx, ny = -(vz - v) / L, (uz - us) / L; P = []
            for i in range(n + 1):
                a = i / n; e = math.sin(math.pi * a) ** 0.7; q = (A1 * math.sin(a * 3.3 + p1) + A2 * math.sin(a * 11.0 + p2)) * e
                u, vv = us + (uz - us) * a + nx * q, v + (vz - v) * a + ny * q
                for (ka, kc, kw) in krat:                                                                     # um Trichter herum
                    dd = math.hypot(u - ka, vv - kc)
                    if dd < kw: u, vv = ka + (u - ka) / max(dd, 1e-3) * kw, kc + (vv - kc) / max(dd, 1e-3) * kw
                P.append((u, vv))
            P = np.array(P); seg = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); S = np.arange(0.2, seg[-1], 0.37)    # 0,74 m Schritt, Abdruck alle 0,37 m (links/rechts)
            Q = np.stack([np.interp(S, seg, P[:, 0]), np.interp(S, seg, P[:, 1])], 1); dQ = np.gradient(Q, axis=0); ang = np.arctan2(dQ[:, 1], dQ[:, 0])
            self.spuren.append(dict(t0=t0, Q=Q, ang=ang, S=S))
        self.m_abd, self.m_band, self.nv = [], [], []
        for sp in self.spuren:
            ga, gb = Geo(), Geo(); Q, ang = sp["Q"], sp["ang"]
            for i, ((u, v), w) in enumerate(zip(Q, ang)):
                sd = 1 if i % 2 else -1; c, s_ = math.cos(w), math.sin(w); u2, v2 = u - s_ * 0.11 * sd, v + c * 0.11 * sd; w2 = w + 0.10 * sd   # Fussspitze leicht nach aussen
                self._abdruck(ga, u2, v2, w2, r)
            n = len(Q); L_ = []; Rr = []
            for i in range(n):
                u, v = Q[i]; w = ang[i]; c, s_ = math.cos(w), math.sin(w); L_.append(W.W(u - s_ * 0.30, v + c * 0.30, 0.03)); Rr.append(W.W(u + s_ * 0.30, v - c * 0.30, 0.03))
            T = []
            for i in range(n - 1): T += [[L_[i], Rr[i], Rr[i + 1]], [L_[i], Rr[i + 1], L_[i + 1]]]
            if T: gb.tris(np.array(T), (0.66, 0.66, 0.68))
            self.m_abd.append(R.mesh(ga)); self.m_band.append(R.mesh(gb) if T else None); self.nv.append(len(ga.data()) // max(1, len(Q)))
        for m in self.m_abd + [b for b in self.m_band if b is not None]: R._korn.discard(id(m[0]))

    def _abdruck(self, g, u, v, w, r):
        """Ein Stiefelabdruck: Sohle (Ellipse 0,21 x 0,105) und Absatz (0,075 x 0,085), dunkel (Erde/nasser Schnee), 6 cm ueber dem Boden,
        jede Ecke auf der Gelaendehoehe. Fester Ecken-Zahl je Abdruck (fuer count=)."""
        W = self.W; c, s_ = math.cos(w), math.sin(w); col = tuple(np.array((0.30, 0.27, 0.25)) * r.uniform(0.92, 1.10)); T = []
        for (cx, rx, ry) in ((0.045, 0.105, 0.052), (-0.105, 0.040, 0.043)):
            ring = [(cx + rx * math.cos(a), ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
            Pw = [W.W(u + c * x - s_ * y, v + s_ * x + c * y, 0.06) for (x, y) in ring]; m = W.W(u + c * cx, v + s_ * cx, 0.06)
            for i in range(8): T.append([m, Pw[i], Pw[(i + 1) % 8]])
        g.tris(np.array(T), col)

    def zeichne(self, ta):
        R = self.R if hasattr(self, "R") else self.W.R
        for sp, ma, mb, nv in zip(self.spuren, self.m_abd, self.m_band, self.nv):
            d = TEMPO_SP * (ta - sp["t0"])
            if d <= 0: continue
            k = int(np.searchsorted(sp["S"], d))
            if mb is not None and k > 1: R.draw(mb, alpha=0.22, lit=0.8, count=6 * (k - 1), depth_write=False)
            if k > 0: R.draw(ma, count=nv * k)
