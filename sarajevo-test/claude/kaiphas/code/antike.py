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


CLAVI = ((0.50, 0.16, 0.18), (0.36, 0.22, 0.40), (0.30, 0.20, 0.14), (0.22, 0.28, 0.46), (0.28, 0.38, 0.24))      # Streifenfarben der Masada-Textilien: Rot, Purpur, Braun, Blau, Gruen


def kleid(g, hip_z, s, prof, col, xs=0.76, seg=36, falten=0.020, n_falten=11, clavi=None, lean=0.0, phase=0.0, weit=1.0):
    """Gewand als glattes Netz mit Faltenwurf: Radius schwingt um den Umfang, zum Saum hin staerker. clavi = Farbe zweier senkrechter
    Streifen vorn und hinten (von der Schulter bis zum Saum). prof = [(radius, z ab Huefte)]."""
    pr = np.array(I._chaikin([(r * s, z * s) for r, z in prof], 2)); m = len(pr); th = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    zmin, zmax = pr[:, 1].min(), 0.02 * s; amp = np.clip((zmax - pr[:, 1]) / max(zmax - zmin, 1e-6), 0, 1) ** 1.3 * falten
    R = pr[:, 0][:, None] * (1 + amp[:, None] * np.sin(n_falten * th[None] + phase + 2.0 * amp[:, None] * 9)) * weit
    P = np.stack([xs * R * np.cos(th)[None], R * np.sin(th)[None], np.repeat(pr[:, 1][:, None], seg, 1)], -1)
    C = np.empty((m - 1, seg, 3), np.float32); C[:] = col
    C *= (0.94 + 0.08 * np.cos(n_falten * th[None] + phase))[..., None] ** np.clip((zmax - pr[:-1, 1]) / max(zmax - zmin, 1e-6), 0, 1)[:, None, None]   # Faltentaeler dunkler
    if clavi is not None:
        for t0 in (0.36, -0.36, math.pi - 0.36, math.pi + 0.36):
            j = int(round((t0 % (2 * math.pi)) / (2 * math.pi) * seg)) % seg; C[:, j] = clavi
    h = Geo(); I.gitter(h, P, C); I.add(g, h, I.tr(0, 0, hip_z) @ I.ry(lean))


def gewand(h=1.72, tunika=LEINEN, mantel=None, tuch=None, bart=None, haar=HAAR[0], frau=False, saum=None, guertel=(0.36, 0.24, 0.16),
           skin=SKIN, barfuss=True, clavi=None, quasten=True, haarnetz=None, phase=0.0, **pose):
    """Mensch in Tunika mit Faltenwurf. saum = Hoehe des Saums ueber dem Boden (Maenner 0,42 = unter dem Knie, Frauen 0,06 = Knoechel).
    clavi = Farbe der beiden Streifen; mantel = Farbe des Ueberwurfs (linke Schulter, Ruecken, um die Huefte), mit dunklem Kerbband und
    Quasten an den Ecken (Num 15,38); tuch = Kopftuch; haarnetz = Farbe (verheiratete Frauen); barfuss = im Tempelbezirk (m. Ber. 9,5)."""
    s = h / 1.75; saum = (0.06 if frau else 0.42) if saum is None else saum; geht = pose.get("walk") is not None
    g = I.figur(h=h, coat=tunika, legs=skin, hair=haar, skin=skin, shoes=skin if barfuss else (0.34, 0.23, 0.15), collar=False,
                style=pose.pop("style", "lang" if frau else "kurz"), **pose)
    sit, kneel = pose.get("sit", False), pose.get("kneel", False); lean = pose.get("lean", 0.0) + (0.04 if geht else 0.0)
    if not sit and not kneel:
        hip_z = 0.88 * s; weit = (0.30 if frau else 0.285) if geht else (0.27 if frau else 0.245); zs = saum - 0.88
        kleid(g, hip_z, s, [(weit, zs), (weit - 0.006, zs + 0.04), (0.228, -0.34), (0.214, -0.03), (0.210, 0.10), (0.226, 0.28), (0.248, 0.43), (0.246, 0.51), (0.19, 0.578), (0.105, 0.608)],
              tunika, xs=0.86 if geht else 0.74, clavi=clavi, lean=lean * 0.5, phase=phase, falten=0.030 if frau else 0.022)
        _huelle(g, hip_z, s, [(0.214, 0.035), (0.220, 0.06), (0.214, 0.085)], guertel, xs=0.76, lean=lean * 0.5)
    if mantel is not None and not sit:
        hip_z = (0.50 if kneel else 0.88) * s; m = Geo(); n = 22; a = np.linspace(-0.30 * math.pi, 1.20 * math.pi, n); dk = tuple(c * 0.55 for c in mantel)
        P = []
        for k, (r0, zk) in enumerate(((0.275, -0.50), (0.262, -0.20), (0.250, 0.10), (0.262, 0.36), (0.250, 0.50), (0.215, 0.585))):                 # Ringe von unten nach oben
            u = (a + 0.30 * math.pi) / (1.5 * math.pi); hoch = 0.5 - 0.5 * np.cos((a - 0.45 * math.pi))                                           # zur linken Schulter hin hoeher
            z = zk + (0.5 - zk * 0.2) * 0.0 + (0.24 * hoch if k < 2 else 0.10 * hoch * (k < 4)); r = r0 * (1 + 0.035 * np.sin(9 * a + k)) * (1.0 if k < 5 else 1.0)
            P.append(np.stack([0.80 * r * s * np.cos(a), r * s * np.sin(a), z * s], 1))
        P = np.array(P); C = np.empty((len(P) - 1, n - 1, 3), np.float32); C[:] = mantel; C[0, :, :] = np.array(mantel) * 0.92; C[0, 2:4] = dk            # Kerbband nahe der Ecke
        I.gitter(m, P, C, wrap=False, out=(0, 0, 0.1 * s)); I.add(g, m, I.tr(0, 0, hip_z) @ I.ry(lean))
        if quasten:
            for j in (0, n - 1):
                p = P[0, j]; I.limb(g, (p[0], p[1], p[2] + hip_z), (p[0], p[1], p[2] + hip_z - 0.07 * s), 0.008, 0.012, (0.90, 0.88, 0.80), 5)
    hd, hr = np.asarray(g.head), g.hr
    if tuch is not None:                                                                                                  # Kopftuch: Kappe und Tuch bis auf die Schultern
        k = Geo(); th = np.linspace(-0.15, math.pi / 2, 7)
        k.revolve([(max(1e-4, hr * 1.10 * math.cos(x)), hr * 1.22 * math.sin(x)) for x in th], 18, tuch)
        I.add(g, k, I.tr(*hd))
        n_ = Geo(); a = np.linspace(0.42 * math.pi, 1.58 * math.pi, 13); z0 = -hr * (3.4 if frau else 1.6); ru = 1.55 if frau else 1.16
        n_.quads([[(hr * ru * math.cos(a[i]), hr * ru * 1.25 * math.sin(a[i]), z0), (hr * ru * math.cos(a[i + 1]), hr * ru * 1.25 * math.sin(a[i + 1]), z0),
                   (hr * 1.08 * math.cos(a[i + 1]), hr * 1.08 * math.sin(a[i + 1]), 0.0), (hr * 1.08 * math.cos(a[i]), hr * 1.08 * math.sin(a[i]), 0.0)] for i in range(len(a) - 1)], tuple(c * 0.93 for c in tuch))
        I.add(g, n_, I.tr(*hd))
    elif haarnetz is not None and frau:
        k = Geo(); th = np.linspace(0.1, math.pi / 2, 6); k.revolve([(max(1e-4, hr * 1.07 * math.cos(x)), hr * 1.12 * math.sin(x)) for x in th], 16, haarnetz); I.add(g, k, I.tr(hd[0] - hr * 0.15, hd[1], hd[2]))
    if bart is not None and not frau:
        T = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
        I.add(g, Geo().sphere((0, 0, 0), 1.0, bart, 0.0, 14, 8), T @ I.tr(hr * 0.50, 0, -hr * 0.72) @ I.sc(hr * 0.50, hr * 0.62, hr * 0.56))
    return g


FRAUENFARBEN = ((0.62, 0.22, 0.20), (0.80, 0.62, 0.22), (0.36, 0.46, 0.30), (0.50, 0.30, 0.44), (0.78, 0.70, 0.56), (0.66, 0.40, 0.26))   # Rot, Safran, Gruen, Purpurrot, natur, Krapp
NATUR = ((0.88, 0.84, 0.74), (0.82, 0.76, 0.64), (0.74, 0.66, 0.52), (0.66, 0.56, 0.42), (0.90, 0.87, 0.80), (0.58, 0.48, 0.38))           # ungefaerbte Wolle/Leinen: creme bis braun


def pilger(i, kind=False, **pose):
    """Pilger Nr. i mit festen, aber verschiedenen Farben. Maenner: knielange ungefaerbte Tunika mit Clavi, meist Mantel; Frauen: knoechellang,
    farbiger, Haar bedeckt (m. Ket. 7,6), Gesicht frei. kind=True: Kind (1,05-1,35 m)."""
    rng = np.random.default_rng(1000 + i); frau = i % 3 == 2
    if kind:
        return gewand(h=float(rng.uniform(1.05, 1.35)), tunika=NATUR[int(rng.integers(len(NATUR)))], clavi=CLAVI[int(rng.integers(len(CLAVI)))] if rng.random() < 0.5 else None,
                      haar=HAAR[int(rng.integers(3))], frau=False, saum=0.34, phase=float(rng.uniform(0, 6)), **pose)
    if frau:
        f = FRAUENFARBEN[int(rng.integers(len(FRAUENFARBEN)))]
        return gewand(h=float(rng.uniform(1.50, 1.62)), tunika=f, mantel=NATUR[int(rng.integers(len(NATUR)))] if rng.random() < 0.5 else None, tuch=NATUR[int(rng.integers(4))] if rng.random() < 0.8 else None,
                      haarnetz=FRAUENFARBEN[int(rng.integers(3))], haar=HAAR[int(rng.integers(3))], frau=True, clavi=CLAVI[int(rng.integers(len(CLAVI)))] if rng.random() < 0.5 else None, phase=float(rng.uniform(0, 6)), **pose)
    return gewand(h=float(rng.uniform(1.60, 1.76)), tunika=NATUR[int(rng.integers(len(NATUR)))], mantel=NATUR[int(rng.integers(len(NATUR)))] if rng.random() < 0.7 else None,
                  tuch=None, bart=HAAR[int(rng.integers(len(HAAR)))], haar=HAAR[int(rng.integers(3))], clavi=CLAVI[int(rng.integers(len(CLAVI)))] if rng.random() < 0.85 else None,
                  phase=float(rng.uniform(0, 6)), **pose)


def priester(levit=False, **pose):
    """Priester im Dienst (Ex 28,39-43; Ant. 3,151-158): knoechellanges weisses Leinenhemd, bunt gewirkter Guertel mit herabhaengenden Enden
    (Blau, Purpur, Scharlach), Leinenkappe, barfuss. levit=True: schlichtes weisses Gewand ohne bunten Guertel (Tracht der Leviten nicht ueberliefert – ANNAHME)."""
    h = 1.72; s = h / 1.75; weiss = (0.93, 0.91, 0.85)
    g = gewand(h=h, tunika=weiss, saum=0.07, guertel=weiss if levit else (0.36, 0.20, 0.44), bart=HAAR[1], haar=HAAR[1], barfuss=True, **pose)
    hip_z = 0.88 * s
    if not levit:
        for k, col in enumerate(((0.20, 0.26, 0.60), (0.66, 0.14, 0.16), (0.40, 0.18, 0.44))): g.box((0.168 * s, -0.035 * s + k * 0.022 * s, hip_z - 0.42 * s), (0.176 * s, -0.035 * s + (k + 1) * 0.022 * s, hip_z + 0.05 * s), col)
    hd, hr = np.asarray(g.head), g.hr; Hd = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
    kp = Geo(); kp.revolve(I._chaikin([(hr * 1.02, hr * 0.15), (hr * 1.10, hr * 0.55), (hr * 0.92, hr * 1.05), (hr * 0.45, hr * 1.30), (1e-4, hr * 1.36)], 2), 18, weiss); I.add(g, kp, Hd)
    return g


def kaiphas(**pose):
    """Kaiphas ausserhalb des Dienstes (allgemeine Figur, kein Portraet): der Ornat wurde nur beim Opfern getragen (Ant. 15,403; Bell. 5,236),
    sonst "a more plain habit". Hier: feines weisses, knoechellanges Leinen, weisser Mantel, Kopfbund; barfuss im Bezirk. Schnitt und Kopfbund ANNAHME.
    Rueckgabe mit .teile (kopf)."""
    h = 1.74; weiss = (0.95, 0.94, 0.90)
    g = gewand(h=h, tunika=weiss, mantel=(0.90, 0.88, 0.82), saum=0.06, guertel=(0.82, 0.78, 0.66), bart=(0.62, 0.60, 0.58), haar=(0.50, 0.48, 0.46), barfuss=True, quasten=True, **pose)
    hd, hr = np.asarray(g.head), g.hr; Hd = I.tr(*hd) @ I.rz(pose.get("turn", 0.0)) @ I.ry(pose.get("nod", 0.0))
    tb = Geo(); tb.revolve(I._chaikin([(hr * 1.00, hr * 0.20), (hr * 1.16, hr * 0.45), (hr * 1.18, hr * 0.80), (hr * 0.95, hr * 1.12), (hr * 0.45, hr * 1.28), (1e-4, hr * 1.32)], 2), 20, weiss); I.add(g, tb, Hd)
    g.teile = dict(kopf=(Hd @ np.array([0, 0, hr * 1.1, 1.0]))[:3])
    return g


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
    """Soldat der Hilfstruppen (Kohorte aus Sebaste/Caesarea; allgemeines Modell): naturweisse Tunika (Farbe in der Forschung offen),
    Kettenhemd, Bronzehelm, flacher Ovalschild, Lanze (hasta). Keine Legionaersruestung, kein Rechteckschild, keine Kaiserbilder."""
    h = 1.74; s = h / 1.75; rot = (0.84, 0.80, 0.70); eisen = (0.46, 0.47, 0.50); leder = (0.46, 0.30, 0.18); bronze = (0.70, 0.52, 0.24)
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
        for dy, col in ((0.0, leder), (0.035, (0.36, 0.24, 0.15))):
            sg.tris([[c0 + (0, dy, 0), rim[i] + (0, dy, 0), rim[i + 1] + (0, dy, 0)] for i in range(24)], col)
        sg.quads([[rim[i], rim[i + 1], rim[i + 1] + (0, 0.035, 0), rim[i] + (0, 0.035, 0)] for i in range(24)], bronze)
        sg.sphere(tuple(c0 + (0, 0.05, 0)), 0.075 * s, bronze, 0.08, 10, 6)
        I.add(g, sg)
    if speer:
        I.limb(g, (Rh[0], Rh[1], 0.02), (Rh[0], Rh[1], 2.05 * s), 0.016, 0.014, (0.42, 0.30, 0.18), 6)
        I.limb(g, (Rh[0], Rh[1], 2.05 * s), (Rh[0], Rh[1], 2.33 * s), 0.026, 0.003, (0.62, 0.63, 0.66), 6)
    return g


def masse(art="mann", seg=10):
    """Einfache Figur fuer die Menge (Exemplar-Netz, Farbe je Exemplar als Toenung). art: mann (Tunika unter dem Knie, zwei Clavi),
    mantel (dazu Ueberwurf ueber die linke Schulter), frau (knoechellang, Kopftuch bis auf die Schultern), kind. Barfuss. Hoehe 1,7 bei Groesse 1."""
    g = Geo(); w = (1.0, 1.0, 1.0); haut = (0.80, 0.60, 0.46); frau = art == "frau"; saum = 0.06 if frau else 0.42
    rb = Geo(); rb.revolve([(0.27 if frau else 0.245, saum), (0.235, 0.55), (0.205, 0.95), (0.215, 1.20), (0.235, 1.36), (0.16, 1.46), (0.07, 1.49)], seg, w); I.add(g, rb, I.sc(0.74, 1, 1))
    if not frau:
        for sy in (-1, 1): I.limb(g, (0, sy * 0.10, 0.04), (0, sy * 0.10, saum + 0.03), 0.045, 0.06, haut, 5)                 # Unterschenkel
        for sy in (-1, 1): g.box((0.172, sy * 0.085 - 0.012, saum + 0.01), (0.186, sy * 0.085 + 0.012, 1.40), (0.50, 0.30, 0.30))   # Clavi vorn
    for sy in (-1, 1): I.limb(g, (0, sy * 0.25, 1.38), (0.03, sy * 0.27, 0.84), 0.060, 0.050, (0.95, 0.95, 0.95), 5)        # Arme haengen
    for sy in (-1, 1): g.box((-0.04, sy * 0.10 - 0.045, 0.0), (0.15, sy * 0.10 + 0.045, 0.06), haut)                         # blosse Fuesse
    g.sphere((0, 0, 1.60), 0.105, haut, 0.0, seg, 6)
    if art == "mantel":
        a = np.linspace(-0.3 * math.pi, 1.2 * math.pi, 9); P = lambda r, z0, z1: [(0.76 * r * math.cos(t), r * math.sin(t), z0 + (z1 - z0) * (0.5 - 0.5 * math.cos(t - 0.45 * math.pi))) for t in a]
        bot, top = P(0.27, 0.50, 0.80), P(0.25, 1.36, 1.50); g.quads([[bot[i], bot[i + 1], top[i + 1], top[i]] for i in range(len(a) - 1)], (0.80, 0.78, 0.74))
    if frau:
        th = np.linspace(-0.1, math.pi / 2, 5); g.revolve([(max(1e-4, 0.120 * math.cos(x)), 0.128 * math.sin(x)) for x in th], seg, (0.90, 0.88, 0.84), 0.0, (0, 0, 1.60))
        a = np.linspace(0.42 * math.pi, 1.58 * math.pi, 7); g.quads([[(0.20 * math.cos(a[i]), 0.25 * math.sin(a[i]), 1.22), (0.20 * math.cos(a[i + 1]), 0.25 * math.sin(a[i + 1]), 1.22),
                                                                     (0.12 * math.cos(a[i + 1]), 0.12 * math.sin(a[i + 1]), 1.64), (0.12 * math.cos(a[i]), 0.12 * math.sin(a[i]), 1.64)] for i in range(len(a) - 1)], (0.86, 0.84, 0.80))
    else:
        th = np.linspace(0.35, math.pi / 2, 4); g.revolve([(max(1e-4, 0.112 * math.cos(x)), 0.118 * math.sin(x)) for x in th], seg, (0.22, 0.17, 0.13), 0.0, (0, 0, 1.60))
        g.sphere((0.055, 0, 1.535), 0.062, (0.20, 0.16, 0.13), 0.0, 6, 4)                                                        # Bart
    return g
