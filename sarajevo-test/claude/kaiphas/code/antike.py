"""Figuren fuer Jerusalem um 30 n. Chr., aufgesetzt auf innen.figur (gleiche Koerper, gleiche Haltungen, gleicher Gehzyklus).
Alle Figuren sind allgemeine Modelle ohne Gesicht – keine Portraets. Kleidung nach den ueblichen Rekonstruktionen:
Tunika (knie- bis wadenlang, bei Frauen knoechellang), Guertel, Mantel/Kopftuch; Hoherpriester nach Ex 28 und Josephus, Ant. 3,151-178
(blaues Obergewand mit Saum aus Schellen und Granataepfeln, Efod, Brustschild mit zwoelf Steinen, Kopfbund mit Goldplatte);
Soldaten als Hilfstruppen (Kettenhemd, ovaler Schild, Helm, Lanze) – die Besatzung Judaeas bestand aus Auxiliarkohorten.
Blick der Figur: +x, Fuesse auf z = 0."""
import math
import numpy as np
from drei import *
import innen as I

SKIN = (0.72, 0.52, 0.38)
LEINEN = (0.86, 0.82, 0.72)
STOFFE = ((0.86, 0.82, 0.72), (0.74, 0.66, 0.52), (0.62, 0.50, 0.36), (0.80, 0.74, 0.60), (0.52, 0.44, 0.36), (0.66, 0.58, 0.50),
          (0.46, 0.50, 0.58), (0.60, 0.36, 0.28), (0.70, 0.62, 0.40), (0.56, 0.60, 0.50))
HAAR = ((0.10, 0.08, 0.07), (0.16, 0.12, 0.09), (0.22, 0.16, 0.11), (0.42, 0.40, 0.38))
GOLD = (0.92, 0.70, 0.26)


def _huelle(g, hip_z, s, prof, col, xs=0.70, seg=24, lean=0.0, emi=0.0):
    """Stoffhuelle um den Rumpf: Rotationsprofil [(radius, z ab Huefte)], vorn/hinten flacher (xs)."""
    h = Geo(); h.revolve(I._chaikin([(r * s, z * s) for r, z in prof], 1), seg, col, emi)
    I.add(g, h, I.tr(0, 0, hip_z) @ I.ry(lean) @ I.sc(xs, 1, 1))


def gewand(h=1.72, tunika=LEINEN, mantel=None, tuch=None, bart=None, haar=HAAR[0], frau=False, saum=None, guertel=(0.36, 0.24, 0.16),
           skin=SKIN, **pose):
    """Mensch in Tunika. saum = Hoehe des Saums ueber dem Boden in m bei 1,75 (Vorgabe: Maenner 0,34 = Wade, Frauen 0,10).
    mantel = Farbe eines Ueberwurfs ueber die linke Schulter, tuch = Farbe eines Kopftuchs, bart = Bartfarbe (None = keiner).
    pose: alles, was innen.figur kennt (arms, lean, nod, turn, walk, tempo, reach, sit, kneel, step, spread)."""
    s = h / 1.75; saum = (0.10 if frau else 0.34) if saum is None else saum
    geht = pose.get("walk") is not None
    g = I.figur(h=h, coat=tunika, legs=skin, hair=haar, skin=skin, shoes=(0.30, 0.20, 0.13), collar=False,
                style=pose.pop("style", "lang" if frau else "kurz"), **pose)
    sit, kneel = pose.get("sit", False), pose.get("kneel", False)
    if not sit and not kneel:
        hip_z = 0.88 * s; lean = pose.get("lean", 0.0) + (0.05 if geht else 0.0)
        weit = 0.31 if geht else 0.255                                            # im Gehen weiter, damit die Knie im Stoff bleiben
        zs = saum - 0.88
        _huelle(g, hip_z, s, [(weit, zs), (weit - 0.012, zs + 0.03), (0.225, -0.30), (0.205, -0.02), (0.200, 0.02)], tuple(c * 0.90 for c in tunika),
                xs=0.98 if geht else 0.78, lean=lean * 0.3)
        _huelle(g, hip_z, s, [(0.208, 0.03), (0.214, 0.06), (0.208, 0.09)], guertel, xs=0.70, lean=lean)                    # Guertel
    if mantel is not None and not sit:
        hip_z = (0.50 if kneel else 0.88) * s; lean = pose.get("lean", 0.0)
        m = Geo(); a = np.linspace(-0.25 * math.pi, 1.15 * math.pi, 15)                                                   # Ueberwurf: linke Schulter, Ruecken, schraeg zur rechten Huefte
        ring = lambda r, z0, z1: [(r * 0.70 * math.cos(t), r * math.sin(t), z0 + (z1 - z0) * (0.5 - 0.5 * math.cos(t - 0.45 * math.pi))) for t in a]
        top, bot = ring(0.245 * s, 0.40 * s, 0.60 * s), ring(0.262 * s, -0.42 * s, -0.10 * s)
        m.quads([[bot[i], bot[i + 1], top[i + 1], top[i]] for i in range(len(a) - 1)], mantel)
        I.add(g, m, I.tr(0, 0, hip_z) @ I.ry(lean))
    hd, hr = np.asarray(g.head), g.hr
    if tuch is not None:                                                                                                  # Kopftuch: Kappe und Nackentuch
        k = Geo(); th = np.linspace(-0.15, math.pi / 2, 7)
        k.revolve([(max(1e-4, hr * 1.10 * math.cos(x)), hr * 1.22 * math.sin(x)) for x in th], 18, tuch)
        I.add(g, k, I.tr(*hd))
        n = Geo(); a = np.linspace(0.55 * math.pi, 1.45 * math.pi, 9); z0 = -hr * (2.2 if frau else 1.5)
        n.quads([[(hr * 1.14 * math.cos(a[i]), hr * 1.14 * math.sin(a[i]), z0), (hr * 1.14 * math.cos(a[i + 1]), hr * 1.14 * math.sin(a[i + 1]), z0),
                  (hr * 1.08 * math.cos(a[i + 1]), hr * 1.08 * math.sin(a[i + 1]), 0.0), (hr * 1.08 * math.cos(a[i]), hr * 1.08 * math.sin(a[i]), 0.0)] for i in range(len(a) - 1)], tuple(c * 0.93 for c in tuch))
        I.add(g, n, I.tr(*hd))
    if bart is not None and not frau:
        T = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
        I.add(g, Geo().sphere((0, 0, 0), 1.0, bart, 0.0, 14, 8), T @ I.tr(hr * 0.50, 0, -hr * 0.72) @ I.sc(hr * 0.50, hr * 0.62, hr * 0.56))
    return g


def pilger(i, **pose):
    """Pilger Nr. i mit festen, aber verschiedenen Farben (Mann/Frau im Wechsel nach i)."""
    rng = np.random.default_rng(1000 + i); frau = i % 3 == 2
    st = STOFFE[int(rng.integers(len(STOFFE)))]; mt = STOFFE[int(rng.integers(len(STOFFE)))] if rng.random() < 0.6 else None
    return gewand(h=float(rng.uniform(1.52, 1.64) if frau else rng.uniform(1.62, 1.78)), tunika=st, mantel=mt,
                  tuch=(STOFFE[int(rng.integers(4))] if (frau or rng.random() < 0.45) else None), bart=None if frau else HAAR[int(rng.integers(len(HAAR)))],
                  haar=HAAR[int(rng.integers(3))], frau=frau, **pose)


def hoherpriester(**pose):
    """Hoherpriester im Ornat (allgemeine Figur). Rueckgabe: Geo mit .teile = Punkte fuer Beschriftungen (turban, schild, saum)."""
    h = 1.74; s = h / 1.75; blau = (0.16, 0.24, 0.56); weiss = (0.90, 0.88, 0.82)
    g = I.figur(h=h, coat=weiss, legs=weiss, hair=(0.40, 0.38, 0.36), skin=SKIN, shoes=(0.30, 0.20, 0.13), collar=False, style="kurz", **pose)
    hip_z = 0.88 * s; lean = pose.get("lean", 0.0)
    _huelle(g, hip_z, s, [(0.275, -0.80), (0.265, -0.76), (0.235, -0.40), (0.215, -0.02)], weiss, xs=0.80)                    # Leinenrock bis zu den Knoecheln
    _huelle(g, hip_z, s, [(0.285, -0.62), (0.280, -0.58), (0.245, -0.30), (0.222, 0.0), (0.218, 0.14), (0.232, 0.30), (0.252, 0.44), (0.248, 0.52), (0.19, 0.585), (0.10, 0.615)],
            blau, xs=0.76, lean=lean)                                                                                      # blaues Obergewand
    for k in range(20):                                                                                                    # Saum: Schellen (Gold) und Granataepfel im Wechsel
        a = 2 * math.pi * k / 20; r = 0.288 * s
        g.sphere((0.76 * r * math.cos(a), r * math.sin(a), hip_z - 0.64 * s), 0.020 * s, GOLD if k % 2 == 0 else (0.62, 0.16, 0.20), 0.25 if k % 2 == 0 else 0.0, 8, 6)
    ef = Geo(); a = np.linspace(-0.62 * math.pi, 0.62 * math.pi, 13)                                                       # Efod: Schurz vorn (Gold, Purpur, Scharlach)
    for z0, z1, col in ((-0.22, -0.10, (0.50, 0.20, 0.46)), (-0.10, 0.02, GOLD), (0.02, 0.14, (0.66, 0.16, 0.16)), (0.14, 0.26, GOLD), (0.26, 0.40, (0.50, 0.20, 0.46))):
        r0, r1 = 0.246 + 0.02 * (z0 > 0.2), 0.246 + 0.02 * (z1 > 0.2)
        ef.quads([[(0.80 * r0 * s * math.cos(a[i]), r0 * s * math.sin(a[i]), z0 * s), (0.80 * r0 * s * math.cos(a[i + 1]), r0 * s * math.sin(a[i + 1]), z0 * s),
                   (0.80 * r1 * s * math.cos(a[i + 1]), r1 * s * math.sin(a[i + 1]), z1 * s), (0.80 * r1 * s * math.cos(a[i]), r1 * s * math.sin(a[i]), z1 * s)] for i in range(len(a) - 1)], col, 0.12 if col == GOLD else 0.0)
    I.add(g, ef, I.tr(0, 0, hip_z) @ I.ry(lean))
    _huelle(g, hip_z, s, [(0.250, 0.035), (0.256, 0.065), (0.250, 0.095)], (0.80, 0.30, 0.24), xs=0.78, lean=lean)             # Guertel
    T = I.tr(0, 0, hip_z) @ I.ry(lean); bx = 0.80 * 0.262 * s                                                               # Brustschild: 4 Reihen zu 3 Steinen
    I.add(g, Geo().box((bx - 0.004, -0.085 * s, 0.26 * s), (bx + 0.012, 0.085 * s, 0.44 * s), GOLD, 0.15), T)
    steine = ((0.75, 0.12, 0.12), (0.85, 0.65, 0.15), (0.12, 0.55, 0.30), (0.15, 0.40, 0.70), (0.20, 0.25, 0.65), (0.85, 0.85, 0.88),
              (0.80, 0.45, 0.15), (0.55, 0.55, 0.60), (0.50, 0.25, 0.60), (0.25, 0.65, 0.60), (0.15, 0.15, 0.18), (0.30, 0.60, 0.35))
    for k, col in enumerate(steine):
        r_, c_ = divmod(k, 3); I.add(g, Geo().box((bx + 0.010, (c_ - 1) * 0.050 * s - 0.016 * s, (0.395 - r_ * 0.042) * s), (bx + 0.022, (c_ - 1) * 0.050 * s + 0.016 * s, (0.425 - r_ * 0.042) * s), col, 0.30), T)
    hd, hr = np.asarray(g.head), g.hr; Hd = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
    tb = Geo(); tb.revolve(I._chaikin([(hr * 0.98, hr * 0.18), (hr * 1.22, hr * 0.42), (hr * 1.30, hr * 0.80), (hr * 1.12, hr * 1.22), (hr * 0.60, hr * 1.46), (1e-4, hr * 1.52)], 2), 22, weiss)   # Kopfbund
    tb.box((hr * 0.93, -hr * 0.50, hr * 0.26), (hr * 1.12, hr * 0.50, hr * 0.46), GOLD, 0.35)                                 # Goldplatte an der Stirn
    I.add(g, tb, Hd)
    I.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.58), 0.0, 14, 8), Hd @ I.tr(hr * 0.48, 0, -hr * 0.80) @ I.sc(hr * 0.55, hr * 0.66, hr * 0.70))   # Bart
    g.teile = dict(turban=(Hd @ np.array([0, 0, hr * 1.0, 1.0]))[:3], schild=(T @ np.array([bx, 0, 0.35 * s, 1.0]))[:3], saum=np.array([0.2 * s, 0, hip_z - 0.62 * s]),
                   efod=(T @ np.array([bx, 0.12 * s, 0.05 * s, 1.0]))[:3])
    return g


def soldat(speer=True, schild=True, **pose):
    """Roemischer Hilfssoldat (allgemeines Modell): rote Tunika, Kettenhemd, Helm, ovaler Schild am linken Arm, Lanze in der Rechten."""
    h = 1.74; s = h / 1.75; rot = (0.56, 0.13, 0.10); eisen = (0.46, 0.47, 0.50); bronze = (0.70, 0.52, 0.24)
    pose.setdefault("arms", ((0.25, 1.15), (0.10, 0.35)))
    g = I.figur(h=h, coat=rot, legs=SKIN, hair=(0.14, 0.11, 0.09), skin=SKIN, shoes=(0.26, 0.17, 0.11), collar=False, style="kurz", **pose)
    hip_z = 0.88 * s; lean = pose.get("lean", 0.0)
    _huelle(g, hip_z, s, [(0.262, -0.36), (0.255, -0.33), (0.222, -0.05)], rot, xs=0.80)                                     # Tunika bis ueber die Knie
    _huelle(g, hip_z, s, [(0.236, -0.20), (0.226, -0.02), (0.222, 0.14), (0.236, 0.30), (0.254, 0.44), (0.250, 0.52), (0.19, 0.583), (0.10, 0.612)], eisen, xs=0.74, lean=lean)   # Kettenhemd
    _huelle(g, hip_z, s, [(0.240, 0.02), (0.246, 0.05), (0.240, 0.08)], (0.30, 0.20, 0.12), xs=0.76, lean=lean)
    hd, hr = np.asarray(g.head), g.hr; Hd = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
    hm = Geo(); th = np.linspace(0.05, math.pi / 2, 7)
    hm.revolve([(max(1e-4, hr * 1.10 * math.cos(x)), hr * 1.24 * math.sin(x)) for x in th], 18, bronze, 0.05)
    hm.revolve([(hr * 1.12, hr * 0.02), (hr * 1.30, -hr * 0.10)], 18, bronze, 0.05)                                           # Rand/Nackenschutz
    for sy in (-1, 1): hm.box((-hr * 0.2, sy * hr * 0.92 - 0.012, -hr * 0.75), (hr * 0.55, sy * hr * 0.92 + 0.012, hr * 0.05), bronze, 0.05)   # Wangenklappen
    I.add(g, hm, Hd)
    L, Rh = np.asarray(g.hands[0]), np.asarray(g.hands[1])
    if schild:                                                                                                               # ovaler Schild, flach, aussen am linken Unterarm
        sg = Geo(); a = np.linspace(0, 2 * math.pi, 25); c0 = np.array([L[0] + 0.02, L[1] + 0.09 * s, L[2] + 0.10 * s])
        P = [c0 + (0.0, 0.0, 0.0)] + [c0 + (0.30 * s * math.cos(t) * 0.0, 0.0, 0.0) for t in a]
        rim = [c0 + np.array([0.30 * s * math.cos(t), 0.0, 0.56 * s * math.sin(t)]) for t in a]
        for dy, col in ((0.0, rot), (0.035, (0.40, 0.10, 0.08))):
            sg.tris([[c0 + (0, dy, 0), rim[i] + (0, dy, 0), rim[i + 1] + (0, dy, 0)] for i in range(24)], col)
        sg.quads([[rim[i], rim[i + 1], rim[i + 1] + (0, 0.035, 0), rim[i] + (0, 0.035, 0)] for i in range(24)], bronze)
        sg.sphere(tuple(c0 + (0, 0.05, 0)), 0.075 * s, bronze, 0.08, 10, 6)
        I.add(g, sg)
    if speer:
        I.limb(g, (Rh[0], Rh[1], 0.02), (Rh[0], Rh[1], 2.05 * s), 0.016, 0.014, (0.42, 0.30, 0.18), 6)
        I.limb(g, (Rh[0], Rh[1], 2.05 * s), (Rh[0], Rh[1], 2.33 * s), 0.026, 0.003, (0.62, 0.63, 0.66), 6)
    return g


def masse(tuch=False, seg=9):
    """Einfache Figur fuer die Menge (Exemplar-Netz): weisses Gewand (Farbe kommt je Exemplar als Toenung), Kopf, optional Kopftuch.
    Hoehe 1,7 m bei Groesse 1. Rund 150 Dreiecke."""
    g = Geo(); w = (1.0, 1.0, 1.0)
    rb = Geo(); rb.revolve([(0.26, 0.10), (0.235, 0.45), (0.20, 0.95), (0.215, 1.20), (0.235, 1.36), (0.16, 1.46), (0.07, 1.49)], seg, w)
    I.add(g, rb, I.sc(0.74, 1, 1))
    for sy in (-1, 1): I.limb(g, (0, sy * 0.25, 1.38), (0.03, sy * 0.27, 0.84), 0.060, 0.050, (0.94, 0.94, 0.94), 5)        # Arme haengen
    for sy in (-1, 1): g.box((-0.04, sy * 0.10 - 0.05, 0.0), (0.14, sy * 0.10 + 0.05, 0.11), (0.42, 0.30, 0.22))             # Fuesse
    hc = (0.92, 0.70, 0.54) if not tuch else (0.98, 0.98, 0.98)
    g.sphere((0, 0, 1.60), 0.105, (0.92, 0.70, 0.54), 0.0, seg, 6)
    if tuch:
        th = np.linspace(-0.1, math.pi / 2, 5); g.revolve([(max(1e-4, 0.118 * math.cos(x)), 0.125 * math.sin(x)) for x in th], seg, hc, 0.0, (0, 0, 1.60))
        g.box((-0.125, -0.10, 1.40), (-0.085, 0.10, 1.62), (0.95, 0.95, 0.95))
    else:
        th = np.linspace(0.35, math.pi / 2, 4); g.revolve([(max(1e-4, 0.112 * math.cos(x)), 0.118 * math.sin(x)) for x in th], seg, (0.22, 0.17, 0.13), 0.0, (0, 0, 1.60))
    return g
