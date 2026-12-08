"""Figuren, dritte Fassung: schlanke, gesichtslose Gestalten mit wenigen grossen, ruhigen Faltenzuegen (Zielbild des Nutzers vom 8.12.2026).
Alles Stoffliche ist ein glatt schattiertes Netz aus Ringen (Rumpfquerschnitt + Faltenwurf), keine Kugel-Zylinder-Puppen mehr.
Blick der Figur: +x, Fuesse auf z = 0, Masse fuer 1,72 m (h skaliert).

Kleidung (Stand der Recherche, siehe quellen/entscheidungen.md):
  Tunika: Maenner wadenlang mit zwei Clavi, weite Aermel bis zum Ellbogen (Funde Masada / Hoehle der Briefe); Frauen knoechellang, farbig.
  Mantel (Himation/Tallit): als Wurf ueber die linke Schulter oder als Umhang ueber beide Schultern, auch ueber den Kopf gezogen;
  Quasten an den Ecken (Num 15,38) nur angedeutet. Frauen: Haar bedeckt. Im Tempelbezirk alle barfuss (m. Berachot 9,5).
  Priester: knoechellanges weisses Leinen mit engen Aermeln, gewirkter Guertel, Kappe (Ex 28,39-43; Ant. 3,151-158).
  Kaiphas ausserhalb des Dienstes: schlichtes feines Leinen (Bell. 5,236 "a more plain habit"); Kopfbund und blaue Schaerpe sind ANNAHME.
  Soldaten: Hilfstruppen (Kettenhemd, Ovalschild, Bronzehelm, Lanze)."""
import math
import numpy as np
from drei import *
import innen as I

HAUT = ((0.74, 0.57, 0.46), (0.66, 0.50, 0.40), (0.58, 0.43, 0.34), (0.78, 0.63, 0.52))
HAAR = ((0.10, 0.09, 0.085), (0.14, 0.12, 0.105), (0.20, 0.16, 0.13), (0.44, 0.42, 0.40))
NATUR = ((0.91, 0.87, 0.78), (0.86, 0.80, 0.68), (0.80, 0.72, 0.58), (0.72, 0.62, 0.48), (0.93, 0.90, 0.84), (0.64, 0.54, 0.43))      # ungefaerbte Wolle / Leinen
FARBEN = ((0.62, 0.25, 0.22), (0.82, 0.60, 0.30), (0.25, 0.27, 0.41), (0.44, 0.48, 0.30), (0.52, 0.30, 0.40), (0.70, 0.42, 0.26))     # Krapp, Ocker/Safran, Indigo, Reseda-Gruen, Purpurrot, Rost
CLAVI = ((0.50, 0.16, 0.18), (0.36, 0.22, 0.40), (0.30, 0.20, 0.14), (0.22, 0.28, 0.46))
WEISS = (0.95, 0.93, 0.88)

# Rumpf: (z, halbe Tiefe rx, halbe Breite ry, Kantigkeit) fuer 1,72 m – schmal, lange Linie
_RUMPF = np.array([(0.00, 0.150, 0.190, 2.0), (0.50, 0.130, 0.170, 2.0), (0.90, 0.118, 0.158, 2.1), (1.06, 0.100, 0.140, 2.2), (1.22, 0.110, 0.160, 2.3),
                   (1.33, 0.104, 0.176, 2.4), (1.395, 0.090, 0.160, 2.3), (1.44, 0.066, 0.100, 2.1), (1.475, 0.048, 0.054, 2.0)])


def _rumpf(z):
    z = np.asarray(z, float); return [np.interp(z, _RUMPF[:, 0], _RUMPF[:, k]) for k in (1, 2, 3)]


def _falten(th, n, ph, scharf=1.15):
    """Wenige grosse Faltenzuege um den Umfang: breite runde Ruecken, schmale Taeler; unregelmaessig verzogen. Werte -1..1."""
    w = th + 0.33 * np.sin(2 * th + ph * 1.7) + 0.16 * np.sin(3 * th + ph * 2.9)
    f = 1.0 - np.abs(np.sin(0.5 * n * w + ph)) ** scharf
    return 2.0 * f - 1.0


def _ring(z, th, weite=0.0, cx=0.0, dehn=1.0):
    """Punkte eines Rumpfrings auf Hoehe z, um 'weite' nach aussen versetzt; dehn streckt in Blickrichtung (Schritt)."""
    rx, ry, e = _rumpf(z); c, s_ = np.cos(th), np.sin(th)
    x = (rx + weite) * dehn * np.sign(c) * np.abs(c) ** (2.0 / e); y = (ry + weite) * np.sign(s_) * np.abs(s_) ** (2.0 / e)
    return x + cx, y


def gestalt(h=1.72, art="tunika", tunika=NATUR[0], mantel=None, saum=0.30, haut=HAUT[0], haar=HAAR[1], kopf="haar", kopftuch=None, clavi=None, guertel=None,
            schaerpe=None, aermel="weit", arme=((0.06, 0.22, 0.035), (0.06, 0.22, 0.035)), nod=0.0, turn=0.0, lean=0.0, walk=None, sitz=None, falten=0.13, n_falten=7,
            phase=0.0, fein=2, exemplar=False, schritt=0.30, fransen=True, weit=1.0):
    """Eine Gestalt. art: 'tunika' (beide Arme frei) | 'wurf' (Mantel ueber die linke Schulter, rechter Arm frei) | 'umhang' (Mantel ueber beide
    Schultern, Arme darunter) | 'schleier' (Umhang ueber den Kopf gezogen). kopf: 'haar' | 'tuch' (Kopftuch bis auf die Schultern) | 'turban' |
    'kappe' | 'kahl'. arme = je Arm (links = +y, rechts) (vor, Beuge, ab) im Bogenmass. walk = Gehphase 0..1 (ein Umlauf = zwei Schritte =
    4 * schritt * h/1,72 Meter). sitz = Sitzhoehe. fein: 0 = fern, 1 = mittel, 2 = nah. exemplar=True: Farben als Marken fuer die Menge
    (Tunika nimmt die Exemplarfarbe, Mantel eine Farbe aus der Palette im Shader, Haut/Haar fest).
    Rueckgabe: Geo mit .kopf (Scheitel), .head (Kopfmitte), .hr, .hand (links, rechts), .teile."""
    s = h / 1.72; g = Geo(); seg = (7, 14, 48)[fein]; nz = (3, 7, 30)[fein]; rng = np.random.default_rng(int(phase * 1000) % 100000)
    def F(c, marke):                                                                    # Farbe, in der Menge als Marke (siehe VS)
        c = np.asarray(c, np.float32)
        return c if not exemplar else {"t": np.ones(3, np.float32) * (c / max(c.max(), 1e-3) if False else 1.0), "f": c + 2.0, "m": np.ones(3, np.float32) + 4.0}[marke]
    c_tun, c_man, c_haut, c_haar = F(tunika, "t"), F(mantel if mantel is not None else NATUR[2], "m"), F(haut, "f"), F(haar, "f")
    th = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    geht = walk is not None; u = (walk % 1.0) if geht else 0.0; A = schritt
    def fuss(v):                                                                        # Stand: gleitet gerade nach hinten; Schwung: hebt und holt nach vorn
        if v < 0.5: return A * (1 - 4 * v), 0.0
        w = (v - 0.5) * 2; return -A + 2 * A * ease(w), 0.055 * math.sin(math.pi * w)
    FU = [fuss(u), fuss((u + 0.5) % 1.0)] if geht else [(0.035, 0.0), (-0.02, 0.0)]
    spreiz = abs(FU[0][0] - FU[1][0]) / (2 * A) if geht else 0.0
    hub = -0.022 * spreiz if geht else 0.0; lean = lean + (0.045 if geht else 0.0)
    z_h = 0.94                                                                           # Huefte: darunter schwingt der Stoff, darueber neigt sich der Rumpf
    if sitz is not None: return _sitzend(g, s, sitz, c_tun, c_man if mantel is not None or art != "tunika" else None, c_haut, c_haar, kopf, kopftuch, nod, turn, arme, fein, exemplar, haut, F, phase)

    # ------------------------------------------------------------------ Gewand: Ringe vom Saum bis zum Hals
    zz = np.concatenate([np.linspace(saum, 1.06, nz, endpoint=False), np.linspace(1.06, 1.475, max(4, nz // 2)) if fein else np.array([1.06, 1.33, 1.44, 1.475])]); m = len(zz)
    t = np.clip((1.06 - zz) / max(1.06 - saum, 1e-6), 0, 1); amp = falten * t ** 0.85 + 0.018 * (1 - t) * (zz < 1.36)
    FA = np.stack([_falten(th + 0.10 * t_ * math.sin(phase), n_falten, phase) for t_ in t])              # leicht gedreht zum Saum hin
    weite = (0.055 + 0.050 * (saum < 0.15)) * weit * t ** 1.3                                             # zum Saum hin weiter (lange Gewaender mehr)
    P = np.empty((m, seg, 3)); C = np.empty((m - 1, seg, 3), np.float32)
    for i, z in enumerate(zz):
        dehn = 1.0 + 0.55 * spreiz * t[i] ** 1.5; cx = 0.5 * (FU[0][0] + FU[1][0]) * t[i] * 0.0
        x, y = _ring(z, th, weite[i], cx, dehn); r = 1.0 + amp[i] * FA[i]
        if geht:                                                                         # das vordere Bein drueckt den Stoff nach vorn, das hintere nach hinten
            for k, sy in enumerate((1, -1)):
                bx = FU[k][0] * t[i] ** 1.2 * 0.75; wgt = np.exp(-((th - (0.42 * sy if bx > 0 else math.pi - 0.42 * sy) + math.pi) % (2 * math.pi) - math.pi) ** 2 / 0.35)
                x = x + abs(bx) * wgt * np.cos(th) * 0.9
        P[i, :, 0] = x * r; P[i, :, 1] = y * r; P[i, :, 2] = z + (0.012 * np.sin(3 * th + phase) * (i == 0))
    sh = 0.80 + 0.20 * (0.5 + 0.5 * FA[:-1]) ** 0.7 * np.ones_like(FA[:-1]); sh = 1 - (1 - sh) * np.clip(t[:-1] * 1.5, 0, 1)[:, None]         # Faltentaeler dunkler
    C[:] = (np.asarray(c_tun) - (4 if exemplar and False else 0))[None, None]; C *= sh[..., None] if not exemplar else 1.0
    if exemplar: C[:] = sh[..., None]                                                    # Marke "Exemplarfarbe": Werte < 1,5
    if clavi is not None and fein > 1:
        for t0 in (0.40, -0.40, math.pi - 0.40, math.pi + 0.40):
            j = int(round((t0 % (2 * math.pi)) / (2 * math.pi) * seg)) % seg; C[:, j] = (np.asarray(clavi) + 2.0) if exemplar else np.asarray(clavi)[None] * sh[:, j, None]
    Tk = I.tr(0, 0, (z_h + hub) * s) @ I.ry(lean) @ I.tr(0, 0, -z_h * s) @ I.sc(s, s, s)             # Rumpf neigt sich in der Huefte
    Pw = P.copy(); ob = zz > z_h
    for i in np.where(ob)[0]: Pw[i] = (Tk[:3, :3] @ P[i].T).T + Tk[:3, 3]
    for i in np.where(~ob)[0]: Pw[i] = P[i] * s + np.array([0, 0, hub * s * (zz[i] / z_h)])
    I.gitter(g, Pw, C, out=(0, 0, 0.9 * s))
    if not exemplar or True:                                                             # Saum unten schliessen (dunkle Innenseite)
        ctr = Pw[0].mean(0); dk = (np.asarray(tunika) * 0.45 + (2.0 if exemplar else 0.0)); g.tris([[ctr, Pw[0, (j + 1) % seg], Pw[0, j]] for j in range(seg)], dk)
    if guertel is not None or schaerpe is not None:
        gc = F(schaerpe if schaerpe is not None else guertel, "f"); zb = (1.02, 1.115) if schaerpe is not None else (1.045, 1.085); gp = np.empty((4, seg, 3))
        for i, (z, w_) in enumerate(((zb[0], 0.006), (zb[0] + 0.012, 0.016), (zb[1] - 0.012, 0.016), (zb[1], 0.006))):
            x, y = _ring(z, th, w_ + 0.004); q = np.stack([x, y, np.full(seg, z)], 1); gp[i] = (Tk[:3, :3] @ q.T).T + Tk[:3, 3]
        I.gitter(g, gp, gc, out=(0, 0, 1.06 * s))
        if schaerpe is not None and fein > 0:                                            # haengendes Ende vorn links
            e_ = np.empty((6, 5, 3)); yy = np.linspace(0.035, 0.105, 5)
            for i, z in enumerate(np.linspace(1.04, 0.52, 6)):
                rx_, ry_, _e = _rumpf(z); xf = (rx_ + 0.050 * weit * np.clip((1.06 - z) / (1.06 - saum), 0, 1) ** 1.3) * (1 + falten * 0.6) + 0.016
                e_[i] = np.stack([np.full(5, xf) - 0.012 * np.abs(np.linspace(-1, 1, 5)) + 0.006 * math.sin(i * 1.3), yy * (1.0 + 0.10 * i / 5), np.full(5, z)], 1) * s
            I.gitter(g, e_, np.asarray(gc) * 0.92 if not exemplar else gc, wrap=False, out=(-1, 0, 0.8 * s))
    # ------------------------------------------------------------------ Beine und Fuesse (barfuss)
    for k, sy in enumerate((1, -1)):
        fx, fz = FU[k]; fy = sy * 0.075; p_f = np.array([fx, fy, fz + 0.035]) * s; ank = np.array([fx - 0.045, fy, fz + 0.075]) * s
        if fein == 0:
            if saum > 0.12: I.limb(g, np.array([fx, fy, 0.0]) * s, np.array([fx * 0.45, fy, saum + 0.06]) * s, 0.040 * s, 0.048 * s, c_haut, 4)
            continue
        if saum > 0.12: I.capsule(g, ank, np.array([fx * 0.45 - 0.03, fy, max(saum + 0.10, 0.44)]) * s, 0.036 * s, 0.050 * s, c_haut, (6, 8, 12)[fein])
        elif fein > 0: I.capsule(g, ank, np.array([fx * 0.8 - 0.04, fy, saum + 0.06]) * s, 0.034 * s, 0.040 * s, c_haut, (6, 8, 12)[fein])
        neig = min(0.5, fz * 7.0)
        I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, (6, 8, 14)[fein], (3, 5, 8)[fein]), I.tr(*p_f) @ I.ry(neig) @ I.tr(0.030 * s, 0, 0) @ I.sc(0.095 * s, 0.040 * s, 0.030 * s))
    # ------------------------------------------------------------------ Arme
    hands = [None, None]; schw = (FU[1][0] / A * 0.30, FU[0][0] / A * 0.30) if geht else (0.0, 0.0)
    frei = {"tunika": (True, True), "wurf": (False, True), "umhang": (False, False), "schleier": (False, False)}[art]
    for k, sy in enumerate((1, -1)):
        vor, beuge, ab = arme[k]; vor = vor + schw[k]
        S = np.array([0.0, sy * 0.150, 1.365]); d1 = np.array([math.sin(vor), sy * math.sin(ab), -math.cos(vor) * math.cos(ab)]); d1 /= np.linalg.norm(d1)
        d2 = np.array([math.sin(vor + beuge), sy * math.sin(ab) * 0.4, -math.cos(vor + beuge)]); d2 /= np.linalg.norm(d2)
        E = S + d1 * 0.295; Wp = E + d2 * 0.255; Hp = Wp + d2 * 0.065
        tp = lambda p: (Tk @ np.append(p, 1.0))[:3]
        hands[k] = tp(Hp)
        if not frei[k]: continue
        sg = (4, 7, 20)[fein]
        if fein == 0:
            I.limb(g, tp(S), tp(Wp), 0.060 * s, 0.045 * s, c_tun if aermel == 'eng' else c_tun, 4); continue
        if aermel == "eng":                                                              # enge lange Aermel (Priester)
            _schlauch(g, [tp(S), tp(E), tp(Wp)], [0.058 * s, 0.050 * s, 0.040 * s], c_tun, sg, exemplar)
        else:                                                                            # weiter Aermel bis unter den Ellbogen, Unterarm bloss
            Em = E + d2 * 0.07; _schlauch(g, [tp(S), tp(S + d1 * 0.15), tp(E), tp(Em)], [0.058 * s, 0.068 * s, 0.074 * s, 0.082 * s], c_tun, sg, exemplar, offen=True)
            I.capsule(g, tp(E), tp(Wp), 0.040 * s, 0.031 * s, c_haut, sg)
        I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, sg, max(4, sg // 2)), I.tr(*tp(Hp)) @ I.sc(0.040 * s, 0.036 * s, 0.050 * s))
    # ------------------------------------------------------------------ Mantel
    kopf_bedeckt = art == "schleier"
    if art in ("wurf", "umhang", "schleier"): _mantel(g, art, s, Tk, c_man, saum, falten, phase, fein, exemplar, mantel if mantel is not None else NATUR[2], fransen, hub)
    # ------------------------------------------------------------------ Hals und Kopf
    hr = 0.104 * s * (1.0 if h > 1.45 else 1.0 + 0.5 * (1.45 - h)); zc = 1.475 + 0.012 + hr / s * 1.00
    Hd = Tk @ I.tr(0.012, 0, 1.475) @ I.rz(turn) @ I.ry(nod) @ I.tr(0, 0, zc - 1.475) @ I.sc(1 / s, 1 / s, 1 / s)
    I.capsule(g, (Tk @ np.array([0.006, 0, 1.44, 1]))[:3], (Hd @ np.array([0, 0, -hr * 0.55, 1]))[:3], 0.048 * s, 0.044 * s, c_haut, (6, 8, 14)[fein])
    hs = (6, 10, 28)[fein]
    I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, hs, max(4, hs * 2 // 3)), Hd @ I.sc(hr * 0.93, hr * 0.88, hr * 1.10))
    _kopfputz(g, Hd, hr, s, "kahl" if kopf_bedeckt else kopf, c_haar, F(kopftuch if kopftuch is not None else NATUR[4], "f" if kopf in ("turban", "kappe") else "m" if exemplar and kopf == "tuch" else "f"), fein)
    g.head = (Hd @ np.array([0, 0, 0, 1.0]))[:3]; g.hr = hr; g.kopf = (Hd @ np.array([0, 0, hr * 1.15, 1.0]))[:3]; g.hand = hands; g.hands = hands
    g.teile = dict(kopf=g.kopf, brust=(Tk @ np.array([0.11, 0, 1.25, 1]))[:3], guertel=(Tk @ np.array([0.11, 0.05, 1.06, 1]))[:3], saum=np.array([0.2 * s, 0, saum * s]))
    return g


def _schlauch(g, pts, rad, col, seg, exemplar, offen=False):
    """Stoffschlauch entlang eines Linienzugs (Aermel)."""
    pts = [np.asarray(p, float) for p in pts]; n = len(pts); rings = []
    for i, p in enumerate(pts):
        d = pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]; d /= max(np.linalg.norm(d), 1e-9)
        a = np.array([0, 1.0, 0]) if abs(d[1]) < 0.9 else np.array([1.0, 0, 0]); x = np.cross(a, d); x /= np.linalg.norm(x); y = np.cross(d, x)
        th = np.linspace(0, 2 * math.pi, seg, endpoint=False); rings.append(p + rad[i] * (np.cos(th)[:, None] * x + np.sin(th)[:, None] * y))
    if not offen:
        rings.append(np.repeat(pts[-1][None], seg, 0))
    rings.insert(0, np.repeat((pts[0] - (pts[1] - pts[0]) * 0.05)[None], seg, 0))
    I.gitter(g, np.array(rings), col, out=tuple(np.mean(pts, 0) + np.array([0, 0, 0])))


def _mantel(g, art, s, Tk, col, saum, falten, phase, fein, exemplar, farbe, fransen, hub):
    seg = (7, 14, 56)[fein]; nz = (3, 6, 26)[fein]; dk = (np.asarray(farbe) * 0.62 + (2.0 if exemplar else 0.0))
    if art == "wurf":
        # Himation: von der linken Schulter ueber den Ruecken, unter dem rechten Arm durch, vorn schraeg hinauf und wieder ueber die linke Schulter
        th = np.linspace(0, 2 * math.pi, seg, endpoint=False); links = 0.5 + 0.5 * np.cos(th - 0.5 * math.pi)                       # 1 = linke Seite (+y)
        ztop = 1.03 + (1.455 - 1.03) * links ** 0.75; zbot = np.maximum(saum + 0.08, 0.40) + 0.16 * (1 - links) + 0.03 * np.sin(2 * th + phase)
        P = np.empty((nz, seg, 3)); C = np.empty((nz - 1, seg, 3), np.float32); fa = _falten(th * 1.0 + 0.6, 5, phase + 1.0)
        for i in range(nz):
            v = i / (nz - 1); z = zbot + (ztop - zbot) * v; rx, ry, e = _rumpf(z); tt = np.clip((1.06 - z) / 0.7, 0, 1)
            w = 0.030 + 0.050 * tt ** 1.2 + 0.050 * links * (z < 1.36) * np.clip((1.40 - z) / 0.3, 0, 1) ** 0.5 * np.abs(np.sin(th)) ** 2    # linker Arm liegt darunter
            w = w + 0.5 * (0.055 + 0.05) * tt ** 1.3                                                                                # ueber dem weiter werdenden Gewand
            c, sn = np.cos(th), np.sin(th); x = (rx + w) * np.sign(c) * np.abs(c) ** (2.0 / e); y = (ry + w) * np.sign(sn) * np.abs(sn) ** (2.0 / e)
            r = 1.0 + falten * 0.75 * (0.25 + 0.75 * tt) * fa * (1 - 0.5 * v)
            oben = z > 1.405                                                                                                       # auf der Schulter liegt er auf
            P[i] = np.stack([x * r, y * r, z + 0.012 * oben], 1)
        sh = 0.82 + 0.18 * (0.5 + 0.5 * fa) ** 0.7; C[:] = (sh[None, :, None] * (np.ones(3) if exemplar else np.asarray(farbe))[None, None]) + (4.0 if exemplar else 0.0)
        if fein == 2: C[0] = dk                                                                                                    # dunkler Streifen am Saum (Kerbband/Fransen angedeutet)
        Pw = (Tk[:3, :3] @ P.reshape(-1, 3).T).T.reshape(P.shape) + Tk[:3, 3]; I.gitter(g, Pw, C, out=(0, 0, 0.9 * s))
        if fein > 0:                                                                                                               # Wulst ueber der linken Schulter
            pts = [(0.115, 0.115, 1.20), (0.085, 0.150, 1.36), (0.0, 0.165, 1.435), (-0.085, 0.150, 1.37), (-0.125, 0.125, 1.16), (-0.135, 0.115, 0.90)]
            _schlauch(g, [(Tk @ np.array([*p, 1.0]))[:3] for p in pts], [0.036 * s, 0.040 * s, 0.040 * s, 0.040 * s, 0.036 * s, 0.026 * s], col, (6, 8, 14)[fein], exemplar)
        return
    # Umhang ueber beide Schultern (vorn offen), 'schleier': ueber den Kopf gezogen
    th0 = 0.16 * math.pi; th = np.linspace(th0, 2 * math.pi - th0, seg); hinten = 0.5 - 0.5 * np.cos(th)                           # 1 = Ruecken
    zbot = np.maximum(saum + 0.10, 0.34) + 0.20 * (1 - hinten) ** 1.5 + 0.02 * np.sin(3 * th + phase); fa = _falten(th, 6, phase + 2.0)
    zs_ = np.concatenate([np.linspace(0, 1, nz, endpoint=False) ** 1.0, [1.0]])
    rows = []; kopfz = 1.475 + 0.012 + 0.104; hr = 0.104
    for v in zs_:
        z = zbot + (1.43 - zbot) * v; rx, ry, e = _rumpf(z); tt = np.clip((1.06 - z) / 0.7, 0, 1)
        arm = 0.062 * np.abs(np.sin(th)) ** 1.5 * np.clip((1.42 - z) / 0.25, 0, 1) ** 0.6 * np.clip((z - 0.70) / 0.3, 0.25, 1)       # die Arme liegen darunter
        w = 0.028 + 0.5 * 0.105 * tt ** 1.3 + 0.040 * tt + arm
        c, sn = np.cos(th), np.sin(th); x = (rx + w) * np.sign(c) * np.abs(c) ** (2.0 / e); y = (ry + w) * np.sign(sn) * np.abs(sn) ** (2.0 / e)
        r = 1.0 + falten * 0.8 * (0.2 + 0.8 * tt) * fa
        rows.append(np.stack([x * r, y * r, z + 0.0 * th], 1))
    if art == "schleier":                                                                                                          # weiter ueber den Kopf: Ringe folgen der Kopfkugel, vorn offen
        for a in np.linspace(-0.55, 1.30, (2, 4, 12)[fein]):
            rr = (hr + 0.016) * math.cos(a) if a < 1.2 else (hr + 0.016) * math.cos(a) * 0.6; zz_ = kopfz + (hr * 1.10 + 0.014) * math.sin(a)
            off = 0.22 * math.pi + 0.10 * max(0.0, a); t2 = np.linspace(off, 2 * math.pi - off, seg)
            wide = 1.0 + 0.45 * max(0.0, -a) / 0.55                                                                                # zum Hals/zur Schulter hin weiter
            rows.append(np.stack([0.012 - 0.012 + rr * wide * np.cos(t2) * 0.96, rr * wide * 1.02 * np.sin(t2), np.full(seg, zz_)], 1))
        rows.append(np.repeat(np.array([[-0.01, 0, kopfz + hr * 1.10 + 0.016]]), seg, 0))
    else:                                                                                                                          # am Hals schliessen
        t2 = np.linspace(0.30 * math.pi, 1.70 * math.pi, seg); rows.append(np.stack([0.062 * np.cos(t2), 0.070 * np.sin(t2), np.full(seg, 1.468)], 1))
    P = np.array(rows); C = np.empty((len(P) - 1, seg - 1, 3), np.float32); sh = 0.82 + 0.18 * (0.5 + 0.5 * (fa[:-1] + fa[1:]) / 2) ** 0.7
    C[:] = (sh[None, :, None] * (np.ones(3) if exemplar else np.asarray(farbe))[None, None]) + (4.0 if exemplar else 0.0)
    if fein == 2: C[0] = dk
    Pw = (Tk[:3, :3] @ P.reshape(-1, 3).T).T.reshape(P.shape) + Tk[:3, 3]; I.gitter(g, Pw, C, wrap=False, out=(0.02 * s, 0, 1.0 * s))
    if fransen and fein == 2:                                                                                                      # Quasten an den vorderen Ecken, nur angedeutet
        for j in (0, seg - 1): p = Pw[0, j]; I.limb(g, p, p - np.array([0, 0, 0.055 * s]), 0.006 * s, 0.010 * s, np.asarray(farbe) * 0.9, 5)


def _kopfputz(g, Hd, hr, s, kopf, c_haar, c_tuch, fein):
    sg = (6, 10, 26)[fein]; gr = (1.07, 1.02, 1.0)[fein]; Hd = Hd @ I.sc(gr, gr, gr)
    if kopf == "haar":                                                                   # Haarkappe, nach hinten gekippt (Stirn frei, Nacken bedeckt)
        k = Geo(); a = np.linspace(-0.05, math.pi / 2, (3, 4, 9)[fein]); k.revolve([(max(1e-4, hr * 0.99 * math.cos(x)), hr * 1.17 * math.sin(x)) for x in a], sg, c_haar)
        I.add(g, k, Hd @ I.ry(-0.50) @ I.sc(1.0, 0.95, 1.0))
    elif kopf == "tuch":                                                                 # Kopftuch: Kappe und Fall bis auf die Schultern
        k = Geo(); a = np.linspace(-0.10, math.pi / 2, (3, 5, 9)[fein]); k.revolve([(max(1e-4, hr * 1.03 * math.cos(x)), hr * 1.20 * math.sin(x)) for x in a], sg, c_tuch)
        I.add(g, k, Hd @ I.ry(-0.38) @ I.sc(1.0, 0.96, 1.0))
        t2 = np.linspace(0.36 * math.pi, 1.64 * math.pi, sg); rows = []
        for v, (r_, z_) in zip((0, 0.5, 1), ((hr * 1.04, hr * 0.10), (hr * 1.18, -hr * 1.10), (hr * 1.62, -hr * 2.35))): rows.append(np.stack([r_ * np.cos(t2) * 0.95 - 0.004, r_ * 1.05 * np.sin(t2), np.full(sg, z_)], 1))
        P = np.array(rows[::-1]); Pw = (Hd[:3, :3] @ P.reshape(-1, 3).T).T.reshape(P.shape) + Hd[:3, 3]; I.gitter(g, Pw, c_tuch, wrap=False, out=tuple(Hd[:3, 3]))
    elif kopf == "turban":                                                               # hoher gewundener Kopfbund: drei leicht gegeneinander gekippte Wuelste
        for i, (z_, r_, d_, kip) in enumerate(((0.42, 1.10, 0.36, 0.10), (0.95, 1.06, 0.36, -0.14), (1.44, 0.86, 0.34, 0.12))):
            a = np.linspace(-math.pi / 2, math.pi / 2, (4, 6, 12)[fein]); k = Geo()
            k.revolve([(hr * (r_ - 0.30 + 0.30 * math.cos(x)), hr * d_ * math.sin(x)) for x in a], sg, np.asarray(c_tuch) * (1.0 - 0.03 * i))
            I.add(g, k, Hd @ I.tr(-hr * 0.04, 0, hr * z_) @ I.rx(kip) @ I.ry(-0.10))
        I.add(g, Geo().sphere((0, 0, 0), 1.0, c_tuch, 0.0, sg, 6), Hd @ I.tr(-hr * 0.04, 0, hr * 1.66) @ I.sc(hr * 0.62, hr * 0.62, hr * 0.30))
    elif kopf == "kappe":                                                                # Leinenkappe der Priester
        k = Geo(); k.revolve(I._chaikin([(hr * 0.98, hr * 0.12), (hr * 1.05, hr * 0.50), (hr * 0.90, hr * 1.00), (hr * 0.50, hr * 1.30), (1e-4, hr * 1.38)], 2), sg, c_tuch); I.add(g, k, Hd @ I.ry(-0.12))
    elif kopf == "helm":
        k = Geo(); a = np.linspace(0.0, math.pi / 2, (3, 5, 9)[fein]); k.revolve([(max(1e-4, hr * 1.06 * math.cos(x)), hr * 1.24 * math.sin(x)) for x in a], sg, c_tuch, 0.04)
        k.revolve([(hr * 1.07, hr * 0.0), (hr * 1.24, -hr * 0.10)], sg, c_tuch, 0.04); I.add(g, k, Hd @ I.ry(-0.16))
        if fein > 0:
            for sy in (-1, 1): I.rbox(g, np.array([-0.2 * hr, sy * hr * 0.90 - 0.008, -hr * 0.7]), np.array([0.45 * hr, sy * hr * 0.90 + 0.008, 0.05 * hr]), c_tuch, 0.004) if False else None
            w = Geo()
            for sy in (-1, 1): w.box((-hr * 0.15, sy * hr * 0.88 - 0.008, -hr * 0.72), (hr * 0.45, sy * hr * 0.88 + 0.008, hr * 0.05), c_tuch, 0.04)
            I.add(g, w, Hd)


def _sitzend(g, s, sitz, c_tun, c_man, c_haut, c_haar, kopf, kopftuch, nod, turn, arme, fein, exemplar, haut, F, phase):
    """Sitzende Gestalt (auf Hocker/Boden): Rumpf, Schoss nach vorn, Stoff faellt von den Knien."""
    seg = (9, 16, 36)[fein]; th = np.linspace(0, 2 * math.pi, seg, endpoint=False); z0 = sitz / s; dz = z0 - 0.90                # Rumpf um dz versetzt
    rows = []
    for z in np.linspace(0.90, 1.475, (5, 8, 16)[fein]):
        x, y = _ring(z, th, 0.012 * (z < 1.3)); rows.append(np.stack([x, y, np.full(seg, z + dz)], 1))
    rows.insert(0, np.stack([0.9 * rows[0][:, 0], 0.9 * rows[0][:, 1], np.full(seg, z0 - 0.06)], 1))
    I.gitter(g, np.array(rows) * s, c_tun, out=(0, 0, (z0 + 0.3) * s))
    knie = min(0.40, max(0.16, z0 * 0.9 + 0.12)); kz = max(z0 + 0.02, 0.16); rows = []                                            # Schoss: Ringe in der y-z-Ebene von der Huefte zum Knie
    for v in np.linspace(0, 1, (3, 5, 9)[fein]):
        x = -0.06 + (knie + 0.06) * v; rz_ = 0.105 - 0.02 * v; ry_ = 0.185 - 0.015 * v
        rows.append(np.stack([np.full(seg, x), ry_ * np.cos(th), z0 + 0.02 + (kz - z0) * v + rz_ * np.sin(th)], 1))
    rows.append(np.stack([np.full(seg, knie + 0.07), 0.15 * np.cos(th), kz - 0.01 + 0.07 * np.sin(th)], 1))
    I.gitter(g, np.array(rows) * s, c_tun, out=(knie * 0.5 * s, 0, z0 * s))
    if kz > 0.2:                                                                                                                  # Stoff faellt von den Knien zum Boden
        rows = []
        for z in np.linspace(0.05, kz, (3, 4, 8)[fein]):
            w = 1.0 + 0.25 * (1 - z / kz); f = 1 + 0.10 * _falten(th, 6, phase) * (1 - z / kz)
            rows.append(np.stack([knie - 0.02 + 0.10 * w * np.cos(th) * f, 0.175 * w * np.sin(th) * f, np.full(seg, z)], 1))
        I.gitter(g, np.array(rows) * s, c_tun, out=(knie * s, 0, kz * 0.5 * s))
    for sy in (1, -1): I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, 8, 5), I.tr((knie + 0.10) * s, sy * 0.08 * s, 0.035 * s) @ I.sc(0.10 * s, 0.043 * s, 0.034 * s))
    Tk = I.tr(0, 0, dz * s) @ I.sc(s, s, s); hands = [None, None]
    for k, sy in enumerate((1, -1)):
        vor, beuge, ab = arme[k]; S = np.array([0.0, sy * 0.160, 1.375]); d1 = np.array([math.sin(vor), sy * math.sin(ab), -math.cos(vor) * math.cos(ab)]); d1 /= np.linalg.norm(d1)
        d2 = np.array([math.sin(vor + beuge), sy * math.sin(ab) * 0.4, -math.cos(vor + beuge)]); d2 /= np.linalg.norm(d2); E = S + d1 * 0.285; Wp = E + d2 * 0.255; Hp = Wp + d2 * 0.065
        tp = lambda p: (Tk @ np.append(p, 1.0))[:3]; hands[k] = tp(Hp); sg = (6, 10, 16)[fein]
        _schlauch(g, [tp(S), tp(S + d1 * 0.15), tp(E), tp(E + d2 * 0.07)], [0.066 * s, 0.070 * s, 0.074 * s, 0.082 * s], c_tun, sg, exemplar, offen=True)
        I.capsule(g, tp(E), tp(Wp), 0.040 * s, 0.031 * s, c_haut, sg); I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, sg, 5), I.tr(*tp(Hp)) @ I.sc(0.040 * s, 0.036 * s, 0.050 * s))
    hr = 0.104 * s; zc = 1.475 + 0.012 + 0.104
    Hd = Tk @ I.tr(0.012, 0, 1.475) @ I.rz(turn) @ I.ry(nod) @ I.tr(0, 0, zc - 1.475) @ I.sc(1 / s, 1 / s, 1 / s)
    I.capsule(g, (Tk @ np.array([0.006, 0, 1.44, 1]))[:3], (Hd @ np.array([0, 0, -hr * 0.55, 1]))[:3], 0.043 * s, 0.040 * s, c_haut, 8)
    hs = (8, 12, 24)[fein]; I.add(g, Geo().sphere((0, 0, 0), 1.0, c_haut, 0.0, hs, max(5, hs * 2 // 3)), Hd @ I.sc(hr * 0.93, hr * 0.88, hr * 1.10))
    _kopfputz(g, Hd, hr, s, kopf, c_haar, F(kopftuch if kopftuch is not None else NATUR[4], "f"), fein)
    g.head = (Hd @ np.array([0, 0, 0, 1.0]))[:3]; g.hr = hr; g.kopf = (Hd @ np.array([0, 0, hr * 1.15, 1.0]))[:3]; g.hand = hands; g.hands = hands; g.teile = dict(kopf=g.kopf)
    return g


# ---------------------------------------------------------------------------------------------------------------- Rollen
def pilger(i, kind=False, fein=2, **kw):
    """Pilger Nr. i, feste aber verschiedene Tracht. Jeder dritte eine Frau (knoechellang, farbig, Haar bedeckt)."""
    rng = np.random.default_rng(1000 + i); frau = i % 3 == 2; ph = float(rng.uniform(0, 6)); haut = HAUT[int(rng.integers(len(HAUT)))]
    if kind:
        return gestalt(h=float(rng.uniform(1.05, 1.32)), art="tunika", tunika=NATUR[int(rng.integers(len(NATUR)))], saum=0.36, haut=haut, haar=HAAR[int(rng.integers(3))], guertel=(0.40, 0.28, 0.18),
                       phase=ph, fein=fein, falten=0.10, n_falten=6, **kw)
    if frau:
        return gestalt(h=float(rng.uniform(1.52, 1.63)), art="schleier" if rng.random() < 0.65 else "tunika", tunika=FARBEN[int(rng.integers(len(FARBEN)))], mantel=(NATUR + FARBEN[2:4])[int(rng.integers(len(NATUR) + 2))],
                       saum=0.05, haut=haut, haar=HAAR[int(rng.integers(3))], kopf="tuch", kopftuch=NATUR[int(rng.integers(len(NATUR)))], guertel=(0.42, 0.30, 0.20), phase=ph, fein=fein, n_falten=8, **kw)
    art = ("wurf", "umhang", "tunika", "schleier")[int(rng.choice(4, p=[0.40, 0.25, 0.25, 0.10]))]
    return gestalt(h=float(rng.uniform(1.62, 1.78)), art=art, tunika=NATUR[int(rng.integers(len(NATUR)))], mantel=(NATUR[1:] + FARBEN[1:4] + ((0.42, 0.34, 0.27),))[int(rng.integers(len(NATUR) + 3))],
                   saum=float(rng.uniform(0.20, 0.28)), haut=haut, haar=HAAR[int(rng.integers(len(HAAR)))], clavi=CLAVI[int(rng.integers(len(CLAVI)))] if rng.random() < 0.8 else None,
                   guertel=(0.40, 0.28, 0.18), phase=ph, fein=fein, **kw)


def priester(levit=False, fein=2, **kw):
    """Priester im Dienst: knoechellanges weisses Leinen, enge Aermel, gewirkter Guertel (Blau/Purpur/Scharlach – hier ein Purpurton), Kappe.
    levit=True: schlicht weiss, ohne farbigen Guertel (Tracht der Leviten nicht ueberliefert – ANNAHME)."""
    kw.setdefault("phase", 1.3)
    return gestalt(h=1.72, art="tunika", tunika=WEISS, saum=0.06, aermel="eng", kopf="kappe", kopftuch=WEISS, guertel=WEISS if levit else None, schaerpe=None if levit else (0.42, 0.20, 0.42), fein=fein, n_falten=8, **kw)


def kaiphas(fein=2, **kw):
    """Kaiphas ausserhalb des Dienstes (allgemeine Gestalt, kein Portraet): feines weisses Leinen bis zum Knoechel, weisser Mantel ueber den Schultern,
    hoher Kopfbund, indigoblaue Schaerpe. Kopfbund und Schaerpe sind ANNAHME (Gestaltung, damit man ihn wiederfindet)."""
    kw.setdefault("phase", 2.2); kw.setdefault("art", "umhang")
    return gestalt(h=1.80, tunika=(0.97, 0.955, 0.92), mantel=(0.93, 0.91, 0.86), saum=0.05, aermel="eng", kopf="turban", kopftuch=(0.96, 0.945, 0.91), schaerpe=(0.20, 0.25, 0.47),
                   haut=HAUT[1], fein=fein, n_falten=8, falten=0.14, **kw)


def soldat(fein=2, speer=True, schild=True, **kw):
    """Soldat der Hilfstruppen (allgemeines Modell): naturweisse Tunika bis ueber das Knie, Kettenhemd (glatt grau), Bronzehelm, flacher
    Ovalschild (Leder, braun), Lanze. Keine Legionaersruestung, keine Kaiserbilder."""
    kw.setdefault("arme", ((0.20, 1.05, 0.10), (0.10, 0.30, 0.12))); kw.setdefault("phase", 0.7)
    eisen = (0.50, 0.51, 0.54); bronze = (0.72, 0.54, 0.26); leder = (0.50, 0.33, 0.20)
    g = gestalt(h=1.74, art="tunika", tunika=(0.86, 0.82, 0.72), saum=0.52, kopf="helm", kopftuch=bronze, guertel=(0.30, 0.20, 0.12), falten=0.07, n_falten=9, fein=fein, weit=0.6, **kw)
    s = 1.74 / 1.72; seg = (9, 18, 40)[fein]; th = np.linspace(0, 2 * math.pi, seg, endpoint=False); rows = []                     # Kettenhemd: glatte Huelle von der Hueftmitte bis zum Hals
    for z in np.concatenate([np.linspace(0.74, 1.40, (4, 7, 14)[fein]), [1.445, 1.47]]):
        x, y = _ring(z, th, 0.020 + 0.012 * (z < 1.0)); rows.append(np.stack([x, y, np.full(seg, z)], 1))
    I.gitter(g, np.array(rows) * s, eisen, out=(0, 0, 1.1 * s))
    for sy in (1, -1):
        _schlauch(g, [np.array([0, sy * 0.160, 1.375]) * s, np.array([0.01, sy * 0.185, 1.27]) * s, np.array([0.02, sy * 0.195, 1.17]) * s], [0.070 * s, 0.074 * s, 0.078 * s], eisen, (6, 10, 16)[fein], False, offen=True)
    Lh, Rh = np.asarray(g.hand[0]), np.asarray(g.hand[1])
    if schild:
        a = np.linspace(0, 2 * math.pi, 29); c0 = np.array([Lh[0] + 0.07, Lh[1] + 0.02, Lh[2] + 0.02]); sg = Geo()      # flacher Ovalschild vor dem linken Arm, Flaeche nach vorn
        rim = [c0 + np.array([0.0, 0.29 * math.cos(t), 0.55 * math.sin(t)]) for t in a]
        for dx, col in ((0.0, tuple(c * 0.8 for c in leder)), (0.03, leder)): sg.tris([[c0 + (dx, 0, 0), rim[i] + (dx, 0, 0), rim[i + 1] + (dx, 0, 0)] for i in range(28)], col)
        sg.quads([[rim[i], rim[i + 1], rim[i + 1] + (0.03, 0, 0), rim[i] + (0.03, 0, 0)] for i in range(28)], bronze); sg.sphere(tuple(c0 + (0.045, 0, 0)), 0.07, bronze, 0.05, 10, 6); I.add(g, sg)
    if speer:
        I.limb(g, (Rh[0], Rh[1], 0.02), (Rh[0], Rh[1], 2.10 * s), 0.015, 0.013, (0.44, 0.31, 0.19), 6); I.limb(g, (Rh[0], Rh[1], 2.10 * s), (Rh[0], Rh[1], 2.38 * s), 0.024, 0.003, (0.66, 0.67, 0.70), 6)
    return g


# Die Menge: wenige Typen in drei Feinheiten; Farben kommen je Exemplar (Tunika) und aus der Palette im Shader (Mantel)
MENGE_TYPEN = ("wurf", "umhang", "tunika", "schleier_m", "frau", "frau2", "kind")


def menge_netz(typ, fein):
    kw = dict(fein=fein, exemplar=True, phase={"wurf": 0.4, "umhang": 1.7, "tunika": 2.9, "schleier_m": 3.6, "frau": 4.4, "frau2": 5.2, "kind": 0.9}[typ])
    if typ == "wurf": return gestalt(art="wurf", saum=0.24, clavi=CLAVI[0], **kw)
    if typ == "umhang": return gestalt(art="umhang", saum=0.22, clavi=CLAVI[2], **kw)
    if typ == "tunika": return gestalt(art="tunika", saum=0.25, clavi=CLAVI[1], guertel=(0.40, 0.28, 0.18), **kw)
    if typ == "schleier_m": return gestalt(art="schleier", saum=0.24, **kw)
    if typ == "frau": return gestalt(h=1.72 * 0.93, art="schleier", saum=0.05, n_falten=8, **kw)
    if typ == "frau2": return gestalt(h=1.72 * 0.93, art="tunika", saum=0.05, kopf="tuch", guertel=(0.42, 0.30, 0.20), n_falten=8, **kw)
    return gestalt(h=1.72, art="tunika", saum=0.40, guertel=(0.40, 0.28, 0.18), falten=0.10, n_falten=6, **kw)                     # Kind: Exemplargroesse 0,62-0,78


if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import hof2 as H
    from PIL import Image
    R = Renderer(); R.env.update(H.TAG); g = Geo(); g.box((-30, -30, -0.2), (30, 30, 0.0), (0.80, 0.76, 0.68)); boden = R.mesh(g); g = Geo()
    fs = [kaiphas(nod=-0.15, turn=0.3), priester(), priester(levit=True), soldat(), pilger(1), pilger(2), pilger(3), pilger(4), pilger(5), pilger(7, walk=0.15), pilger(8, walk=0.4), pilger(6, kind=True),
          pilger(10, walk=0.65), pilger(11), pilger(13, sitz=0.42), pilger(16, sitz=0.1), kaiphas(art="tunika")]
    for i, f in enumerate(fs): I.put(g, f, 0.3 * math.sin(i), (i - len(fs) / 2) * 0.85, 0, math.pi + 0.5 * math.sin(i * 2.1) + (0.9 if i > 8 else 0))
    ex = []
    for fein in (0, 1):
        for j, t in enumerate(MENGE_TYPEN): ex.append(R.mesh(menge_netz(t, fein), np.array([(3.0 + fein * 1.5 + 0.9 * k, (j - 3) * 0.9, 0, 0.7 if t == "kind" else 1.0, *(FARBEN + NATUR)[(j * 3 + k) % 12], math.pi + 0.4 * k) for k in range(3)], np.float32)))
    m = R.mesh(g); print("Dreiecke je Figur (nah):", len(kaiphas().data()) // 3, len(pilger(1).data()) // 3, "mittel:", len(menge_netz("wurf", 1).data()) // 3, "fern:", len(menge_netz("wurf", 0).data()) // 3)
    R.sonne([m] + ex, (0, 0, 1), 9.0, size=4096, soft=0.06, stufe=1); R.look.update(belichtung=0.55)
    ims = []
    for eye, ziel, fov in (((-7.0, 2.5, 1.6), (0, -2.0, 0.95), 40), ((-4.0, -6.0, 1.5), (0, -5.3, 0.95), 34), ((10.5, 1.0, 1.5), (4, 0.0, 0.9), 34), ((-4.0, 6.3, 1.5), (0.3, 4.6, 0.9), 34), ((5.0, -5.0, 1.6), (0.3, -1.5, 0.9), 34), ((-3.2, 0.5, 1.5), (0.3, 1.2, 0.9), 34)):
        cam = H.cam_von(eye, ziel, fov); R.time = 3.0; R.begin(cam, fog=0.0012); R.draw(boden); R.draw(m); [R.draw(e, sway=1.0) for e in ex]; ims.append(Image.fromarray(R.end(None, bloom=0.22, thr=1.5, vig=0.3)))
    sh = Image.new("RGB", (1920, 1620))
    for i, im in enumerate(ims): sh.paste(im.resize((960, 540), Image.LANCZOS), (i % 2 * 960, i // 2 * 540))
    sh.save(sys.argv[1] if len(sys.argv) > 1 else "gestalt.jpg", quality=92)
