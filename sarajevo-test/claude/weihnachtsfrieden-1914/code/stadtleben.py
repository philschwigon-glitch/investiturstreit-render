"""Leben in Schwandorf am Abend des 1. August 1914 (zu schwandorf.py): Kleinigkeiten, die von selbst geschehen.
BELEGT ist nur: Am 1. August wurde die Mobilmachung durch Anschlaege bekannt gemacht (Wortlaut des Plakats sinngemaess). ALLES andere ist ANGENOMMEN
(ortsuebliches Abendleben): Brunnen, Laternen, Linden, Baenke, drei Anschlagstellen, Zulauf der Leute, Spaziergaenger, Fuhrwerk, Kinder, Hund, Huehner, Tauben, Kaminrauch,
die Leute vor dem Hauptanschlag (Typen, Kleidung, Gesten), Wenzl mit der Zeitung am Rand der Traube, Name und Aufmachung der Zeitung.
Regel: Wer sich bewegt, bewegt die Beine (Gangphasen haengen an der Wegstrecke). Alles ist eine reine Funktion der Zeit.
Wege: Alle festen Dinge stehen als Kapseln in self.hind; Ankerplaetze, Zulaufwege, Fahrspur und Kinderrunde werden beim Bau dagegen geprueft (pruefe() misst nach).
Nahfiguren (nah()) = ausgearbeitete Buerger fuer die Naheinstellung am Hauptanschlag (Tafel 1); sie und Wenzl werden nur mit bild(..., wenzl=True) gezeichnet."""
import math
import numpy as np
from PIL import Image
import drei
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, ort, schwandorf as SW, bauten as B

def buerger(v, gang=None, amp=1.0):
    """Mengenfigur Zivil (Blick +x): 0 Buerger im dunklen Anzug mit Hut, 1 Arbeiter in Hemd und Weste mit Schiebermuetze, 2 Frau in Bluse und langem Rock, 3 Frau im dunklen Kleid, 4 Bub."""
    ph = None if gang is None else gang / (2 * math.pi)
    if v == 0: return LF.mann(ph, col=(0.20, 0.20, 0.23), hut=(0.14, 0.13, 0.13), gepaeck=False, gewehr=False, hose=(0.17, 0.17, 0.19), amp=amp)
    if v == 1: return LF.mann(ph, col=(0.74, 0.70, 0.60), hut=(0.34, 0.30, 0.24), gepaeck=False, gewehr=False, hose=(0.30, 0.26, 0.21), amp=amp)
    if v == 4: return LF.mann(ph, col=(0.62, 0.60, 0.52), muetze=False, gepaeck=False, gewehr=False, hose=(0.26, 0.24, 0.22), haar=(0.50, 0.38, 0.22), amp=amp)
    col, rock = (((0.86, 0.84, 0.78), (0.34, 0.30, 0.36)) if v == 2 else ((0.30, 0.26, 0.26), (0.26, 0.22, 0.22)))
    g = LF.mann(ph, col=col, muetze=False, gepaeck=False, gewehr=False, hose=rock, haar=(0.30, 0.20, 0.12), amp=amp * 0.6); sw = 0.0 if ph is None else 0.05 * amp * math.sin(2 * math.pi * ph)
    r = Geo(); r.revolve([(0.17, 0.98), (0.20, 0.80), (0.30, 0.10), (0.31, 0.06), (0.0, 0.06)], 10, rock); I.add(g, r, I.tr(sw, 0, 0) @ I.sc(1.0, 0.9, 1.0)); g.sphere((-0.10, 0.0, 1.66), 0.07, (0.30, 0.20, 0.12), 0.0, 6, 4); return g

# ------------------------------------------------------------------------------------------------ ausgearbeitete Buerger (Naheinstellung)
STROH = (0.86, 0.76, 0.50); WEISS = (0.90, 0.89, 0.84)
def hut(g, art, col=(0.15, 0.14, 0.14), band=(0.16, 0.14, 0.20)):
    """Kopfbedeckung von 1914 auf die Kopfmatrix setzen: melone | stroh (Kreissaege) | filz | schieber | dame | tuch."""
    hr = g.hr; m = Geo(); col = tuple(col)
    if art == "melone": m.revolve([(hr * 1.02, hr * 0.38), (hr * 1.05, hr * 0.80), (hr * 0.90, hr * 1.14), (hr * 0.50, hr * 1.30), (0.004, hr * 1.33)], 18, col); m.revolve([(hr * 1.50, hr * 0.45), (hr * 1.02, hr * 0.39)], 18, col); m.revolve([(hr * 1.06, hr * 0.42), (hr * 1.065, hr * 0.56)], 18, tuple(c * 0.6 for c in col))
    elif art == "stroh": m.revolve([(hr * 1.03, hr * 0.40), (hr * 1.03, hr * 0.90), (0.004, hr * 0.92)], 20, STROH); m.revolve([(hr * 1.05, hr * 0.44), (hr * 1.05, hr * 0.63)], 20, band); m.revolve([(hr * 1.62, hr * 0.40), (hr * 1.03, hr * 0.42)], 20, tuple(c * 0.94 for c in STROH)); m.revolve([(hr * 1.62, hr * 0.40), (hr * 1.62, hr * 0.44), (hr * 1.03, hr * 0.46)], 20, STROH)
    elif art == "filz": m.revolve([(hr * 1.02, hr * 0.38), (hr * 1.02, hr * 0.92), (hr * 0.78, hr * 1.20), (0.004, hr * 1.10)], 16, col); m.revolve([(hr * 1.66, hr * 0.36), (hr * 1.02, hr * 0.42)], 18, col); m.revolve([(hr * 1.04, hr * 0.42), (hr * 1.04, hr * 0.54)], 16, tuple(c * 0.6 for c in col))
    elif art == "schieber": m.revolve([(hr * 0.98, hr * 0.42), (hr * 1.10, hr * 0.74), (hr * 0.9, hr * 1.02), (0.01, hr * 1.10)], 18, col); m.box((hr * 0.7, -hr * 0.62, hr * 0.42), (hr * 1.5, hr * 0.62, hr * 0.50), tuple(c * 0.75 for c in col))
    elif art == "dame":
        m.revolve([(hr * 1.02, hr * 0.52), (hr * 0.98, hr * 0.98), (0.004, hr * 1.04)], 18, col); m.revolve([(hr * 1.95, hr * 0.50), (hr * 1.02, hr * 0.58)], 20, col); m.revolve([(hr * 1.95, hr * 0.50), (hr * 1.95, hr * 0.54), (hr * 1.02, hr * 0.62)], 20, col); m.revolve([(hr * 1.04, hr * 0.60), (hr * 1.03, hr * 0.76)], 18, band)
        for k in range(3): m.sphere((hr * 0.95 * math.cos(1.2 + 0.5 * k), hr * 0.95 * math.sin(1.2 + 0.5 * k), hr * 0.74), hr * 0.17, ((0.80, 0.30, 0.28), (0.90, 0.84, 0.60), (0.72, 0.36, 0.50))[k], 0.0, 6, 4)
    elif art == "tuch" and drei.LOOK:                                                          # Runde 7e: das Tuch liegt UEBER Haar und Dutt (vorher stiess das Haar durch – braune Flecken auf dem weissen Tuch)
        t = Geo(); t.sphere((0, 0, 0), 1.0, col, 0.0, 16, 10); I.add(m, t, I.tr(-hr * 0.24, 0, hr * 0.16) @ I.sc(hr * 1.14, hr * 1.13, hr * 1.20))
        t = Geo(); t.sphere((0, 0, 0), 1.0, col, 0.0, 12, 8); I.add(m, t, I.tr(-hr * 0.80, 0, hr * 0.74) @ I.sc(hr * 0.56, hr * 0.56, hr * 0.52)); m.sphere((-hr * 0.60, 0, -hr * 0.95), hr * 0.30, col, 0.0, 6, 4)
    elif art == "tuch": t = Geo(); t.sphere((0, 0, 0), 1.0, col, 0.0, 14, 9); I.add(m, t, I.tr(-hr * 0.16, 0, hr * 0.10) @ I.sc(hr * 1.02, hr * 1.02, hr * 1.16)); m.sphere((-hr * 0.55, 0, -hr * 0.95), hr * 0.30, col, 0.0, 6, 4)
    I.add(g, m, g.Hd); return g

TYPEN = dict(herr=dict(coat=(0.20, 0.20, 0.23), legs=(0.16, 0.16, 0.18), hut="melone"), herr2=dict(coat=(0.33, 0.29, 0.24), legs=(0.24, 0.22, 0.20), hut="stroh"), herr3=dict(coat=(0.29, 0.31, 0.36), legs=(0.20, 0.21, 0.25), hut="filz"),
             arbeiter=dict(coat=(0.80, 0.77, 0.68), legs=(0.30, 0.26, 0.21), hut="schieber", weste=(0.26, 0.22, 0.18)), knecht=dict(coat=(0.62, 0.66, 0.72), legs=(0.26, 0.24, 0.22), hut="schieber", weste=(0.34, 0.26, 0.18)),
             frau=dict(coat=(0.88, 0.86, 0.80), legs=(0.20, 0.18, 0.18), rock=(0.33, 0.29, 0.35), style="dutt"), frau2=dict(coat=(0.66, 0.74, 0.82), legs=(0.20, 0.18, 0.18), rock=(0.24, 0.27, 0.36), style="dutt", hut="dame"),
             magd=dict(coat=(0.84, 0.80, 0.70), legs=(0.20, 0.18, 0.18), rock=(0.40, 0.32, 0.24), style="dutt", schuerze=True, hut="tuch"), witwe=dict(coat=(0.13, 0.12, 0.13), legs=(0.10, 0.10, 0.10), rock=(0.12, 0.11, 0.12), style="dutt", hut="tuch"),
             bub=dict(coat=(0.78, 0.76, 0.68), legs=(0.26, 0.24, 0.22), hut="schieber", h=1.30, weste=None, style="topf"), maedel=dict(coat=(0.80, 0.62, 0.56), legs=(0.20, 0.18, 0.18), rock=(0.76, 0.58, 0.52), h=1.18, style="zopf"),
             alter=dict(coat=(0.24, 0.23, 0.21), legs=(0.20, 0.19, 0.18), hut="filz", hair=(0.80, 0.80, 0.78), bart="voll", lean=0.13), dicker=dict(coat=(0.30, 0.27, 0.22), legs=(0.22, 0.20, 0.18), hut="stroh", bauch=1.0, bart="schnauz", weste=(0.62, 0.56, 0.42)),
             langer=dict(coat=(0.17, 0.17, 0.19), legs=(0.14, 0.14, 0.16), hut="melone", h=1.93, bart="schnauz"))
def nah(typ="herr", art=1, hutart=None, bart=None, hutfarbe=None, **kw):
    """Ausgearbeiteter Buerger von 1914 (Blick +x): I.figur mit Gesicht (LF.gesicht, feste Spielart art), Kragen/Schlips oder Weste, langer Rock, Hut.
    kw gehen an I.figur (h, reach, arms, nod, turn, lean, walk …). Auffaellige Typen: dicker, langer, alter, witwe."""
    d = dict(TYPEN[typ]); rock = d.pop("rock", None); ha = d.pop("hut", None) if hutart is None else (d.pop("hut", None), hutart)[1]; weste = d.pop("weste", None); bauch = d.pop("bauch", 0.0); bt = d.pop("bart", None) if bart is None else (d.pop("bart", None), bart)[1]; sch = d.pop("schuerze", False)
    v = lambda k: 0.5 + 0.5 * math.sin(art * 12.9898 + k * 78.233); frau = rock is not None
    d.setdefault("h", (1.57 + 0.10 * v(1)) if frau else (1.67 + 0.13 * v(1))); d.setdefault("hair", tuple(np.array(((0.20, 0.15, 0.10), (0.34, 0.24, 0.13), (0.12, 0.10, 0.09), (0.46, 0.34, 0.18))[art % 4]) * (0.9 + 0.2 * v(2)))); d.setdefault("style", "kurz"); d["collar"] = False; d.update(kw)
    g = I.figur(**d); s = g.s; e = Geo(); coat = np.array(d["coat"], float)
    LF.gesicht(g, art, "schnauz" if bt in ("schnauz", "voll") else None, haar=d["hair"])
    if bt == "voll": b = Geo(); b.sphere((0, 0, 0), 1.0, d["hair"], 0.0, 10, 7); I.add(g, b, g.Hd @ I.tr(g.hr * 0.50, 0, -g.hr * 0.78) @ I.sc(g.hr * 0.56, g.hr * 0.70, g.hr * 0.62))
    if frau:
        r = Geo(); hz = g.hip_z; r.revolve([(0.150 * s, hz + 0.20 * s), (0.205 * s, hz + 0.10 * s), (0.235 * s, hz - 0.10 * s), (0.285 * s, 0.40 * s), (0.315 * s, 0.07), (0.305 * s, 0.045), (0.0, 0.045)], 22, rock); I.add(g, r, I.sc(0.86, 1.0, 1.0))
        e.revolve([(0.196 * s, 0.185 * s), (0.203 * s, 0.215 * s), (0.196 * s, 0.245 * s)], 20, tuple(np.array(rock) * 0.7))                                      # Guertelband
        if sch: e.box((0.118 * s, -0.15 * s, -0.50 * s), (0.140 * s, 0.15 * s, 0.20 * s), WEISS)
        e.revolve([(0.055 * s, 0.585 * s), (0.085 * s, 0.600 * s), (0.060 * s, 0.630 * s)], 14, tuple(np.minimum(1.0, coat * 1.05)))                              # Stehkragen der Bluse
    else:
        e.revolve([(0.052 * s, 0.585 * s), (0.082 * s, 0.596 * s), (0.086 * s, 0.628 * s), (0.056 * s, 0.640 * s)], 14, WEISS)                                    # Hemdkragen
        if weste is not None:
            e.box((0.100 * s, -0.125 * s, 0.03 * s), (0.150 * s, 0.125 * s, 0.50 * s), weste)
            for k in range(4): e.sphere((0.152 * s, 0.0, (0.10 + 0.11 * k) * s), 0.011 * s, (0.80, 0.76, 0.62), 0.0, 5, 4)
        elif typ != "bub":
            e.tris([[(0.139 * s, -0.050 * s, 0.575 * s), (0.139 * s, 0.050 * s, 0.575 * s), (0.150 * s, 0.0, 0.36 * s)]], WEISS); e.box((0.146 * s, -0.016 * s, 0.38 * s), (0.154 * s, 0.016 * s, 0.56 * s), ((0.30, 0.10, 0.10), (0.10, 0.12, 0.22), (0.14, 0.14, 0.14))[art % 3])    # Hemdbrust, Schlips
            for k in range(3): e.sphere((0.150 * s, 0.0, (0.10 + 0.10 * k) * s), 0.012 * s, tuple(coat * 0.6), 0.0, 5, 4)
    I.add(g, e, g.T @ I.sc(0.84 if frau else 1.0, 1, 1) if frau else g.T)
    if bauch:
        b = Geo(); b.sphere((0, 0, 0), 1.0, weste or tuple(coat), 0.0, 14, 9); I.add(g, b, g.T @ I.tr(0.055 * s, 0, 0.21 * s) @ I.sc(0.215 * s, 0.235 * s, 0.26 * s)); k = Geo(); I.limb(k, (0.262 * s, -0.10 * s, 0.26 * s), (0.266 * s, 0.07 * s, 0.22 * s), 0.006, 0.006, (0.85, 0.70, 0.25), 4); I.add(g, k, g.T)   # stattlicher Bauch mit Uhrkette
        b = Geo(); b.sphere((0, 0, 0), 1.0, d.get("skin", I.SKIN), 0.0, 10, 6); I.add(g, b, g.Hd @ I.tr(g.hr * 0.25, 0, -g.hr * 0.86) @ I.sc(g.hr * 0.70, g.hr * 0.80, g.hr * 0.40))                                   # Doppelkinn
    if ha: hut(g, ha, hutfarbe or tuple(coat * 0.75) if ha in ("melone", "filz", "schieber", "dame") else hutfarbe or ((0.86, 0.84, 0.78) if typ == "magd" else (0.12, 0.11, 0.12)))
    g.frau = frau; return g

def tafel(g, S, x, y, ang, r):
    """Anschlagtafel (Front lokal -y): zwei Pfosten, Bretterwand, Daechlein; darauf die Bekanntmachung und ein zweiter Zettel. -> Mitte des Plakats (Welt)."""
    z = float(S.h(x, y)); M = I.tr(x, y, z) @ I.rz(ang); t = Geo()
    for q in (-1.55, 1.55): I.limb(t, (q, 0.06, 0.0), (q, 0.06, 2.95), 0.075, 0.07, (0.26, 0.18, 0.12))
    for q in np.arange(-1.5, 1.5, 0.25): t.box((q, 0.0, 1.0), (q + 0.245, 0.05, 2.8), np.array((0.34, 0.23, 0.15)) * r.uniform(0.85, 1.1))
    t.quads([[(-1.75, -0.22, 2.86), (1.75, -0.22, 2.86), (1.75, 0.08, 3.04), (-1.75, 0.08, 3.04)], [(-1.75, 0.08, 3.04), (1.75, 0.08, 3.04), (1.75, 0.30, 2.86), (-1.75, 0.30, 2.86)]], (0.30, 0.17, 0.14)); I.add(g, t, M)
    W = lambda p: (M @ np.array((p[0], p[1], p[2], 1.0)))[:3]; D = lambda p: (M[:3, :3] @ np.asarray(p, float))
    im = ort.blatt(760, 1040, [("Bekanntmachung.", 0.092, True, 0.022), ("-", 0, 0, 0.03), ("Mobilmachung", 0.128, True, 0.014), ("befohlen.", 0.104, True, 0.04), ("-", 0, 0, 0.035), ("Erster Mobilmachungstag:", 0.064, True, 0.018), ("2. August 1914.", 0.094, True, 0.05)], spalten=1, seed=3)
    ort.druck(g, im, W((-0.56, -0.03, 2.68)), D((1.12, 0, 0)), D((0, 0, -1.53)), D((0, -1, 0)), papier=(0.80, 0.76, 0.64), emi=0.0)
    im = ort.blatt(420, 560, [("Amtliches", 0.11, True, 0.03), ("-", 0, 0, 0.03)], spalten=2, seed=5); ort.druck(g, im, W((0.72, -0.03, 2.45)), D((0.66, 0, 0)), D((0, 0, -0.88)), D((0, -1, 0)), papier=(0.66, 0.62, 0.50), emi=0.0)
    return tuple(float(v) for v in W((0.0, -0.05, 1.915)))

def _kapsel(px, py, c):
    """Abstand eines Punkts von der Kapsel c = (x0, y0, x1, y1, r) (negativ = innen)."""
    x0, y0, x1, y1, rr = c; dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy; u = 0.0 if L2 < 1e-9 else min(1.0, max(0.0, ((px - x0) * dx + (py - y0) * dy) / L2)); return math.hypot(px - x0 - u * dx, py - y0 - u * dy) - rr

class Stadtleben:
    NV = 5; NP = 16; HAUPT = (0.62, -1.0)                                                # Hauptanschlag: Ort auf dem Markt (s, q)
    def __init__(self, S):
        self.S = S; R = self.R = S.R; r = self.r = np.random.default_rng(81); g = Geo(); P = np.asarray(SW.MARKT, float); self.tmp = {}; self.wagen_phase = 12.0; self.hind = []; H = self.hind
        def richt(s):
            k = 0 if s < 0.5 else 1; e = P[k + 1] - P[k]; return math.atan2(e[1], e[0])
        def stab(x, y, ang, L, rr): H.append((x - math.cos(ang) * L / 2, y - math.sin(ang) * L / 2, x + math.cos(ang) * L / 2, y + math.sin(ang) * L / 2, rr))
        # ---- Marktbrunnen, Laternen, Linden, Baenke
        fx, fy, fz = S.markt(0.46, 0.0); g.revolve([(2.5, -0.3), (2.5, 0.75), (2.15, 0.75), (2.15, 0.30), (0.34, 0.30), (0.30, 2.5), (0.55, 2.6), (0.55, 2.75), (0.08, 3.2)], 12, (0.62, 0.60, 0.56), 0.0, (fx, fy, fz)); g.revolve([(2.14, 0.62), (0.0, 0.62)], 12, (0.22, 0.32, 0.38), 0.0, (fx, fy, fz)); self.brunnen = (fx, fy, fz)
        self.fest = [(fx, fy)]; H.append((fx, fy, fx, fy, 2.6))
        for s, q in ((0.06, 7.5), (0.20, -8.0), (0.34, 8.0), (0.52, -7.5), (0.66, 2.6), (0.80, -6.5), (0.93, 4.2)):
            x, y, z = S.markt(s, q); I.limb(g, (x, y, z), (x, y, z + 3.3), 0.06, 0.04, (0.10, 0.11, 0.11)); g.box((x - 0.17, y - 0.17, z + 3.3), (x + 0.17, y + 0.17, z + 3.75), (0.95, 0.86, 0.60), 0.4); g.revolve([(0.26, 0.0), (0.03, 0.22)], 4, (0.10, 0.11, 0.11), 0.0, (x, y, z + 3.75)); self.fest.append((x, y)); H.append((x, y, x, y, 0.2))
        self.linden = []
        for s, q in ((0.27, -5.5), (0.385, -15.5), (0.655, 4.6)):                                      # keine Linde rechts hinter dem Hauptanschlag: der Blick von dort zum Kirchturm bleibt frei
            x, y, z = S.markt(s, q); lb = SW.laubbaum(r, 1.35)
            if not S.wandfern(x, y, 3.5): continue                                                      # stand mit dem Stamm in einer Markise (Rueckmeldung Video 14): entfaellt; der Baum wird trotzdem gewuerfelt, damit alles Uebrige gleich bleibt
            I.put(g, lb, x, y, z, 0.0); self.linden.append((x, y)); self.fest.append((x, y)); H.append((x, y, x, y, 0.45))
        def bank(x, y, z, ang):
            b = Geo(); b.box((-0.9, -0.22, 0.40), (0.9, 0.22, 0.46), (0.40, 0.30, 0.18)); b.box((-0.9, 0.20, 0.46), (0.9, 0.26, 0.92), (0.40, 0.30, 0.18))
            for q in (-0.8, 0.8): b.box((q - 0.04, -0.2, 0.0), (q + 0.04, 0.24, 0.40), (0.16, 0.16, 0.17))
            I.add(g, b, I.tr(x, y, z) @ I.rz(ang)); stab(x, y, ang, 1.8, 0.5)
        for s, q in ((0.42, -14.2), (0.22, 7.6), (0.63, -15.6)): x, y, z = S.markt(s, q); bank(x, y, z, richt(s) + (0 if q > 0 else math.pi)); self.fest.append((x, y))
        # ---- drei Anschlagstellen: am unteren Markt, der HAUPTANSCHLAG mitten auf dem oberen Markt (Front den Platz hinab, zur Kamera), oben vor der Kirche
        self.tafeln = []; self.traube = []
        for k, (s, q) in enumerate(((0.16, 3.0), self.HAUPT, (0.86, 2.0))):
            x, y, z = S.markt(s, q); ang = richt(s) - math.pi / 2 if k == 1 else richt(s) + (0.0 if q > 0 else math.pi) + (-0.6 if q > 0 else 0.6); pl = tafel(g, S, x, y, ang, r); nx, ny = math.sin(ang), -math.cos(ang); self.tafeln.append((x, y, z, nx, ny, pl)); self.fest.append((x, y)); stab(x, y, ang, 3.3, 0.35)
            self.traube.append((x + nx * (3.4 if k == 1 else 2.9), y + ny * (3.4 if k == 1 else 2.9), 5.2 if k == 1 else 4.3))                          # Platz der Leute vor der Tafel (Kreis)
        # ---- Faesser, Waescheleinen in den Hoefen
        for s, q in ((0.10, -9.0), (0.56, 7.4), (0.70, -14.0)):
            x, y, z = S.markt(s, q)
            for k in range(3): g.revolve([(0.26, 0.0), (0.33, 0.35), (0.26, 0.72), (0.0, 0.72)], 9, (0.36, 0.26, 0.16), 0.0, (x + 0.7 * k, y + 0.2 * (k % 2), z))
            H.append((x, y, x + 1.4, y + 0.2, 0.5))
        n = 0
        while n < 14:
            x = r.uniform(SW.KERN[0] - 260, SW.KERN[0] + 260); y = r.uniform(SW.KERN[1] - 240, SW.KERN[1] + 220)
            if not S.frei(x, y, 3.0) or float(S.ras(S.r_haus, x, y)) < 0.08: continue
            z = float(S.h(x, y)); a = r.uniform(0, math.pi); L = r.uniform(4.0, 6.5); c, s_ = math.cos(a), math.sin(a); n += 1
            for e in (-1, 1): I.limb(g, (x + e * c * L / 2, y + e * s_ * L / 2, z), (x + e * c * L / 2, y + e * s_ * L / 2, z + 1.9), 0.05, 0.04, (0.32, 0.24, 0.16), 5)
            for k in range(int(L / 0.9)):
                u = -L / 2 + 0.5 + k * 0.9; w = r.uniform(0.5, 0.8); hh = r.uniform(0.6, 1.0); col = ((0.93, 0.92, 0.88), (0.90, 0.90, 0.92), (0.72, 0.78, 0.86), (0.90, 0.84, 0.74))[int(r.integers(4))]
                q4 = [(x + c * (u - w / 2), y + s_ * (u - w / 2), z + 1.85), (x + c * (u + w / 2), y + s_ * (u + w / 2), z + 1.85), (x + c * (u + w / 2), y + s_ * (u + w / 2), z + 1.85 - hh), (x + c * (u - w / 2), y + s_ * (u - w / 2), z + 1.85 - hh)]; g.quads([q4, q4[::-1]], col)
        gp = Geo() if drei.LOOK else g; self._pflaster(gp); self.m_pflaster = R.mesh(gp) if drei.LOOK else None   # Runde 9: Pflaster als eigenes Netz – blendet mit dem Kameraabstand aus (aus der Hoehe flimmerten die 24-cm-Steine und lagen als dunkler Kasten im Platz)
        self.m_klein = R.mesh(g)
        # ---- Fahrspur des Fuhrwerks: unten 3,6 m rechts der Achse, ab der Platzmitte weit rechts an Brunnen und Hauptanschlag vorbei, oben zurueck zur Mitte
        Ls = np.hypot(*(P[1:] - P[:-1]).T); self.Lm = float(Ls.sum()); wg = np.arange(-15.0, self.Lm + 15.01, 0.5); sp = []
        for w in wg:
            s = w / self.Lm; q = -3.6 + (-11.5 + 3.6) * LB._sm((s - 0.30) / 0.14) + (-4.6 + 11.5) * LB._sm((s - 0.80) / 0.14); x, y, _z = S.markt(float(np.clip(s, -0.08, 1.08)), q); sp.append((x, y))
        sp = np.array(sp); k = np.ones(13) / 13.0; sp[6:-6] = np.stack([np.convolve(sp[:, 0], k, "valid"), np.convolve(sp[:, 1], k, "valid")], 1); self.spur = sp; self.spur_s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(sp, axis=0).T))])
        spur_k = [(sp[i, 0], sp[i, 1], sp[i + 4, 0], sp[i + 4, 1], 1.7) for i in range(0, len(sp) - 4, 4)]
        ring = [(fx, fy, fx, fy, 5.9)]                                                       # Kinderrunde um den Brunnen (Radien 3,9–5,3 m)
        melde = [(*S.markt(0.07, 3.0)[:2], *S.markt(0.21, 4.0)[:2], 7.0)]                    # Meldestelle der Nachbarszene (abschied.py): dort keine Spaziergaenger
        self.zonen = [(c[0], c[1], c[0], c[1], c[2]) for c in self.traube] + spur_k + ring + melde
        # ---- Mengenfiguren: stehend, 16 Gangphasen, kleine Tritte
        self.m_st = [R.mesh(buerger(v)) for v in range(self.NV)]; self.m_ge = [[R.mesh(buerger(v, 2 * math.pi * k / self.NP)) for k in range(self.NP)] for v in range(self.NV)]
        # ---- Zulauf zu den Anschlaegen unten und oben: je 26 Leute, die von ihrem Platz aufbrechen und sich davor sammeln (Weg frei von Hindernissen)
        self.zu = []; r2 = np.random.default_rng(101)
        for k, (x, y, z, nx, ny, pl) in enumerate(self.tafeln):
            if k == 1: continue
            s_t = (0.16, 0.52, 0.86)[k]; eig = self.traube[k]
            for j in range(26):
                a = r2.uniform(-1.25, 1.25); d = 2.5 + 0.6 * (j // 5) + r2.uniform(0, 0.5); c, s_ = math.cos(a), math.sin(a); tx = x + (nx * c - ny * s_) * d; ty = y + (ny * c + nx * s_) * d
                for _ in range(200):
                    ox, oy, _z = S.markt(float(np.clip(s_t + r2.uniform(-0.22, 0.22), 0.0, 1.0)), r2.uniform(-12.0, 6.0))
                    if math.hypot(ox - tx, oy - ty) > 9.0 and self.frei_strecke((ox, oy), (tx, ty), 0.55, ohne=(eig,)) and self.frei_kreis(ox, oy, 0.8, zonen=True, ohne=(eig,)): break
                else: ox, oy = tx, ty
                self.zu.append((ox, oy, tx, ty, r2.uniform(0.0, 5.0) + 0.6 * (j // 5), int(r2.choice([0, 0, 1, 1, 2, 3, 4])), r2.uniform(0, 6.283), math.atan2(y - ty, x - tx) + r2.uniform(-0.2, 0.2), r2.uniform(1.35, 1.75), r2.uniform(0.94, 1.06)))
        # ---- Spaziergaenger (Herde-Baukasten): jeder hat einen eigenen freien Kreis (Streuung + Rand), darin gehen und stehen sie – kein Weg fuehrt durch Tafel, Brunnen, Bank, Baum, Haus, Fahrspur
        ST = 2.4; anker = []; n = 0
        while len(anker) < 30 and n < 6000:
            n += 1; x, y, _z = S.markt(r2.uniform(0.0, 1.0), r2.uniform(-17.0, 9.0))
            if self.frei_kreis(x, y, ST + 0.6, zonen=True) and all(math.hypot(x - a_, y - b_) > 2 * ST + 0.5 for a_, b_ in anker): anker.append((x, y))
        self.anker = anker; self.h_leute = LB.Herde(R, lambda v, kopf, gang, amp: buerger(v, gang, amp), len(anker), r, farben=4, tempo=1.05, schritt=1.4, T=(8.0, 19.0), streu=ST, gr=(0.94, 1.05), kopf_geh=0.0, schau=0.0, meide=None, phasen=16, mensch=True); self.h_leute.NK = 1
        gasse = []; n = 0                                                                    # in den Gassen: kleine Kreise auf der Strassenmitte
        for w in S.wege:
            for i in range(2, len(w) - 2, 3):
                x, y = float(w[i, 0]), float(w[i, 1])
                if len(gasse) < 24 and 60.0 < math.hypot(x - SW.KERN[0], y - SW.KERN[1]) < 260 and float(S.ras(S.r_markt, x, y)) < 0.05 and self._hausfrei(x, y, 2.0) and all(math.hypot(x - a_, y - b_) > 9.0 for a_, b_ in gasse) and r2.random() < 0.5: gasse.append((x, y))
        self.gasse = gasse; self.h_gasse = LB.Herde(R, lambda v, kopf, gang, amp: buerger(v, gang, amp), max(1, len(gasse)), r2, farben=4, tempo=1.0, schritt=1.4, T=(7.0, 15.0), streu=1.5, gr=(0.94, 1.05), kopf_geh=0.0, schau=0.0, meide=None, phasen=16, mensch=True); self.h_gasse.NK = 1
        self.m_kind = [R.mesh(buerger(4, 2 * math.pi * k / 8)) for k in range(8)]; self.m_hund = [R.mesh(LB.hund(gang=2 * math.pi * k / 8)) for k in range(8)]
        hof = []
        while len(hof) < 9:
            x = r.uniform(SW.KERN[0] - 240, SW.KERN[0] + 240); y = r.uniform(SW.KERN[1] - 220, SW.KERN[1] + 200)
            if S.frei(x, y, 3.5) and float(S.ras(S.r_haus, x, y)) > 0.10: hof.append((x, y))
        self.hof = hof; self.h_huhn = LB.Herde(R, lambda v, kopf, gang, amp: LB.huhn(pickt=kopf, gang=gang, farbe=((0.62, 0.36, 0.18), (0.86, 0.84, 0.78))[v]), 36, r, farben=2, tempo=0.5, schritt=0.22, T=(5.0, 11.0), streu=2.4, gr=(0.9, 1.1), kopf_geh=0.2, schau=0.2)
        tb = []; n = 0                                                                       # Tauben auf dem Pflaster (drei Truepps)
        while len(tb) < 3 and n < 3000:
            n += 1; x, y, _z = S.markt(r2.uniform(0.42, 0.78), r2.uniform(-15.0, 5.0))
            if self.frei_kreis(x, y, 2.6, zonen=True) and all(math.hypot(x - a_, y - b_) > 4.6 for a_, b_ in anker + tb): tb.append((x, y))
        self.tauben = tb; self.h_taube = LB.Herde(R, lambda v, kopf, gang, amp: LB.huhn(pickt=kopf, gang=gang, farbe=((0.46, 0.48, 0.54), (0.62, 0.62, 0.66))[v]), 5 * max(1, len(tb)), r2, farben=2, tempo=0.4, schritt=0.16, T=(4.0, 9.0), streu=1.5, gr=(0.50, 0.60), kopf_geh=0.2, schau=0.3)
        # ---- Fuhrwerk: Planwagen mit Zweigespann faehrt im Schritt ueber den Markt
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, r, last="plane"); self.m_wagen = R.mesh(wg); self.m_paar = []
        for k in range(12):
            ph = 2 * math.pi * k / 12; pg = Geo()
            for sy_, cc, d in ((-0.45, (0.36, 0.26, 0.17), 0.0), (0.45, (0.22, 0.16, 0.12), 1.1)): I.put(pg, LB.pferd(cc, geschirr=True, gang=ph + d), 0.0, sy_, 0.03 * abs(math.sin(ph + d)))
            self.m_paar.append(R.mesh(pg))
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 8, 6); self.m_rauch = R.mesh(d_); kk = np.array(S.kamine); self.rauch = kk[r.choice(len(kk), min(60, len(kk)), replace=False)]
        self._volk()

    # ------------------------------------------------------------------------------------------------ Hindernisse
    def _hausfrei(self, x, y, rr):
        S = self.S; return all(float(S.ras(S.r_haus, x + rr * math.cos(a), y + rr * math.sin(a))) < 0.42 for a in np.arange(0, 6.2, 0.785)) and float(S.ras(S.r_haus, x, y)) < 0.42
    def abstand(self, x, y, zonen=False, ohne=()):
        """Kleinster Abstand des Punkts zu den festen Dingen (und, mit zonen, zu Trauben, Fahrspur, Kinderrunde)."""
        return min([_kapsel(x, y, c) for c in self.hind] + ([_kapsel(x, y, c) for c in self.zonen if not any(abs(c[0] - o[0]) < 1e-6 and abs(c[1] - o[1]) < 1e-6 for o in ohne)] if zonen else []) + [99.0])
    def frei_kreis(self, x, y, rr, zonen=False, ohne=()): return self.abstand(x, y, zonen, ohne) > rr and self._hausfrei(x, y, rr)
    def frei_strecke(self, a, b, rr, ohne=()):
        n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.3)); S = self.S; tr = [(c[0], c[1], c[0], c[1], c[2]) for c in self.traube if not any(c is o for o in ohne)]
        for u in np.linspace(0, 1, n):
            x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            if self.abstand(x, y) < rr or float(S.ras(S.r_haus, x, y)) > 0.45 or any(_kapsel(x, y, c) < 0.0 for c in tr): return False
        return True
    def pruefe(self, t0=5.0, t1=25.0, dt=0.25):
        """MESSEN: kleinster Abstand (m, Figurmitte zu Hindernisrand) aller Bewegten zu den festen Dingen ueber die Zeit t0..t1 (Weltzeit wie bild(t)); zulauf = t - 1."""
        S = self.S; erg = {}
        def merk(name, x, y, rr=0.0):
            d = self.abstand(x, y) - rr; h_ = float(S.ras(S.r_haus, x, y))
            if name not in erg or d < erg[name][0]: erg[name] = (d, x, y, erg.get(name, (0, 0, 0, 0.0))[3])
            if h_ > erg[name][3]: erg[name] = (*erg[name][:3], h_)
        for t in np.arange(t0, t1, dt):
            for (m, M, name, rr) in self.bewegte(t, t - 1.0, namen=True): merk(name, M[0, 3], M[1, 3], rr)
        for k, v in sorted(erg.items()): print("%-10s kleinster Abstand %6.2f m bei (%.1f, %.1f); Hausraster hoechstens %.2f" % (k, v[0], v[1], v[2], v[3]))
        return erg

    # ------------------------------------------------------------------------------------------------ Pflaster am Hauptanschlag
    def _pflaster(self, g):
        """Kopfsteinpflaster um den Hauptanschlag (0,24-m-Steine, 4 cm ueber dem Stadtboden, Farbe laeuft am Rand in den Stadtboden aus)."""
        S = self.S; Rn = SW._rausch; P = np.asarray(SW.MARKT, float); e = (P[2] - P[1]) / np.hypot(*(P[2] - P[1])); n_ = np.array((-e[1], e[0])); o = np.array(S.markt(self.HAUPT[0], self.HAUPT[1])[:2]); D = 0.24
        ua = np.arange(-22.0, 13.0, D); qa = np.arange(-13.0, 8.0, D); U, Q = np.meshgrid(ua, qa); U = U + (np.arange(len(qa)) % 2)[:, None] * D * 0.5
        X = o[0] + e[0] * U + n_[0] * Q; Y = o[1] + e[1] * U + n_[1] * Q; mk = np.minimum.reduce([S.ras(S.r_markt, X + a, Y + b) for a, b in ((0, 0), (2.5, 0), (-2.5, 0), (0, 2.5), (0, -2.5))]); hs = S.ras(S.r_haus, X, Y)
        rand = np.minimum.reduce([U + 22.0, 12.7 - U, Q + 13.0, 7.7 - Q]); f = np.clip(rand / 4.0, 0, 1) * np.clip((mk - 0.80) / 0.15, 0, 1); ok = (f > 0.02) & (hs < 0.3)
        n3 = Rn(X - 700, Y + 40, 3.0, 33); hsh = np.modf(np.abs(np.sin(np.round(U / D * 2) * 12.9898 + np.round(Q / D) * 78.233) * 43758.5453))[0]; h2 = np.modf(hsh * 57.31)[0]
        C = np.array((0.60, 0.57, 0.52))[None, None] * (0.90 + 0.20 * n3)[..., None] * (1.0 + (f * (0.20 * (hsh - 0.5) - 0.02))[..., None]) * (1.0 + (f * 0.05 * (h2 - 0.5))[..., None] * np.array((1.0, 0.0, -1.2)))
        Z = S.h(X, Y) + 0.04; a = D * 0.5 * 0.94; Qd = []
        for dx, dy in ((-a, -a), (a, -a), (a, a), (-a, a)): Qd.append(np.stack([X + e[0] * dx + n_[0] * dy, Y + e[1] * dx + n_[1] * dy, Z], -1)[ok])
        Qd = np.stack(Qd, 1); g.quads(Qd, C[ok]); self.pflaster_n = int(ok.sum())

    # ------------------------------------------------------------------------------------------------ die Leute vor dem Hauptanschlag
    def _volk(self):
        """Ausgearbeitete Buerger im Halbrund vor dem Hauptanschlag (Ruecken zum Platz, die Mitte bleibt als Gasse frei), Wenzl mit der Zeitung rechts vorn am Rand.
        Tafel-Koordinaten: d = Meter vor der Tafel, w = Winkel (rad, + = von der Kamera aus rechts)."""
        S, R = self.S, self.R; x0, y0, z0, nx, ny, pl = self.tafeln[1]; self.plakat = pl; f = np.array((nx, ny)); rg = np.array((-ny, nx)); r = np.random.default_rng(1914)    # rg = rechts aus Sicht der Kamera (die den Platz hinauf blickt)
        self.t_f = f; self.t_r = rg
        def ort_(d, w, k=1.15): p = np.array((x0, y0)) + f * d * math.cos(w) + rg * d * math.sin(w) * k; return float(p[0]), float(p[1])
        self.ort_t = ort_
        zur = lambda x, y, dz=0.0: math.atan2(y0 + rg[1] * dz - y, x0 + rg[0] * dz - x)
        # Besetzung: (Abstand, Winkel, Typ, Spielart, Zusaetze); "akt" = wird je Bild neu gebaut (kleine Handlung)
        B_ = [(2.15, -0.34, "dicker", 3, dict(nod=-0.16, arms=((0.25, 1.9), (0.25, 1.9)))), (2.2, -0.68, "frau", 5, dict(nod=-0.12)), (2.05, 0.36, "herr", 7, dict(akt="zeiger")), (2.25, 0.72, "magd", 9, dict(akt="mund")),
              (3.1, -0.92, "arbeiter", 11, dict(nod=-0.10, arms=((0.0, 0.0), (0.9, 2.2)))), (3.2, -0.60, "langer", 13, dict(nod=-0.05)), (3.05, -0.31, "witwe", 15, dict(nod=-0.10)), (3.15, 0.32, "alter", 17, dict(akt="kopf")), (3.1, 0.62, "herr2", 19, dict(nod=-0.12, turn=0.5)), (3.25, 0.93, "frau2", 21, dict(nod=-0.08, turn=-0.3)),
              (4.2, -0.84, "herr3", 23, dict(nod=-0.1)), (4.3, -0.60, "knecht", 25, dict(nod=-0.14, arms=((0.25, 1.9), (0.25, 1.9)))), (4.15, -0.37, "frau", 27, dict(nod=-0.1, turn=0.35)), (4.25, 0.60, "arbeiter", 31, dict(nod=-0.1, turn=-0.4)), (4.2, 0.86, "herr", 33, dict(nod=-0.12, hutart="stroh")),
              (5.4, -0.72, "magd", 35, dict(nod=-0.1)), (5.5, -0.47, "herr2", 37, dict(nod=-0.1, bart="schnauz")), (5.35, -0.25, "bub", 39, dict(akt="zehen")), (5.45, 0.27, "herr3", 41, dict(nod=-0.08, turn=0.45, arms=((0.0, 0.0), (0.3, 1.7)))), (5.5, 0.50, "frau2", 43, dict(nod=-0.06, turn=-0.5)), (5.4, 0.74, "knecht", 45, dict(nod=-0.12))]
        wx, wy = ort_(3.35, 0.72, 1.0); wz = float(S.h(wx, wy)); g = Geo(); self.akt = []; self.volk_orte = []
        for (d, w, typ, art, kw) in B_:
            x, y = ort_(d + r.uniform(-0.12, 0.12), w + r.uniform(-0.03, 0.03))
            if math.hypot(x - wx, y - wy) < 0.85: continue
            an = zur(x, y, 0.4 * math.sin(art)) + r.uniform(-0.08, 0.08); z = float(S.h(x, y)) + 0.04; self.volk_orte.append((x, y)); kw = dict(kw); akt = kw.pop("akt", None)
            if akt: self.akt.append((akt, typ, art, x, y, z, an, kw)); continue
            I.put(g, nah(typ, art, **kw), x, y, z, an)
        # eine Mutter mit Maedel an der Hand am linken Rand, ein Mann mit Hund, der Schutzmann (Pickelhaube, dunkelblau) neben der Tafel
        for (d, w, typ, art, kw, dz) in ((6.3, -0.98, "frau", 51, dict(reach=(None, (0.10, -0.42, 0.86)), nod=-0.05), 0.0), (6.35, -1.085, "maedel", 53, dict(reach=((0.06, 0.30, 0.80), None), nod=-0.25), 0.0), (6.4, 0.98, "herr3", 55, dict(nod=-0.05, hutart="melone", bart="schnauz"), 0.0)):
            x, y = ort_(d, w); self.volk_orte.append((x, y)); I.put(g, nah(typ, art, **kw), x, y, float(S.h(x, y)) + 0.04, zur(x, y))
        hx, hy = ort_(6.25, 1.07); I.put(g, LB.hund(), hx, hy, float(S.h(hx, hy)) + 0.04, zur(hx, hy) + 0.4, 0.85); self.volk_orte.append((hx, hy))
        sx, sy = ort_(1.3, 1.45, 1.0); sm = nah("langer", 61, hutart="", bart="schnauz", h=1.80, coat=(0.10, 0.13, 0.24), legs=(0.09, 0.11, 0.20), arms=((-0.25, 0.5), (-0.25, 0.5)), turn=-0.5); hr = sm.hr; ph = Geo()
        ph.revolve([(hr * 1.03, hr * 0.36), (hr * 1.04, hr * 0.80), (hr * 0.82, hr * 1.16), (0.004, hr * 1.30)], 18, (0.07, 0.07, 0.08)); I.limb(ph, (0, 0, hr * 1.28), (0, 0, hr * 1.66), hr * 0.10, hr * 0.02, (0.80, 0.66, 0.26), 6); ph.box((hr * 0.80, -hr * 0.5, hr * 0.36), (hr * 1.36, hr * 0.5, hr * 0.42), (0.07, 0.07, 0.08)); ph.sphere((hr * 1.03, 0, hr * 0.74), hr * 0.15, (0.80, 0.66, 0.26), 0.2, 6, 4); I.add(sm, ph, sm.Hd)
        kn = Geo()
        for k in range(6): kn.sphere((0.150 * sm.s, 0.0, (0.08 + 0.085 * k) * sm.s), 0.013 * sm.s, (0.80, 0.66, 0.26), 0.2, 5, 4)
        I.add(sm, kn, sm.T); I.put(g, sm, sx, sy, float(S.h(sx, sy)) + 0.04, math.atan2(f[1], f[0]) + 0.35); self.volk_orte.append((sx, sy))
        # ---- Josef Wenzl, 18: Jacke, Schiebermuetze, strohblond; die Zeitung in beiden Haenden, den Kopf gesenkt
        zu = zur(wx, wy) - 0.25; fw = nah("arbeiter", 2, hutart="schieber", hutfarbe=(0.27, 0.25, 0.21), h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=(0.70, 0.54, 0.28), reach=((0.40, 0.25, 1.18), (0.40, -0.25, 1.18)), nod=0.46)
        hl, hr_ = np.asarray(fw.hands[0], float), np.asarray(fw.hands[1], float); mm = (hl + hr_) / 2; O = mm + (0.215, 0.29, 0.058); U = np.array((0.0, -0.58, 0.0)); Vv = np.array((-0.398, 0.0, -0.107)); N = np.cross(Vv, U); N /= np.linalg.norm(N); N = N if N[2] > 0 else -N
        zl_ = [("Schwandorfer Tagblatt", 0.070, True, 0.012), ("-", 0, 0, 0.02), ("Wie es zum Kriege kam.", 0.060, True, 0.03)]; im = ort.blatt(900, 640, zl_, spalten=0, rahmen=False)
        import gemein; from PIL import ImageFilter; NW, NH = (640, 360) if drei.LOOK else (384, 216); kim = gemein.Karte1914().bild(11.5, 50.2, 54.0, {})[0].convert("L"); kim = kim.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2.2)) if drei.LOOK else kim   # Runde 9: das Kartenrelief des neuen Looks zerfiel
        kim = kim.resize((NW, NH), Image.LANCZOS); A_ = np.asarray(kim, float); lo, hi = np.percentile(A_, 2), np.percentile(A_, 98); A_ = np.clip((A_ - lo) / max(1.0, hi - lo), 0, 1)
        u0, u1, v0 = 0.20, 0.80, 0.40; v1 = v0 + (u1 - u0) * 0.58 * 9 / 16 / float(np.linalg.norm(Vv)); Ob = O + U * u0 + Vv * v0; Ub = U * (u1 - u0); Vb = Vv * (v1 - v0)
        if ort.DRUCK_TEXTUR:                                                    # Runde 12 (Nutzer 0:44/0:50: Zeitung und Karte flimmern): Blatt, Fliesstext und Kartenbild als EINE Textur
            pa = np.array((0.78, 0.75, 0.66), np.float32); t1 = 1.0 - np.asarray(im, np.float32) / 255.0; t2 = 1.0 - np.asarray(ort.blatt(900, 640, zl_, spalten=4, seed=9, rahmen=False), np.float32) / 255.0
            ti2 = np.array((0.52, 0.49, 0.43) if drei.LOOK else (0.40, 0.37, 0.32), np.float32); B = pa * (1 - t2[..., None]) + ti2 * t2[..., None]; B = B * (1 - t1[..., None]) + np.array((0.09, 0.08, 0.08), np.float32) * t1[..., None]
            H_, W_ = B.shape[:2]; xa, xb = int(round((u0 - 0.03) * W_)), int(round((u1 + 0.03) * W_)); ya, yb = int(round((v0 - (v1 - v0) * 0.05) * H_)), int(round((v1 + (v1 - v0) * 0.05) * H_)); B[ya:yb, xa:xb] = (0.15, 0.13, 0.11)
            xa, xb = int(round(u0 * W_)), int(round(u1 * W_)); ya, yb = int(round(v0 * H_)), int(round(v1 * H_)); km = np.asarray(Image.fromarray((A_ * 255).astype(np.uint8)).resize((xb - xa, yb - ya), Image.LANCZOS), np.float32)[..., None] / 255.0
            B[ya:yb, xa:xb] = np.array((0.24, 0.21, 0.18)) + (np.array((0.80, 0.77, 0.68)) - np.array((0.24, 0.21, 0.18))) * km
            fw.decal(O + N * 0.003, U, Vv, drei.druckbild(B), 0.0, N, True, tuple(pa))
        else:
            zl_ = [("Schwandorfer Tagblatt", 0.070, True, 0.012), ("-", 0, 0, 0.02), ("Wie es zum Kriege kam.", 0.060, True, 0.03)]; im = ort.blatt(900, 640, zl_, spalten=0, rahmen=False); ort.druck(fw, im, O, U, Vv, N, papier=(0.78, 0.75, 0.66), emi=0.0, hub=0.003)
            im2 = Image.fromarray(np.where(np.asarray(im) < 128, 255, np.asarray(ort.blatt(900, 640, zl_, spalten=4, seed=9, rahmen=False))).astype(np.uint8)); ort.druck(fw, im2, O + N * 0.0002, U, Vv, N, papier=(0.78, 0.75, 0.66), tinte=(0.52, 0.49, 0.43) if drei.LOOK else (0.40, 0.37, 0.32), emi=0.0, hub=0.003)   # Fliesstext-Balken grau statt schwarz: flimmern bei der Zufahrt weniger
            # Bild in der Zeitung: kleine Europakarte, derselbe Ausschnitt wie die Buendniskarte der Szene (11,5 O / 50,2 N, 54 Grad breit) – die Kamera faehrt hinein, die Karte wird zur grossen Karte
            import gemein; from PIL import ImageFilter; NW, NH = (640, 360) if drei.LOOK else (384, 216); kim = gemein.Karte1914().bild(11.5, 50.2, 54.0, {})[0].convert("L"); kim = kim.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2.2)) if drei.LOOK else kim   # Runde 9: das Kartenrelief des neuen Looks zerfiel im Zeitungsbild in flimmernde Streifen – geglaettet, feineres Raster
            kim = kim.resize((NW, NH), Image.LANCZOS); A_ = np.asarray(kim, float); lo, hi = np.percentile(A_, 2), np.percentile(A_, 98); A_ = np.clip((A_ - lo) / max(1.0, hi - lo), 0, 1)
            u0, u1, v0 = 0.20, 0.80, 0.40; v1 = v0 + (u1 - u0) * 0.58 * 9 / 16 / float(np.linalg.norm(Vv)); Ob = O + U * u0 + Vv * v0; Ub = U * (u1 - u0); Vb = Vv * (v1 - v0)
            fw.quads([[Ob - Ub * 0.03 - Vb * 0.05 + N * 0.0034, Ob - Ub * 0.03 + Vb * 1.05 + N * 0.0034, Ob + Ub * 1.03 + Vb * 1.05 + N * 0.0034, Ob + Ub * 1.03 - Vb * 0.05 + N * 0.0034]], (0.15, 0.13, 0.11)); NS = 7; Q = [[] for _ in range(NS)]; St = np.minimum((A_ * NS).astype(int), NS - 1)
            for j in range(NH):
                d_ = np.concatenate([[True], St[j, 1:] != St[j, :-1], [True]]); ix = np.where(d_)[0]
                for a0, a1 in zip(ix[:-1], ix[1:]): p = Ob + N * 0.0042 + Ub * (a0 / NW) + Vb * (j / NH); Q[St[j, a0]].append([p, p + Vb / NH, p + Ub * ((a1 - a0) / NW) + Vb / NH, p + Ub * ((a1 - a0) / NW)])
            for k_, qq in enumerate(Q):
                if qq: fw.quads(qq, tuple(np.array((0.24, 0.21, 0.18)) + (np.array((0.80, 0.77, 0.68)) - np.array((0.24, 0.21, 0.18))) * (k_ / (NS - 1.0))))
        Mw = I.place(wx, wy, wz + 0.04, zu); W3 = lambda p: tuple(float(v) for v in (Mw @ np.append(np.asarray(p, float), 1.0))[:3]); D3 = lambda p: Mw[:3, :3] @ np.asarray(p, float)
        self.wenzl_kopf = W3((np.asarray(fw.Hd, float) @ np.array((0.0, 0.0, fw.hr * 0.7, 1.0)))[:3]); self.wenzl_hr = float(fw.hr); self.wenzl = (wx, wy, wz); self.wenzl_blick = zu; self.wenzl_az = 90.0 - math.degrees(zu); self.zeitung = W3(O + U / 2 + Vv / 2); self.zbild = (W3(Ob + Ub / 2 + Vb / 2), D3(N), float(np.linalg.norm(Vb)))
        I.add(g, fw, Mw); self.volk_orte.append((wx, wy)); self.m_volk = R.mesh(g)
        # ---- Ankommende (ausgearbeitet, Gangphasen): gehen von aussen an den Rand der Traube; Wege frei gemessen
        self.gaenger = []
        for (typ, art, a, b, t0, kw) in (("herr", 71, ort_(20.0, -0.50), ort_(6.5, -0.42), -1.0, {}), ("frau2", 73, ort_(18.0, 0.80), ort_(6.6, 0.62), 2.0, {}), ("arbeiter", 75, ort_(24.0, 0.42), ort_(6.6, 0.36), 0.5, {}), ("magd", 77, ort_(17.0, -0.30), ort_(6.9, -0.68), 5.5, {})):
            h_ = float(nah(typ, art).s * 1.75); zy = I.zyklus(None, "walk", h_); frei = self.frei_strecke(a, b, 0.5, ohne=(self.traube[1],))
            self.gaenger.append((typ, art, a, b, t0, zy, [R.mesh(nah(typ, art, walk=k / 16.0)) for k in range(16)], R.mesh(nah(typ, art, nod=-0.1)), frei))

    def _frisch(self, name, geo):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; return m
    def akteure(self, t):
        """Kleine Handlungen in der Traube, je Bild neu gebaut (Gesicht mit fester Spielart): einer zeigt auf das Plakat und spricht zum Nachbarn, die Magd fuehrt die Hand zum Mund,
        der Alte schuettelt langsam den Kopf, der Bub stellt sich auf die Zehen."""
        g = Geo(); sm = lambda a, b, x: LB._sm((x - a) / (b - a))
        for (akt, typ, art, x, y, z, an, kw) in self.akt:
            kw = dict(kw); dz = 0.0
            if akt == "zeiger": u = (t + 3.0) % 11.0; k = sm(0.6, 1.6, u) * (1 - sm(4.2, 5.4, u)); kw.update(reach=(None, (0.10 + 0.46 * k, -0.24 + 0.10 * k, 0.86 + 0.62 * k)), turn=-0.75 * sm(2.0, 2.9, u) * (1 - sm(5.0, 6.2, u)), nod=-0.14 + 0.10 * sm(2.0, 2.9, u) * (1 - sm(5.0, 6.2, u)))
            elif akt == "mund": u = (t + 6.5) % 13.0; k = sm(1.0, 2.2, u) * (1 - sm(7.5, 9.0, u)); kw.update(reach=((0.10 + 0.07 * k, 0.24 - 0.17 * k, 0.86 + 0.62 * k), None), nod=-0.12 + 0.05 * k, pole=((0.5, 0.6, -1.0), None))
            elif akt == "kopf": u = t % 9.0; k = sm(0.5, 1.2, u) * (1 - sm(5.0, 6.0, u)); kw.update(turn=0.26 * k * math.sin(u * 2.4), nod=-0.08 + 0.10 * k, reach=(None, (0.30, -0.26, 0.86)))
            elif akt == "zehen": u = (t + 1.0) % 6.0; k = sm(0.4, 1.0, u) * (1 - sm(3.6, 4.4, u)); dz = 0.065 * k; kw.update(nod=-0.22 - 0.08 * k, lean=-0.04 * k)
            f = nah(typ, art, **kw)
            if akt == "kopf": h = np.asarray(f.hands[1], float); I.limb(f, h + (0.0, 0.0, 0.05), (h[0] + 0.10, h[1] - 0.02, 0.0), 0.016, 0.014, (0.30, 0.20, 0.12), 6)          # Stock aus der tatsaechlichen Hand bis zum Boden
            I.put(g, f, x, y, z + dz, an)
        return self._frisch("akt", g)

    def fuhrwerk(self, t):
        """-> (x, y, z, Winkel, Wegstrecke): im Schritt (1,25 m/s) den Markt hinauf auf der Fahrspur self.spur."""
        L = self.spur_s[-1]; weg = (self.wagen_phase + 1.25 * t) % L; sp = self.spur; x = float(np.interp(weg, self.spur_s, sp[:, 0])); y = float(np.interp(weg, self.spur_s, sp[:, 1])); a = min(weg + 2.0, L); b = max(weg - 2.0, 0.0)
        an = math.atan2(float(np.interp(a, self.spur_s, sp[:, 1]) - np.interp(b, self.spur_s, sp[:, 1])), float(np.interp(a, self.spur_s, sp[:, 0]) - np.interp(b, self.spur_s, sp[:, 0]))); return (x, y, float(self.S.h(x, y)), an, weg)

    def bewegte(self, t, zulauf=0.0, wenzl=True, namen=False):
        """Alle bewegten Figuren dieses Bilds als Liste (Netz, Matrix[, Name, Radius]) – fuer das Zeichnen, fuer die Schattenkarte (schatten()) und fuer pruefe()."""
        S = self.S; L = []; zf = lambda x, y: float(S.h(x, y))
        def dazu(m, M, name, rr=0.3): L.append((m, M, name, rr) if namen else (m, M))
        for (ox, oy, tx, ty, td, v, w0, w1, tempo, gr) in self.zu:
            d = math.hypot(tx - ox, ty - oy); T = max(d / tempo, 0.01); u = zulauf - td; wg = math.atan2(ty - oy, tx - ox) if d > 0.01 else w1
            if u <= 0: x, y, w, m = ox, oy, w0, self.m_st[v]
            elif u < 0.6: x, y, w, m = ox, oy, w0 + ((wg - w0 + math.pi) % (2 * math.pi) - math.pi) * LB._sm(u / 0.6), self.m_st[v]
            elif u < 0.6 + T: p = LB._trap(u - 0.6, T, 0.35); q = max(1, round(d / 1.5)) * p; x, y, w, m = ox + (tx - ox) * p, oy + (ty - oy) * p, wg, self.m_ge[v][int(q * self.NP) % self.NP]
            else: x, y, w, m = tx, ty, wg + ((w1 - wg + math.pi) % (2 * math.pi) - math.pi) * LB._sm((u - 0.6 - T) / 0.6), self.m_st[v]
            dazu(m, I.place(x, y, zf(x, y), w) @ I.sc(gr, gr, gr), "zulauf")
        for hd, an, nm in ((self.h_leute, self.anker, "spazier"), (self.h_gasse, self.gasse, "gasse"), (self.h_huhn, self.hof, None), (self.h_taube, self.tauben, None)):
            if not an: continue
            for i in range(hd.n):
                o = an[i % len(an)] if hd is self.h_huhn or hd is self.h_gasse or hd is self.h_leute else an[i // 5]
                x, y, w, m = hd.stand(i, t, lambda i_, tt, o=o: o); gr = hd.gr[i]
                if nm or not namen: dazu(m, I.place(x, y, zf(x, y) + (0.04 if hd is self.h_taube else 0.0), w) @ I.sc(gr, gr, gr), nm)
        fx, fy, fz = self.brunnen
        for j in range(3):                                                                  # drei Buben rennen um den Brunnen, der Hund hinterher
            rr = 3.9 + 0.7 * j; a = -(2.6 * t / rr) - j * 0.55; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); dazu(self.m_kind[int(2.6 * t / 1.25 * 8 + j * 3) % 8], I.place(x, y, zf(x, y), a - math.pi / 2) @ I.sc(0.64, 0.64, 0.64), "kinder")
        rr = 4.6; a = -(2.6 * t / rr) - 2.2; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); dazu(self.m_hund[int(2.6 * t / 0.9 * 8) % 8], I.place(x, y, zf(x, y), a - math.pi / 2), "kinder")
        x, y, z, an, weg = self.fuhrwerk(t); dazu(self.m_wagen, I.place(x, y, z, an), "wagen", 1.1); dazu(self.m_paar[int(weg / 1.7 * 12) % 12], I.place(x + math.cos(an) * 4.3, y + math.sin(an) * 4.3, z, an), "pferde", 0.9)
        if wenzl:
            for (typ, art, a, b, t0, zy, ms, steht, frei) in self.gaenger:
                d = math.hypot(b[0] - a[0], b[1] - a[1]); T = d / 1.25; u = t - 13.0 - t0; p = LB._trap(u, T, 0.4); w = math.atan2(b[1] - a[1], b[0] - a[0]); x, y = a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p; n_ = max(1, round(d / zy)); q = n_ * p
                dazu(ms[int(q * 16) % 16] if 0.004 < p < 0.996 else steht, I.place(x, y, zf(x, y) + 0.04 * LB._sm((p - 0.3) * 4), w), "gaenger")
        return L
    def schatten(self, L, center, radius, soft=None):
        """Sonnen-Schattenkarte je Bild: Stadt, Kleinteile, Traube – und ALLE bewegten Figuren dieses Bilds (auch die Mengenfiguren werfen so ihren Schatten)."""
        R, S = self.R, self.S; st = [S.m_stadt, S.m_fein, self.m_klein, self.m_volk] + ([self.tmp["akt"]] if "akt" in self.tmp else []); R.sonne(st, center=center, radius=radius, soft=0.5 * radius / 520.0 if soft is None else soft)
        t_, fb, _ = R._sunfbo; ctx = R.ctx; fb.use(); R.sprog["VP"].write(R._sun[0].T.astype("f4").tobytes())
        for m, M in L:
            key = id(m[0])
            if key not in R._vbo: continue
            if key not in R._svao: R._svao[key] = ctx.vertex_array(R.sprog, [(R._vbo[key], "3f 28x", "p")])
            R.sprog["M"].write(np.asarray(M, float).T.astype("f4").tobytes()); R._svao[key].render()
        R.sprog["M"].write(np.eye(4).T.astype("f4").tobytes())

    def bild(self, t, zulauf=0.0, cam=None, wenzl=True, liste=None):
        """t = Weltzeit in Sekunden; zulauf = Sekunden, seit die Anschlaege haengen (davor <= 0: alle sind noch an ihrem Platz). wenzl=True: die Leute am Hauptanschlag mit Wenzl.
        liste = Ergebnis von bewegte() (wenn die Szene es schon fuer schatten() berechnet hat)."""
        R, S = self.R, self.S; R.draw(self.m_klein)
        if self.m_pflaster is not None:
            ap = 1.0 if cam is None else 1.0 - min(1.0, max(0.0, (math.log(cam.dist) - math.log(9.0)) / (math.log(26.0) - math.log(9.0))))
            if ap > 0.01: R.draw(self.m_pflaster, alpha=ap * ap * (3 - 2 * ap), depth_write=False)
        if wenzl:
            R.draw(self.m_volk)
            if "akt" not in self.tmp or liste is None: self.akteure(t)
            R.draw(self.tmp["akt"])
        for m, M in (self.bewegte(t, zulauf, wenzl) if liste is None else liste): R.draw(m, M)
        for i, p in enumerate(self.rauch):
            for j in range(6): u = ((t * 0.10 + j / 6.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(self.m_rauch, I.place(p[0] + 9.0 * u * u + w_ * u, p[1] - 3.0 * u * u, p[2] + 0.2 + 6.0 * u, 0.0, 0.3 + 1.8 * u), alpha=0.16 * min(1.0, u * 8) * (1 - u) ** 1.5, lit=0.35, depth_write=False)
