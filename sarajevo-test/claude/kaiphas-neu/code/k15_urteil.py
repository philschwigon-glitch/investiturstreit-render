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
import blase

def _sym_urteil(d, P, linie, s):                                                # 6. Runde: Sprechblase des Pilatus – das Urteil (rotes Kreuz, ein Wort)
    w = max(3, int(s * 0.30)); linie([(0.0, -1.08), (0.0, 0.34)], blase.ROT, w); linie([(-0.62, -0.62), (0.62, -0.62)], blase.ROT, w)
    f = drei.font("Inter-Bold.otf", 10).font_variant(size=int(s * 0.46)); t = "CRUCIFIXION"; b = d.textbbox((0, 0), t, font=f); q = P(0.0, 0.50); d.text((q[0] - (b[2] - b[0]) / 2 - b[0], q[1]), t, font=f, fill=blase.TINTE)
blase.EXTRA["k15_urteil"] = _sym_urteil

def frist_kurz(o, ta):
    """6. Runde: die Frist aus k09 (Do 18 Uhr → Fr 18 Uhr) kurz wieder zeigen – bei "shortly before nine" (1220,7): noch gut neun Stunden bis
    Sonnenuntergang. Laeuft ueber die Grenze k15/k16 (k16 ruft dieselbe Funktion), endet, bevor dort die Bildtafeln kommen."""
    a = pulse(ta, 1220.5, 1223.05, 0.35, 0.4)
    if a <= 0: return
    x0, x1, y = 610, 1310, 968; rest = 9 * 3600 + 12 * 60 - max(0.0, ta - 1220.5); hh = int(rest // 3600); mm = int(rest % 3600 // 60); ss = int(rest % 60)
    o.plate((x0 - 56, y - 96, x1 + 56, y + 58), 0.86 * a)
    o.text((960, y - 86), f"{hh:02d}:{mm:02d}:{ss:02d}", "Inter-Bold.otf", 40, AMBER, a, "m", 3.0, shadow=False); o.text((960 + 150, y - 66), "UNTIL SUNSET", "Inter-Bold.otf", 17, TEXT_DIM, a, "l", 1.5, shadow=False)
    u = 1.0 - rest / 86400.0; o.line([(x0, y + 8), (x1, y + 8)], TEXT_DIM, 3.0, 0.6 * a); o.line([(x0, y + 8), (x0 + (x1 - x0) * u, y + 8)], AMBER, 5.0, a)
    for i in range(25): xx = x0 + (x1 - x0) * i / 24; o.line([(xx, y + 2), (xx, y + (16 if i % 6 == 0 else 12))], TEXT_DIM, 1.5, 0.7 * a)
    o.dot((x0 + (x1 - x0) * u, y + 8), 7, AMBER, a); o.dot((x1, y + 8), 7, TEXT, a)
    o.text((x0, y + 26), "THU 6 PM", "Inter-Bold.otf", 18, AMBER, a, "m", 1.5, shadow=False); o.text((x1, y + 26), "FRI 6 PM  ·  SABBATH BEGINS", "Inter-Bold.otf", 18, TEXT, a, "m", 1.5, shadow=False)

A0, A1 = 1158.0, 1222.6      # TONSPUR (quellen/wortzeiten-900-1777s.json): "Pilate has the prisoner brought out" 1158,5 – "shortly before nine" 1222,3
BERN = (1.0, 0.72, 0.27); ROT = (0.72, 0.12, 0.09); PURPUR = (0.50, 0.11, 0.30)
_PM = ((stadt.PALAST_PLATZ[0] + stadt.PALAST_PLATZ[2]) / 2, (stadt.PALAST_PLATZ[1] + stadt.PALAST_PLATZ[3]) / 2)
# 6. Runde: Sonne steht still (104/30), solange die Kamera nah ist; sie rueckt erst im Schlussflug (ab 1216,5) auf 108/36 (Anfang k16).
# Grund wie in k14: stetig wandernde Sonne = Schattenkanten, die alle 0,1 Grad einen Satz machen.
_ST = [A0, 1216.5, 1221.6, A1]
def sonne(ta): return float(np.interp(ta, _ST, [104.0, 104.0, 108.0, 108.0])), float(np.interp(ta, _ST, [30.0, 30.0, 36.0, 36.0]))

T_RAUS0, T_RAUS1 = 1158.5, 1162.9        # "has the prisoner brought out" (1,8 m/s)
T_SITZ = 1162.1                          # "takes his place on the judgment seat"
T_URTEIL = 1174.7                        # "The sentence is crucifixion"
T_REIN0, T_REIN1 = 1180.2, 1185.0        # "the soldiers take him back inside"
T_HOF0, T_SAEULE = 1184.7, 1189.5        # er tritt durch die Tuer in den Hof ("into the inner courtyard" 1184,7) – am Pfahl
T_NACKT = 1190.0                         # "First, Pilate has him flogged": Gewand herunter, an den Pfahl gebunden
T_GEISSEL, P_GEISSEL = 1190.6, 1.5       # Beginn und Dauer eines Schlags (zwei Soldaten im Wechsel, versetzt um die halbe Dauer)
T_SPOTT = 1197.6                         # vom Pfahl geloest, drei Schritte zur Seite
T_MANTEL, T_KRANZ, T_KNIE, T_AUF, T_AB = 1199.6, 1201.9, 1203.0, 1210.9, 1212.3
T_WEG = 1212.9                           # "and lead him out" 1214,1: da geht er schon auf die Tuer zu
T_TOR2 = 1217.4                          # er tritt aus dem Tor auf die Terrasse ("through the same gate" 1215,6–1216,6)
V_ZUG = 1.9                              # Tempo des Zugs auf der Terrasse (k16 uebernimmt es)


def glatt_s(keys, ta, b=0.4):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def lin(t, a, b): return float(np.clip((t - a) / (b - a), 0.0, 1.0))

def trapez(u, a=0.18):
    """Weg-Anteil 0..1 bei Zeit-Anteil u: anlaufen, gleichmaessig gehen, auslaufen (Spitze nur 1,22-fach statt 1,5-fach wie bei ease)."""
    u = float(np.clip(u, 0.0, 1.0)); k = 1.0 / (2 * a * (1 - a))
    return k * u * u if u < a else 1.0 - k * (1 - u) ** 2 if u > 1 - a else (u - a / 2) / (1 - a)

def wmittel(f, ta, b=0.32):
    """Blickwinkel weich: Kreismittel von f ueber ta +- b (kein Ruck beim Losgehen, Wenden, Stehenbleiben)."""
    W = [f(ta + d) for d in np.linspace(-b, b, 7)]; return math.atan2(sum(math.sin(w) for w in W), sum(math.cos(w) for w in W))

class Gang:
    """Ein Weg mit Anfangs- und Endzeit: ort(ta, ds) -> (x, y, winkel, strecke, geht)."""
    def __init__(self, P, t0, t1=None, v=None, n=2):
        P = np.array(P, float); self.P = KG.weg(KG.glatt(P, n) if n else P, 0.2)[0]; self.L = float(np.sum(np.linalg.norm(np.diff(self.P, axis=0), axis=1)))
        self.t0 = t0; self.t1 = t1 if t1 is not None else t0 + self.L / v
    def s(self, ta): return self.L * trapez(lin(ta, self.t0, self.t1))
    def ort(self, ta, ds=0.0, s=None):
        s_ = float(np.clip((self.s(ta) if s is None else s) + ds, 0.0, self.L)); q, w = KG.auf_weg(self.P, s_); return float(q[0]), float(q[1]), w, s_, self.t0 < ta < self.t1
    def wann(self, bedingung):
        """Erste Zeit (auf 0,02 s), zu der bedingung(x, y) gilt."""
        for ta in np.arange(self.t0, self.t1 + 0.02, 0.02):
            x, y = self.ort(ta)[:2]
            if bedingung(x, y): return float(ta)
        return self.t1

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

RUHE = ((0.06, 0.27, 0.83), (0.06, -0.27, 0.83))            # Haende eines Soldaten ohne Waffen, haengend

def soldat_hocke(v, nod=0.0):
    """6. Runde: stufenloses Niedergehen, v = 0 (steht) .. 1 (tiefe Hocke, aus der das Knie zu Boden geht). Beine mit fester Laenge (Knie nach vorn)."""
    kw = dict(h=1.74, coat=ROT, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), nod=nod)
    hz = 0.81 - 0.36 * v; fx = 0.02 - 0.04 * v; L = 0.42; d = math.hypot(fx, hz); hh = math.sqrt(max(L * L - d * d / 4, 0.0)); kx = fx / 2 + hh * hz / d; kz = -hz / 2 + hh * fx / d
    g = innen.figur(sit=True, seat=hz + 0.07 - 0.09, beine=((kx, kz), (fx, -hz)), arms=((0.06 + 0.29 * v, 0.27 + 0.23 * v), (0.06 + 0.84 * v, 0.27 + 0.63 * v)), lean=0.10 * min(1.0, 3.0 * v) + 0.08 * math.sin(math.pi * v), **kw)
    s = 1.74 / 1.75; M = g.T @ innen.tr(0, 0, -0.88 * s)
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.80), (0.245, 0.70), (0.22, 0.68)], 18, tuple(c * 0.85 for c in ROT)); innen.add(g, rk, M @ innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, M @ innen.sc(0.70, 1.02, 1))
    _helm(g); return g

def soldat_tief(stufe, nod=0.0):
    """Soldat ohne Waffen, der sich niederlaesst: stufe 1, 2 = in die Hocke, 3 = kniet auf einem Knie (Blick nach +x). Kettenhemd und Rock
    haengen am Rumpf (folgen der Hueftenhoehe) – so wechselt beim Niederknien nur die Haltung, nicht die Ruestung."""
    kw = dict(h=1.74, coat=ROT, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), nod=nod)
    if stufe == 1: g = innen.figur(sit=True, seat=0.66, beine=((0.27, -0.31), (0.02, -0.68)), arms=((0.25, 0.5), (0.35, 0.6)), lean=0.14, **kw)
    elif stufe == 2: g = innen.figur(sit=True, seat=0.50, beine=((0.35, -0.22), (0.00, -0.52)), arms=((0.30, 0.5), (0.6, 0.8)), lean=0.18, **kw)
    else: g = innen.figur(kneel=True, arms=((0.35, 0.5), (0.9, 0.9)), lean=0.10, **kw)
    s = 1.74 / 1.75; M = g.T @ innen.tr(0, 0, -0.88 * s)
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.80), (0.245, 0.70), (0.22, 0.68)], 18, tuple(c * 0.85 for c in ROT)); innen.add(g, rk, M @ innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, M @ innen.sc(0.70, 1.02, 1))
    _helm(g); return g

def soldat_kniet(): return soldat_tief(3, nod=0.25)

def soldat_geissel(u):
    """Soldat mit der Geissel (flagrum: kurzer Griff, drei Riemen), u = Anteil eines Schlags 0..1: 0 Arm unten – 0,40 weit ausgeholt – 0,62
    Schlag nach vorn – 1 wieder unten. Stilisiert; der Getroffene steht 1,7 m vor ihm."""
    U = [0.0, 0.40, 0.62, 1.0]; H = np.array([(0.06, -0.32, 0.98), (-0.14, -0.38, 2.04), (0.56, -0.18, 1.34), (0.06, -0.32, 0.98)]); D = np.array([(0.15, 0.0, -1.0), (-0.80, 0.0, -0.50), (0.96, 0.10, -0.22), (0.15, 0.0, -1.0)])
    h = [float(np.interp(u, U, H[:, k])) for k in range(3)]; d = np.array([float(np.interp(u, U, D[:, k])) for k in range(3)]); d /= np.linalg.norm(d)
    g = soldat(None, reach=(RUHE[0], tuple(h)), waffen=False, turn=-0.1); p = np.asarray(g.hands[1], float); q = p + d * 0.20; ld = (0.24, 0.17, 0.12)
    innen.limb(g, p - d * 0.06, q, 0.024, 0.020, (0.36, 0.26, 0.16), 8)
    for k in (-1, 0, 1):
        e = d + np.array([0.0, 0.16 * k, -0.10 * abs(k)]); m = q + e * 0.36 + np.array([0, 0, -0.05]); innen.limb(g, q, m, 0.016, 0.014, ld, 6); innen.limb(g, m, q + e * 0.70 + np.array([0, 0, -0.14 * (1 - abs(d[0]))]), 0.014, 0.011, ld, 6)
    return g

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

def _kranz(j):
    """Dornenkranz: geflochtener Ring mit kurzen Zweigenden (sitzt an der Kopfmatrix)."""
    hr = j.hr; a = np.linspace(0, 2 * math.pi, 9); t = Geo(); t.revolve([(hr * (1.04 + 0.11 * math.cos(x)), hr * (0.36 + 0.11 * math.sin(x))) for x in a], 22, (0.40, 0.30, 0.17)); innen.add(j, t, j.Hd)
    rg = np.random.default_rng(5)
    for w in np.linspace(0, 2 * math.pi, 15)[:-1]:
        p0 = np.array([hr * 1.08 * math.cos(w), hr * 1.08 * math.sin(w), hr * 0.38]); p1 = p0 * np.array([1.16, 1.16, 1.0]) + np.array([0, 0, hr * rg.uniform(0.02, 0.2)])
        innen.limb(j, (j.Hd @ np.append(p0, 1))[:3], (j.Hd @ np.append(p1, 1))[:3], 0.012, 0.004, (0.34, 0.26, 0.15), 5)

BLUT = (0.47, 0.09, 0.08)                                    # dunkelrot (Striemen, Flecken) – kein leuchtendes Rot

def _rumpf_p(j, ps, z, off=0.0, schulter=0.0):
    """Punkt auf dem Rumpf: ps = Winkel (0 vorn, pi Ruecken, -pi/2 rechte Seite), z = Hoehe ueber der Huefte (m bei 1,75), off = Abstand von der Haut."""
    s = 1.74 / 1.75; r = float(KG._rumpf_r(z)); sch = schulter * max(-math.sin(ps), 0.0) ** 3 * float(np.clip((z - 0.36) / 0.10, 0, 1))
    return (j.T @ np.array([(r * 0.66 + off + sch * 0.25) * math.cos(ps) * s, (r + off + sch) * math.sin(ps) * s, z * s, 1.0]))[:3]

def _riss(j):
    """6. Runde: das Gewand ist an der RECHTEN Schulter eingerissen – Schulter und ein Stueck Ruecken liegen frei (Haut mit dunklen Striemen),
    der Rand ist ausgefranst, zwei Fetzen haengen herab. Stilisiert, ohne Wunden im Einzelnen."""
    hs = innen.SKIN; rg = np.random.default_rng(21); k = 15; m = 7; A = np.linspace(-math.pi + 0.30, -0.55, k); P = np.zeros((m, k, 3)); unten = []
    for i, ps in enumerate(A):
        zu = float(np.clip(0.345 + 0.022 * math.sin(6.5 * ps) + 0.012 * rg.uniform(-1, 1) - 0.11 * (abs(ps) > 1.9), 0.21, 0.40))                  # hinten tiefer gerissen
        for q, v in enumerate(np.linspace(0, 1, m)): P[q, i] = _rumpf_p(j, ps, zu + (0.598 - zu) * v, 0.060 - 0.016 * v, 0.088)
        unten.append(P[0, i])
    innen.gitter(j, P, tuple(c * 0.97 for c in hs), wrap=False)
    kl = (0.84, 0.79, 0.68)
    for a_, b_ in zip(unten, unten[1:]): innen.limb(j, a_, b_, 0.013, 0.013, tuple(c * 0.62 for c in kl), 5)                    # ausgefranster, dunkler Rand
    for i in (2, 9, 12):                                                                                                       # Fetzen
        p = np.asarray(unten[i]); innen.limb(j, p, p + (j.T[:3, :3] @ np.array([0.0, -0.012, -0.13 - 0.05 * (i % 2)])), 0.024, 0.006, tuple(c * 0.80 for c in kl), 5)
    for n in range(6):                                                                                                         # Striemen auf der freien Haut
        a0 = rg.uniform(-2.75, -1.5); a1 = a0 + rg.uniform(0.5, 0.9); z0 = rg.uniform(0.40, 0.56); z1 = z0 - rg.uniform(0.05, 0.14)
        pts = [_rumpf_p(j, a0 + (a1 - a0) * u, max(z0 + (z1 - z0) * u, 0.36 if (a0 + (a1 - a0) * u) > -1.9 else 0.27), 0.062 - 0.016 * float(np.clip((z0 + (z1 - z0) * u - 0.3) / 0.3, 0, 1)), 0.088) for u in np.linspace(0, 1, 6)]
        for a_, b_ in zip(pts, pts[1:]): innen.limb(j, a_, b_, 0.011, 0.011, tuple(c * rg.uniform(0.9, 1.1) for c in BLUT), 5)

def jesus(walk=None, mantel="blau", kranz=False, gebunden=True, saeule=False, flecken=False, riss=False, **kw):
    """Der Gefangene im eigenen Gewand: Haende vorn gebunden (wie k11/k13). mantel: "blau" (eigener), "purpur", None. kranz: Dornenkranz.
    flecken: dunkle Flecken am Ruecken (nach der Geisselung, Mk 15,20: wieder im eigenen Gewand); flecken=2: gross, auch an Schultern und Seiten.
    riss: Gewand an der rechten Schulter eingerissen (siehe _riss)."""
    mw = dict(ueberwurf=KG.JESUS_MANTEL if mantel == "blau" else PURPUR if mantel == "purpur" else None)
    if saeule: j = KG.jesus_figur(walk=None, reach=((0.36, 0.07, 1.30), (0.36, -0.07, 1.30)), nod=0.18, **mw); return j
    if not gebunden: j = KG.jesus_figur(walk=walk, **mw, **kw)
    else:
        j = KG.jesus_figur(walk=walk, reach=((0.235, 0.050, 0.90), (0.235, -0.050, 0.90)), nod=kw.pop("nod", 0.06), **mw, **kw); seil = (0.72, 0.60, 0.38)
        for dx in (-0.028, 0.0, 0.028): innen.limb(j, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, seil, 12)
        innen.limb(j, (0.25, 0.0, 0.95), (0.25, 0.0, 0.855), 0.022, 0.022, seil, 8)
    if kranz: _kranz(j)
    if flecken:
        rg = np.random.default_rng(8); s = 1.74 / 1.75; gr = 1.0; F = [(0.06, 0.45, 0.095, 0.020, 0.5), (-0.07, 0.42, 0.085, 0.018, -0.6), (0.01, 0.33, 0.105, 0.022, 0.45), (-0.05, 0.24, 0.080, 0.018, -0.5), (0.09, 0.27, 0.070, 0.017, 0.7), (-0.11, 0.33, 0.060, 0.016, -0.4), (0.03, 0.17, 0.075, 0.016, 0.3)]
        if flecken == 2:                                                                                                        # 6. Runde: deutlich – groesser, dazu Schultern, Seiten und tiefer am Ruecken
            gr = 1.55; F += [(0.15, 0.50, 0.075, 0.022, 0.2), (0.22, 0.40, 0.070, 0.020, 0.9), (0.26, 0.28, 0.060, 0.018, 0.8), (0.12, 0.10, 0.085, 0.018, -0.4), (-0.06, 0.06, 0.080, 0.018, 0.5), (0.30, 0.47, 0.055, 0.020, 0.4), (-0.20, 0.20, 0.065, 0.017, -0.8), (0.02, -0.04, 0.070, 0.016, 0.3)]
        for (y, z, a, b, dr) in F:
            r = float(max(KG._rumpf_r(z), 0.19)) + 0.043 + 0.03 * (0.45 - z); ps = math.pi - y / r                                # schraege dunkle Streifen, die durch den Stoff schlagen
            innen.add(j, Geo().sphere((0, 0, 0), 1.0, tuple(c * rg.uniform(0.75, 0.95) for c in BLUT), 0.0, 12, 8), j.T @ innen.tr(0.70 * r * math.cos(ps) * s, r * math.sin(ps) * s, z * s) @ innen.rz(ps) @ innen.rx(dr) @ innen.sc(0.016, a * (1 + 0.25 * (gr > 1)), b * gr))
    if riss: _riss(j)
    return j

# 6. Runde – der Gefangene AUF DEM WEG (k15 ab dem Abnehmen des Purpurmantels, k16 bis zur Entkleidung auf Golgatha). EIN Schalter fuer beide Fassungen:
#   OHNE_GEWAND = False: eigenes Gewand (Mk 15,20), deutlich blutfleckig, an der rechten Schulter eingerissen (Striemen sichtbar), Dornenkranz, ohne Mantel
#   OHNE_GEWAND = True : nackter Oberkoerper mit Striemen und Lendentuch wie nach der Geisselung, Dornenkranz
# (auch von aussen: Umgebungsvariable OHNE_GEWAND=1)
OHNE_GEWAND = os.environ.get("OHNE_GEWAND", "0") == "1"

def jesus_weg(walk=None, gebunden=True, nod=0.14, tempo="walk", **kw):
    """Der Gefangene auf dem Weg, in der Fassung des Schalters OHNE_GEWAND. kw wie bei jesus(): reach, arms, lean, kniend."""
    frei = (not gebunden) or kw.get("reach") is not None or "arms" in kw
    if OHNE_GEWAND: return jesus_nackt(walk=walk, striemen=18, kranz=True, nod=nod + 0.06, lean=kw.get("lean", 0.08), reach=kw.get("reach"), arms=kw.get("arms"), kniend=bool(kw.get("kniend")), gebunden=not frei, tempo=tempo)
    return jesus(walk, mantel=None, kranz=True, flecken=2, riss=True, gebunden=not frei, nod=nod, tempo=tempo, **kw)

def jesus_nackt(walk=None, saeule=False, striemen=0, mantel=False, kranz=False, nod=0.12, lean=0.04, reach=None, gebunden=False, tempo="walk", arms=None, kniend=False):
    """Der Gefangene ohne Gewand: nackter Oberkoerper, Lendentuch, barfuss (zur Geisselung wurde entkleidet; Mk 15,20 setzt es voraus).
    saeule: Haende oben am Pfahl (0,66 m vor ihm) festgebunden. striemen = Zahl dunkelroter Streifen auf Ruecken und Schultern.
    mantel: der Purpurmantel der Soldaten ueber beiden Schultern; kranz: Dornenkranz."""
    s = 1.74 / 1.75; hs = innen.SKIN; bart = (0.20, 0.15, 0.11)
    kw = dict(h=1.74, coat=hs, legs=hs, collar=False, hair=(0.19, 0.13, 0.09), style="nacken", shoes=hs, skin=hs, nod=nod, lean=lean)
    if saeule: kw.update(reach=((0.50, 0.07, 1.52), (0.50, -0.07, 1.52)), pole=((0.2, 0.9, -0.6), (0.2, -0.9, -0.6)))
    else:
        if walk is not None: kw.update(walk=walk, tempo=KG.GANG if tempo == "walk" else tempo)
        if gebunden: reach = ((0.235, 0.050, 0.90), (0.235, -0.050, 0.90))
        if kniend: kw.update(kneel=True)
        if reach is not None: kw.update(reach=reach)
        elif arms is not None: kw.update(arms=arms)
        elif walk is None: kw.update(arms=((0.06, 0.25), (0.06, 0.25)))
    g = innen.figur(**kw); T = g.T; Hd = g.Hd; hr = g.hr; E = lambda c, a=16, b=10: Geo().sphere((0, 0, 0), 1.0, c, 0.0, a, b)
    lt = Geo(); lt.revolve(innen._chaikin([(0.196, 0.13), (0.214, 0.10), (0.224, -0.02), (0.232, -0.20), (0.220, -0.27), (0.200, -0.275)], 1), 24, (0.80, 0.76, 0.66)); innen.add(g, lt, innen.tr(0, 0, g.hip_z) @ innen.sc(0.72 * s, s, s))
    innen.limb(g, (0.150 * s, 0.05, g.hip_z + 0.06), (0.160 * s, 0.07, g.hip_z - 0.16), 0.030, 0.022, (0.74, 0.70, 0.60), 8)                    # das verknotete Ende
    innen.add(g, E(tuple(c * 0.97 for c in hs), 10, 6), Hd @ innen.tr(hr * 0.93, 0, -hr * 0.10) @ innen.sc(hr * 0.15, hr * 0.12, hr * 0.20))  # Nase, Bart, Augen wie KG.gewandfigur
    innen.add(g, E(bart, 18, 10), Hd @ innen.tr(hr * 0.20, 0, -hr * 0.68) @ innen.sc(hr * 0.72, hr * 0.63, hr * 0.36)); innen.add(g, E(tuple(c * 0.92 for c in bart), 16, 10), Hd @ innen.tr(hr * 0.36, 0, -hr * 0.98) @ innen.sc(hr * 0.52, hr * 0.50, hr * 0.42))
    for sy in (1, -1): innen.add(g, E((0.10, 0.08, 0.07), 8, 6), Hd @ innen.tr(hr * 0.885, sy * hr * 0.34, hr * 0.12) @ innen.sc(hr * 0.055, hr * 0.068, hr * 0.082))
    if striemen:
        rg = np.random.default_rng(3)
        def P(ps, z): r = float(np.interp(z, [0.10, 0.28, 0.44, 0.52, 0.58], [0.187, 0.20, 0.225, 0.222, 0.17])) + 0.005; return (T @ np.array([0.66 * r * math.cos(ps) * s, r * math.sin(ps) * s, z * s, 1.0]))[:3]
        for i in range(int(striemen)):
            sg = 1 if i % 2 else -1; z0 = rg.uniform(0.30, 0.55); z1 = z0 - rg.uniform(0.08, 0.20); a0 = math.pi - sg * rg.uniform(0.45, 1.05); a1 = math.pi + sg * rg.uniform(0.35, 1.0)
            pts = [P(a0 + (a1 - a0) * u, z0 + (z1 - z0) * u) for u in np.linspace(0, 1, 7)]
            for a_, b_ in zip(pts, pts[1:]): innen.limb(g, a_, b_, 0.011, 0.011, tuple(c * rg.uniform(0.9, 1.1) for c in BLUT), 5)
    if saeule:                                                                                                                          # Strick um die Handgelenke
        for hnd in g.hands: innen.limb(g, np.asarray(hnd) + np.array([-0.05, 0, -0.03]), np.asarray(hnd) + np.array([0.02, 0, 0.02]), 0.050, 0.050, (0.72, 0.60, 0.38), 10)
    if gebunden and not saeule:
        for dx in (-0.028, 0.0, 0.028): innen.limb(g, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, (0.72, 0.60, 0.38), 12)
    if mantel:
        KG._ueberwurf(g, T, s, PURPUR, unten=-0.36, arm_frei=True)                                                                      # wie ein Himation ueber die linke Schulter geworfen: Brust und rechte Schulter bleiben frei
    if kranz: _kranz(g)
    return g

def wache(walk=None, **kw):
    return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=walk, sandalen=(0.30, 0.2, 0.13), **kw)

PRIESTER = [dict(kleid=(0.90, 0.88, 0.80), kopf=(0.93, 0.91, 0.85), kopfart="turban", bart=(0.62, 0.60, 0.58), ueberwurf=(0.30, 0.34, 0.48)),
            dict(kleid=(0.82, 0.78, 0.66), kopf=(0.40, 0.30, 0.42), bart=(0.24, 0.20, 0.16), ueberwurf=(0.56, 0.30, 0.24)),
            dict(kleid=(0.93, 0.92, 0.86), kopf=(0.86, 0.84, 0.78), kopfart="tuch", bart=(0.72, 0.70, 0.66), mantel=(0.36, 0.30, 0.22))]
def priester(i, walk=None, **kw):
    a = dict(PRIESTER[i]); kl = a.pop("kleid"); a.update(kw); return KG.gewandfigur(1.68 + 0.03 * i, kl, walk=walk, sandalen=(0.30, 0.2, 0.13), **a)

def torfluegel(b, h, col=(0.40, 0.28, 0.17)):
    """Ein Fluegel aus Bohlen mit Querriegeln (beidseitig) und Bronzenaegeln; Angel an x = 0, das Blatt reicht nach +x, Dicke 0,10 m."""
    g = Geo(); n = max(3, int(round(b / 0.36))); bw = b / n; r = np.random.default_rng(int(b * 100 + h * 7)); d = 0.05
    for i in range(n): innen.rbox(g, (i * bw + 0.006, -d, 0.0), ((i + 1) * bw - 0.006, d, h), tuple(c * r.uniform(0.88, 1.06) for c in col), 0.012)
    for z in (0.10 * h, 0.50 * h, 0.90 * h):
        innen.rbox(g, (0.03, -d - 0.035, z - 0.09), (b - 0.03, d + 0.035, z + 0.09), tuple(c * 0.66 for c in col), 0.012)
        for x in np.arange(bw / 2, b, bw):
            for sg in (-1, 1): innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.50, 0.26), 0.0, 8, 5), innen.tr(x, sg * (d + 0.04), z) @ innen.sc(0.045, 0.03, 0.045))
    return g


class Volk:
    """Die Leute auf dem Platz ALS FIGUREN (5. Runde: nirgends mehr Kloetze in der Naehe, kein Umwandeln im Bild). Zwoelf Arten (sechs Farben x
    Mann/Frau) als Exemplar-Netze, Blick nach Westen zur Terrasse. Arten der Haltung: 0 steht; 1..PH geht (Schrittphase; nur nach
    gehen_bauen()); 7, 8 ruft (Arm halb / ganz erhoben). k14 und k15 zeichnen beide hiermit – an der Grenze steht jeder gleich da."""
    PH = 6
    def __init__(self, R, P, C, G):
        self.R = R; self.P = np.asarray(P, float); self.c = C; self.g = G; self.n = len(P); pal = np.array([(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)])
        vi = np.argmin(np.linalg.norm(C[:, None] / np.linalg.norm(C, axis=1)[:, None, None] - (pal / np.linalg.norm(pal, axis=1)[:, None])[None], axis=2), axis=1)
        self.ton = np.clip(C.sum(1) / pal[vi].sum(1), 0.85, 1.1); self.art = vi * 2 + (np.arange(self.n) % 3 == 0); self.m = {}; self._geh = False
        for k in range(12): self._netz(k, 0, turn=(0.25, -0.2, 0.0, 0.3, -0.3, 0.1)[k // 2] * (1 - 2 * (k % 2)), nod=-0.04)
    def _netz(self, k, modus, **kw):
        nk = int((self.art == k).sum())
        if nk: g = Geo(); innen.put(g, KG.pilger_figur(k // 2, frau=bool(k % 2), **kw), 0, 0, 0, math.pi); self.m[k, modus] = self.R.mesh(g, instances=np.zeros((nk, 7), np.float32))
    def gehen_bauen(self):
        if self._geh: return
        self._geh = True
        for k in range(12):
            for p in range(self.PH): self._netz(k, 1 + p, walk=p / self.PH)
            li = k % 4 == 1                                                    # ein Teil hebt den linken Arm
            for m_, a in ((7, (1.35, 0.95)), (8, (2.70, 0.45))): self._netz(k, m_, arms=(a, (0.1, 0.3)) if li else ((0.1, 0.3), a), nod=-0.05 * (m_ - 6))
    def draw(self, hell, cam, saz, P=None, gr=None, modus=None, wahl=None, heller=1.0):
        """P (n, 3) Orte (Vorgabe: die Standorte), gr = Groessen (Vorgabe volk_g), modus = Haltung je Person, wahl = Maske/Index derer, die da sind."""
        P = self.P if P is None else P; gr = self.g if gr is None else gr; mo = np.zeros(self.n, int) if modus is None else np.asarray(modus, int)
        da = np.ones(self.n, bool) if wahl is None else np.asarray(wahl, bool)
        az = math.radians(saz); v = np.asarray(cam.target, float) - np.asarray(cam.eye, float); gl = max(0.0, float(v[0] * math.sin(az) + v[1] * math.cos(az)) / float(np.hypot(v[0], v[1]) + 1e-6))
        hell(heller * (1.15 + 0.85 * gl))                                      # im Gegenlicht (Blick nach Osten) aufhellen, sonst stehen sie fast schwarz da
        for (k, m_), mesh in self.m.items():
            ix = np.where((self.art == k) & (mo == m_) & da)[0]
            if len(ix):
                I = np.concatenate([P[ix], (gr[ix] / 1.1)[:, None], np.repeat(self.ton[ix][:, None], 3, 1)], 1).astype(np.float32); self.R.draw(self.R.instances(mesh, I))
        hell(1.0)


class Szene:
    name = "k15"; DUR = A1 - A0; out = "k15_urteil.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.G = G = Wt.G; self.log = None
        self.zp = zp = float(G.zplatz); self.zt = zp + 3.2; self.x1 = x1 = stadt.PALAST[2]; self.yT = yT = stadt.PALAST_TERRASSE[1]
        x0, y0, _, y1 = stadt.PALAST; self.zb = zb = float(G.h(-700, -360)) + 1.5; yk = y1 - 50.0; yn0, yn1 = yk - 87.0, yk - 5.0
        self.hof = (x0 + 27.0, yn0 + 15.0, x1 - 27.0, yn1 - 15.0); hx0, hy0, hx1, hy1 = self.hof
        self.C_alt = ((hx0 + hx1) / 2, (hy0 + hy1) / 2 - 13.5)                             # der Ort der 4. Runde (nur noch fuer die Zufallsfolge der Menge)
        # 5. Runde: Pfahl und Spott an der NORDSEITE des Hofs, vor der Saeulenhalle – dort ist eine Tuer in der Wand, durch die man kommt und geht
        self.xd = xd = hx0 + 3.6 + 4.0 * 8 + 2.0; self.yN = yN = hy1                        # Tuer: mitten zwischen zwei Saeulen der Nordhalle
        self.C = (xd - 3.2, yN - 7.2); self.JS = (self.C[0] + 0.66, self.C[1])              # Pfahl; wo er am Pfahl steht (Blick nach Westen, zum Pfahl)
        self.PM = (xd + 1.0, yN - 6.2); self.PB = -0.6                                      # wo er beim Spott steht, und wohin er schaut (Ostsuedost, zur Kamera)
        self.bema = (x1 + 6.3, yT + 5.6)                                                    # Richterstuhl (wie k13)
        self.K_14_15 = (_PM[0], _PM[1], zp + 2.0, 90.0, 100.0, 34.0, 36.0)
        self.K_15_16 = (_PM[0], _PM[1], zp + 10.0, 420.0, 200.0, 42.0, 36.0)
        self._hindernisse(); self._wege(); self._figuren(); self._kulisse(); self._kamera()
        self.p_b = KG.Punkte(Wt, 2); self.p_v = KG.Punkte(Wt, 400, figur=True)

    # -------------------------------------------------------------------------------------------- Boden, Hindernisse
    def zc(self, x, y=None):
        """Bodenhoehe im Hof des Nordfluegels: Rasen (innen) 0,16, Pflaster 0,08 ueber dem Podium."""
        if y is None: x, y = self.C[0], x
        hx0, hy0, hx1, hy1 = self.hof; return self.zb + (0.18 if (hx0 + 8.5 < x < hx1 - 8.5 and hy0 + 8.5 < y < hy1 - 8.5) else 0.10)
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

    def _hindernisse(self):
        """Saeulen, Baeume, Pfahl (aus stadt.palast abgeschrieben) – fuer die Wege der Wache und fuer die Abstandspruefung."""
        hx0, hy0, hx1, hy1 = self.hof; xs = np.arange(hx0 + 3.6, hx1 - 3.5, 4.0); ys = np.arange(hy0 + 3.6, hy1 - 3.5, 4.0); cx, cy = (hx0 + hx1) / 2, (hy0 + hy1) / 2
        self.saeulen_hof = [(x, y) for x in xs for y in (hy0 + 3.6, ys[-1])] + [(x, y) for x in (hx0 + 3.6, xs[-1]) for y in ys[1:-1]]
        self.saeulen_terr = [(self.x1 + 3.2, self.yT + d) for d in np.arange(-10, 10.1, 4.0)]
        self.baeume = [(hx0 + 12, hy0 + 12), (hx1 - 12, hy0 + 12), (hx0 + 12, hy1 - 12), (hx1 - 12, hy1 - 12), (cx - 22, cy), (cx + 22, cy)]
        self.becken_y = cy + 5.8                                                             # Nordrand des Beckens (mit Luft)

    def _frei(self, a, b, tabu=()):
        """Ist die Strecke a-b frei? Abstand zu Saeulen >= 0,9, zu Baeumen >= 2,4 (Krone), zum Pfahl >= 0,9, zu den Tabu-Punkten ihr Mass."""
        a = np.asarray(a, float); b = np.asarray(b, float); d = b - a; L2 = float(d @ d)
        def ab(p): u = 0.0 if L2 < 1e-9 else float(np.clip(((np.asarray(p) - a) @ d) / L2, 0, 1)); return float(np.linalg.norm(a + d * u - np.asarray(p)))
        return all(ab(p) >= 0.9 for p in self.saeulen_hof) and all(ab(p) >= 2.4 for p in self.baeume) and ab(self.C) >= 0.9 and all(ab(p) >= r for (p, r) in tabu)

    # -------------------------------------------------------------------------------------------- Wege
    def _wege(self):
        x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM; JS = self.JS; xd, yN = self.xd, self.yN; bx, by = self.bema; b = self.PB
        # Terrasse: aus dem Tor zwischen den beiden mittleren Saeulen hindurch (1,55 m Luft je Seite) vor die Bruestung; zurueck denselben Weg
        E0 = (x1 + 6.9, yT - 2.2); self.g0 = Gang([(x1 - 1.6, yT), (x1 + 3.8, yT), (x1 + 5.6, yT - 1.1), E0], T_RAUS0, T_RAUS1)
        self.g1 = Gang([E0, (x1 + 5.6, yT - 1.1), (x1 + 3.8, yT), (x1 - 1.6, yT), (x1 - 4.6, yT)], T_REIN0, T_REIN1)
        self.JT = self.g0.ort(T_RAUS1, 0.0, s=self.g0.L - 1.4)[:2]                           # wo der Gefangene vor dem Richter steht
        # Hof: durch die Tuer in der Nordwand, zwischen zwei Saeulen der Halle hindurch, zum Pfahl; die zwei Begleiter an ihre Plaetze beiderseits
        self.F1 = (JS[0] + 1.25, JS[1] + 1.15); self.F2 = (JS[0] + 1.25, JS[1] - 1.15)
        self.g2 = Gang([(xd, yN + 1.4), (xd, yN - 5.6), (xd - 0.9, yN - 7.0), JS], T_HOF0 - 0.75, T_SAEULE)
        self.T_HOF0 = self.g2.wann(lambda x, y: y < yN - 0.1)
        self.g2a = Gang([(xd, yN + 1.4), (xd, yN - 5.0), self.F1], T_HOF0 + 0.1, v=1.9); self.g2b = Gang([(xd, yN + 1.4), (xd, yN - 5.6), (xd - 0.25, yN - 7.4), self.F2], T_HOF0 + 0.9, v=1.9)
        # Spott: drei Schritte nach Osten; der eine Soldat hinter ihn (Mantel), der andere an seine rechte Seite (Kranz)
        self.M_f = (PM[0] + 1.2 * math.cos(b + math.pi), PM[1] + 1.2 * math.sin(b + math.pi)); self.K_f = (PM[0] + 1.5 * math.cos(b - math.pi / 2), PM[1] + 1.5 * math.sin(b - math.pi / 2))
        self.g3 = Gang([JS, PM], T_SPOTT, T_SPOTT + 2.1, n=0); self.g3a = Gang([self.F1, self.M_f], T_SPOTT + 0.2, T_SPOTT + 1.3, n=0); self.g3b = Gang([self.F2, self.K_f], T_SPOTT + 0.3, T_SPOTT + 1.5, n=0)
        self.knie = [(PM[0] + 2.3 * math.cos(a), PM[1] + 2.3 * math.sin(a), a + math.pi, T_KNIE + 0.16 * k) for k, a in enumerate(b + np.radians([-56, -28, 0, 28, 56]))]
        # hinaus: der Soldat hinter ihm geht voran, er folgt, der zweite schliesst an – durch die Tuer
        aus = [PM, (xd, yN - 4.9), (xd, yN + 2.4)]
        self.g4 = Gang(aus, T_WEG, v=1.85, n=1); self.g4a = Gang([self.M_f] + aus[1:], T_WEG - 0.1, v=1.85, n=1); self.g4b = Gang([self.K_f, (PM[0] - 0.2, PM[1] + 0.2)] + aus[1:], T_WEG + 0.75, v=1.85, n=1)
        self.T_HOF1 = self.g4.wann(lambda x, y: y > yN + 0.2)                                  # er ist durch die Tuer
        # Terrasse, zweites Mal: aus dem Tor geradeaus zwischen den Saeulen hindurch, dann nach Norden zwischen Saeulenreihe und Richterstuhl
        # (Gasse 1,35 m; Mitte x1 + 4,45), hinter der letzten Saeule zur Nordtreppe, hinab auf den Platz
        self.zug = KG.weg(KG.glatt(np.array([(x1 - 4.6, yT), (x1 + 3.5, yT), (x1 + 4.45, yT + 0.95), (x1 + 4.45, yT + 10.7), (x1 + 2.6, yT + 12.7), (x1 + 2.2, yT + 14.0), (x1 + 2.2, yT + 19.4),
                                                (x1 + 1.9, yT + 22.0), (x1 + 1.9, yT + 30.0)]), 2), 0.2)[0]
        self.zug_L = float(np.sum(np.linalg.norm(np.diff(self.zug, axis=0), axis=1))); self.zug_s0 = 4.7                # Bogenlaenge am Tor (x1 + 0,1)
        self.zug_ds = (1.4, 0.0, -1.4, -2.8, -4.2)                                                                      # ein Soldat voran, der Gefangene, drei dahinter
        # der unsichtbare Weg durch den Fluegel (schematisch, ueber den Daechern)
        self.l_in = self.R.lines(np.array([(p[0], p[1], self.zb + 17.5) for p in KG.weg(np.array([(x1 - 1.5, yT), (x1 - 7.0, yT), (x1 - 7.0, yN + 7.5), (xd, yN + 7.5), (xd, yN + 0.5)]), 0.5)[0]]))
        # Pilatus: zum Richterstuhl (wie bisher) und nach dem Urteil vom Stuhl herab und ins Tor
        self.p0 = np.array([x1 + 7.6, yT + 1.0]); self.p1 = np.array([bx - 0.05, by])
        self.gp = Gang([(bx - 0.05, by), (bx - 0.2, yT + 3.5), (x1 + 4.7, yT + 1.3), (x1 + 3.2, yT), (x1 - 1.6, yT)], 1184.0, v=1.45, n=2)

    def zug_ort(self, ta, ds=0.0):
        """Der Zug auf der Terrasse (ab T_TOR2 - x): (x, y, z, winkel, strecke)."""
        s = float(np.clip(self.zug_s0 + V_ZUG * (ta - T_TOR2) + ds, 0.0, self.zug_L)); q, w = KG.auf_weg(self.zug, s); return float(q[0]), float(q[1]), self.boden(q[0], q[1]), w, s

    def gef(self, ta, ds=0.0):
        """Der Gefangene: (x, y, z, winkel, strecke, steht, versteckt, abschnitt) – fuer Marke und Schilder (und fuer k14: gef(A0))."""
        x1 = self.x1
        if ta < T_REIN0: x, y, w, s, g = self.g0.ort(ta, 0.0, s=(self.g0.L - 1.4) * trapez(lin(ta, T_RAUS0, T_RAUS1))); return x, y, self.boden(x, y), w, s, not g, x < x1 - 0.2, 0
        if ta < self.T_HOF0:
            x, y, w, s, g = self.g1.ort(ta, 0.0, s=1.4 + (self.g1.L - 2.8) * trapez(lin(ta, T_REIN0, T_REIN1))); ver = x < x1 - 0.2
            if ver:                                                                     # unterwegs durch den Fluegel: die Marke gleitet ueber den Daechern zur Hoftuer
                u = ease(ramp(ta, self.T_HOF0 - 1.3, self.T_HOF0)); x, y = x1 - 1.0 + (self.xd - x1 + 1.0) * u, self.yT + (self.yN - self.yT) * u
            return x, y, self.boden(x, y), w, s, False, ver, 1
        if ta < T_SPOTT: x, y, w, s, g = self.g2.ort(ta); return x, y, self.zc(x, y), w, s, not g, False, 2
        if ta < T_WEG: x, y, w, s, g = self.g3.ort(ta); return x, y, self.zc(x, y), w, s, not g, False, 3
        if ta < T_TOR2 - 0.05:
            x, y, w, s, g = self.g4.ort(ta); ver = y > self.yN + 0.1
            if ver: u = ease(ramp(ta, self.T_HOF1, T_TOR2)); x, y = self.xd + (x1 - 1.0 - self.xd) * u, self.yN + (self.yT - self.yN) * u
            return x, y, self.zc(x, y), w, s, False, ver, 4
        x, y, z, w, s = self.zug_ort(ta); return x, y, z, w, s, False, False, 5

    # -------------------------------------------------------------------------------------------- Figuren
    def _figuren(self):
        Wt = self.W; R = self.R; x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM; M = R.mesh
        G_ = lambda fn, steh=None, n=12: KG.Geher(Wt, fn, n=n, schritt=1.4, steh=steh)
        self.g_j = G_(lambda ph: jesus(ph), jesus(None)); self.g_rom = G_(soldat, soldat(None)); self.g_pil = G_(pilatus, pilatus(None))
        self.g_kai = G_(lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), KG.kaiphas_figur(nod=-0.10), 8); self.g_wache = G_(wache, wache(None, arms=((0.05, 0.3), (0.05, 0.3))), 8)
        self.g_pr = [G_(lambda ph, i=i: priester(i, ph), priester(i, None, arms=((0.05, 0.3), (0.05, 0.3)), nod=-0.04 * i), 8) for i in range(3)]
        self.g_ohne = G_(lambda ph: soldat(ph, waffen=False), soldat(None, reach=RUHE, waffen=False))                 # Soldat ohne Schild und Lanze
        self.g_jn = G_(lambda ph: jesus_nackt(walk=ph, striemen=18, nod=0.22, lean=0.08), jesus_nackt(striemen=18, nod=0.22, lean=0.07))   # nach der Geisselung
        self.g_jd = G_(lambda ph: jesus_weg(ph), jesus_weg(None))            # wieder im eigenen Gewand
        # Pilatus: setzt sich (Stufen), sitzt, hebt die Hand zum Urteil (Stufen)
        sitz = dict(sitz=0.54, arms=((0.55, 0.9), (0.55, 0.9)), lean=0.02); g0 = pilatus(None, **sitz); h0 = np.asarray(g0.hands[1], float); h1 = np.array([0.30, -0.50, 1.50])
        NS = 14                                                                    # 6. Runde: 14 statt 4 Stufen je Posenwechsel (bei 30 Bildern/s praktisch stufenlos)
        self.m_pil_setz = [M(pilatus(None, sitz=0.86 - 0.32 * u, arms=((0.20 + 0.35 * u, 0.45 + 0.45 * u), (0.20 + 0.35 * u, 0.45 + 0.45 * u)), lean=0.02 + 0.10 * math.sin(math.pi * u))) for u in np.linspace(0, 1, NS)[:-1]] + [M(g0)]
        self.m_pil_urt = [M(g0)] + [M(pilatus(None, sitz=0.54, reach=(None, tuple(h0 + (h1 - h0) * u)), lean=0.02 + 0.04 * u, nod=0.05 * u)) for u in np.linspace(0, 1, NS)[1:]]
        self.m_pil_sitz = self.m_pil_urt[0]; self.m_pil_urteil = self.m_pil_urt[-1]
        # der Gefangene am Pfahl (Zahl der Striemen waechst mit den Schlaegen), beim Spott
        self.m_j_pfahl = [M(jesus_nackt(saeule=True, striemen=n, nod=0.20 + 0.035 * i, lean=0.10 + 0.018 * i)) for i, n in enumerate((0, 3, 5, 8, 10, 13, 15, 18))]
        self.m_j_n = M(jesus_nackt(striemen=18, nod=0.22, lean=0.07)); self.m_j_purpur = M(jesus_nackt(striemen=18, mantel=True, nod=0.16, lean=0.05)); self.m_j_kranz = M(jesus_nackt(striemen=18, mantel=True, kranz=True, nod=0.16, lean=0.05))
        # Soldaten: Geissel (8 Stufen eines Schlags), Handgriffe (je 4 Stufen von der Ruhe zur Geste), Niederknien (4 Stufen)
        self.m_geissel = [M(soldat_geissel(i / 24.0)) for i in range(24)]
        def geste(ziel): return [M(soldat(None, reach=tuple(tuple(np.array(r) + (np.array(z) - np.array(r)) * u) for r, z in zip(RUHE, ziel)), waffen=False)) for u in np.linspace(0, 1, NS)]
        self.m_beide = geste(((0.46, 0.20, 1.50), (0.46, -0.20, 1.50))); self.m_hand = geste(((0.12, 0.28, 0.98), (0.50, 0.12, 1.70)))
        self.m_knie = [self.m_beide[0]] + [M(soldat_hocke(v, 0.2 * v)) for v in np.linspace(0, 1, NS)[1:-1]] + [M(soldat_tief(3, 0.25))]
        # --- Zufallsfolge der 4. Runde, unveraendert durchlaufen: k16 geht dieselbe Folge nach und erhaelt so dieselben Orte der Menge
        r = np.random.default_rng(15); hx0, hy0, hx1, hy1 = self.hof; Ca = self.C_alt
        for (n, rad) in ((13, 5.4), (17, 7.3), (12, 9.1)):
            for k in range(n):
                th = 2 * math.pi * (k + 0.5 * (rad > 6)) / n + r.uniform(-0.05, 0.05); d = (th + math.pi) % (2 * math.pi) - math.pi
                if abs(d) < math.radians(62 if rad < 8 else 40): continue
                p = np.array([Ca[0] + rad * math.cos(th), Ca[1] + rad * math.sin(th)]); p[1] = min(p[1], hy0 + 22.2)
                aus = r.uniform(7.0, 15.0); q = p + aus * np.array([math.cos(th), math.sin(th)])
                if q[1] > hy0 + 21.3: q = np.array([Ca[0] + (rad + aus) * 1.7 * math.cos(th), hy0 + 21.3 - r.uniform(0, 2.5)])
                r.uniform(0, 0.9); r.uniform(0, 1.4)
        # der Platz: die Anklaeger vorn an der Linie (wie k13), dahinter die Leute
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
        self.V = Volk(R, self.volk, self.volk_c, self.volk_g)
        # --- die Wache im Hof (5. Runde, eigene Zufallsfolge): Halbkreis um Pfahl und Spott, offen nach Ostsuedost (dort steht die Kamera)
        r = np.random.default_rng(155); xd, yN = self.xd, self.yN; RC = np.array([C[0] + 1.5, C[1] - 0.8]); self.ring = []
        tabu = [((k[0], k[1]), 1.3) for k in self.knie] + [(p, 1.3) for p in (self.M_f, self.K_f, self.F1, self.F2, self.JS, PM)] + [((xd, y), 1.25) for y in np.arange(yN - 6.6, yN + 0.1, 0.8)]
        for (n, rad) in ((14, 5.4), (18, 7.2), (22, 9.0)):
            for k in range(n):
                th = 2 * math.pi * (k + 0.5 * (rad > 6)) / n + r.uniform(-0.05, 0.05); d = math.degrees((th + math.pi) % (2 * math.pi) - math.pi)
                if -82 < d < 44: continue
                p = RC + (rad + r.uniform(-0.25, 0.25)) * np.array([math.cos(th), math.sin(th)])
                if p[1] > yN - 0.9 or not self._frei(p, p, tabu) or any(np.hypot(*(p - q[0])) < 1.15 for q in self.ring): continue
                q = None
                for _ in range(40):
                    w = th + r.uniform(-0.5, 0.5); c = p + r.uniform(6.0, 12.0) * np.array([math.cos(w), math.sin(w)]); c[0] = float(np.clip(c[0], hx0 + 1.3, hx1 - 1.3)); c[1] = float(np.clip(c[1], self.becken_y, yN - 1.2))
                    if np.hypot(*(c - p)) > 4.0 and self._frei(p, c, tabu[:len(self.knie) + 6]): q = c; break
                if q is None: q = p.copy()
                self.ring.append((p, q, 1185.0 + r.uniform(0, 1.6), r.uniform(0, 1.4)))
        self.knie_von = []                                                                     # die fuenf, die spaeter knien: kommen mit der Wache
        for (kx, ky, ka, tk) in self.knie:
            p = np.array([kx, ky]); q = p.copy()
            for _ in range(60):
                w = self.PB + r.uniform(-1.3, 0.2); c = p + r.uniform(6.0, 11.0) * np.array([math.cos(w), math.sin(w)]); c[1] = float(np.clip(c[1], self.becken_y, yN - 1.2))
                if self._frei(p, c): q = c; break
            self.knie_von.append((q, 1185.6 + r.uniform(0, 1.2)))

    def _kulisse(self):
        R = self.R; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo()
        self.kul_sold = [(x1 + 0.9, yT - 3.3, zt), (x1 + 0.9, yT + 3.3, zt), (x1 + 8.0, yT - 11.6, zt), (x1 + 8.0, yT + 11.6, zt), (x1 + 6.2, yT + 13.0 + 6.6, zp), (x1 + 3.4, yT + 13.0 + 6.9, zp)]
        for (x, y, z), a in zip(self.kul_sold, (0.0, 0.0, 0.0, 0.0, 0.15, -0.1)): innen.put(g, soldat(None), x, y, z, a)
        bx, by = self.bema; innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)        # Richterstuhl wie k13
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        # der Pfahl im Hof (niedrige Saeule; ANNAHME) und die Tuer in der Nordwand: dunkle Oeffnung mit hellem Gewaende, 6 cm vor der Wand
        C = self.C; zc = self.zc(*C); s_ = Geo(); s_.revolve([(0.30, 0.0), (0.30, 0.12), (0.21, 0.16), (0.19, 1.62), (0.25, 1.66), (0.25, 1.76), (0.01, 1.78)], 18, (0.78, 0.74, 0.66)); innen.put(g, s_, C[0], C[1], zc)
        xd, yN = self.xd, self.yN; zh = self.zb + 0.08; st = (0.90, 0.87, 0.80)
        innen.rbox(g, (xd - 0.95, yN - 0.07, zh), (xd + 0.95, yN + 0.3, zh + 2.60), (0.09, 0.07, 0.06), 0.0)
        for (a, b_) in ((xd - 1.22, xd - 0.95), (xd + 0.95, xd + 1.22)): innen.rbox(g, (a, yN - 0.11, zh), (b_, yN + 0.3, zh + 2.78), st, 0.01)
        innen.rbox(g, (xd - 1.30, yN - 0.13, zh + 2.60), (xd + 1.30, yN + 0.3, zh + 2.86), st, 0.01)
        self.m_kul = R.mesh(g)
        self.m_tuer = R.mesh(torfluegel(1.86, 2.5)); self.m_tor = R.mesh(torfluegel(2.14, 4.62))
        h = Geo()                                                                              # sein Gewand, neben dem Pfahl abgelegt
        innen.add(h, Geo().sphere((0, 0, 0), 1.0, (0.84, 0.79, 0.68), 0.0, 14, 8), innen.tr(0, 0, 0.07) @ innen.sc(0.34, 0.26, 0.08)); innen.add(h, Geo().sphere((0, 0, 0), 1.0, KG.JESUS_MANTEL, 0.0, 14, 8), innen.tr(0.12, 0.10, 0.12) @ innen.sc(0.26, 0.20, 0.07))
        self.m_haufen = R.mesh(h)
        self.l_lin = R.lines(np.array(KG.weg(np.array([(x1 + 0.6, yT - 20.6, zp + 0.06), (self.XL, yT - 20.6, zp + 0.06), (self.XL, yT + 20.6, zp + 0.06), (x1 + 0.6, yT + 20.6, zp + 0.06)]), 0.5)[0]))

    # -------------------------------------------------------------------------------------------- Tueren
    def tor_auf(self, ta):
        """Das Tor zur Terrasse, 0 zu .. 1 offen: herausbringen – hineinfuehren (danach geht Pilatus hinein) – hinausfuehren."""
        return max(pulse(ta, 1158.05, 1164.6, 0.9, 1.0), pulse(ta, 1180.7, 1191.2, 0.9, 1.0), pulse(ta, T_TOR2 - 2.1, T_TOR2 + 3.3, 0.9, 1.0))
    def tor_zeichnen(self, u):
        """Zwei Fluegel vor der dunklen Torflaeche des Modells; sie schwingen nach aussen (zur Terrasse) bis 86 Grad."""
        x = self.x1 + 0.17; z = self.zt + 0.06; a = math.pi / 2 * (1.0 - 0.955 * ease(float(np.clip(u, 0, 1))))
        self.R.draw(self.m_tor, M=innen.place(x, self.yT - 2.16, z, a)); self.R.draw(self.m_tor, M=innen.place(x, self.yT + 2.16, z, -a))
    def tuer_auf(self, ta): return max(pulse(ta, self.T_HOF0 - 1.1, 1191.4, 0.8, 0.9), ease(ramp(ta, T_WEG + 0.2, T_WEG + 1.0)))
    def tuer_zeichnen(self, u):
        self.R.draw(self.m_tuer, M=innen.place(self.xd - 0.93, self.yN - 0.14, self.zb + 0.10, -math.pi / 2 * 0.97 * ease(float(np.clip(u, 0, 1)))))

    # -------------------------------------------------------------------------------------------- Kamera
    def _kamera(self):
        zp, zt = self.zp, self.zt; x1 = self.x1; yT = self.yT; bx, by = self.bema; C = self.C; zc = self.zc(*C); PM = self.PM; xd, yN = self.xd, self.yN; k16 = self.K_15_16
        self.keys = [(A0, self.K_14_15), (1162.4, (x1 + 7, yT + 2, zt + 1.2, 50, 136, 28, 36)), (1167.4, (bx, yT + 3, zt + 1.3, 28, 200, 20, 36)), (1172.4, (bx + 0.4, by - 2.0, zt + 1.3, 20, 244, 17, 36)),
                     (1176.0, (bx, by - 2.6, zt + 1.35, 15.0, 262, 22, 36)), (1179.0, (bx, by - 2.6, zt + 1.35, 16.0, 267, 23, 36)), (1181.6, (x1 + 7, yT + 1, zt + 1.2, 31, 279, 23, 36)),
                     (1184.6, (x1 + 1, yT, zt + 2.5, 48, 287, 33, 36)), (1187.6, (xd - 1, yN - 8, zc + 1, 58, 318, 31, 36)), (1190.2, (C[0] + 1.2, C[1] - 0.3, zc + 1.1, 36, 322, 42, 36)),
                     (1192.6, (C[0] + 0.8, C[1], zc + 1.0, 23, 318, 58, 36)), (1197.0, (C[0] + 0.8, C[1], zc + 1.0, 24, 312, 60, 36)), (1199.8, (PM[0], PM[1], zc + 1.2, 21, 306, 32, 36)),
                     (1203.6, (PM[0] + 0.3, PM[1] - 0.3, zc + 1.15, 15, 302, 25, 36)), (1210.8, (PM[0] + 0.3, PM[1] - 0.3, zc + 1.15, 16.5, 297, 26, 36)), (1213.4, (xd + 0.3, yN - 4.5, zc + 1.2, 24, 310, 24, 36)),
                     (1215.2, (xd, yN - 3.5, zc + 1.3, 26, 314, 25, 36)), (1216.5, ((xd + x1) / 2 + 12, (yN + yT) / 2, self.zb + 6, 100, 290, 46, 36)), (1217.8, (x1 + 3.5, yT + 1, zt + 1.5, 58, 264, 31, 36)), (1219.6, (x1 + 5, yT + 4, zt + 1.5, 105, 242, 36, 36)),
                     (1221.2, (k16[0] - 8, k16[1] + 2, zp + 7, 225, 218, 40, 36)), (A1 - 0.2, k16)]      # 6. Runde: 0,2 s vor der Grenze angekommen – an der Grenze steht die Kamera

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Zeichnen
    def pil(self, ta):
        """Pilatus: (x, y, z, winkel, strecke, art, stufe) – art "geht", "steht", "setz" (Stufe 0..3), "urt" (Stufe 0..3), None = fort."""
        bx, by = self.bema; zt = self.zt + 0.04; p0, p1 = self.p0, self.p1; L = float(np.linalg.norm(p1 - p0)); st = lambda u: int(round(ease(float(np.clip(u, 0, 1))) * (len(self.m_pil_setz) - 1)))
        if ta < 1159.7: return p0[0], p0[1], zt, 0.0, 0.0, "steht", 0
        if ta < 1161.9:
            u = trapez(lin(ta, 1159.7, 1161.9)); q = p0 + (p1 - p0) * u; w = math.atan2(p1[1] - p0[1], p1[0] - p0[0]) * (1.0 - ease(ramp(ta, 1161.2, 1161.9)))
            return q[0], q[1], zt + 0.26 * ease(ramp(u * L, L - 1.6, L - 1.0)), w, u * L, "geht", 0
        if ta < 1183.5:
            if ta < 1162.6: return p1[0], p1[1], zt + 0.26, 0.0, L, "setz", st(ramp(ta, 1161.9, 1162.5))
            return p1[0], p1[1], zt + 0.26, 0.0, L, "urt", st(pulse(ta, T_URTEIL - 0.35, 1179.7, 0.5, 0.5))
        if ta < 1184.0: return p1[0], p1[1], zt + 0.26, 0.0, L, "setz", st(1.0 - ramp(ta, 1183.5, 1184.0))
        if ta >= self.gp.t1: return None
        x, y, w, s, g = self.gp.ort(ta); w = wmittel(lambda t: self.gp.ort(t)[2] if t > self.gp.t0 else 0.0, ta)
        return x, y, zt + 0.26 * (1.0 - ease(ramp(s, 1.0, 1.6))), w, s, "geht", 0

    def _stufe(self, u, n=14): return int(round(ease(float(np.clip(u, 0, 1))) * (n - 1)))

    def figuren(self, ta, hell, heller=1.0, cam=None):
        R = self.R; hell(heller); P = innen.place; x1 = self.x1; yT = self.yT; C = self.C; PM = self.PM; log = self.log; xd, yN = self.xd, self.yN
        def Z(name, m, x, y, z, w, r=0.30):
            R.draw(m, M=P(x, y, z, w))
            if log is not None: log.append((name, float(x), float(y), r))
        def Gh(name, g, x, y, z, w, s, steht=False, r=0.30):
            g.draw(x, y, z, w, s, stehend=steht)
            if log is not None: log.append((name, float(x), float(y), r))
        # ---- Terrasse: herausbringen, vor dem Richter stehen, wieder hinein (ein Soldat voran, einer hinter ihm)
        if ta < T_REIN1 + 0.3:
            raus = ta < T_REIN0
            if raus: gg = self.g0; sJ = (gg.L - 1.4) * trapez(lin(ta, T_RAUS0, T_RAUS1)); DS = ((1.4, "sold_a", self.g_rom), (0.0, "jesus", self.g_j), (-1.35, "sold_b", self.g_rom))
            else: gg = self.g1; sJ = 1.4 + (gg.L - 2.8) * trapez(lin(ta, T_REIN0, T_REIN1)); DS = ((-1.4, "sold_a", self.g_rom), (0.0, "jesus", self.g_j), (1.35, "sold_b", self.g_rom))
            geht = gg.t0 < ta < gg.t1
            def roh(t):
                if t <= T_RAUS0: return 0.0
                if t < T_RAUS1: return None
                return 0.0 if t <= T_REIN0 else None
            for ds, nm, g in DS:
                x, y, w, s, _ = gg.ort(ta, ds, s=sJ)
                def wf(t, ds=ds):
                    q = roh(t)
                    if q is not None: return q
                    g_ = self.g0 if t < T_REIN0 else self.g1; sj = (g_.L - 1.4) * trapez(lin(t, T_RAUS0, T_RAUS1)) if t < T_REIN0 else 1.4 + (g_.L - 2.8) * trapez(lin(t, T_REIN0, T_REIN1)); return g_.ort(t, ds, s=sj)[2]
                if x > x1 - 0.45: Gh(nm, g, x, y, self.boden(x, y), wmittel(wf, ta), s, steht=not geht)
        # ---- der Zug hinaus (ab T_TOR2): ein Soldat voran, der Gefangene im eigenen Gewand, drei Soldaten dahinter
        if ta > T_TOR2 - 2.2:
            for k, ds in enumerate(self.zug_ds):
                x, y, z, w, s = self.zug_ort(ta, ds)
                if x > x1 - 0.45 and s > 0.05: Gh("jesus" if ds == 0.0 else "zug%d" % k, self.g_jd if ds == 0.0 else self.g_rom, x, y, z, w, s)
        # ---- Pilatus
        pl = self.pil(ta)
        if pl is not None:
            px, py, pz, pw, ps, art, stf = pl
            if art == "geht": (Gh("pilatus", self.g_pil, px, py, pz, pw, ps) if px > x1 - 0.45 else None)
            elif art == "steht": Gh("pilatus", self.g_pil, px, py, pz, pw, 0.0, steht=True)
            elif art == "setz" and stf == 0 and ta < 1170: Gh("pilatus", self.g_pil, px, py, pz, pw, 0.0, steht=True)
            elif art == "setz" and stf == 0: Gh("pilatus", self.g_pil, px, py, pz, pw, 0.0, steht=True)
            elif art == "setz": Z("pilatus_sitzt", self.m_pil_setz[stf], px, py, pz, pw)
            else: Z("pilatus_sitzt", self.m_pil_urt[stf], px, py, pz, pw)
        # ---- die Anklaeger: bis zum Urteil an der Linie, dann wenden sie sich und gehen
        if ta < 1200 and (cam is None or float(np.hypot(cam.eye[0] - x1, cam.eye[1] - yT)) < 400):
            for (qx, qy, art_, tg, dy) in self.priester:
                g = self.g_kai if art_ == "k" else self.g_wache if art_ == "w" else self.g_pr[art_]
                d = max(0.0, ta - tg); dreh = ease(ramp(d, 0.0, 1.1)); s = 1.15 * max(0.0, d - 0.8) * ramp(d, 0.8, 1.6); ang = math.pi * (1.0 - dreh) + dy * 0.25 * dreh
                g.draw(qx + s * math.cos(dy * 0.25), qy + s * math.sin(dy * 0.25), self.zp + 0.03, ang, s, stehend=s <= 0.01)
        # ---- der Hof
        if self.T_HOF0 - 2.5 < ta < T_TOR2 + 1.0:
            F = np.array(self.JS) + (np.array(PM) - np.array(self.JS)) * ease(ramp(ta, T_SPOTT, T_SPOTT + 1.6))              # wohin die Wache schaut
            for i, (p, q, t0, ph) in enumerate(self.ring):
                d = float(np.linalg.norm(p - q)); u = trapez(lin(ta, t0, t0 + d / 2.3)) if d > 0.1 else 1.0; xy = q + (p - q) * u; bl = math.atan2(F[1] - xy[1], F[0] - xy[0])
                if 0 < u < 1: bl = wmittel(lambda t: math.atan2(p[1] - q[1], p[0] - q[0]) if t < t0 + d / 2.3 - 0.3 else bl, ta, 0.3)
                Gh("wache%d" % i, self.g_rom, xy[0], xy[1], self.zc(xy[0], xy[1]), bl, ph + u * d, steht=(u <= 0 or u >= 1), r=0.34)
            for i, ((kx, ky, ka, tk), (q, t0)) in enumerate(zip(self.knie, self.knie_von)):                                    # die fuenf, die knien werden
                p = np.array([kx, ky]); d = float(np.linalg.norm(p - q)); u = trapez(lin(ta, t0, t0 + d / 2.3)) if d > 0.1 else 1.0; xy = q + (p - q) * u
                bl = math.atan2(F[1] - xy[1], F[0] - xy[0]); z = self.zc(xy[0], xy[1])
                if u < 1: Gh("knie%d" % i, self.g_ohne, xy[0], xy[1], z, wmittel(lambda t: math.atan2(p[1] - q[1], p[0] - q[0]) if t < t0 + d / 2.3 - 0.3 else bl, ta, 0.3) if u > 0 else bl, u * d, steht=u <= 0)
                else: Z("knie%d" % i, self.m_knie[self._stufe(pulse(ta, tk, T_AUF + 0.16 * i + 0.45, 0.45, 0.45))], kx, ky, z, bl, r=0.42)
            # der Gefangene und die zwei Soldaten bei ihm
            a_w = self.PB + math.pi; k_w = self.PB + math.pi / 2                                                               # Blick des Mantel-/Kranz-Soldaten: zu ihm
            if ta < T_SPOTT:
                x, y, w, s, g = self.g2.ort(ta)
                if y < yN + 0.4:
                    if ta < T_SAEULE: Gh("jesus", self.g_j, x, y, self.zc(x, y), wmittel(lambda t: self.g2.ort(t)[2] if t < T_SAEULE else math.pi, ta), s)
                    elif ta < T_NACKT: Gh("jesus", self.g_j, x, y, self.zc(x, y), wmittel(lambda t: self.g2.ort(t)[2] if t < T_SAEULE else math.pi, ta), s, steht=True)
                    else:
                        n1 = int(np.floor((ta - T_GEISSEL) / P_GEISSEL + 1 - 0.62)) if ta > T_GEISSEL else 0; n2 = int(np.floor((ta - T_GEISSEL) / P_GEISSEL - 0.5 + 1 - 0.62)) if ta > T_GEISSEL else 0
                        Z("jesus", self.m_j_pfahl[int(np.clip(min(max(n1, 0), 4) + min(max(n2, 0), 3), 0, 7))], self.JS[0], self.JS[1], self.zc(*self.JS), math.pi)
                for nm, gg, F_, vers, nmax in (("geissel1", self.g2a, self.F1, 0.0, 4), ("geissel2", self.g2b, self.F2, 0.5, 3)):
                    x, y, w, s, g = gg.ort(ta); bl = math.atan2(self.JS[1] - F_[1], self.JS[0] - F_[0])
                    if y > yN + 0.4: continue
                    if ta < gg.t1: Gh(nm, self.g_ohne, x, y, self.zc(x, y), wmittel(lambda t, gg=gg: gg.ort(t)[2] if t < gg.t1 else bl, ta), s)
                    else:
                        c = (ta - T_GEISSEL) / P_GEISSEL - vers; aus = 0 <= c < nmax
                        if aus: Z(nm, self.m_geissel[int((c % 1.0) * 24) % 24], F_[0], F_[1], self.zc(*F_), bl)
                        elif T_NACKT - 0.7 < ta < T_NACKT + 0.5: Z(nm, self.m_beide[self._stufe(pulse(ta, T_NACKT - 0.7, T_NACKT + 0.5, 0.4, 0.4))], F_[0], F_[1], self.zc(*F_), bl)
                        else: Z(nm, self.m_geissel[0], F_[0], F_[1], self.zc(*F_), bl)
            elif ta < T_WEG - 0.1 or (ta < T_WEG + 0.75):
                x, y, w, s, g = self.g3.ort(ta); z = self.zc(x, y); wj = wmittel(lambda t: self.g3.ort(t)[2] if t < self.g3.t1 - 0.2 else self.PB, ta, 0.4)
                if ta < T_WEG:
                    if g: Gh("jesus", self.g_jn, x, y, z, wj, s)
                    else: Z("jesus", self.m_j_n if ta < T_MANTEL else self.m_j_purpur if ta < T_KRANZ else self.m_j_kranz if ta < T_AB else self.g_jd.ms, x, y, z, wj)
                # der Soldat hinter ihm (legt den Mantel um, nimmt ihn wieder ab), der an seiner Seite (setzt den Kranz auf)
                if ta < T_WEG - 0.1:
                    x, y, w, s, g = self.g3a.ort(ta)
                    if g: Gh("mantel_sold", self.g_ohne, x, y, self.zc(x, y), wmittel(lambda t: self.g3a.ort(t)[2] if t < self.g3a.t1 else self.PB, ta), s)
                    else:
                        u = max(pulse(ta, T_MANTEL - 1.0, T_MANTEL + 0.6, 0.5, 0.5), pulse(ta, T_AB - 0.9, T_AB + 0.25, 0.5, 0.3)); dd = 1.2 - 0.56 * ease(u)
                        Z("mantel_sold", self.m_beide[self._stufe(u)], PM[0] + dd * math.cos(a_w), PM[1] + dd * math.sin(a_w), self.zc(*PM), self.PB)
                if ta < T_WEG + 0.75:
                    x, y, w, s, g = self.g3b.ort(ta)
                    if g: Gh("kranz_sold", self.g_ohne, x, y, self.zc(x, y), wmittel(lambda t: self.g3b.ort(t)[2] if t < self.g3b.t1 else k_w, ta), s)
                    else:
                        u = pulse(ta, T_KRANZ - 1.0, T_KRANZ + 0.6, 0.5, 0.5); dd = 1.5 - 0.74 * ease(u)
                        Z("kranz_sold", self.m_hand[self._stufe(u)], PM[0] + dd * math.cos(self.PB - math.pi / 2), PM[1] + dd * math.sin(self.PB - math.pi / 2), self.zc(*PM), k_w)
            if ta >= T_WEG - 0.1:                                                                                             # hinaus durch die Tuer
                for nm, gg, g_ in (("mantel_sold", self.g4a, self.g_ohne), ("jesus", self.g4, self.g_jd), ("kranz_sold", self.g4b, self.g_ohne)):
                    if ta < gg.t0: continue
                    x, y, w, s, g = gg.ort(ta)
                    if y < yN + 0.45: Gh(nm, g_, x, y, self.zc(x, y), wmittel(lambda t, gg=gg: gg.ort(max(t, gg.t0 + 0.05))[2], ta, 0.25), s)
            if T_NACKT <= ta < T_AB: R.draw(self.m_haufen, M=P(C[0] + 0.5, C[1] - 1.5, self.zc(*C), 0.6))
        R.draw(self.m_kul); self.tor_zeichnen(self.tor_auf(ta)); self.tuer_zeichnen(self.tuer_auf(ta)); hell(1.0)

    def welt(self, cam, ta, t, **kw):
        return self.W.bild(cam, t, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True, **kw)

    def volk_nah(self, ta, cam):
        """1 = Figuren, 0 = Kloetze: der Wechsel liegt zwischen 300 und 380 m Abstand (in der Ferne; k16 beginnt bei 420 m mit Kloetzen)."""
        d = float(np.linalg.norm(np.asarray(cam.eye, float) - np.array([self.kspot[0] + 14.0, self.yT, self.zp]))); return 1.0 - ease(ramp(d, 300.0, 380.0))

    def volk_zeichnen(self, ta, cam, hell):
        n = len(self.volk) if ta < 1195 else 140; a = self.volk_nah(ta, cam)
        if float(np.hypot(cam.eye[0] - self.x1, cam.eye[1] - self.yT)) > 600: return
        if a < 0.996: self.p_v.draw(self.volk[:n], self.volk_g[:n] * (1.0 - a), self.volk_c[:n], emis=1.0)
        if a > 0.004: self.V.draw(hell, cam, sonne(ta)[0], gr=self.volk_g * a, wahl=np.arange(len(self.volk)) < n)

    def bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.1, cam); self.volk_zeichnen(ta, cam, hell)
        x, y, z, w, st, steht, verst, i = self.gef(ta)
        al = 0.75 * (1.0 - ramp(ta, 1181.0, 1184.0)) + 0.5 * ramp(ta, 1217.0, 1218.5)                       # die Linie, die die Anklaeger nicht ueberschreiten (k13)
        if al > 0: R.line(self.l_lin, BERN, 3.0, al, emis=1.3, dash=0.0, depth="vorn", vor=0.02)
        aw = pulse(ta, T_REIN1 - 1.4, self.T_HOF0 + 1.2, 0.4, 0.8) + pulse(ta, self.T_HOF1 - 0.3, T_TOR2 + 0.8, 0.3, 0.6)   # der Weg durch den Fluegel (nicht zu sehen)
        if aw > 0:
            hin = ta < 1200; u = ease(ramp(ta, T_REIN1 - 1.2, self.T_HOF0)) if hin else ease(ramp(ta, self.T_HOF1, T_TOR2))
            R.line(self.l_in, KG.BLAU, 2.5, 0.8 * aw, emis=1.3, to=max(u, 0.02) if hin else 1.0, frm=0.0 if hin else min(1.0 - u, 0.98), dash=0.0, depth="vorn", vor=0.02)
        d = float(np.linalg.norm(cam.eye - np.array([x, y, z]))); gr = float(np.clip(d / 150.0, 0.5, 4.0)) * max(float(np.clip((d - 55.0) / 45.0, 0, 1)), 1.0 if verst else 0.0)
        if gr > 0.01:
            q = (x, y, (self.zb + 17.6 if verst else z + 2.5)); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=0.8, alpha=0.5)
            R.ctx.depth_func = "<"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=1.1)
        self.W.schluss(cam, t, 0.25)
        return R.end(None, bloom=0.6, thr=0.95, vig=0.38)

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta)
        arr = self.bild_haupt(cam, ta, t); o = Overlay(cam); self.schrift(o, cam, ta)
        KG.uhr(o, 5, 1.0, zusatz="SHORTLY BEFORE 9 A.M." if ta >= 1220.7 else "MORNING"); frist_kurz(o, ta)
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k14 endet auf K_14_15, k16 beginnt auf K_15_16

    # -------------------------------------------------------------------------------------------- Schrift (5. Runde: ausgeduennt)
    def schrift(self, o, cam, ta):
        x1 = self.x1; yT = self.yT; zt = self.zt; zp = self.zp; bx, by = self.bema; C = self.C; zc = self.zc(*C); PM = self.PM
        S = KG.schild; pb = (bx, by, zt + 1.75)
        S(o, (bx, by, zt + 0.6), "THE JUDGMENT SEAT", pulse(ta, 1161.5, 1165.6, 0.4, 0.5), dx=120, dy=-150, size=28, fill=AMBER)
        e = 1173.9                                                                 # die vier Gruende um ihn
        S(o, pb, "CALLED “KING”", pulse(ta, 1166.4, e, 0.3, 0.5), dx=-360, dy=-230, size=27, fill=AMBER, dot=False)
        S(o, pb, "AT PASSOVER", pulse(ta, 1168.6, e, 0.3, 0.5), dx=170, dy=-240, size=27, fill=AMBER, dot=False)
        S(o, pb, "AFTER AN UPRISING", pulse(ta, 1169.9, e, 0.3, 0.5), dx=-460, dy=-110, size=27, fill=AMBER, dot=False)
        S(o, pb, "THREAT: “THE EMPEROR”", pulse(ta, 1171.7, e, 0.3, 0.5), dx=230, dy=-120, size=27, fill=RED, dot=False)
        blase.zeichne(o, cam, (bx, by, zt + 1.84), "k15_urteil", pulse(ta, T_URTEIL + 0.1, 1179.8, 0.22, 0.4), "l", 1.5)                     # 6. Runde: Pilatus spricht das Urteil (Blase statt Tafel)
        S(o, (self.xd - 14, self.yN - 16, self.zb + 1.0), "INNER COURTYARD", pulse(ta, 1184.9, 1188.6, 0.4, 0.5), dx=-200, dy=-120, size=28, fill=RED, sub="location assumed")
        KG.tafel(o, "FLOGGING", None, pulse(ta, 1190.2, 1197.2, 0.5, 0.5), farbe=RED, breite=330)
        aq = pulse(ta, 1204.7, 1207.4, 0.25, 0.5)
        if aq > 0:
            xq, yq, w_, h_ = 96, 786, 690, 92; o.plate((xq, yq, xq + w_, yq + h_), 0.9 * aq)
            o.text((xq + 28, yq + 16), "“HAIL, KING OF THE JEWS!”", "Inter-Bold.otf", 34, TEXT, aq, "l", 1.5, shadow=False); o.text((xq + 30, yq + 62), "MARK 15:18", "Inter-Medium.otf", 16, TEXT_DIM, aq, "l", 2.0, shadow=False)
        KG.quelle(o, "JOHN 19:13–16", pulse(ta, 1161.5, 1180.0, 0.5, 0.4)); KG.quelle(o, "MARK 15:15–20  ·  JOHN 19:1–3  ·  JOSEPHUS, JEWISH WAR 2.306", pulse(ta, 1187.4, 1214.0, 0.5, 0.4))


if __name__ == "__main__": run(Szene())
