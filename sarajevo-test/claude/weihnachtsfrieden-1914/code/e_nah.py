"""Nahes fuer Block E (e_lechfeld.py): was die Kamera aus der Naehe zeigt, wenn sie aus der Vogelperspektive hinunterfliegt – im Lechfeld-Modell.
Schauplaetze (eng beieinander, damit die Kamera STEHEN kann und nur wenige gerade, langsame Fahrten braucht):
  LEHR   Unterricht „Der Feind“ noerdlich der Gewehrausgabe (Tafel zur Kamera im Sueden, Lehrender mit Zeigestock, Kompanie im Halbrund) – in der Halbtotale ueber der Ausgabe zu sehen
  ALTAR  Feldaltar auf der Wiese (wie lechfeld.py, aber mit ausgearbeiteten Figuren; der Divisionspfarrer steht VOR dem Altar und spricht nach Norden zu Fahnen und Viereck)
  STRICK Ausgabe der Stricke an EINE Kompanie suedoestlich des Altars, am offenen Ende des Vierecks (Kiste, Unteroffizier, Schreiber, zwei Glieder; jeder dritte Mann traegt den Strick am Koppel)
BELEGT: Unterricht ueber den Feind (dass, nicht was); Feldgottesdienst, evangelischer Divisionspfarrer (Daumiller), „heiliger Krieg“; Stricke fuer EINE Kompanie,
je drei Mann eine fertige Schlinge; die Begruendung (Zivilisten schiessen in Belgien aus den Fenstern) wurde den Leuten GESAGT.
ANGENOMMEN: alle Orte im Lager, Ablauf und Haltung der Figuren, Tafelbild (nur die Ueberschrift), Kiste/Schreiber/Offizier bei der Strickausgabe, Tageszeit (Abend).
Regeln: je Bild neu gebaute Figuren haben ein festes `art`; Gegenstaende haengen an den tatsaechlichen Haenden; nichts gleitet (alle stehen)."""
import drei
import math
import numpy as np
from drei import Geo
import innen as I, front, heimat, lechfeld as LF

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def mix(p, q, k): return np.asarray(p, float) * (1 - k) + np.asarray(q, float) * k

LEHR = (-20.0, -50.0); LEHR_W = math.radians(98.0)                      # Tafelmitte; lokal +x (von den Zuhoerern zur Tafel) zeigt nach Azimut -8 Grad (die Tafel sieht zur Kamera im Sueden)
RP = (121.0, 20.0)                                                       # Strickausgabe im BAUPLAN: der Mann, der gerade seinen Strick bekommt (Blick -x); das Glied laeuft von ihm nach -y
ST_ORT = (51.13, 44.67)                                                   # ... und wo RP in der Welt steht (suedoestlich des Altars)
GLIED = 14                                                               # Maenner je Glied
UO = (119.80, 20.0)                                                      # der Unteroffizier ihm gegenueber
OFF = (118.2, 15.6)                                                      # der Offizier, der die Geschichte aus Belgien erzaehlt
STRICK_W = math.radians(173.0)                                            # die ganze Strickausgabe ist um RP gedreht: von der Kamera im Suedosten (Azimut -38) gesehen steht der Unteroffizier rechts vorn, das Glied laeuft schraeg in die Tiefe
SEIL = (0.60, 0.51, 0.33)                                  # Qualitaet: Hanf matter (im Abendgegenlicht leuchteten die Stricke wie Goldringe)

def wenzl_kopf(g):
    """Wenzl, die Hauptfigur, in jeder Einstellung gleich und sofort erkennbar (Vorgabe Runde 3): heller Augapfel mit dunkler Pupille, strohblondes Haar,
    eine blonde Straehne vorn rechts unter dem Muetzenrand; KEINE Wangenscheiben. Brauen (hell), Nase und Mund kommen aus lechfeld.gesicht (haar = WENZL_HAAR)."""
    import kopf
    if kopf.OHNE: return g                                                  # Koepfe ohne Gesicht (15.12.): auch kein Augapfel, keine Straehne – Wenzl erkennt man am strohblonden Haar
    hr = g.hr; e = Geo(); ab = 0.33 + 0.025 * math.sin(2 * 2.399 * 2.3); bl = np.array(front.WENZL_HAAR, float)
    for sd in (1, -1):
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.93, 0.93, 0.90), 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.893, sd * hr * ab, hr * 0.10) @ I.sc(hr * 0.034, hr * 0.088, hr * 0.070))      # Augapfel (hell), darauf die Pupille
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, (0.16, 0.22, 0.30), 0.0, 8, 6); I.add(e, a_, I.tr(hr * 0.905, sd * hr * ab, hr * 0.095) @ I.sc(hr * 0.030, hr * 0.046, hr * 0.052))
    for k, (y_, z_, w_) in enumerate(((-0.50, 0.23, 0.0), (-0.36, 0.26, 0.25), (-0.63, 0.20, -0.25))):                                                                   # die Straehne: drei flache Buschel, vorn rechts
        a_ = Geo(); a_.sphere((0, 0, 0), 1.0, bl * (1.0 - 0.06 * k), 0.0, 8, 5); I.add(e, a_, I.tr(hr * (0.80 if k else 0.83), hr * y_, hr * z_) @ I.rx(w_) @ I.sc(hr * 0.13, hr * 0.105, hr * 0.17))
    I.add(g, e, g.Hd); return g

class _LFX:
    """lechfeld mit zwei Zusaetzen fuer diese Szene: das Haar liegt UNTER der Muetze (volk.unter_muetze schliesst auch die Oeffnung im Deckel), und Wenzl bekommt
    sein einheitliches Aussehen (etwas kleiner als die Nachbarn). Wird auch momente.Momente untergeschoben (Gewehrausgabe)."""
    def __getattr__(self, n): return getattr(LF, n)
    @staticmethod
    def landser(*a, **kw):
        import volk
        if kw.get("wenzl"): kw["h"] = min(kw.get("h", 1.74), 1.68)
        g = LF.landser(*a, **kw); hands = getattr(g, "hands", None)
        if kw.get("muetze", True): g = volk.unter_muetze(g)
        return wenzl_kopf(g) if kw.get("wenzl") else g
LFX = _LFX()
def st_ort(p):
    """Punkt der Strickausgabe (Bauplan-Koordinaten, Glied laengs -y) -> Welt."""
    c, s_ = math.cos(STRICK_W), math.sin(STRICK_W); dx, dy = p[0] - RP[0], p[1] - RP[1]; q = (ST_ORT[0] + dx * c - dy * s_, ST_ORT[1] + dx * s_ + dy * c); return q if len(p) < 3 else (q[0], q[1], p[2])

def strick(wickel=True):
    """Aufgeschossener Strick mit FERTIGER Schlinge (Henkersknoten): Griffpunkt im Ursprung, haengt nach -z; Ebene y-z (von +x gesehen).
    Bund aus vier Lagen, darunter das freie Ende mit dem gewickelten Knoten und dem Auge."""
    g = Geo(); r = 0.0115
    def ring(cy, cz, a, b, x=0.0, n=14, rr=r, col=SEIL):
        P = [(x, cy + a * math.sin(k * 2 * math.pi / n), cz + b * math.cos(k * 2 * math.pi / n)) for k in range(n + 1)]
        for p, q in zip(P[:-1], P[1:]): I.limb(g, p, q, rr, rr, col, 5)
    if wickel:
        for k in range(4): ring(0.012 * (k % 2) - 0.006, -0.135, 0.105 + 0.006 * k, 0.125 + 0.004 * k, x=-0.018 + 0.012 * k)
        I.limb(g, (-0.02, 0, -0.035), (0.03, 0, -0.035), 0.030, 0.030, tuple(c * 0.86 for c in SEIL), 8)                      # Abbund oben
        z0 = -0.26
    else: z0 = 0.0
    I.limb(g, (0.0, 0.0, z0 + 0.01), (0.0, 0.0, z0 - 0.12), r, r, SEIL, 6)                                                     # freies Ende
    I.limb(g, (0.0, 0.0, z0 - 0.12), (0.0, 0.0, z0 - 0.235), 0.027, 0.027, tuple(c * 0.90 for c in SEIL), 9)                  # der gewickelte Knoten
    for k in range(5): zz = z0 - 0.13 - k * 0.022; I.limb(g, (0.0, 0.0, zz), (0.0, 0.0, zz - 0.012), 0.031, 0.031, tuple(c * 0.74 for c in SEIL), 9)
    ring(0.0, z0 - 0.235 - 0.125, 0.088, 0.125, n=18, rr=r * 1.05)                                                             # das Auge der Schlinge
    return g

def _sack(g, x, y, r):
    s_ = Geo(); s_.sphere((0, 0, 0), 1.0, np.array((0.47, 0.46, 0.36)) * r.uniform(0.9, 1.08), 0.0, 8, 5); I.add(g, s_, I.tr(x, y, 0.24) @ I.rz(r.uniform(0, 3.1)) @ I.sc(0.24, 0.19, 0.17))
    a_ = r.uniform(0, 3.1); I.limb(g, (x - 0.2 * math.cos(a_), y - 0.2 * math.sin(a_), 0.40), (x + 0.2 * math.cos(a_), y + 0.2 * math.sin(a_), 0.40), 0.055, 0.055, (0.40, 0.42, 0.40), 6)
def _pyramide(g, x, y):
    for k in range(3): a_ = k * 2.094 + 0.4; I.limb(g, (x + 0.42 * math.cos(a_), y + 0.42 * math.sin(a_), 0.08), (x - 0.03 * math.cos(a_), y - 0.03 * math.sin(a_), 1.26), 0.028, 0.014, (0.30, 0.19, 0.11), 5)
def _kiste(g, x, y, an, offen=True, B=(0.55, 0.36, 0.34)):
    k_ = Geo(); c_ = np.array((0.47, 0.38, 0.22)); a, b, h = B
    k_.box((-a, -b, 0.09), (a, b, 0.09 + h), c_); k_.box((-a - 0.02, -b - 0.02, 0.19), (a + 0.02, b + 0.02, 0.24), c_ * 0.6)
    if offen: k_.box((-a + 0.04, -b + 0.04, 0.09 + h), (a - 0.04, b - 0.04, 0.10 + h), (0.16, 0.13, 0.10)); k_.box((-a, b + 0.05, 0.09), (a, b + 0.10, 0.09 + 2 * b), c_ * 0.92)
    I.add(g, k_, I.tr(x, y, 0.0) @ I.rz(an))

class Nah:
    Z0 = 0.09                                                                 # Hoehe des feinen Bodens: alle Nahfiguren stehen darauf
    def __init__(self, W):
        self.W = W; R = self.R = W.R; self.tmp = {}; r = np.random.default_rng(1810); self.seil = strick(); self.seil_m = R.mesh(self.seil)
        self.mo = W.momente; self.mo.LF = LFX
        ax, ay = LF.ALTAR; self.M_lehr = I.place(LEHR[0], LEHR[1], 0.0, LEHR_W); self.M_st = I.tr(ST_ORT[0], ST_ORT[1], 0.0) @ I.rz(STRICK_W) @ I.tr(-RP[0], -RP[1], 0.0); self.M_altar = I.tr(ax, ay, 0.0) @ I.rz(math.pi)
        # ---- feiner Boden auf der Wiese (Altar) und oestlich davon (Stricke): gleiche Machart wie an der Gewehrausgabe, laeuft am Rand weich aus
        g = Geo(); kahl = [(ax, ay - 1.0, 9.0), (ax + 14.0, ay + 4.0, 4.0), (ax - 14.0, ay + 4.0, 4.5)] + [(ax - 36.0, ay - 28.0 + k * 9.0, 5.0) for k in range(7)] + [(ax + 52.0, ay - 28.0 + k * 9.0, 5.0) for k in range(7)] + [(ax - 39.0 + k * 9.0, ay + 37.0, 5.0) for k in range(9)]
        kahl += [(*st_ort(q[:2]), q[2]) for q in [(RP[0] + 0.5, RP[1] - k * 2.6, 2.4) for k in range(5)] + [(UO[0] - 1.2, UO[1] - 0.6, 2.6), (OFF[0], OFF[1], 1.8), (113.0, 9.0, 3.0)]]
        LF.feinboden(g, -40.0, 20.0, 110.0, 112.0, self.Z0, kahl=kahl); self.m_boden = R.mesh(g)
        # ---- Unterricht: Tafelgestell, Rucksackreihe, Gewehrpyramiden (fest); die Zuhoerer als eigenes Netz (verschwinden mit dem Tag)
        g = Geo(); l = Geo(); l.box((0.0, -2.6, 1.0), (0.10, 2.6, 3.4), (0.10, 0.12, 0.11)); l.box((0.03, -2.75, 0.9), (0.16, 2.75, 1.0), (0.40, 0.28, 0.16)); l.box((0.03, -2.75, 3.4), (0.16, 2.75, 3.5), (0.40, 0.28, 0.16))
        for sd in (-2.68, 2.68): l.box((0.03, sd - 0.07, 0.9), (0.16, sd + 0.07, 3.5), (0.40, 0.28, 0.16)); I.limb(l, (0.22, sd * 0.9, 0.0), (0.22, sd * 0.9, 3.4), 0.07, 0.07, (0.36, 0.26, 0.16), 6); I.limb(l, (1.5, sd * 0.9, 0.0), (0.22, sd * 0.9, 2.6), 0.05, 0.05, (0.36, 0.26, 0.16), 5)
        heimat.schrift(l, "Der Feind", 1.25, (-0.03, 0.0, 2.1), (0, -1, 0), (0, 0, 1), (0.95, 0.30, 0.24), 0.18, font="LiberationSerif-Bold.ttf")
        l.box((-0.025, -2.25, 1.90), (-0.005, 2.25, 1.95), (0.92, 0.92, 0.88), 0.1)                                               # Kreidestrich darunter
        l.box((-0.12, -2.5, 0.98), (0.0, 2.5, 1.02), (0.40, 0.28, 0.16)); l.box((-0.10, 1.6, 1.02), (-0.02, 1.9, 1.07), (0.93, 0.93, 0.90))   # Kreideablage, Schwamm
        for k in range(9): _sack(l, -13.2 + r.uniform(-0.1, 0.1), -5.6 + k * 0.62, r)
        for k in range(5): _pyramide(l, -12.2, -6.0 + k * 3.0)
        I.add(g, l, self.M_lehr); self.m_lehr_fest = R.mesh(g)
        self.lehrer_ort = (-0.95, -3.35)
        g = Geo(); l = Geo(); n = 0; self.hoerer = []
        for a, rad in enumerate((4.3, 5.45, 6.6, 7.75, 8.9)):
            m_ = int(2 * 1.12 * rad / 0.86)
            for w_ in np.linspace(-1.12, 1.12, m_):
                x_, y_ = -rad * math.cos(w_) + r.uniform(-0.10, 0.10), rad * math.sin(w_) + r.uniform(-0.10, 0.10); n += 1
                if math.hypot(x_ - self.lehrer_ort[0], y_ - self.lehrer_ort[1]) < 1.6: continue
                ar = ((0.5, 1.2), (0.5, 1.2)) if r.random() < 0.22 else ((0.15, 0.35), (0.15, 0.35)) if r.random() < 0.5 else None; kw = {} if ar is None else dict(arms=ar)
                wk = math.atan2(-0.6 - y_, 0.0 - x_)                                                                           # Blick zur Tafel / zum Lehrenden
                f = LFX.landser("fuss" if r.random() < 0.35 else None, rucksack=False, nah=True, art=200 + n, bart="schnauz" if r.random() < 0.18 else None, h=r.uniform(1.64, 1.83), turn=r.uniform(-0.2, 0.2), nod=r.uniform(-0.10, 0.08), **kw)
                I.put(l, f, x_, y_, self.Z0, wk + r.uniform(-0.08, 0.08)); self.hoerer.append((x_, y_))
        I.add(g, l, self.M_lehr); self.m_lehr = R.mesh(g)
        # ---- Feldaltar (wie lechfeld.py, Figuren ausgearbeitet, ohne Pfarrer und ohne die alte Strick-Gruppe)
        al = Geo()
        for k in range(3): al.box((-5.0 + k * 0.5, -2.0 + k * 0.5, 0.1), (5.0 - k * 0.5, 4.0 - k * 0.3, 0.3 + k * 0.22), (0.50, 0.42, 0.30))
        al.box((-1.7, 1.6, 0.74), (1.7, 2.9, 1.80), (0.50, 0.48, 0.45)); al.box((-0.12, 3.0, 0.74), (0.12, 3.24, 6.4), (0.30, 0.22, 0.14)); al.box((-1.3, 3.0, 5.0), (1.3, 3.24, 5.26), (0.30, 0.22, 0.14))
        al.box((-1.72, 1.58, 1.55), (1.72, 2.92, 1.81), (0.56, 0.54, 0.50)); al.box((-0.5, 1.85, 1.81), (0.5, 2.6, 1.84), (0.52, 0.16, 0.14)); al.box((-0.2, 2.0, 1.84), (0.2, 2.45, 1.90), (0.16, 0.12, 0.10))   # Tuch, Parament, Bibel
        for sd in (-1.2, 1.2): I.limb(al, (sd, 2.2, 1.80), (sd, 2.2, 2.4), 0.05, 0.04, (0.93, 0.9, 0.84), 6); al.sphere((sd, 2.2, 2.47), 0.05, (1.0, 0.76, 0.36), 0.6, 6, 4)
        I.limb(al, (-9.0, 1.0, 0), (-9.0, 1.0, 9.0), 0.08, 0.05, (0.70, 0.70, 0.68), 6)
        for k_ in range(5):
            for j_ in range(8): al.box((-8.9 + j_ * 0.4, 0.97, 6.6 + k_ * 0.45), (-8.5 + j_ * 0.4, 1.03, 7.05 + k_ * 0.45), (0.60, 0.61, 0.63) if (k_ + j_) % 2 else (0.26, 0.44, 0.70))
        for k_, fx_ in enumerate((-3.4, -2.6, -1.8, 1.8, 2.6, 3.4)):                                                                # Fahnenweihe 18.10. (belegt: sechs neue Fahnen fuer die Brigade)
            I.limb(al, (fx_, -5.1, 0.09), (fx_, -5.1, 3.1), 0.03, 0.03, (0.30, 0.22, 0.14), 5); al.box((fx_ - 0.02, -5.1, 1.9), (fx_ + 0.02, -3.95, 3.0), (0.52, 0.53, 0.56)); al.box((fx_ - 0.025, -4.75, 2.25), (fx_ + 0.025, -4.3, 2.65), (0.32, 0.55, 0.85))
            I.put(al, LFX.landser(None, rucksack=False, nah=True, art=60 + k_, muetze=False, nod=0.12, reach=(None, I.lokal((fx_, -5.12, 1.28), fx_, -5.5, 0.09, math.pi / 2))), fx_, -5.5, 0.09, math.pi / 2)   # die Rechte haelt die Fahnenstange
        for j in range(10): I.put(al, LFX.landser(None, rucksack=False, nah=True, art=70 + j, muetze=False, h=1.78, nod=0.16, bart="schnauz" if j % 3 == 0 else None, arms=((0.3, 1.4), (0.3, 1.4))), -12.0 - (j % 5) * 1.2, -3.0 - (j // 5) * 1.3, self.Z0, -math.pi / 2)   # Offiziere, Muetze ab
        for j in range(18):                                                                                                         # Regimentsmusik: waehrend der Predigt ruht das Instrument am rechten Arm (Runde 7d: vorher hielten alle die leeren Haende hoch)
            fm = LFX.landser(None, rucksack=False, nah=True, art=90 + j, arms=((0.12, 0.30), (0.45, 1.25)) if drei.LOOK else ((1.2, 1.5), (1.2, 1.5)))
            if drei.LOOK:
                hp = np.asarray(fm.hands[1], float); ms = (0.80, 0.62, 0.22); gr = (0.085, 0.13, 0.17)[j % 3]
                I.limb(fm, tuple(hp + (0.0, 0.0, -0.05)), tuple(hp + (0.03, 0.0, 0.34)), 0.022, 0.030, ms, 8); I.limb(fm, tuple(hp + (0.03, 0.0, 0.34)), tuple(hp + (0.05, 0.0, 0.34 + gr * 1.3)), 0.032, gr, ms, 12)   # Rohr und Schallbecher nach oben
                fm.sphere(tuple(hp + (0.0, 0.0, -0.07)), 0.03, ms, 0.0, 8, 5)
            I.put(al, fm, 11.0 + (j % 6) * 1.2, -3.0 - (j // 6) * 1.3, self.Z0, -math.pi / 2)                                              # Regimentsmusik
        g = Geo(); I.add(g, al, self.M_altar); self.m_altar = R.mesh(g); self.pfarrer_ort = (ax, ay - 0.4, 0.74)
        # ---- Strickausgabe: zwei Glieder (Blick nach Westen, zur tiefen Sonne), Kiste mit Stricken, Schreiber am Tisch, Pyramiden und Rucksaecke dahinter, Wagen
        g0 = Geo(); g = Geo(); self.glied = []; n = 0
        for gl in range(2):
            for k in range(GLIED):
                if k == 0: continue                                                                                            # der Mann, der gerade seinen Strick bekommt, wird je Bild gebaut; sein Hintermann fehlt (dort faehrt die Kamera vorbei)
                x_, y_ = RP[0] + gl * 1.15 + r.uniform(-0.04, 0.04), RP[1] - k * 0.86 + r.uniform(-0.04, 0.04); n += 1; hat = (k % 3 == 0) if gl == 0 else (k % 3 == 1)
                zl = OFF if k > 1 else (UO[0] + 0.6, UO[1]); wo = math.atan2(zl[1] - y_, zl[0] - x_); tn = float(np.clip((wo % (2 * math.pi)) - math.pi, -0.6, 0.6))   # Kopf zum Erzaehler; die vordersten sehen der Uebergabe zu
                f = LFX.landser(None, rucksack=False, nah=True, art=300 + n, bart="schnauz" if r.random() < 0.15 else None, h=r.uniform(1.65, 1.82), turn=tn + r.uniform(-0.06, 0.06), nod=r.uniform(-0.04, 0.08))
                if hat: I.add(f, self.seil, I.tr(0.150 * f.s, -0.115 * f.s, 1.03 * f.s))                                          # Strick am Koppel: jeder dritte Mann
                I.put(g, f, x_, y_, self.Z0, math.pi + r.uniform(-0.05, 0.05)); self.glied.append((*st_ort((x_, y_)), gl, k, hat))
        for k in range(3): _pyramide(g, RP[0] + 3.6, RP[1] - 1.0 - k * 2.6)
        for k in range(8): _sack(g, RP[0] + 4.9 + r.uniform(-0.08, 0.08), RP[1] - 0.4 - k * 0.86, r)
        kx, ky = UO[0] - 0.75, UO[1] - 0.95; _kiste(g, kx, ky, 0.25, True, (0.62, 0.40, 0.36)); self.kiste = (kx, ky)
        for k in range(6): I.add(g, self.seil, I.tr(kx + 0.10 * math.cos(k * 2.1), ky + 0.17 * math.sin(k * 1.3), 0.50 + 0.022 * k) @ I.rz(0.25 + (k % 2) * math.pi + 0.12 * math.sin(k * 3.0)) @ I.ry(math.pi / 2) @ I.tr(0.0, 0.0, 0.37))   # Stricke liegen aufgeschossen in der Kiste
        _kiste(g, kx - 1.5, ky - 0.5, 1.3, False, (0.62, 0.40, 0.36))
        sx, sy = OFF[0] - 1.6, OFF[1] - 5.2                                                                                       # Schreiber: Tisch auf Boecken, Liste, sitzt auf einer Kiste
        g.box((sx - 0.40, sy - 0.55, 0.78), (sx + 0.40, sy + 0.55, 0.83), (0.46, 0.36, 0.22)); g.box((sx - 0.2, sy - 0.32, 0.83), (sx + 0.14, sy + 0.16, 0.845), (0.93, 0.91, 0.84))
        for yy in (sy - 0.45, sy + 0.45):
            for xx in (sx - 0.32, sx + 0.32): I.limb(g, (xx, yy, 0.05), (xx, yy, 0.78), 0.03, 0.03, (0.36, 0.27, 0.16), 4)
        g.box((sx - 1.05, sy - 0.25, 0.05), (sx - 0.55, sy + 0.25, 0.51), (0.47, 0.38, 0.22)); self.schreiber_ort = (sx - 0.80, sy, self.Z0)
        if not drei.LOOK: I.put(g, LFX.landser(None, rucksack=False, nah=True, art=351, sit=True, seat=0.42, nod=0.3, arms=((1.0, 1.0), (1.0, 1.0))), sx - 0.80, sy, self.Z0, 0.0)   # im neuen Look schreibt er (schreiber(), je Bild)
        LF.wagen(g, 110.5, 6.0, 1.9, r, "kisten")
        I.add(g0, g, self.M_st); self.m_komp = R.mesh(g0)

    # ------------------------------------------------------------------------------------------------ je Bild neu gebaute Netze
    def netz(self, name, geo):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; return m
    def ausgabe(self, u):
        """Gewehrausgabe am mittleren Tisch (momente.Momente.ausgabe), in Weltlage."""
        g = Geo(); I.add(g, self.mo.ausgabe(u), I.place(self.W.ausgabe[0] - 0.5, self.W.ausgabe[1], 0.0, 0.0)); return g
    def schreiber(self, u):
        """Runde 9: die beiden Schreiber (Gewehrausgabe, mittlerer Tisch; Strickausgabe) schreiben in ihre Listen (lechfeld.schreibfigur), in Weltlage."""
        g = Geo(); p = getattr(self.W, "schreiber_ort", None)
        if p is not None: I.put(g, LF.schreibfigur(u, 352, p[3], True), p[0], p[1], p[2], 0.0)
        q = self.schreiber_ort; h = Geo(); I.put(h, LF.schreibfigur(u + 3.1, 351, 0.845 - q[2], True), q[0], q[1], q[2], 0.0); I.add(g, h, self.M_st); return g
    def lehrer(self, u):
        """Der Lehrende neben der Tafel: Zeigestock fuehrt langsam die Ueberschrift entlang, der Kopf geht zwischen Tafel und Kompanie hin und her."""
        lx, ly = self.lehrer_ort; w = math.pi - 0.55; spitze = np.array((-0.06, -1.55 + 0.75 * math.sin(u * 1.1), 2.02 + 0.03 * math.sin(u * 2.2))); hand = np.array((lx + 0.30, ly + 0.62, 1.50))
        f = LFX.landser(None, rucksack=False, nah=True, art=41, bart="schnauz", h=1.80, hair=(0.30, 0.22, 0.14), reach=(None, I.lokal(tuple(hand), lx, ly, self.Z0, w)), turn=0.55 * math.sin(u * 0.55 + 0.6) - 0.25, nod=0.04, lean=0.02 * math.sin(u * 0.8), arms=((0.25 + 0.75 * max(0.0, math.sin(u * 1.25 - 0.6)) ** 2, 0.5 + 0.7 * max(0.0, math.sin(u * 1.25 - 0.6)) ** 2), (0.2, 0.3)))   # die Linke unterstreicht, was er sagt
        g = Geo(); I.put(g, f, lx, ly, self.Z0, w); M = I.place(lx, ly, self.Z0, w); h = (M @ np.append(np.asarray(f.hands[1], float), 1.0))[:3]; d = spitze - h; L = float(np.linalg.norm(d)); d = d / L
        I.limb(g, tuple(h - d * 0.12), tuple(h + d * (L - 0.01)), 0.014, 0.008, (0.62, 0.50, 0.30), 6)
        o = Geo(); I.add(o, g, self.M_lehr); return o
    def pfarrer(self, u, blick=math.radians(82.0)):
        """Evangelischer Divisionspfarrer (Talar, Beffchen, Barett), steht vor dem Altar und spricht nach Norden zu den Fahnen und dem angetretenen Viereck: die Arme heben sich, bei 'heiliger Krieg' weist die Rechte nach oben. u = s."""
        heb = sm(0.0, 1.6, u); hoch = sm(2.6, 3.5, u) * (1 - sm(5.2, 6.2, u)); wg = 0.04 * math.sin(u * 1.7)
        g = LF.gesicht(I.figur(h=1.78, coat=(0.07, 0.07, 0.08), legs=(0.06, 0.06, 0.07), skirt=1, long_hair=False, style="kurz", hair=(0.30, 0.24, 0.18), reach=(tuple(mix((0.10, 0.26, 0.93), (0.33, 0.36, 1.20 + wg), heb)), tuple(mix(mix((0.10, -0.26, 0.93), (0.33, -0.36, 1.20 - wg), heb), (0.20, -0.30, 2.00), hoch))), lean=0.03 + 0.03 * hoch, nod=-0.05 - 0.10 * hoch, turn=0.25 * math.sin(u * 0.5)), art=17, haar=(0.30, 0.24, 0.18))
        sc = g.s; hr = g.hr; d = Geo()
        for sd in (1, -1): d.box((0.125 * sc, sd * 0.004 * sc if sd > 0 else -0.034 * sc, 0.47 * sc), (0.142 * sc, 0.034 * sc if sd > 0 else -0.004 * sc, 0.56 * sc), (0.96, 0.96, 0.94))
        I.add(g, d, g.T); m = Geo(); m.revolve([(hr * 1.0, hr * 0.45), (hr * 1.22, hr * 0.80), (hr * 1.18, hr * 0.92), (0.004, hr * 0.98)], 8, (0.06, 0.06, 0.07)); m.revolve([(hr * 0.03, hr * 0.9795), (1e-4, hr * 0.9805)], 8, (0.06, 0.06, 0.07)); I.add(g, m, g.Hd)
        o = Geo(); p = self.pfarrer_ort; I.put(o, g, p[0], p[1], p[2], blick); return o
    def strickgabe(self, u, pruef=None):
        """Der Unteroffizier reicht den aufgeschossenen Strick mit der fertigen Schlinge hinueber (0,6–1,8), der Mann fasst zu (1,5–2,3), der Unteroffizier laesst los (2,4–3,0),
        der Mann zieht ihn an sich und sieht darauf hinunter (3,0–4,2). Der Strick haengt immer an der tatsaechlichen Hand (erst des einen, dann des anderen)."""
        g = Geo(); geben = sm(0.6, 1.8, u); da = sm(1.5, 2.3, u); los = sm(2.4, 3.0, u); zieh = sm(3.0, 4.2, u); weg = sm(3.0, 3.9, u)
        heb = sm(4.4, 5.6, u); auf = sm(6.6, 7.4, u) * (1 - sm(9.0, 9.9, u)); zit = 0.006 * math.sin(u * 2.3) * heb                 # Wenzl hebt die Schlinge vor sich, sieht sie an – und kurz zum Offizier auf, dann wieder hinunter
        A, B, C = np.array((UO[0] + 0.30, UO[1] - 0.10, 1.30)), np.array((UO[0] + 0.60, UO[1], 1.36)), np.array((RP[0] - 0.33, RP[1] + 0.02, 1.22))
        hu = mix(mix(A, B, geben), (UO[0] + 0.12, UO[1] - 0.25, 0.98), weg); griff = mix(mix(B, C, zieh), (RP[0] - 0.36, RP[1] + 0.03, 1.36 + zit), heb)
        uo = LFX.landser(None, rucksack=False, nah=True, art=52, bart="schnauz", h=1.77, hair=(0.26, 0.19, 0.13), reach=(I.lokal((UO[0] + 0.26, UO[1] + 0.22, 1.16), UO[0], UO[1], self.Z0, 0.0), I.lokal(tuple(hu), UO[0], UO[1], self.Z0, 0.0)), lean=0.10 * geben * (1 - weg), nod=0.10 + 0.08 * geben, turn=0.0)
        hl = np.asarray(uo.hands[0], float)
        for k in range(3): I.add(uo, self.seil, I.tr(hl[0] - 0.05 - 0.03 * k, hl[1] - 0.03 + 0.05 * k, hl[2] + 0.02) @ I.rz(0.5 + 0.35 * k))   # Runde 12 (Flimmern 3:06–3:11): Windungen weiter auseinander (vorher 2–3,5 cm, deckungsgleiche Flaechen)                 # weitere Stricke ueber dem linken Unterarm
        I.put(g, uo, UO[0], UO[1], self.Z0, 0.0)
        mr = mix((RP[0] - 0.12, RP[1] + 0.24, 0.92), griff + (0.0, 0.0, 0.0), da); ml = mix((RP[0] - 0.12, RP[1] - 0.24, 0.92), griff + (0.02, -0.07, -0.20), sm(2.2, 3.2, u))
        ma = LFX.landser(None, rucksack=False, nah=True, wenzl=True, art=2, reach=(I.lokal(tuple(ml), RP[0], RP[1], self.Z0, math.pi), I.lokal(tuple(mr), RP[0], RP[1], self.Z0, math.pi)), lean=0.10 * da * (1 - zieh) - 0.03 * heb, nod=0.05 + 0.30 * zieh * (1 - 0.8 * auf), turn=0.45 * auf)
        I.put(g, ma, RP[0], RP[1], self.Z0, math.pi)
        hU = (I.place(UO[0], UO[1], self.Z0, 0.0) @ np.append(np.asarray(uo.hands[1], float), 1.0))[:3]; hM = (I.place(RP[0], RP[1], self.Z0, math.pi) @ np.append(np.asarray(ma.hands[1], float), 1.0))[:3]
        p = hU * (1 - los) + hM * los; MS = I.tr(p[0], p[1], p[2] - 0.03) @ I.rz(math.radians(135.0)); I.add(g, self.seil, MS)                          # Ebene der Schlinge zur Kamera (steht im Suedosten)
        if pruef is not None:                                                                                         # Abstaende Hand–Soll, Hand–Hand; Strick gegen die Koerperachsen (Rumpf ~0,16 m) und den Boden
            V = self.seil.data()[:, :3] @ MS[:3, :3].T + MS[:3, 3]; ob = V[V[:, 2] > 0.75]
            pruef.append((u, float(np.linalg.norm(hU - np.asarray(hu))), float(np.linalg.norm(hM - np.asarray(mr))) if da > 0.98 else 0.0, float(np.linalg.norm(hU - hM)) if 0.3 < los < 0.7 else 0.0,
                          float(np.hypot(ob[:, 0] - UO[0], ob[:, 1] - UO[1]).min()), float(np.hypot(ob[:, 0] - RP[0], ob[:, 1] - RP[1]).min()), float(V[:, 2].min())))
        o = Geo(); I.add(o, g, self.M_st); return o
    def offizier(self, u):
        """Der Offizier, der der Kompanie erzaehlt, was in Belgien geschehe (u = s seit Beginn; vorher steht er mit den Haenden auf dem Ruecken): weist nach Westen, dann zu den Stricken."""
        zeig = sm(0.2, 1.1, u) * (1 - sm(2.6, 3.6, u)); zw = sm(4.6, 5.4, u) * (1 - sm(6.6, 7.4, u)); red = sm(0.0, 0.6, u)
        rr = (None, tuple(mix(mix((0.06, -0.27, 0.93), (0.10, -0.62, 1.52), zeig), (0.50, -0.20, 1.18), zw)))
        f = LFX.landser(None, rucksack=False, nah=True, art=45, bart="schnauz", h=1.82, hair=(0.24, 0.18, 0.12), reach=rr, turn=0.35 * math.sin(u * 0.9) * red, nod=0.02, lean=0.02 * math.sin(u * 1.3) * red)
        d = Geo(); sc = f.s; d.box((-0.02 * sc, 0.19 * sc, 0.16 * sc), (0.10 * sc, 0.235 * sc, 0.30 * sc), (0.30, 0.20, 0.12)); d.box((0.04 * sc, -0.24 * sc, 0.20 * sc), (0.14 * sc, -0.19 * sc, 0.31 * sc), (0.16, 0.12, 0.09))      # Pistolentasche, Fernglasbehaelter
        for sd in (1, -1): d.box((-0.045 * sc, sd * 0.12 * sc, 0.580 * sc), (0.055 * sc, sd * 0.24 * sc, 0.590 * sc), (0.78, 0.78, 0.74))                                                              # helle Achselstuecke
        I.add(f, d, f.T); g = Geo(); I.put(g, f, OFF[0], OFF[1], self.Z0, 0.0); o = Geo(); I.add(o, g, self.M_st); return o
