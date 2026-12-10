"""k21 – Was daraus wurde (1554,4–1623,7 s der Tonspur; 25:54–27:04). Text (Wortzeiten gemessen):
  1554,9 "Thirty years later, these people are in Rome."                        Karte: blaue Punkte von Jerusalem bis Rom, Jahr 30 -> 60
  1558,5 "The senator who recorded the execution writes that down too ..."      Tacitus, Annalen 15,44 (Zitat aufs Wort)
  1574,3 "Caiaphas loses his office a few years after that night."              Stadt, Lupe Kaiphas, Jahr -> 36/37 (Josephus, Ant. 18,95)
  1577,9 "And forty years on, the great revolt breaks out after all. Rome comes with its legions and burns the temple to the ground.
          It has never been rebuilt."                                           Modell: Jahr 66 -> 70, rote Legionen, Brand, Truemmer
  1589,0 "He handed over one man so that wouldn't happen. It happened anyway."
  1594,1 "And the name he wanted to get rid of? Eleven men have become 2.3 billion people. The majority in 120 countries. The words of this
          man ... exist in more than 4,000 languages. And the year on your phone right now is counted from his birth."   Weltkarte, Zaehler
  1614,3 "All that goes back to a man with no office and no soldiers, whose entire public life fits inside a circle 200 kilometers across."
                                                                                Karte des Landes, Kreis mit 200 km Durchmesser
Anfang: exakt K_20_21 (Stadt von Westen, Tag, Sonne (150, 50), voller Hof), keine Blende. Ende: Landkarte mit dem Kreis (siehe K_21_22 unten),
keine Blende – k22 ("One point on this map stays open") beginnt auf genau dieser Karte.

ANNAHMEN / DARSTELLUNG (nicht ueberliefert oder vereinfacht):
  - Ausbreitung: Orte und Reihenfolge nach der Apostelgeschichte und den Paulusbriefen (Antiochia, Zypern, Tarsus, Ikonion, Ephesus, Troas,
    Philippi, Thessalonich, Athen, Korinth, Puteoli, Rom); die Linien sind schematisch (Land = durchgezogen, See = gestrichelt), keine
    genauen Strassen. "AD 60" ist gerundet (Roemerbrief um 57, Brand Roms und Tacitus' Bericht dazu 64).
  - Tacitus, Ann. 15,44: "repressaque in praesens exitiabilis superstitio rursum erumpebat, non modo per Iudaeam ... sed per urbem etiam";
    die englische Fassung folgt dem Sprecher.
  - Jahr 70: Die vier Legionen (V, X, XII, XV; Josephus, Bell. 5,40-70) kommen im Zeitraffer als rote Bloecke aus Norden, Westen und Osten
    (X. Legion ueber den Oelberg) – Wege, Lagerplaetze und Tempo frei. Brand und Einsturz sind ein Sinnbild in wenigen Sekunden: das
    Heiligtum und der innere Bezirk sinken zu Schutt, die Hallen bleiben im Modell stehen (tatsaechlich brannten auch sie). Keine Menschen.
  - Weltkarte: Kuesten von heute (Natural Earth, vereinfacht; data/karte-welt.json). Die blauen Punkte sind SCHEMATISCH nach groben
    Weltregionen gewichtet, keine Statistik je Land. 2,3 Mrd. und "Mehrheit in 120 Laendern": Pew Research Center (Stand 2020).
    "Mehr als 4.000 Sprachen" folgt dem Sprechertext (Bibeluebersetzungen, mindestens Teile) – von mir nicht nachgeprueft.
    Die Jahreszaehlung "nach Christi Geburt" wurde im 6. Jh. berechnet (Dionysius Exiguus) – im Bild als "as reckoned in the 6th century".
  - Kreis: Mitte 35,45 O / 32,45 N, Radius 100 km – umfasst Galilaea, die Gegend von Tyrus und Caesarea Philippi und Jerusalem (schematisch).
  - Die Wochenuhr der frueheren Szenen wird hier nicht gezeigt (statt dessen Zeitleiste der Jahre).
python3 code/k21_rom.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM, QS, W, H
import stadt
from stadt import HOF, TA, Rahmen, kisten
import k_gemein as KG
import innen

A0, A1 = 1554.4, 1623.7
SONNE = (150.0, 50.0)
K_20_21 = (0, 0, 40, 2600, 270, 38, 36)                 # Anfang (= Ende von k20)
K_21_22 = (35.45, 32.45, 5.6)                           # Ende: KEINE 3D-Kamera, sondern die Landkarte Karte.bild(lon, lat, breite) mit dem Kreis
ROT = (1.0, 0.30, 0.24); BLAU_T = KG.BLAU_T; J = (35.23, 31.78); ROM = (12.5, 41.9)
T_NEU, T_FALL = 1562.0, 1585.9                          # ab T_NEU (unter der Karte) eigenes Tempelnetz; bei T_FALL faellt sein Schatten weg

# Wege der Ausbreitung (lon, lat); True = Seeweg (gestrichelt)
WEGE_A = [
    ([J, (34.89, 32.50), (35.20, 33.27), (35.65, 34.43), (35.90, 35.50), (36.16, 36.20)], False, "ANTIOCH"),
    ([J, (35.75, 32.75), (36.30, 33.51)], False, "DAMASCUS"),
    ([(36.16, 36.20), (35.95, 36.05), (34.60, 35.60), (33.90, 35.18)], True, None),                                   # nach Zypern
    ([(36.16, 36.20), (36.20, 36.60), (35.60, 36.95), (34.90, 36.92), (33.70, 37.40), (32.49, 37.87), (30.50, 37.95), (28.80, 37.90), (27.34, 37.94)], False, "EPHESUS"),
    ([(27.34, 37.94), (27.10, 38.60), (26.75, 39.30), (26.16, 39.75)], False, None),                                  # Troas
    ([(26.16, 39.75), (25.60, 40.30), (24.90, 40.75), (24.42, 40.93)], True, None),                                   # hinueber nach Makedonien
    ([(24.42, 40.93), (24.29, 41.01), (23.60, 40.75), (22.95, 40.63), (22.50, 40.10), (22.55, 39.40), (23.10, 38.50), (23.73, 37.98), (22.93, 37.91)], False, "CORINTH"),
    ([(22.93, 37.91), (22.30, 38.25), (21.30, 38.25), (20.30, 37.80), (18.30, 37.60), (16.80, 37.70), (16.10, 37.82), (15.74, 38.00), (15.63, 38.25), (15.45, 38.60), (15.20, 39.20), (14.75, 40.05), (14.40, 40.55), (14.12, 40.82)], True, None),
    ([(14.12, 40.82), (13.75, 41.20), (13.10, 41.50), ROM], False, "ROME"),
]
ORTE_A = [(J, "JERUSALEM"), ((36.16, 36.20), "ANTIOCH"), ((27.34, 37.94), "EPHESUS"), ((22.93, 37.91), "CORINTH"), (ROM, "ROME")]


def _zahl(v):
    if v < 1e6: return f"{int(round(v)):,}"
    if v < 1e9: return f"{v / 1e6:.0f} MILLION"
    return f"{v / 1e9:.1f} BILLION"


class Szene:
    name = "k21"; DUR = A1 - A0; out = "k21_rom.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G; self.T = T = Wt.T; self.karte = Wt.karte
        self._zu = 0; self.m_bau0 = S.m_bau
        self.tempel_bau()
        self.legionen_bau()
        # Rauch und Flammen (Kugel-Exemplare)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 1.0, 1.0), 1.0, 10, 7); self.nf = 110; self.m_fl = R.mesh(g, instances=np.zeros((self.nf, 7), np.float32))
        r = np.random.default_rng(5); self.f_ph = r.random(self.nf); self.f_uv = np.stack([r.uniform(-18, 42, self.nf), r.uniform(-30, 30, self.nf)], 1); self.f_h = r.uniform(0.25, 1.0, self.nf); self.f_g = r.uniform(0.7, 1.3, self.nf)
        r = np.random.default_rng(6); self.q_ph = r.random(Wt.nr); self.q_xy = r.normal(0, 1.0, (Wt.nr, 2)); self.q_g = r.uniform(0.8, 1.25, Wt.nr)
        self._welt = None; self._wd = None; self._med = None; self._karten = {}
        self.punkte_bau()

    # --------------------------------------------------------------------------------------------------- Tempel: heil / Schutt
    def tempel_bau(self):
        """Das Bauten-Netz noch einmal bauen und teilen: Grundnetz OHNE inneren Bezirk (bleibt), das Heiligtum und der uebrige innere Bezirk als
        zwei eigene Netze (sinken beim Brand), dazu Schutt. So laesst sich der Tempel im Jahr 70 entfernen, ohne stadt.py zu aendern."""
        R = self.R; S = self.S; G = self.G; T = self.T
        g = Geo(); stadt.tempelberg(g); stadt.palast(g, G); stadt.golgatha(g, G)
        stadt.mauer(g, G, stadt.MAUER1_N, turm=63.0, luecken=stadt.TORE); stadt.mauer(g, G, stadt.MAUER1_S, turm=63.0, luecken=stadt.TORE); stadt.mauer(g, G, stadt.MAUER2, turm=93.0, luecken=stadt.TORE)
        stadt.tore(g, G); stadt.teiche(g, G); stadt.graeber(g, G); stadt.gethsemane(g, G); stadt.ophel(g, G)
        d = g.data().reshape(-1, 10); tri = d.reshape(-1, 3, 10); p = tri[:, :, :3]; c = p.mean(1)
        ex = np.array(T.P(1, 0)) - np.array(T.P(0, 0)); ey = np.array(T.P(0, 1)) - np.array(T.P(0, 0)); u = c[:, :2] @ ex; v = c[:, :2] @ ey
        innen_ = (u > -48) & (u < 178.5) & (np.abs(v) < 64) & (p[:, :, 2].max(1) > HOF + 0.3)
        heil = innen_ & (u > -26) & (u < 46) & (np.abs(v) < 43)                               # das Heiligtum selbst (mit Vorhalle)
        self.m_basis = R.mesh(tri[~innen_].reshape(-1, 10)); self.m_heil = R.mesh(tri[heil].reshape(-1, 10)); self.m_hof = R.mesh(tri[innen_ & ~heil].reshape(-1, 10))
        self.mitte = (*T.P(12, 0), HOF)
        # Schutt: Bloecke im Grundriss des Heiligtums (hoch) und des inneren Bezirks (flach), einige Mauerstuempfe
        r = np.random.default_rng(70); g = Geo(); ru = np.array([0.46, 0.42, 0.37])
        def haufen(n, u0, u1, v0, v1, h0, h1, s0, s1, dunkel):
            uu = r.uniform(u0, u1, n); vv = r.uniform(v0, v1, n); x, y = T.P(uu, vv); col = (ru[None] * (dunkel + 0.45 * r.random(n))[:, None]).astype(np.float32)
            kisten(g, x, y, r.uniform(s0, s1, n), r.uniform(s0, s1, n) * 0.7, r.uniform(0, 3.14, n), HOF - 0.5, HOF + r.uniform(h0, h1, n), col)
        haufen(420, -24, 44, -40, 40, 0.6, 4.6, 1.2, 4.2, 0.55); haufen(160, -8, 30, -22, 22, 3.0, 8.5, 1.6, 4.5, 0.5)
        haufen(520, -44, 176, -60, 60, 0.3, 1.7, 0.8, 3.0, 0.65)
        for (ua, va, ub, vb, hh) in ((-24, -26, 40, -26, 7.5), (-24, 26, 18, 26, 5.5), (-24, -26, -24, 10, 9.0), (44, -38, 44, -14, 6.0), (44, 20, 44, 38, 4.0)):       # Stuempfe der Mauern
            n = 7; uu = np.linspace(ua, ub, n) + r.normal(0, 0.6, n); vv = np.linspace(va, vb, n) + r.normal(0, 0.6, n); x, y = T.P(uu, vv)
            kisten(g, x, y, 3.2, 1.6, TA + (0.0 if abs(ub - ua) > abs(vb - va) else 1.5708), HOF - 0.5, HOF + hh * r.uniform(0.35, 1.0, n), (ru * 0.8).astype(np.float32))
        self.m_schutt = R.mesh(g)

    def zustand(self, ta):
        """Welches Tempelnetz und welche Schatten gelten (haengt nur von der Zeit ab – auch bei Rendern in Stuecken richtig)."""
        S = self.S; Wt = self.W; z = 0 if ta < T_NEU else (1 if ta < T_FALL else 2)
        if z == self._zu: return z
        self._zu = z
        if z == 0:
            S.m_bau = self.m_bau0
            if "netze" in S.__dict__: del S.netze
        else:
            S.m_bau = self.m_basis; zus = [self.m_heil, self.m_hof] if z == 1 else [self.m_schutt]; kl = type(S)
            S.netze = lambda: kl.netze(S) + zus
        KG.licht(self.R, sonne=SONNE); Wt.schatten(Wt._sch["volk"])
        return z

    def sink(self, s):
        """Matrix: Hoehe ueber dem Hof auf s stauchen."""
        return innen.tr(0, 0, HOF) @ innen.sc(1, 1, s) @ innen.tr(0, 0, -HOF)

    def tempel(self, ta, hell, dk):
        """Heiligtum und innerer Bezirk (heil, brennend, sinkend) und Schutt – nach Wt.bild()."""
        if self._zu == 0: return
        R = self.R; f = self.feuer(ta); s1 = 1.0 - 0.96 * ease(ramp(ta, 1584.9, 1586.9)); s2 = 1.0 - 0.94 * ease(ramp(ta, 1585.5, 1587.3))
        ru = ramp(ta, 1585.2, 1587.4); gl = (0.55 * f, 0.17 * f, 0.03 * f); ko = (0.07, 0.06, 0.05, 0.75 * ramp(ta, 1584.3, 1586.6))
        hell(dk); R.stein = 1.0
        if s1 > 0.045: R.draw(self.m_heil, M=self.sink(s1), glow=gl, tint=ko)
        if s2 > 0.065: R.draw(self.m_hof, M=self.sink(s2), glow=tuple(0.5 * q for q in gl), tint=(ko[0], ko[1], ko[2], ko[3] * 0.8))
        R.stein = 0.0
        if ru > 0: R.draw(self.m_schutt, M=self.sink(max(0.02, ru)), glow=tuple(0.35 * q * (1 - ramp(ta, 1587.0, 1590.0)) for q in (0.55, 0.17, 0.03)))

    def feuer(self, ta): return ramp(ta, 1584.0, 1585.0) * (1.0 - ramp(ta, 1586.6, 1588.6))

    def brand(self, ta, hell):
        """Flammen und Rauch ueber dem Heiligtum (nach allem anderen)."""
        R = self.R; Wt = self.W; T = self.T; f = self.feuer(ta)
        if f > 0.004:
            s1 = 1.0 - 0.9 * ease(ramp(ta, 1584.9, 1586.9)); u = (self.f_ph + ta * 0.85) % 1.0; x, y = T.P(self.f_uv[:, 0], self.f_uv[:, 1])
            z = HOF + 4 + 54 * self.f_h * s1 + 34 * u; rad = (2.4 + 5.2 * (1 - u)) * self.f_g * f * np.clip(u / 0.08, 0, 1)
            col = np.stack([np.ones(self.nf), 0.72 - 0.42 * u, 0.22 - 0.17 * u], 1)
            hell(1.0); R.draw(R.instances(self.m_fl, np.concatenate([np.stack([x, y, z, rad], 1), col], 1).astype(np.float32)), emis=3.2, alpha=0.9 * f, lit=0.0)
        q = ramp(ta, 1584.2, 1585.6) * (1.0 - 0.80 * ramp(ta, 1587.6, 1591.5)) * (1.0 - ramp(ta, 1592.6, 1594.2))
        if q > 0.004:
            mx, my, _ = self.mitte; u = (self.q_ph + (ta - 1584.0) / 13.0) % 1.0; alt = np.clip((ta - 1584.2) / 13.0, 0, 1)                    # die Saeule waechst erst hoch
            x = mx - 150 * u ** 1.4 + self.q_xy[:, 0] * (5 + 34 * u); y = my + 60 * u ** 1.4 + self.q_xy[:, 1] * (5 + 34 * u); z = HOF + 14 + 560 * u ** 1.05
            rad = (9 + 44 * u ** 0.8) * self.q_g * np.clip(u / 0.04, 0, 1) * np.clip((1 - u) / 0.3, 0, 1) ** 0.6 * (u <= alt + 0.02)
            gr = (0.13 + 0.30 * u ** 0.8)[:, None] * np.array([1.0, 0.96, 0.92])[None]
            hell(1.0); m = R.instances(Wt.m_rk, np.concatenate([np.stack([x, y, z, rad], 1), gr], 1).astype(np.float32)); R.draw(m, depth_only=True); R.ctx.depth_func = "<="; R.draw(m, alpha=0.78 * q); R.ctx.depth_func = "<"

    def kaiphas_bild(self, t, ta):
        """Lupenbild: Kaiphas von vorn (Kamera 25 Grad neben seiner Blickrichtung, 7,5 m – weiter seitlich steckt sie in einer Mauer).
        Absetzung 1575,4–1576,5: Ueberblendung von der Figur mit Kopfbund und Schaerpe zur selben Figur ohne beides, Kopf gesenkt (Sinnbild)."""
        Wt = self.W; R = self.R
        if not hasattr(self, "_kf"):
            self._kf = (R.mesh(KG.kaiphas_figur(nod=-0.05)), R.mesh(KG.kaiphas_figur(nod=0.06, kopf=None, guertel=None, schaerpe=False, saum=None)))
        cam = KG.lupencam(Wt.kp, Wt.kp_az + 180 + 25, 9.0, 7.5, 1.02); M = Wt.kp_M(); u = ease(ramp(ta, 1575.4, 1576.5)); B = []
        for i in ((0,) if u <= 0 else ((1,) if u >= 1 else (0, 1))):
            def extra(hell, i=i): self.tempel(ta, hell, 1.0); hell(1.6); R.draw(self._kf[i], M=M); hell(1.0)
            B.append(Wt.lupenbild(cam, t, extra=extra, sonne=SONNE, kaiphas=False))
        return B[0] if len(B) == 1 else Image.blend(B[0], B[1], u)

    # --------------------------------------------------------------------------------------------------- Legionen
    def legionen_bau(self):
        G = self.G; self.leg = []; nk = 10; off = np.array([(i * 13.0, (j - 1.5) * 13.0) for i in range(6) for j in range(4)])
        for L, name in (([(-300, 6200), (-330, 3200), (-350, 1700), (-380, 1050)], "N"), ([(-6600, 500), (-3200, 260), (-1700, 120), (-1180, 60)], "W"),
                        ([(7200, -900), (3300, -700), (1700, -250), (900, 160)], "O"), ([(-2700, 5600), (-1700, 2700), (-1150, 1500), (-900, 900)], "NW")):
            P, u = KG.weg(L, 6.0); self.leg.append((P, u, name))
        self.leg_off = off; self.leg_nk = nk; self.p_leg = KG.Punkte(self.W, len(self.leg) * nk * len(off), emi=3.0)

    def legionen(self, ta, hell):
        a = ramp(ta, 1581.7, 1582.5) * (1.0 - ramp(ta, 1590.5, 1593.5))
        if a <= 0.004: return None
        G = self.G; fort = ease(ramp(ta, 1581.9, 1584.6)); Pp = []; kopf = []
        for P, u, _ in self.leg:
            sk = u[-1] - 2500.0 * (1.0 - fort)
            for j in range(self.leg_nk):
                s = sk - j * 105.0 * (1.0 - 0.35 * fort)
                if s < 0: continue
                x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1]); s2 = min(u[-1], s + 8); w = math.atan2(np.interp(s2, u, P[:, 1]) - y, np.interp(s2, u, P[:, 0]) - x) if s2 > s else 0.0
                if s2 <= s: w = math.atan2(P[-1, 1] - P[-2, 1], P[-1, 0] - P[-2, 0])
                c, si = math.cos(w), math.sin(w); ox = -self.leg_off[:, 0] * c - self.leg_off[:, 1] * si; oy = -self.leg_off[:, 0] * si + self.leg_off[:, 1] * c
                px = x + ox; py = y + oy; Pp.append(np.stack([px, py, G.h(px, py) + 3.0], 1))
                if j == 0: kopf.append((x, y, float(G.h(x, y)) + 20))
        hell(1.0); self.p_leg.draw(np.concatenate(Pp), 9.5, ROT, emis=0.22 * a, alpha=min(1.0, a * 1.2))
        return kopf

    # --------------------------------------------------------------------------------------------------- Karten
    def mittelmeer(self, o, ta, ka):
        """1554,9–1574: Ausbreitung bis Rom, dann Tacitus."""
        v = [33.6 + (24.6 - 33.6) * ease(ramp(ta, 1555.0, 1556.9)), 33.2 + (37.5 - 33.2) * ease(ramp(ta, 1555.0, 1556.9)), math.exp(math.log(13.0) + (math.log(35.0) - math.log(13.0)) * ease(ramp(ta, 1555.0, 1556.9)))]
        v[2] -= 0.8 * ramp(ta, 1557.0, 1574.0)
        im, px = self.karte.bild(*v); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        fort = (ta - 1555.15) / (1557.35 - 1555.15); ges = 0.0; Ls = []
        for L, see, _ in WEGE_A:
            P = KG.glatt([px(*q) for q in L], 2); n = float(np.linalg.norm(np.diff(np.array(L), axis=0), axis=1).sum()); Ls.append((P, see, n))
        # Reihenfolge: Antiochia und Damaskus zugleich, dann Zypern und Kleinasien, Troas, Makedonien, Griechenland, See, Rom
        plan = [(0.00, 0.20), (0.02, 0.12), (0.20, 0.28), (0.20, 0.50), (0.50, 0.56), (0.56, 0.62), (0.62, 0.80), (0.80, 0.94), (0.94, 1.00)]
        ged = 1.0 - 0.72 * pulse(ta, 1566.3, 1568.8, 0.35, 0.3); auf = pulse(ta, 1568.7, 1570.2, 0.2, 0.9)                       # "checked for a moment" – "broke out again"
        for (P, see, n), (u0, u1) in zip(Ls, plan):
            KG.strich(o, P, np.clip((fort - u0) / (u1 - u0), 0, 1), BLAU_T, 2.6 + 1.2 * auf, ka * 0.9 * ged, luecke=6 if see else 0)
        # Punkte: an den Orten, wenn die Linie ankommt; danach wachsen kleine Gruppen
        zeit = lambda u: 1555.15 + u * (1557.35 - 1555.15)
        for (lo, la), u, k in (((J), 0.0, 9), ((34.89, 32.50), 0.05, 3), ((36.30, 33.51), 0.12, 4), ((36.16, 36.20), 0.20, 8), ((33.90, 35.18), 0.28, 3), ((34.90, 36.92), 0.30, 3), ((32.49, 37.87), 0.38, 4),
                               ((27.34, 37.94), 0.50, 7), ((26.16, 39.75), 0.56, 2), ((24.29, 41.01), 0.64, 4), ((22.95, 40.63), 0.68, 4), ((23.73, 37.98), 0.76, 2), ((22.93, 37.91), 0.80, 6), ((14.12, 40.82), 0.94, 2), (ROM, 1.0, 8)):
            t0 = zeit(u) if u > 0 else 1554.6; q = px(lo, la); a = ka * ramp(ta, t0 - 0.05, t0 + 0.25) * ged
            o.dot(q, 5.0 + 2.5 * auf, BLAU_T, a)
            rr = np.random.default_rng(int(lo * 100 + la * 7))
            for i in range(k + (3 if auf > 0.5 or ta > 1569.5 else 0)):
                w = rr.uniform(0, 6.283); d = rr.uniform(9, 26); ti = t0 + 0.3 + 0.35 * i if i < k else 1568.9 + 0.2 * (i - k)
                o.dot((q[0] + d * math.cos(w), q[1] + d * math.sin(w) * 0.8), 2.6, BLAU_T, ka * ramp(ta, ti, ti + 0.3) * ged * 0.9)
        for (lo, la), nm in ORTE_A:
            t0 = {"JERUSALEM": 1554.7, "ANTIOCH": zeit(0.2), "EPHESUS": zeit(0.5), "CORINTH": zeit(0.8), "ROME": zeit(1.0)}[nm]; q = px(lo, la); a = ka * ramp(ta, t0, t0 + 0.3)
            gr = 30 if nm in ("ROME", "JERUSALEM") else 20; dx, dy = {"JERUSALEM": (44, -14), "ANTIOCH": (16, -26), "EPHESUS": (-14, 14), "CORINTH": (-12, 18), "ROME": (44, -44)}[nm]
            o.text((q[0] + dx, q[1] + dy), nm, "Inter-Bold.otf", gr, TEXT, a, "l" if dx > 0 else "r", 3.0)
        # "first in Judea" 1570,4 · "and then even in Rome" 1572,4: Ringe
        for (lo, la), t0, t1 in ((J, 1570.3, 1573.9), (ROM, 1572.3, 1573.9)):
            a = ka * pulse(ta, t0, t1, 0.25, 0.4)
            if a > 0:
                q = px(lo, la); r_ = 30 + 10 * math.sin((ta - t0) * 4.0); P = [(q[0] + r_ * math.cos(w), q[1] + r_ * math.sin(w)) for w in np.linspace(0, 6.2832, 49)]; o.line(P, AMBER, 3.0, a)
        q = px(35.0, 31.4); o.text((q[0] + 26, q[1] + 34), "JUDEA", "Inter-Bold.otf", 24, AMBER, ka * pulse(ta, 1570.3, 1573.9, 0.25, 0.4), "l", 4.0)
        # Jahr
        a = ka * pulse(ta, 1554.9, 1558.4, 0.3, 0.4); jahr = int(round(30 + 30 * np.clip((ta - 1554.95) / (1557.3 - 1554.95), 0, 1)))
        KG.tafel(o, ("AD %d" % jahr) if jahr < 60 else "≈ AD 60", "30 years on: followers in Rome" if ta >= 1557.2 else "years after the crucifixion", a, gross=44, breite=520)
        # Tacitus
        a = ka * pulse(ta, 1558.5, 1573.9, 0.4, 0.4)
        if a > 0:
            x0, y0 = 70, 760; o.plate((x0, y0, x0 + 900, 1024), 0.9 * a)
            o.text((x0 + 26, y0 + 16), "TACITUS", "Inter-Bold.otf", 34, AMBER, a, "l", 3.0, shadow=False)
            o.text((x0 + 232, y0 + 26), "Roman senator  ·  Annals 15.44  ·  c. AD 116", "Inter-Medium.otf", 20, TEXT_DIM, a, "l", 0.8, shadow=False)
            for i, (s, t0, col) in enumerate((("“This superstition", 1564.6, TEXT), ("was checked for a moment", 1566.2, TEXT), ("and then broke out again,", 1568.6, TEXT),
                                               ("first in Judea", 1570.3, AMBER), ("and then even in Rome.”", 1572.3, AMBER))):
                o.text((x0 + 28, y0 + 70 + 37 * i), s, "Inter-Medium.otf", 28, col, a * ramp(ta, t0, t0 + 0.3), "l", 0.6, shadow=False)
        o.text((96, 1046), "TODAY'S COASTLINES  ·  ROUTES SCHEMATIC, AFTER ACTS AND THE LETTERS OF PAUL", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9 * (1 - 0.0), "l", 1.5)

    def punkte_bau(self):
        """Blaue Punkte der Weltkarte: auf Land, grob nach Weltregionen gewichtet (schematisch), nach Entfernung von Jerusalem geordnet."""
        d = json.load(open(os.path.join(drei.ROOT, "data", "karte-welt.json"))); self.wland = [np.array(r_, float) for r_ in d["land"]]
        k = 4; mk = Image.new("L", (360 * k, 180 * k), 0); dr = ImageDraw.Draw(mk)
        for A in self.wland: dr.polygon([((x + 180) * k, (90 - y) * k) for x, y in A], fill=255)
        M = np.asarray(mk) > 0; r = np.random.default_rng(21); n = 60000; lo = r.uniform(-180, 180, n); la = np.degrees(np.arcsin(r.uniform(-0.82, 0.94, n)))
        ok = M[np.clip(((90 - la) * k).astype(int), 0, 180 * k - 1), np.clip(((lo + 180) * k).astype(int), 0, 360 * k - 1)]
        w = np.full(n, 0.10)
        def box(l0, l1, b0, b1, g): w[(lo >= l0) & (lo < l1) & (la >= b0) & (la < b1)] = g
        box(-170, -30, -56, 15, 1.2); box(-130, -52, 15, 50, 0.85); box(-140, -52, 50, 60, 0.25); box(-170, -10, 60, 85, 0.02)       # Amerika; hoher Norden, Groenland
        box(-12, 40, 36, 62, 1.15); box(4, 32, 62, 71, 0.35); box(40, 180, 50, 62, 0.22); box(40, 180, 62, 80, 0.03)                 # Europa, Russland
        box(-18, 52, -36, 6, 1.0); box(-18, 52, 6, 13, 0.55); box(-18, 52, 13, 19, 0.06); box(-18, 35, 19, 36, 0.03); box(29, 34, 24, 31, 0.10); box(34, 42, 5, 15, 0.9)   # Afrika
        box(35, 62, 12, 42, 0.04); box(62, 92, 5, 36, 0.10); box(92, 125, 20, 46, 0.11); box(125, 131, 33, 39, 0.6); box(129, 146, 30, 46, 0.04)
        box(95, 141, -11, 6, 0.22); box(117, 127, 5, 19, 1.2); box(141, 156, -11, 0, 0.8); box(112, 154, -44, -11, 0.16); box(140, 154, -39, -25, 0.5); box(165, 179, -47, -34, 0.6)
        ok &= r.random(n) < w; lo, la = lo[ok][:1500], la[ok][:1500]
        dist = np.hypot((lo - J[0]) * np.cos(np.radians((la + J[1]) / 2)), la - J[1]) * (0.75 + 0.5 * r.random(len(lo))); idx = np.argsort(dist); self.wp = np.stack([lo[idx], la[idx]], 1)

    def welt_px(self, lon, lat):
        k = W / 336.0; return (lon - 14.0) * k + W / 2, (17.0 - lat) * k + H / 2 - 90

    def weltkarte(self, o, ta, ka):
        """1594–1614: 11 -> 2,3 Milliarden."""
        if self._welt is None:
            im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im)
            for A in self.wland:
                Q = [tuple(np.array(self.welt_px(x, y)) * QS) for x, y in A]; dr.polygon(Q, fill=(34, 42, 58)); dr.line(Q + [Q[0]], fill=(84, 100, 128), width=max(1, int(1.2 * QS)))
            self._welt = im.convert("RGBA"); self._wd = None
        u = float(np.clip((ta - 1596.9) / (1599.5 - 1596.9), 0, 1)); N = len(self.wp); n = int(round(N * u ** 1.6))
        if self._wd is None or self._wd[0] > n: self._wd = (0, self._welt.copy())
        if n > self._wd[0]:
            im = self._wd[1]; dr = ImageDraw.Draw(im, "RGBA")
            for lo, la in self.wp[self._wd[0]:n]:
                x, y = self.welt_px(lo, la); x *= QS; y *= QS; r2 = 5.0 * QS; r1 = 2.3 * QS
                dr.ellipse((x - r2, y - r2, x + r2, y + r2), fill=(*BLAU_T, 46)); dr.ellipse((x - r1, y - r1, x + r1, y + r1), fill=(*BLAU_T, 255))
            self._wd = (n, im)
        im = self._wd[1].copy(); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        q = self.welt_px(*J); a = ka * ramp(ta, 1594.4, 1594.9)
        o.dot(q, 5.5, AMBER, a * (1 - ramp(ta, 1596.3, 1596.8))); o.text((q[0] + 14, q[1] - 34), "JERUSALEM", "Inter-Bold.otf", 22, TEXT, a * (1 - ramp(ta, 1598.2, 1599.0)), "l", 3.0)
        a11 = ka * pulse(ta, 1596.3, 1598.4, 0.3, 0.6)
        if a11 > 0:
            for i in range(11):
                w = 2 * math.pi * i / 11; rr = 15 + 5 * (i % 2); o.dot((q[0] + rr * math.cos(w), q[1] + rr * math.sin(w)), 3.0, BLAU_T, a11)
        # Zaehler
        a = ka * ramp(ta, 1596.3, 1596.7)
        if a > 0:
            wert = 11.0 * (2.3e9 / 11.0) ** u; s = "≈ 2.3 BILLION" if u >= 1 else _zahl(wert)
            o.plate((70, 836, 640, 1024), 0.9 * a); o.text((96, 852), s, "Inter-Bold.otf", 58, BLAU_T, a, "l", 2.0, shadow=False)
            o.text((98, 930), "ELEVEN MEN" if ta < 1597.7 else "people who call themselves Christians", "Inter-Bold.otf" if ta < 1597.7 else "Inter-Medium.otf", 23, TEXT, a, "l", 1.2 if ta < 1597.7 else 0.6, shadow=False)
            o.text((98, 970), "today  ·  about 3 in 10 people on earth", "Inter-Medium.otf", 20, TEXT_DIM, a * ramp(ta, 1599.5, 1600.0), "l", 0.6, shadow=False)
        a = ka * ramp(ta, 1600.4, 1600.8)
        if a > 0:
            o.plate((664, 880, 1110, 1024), 0.9 * a); o.text((690, 894), "120 COUNTRIES", "Inter-Bold.otf", 40, AMBER, a * ramp(ta, 1601.0, 1601.4), "l", 1.5, shadow=False)
            o.text((692, 954), "where they are the majority", "Inter-Medium.otf", 22, TEXT, a, "l", 0.6, shadow=False)
        a = ka * ramp(ta, 1603.5, 1603.9)
        if a > 0:
            o.plate((1134, 880, 1560, 1024), 0.9 * a); o.text((1160, 894), "> 4,000 LANGUAGES", "Inter-Bold.otf", 34, AMBER, a * ramp(ta, 1606.9, 1607.4), "l", 1.2, shadow=False)
            o.text((1162, 952), "he never wrote a book himself" if ta < 1606.5 else "his words, translated at least in part", "Inter-Medium.otf", 21, TEXT, a, "l", 0.5, shadow=False)
        a = ka * ramp(ta, 1610.0, 1610.4)
        if a > 0:                                                                             # Telefon: "the year on your phone ... is counted from his birth"
            x0, y0 = 1584, 792; lay = o._layer(); dr = ImageDraw.Draw(lay); c = int(255 * a)
            dr.rounded_rectangle([v * QS for v in (x0, y0, x0 + 128, y0 + 232)], 20 * QS, fill=(10, 15, 25, int(235 * a)), outline=(150, 165, 195, c), width=max(2, int(2.5 * QS)))
            dr.rounded_rectangle([v * QS for v in (x0 + 44, y0 + 10, x0 + 84, y0 + 18)], 4 * QS, fill=(150, 165, 195, c)); o.im.alpha_composite(lay); o.used = True
            o.text((x0 + 64, y0 + 62), "THIS", "Inter-Bold.otf", 26, TEXT, a, "m", 2.0, shadow=False); o.text((x0 + 64, y0 + 96), "YEAR", "Inter-Bold.otf", 26, TEXT, a, "m", 2.0, shadow=False)
            a2 = a * ramp(ta, 1612.0, 1612.5); o.text((x0 + 64, y0 + 150), "A.D.", "Inter-Bold.otf", 30, BLAU_T, a2, "m", 2.0, shadow=False)
            o.text((x0 + 64, y0 + 190), "anno Domini", "Inter-Medium.otf", 15, TEXT_DIM, a2, "m", 0.3, shadow=False)
            o.text((x0 + 150, y0 + 150), "counted from", "Inter-Medium.otf", 20, TEXT, a2, "l", 0.5); o.text((x0 + 150, y0 + 178), "his birth", "Inter-Bold.otf", 22, BLAU_T, a2, "l", 0.8)
            o.text((x0 + 150, y0 + 208), "(as reckoned in", "Inter-Medium.otf", 14, TEXT_DIM, a2, "l", 0.3); o.text((x0 + 150, y0 + 226), "the 6th century)", "Inter-Medium.otf", 14, TEXT_DIM, a2, "l", 0.3)
        o.text((96, 1046), "TODAY'S COASTLINES  ·  DOTS SCHEMATIC  ·  FIGURES: PEW RESEARCH CENTER (DATA FOR 2020)", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9 * ramp(ta, 1596.5, 1597.0), "l", 1.5)

    def medaillon(self):
        """Stehende Figur (Jesus) vor der Landschaft oestlich der Stadt – einmal gerendert."""
        if self._med is None:
            Wt = self.W; G = self.G; p = (1420.0, 520.0); z = float(G.h(*p)); m = self.R.mesh(KG.jesus_figur(turn=0.25, nod=-0.03)); M = innen.place(p[0], p[1], z, math.radians(200))
            def extra(hell): hell(1.5); self.R.draw(m, M=M); hell(1.0)
            self._med = Wt.lupenbild(KG.lupencam((p[0], p[1], z), 62, 5.0, 6.6, 1.08), 0.0, extra=extra, sonne=SONNE, kaiphas=False, wege=False, volk=False, leer=1.0, ohne_klotz=True)
        return self._med

    def land(self, o, ta, ka):
        """1614–1623,7: vom Mittelmeer auf das Land; kein Amt, keine Soldaten; Kreis von 200 km."""
        u = ease(ramp(ta, 1614.6, 1618.6)); v = (21.0 + (K_21_22[0] - 21.0) * u ** 0.75, 35.0 + (K_21_22[1] - 35.0) * u ** 0.75, math.exp(math.log(58.0) + (math.log(K_21_22[2]) - math.log(58.0)) * u))
        key = tuple(round(x, 4) for x in v)
        if key not in self._karten:
            if len(self._karten) > 3: self._karten.clear()
            self._karten[key] = self.karte.bild(*v)
        im, px = self._karten[key]; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        nah = ramp(ta, 1617.6, 1618.6); c = px(K_21_22[0], K_21_22[1]); kmpx = (px(K_21_22[0], K_21_22[1] - 1.0)[1] - c[1]) / 111.2               # Pixel je km
        # Orte
        for (lo, la), nm, t0, dx, dy, gr in ((J, "JERUSALEM", 1614.4, 16, 6, 26), ((35.30, 32.70), "NAZARETH", 1618.5, -14, -8, 21), ((35.575, 32.88), "CAPERNAUM", 1618.8, 16, -26, 21)):
            q = px(lo, la); a = ka * ramp(ta, t0, t0 + 0.4) * (1.0 if nm == "JERUSALEM" else nah)
            o.dot(q, 5.5 if nm == "JERUSALEM" else 4.5, BLAU_T, a); o.text((q[0] + dx, q[1] + dy), nm, "Inter-Bold.otf", gr, TEXT, a * (nah if nm == "JERUSALEM" else 1.0) if nm != "JERUSALEM" else a, "l" if dx > 0 else "r", 3.0)
        q = px(35.59, 32.80); o.text((q[0] + 30, q[1] + 22), "SEA OF GALILEE", "Inter-Medium.otf", 15, (110, 140, 185), ka * nah * ramp(ta, 1618.9, 1619.4), "l", 1.5)
        o.text(px(35.33, 32.97), "GALILEE", "Inter-Bold.otf", 22, TEXT_DIM, ka * nah * ramp(ta, 1618.6, 1619.2), "m", 6.0)
        # Kreis: "fits inside a circle (1620,2) 200 kilometers across (1621,6-1623,3)"
        a = ka * ramp(ta, 1619.9, 1620.3)
        if a > 0:
            r_ = 100.0 * kmpx; w = np.linspace(-math.pi / 2, 1.5 * math.pi, 181); P = np.stack([c[0] + r_ * np.cos(w), c[1] + r_ * np.sin(w)], 1)
            KG.strich(o, P, ramp(ta, 1620.0, 1621.5), BLAU_T, 3.6, a)
            a2 = a * ramp(ta, 1621.5, 1622.0); yy = c[1] + r_ * 0.36; xx = r_ * math.sqrt(1 - 0.36 ** 2)
            KG.strich(o, [(c[0] - r_, c[1] + r_ + 46), (c[0] + r_, c[1] + r_ + 46)], ramp(ta, 1621.5, 1622.2), TEXT, 2.0, a2)
            for sx in (-1, 1): o.line([(c[0] + sx * r_, c[1] + r_ + 36), (c[0] + sx * r_, c[1] + r_ + 56)], TEXT, 2.0, a2)
            o.text((c[0], c[1] + r_ + 60), "200 KM", "Inter-Bold.otf", 34, TEXT, a2, "m", 4.0)
        # Medaillon und Schilder: "a man with no office (1616,0) and no soldiers (1617,2)"
        aM = ka * pulse(ta, 1614.9, 1623.0, 0.7, 0.8)
        if aM > 0:
            KG.lupe(o, self.medaillon(), (430, 420), 190, None, 1.0, BLAU_T, None, None, ein=aM)
            o.text((430, 640), "JESUS OF NAZARETH", "Inter-Bold.otf", 28, BLAU_T, aM, "m", 3.0)
            for s, t0, yy in (("NO OFFICE", 1616.0, 690), ("NO SOLDIERS", 1617.2, 738)):
                a = aM * ramp(ta, t0 - 0.1, t0 + 0.3); o.plate((300, yy, 560, yy + 40), 0.85 * a); o.text((430, yy + 7), s, "Inter-Bold.otf", 24, TEXT, a, "m", 3.0, shadow=False)
            a = aM * ramp(ta, 1618.6, 1619.1); o.plate((250, 800, 610, 876), 0.85 * a); o.text((430, 808), "HIS ENTIRE PUBLIC LIFE", "Inter-Bold.otf", 22, AMBER, a, "m", 2.5, shadow=False)
            o.text((430, 842), "Galilee  ·  Judea  ·  the roads between", "Inter-Medium.otf", 18, TEXT, a, "m", 0.5, shadow=False)
        o.text((96, 1046), "TODAY'S COASTLINES  ·  CIRCLE SCHEMATIC", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9 * nah, "l", 1.5)

    # --------------------------------------------------------------------------------------------------- Zeitleiste und Kamera
    def leiste(self, o, ta, a):
        """Zeitleiste der Jahre oben rechts (statt der Wochenuhr)."""
        if a <= 0.004: return
        x0, x1, y = 1296, 1836, 76; o.plate((x0 - 30, 34, x1 + 30, 116), 0.85 * a); o.line([(x0, y), (x1 - 96, y)], TEXT_DIM, 2.0, a); o.line([(x1 - 70, y), (x1, y)], TEXT_DIM, 2.0, a)
        for sx in (0, 9): o.line([(x1 - 92 + sx, y + 8), (x1 - 84 + sx, y - 8)], TEXT_DIM, 2.0, a)                                             # Bruch der Achse vor "TODAY"
        P = {30: x0, 36.5: x0 + 80, 66: x0 + 300, 70: x0 + 360, 9999: x1}
        for j, s in ((30, "AD 30"), (36.5, "36/37"), (66, "66"), (70, "70"), (9999, "TODAY")):
            o.line([(P[j], y - 7), (P[j], y + 7)], TEXT_DIM, 2.0, a); o.text((P[j], y + 14), s, "Inter-Medium.otf", 15, TEXT_DIM, a, "m", 0.8, shadow=False)
        j = self.jahr(ta); xs = np.interp(min(j, 70.0), [30, 36.5, 66, 70], [P[30], P[36.5], P[66], P[70]]) if j <= 70 else P[70] + (P[9999] - P[70]) * min(1.0, (j - 70) / 1930.0)
        o.dot((xs, y), 7.0, AMBER, a)

    def jahr(self, ta):
        if ta < 1575.5: return 30 + 6.5 * ramp(ta, 1574.5, 1575.5)
        if ta < 1579.6: return 36.5 + 29.5 * ramp(ta, 1577.9, 1579.5)
        if ta < 1586.8: return 66 + 4 * ramp(ta, 1582.3, 1584.0)
        return 70 + 1930 * ramp(ta, 1586.8, 1588.4) ** 2

    def kamera(self, ta):
        if ta < 1574.0: return Cam(K_20_21[:3], *K_20_21[3:])
        return campath([(1574.0, K_20_21), (1577.6, (70, -30, 44, 620, 292, 33, 36)), (1579.4, (60, -20, 44, 700, 288, 34, 36)), (1582.4, (-150, 250, 40, 3100, 250, 40, 36)),
                        (1584.4, (-100, 200, 40, 2900, 254, 39, 36)), (1587.0, (20, 0, 46, 900, 262, 30, 36)), (1594.4, (20, 0, 44, 1150, 270, 33, 36))], ta)

    # --------------------------------------------------------------------------------------------------- Bild
    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; kp = Wt.kp
        kA = pulse(ta, 1554.75, 1574.5, 0.55, 0.6)                                           # Karte Mittelmeer
        kB = ramp(ta, 1593.5, 1594.3)                                                         # Weltkarte (bleibt bis zum Ende unter der Landkarte)
        kC = ramp(ta, 1613.9, 1614.8)                                                         # Landkarte
        zu = self.zustand(ta); cam = self.kamera(ta)
        o = None; L1 = None
        if max(kA, kB) >= 0.999:                                                              # Karte deckt alles: die Welt nicht rendern
            R.begin(cam, fog=0.00016)
        else:
            leer = ramp(ta, 1577.8, 1579.6); aL = pulse(ta, 1574.6, 1577.9, 0.6, 0.5)
            if aL > 0:
                L1 = self.kaiphas_bild(t, ta)
            dk = 1.0 - 0.30 * ramp(ta, 1584.0, 1586.0) + 0.12 * ramp(ta, 1589.0, 1593.0)
            hell = Wt.bild(cam, t, dk=dk, fog=0.00016 - 0.00007 * pulse(ta, 1579.4, 1587.0, 2.5, 2.5), sonne=SONNE, kaiphas=ta < 1577.9, volk=leer < 0.999, leer=leer, wege=1.0 - ramp(ta, 1577.8, 1579.2), ohne_klotz=ta >= 1578.6)
            self.tempel(ta, hell, dk)
            a = pulse(ta, 1574.4, 1577.4, 0.5, 1.6); R.line(Wt.l_kp, (1.0, 0.72, 0.27), 2.6, a, emis=2.2, depth="vorn", vor=0.02)
            self.kopf = self.legionen(ta, hell)
            self.brand(ta, hell); hell(dk)
            if ta < 1578.5: Wt.schluss(cam, t, staerke=0.42 * (1 - ramp(ta, 1577.6, 1578.5)))
        o = Overlay(cam)
        if max(kA, kB) < 0.999:
            # Kaiphas verliert das Amt (36/37)
            if L1 is not None:
                g_ = ramp(ta, 1575.5, 1576.5)
                if g_ > 0: L1 = Image.blend(L1, L1.convert("L").convert("RGB").point(lambda v_: int(v_ * 0.9)), 0.45 * g_)
                q = cam.px((kp[0], kp[1], kp[2] + 2.0)); aL = pulse(ta, 1574.6, 1577.9, 0.6, 0.5)
                KG.lupe(o, L1, (1420, 560), 200, q, 1.0, AMBER if g_ < 0.5 else (150, 150, 150), "CAIAPHAS", "removed from office" if ta >= 1575.3 else "high priest", seite="u", ein=aL)
            a = pulse(ta, 1574.5, 1577.8, 0.4, 0.4); KG.tafel(o, "AD %d" % int(self.jahr(ta)) if self.jahr(ta) < 36.4 else "AD 36/37", "Caiaphas loses his office", a, gross=44, breite=470); KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 18.95", a)
            # Aufstand und Zerstoerung
            j = self.jahr(ta); a = pulse(ta, 1577.9, 1593.4, 0.4, 0.5)
            if a > 0:
                if ta < 1586.8: s = "AD %d" % int(round(j))
                else: s = "AD %d" % int(round(j)) if j < 1999 else "TODAY"
                unter = ("the great revolt against Rome" if ta < 1582.3 else ("Rome comes with four legions" if ta < 1584.1 else ("the temple is burned to the ground" if ta < 1586.7 else "never rebuilt"))) if ta >= 1579.5 else "forty years on"
                KG.tafel(o, s, unter, a, gross=44, breite=520, farbe=RED if 1579.5 <= ta < 1586.8 else None)
                KG.quelle(o, "JOSEPHUS  ·  JEWISH WAR 5–6  ·  MARCH AND FIRE COMPRESSED INTO SECONDS", a * ramp(ta, 1582.0, 1582.6))
            if getattr(self, "kopf", None):
                a = pulse(ta, 1582.4, 1587.0, 0.4, 0.6)
                for i, kq in enumerate(self.kopf[:3]): KG.schild(o, kq, "ROMAN LEGIONS" if i == 0 else "LEGION", a if i == 0 else a * 0.0, dx=80, dy=-70, size=26, fill=RED)
            KG.schild(o, (self.mitte[0], self.mitte[1], HOF + 70), "THE TEMPLE", pulse(ta, 1584.2, 1586.4, 0.3, 0.5), dx=-120, dy=-90, size=26, fill=TEXT)
            # "He handed over one man so that wouldn't happen (1589,0-1592,1). It happened anyway (1592,5-1593,6)."
            a = pulse(ta, 1589.0, 1593.6, 0.4, 0.4)
            if a > 0:
                o.plate((560, 150, 1360, 290), 0.88 * a); o.text((960, 166), "ONE MAN, SO THE WHOLE NATION WOULD NOT PERISH", "Inter-Bold.otf", 25, AMBER, a, "m", 1.6, shadow=False)
                o.text((960, 206), "his reasoning that week  ·  John 11:50", "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 0.5, shadow=False)
                o.text((960, 240), "IT HAPPENED ANYWAY.", "Inter-Bold.otf", 30, RED, a * ramp(ta, 1592.4, 1592.8), "m", 3.0, shadow=False)
            self.leiste(o, ta, pulse(ta, 1574.3, 1593.6, 0.5, 0.5))
        if kA > 0: self.mittelmeer(o, ta, kA)
        if kB > 0 and kC < 0.999: self.weltkarte(o, ta, kB)
        if kC > 0: self.land(o, ta, kC)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

if __name__ == "__main__": run(Szene())
