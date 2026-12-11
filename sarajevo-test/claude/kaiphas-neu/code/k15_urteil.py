"""k15 – Freitag, Vormittag: das Urteil (19:18,0–20:22,6). Pilatus laesst den Gefangenen herausbringen und setzt sich auf den Richterstuhl, draussen
auf dem gepflasterten Platz (Joh 19,13). Vier Gruende stehen um ihn: "Koenig" genannt · am Passa · nach einem Aufstand · die Anklaeger drohen mit
dem Kaiser. Urteil: Kreuzigung (Joh 19,16). Die Soldaten fuehren ihn noch einmal hinein, in den Innenhof; die ganze Wache wird zusammengerufen
(Mk 15,16). 5. RUNDE (Wunsch des Nutzers): die Geisselung ist jetzt zu sehen, stilisiert – am Pfahl, mit nacktem Oberkoerper (Lendentuch), zwei
Soldaten holen abwechselnd aus (Mk 15,15; Joh 19,1; Geisselung vor der Kreuzigung: Josephus, Bell. 2.306; 5.449); danach dunkelrote Striemen auf
Ruecken und Schultern. Der Spott: Purpurmantel umgehaengt, Kranz aus Dornen, Kniefall ZU IHM HIN, "Heil dir, Koenig der Juden" (Mk 15,17-19).
Dann "zogen sie ihm seine eigenen Kleider wieder an" (Mk 15,20) und fuehren ihn hinaus: durch die Tuer des Hofs, durch dasselbe Tor auf die
Terrasse, am (jetzt leeren) Richterstuhl vorbei. Kurz vor neun (Mk 15,25: dritte Stunde).
ANFANG: exakt K_14_15 = (Mitte PALAST_PLATZ, Platzhoehe + 2; 90 m, az 100, el 34, fov 36), Sonne (104, 30), keine Blende. Tor ZU, Pilatus an der
        Bruestung, elf Anklaeger an der Linie, 330 Leute auf dem Platz ALS FIGUREN (keine Kloetze mehr; k14 zeichnet dieselben mit Volk.draw).
ENDE:   exakt K_15_16 = (Mitte PALAST_PLATZ, Platzhoehe + 10; 420 m, az 200, el 42, fov 36), Sonne (108, 36), keine Blende. Schlussbild: der
        Gefangene im EIGENEN Gewand (helles Kleid, blauer Mantel, dunkle Flecken am Ruecken, Dornenkranz, Haende vorn gebunden) geht auf der
        Terrasse nach Norden, gerade westlich neben dem Richterstuhl (rund x1 + 4,45 / yT + 5,5), 1,9 m/s; ein Soldat 1,4 m vor ihm, drei hinter
        ihm (1,4 / 2,8 / 4,2 m). Der Richterstuhl ist LEER (Pilatus ist nach dem Urteil aufgestanden und ins Tor gegangen), das Tor ist wieder zu.
        140 Leute auf dem Platz (aus 420 m als Kloetze – der Wechsel Figur/Klotz liegt jenseits von 300 m).
ANNAHMEN:
  - Praetorium = Palast des Herodes (heute ueberwiegende Ansicht; nicht gesichert). Platz, Terrasse, Tor, Richterstuhl (bema) wie in k13.
    Die Torfluegel (Holz, nach aussen) sind hier ergaenzt; im Stadtmodell ist das Tor nur eine dunkle Flaeche.
  - "Innenhof" = Saeulenhof des Nordfluegels (im Bild: "location assumed"). Der Pfahl steht an der Nordseite vor der Saeulenhalle, die Tuer in
    der Nordwand: frei gestaltet. Der Weg vom Tor in den Hof fuehrt durch den Fluegel und ist nicht zu sehen (duenne blaue Linie ueber den
    Daechern); die Zeit dafuer ist gerafft (rund 1,2 s statt etwa einer Minute).
  - Zahl der Soldaten (rund 40 statt einer ganzen Kohorte, Mk 15,16 "speira"), zwei Geisselnde, Zahl der Schlaege (sieben im Bild), fuenf
    Kniende, Reihenfolge der Handgriffe: frei gestaltet nach Mk 15,15-20. Geissel: kurzer Griff mit drei Riemen (flagrum).
  - Der Mantel: Purpur (Mk/Joh; Mt: scharlachrot = Soldatenmantel) – hier ein rotvioletter Soldatenmantel. Der Kranz als geflochtener Ring.
  - Nach dem Spott traegt er wieder das eigene Gewand (Mk 15,20). Der Kranz bleibt auf dem Kopf: Mt 27,31 / Mk 15,20 nennen nur den Mantel –
    ANNAHME (so auch die Bildtradition). Die Flecken am Ruecken sind Andeutung, kein Befund.
  - Vier Soldaten als Geleit (Joh 19,23: vier Teile der Kleider). Zahl der Leute auf dem Platz (einige Hundert), dass die Priester nach dem
    Urteil gehen und dass Pilatus danach hineingeht: angenommen.
PRUEFUNG: Szene.log sammelt je Bild alle Figurenorte; kn/r5/k1415_abstand.py prueft sie in 0,5-s-Schritten gegen Saeulen, Waende, Richterstuhl.
python3 code/k15_urteil.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen
import k_gemein as KG

A0, A1 = 1158.0, 1222.6      # TONSPUR (quellen/wortzeiten-900-1777s.json): "Pilate has the prisoner brought out" 1158,5 – "shortly before nine" 1222,3
BERN = (1.0, 0.72, 0.27); ROT = (0.72, 0.12, 0.09); PURPUR = (0.50, 0.11, 0.30)
_PM = ((stadt.PALAST_PLATZ[0] + stadt.PALAST_PLATZ[2]) / 2, (stadt.PALAST_PLATZ[1] + stadt.PALAST_PLATZ[3]) / 2)
def sonne(ta): return float(np.interp(ta, [A0, A1], [104.0, 108.0])), float(np.interp(ta, [A0, A1], [30.0, 36.0]))

T_RAUS0, T_RAUS1 = 1158.3, 1161.5        # "has the prisoner brought out"
T_SITZ = 1162.1                          # "takes his place on the judgment seat"
T_URTEIL = 1174.7                        # "The sentence is crucifixion"
T_REIN0, T_REIN1 = 1180.5, 1183.6        # "the soldiers take him back inside"
T_HOF0, T_SAEULE = 1185.7, 1189.8        # im Hof sichtbar – am Pfahl
T_SPOTT = 1197.6
T_MANTEL, T_KRANZ, T_KNIE, T_AUF, T_AB = 1199.5, 1201.8, 1203.0, 1211.2, 1213.1
T_WEG, T_TOR2 = 1214.2, 1215.6           # "lead him out" – "through the same gate"


def glatt_s(keys, ta, b=0.4):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def _helm(g):
    hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.56), 0.0, 18, 10), innen.tr(hd[0] - hr * 0.08, hd[1], hd[2] + hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))

def soldat(walk=None, reach=None, waffen=True, turn=0.0):
    """Hilfstruppen-Soldat wie in k13 (rote Tunika, Kettenhemd, Helm); waffen=False: ohne Schild und Lanze, reach frei."""
    sx, sy = 0.24, -0.27
    if reach is None and waffen: reach = ((0.17, 0.30, 1.06), (sx - 0.045, sy, 1.12))
    g = innen.figur(h=1.74, coat=ROT, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), walk=walk, reach=reach, turn=turn)
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in ROT)); innen.add(g, rk, innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))
    _helm(g)
    if waffen:
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.58, 0.16, 0.10), 0.0, 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.70, 0.62, 0.36), 0.0, 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))
        innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)
    return g

def soldat_kniet():
    g = innen.figur(h=1.74, coat=ROT, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), kneel=True, nod=0.25,
                    arms=((0.35, 0.5), (0.9, 0.9))); _helm(g); return g

def pilatus(walk=None, **kw):
    """Pilatus wie in k02/k13: weisse Tunika mit zwei schmalen Purpurstreifen, roter Mantel ueber der linken Schulter; bartlos, kurzes Haar."""
    weiss = (0.94, 0.93, 0.88); purpur = (0.45, 0.10, 0.38); mantel = (0.56, 0.13, 0.10); orig = innen.figur
    def fig(**k2):
        g = orig(**k2); s_ = k2.get("h", 1.75) / 1.75
        if not k2.get("sit"):
            for k in (-1, 1):
                P = [(g.T @ np.array([x_ * s_, k * y_ * s_, z_ * s_, 1.0]))[:3] for (x_, y_, z_) in ((0.118, 0.060, 0.55), (0.142, 0.068, 0.40), (0.148, 0.074, 0.22), (0.150, 0.078, 0.10))]
                for a_, b_ in zip(P, P[1:]): innen.limb(g, a_, b_, 0.014, 0.014, purpur, 6)
        return g
    innen.figur = fig
    try:
        if walk is None and "arms" not in kw and "reach" not in kw and "sitz" not in kw: kw["arms"] = ((0.05, 0.3), (0.05, 0.3))
        f = KG.gewandfigur(1.76, weiss, bart=None, haar=(0.26, 0.21, 0.16), saum=purpur, ueberwurf=mantel, walk=walk, sandalen=(0.34, 0.22, 0.14), **kw)
    finally: innen.figur = orig
    return f

def jesus(walk=None, mantel="blau", kranz=False, gebunden=True, saeule=False, **kw):
    """Der Gefangene: Haende vorn gebunden (wie k11/k13). mantel: "blau" (eigener), "purpur" (Soldatenmantel), None. saeule: Haende am Pfahl.
    kranz: schlichter geflochtener Ring um den Kopf."""
    mw = dict(ueberwurf=KG.JESUS_MANTEL if mantel == "blau" else PURPUR if mantel == "purpur" else None)
    if saeule: j = KG.jesus_figur(walk=None, reach=((0.36, 0.07, 1.30), (0.36, -0.07, 1.30)), nod=0.18, **mw); return j
    if not gebunden: return KG.jesus_figur(walk=walk, **mw, **kw)
    j = KG.jesus_figur(walk=walk, reach=((0.235, 0.050, 0.90), (0.235, -0.050, 0.90)), nod=kw.pop("nod", 0.06), **mw, **kw); seil = (0.72, 0.60, 0.38)
    for dx in (-0.028, 0.0, 0.028): innen.limb(j, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, seil, 12)
    innen.limb(j, (0.25, 0.0, 0.95), (0.25, 0.0, 0.855), 0.022, 0.022, seil, 8)
    if kranz:
        hr = j.hr; a = np.linspace(0, 2 * math.pi, 9); t = Geo(); t.revolve([(hr * (1.04 + 0.11 * math.cos(x)), hr * (0.36 + 0.11 * math.sin(x))) for x in a], 22, (0.40, 0.30, 0.17)); innen.add(j, t, j.Hd)
        rg = np.random.default_rng(5)
        for w in np.linspace(0, 2 * math.pi, 15)[:-1]:                                       # kurze Zweigenden
            p0 = np.array([hr * 1.08 * math.cos(w), hr * 1.08 * math.sin(w), hr * 0.38]); p1 = p0 * np.array([1.16, 1.16, 1.0]) + np.array([0, 0, hr * rg.uniform(0.02, 0.2)])
            innen.limb(j, (j.Hd @ np.append(p0, 1))[:3], (j.Hd @ np.append(p1, 1))[:3], 0.012, 0.004, (0.34, 0.26, 0.15), 5)
    return j

def wache(walk=None, **kw):
    return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=walk, sandalen=(0.30, 0.2, 0.13), **kw)

PRIESTER = [dict(kleid=(0.90, 0.88, 0.80), kopf=(0.93, 0.91, 0.85), kopfart="turban", bart=(0.62, 0.60, 0.58), ueberwurf=(0.30, 0.34, 0.48)),
            dict(kleid=(0.82, 0.78, 0.66), kopf=(0.40, 0.30, 0.42), bart=(0.24, 0.20, 0.16), ueberwurf=(0.56, 0.30, 0.24)),
            dict(kleid=(0.93, 0.92, 0.86), kopf=(0.86, 0.84, 0.78), kopfart="tuch", bart=(0.72, 0.70, 0.66), mantel=(0.36, 0.30, 0.22))]
def priester(i, walk=None, **kw):
    a = dict(PRIESTER[i]); kl = a.pop("kleid"); a.update(kw); return KG.gewandfigur(1.68 + 0.03 * i, kl, walk=walk, sandalen=(0.30, 0.2, 0.13), **a)


class Szene:
    name = "k15"; DUR = A1 - A0; out = "k15_urteil.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.G = G = Wt.G
        self.zp = zp = float(G.zplatz); self.zt = zp + 3.2; self.x1 = x1 = stadt.PALAST[2]; self.yT = yT = stadt.PALAST_TERRASSE[1]
        x0, y0, _, y1 = stadt.PALAST; self.zb = zb = float(G.h(-700, -360)) + 1.5; yk = y1 - 50.0; yn0, yn1 = yk - 87.0, yk - 5.0
        self.hof = (x0 + 27.0, yn0 + 15.0, x1 - 27.0, yn1 - 15.0); cx = (self.hof[0] + self.hof[2]) / 2; cy = (self.hof[1] + self.hof[3]) / 2
        self.C = (cx, cy - 13.5)                                                          # der Pfahl: suedlich des Beckens (ANNAHME)
        self.PM = (self.C[0] + 2.6, self.C[1] - 0.3)                                      # wo er beim Spott steht
        self.bema = (x1 + 6.3, yT + 5.6); self.JT = (x1 + 5.6, yT - 1.6)                  # Richterstuhl (wie k13); wo der Gefangene auf der Terrasse steht
        self.K_14_15 = (_PM[0], _PM[1], zp + 2.0, 90.0, 100.0, 34.0, 36.0)
        self.K_15_16 = (_PM[0], _PM[1], zp + 10.0, 420.0, 200.0, 42.0, 36.0)
        self._wege(); self._figuren(); self._kulisse(); self._kamera()
        self.p_b = KG.Punkte(Wt, 2); self.p_v = KG.Punkte(Wt, 400, figur=True)

    # -------------------------------------------------------------------------------------------- Boden
    def zc(self, y): return self.zb + (0.18 if y > self.hof[1] + 8.5 else 0.10)
    def boden(self, x, y):
        """Platz, Treppen, Terrasse (wie k13)."""
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; x1 = self.x1; yT = self.yT; zp, zt = self.zp, self.zt
        if x < x1 - 0.3: return zt + 0.04
        if x <= x1 + 9.0 and abs(y - yT) <= 13.0: return zt + 0.04
        if x <= x1 + 4.5:
            for sg in (-1, 1):
                d = sg * (y - yT) - 13.0
                if 0.0 < d <= 5.6: return zt - 0.4 * (int(d / 0.8) + 1)
        return zp + 0.03

    # -------------------------------------------------------------------------------------------- Wege des Gefangenen
    def _wege(self):
        x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM; tor = (x1 - 1.5, yT); hofein = (self.hof[2] + 12.0, C[1] + 12.0)
        W_ = lambda L, n=2: KG.weg(KG.glatt(np.array(L, float), n), 0.25)[0]
        self.seg = [  # (t0, t1, Punkte, Ort ("t" Terrasse, "h" Hof), versteckt)
            (T_RAUS0, T_RAUS1, W_([tor, (x1 + 1.2, yT), (x1 + 3.9, yT - 0.6), self.JT]), "t", False),
            (T_REIN0, T_REIN1, W_([self.JT, (x1 + 3.9, yT - 0.6), (x1 + 1.2, yT), tor]), "t", False),
            (T_REIN1, T_HOF0, W_([tor, hofein, (C[0] + 15.0, C[1] + 2.5), (C[0] + 9.6, C[1])], 1), "h", True),
            (T_HOF0, T_SAEULE, W_([(C[0] + 9.6, C[1]), (C[0] + 0.66, C[1])], 0), "h", False),
            (T_SPOTT, T_SPOTT + 0.9, W_([(C[0] + 0.66, C[1]), PM], 0), "h", False),
            (T_WEG, T_WEG + 0.9, W_([PM, (PM[0] + 2.0, PM[1] + 0.6)], 0), "h", False),
            (T_WEG + 0.9, T_TOR2, W_([(PM[0] + 2.0, PM[1] + 0.6), (C[0] + 15.0, C[1] + 2.5), hofein, tor], 1), "h", True),
            (T_TOR2, T_TOR2 + 100.0, W_([tor, (x1 + 1.2, yT), (x1 + 4.3, yT + 1.6), (x1 + 4.3, yT + 9.6), (x1 + 2.2, yT + 13.0), (x1 + 1.4, yT + 19.0), (x1 + 1.4, yT + 60.0)], 2), "t", False)]
        self.blick = {0: 0.0, 1: None, 2: None, 3: math.pi, 4: -math.pi / 2, 5: None, 6: None, 7: None}        # Blick, wenn er am Ende eines Abschnitts steht
        self.l_in = self.R.lines(np.array([(p[0], p[1], self.zb + 17.5) for p in self.seg[2][2]]))
        self.lang = [float(np.sum(np.linalg.norm(np.diff(s[2], axis=0), axis=1))) for s in self.seg]

    def gef(self, ta, ds=0.0):
        """Der Gefangene: (x, y, z, ang, strecke, steht, versteckt, abschnitt). ds: Versatz entlang des Wegs (Begleiter)."""
        i = 0
        for k, s in enumerate(self.seg):
            if ta >= s[0]: i = k
        t0, t1, P, ort, verst = self.seg[i]; L = self.lang[i]
        if i == len(self.seg) - 1: s_ = 1.95 * (ta - t0) * ease(ramp(ta, t0 - 0.2, t0 + 0.8)) if False else 1.95 * (ta - t0)
        else: u = ramp(ta, t0, t1); s_ = L * (u * u * (3 - 2 * u) if not verst else u)
        s_ = float(np.clip(s_ + ds, 0.0, L)); q, w = KG.auf_weg(P, s_); steht = (ta >= t1 and i != len(self.seg) - 1) or ta < self.seg[0][0]
        if ta < self.seg[0][0]: q = P[0]; w = 0.0
        if steht and ta >= t1 and self.blick[i] is not None and ds == 0.0: w = w + ((self.blick[i] - w + math.pi) % (2 * math.pi) - math.pi) * ease(ramp(ta, t1 - 0.1, t1 + 0.6))
        z = self.zc(q[1]) if ort == "h" else self.boden(q[0], q[1]); base = sum(self.lang[:i])
        return float(q[0]), float(q[1]), z, w, base + s_, steht, verst and t0 <= ta < t1, i

    # -------------------------------------------------------------------------------------------- Figuren
    def _figuren(self):
        Wt = self.W; R = self.R; x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM
        G_ = lambda fn, steh=None, n=12: KG.Geher(Wt, fn, n=n, schritt=1.4, steh=steh)
        self.g_j = G_(lambda ph: jesus(ph), jesus(None)); self.g_rom = G_(soldat, soldat(None)); self.g_pil = G_(pilatus, pilatus(None))
        self.g_kai = G_(lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), KG.kaiphas_figur(nod=-0.10), 8); self.g_wache = G_(wache, wache(None, arms=((0.05, 0.3), (0.05, 0.3))), 8)
        self.g_pr = [G_(lambda ph, i=i: priester(i, ph), priester(i, None, arms=((0.05, 0.3), (0.05, 0.3)), nod=-0.04 * i), 8) for i in range(3)]
        M = R.mesh
        self.m_pil_sitz = M(pilatus(None, sitz=0.54, arms=((0.55, 0.9), (0.55, 0.9)), lean=0.02)); self.m_pil_urteil = M(pilatus(None, sitz=0.54, reach=(None, (0.30, -0.50, 1.50)), lean=0.06, nod=0.05))
        self.m_j_saeule = M(jesus(None, mantel=None, saeule=True)); self.m_j_ohne = M(jesus(None, mantel=None))
        self.m_j_purpur = M(jesus(None, mantel="purpur", nod=0.0)); self.m_j_kranz = M(jesus(None, mantel="purpur", kranz=True, nod=0.0))
        self.m_s_ohne = M(soldat(None, reach=((0.10, 0.28, 0.95), (0.10, -0.28, 0.95)), waffen=False))
        self.m_s_arm = M(soldat(None, reach=((0.12, 0.28, 0.98), (0.02, -0.34, 2.02)), waffen=False))
        self.m_s_beide = M(soldat(None, reach=((0.46, 0.20, 1.50), (0.46, -0.20, 1.50)), waffen=False)); self.m_s_hand = M(soldat(None, reach=((0.12, 0.28, 0.98), (0.52, -0.10, 1.66)), waffen=False))
        self.m_s_knie = M(soldat_kniet())
        # die Wache im Hof: Ring um den Pfahl (Luecke nach Osten, damit man hineinsieht) – jeder kommt aus dem Hof heran
        r = np.random.default_rng(15); self.ring = []; hx0, hy0, hx1, hy1 = self.hof
        for (n, rad) in ((13, 5.4), (17, 7.3), (12, 9.1)):
            for k in range(n):
                th = 2 * math.pi * (k + 0.5 * (rad > 6)) / n + r.uniform(-0.05, 0.05); d = (th + math.pi) % (2 * math.pi) - math.pi
                if abs(d) < math.radians(62 if rad < 8 else 40): continue
                p = np.array([C[0] + rad * math.cos(th), C[1] + rad * math.sin(th)]); p[1] = min(p[1], hy0 + 22.2)
                aus = r.uniform(7.0, 15.0); q = p + aus * np.array([math.cos(th), math.sin(th)])
                if q[1] > hy0 + 21.3: q = np.array([C[0] + (rad + aus) * 1.7 * math.cos(th), hy0 + 21.3 - r.uniform(0, 2.5)])
                q[1] = max(q[1], hy0 + 1.5); q[0] = float(np.clip(q[0], hx0 + 2, hx1 - 2)); self.ring.append((p, q, 1186.9 + r.uniform(0, 0.9), r.uniform(0, 1.4), th))
        # der Spott: fuenf, die vor ihm knien (suedlich, Blick zu ihm), einer mit dem Mantel (hinter ihm), einer mit dem Kranz (neben ihm)
        self.knier = [(PM[0] + 2.35 * math.sin(a), PM[1] - 2.35 * math.cos(a) - 0.1 * (k % 2), math.pi / 2 - a, T_KNIE + 0.13 * k) for k, a in enumerate(np.radians([-52, -27, -3, 22, 48]))]
        # der Platz: die Anklaeger vorn an der Linie (wie k13), dahinter Leute (Kloetze)
        self.XL = x1 + 13.0; xk = self.XL + 3.6
        spots = [(xk, yT - 0.5, "k"), (xk + 1.5, yT + 2.3, 0), (xk + 1.3, yT - 3.2, 1), (xk + 3.4, yT + 0.6, 2), (xk + 3.1, yT + 4.6, 1), (xk + 3.3, yT - 5.4, 0), (xk + 5.4, yT - 2.2, 2), (xk + 5.6, yT + 2.8, 0),
                 (xk + 7.4, yT - 5.0, 1), (xk + 8.0, yT + 5.6, "w"), (xk + 8.4, yT - 8.6, "w")]
        self.priester = [(x, y, art, 1178.9 + 0.35 * i + (1.6 if art == "k" else 0.0), r.uniform(-0.5, 0.5)) for i, (x, y, art) in enumerate(spots)]; self.kspot = (xk, yT - 0.5)
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; P = []
        while len(P) < 330:
            p = np.array([r.uniform(xk + 10.5, c_ - 1.5), r.uniform(b_ + 3, d_ - 3)]); p[0] = xk + 10.5 + (p[0] - xk - 10.5) ** 1.35 / (c_ - 1.5 - xk - 10.5) ** 0.35
            if all(np.hypot(*(p - q)) > 0.75 for q in P[-60:]): P.append(p)
        self.volk = np.array([(p[0], p[1], self.zp + 0.03) for p in P]); pal = np.array([(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)])
        self.volk_c = pal[r.integers(0, 6, len(P))] * r.uniform(0.85, 1.1, (len(P), 1)); self.volk_g = r.uniform(1.0, 1.16, len(P))
        # dieselben Leute als Figuren (wenn die Kamera nah ist): je Farbe Mann/Frau als Exemplar-Netz, Blick zur Terrasse; Orte/Farben = die Kloetze
        vi = np.argmin(np.linalg.norm(self.volk_c[:, None] / np.linalg.norm(self.volk_c, axis=1)[:, None, None] - (pal / np.linalg.norm(pal, axis=1)[:, None])[None], axis=2), axis=1)
        ton = np.clip(self.volk_c.sum(1) / pal[vi].sum(1), 0.85, 1.1); art = vi * 2 + (np.arange(len(P)) % 3 == 0); self.vf = []
        for k in range(12):
            ix = np.where(art == k)[0]
            if not len(ix): continue
            g = Geo(); innen.put(g, KG.pilger_figur(k // 2, frau=bool(k % 2), turn=(0.25, -0.2, 0.0, 0.3, -0.3, 0.1)[k // 2] * (1 - 2 * (k % 2)), nod=-0.04), 0, 0, 0, math.pi)
            I = np.concatenate([self.volk[ix], (self.volk_g[ix] / 1.1)[:, None], np.repeat(ton[ix][:, None], 3, 1)], 1).astype(np.float32); self.vf.append((R.mesh(g, instances=I), ix, I))

    def _kulisse(self):
        R = self.R; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo()
        for (x, y, a) in ((x1 + 0.9, yT - 3.3, 0.0), (x1 + 0.9, yT + 3.3, 0.0), (x1 + 8.0, yT - 11.6, 0.0), (x1 + 8.0, yT + 11.6, 0.0)): innen.put(g, soldat(None), x, y, zt, a)
        for (x, y, a) in ((x1 + 6.2, yT + 13.0 + 6.6, 0.15), (x1 + 3.4, yT + 13.0 + 6.9, -0.1)): innen.put(g, soldat(None), x, y, zp, a)
        bx, by = self.bema; innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)        # Richterstuhl wie k13
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        # der Pfahl im Hof (niedrige Saeule mit Ring; ANNAHME)
        C = self.C; zc = self.zc(C[1]); s_ = Geo(); s_.revolve([(0.30, 0.0), (0.30, 0.12), (0.21, 0.16), (0.19, 1.62), (0.25, 1.66), (0.25, 1.76), (0.01, 1.78)], 18, (0.78, 0.74, 0.66)); innen.put(g, s_, C[0], C[1], zc)
        self.m_kul = R.mesh(g)
        self.l_lin = R.lines(np.array(KG.weg(np.array([(x1 + 0.6, yT - 20.6, zp + 0.06), (self.XL, yT - 20.6, zp + 0.06), (self.XL, yT + 20.6, zp + 0.06), (x1 + 0.6, yT + 20.6, zp + 0.06)]), 0.5)[0]))

    # -------------------------------------------------------------------------------------------- Kamera
    def _kamera(self):
        zp, zt = self.zp, self.zt; x1 = self.x1; yT = self.yT; bx, by = self.bema; C = self.C; zc = self.zc(C[1]); PM = self.PM
        self.keys = [(A0, self.K_14_15), (1161.6, (x1 + 7, yT + 2, zt + 1.2, 50, 140, 28, 36)), (1165.6, (bx, yT + 3, zt + 1.3, 28, 204, 20, 36)), (1171.6, (bx + 0.4, by - 2.0, zt + 1.3, 20, 246, 17, 36)),
                     (1175.6, (bx, by - 2.6, zt + 1.35, 14.5, 263, 23, 36)), (1178.6, (bx, by - 2.6, zt + 1.35, 15.5, 268, 23, 36)), (1181.2, (x1 + 8, yT + 1, zt + 1.2, 33, 281, 23, 36)),
                     (1184.0, (x1 + 1, yT, zt + 3, 52, 286, 40, 36)), (1186.8, (C[0] + 9, C[1] + 3, zc + 1, 80, 300, 52, 36)), (1189.8, (C[0], C[1], zc + 1.2, 60, 318, 50, 36)),
                     (1192.0, (C[0], C[1] + 3, zc + 1, 96, 338, 71, 36)), (1196.8, (C[0], C[1] + 4, zc + 1, 108, 350, 76, 36)), (1199.6, (PM[0], PM[1], zc + 1.2, 42, 296, 37, 36)),
                     (1203.4, (PM[0] + 0.4, PM[1] - 0.6, zc + 1.2, 24, 281, 27, 36)), (1210.6, (PM[0] + 0.4, PM[1] - 0.6, zc + 1.2, 27, 273, 30, 36)), (1214.0, (PM[0] + 3, PM[1], zc + 1.2, 46, 284, 45, 36)),
                     (1216.6, (x1 + 3, yT + 1, zt + 1.5, 44, 262, 30, 36)), (1219.6, (x1 + 5, yT + 6, zt + 1.5, 40, 238, 28, 36)), (A1, self.K_15_16)]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Zeichnen
    def pil(self, ta):
        """Pilatus: (x, y, z, ang, strecke, art) – art: "geht", "steht", "sitzt", "urteil"."""
        x1 = self.x1; yT = self.yT; bx, by = self.bema; zt = self.zt + 0.04; p0 = np.array([x1 + 7.6, yT + 1.0]); p1 = np.array([bx - 0.05, by]); L = float(np.linalg.norm(p1 - p0))
        u = ease(ramp(ta, 1159.7, 1161.9)); q = p0 + (p1 - p0) * u; w = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); z = zt + 0.26 * ramp(u * L, L - 1.5, L - 1.1)
        if ta < 1159.7: return q[0], q[1], zt, 0.0, 0.0, "steht"
        if ta < T_SITZ - 0.15: return q[0], q[1], z, w, u * L, "geht"
        return bx - 0.05, by, zt + 0.26, 0.0, L, "urteil" if T_URTEIL - 0.3 < ta < 1179.6 else "sitzt"

    def j_netz(self, ta, i):
        if T_SAEULE <= ta < T_SPOTT: return self.m_j_saeule
        if T_SPOTT <= ta < T_MANTEL: return self.m_j_ohne
        if T_MANTEL <= ta < T_KRANZ: return self.m_j_purpur
        if T_KRANZ <= ta < T_AB: return self.m_j_kranz
        return None

    def figuren(self, ta, hell, heller=1.0, cam=None, lupe=False):
        R = self.R; hell(heller); P = innen.place; x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM
        x, y, z, w, st, steht, verst, i = self.gef(ta)
        if not verst:
            m = self.j_netz(ta, i)
            if m is not None and (steht or i == 4): R.draw(m, M=P(x, y, z, w))
            else: self.g_j.draw(x, y, z, w, st, stehend=steht)
        # Begleiter: zwei Soldaten (auf der Terrasse), vier beim Hinausfuehren
        if i in (0, 1, 3, 7) and not verst:
            for k, ds in enumerate(((1.35, -1.35) if i != 7 else (1.4, -1.4, -2.8, 2.8))):
                if i == 3 and ds > 0: continue
                xx, yy, zz, ww, ss, st2, _, _ = self.gef(ta, ds)
                if i == 0 and ta > T_RAUS1 + 0.2: xx, yy = (x + 0.2, y - 1.3) if k == 0 else (x - 1.3, y - 0.5); ww = 0.0; zz = z
                if i in (0, 1) and ta >= T_REIN0 and ta < T_REIN0 + 0.01: pass
                if i == 3 and ta >= T_SAEULE: continue
                self.g_rom.draw(xx, yy, zz, ww, ss, stehend=steht)
        # Pilatus
        px, py, pz, pw, ps, art = self.pil(ta)
        if art == "geht": self.g_pil.draw(px, py, pz, pw, ps)
        elif art == "steht": self.g_pil.draw(px, py, pz, pw, 0.0, stehend=True)
        else: R.draw(self.m_pil_urteil if art == "urteil" else self.m_pil_sitz, M=P(px, py, pz, pw))
        # die Anklaeger: bis zum Urteil an der Linie, dann wenden sie sich und gehen
        if ta < 1200 and (cam is None or float(np.hypot(cam.eye[0] - x1, cam.eye[1] - yT)) < 400):
            for (qx, qy, art_, tg, dy) in self.priester:
                g = self.g_kai if art_ == "k" else self.g_wache if art_ == "w" else self.g_pr[art_]
                d = max(0.0, ta - tg); dreh = ease(ramp(d, 0.0, 1.1)); s = 1.15 * max(0.0, d - 0.8) * ramp(d, 0.8, 1.6); ang = math.pi * (1.0 - dreh) + dy * 0.25 * dreh
                g.draw(qx + s * math.cos(dy * 0.25), qy + s * math.sin(dy * 0.25), self.zp + 0.03, ang, s, stehend=s <= 0.01)
        # der Hof
        zc = self.zc(C[1])
        if T_REIN1 - 1.0 < ta < T_TOR2 + 0.5:
            for (p, q, t0, ph, th) in self.ring:
                d = float(np.linalg.norm(p - q)); u = ramp(ta, t0, t0 + d / 3.1); u = u * u * (3 - 2 * u); xy = q + (p - q) * u; blick = math.atan2(C[1] - xy[1], C[0] - xy[0])
                self.g_rom.draw(xy[0], xy[1], self.zc(xy[1]), blick, ph + u * d, stehend=(u <= 0 or u >= 1))
            if T_SAEULE - 0.6 <= ta < T_SPOTT:                                                   # zwei am Pfahl; einer hebt den Arm (nur aus der Hoehe zu sehen)
                arm = (1190.3 < ta < 1191.5) or (1193.2 < ta < 1194.3)
                R.draw(self.m_s_arm if arm else self.m_s_ohne, M=P(C[0] + 1.3, C[1] + 1.9, zc, -2.2)); R.draw(self.m_s_ohne, M=P(C[0] + 1.3, C[1] - 1.9, zc, 2.2))
            if T_SPOTT <= ta < T_WEG + 0.6:
                R.draw(self.m_s_beide if (T_MANTEL - 1.1 < ta < T_MANTEL + 0.5 or T_AB - 0.8 < ta < T_AB + 0.4) else self.m_s_ohne, M=P(PM[0] + 0.05, PM[1] + (0.62 if (T_MANTEL - 1.1 < ta < T_MANTEL + 0.5 or T_AB - 0.8 < ta < T_AB + 0.4) else 1.25), zc, -math.pi / 2))
                kz = T_KRANZ - 0.9 < ta < T_KRANZ + 0.5; R.draw(self.m_s_hand if kz else self.m_s_ohne, M=P(PM[0] - (0.78 if kz else 1.5), PM[1] - 0.25, zc, 0.15))
                for (kx, ky, ka, tk) in self.knier:
                    R.draw(self.m_s_knie if tk <= ta < T_AUF + (tk - T_KNIE) else self.m_s_ohne, M=P(kx, ky, zc, ka))
        R.draw(self.m_kul); hell(1.0)

    def welt(self, cam, ta, t, **kw):
        return self.W.bild(cam, t, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True, **kw)

    def volk_nah(self, ta, cam):
        """0 = Kloetze (Anfang wie k14-Ende, Schluss wie k16-Anfang, und in der Ferne), 1 = Figuren (Kamera naeher als ~120 m). Weich, >= 1 s."""
        d = float(np.linalg.norm(np.asarray(cam.eye, float) - np.array([self.kspot[0] + 14.0, self.yT, self.zp])))
        return float(ease(ramp(ta, A0 + 0.35, A0 + 1.75)) * (1.0 - ease(ramp(d, 95.0, 240.0))) * (1.0 - ramp(ta, A1 - 1.6, A1 - 0.5)))

    def volk_zeichnen(self, ta, cam, hell):
        n = len(self.volk) if ta < 1195 else 140; a = self.volk_nah(ta, cam)
        if a < 0.996: self.p_v.draw(self.volk[:n], self.volk_g[:n] * (1.0 - a), self.volk_c[:n], emis=1.0)
        if a > 0.004:
            az = math.radians(sonne(ta)[0]); v = np.asarray(cam.target, float) - np.asarray(cam.eye, float); gl = max(0.0, float(v[0] * math.sin(az) + v[1] * math.cos(az)) / float(np.hypot(v[0], v[1]) + 1e-6))
            hell(1.0 + (0.15 + 0.85 * gl) * a)                                            # im Gegenlicht (Blick nach Osten) aufhellen, sonst stehen sie fast schwarz da
            for (m, ix, I) in self.vf:
                J = I[ix < n].copy(); J[:, 3] *= a
                if len(J): self.R.draw(self.R.instances(m, J))
            hell(1.0)

    def bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.1, cam); self.volk_zeichnen(ta, cam, hell)
        x, y, z, w, st, steht, verst, i = self.gef(ta)
        al = 0.75 * (1.0 - ramp(ta, 1181.0, 1184.0)) + 0.5 * ramp(ta, 1215.5, 1217.0)                       # die Linie, die die Anklaeger nicht ueberschreiten (k13)
        if al > 0: R.line(self.l_lin, BERN, 3.0, al, emis=1.3, dash=0.0, depth="vorn", vor=0.02)
        aw = pulse(ta, T_REIN1 - 0.3, T_HOF0 + 1.4, 0.4, 0.8) + pulse(ta, T_WEG + 0.6, T_TOR2 + 0.8, 0.3, 0.6)   # der Weg durch den Fluegel (versteckt)
        if aw > 0:
            u = ramp(ta, T_REIN1, T_HOF0) if ta < 1200 else 1.0 - ramp(ta, T_WEG + 0.9, T_TOR2)
            R.line(self.l_in, KG.BLAU, 2.5, 0.8 * aw, emis=1.3, to=max(u, 0.02) if ta < 1200 else 1.0, frm=0.0 if ta < 1200 else 0.0, dash=0.0, depth="vorn", vor=0.02)
        d = float(np.linalg.norm(cam.eye - np.array([x, y, z]))); gr = float(np.clip(d / 150.0, 0.5, 4.0)) * max(float(np.clip((d - 55.0) / 45.0, 0, 1)), 1.0 if verst else 0.0)
        if gr > 0.01:
            q = (x, y, (self.zb + 17.6 if verst else z + 2.5)); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=0.8, alpha=0.5)
            R.ctx.depth_func = "<"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=1.1)
        self.W.schluss(cam, t, 0.25)
        return R.end(None, bloom=0.6, thr=0.95, vig=0.38)

    def lupe_spott(self, ta, t):
        PM = self.PM; zc = self.zc(PM[1]); lc = KG.lupencam((PM[0], PM[1] - 0.6, zc), 268.0 + 10.0 * ramp(ta, 1199.0, 1211.5), 6.0, 7.8, 1.12, 30)
        def extra(hell): self.figuren(ta, hell, 1.2, None, True)
        return self.W.lupenbild(lc, t, extra=extra, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True)

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta); a1 = pulse(ta, 1199.2, 1212.0, 0.7, 0.7); L1 = self.lupe_spott(ta, t) if a1 > 0 else None
        arr = self.bild_haupt(cam, ta, t); o = Overlay(cam); self.schrift(o, cam, ta, L1, a1)
        KG.uhr(o, 5, 1.0, zusatz="SHORTLY BEFORE 9 A.M." if ta >= 1220.7 else "MORNING")
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k14 endet auf K_14_15, k16 beginnt auf K_15_16

    # -------------------------------------------------------------------------------------------- Schrift
    def schrift(self, o, cam, ta, L1, a1):
        x1 = self.x1; yT = self.yT; zt = self.zt; zp = self.zp; bx, by = self.bema; C = self.C; zc = self.zc(C[1]); PM = self.PM
        S = KG.schild; pb = (bx, by, zt + 1.75)
        S(o, (bx, by, zt + 0.6), "THE JUDGMENT SEAT", pulse(ta, 1161.5, 1165.6, 0.4, 0.5), dx=120, dy=-150, size=28, fill=AMBER, sub="on the paved square  ·  John 19:13  ·  form assumed")
        x, y, z, w, st, steht, verst, i = self.gef(ta)
        S(o, (x, y, z + 1.95), "THE PRISONER", pulse(ta, 1159.0, 1161.4, 0.3, 0.4), dx=-150, dy=-110, size=26, fill=KG.BLAU_T, dot=False)
        # die vier Gruende um ihn
        e = 1173.9
        S(o, pb, "CALLED “KING”", pulse(ta, 1166.4, e, 0.3, 0.5), dx=-360, dy=-230, size=27, fill=AMBER, dot=False)
        S(o, pb, "AT PASSOVER", pulse(ta, 1168.6, e, 0.3, 0.5), dx=170, dy=-240, size=27, fill=AMBER, dot=False)
        S(o, pb, "AFTER AN UPRISING", pulse(ta, 1169.9, e, 0.3, 0.5), dx=-460, dy=-110, size=27, fill=AMBER, dot=False)
        S(o, pb, "“TO THE EMPEROR”", pulse(ta, 1171.7, e, 0.3, 0.5), dx=230, dy=-120, size=27, fill=RED, sub="the accusers' threat", dot=False)
        KG.tafel(o, "SENTENCE: CRUCIFIXION", "the punishment for slaves and rebels", pulse(ta, T_URTEIL + 0.2, 1179.6, 0.35, 0.5), farbe=RED, breite=640)
        S(o, (self.kspot[0], self.kspot[1], zp + 1.9), "CAIAPHAS", pulse(ta, 1179.6, 1183.0, 0.4, 0.5), dx=110, dy=-110, size=26, fill=AMBER, dot=False)
        hm = ((self.hof[0] + self.hof[2]) / 2, (self.hof[1] + self.hof[3]) / 2 + 12, self.zb + 16)
        S(o, hm, "INNER COURTYARD", pulse(ta, 1184.6, 1189.6, 0.4, 0.5), dx=-140, dy=-150, size=28, fill=RED, sub="of the palace  ·  which courtyard: assumed")
        S(o, (C[0] - 8, C[1] - 5, zc + 2), "THE WHOLE GUARD", pulse(ta, 1187.5, 1190.2, 0.35, 0.5), dx=-200, dy=120, size=27, fill=RED, sub="Mark 15:16", dot=False)
        KG.tafel(o, "FLOGGING", "part of a Roman crucifixion", pulse(ta, 1190.6, 1197.4, 0.5, 0.5), farbe=RED, breite=520)
        if L1 is not None:
            KG.lupe(o, L1, (1500, 480), 240, cam.px((PM[0], PM[1], zc + 1.5)), 1.0, RED, "THE GUARD'S MOCKERY", "cloak  ·  crown of thorns  ·  Mark 15:17–19", seite="u", ein=a1)
        aq = pulse(ta, 1204.7, 1207.2, 0.25, 0.5)
        if aq > 0:
            xq, yq, w_, h_ = 96, 786, 690, 92; o.plate((xq, yq, xq + w_, yq + h_), 0.9 * aq)
            o.text((xq + 28, yq + 16), "“HAIL, KING OF THE JEWS!”", "Inter-Bold.otf", 34, TEXT, aq, "l", 1.5, shadow=False); o.text((xq + 30, yq + 62), "MARK 15:18", "Inter-Medium.otf", 16, TEXT_DIM, aq, "l", 2.0, shadow=False)
        S(o, (x1 - 0.2, yT, zt + 3.4), "THE SAME GATE", pulse(ta, 1215.7, 1218.4, 0.3, 0.4), dx=-170, dy=-150, size=26, dot=False)
        S(o, (bx, by, zt + 0.6), "THE JUDGMENT SEAT", pulse(ta, 1218.9, 1220.5, 0.3, 0.4), dx=150, dy=-130, size=26, fill=AMBER, dot=False)
        KG.quelle(o, "JOHN 19:13–16", pulse(ta, 1161.5, 1180.0, 0.5, 0.4)); KG.quelle(o, "MARK 15:15–20  ·  JOSEPHUS, JEWISH WAR 2.306; 5.449", pulse(ta, 1188.0, 1214.0, 0.5, 0.4))


if __name__ == "__main__": run(Szene())
