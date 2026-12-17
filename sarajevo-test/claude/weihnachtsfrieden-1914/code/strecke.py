"""Runde 12 (Nutzer, A6 und 3:42/4:11/4:50): Kleinigkeiten am Bahnweg Oktober 1914 fuer f_fahrt – statische Netze je Ort, einmal gebaut.

Rhein bei Ruedesheim (Morgen): Weinlese an den Haengen ueber dem Ort (Leserinnen, Alte und Kinder gebueckt zwischen den Rebzeilen, Kiepen, Bütten,
  ein Fasswagen auf der Uferstrasse), Bahnschutz-Posten des Landsturms mit Schilderhaus am Gleis, Bahnwaerterhaus mit Schranke.
Vor Aachen (Tag, bedeckt): Kartoffel- und Rübenernte (gebueckte Leute, Saecke, Koerbe, Pferdewagen), Kartoffelfeuer mit Rauch, Bahnuebergang mit
  Waerterhaus, Schranke und Posten.
Belgien (Nacht): Biwak am Kanal – Lagerfeuer mit sitzenden Soldaten, Gewehrpyramide, Posten; Pferde am Strick.
Loewen (Nacht): Fluechtlinge mit Handkarren auf der Strasse vor den Ruinen, Doppelposten mit Laterne, Feldgraeber mit Holzkreuzen am Strassenrand.

QUELLENLAGE / ANNAHMEN (Sinnbilder, keine belegten Einzelheiten dieser Fahrt):
- Weinlese im Rheingau 1914 lief ab Mitte Oktober; weil die Maenner eingezogen waren, lasen vor allem Frauen, Alte und Kinder – allgemein belegt,
  fuer genau diesen Hang und Tag ANGENOMMEN. Rebstoecke als niedrige Buesche (Einzelpfaehle waeren zu fein und flimmerten).
- Bahnschutz durch Landsturm an Bruecken und Strecken ab August 1914 allgemein belegt; Posten, Schilderhaus, Waerterhaus hier ANGENOMMEN.
- Kartoffel-/Ruebenernte im Oktober und Kartoffelfeuer: ortsueblich, ANGENOMMEN.
- Biwak, Fluechtlinge, Feldgraeber in Belgien Oktober 1914: allgemein belegt (Graeber seit den Kaempfen im August), Lage und Zahl ANGENOMMEN.
"""
import math
import numpy as np
import drei, innen as I, lechfeld as LF
from drei import Geo

ZIVIL = [np.array(c) for c in ((0.30, 0.27, 0.24), (0.42, 0.36, 0.28), (0.24, 0.25, 0.30), (0.50, 0.44, 0.36), (0.36, 0.30, 0.34), (0.28, 0.30, 0.24))]
ROCK = [np.array(c) for c in ((0.18, 0.16, 0.15), (0.26, 0.22, 0.20), (0.20, 0.20, 0.25), (0.30, 0.24, 0.18))]
TUCH = [np.array(c) for c in ((0.62, 0.58, 0.50), (0.40, 0.30, 0.26), (0.26, 0.26, 0.32), (0.72, 0.68, 0.60))]
HOLZ = (0.36, 0.26, 0.16); DUNKELHOLZ = (0.22, 0.16, 0.11); KORB = (0.52, 0.40, 0.24)
LANDSTURM = np.array((0.24, 0.27, 0.33))                     # Landsturm 1914 oft noch in dunkelblauen alten Roecken (ANGENOMMEN fuer den Posten)


def leute(r, frau=None, kind=False, col=None):
    """Zivilist (Blick +x) aus der Mengenfigur: Frauen mit Rock und Kopftuch, Maenner mit Muetze."""
    frau = (r.random() < 0.6) if frau is None else frau
    c = ZIVIL[int(r.integers(len(ZIVIL)))] * r.uniform(0.85, 1.1) if col is None else np.asarray(col, float)
    if frau: f = LF.mann(None, col=c, gepaeck=False, gewehr=False, hut=tuple(TUCH[int(r.integers(len(TUCH)))]), hose=ROCK[int(r.integers(len(ROCK)))])
    else: f = LF.mann(None, col=c, gepaeck=False, gewehr=False, hut=tuple(np.array((0.22, 0.21, 0.20)) * r.uniform(0.8, 1.2)))
    if kind: g = Geo(); I.add(g, f, I.sc(0.72, 0.72, 0.72)); return g
    return f

def gebueckt(g, f, x, y, z, ang, tief=0.55):
    """Figur f um die Fuesse nach vorn neigen (lesen, hacken, auflesen) und aufstellen."""
    I.add(g, f, I.tr(x, y, z) @ I.rz(ang) @ I.ry(tief))

def kiepe(g, x, y, z, ang):
    """Rueckenkorb (Lesekiepe) auf dem Ruecken einer stehenden Figur bei (x, y, z)."""
    k = Geo(); k.revolve([(0.13, 0.0), (0.22, 0.62), (0.20, 0.64)], 10, KORB); I.add(g, k, I.tr(x, y, z) @ I.rz(ang) @ I.tr(-0.26, 0.0, 0.80) @ I.ry(-0.12))

def buette(g, x, y, z, r_=0.34, h=0.62, col=HOLZ, voll=None):
    g.revolve([(r_ * 0.86, 0.0), (r_, h), (r_ * 0.94, h)], 12, col, 0.0, (x, y, z))
    g.revolve([(r_ * 1.01, h * 0.25), (r_ * 1.03, h * 0.30), (r_ * 1.01, h * 0.35)], 12, (0.15, 0.15, 0.16), 0.0, (x, y, z))
    if voll is not None: g.revolve([(r_ * 0.92, h - 0.06), (r_ * 0.4, h + 0.06), (0.0, h + 0.08)], 12, voll, 0.0, (x, y, z))

def fass(g, x, y, z, ang, L=1.1, R_=0.36):
    """Liegendes Fass (Achse in Blickrichtung ang)."""
    f = Geo(); f.revolve([(R_ * 0.85, -L / 2), (R_, 0.0), (R_ * 0.85, L / 2)], 12, (0.42, 0.30, 0.18)); f.revolve([(R_ * 0.87, -L * 0.36), (R_ * 0.97, -L * 0.30), (R_ * 0.87, -L * 0.24)], 12, (0.14, 0.14, 0.15))
    I.add(g, f, I.tr(x, y, z + R_) @ I.rz(ang) @ I.ry(math.pi / 2))

def schilderhaus(g, x, y, z, ang):
    s = Geo(); s.box((-0.55, -0.55, 0.0), (0.55, 0.55, 2.25), (0.80, 0.78, 0.72)); s.box((0.50, -0.38, 0.12), (0.57, 0.38, 2.0), (0.12, 0.11, 0.10))
    for k in range(5): s.box((-0.57, -0.57, 0.15 + k * 0.42), (0.57, 0.57, 0.33 + k * 0.42), (0.14, 0.13, 0.13))            # schwarz-weiss gestreift (preussisch), breite Streifen
    s.quads([[(-0.70, -0.70, 2.25), (0.70, -0.70, 2.25), (0.0, 0.0, 2.80), (0.0, 0.0, 2.80)]], (0.30, 0.22, 0.18)); s.quads([[(0.70, -0.70, 2.25), (0.70, 0.70, 2.25), (0.0, 0.0, 2.80), (0.0, 0.0, 2.80)]], (0.30, 0.22, 0.18))
    s.quads([[(0.70, 0.70, 2.25), (-0.70, 0.70, 2.25), (0.0, 0.0, 2.80), (0.0, 0.0, 2.80)]], (0.30, 0.22, 0.18)); s.quads([[(-0.70, 0.70, 2.25), (-0.70, -0.70, 2.25), (0.0, 0.0, 2.80), (0.0, 0.0, 2.80)]], (0.30, 0.22, 0.18))
    I.add(g, s, I.place(x, y, z, ang))

def posten(g, x, y, z, ang, col=LANDSTURM, laterne=False):
    """Stehender Posten mit geschultertem Gewehr (Mengenfigur), Armbinde hell."""
    f = LF.mann(None, col=col, gepaeck=False, gewehr=True); I.add(g, f, I.place(x, y, z, ang))
    I.limb(g, (x - 0.05 * math.sin(ang) * 0, y + 0.19 * math.cos(ang), z + 1.22), (x, y + 0.19 * math.cos(ang), z + 1.32), 0.055, 0.055, (0.86, 0.84, 0.76), 6)
    if laterne: c = (x + 0.30 * math.cos(ang) - 0.28 * math.sin(ang), y + 0.30 * math.sin(ang) + 0.28 * math.cos(ang), z + 0.78); g.box((c[0] - 0.07, c[1] - 0.07, c[2]), (c[0] + 0.07, c[1] + 0.07, c[2] + 0.18), (0.15, 0.14, 0.12))

def schranke(g, x, y, z, ang, L=7.0):
    """Bahnschranke (offen, Baum schraeg hoch), rot-weiss in breiten Feldern, Pfosten mit Gegengewicht."""
    s = Geo(); s.box((-0.15, -0.15, 0.0), (0.15, 0.15, 1.1), (0.30, 0.28, 0.26)); s.box((-0.7, -0.18, 0.95), (-0.2, 0.18, 1.25), (0.20, 0.20, 0.21))
    n = 6
    for k in range(n):
        u0, u1 = k / n * L, (k + 1) / n * L; col = (0.78, 0.16, 0.12) if k % 2 == 0 else (0.88, 0.86, 0.80)
        b = Geo(); b.box((u0, -0.07, -0.07), (u1, 0.07, 0.07), col); I.add(s, b, I.tr(0, 0, 1.1) @ I.ry(-math.radians(62.0)))
    I.add(g, s, I.place(x, y, z, ang))

def waerterhaus(g, x, y, z, ang, col=(0.66, 0.42, 0.32)):
    """Kleines Bahnwaerterhaus aus Ziegeln mit Satteldach, Tuer und zwei Fenstern (Seite -y zum Gleis)."""
    h = Geo(); w, d, hh = 6.0, 4.6, 3.0; h.box((-w / 2, -d / 2, 0.0), (w / 2, d / 2, hh), col)
    rf = (0.30, 0.20, 0.17); h.quads([[(-w / 2 - 0.3, -d / 2 - 0.4, hh), (w / 2 + 0.3, -d / 2 - 0.4, hh), (w / 2 + 0.3, 0.0, hh + 1.8), (-w / 2 - 0.3, 0.0, hh + 1.8)], [(-w / 2 - 0.3, 0.0, hh + 1.8), (w / 2 + 0.3, 0.0, hh + 1.8), (w / 2 + 0.3, d / 2 + 0.4, hh), (-w / 2 - 0.3, d / 2 + 0.4, hh)]], rf)
    h.tris([[(w / 2, -d / 2, hh), (w / 2, d / 2, hh), (w / 2, 0.0, hh + 1.8)], [(-w / 2, d / 2, hh), (-w / 2, -d / 2, hh), (-w / 2, 0.0, hh + 1.8)]], col)
    h.box((-0.5, -d / 2 - 0.05, 0.0), (0.5, -d / 2 + 0.02, 2.05), (0.24, 0.17, 0.11))
    for xf in (-1.9, 1.9): h.box((xf - 0.45, -d / 2 - 0.05, 1.0), (xf + 0.45, -d / 2 + 0.02, 2.1), (0.10, 0.11, 0.13)); h.box((xf - 0.55, -d / 2 - 0.09, 0.92), (xf + 0.55, -d / 2 - 0.02, 1.0), (0.80, 0.78, 0.72))
    h.box((1.6, 0.6, hh + 0.6), (2.1, 1.1, hh + 2.1), (0.50, 0.30, 0.24))
    h.box((w / 2 + 0.1, -1.4, 0.0), (w / 2 + 1.9, 1.4, 1.1), (0.40, 0.36, 0.30))                                                # Holzstapel/Schuppen
    I.add(g, h, I.place(x, y, z, ang))

def kreuzgrab(g, x, y, z, ang, helm=True, r=None):
    """Feldgrab: Erdhuegel mit Holzkreuz, auf dem Kreuz der Helm (Brauch belegt; hier Sinnbild)."""
    b = Geo(); b.sphere((0, 0, 0), 1.0, (0.24, 0.21, 0.16), 0.0, 8, 4); I.add(g, b, I.place(x, y, z, ang) @ I.sc(1.0, 0.45, 0.22))
    c = Geo(); c.box((-0.05, -0.05, 0.0), (0.05, 0.05, 1.15), (0.62, 0.55, 0.42)); c.box((-0.05, -0.30, 0.74), (0.05, 0.30, 0.84), (0.62, 0.55, 0.42))
    if helm:
        import gefecht; I.add(c, gefecht.pickelhaube(0.105), I.tr(0.0, 0.0, 1.10))
    I.add(g, c, I.place(x + 0.95 * math.cos(ang), y + 0.95 * math.sin(ang), z, ang + math.pi / 2))

def feuerstelle(g, x, y, z):
    """Holzscheite im Kreis mit Steinen (die Glut zeichnet glut())."""
    for k in range(7): a = k * 0.9; g.box((x + 0.45 * math.cos(a) - 0.1, y + 0.45 * math.sin(a) - 0.1, z), (x + 0.45 * math.cos(a) + 0.1, y + 0.45 * math.sin(a) + 0.1, z + 0.14), (0.34, 0.33, 0.31))
    for k in range(4): a = k * 0.8 + 0.3; I.limb(g, (x - 0.5 * math.cos(a), y - 0.5 * math.sin(a), z + 0.06), (x + 0.5 * math.cos(a), y + 0.5 * math.sin(a), z + 0.18), 0.06, 0.06, (0.14, 0.10, 0.08), 5)

def pyramide(g, x, y, z):
    """Gewehrpyramide: drei Gewehre gegeneinander gestellt (Laeufe 5 cm stark, damit nichts flimmert)."""
    for k in range(3):
        a = k * 2.094; I.limb(g, (x + 0.42 * math.cos(a), y + 0.42 * math.sin(a), z), (x, y, z + 1.30), 0.05, 0.03, (0.30, 0.22, 0.14), 5)

def lagerfeuer(g, r, x, y, z, n=5, col=None):
    """Biwak: Feuer, n sitzende Soldaten im Kreis (zum Feuer gewandt), Gewehrpyramide, ein Kochgeschirr ueber dem Feuer."""
    col = LF.FG if col is None else col; feuerstelle(g, x, y, z)
    for k in range(n):
        a = k * 2 * math.pi / n + r.uniform(-0.2, 0.2); px, py = x + 1.55 * math.cos(a), y + 1.55 * math.sin(a)
        f = LF.mann(None, col=np.asarray(col) * r.uniform(0.9, 1.08), gepaeck=False, gewehr=False, sitz=True); I.add(g, f, I.place(px, py, z, a + math.pi))
    pyramide(g, x + 3.1, y + 0.8, z)
    for sd in (-1, 1): I.limb(g, (x + sd * 0.7, y, z), (x + sd * 0.7, y, z + 0.9), 0.04, 0.04, DUNKELHOLZ, 4)
    I.limb(g, (x - 0.75, y, z + 0.88), (x + 0.75, y, z + 0.88), 0.03, 0.03, DUNKELHOLZ, 4); g.revolve([(0.12, 0.45), (0.13, 0.70), (0.0, 0.70)], 8, (0.20, 0.20, 0.21), 0.0, (x, y, z))

def glut_geo(P):
    """Leuchtende Glut (unbeleuchtet zu zeichnen) fuer die Feuerstellen P."""
    g = Geo()
    for (x, y, z) in P:
        g.sphere((x, y, z + 0.16), 0.36, (1.0, 0.55, 0.16), 0.0, 8, 5); g.sphere((x, y, z + 0.40), 0.20, (1.0, 0.78, 0.36), 0.0, 6, 4)
    return g

def handkarren(g, x, y, z, ang, r):
    """Fluechtlingskarren: zwei Raeder, Kasten mit Bettzeug, Bündeln und einem Stuhl."""
    w = Geo(); w.box((-0.9, -0.55, 0.55), (0.9, 0.55, 0.62), HOLZ)
    for sd in (-1, 1): w.box((-0.9, sd * 0.55 - 0.03, 0.62), (0.9, sd * 0.55 + 0.03, 0.92), HOLZ); LF.rad(w, 0.0, sd * 0.66, 0.55)
    I.limb(w, (0.9, -0.4, 0.62), (2.0, -0.4, 0.85), 0.03, 0.03, HOLZ, 4); I.limb(w, (0.9, 0.4, 0.62), (2.0, 0.4, 0.85), 0.03, 0.03, HOLZ, 4)
    for k in range(4): w.sphere((-0.6 + k * 0.4, r.uniform(-0.25, 0.25), 0.95), r.uniform(0.25, 0.34), tuple(TUCH[int(r.integers(len(TUCH)))] * r.uniform(0.8, 1.1)), 0.0, 8, 5)
    w.box((-0.85, -0.45, 0.92), (-0.25, 0.45, 1.15), (0.78, 0.76, 0.70))                                                          # Bettzeug
    I.add(g, w, I.place(x, y, z, ang))


# ================================================================================ je Ort
def rhein(H, r=None):
    """Rheintal (Koordinaten wie reise._rhein: Bahn y = 0 laengs x, Uferstrasse y 6–10, Ort y 18–42, Weinberge ab y 46 auf H(x, y))."""
    r = np.random.default_rng(1410) if r is None else r; g = Geo(); feuer = []
    # Weinlese: sechs Lesetrupps am Hang ueber dem Ort, jeder mit Rebzeilen (niedrige Buesche laengs der Hoehenlinie), Leserinnen, Kiepentraeger, Buetten
    for (gx, gy) in ((120.0, 66.0), (178.0, 58.0), (236.0, 72.0), (292.0, 61.0), (60.0, 78.0), (330.0, 84.0)):
        for row in range(4):                                                                                           # Rebzeilen: Herbstlaub in den Farben des Hangs, Zeilen ungleich lang (kein Teppich)
            yy = gy + row * 2.6; ka, kb = int(r.integers(0, 6)), int(r.integers(19, 26))
            for k in range(ka, kb):
                xx = gx - 22.0 + k * 1.7 + r.uniform(-0.3, 0.3); zz = float(H(xx, yy)); kf = r.uniform(0.9, 1.1)
                c = np.array(((0.50, 0.46, 0.22), (0.56, 0.44, 0.20), (0.50, 0.36, 0.18), (0.44, 0.44, 0.22)))[int(r.integers(4))] * kf; b = Geo(); b.sphere((0, 0, 0), 1.0, c, 0.0, 6, 4); I.add(g, b, I.tr(xx, yy, zz + 0.35) @ I.sc(0.70, 0.45, 0.45))
        for k in range(int(r.integers(5, 8))):
            xx, yy = gx + r.uniform(-18, 18), gy + 1.3 + 2.6 * int(r.integers(0, 4)); zz = float(H(xx, yy)); kind = r.random() < 0.18
            gebueckt(g, leute(r, frau=r.random() < 0.75, kind=kind), xx, yy, zz, r.choice([0.0, math.pi]) + r.uniform(-0.4, 0.4), r.uniform(0.35, 0.75))
            if r.random() < 0.5: buette(g, xx + 0.7, yy + 0.3, zz, 0.17, 0.26, KORB, voll=(0.28, 0.14, 0.20))               # Lesekuebel mit blauen Trauben
        for k in range(2):                                                                                             # Kiepentraeger auf dem Weg hinab
            xx, yy = gx + r.uniform(-24, 24), gy - 3.0 - k * 2.0; zz = float(H(xx, yy)); a = -math.pi / 2 + r.uniform(-0.3, 0.3)
            I.add(g, leute(r, frau=False), I.place(xx, yy, zz, a)); kiepe(g, xx, yy, zz, a)
        xx, yy = gx + r.uniform(-6, 6), gy - 4.5; zz = float(H(xx, yy)); buette(g, xx, yy, zz, 0.40, 0.75, HOLZ, voll=(0.30, 0.15, 0.22)); buette(g, xx + 1.1, yy + 0.2, zz, 0.40, 0.75, HOLZ)
    # Fasswagen mit Pferd auf der Uferstrasse und ein zweiter, der am Ortsrand steht
    for (wx, ang) in ((128.0, math.pi), (262.0, 0.0)):
        LF.wagen(g, wx, 8.0, ang, r, last="leer", pferde=1)
        for k in range(3): fass(g, wx + math.cos(ang) * (-1.4 + k * 0.85), 8.0 + math.sin(ang) * (-1.4 + k * 0.85), 0.94, ang + math.pi / 2, 0.8, 0.30)
        I.add(g, leute(r, frau=False), I.place(wx + math.cos(ang) * 4.6 + 1.0, 8.0 + 0.9, 0.0, ang))
    for k in range(9):                                                                                                 # Leute auf der Uferstrasse (Leserinnen mit Kiepen, Alte, Kinder)
        xx = 70.0 + k * 31.0 + r.uniform(-6, 6); yy = 7.0 + r.uniform(0, 2.5); a = r.choice([0.0, math.pi])
        I.add(g, leute(r, kind=r.random() < 0.25), I.place(xx, yy, 0.0, a))
        if r.random() < 0.5: kiepe(g, xx, yy, 0.0, a)
    # Bahnschutz: Landsturm-Posten mit Schilderhaus zwischen Gleis und Strasse; Bahnwaerterhaus mit Schranke am Weg in den Ort
    for xs in (88.0, 214.0, 318.0): schilderhaus(g, xs, 3.6, 0.0, math.pi / 2); posten(g, xs + 1.6, 3.2, 0.0, -math.pi / 2 + 0.25)
    waerterhaus(g, 170.0, 13.4, 0.0, 0.0); schranke(g, 176.0, 4.2, 0.0, math.pi / 2, 6.0); schranke(g, 184.0, -4.2, 0.0, -math.pi / 2, 6.0)
    for xs in np.arange(-880.0, 900.0, 55.0):                                                                         # Telegrafenmasten durchgehend (vorher nur 110–345 m)
        if 100.0 < xs < 350.0: continue
        I.limb(g, (xs, 4.0, 0.0), (xs, 4.0, 7.5), 0.14, 0.10, (0.30, 0.22, 0.14), 6); g.box((xs - 0.9, 3.92, 6.7), (xs + 0.9, 4.08, 6.9), (0.30, 0.22, 0.14))
    return g, feuer

def aachen(r=None):
    """Vor Aachen: Felder beiderseits der Bahn (y = 0 und YG = -5,6; Telegrafenmasten y = 6; Feldweg y = -19)."""
    r = np.random.default_rng(1411) if r is None else r; g = Geo(); feuer = []
    for (gx, gy) in ((70.0, 34.0), (190.0, -46.0), (300.0, 58.0), (420.0, -38.0), (-60.0, 44.0), (540.0, 72.0), (150.0, 96.0)):
        for k in range(int(r.integers(5, 9))):                                                                           # Leser in einer lockeren Reihe, gebueckt
            xx, yy = gx + k * 2.2 + r.uniform(-0.6, 0.6), gy + r.uniform(-1.5, 1.5)
            gebueckt(g, leute(r, kind=r.random() < 0.2), xx, yy, 0.0, math.pi / 2 * np.sign(gy) + r.uniform(-0.5, 0.5), r.uniform(0.45, 0.85))
            if r.random() < 0.6: buette(g, xx + 0.5, yy - 0.5 * np.sign(gy), 0.0, 0.26, 0.30, KORB, voll=(0.55, 0.45, 0.30))
        for k in range(int(r.integers(4, 8))):                                                                           # volle Saecke in einer Reihe
            sx = gx - 3.0 + k * 1.6; s = Geo(); s.sphere((0, 0, 0), 1.0, (0.64, 0.58, 0.44), 0.0, 8, 5); I.add(g, s, I.tr(sx, gy + 4.0 * np.sign(gy), 0.42) @ I.sc(0.32, 0.30, 0.45))
        if r.random() < 0.7: LF.wagen(g, gx - 8.0, gy + 7.0 * np.sign(gy), r.uniform(-0.4, 0.4), r, last="kisten", pferde=2)
        fx, fy = gx + 14.0, gy + 3.0 * np.sign(gy); feuerstelle(g, fx, fy, 0.0); feuer.append((fx, fy, 0.0))            # Kartoffelfeuer (Kraut wird verbrannt)
        if r.random() < 0.5: I.add(g, leute(r, kind=True), I.place(fx + 1.0, fy + 0.6, 0.0, math.pi))
    # Bahnuebergang mit Waerterhaus, Schranken und Landsturm-Posten; Fuhrwerk wartet
    waerterhaus(g, 236.0, 13.0, 0.0, 0.0); schranke(g, 230.0, 4.6, 0.0, math.pi / 2, 6.5); schranke(g, 242.0, -10.0, 0.0, -math.pi / 2, 6.5)
    for k in range(int(220 / 2.5)):                                                                                    # Feldweg quer ueber die Bahn (8 cm ueber dem Boden, nicht unter dem Schotterband)
        yk = -60.0 + k * 2.5
        if not -12.5 < yk < 6.5: g.box((228.0, yk - 1.25, 0.0), (233.0, yk + 1.25, 0.08), (0.50, 0.45, 0.36))
    schilderhaus(g, 226.0, 7.4, 0.0, 0.0); posten(g, 225.0, 5.6, 0.0, 0.4); posten(g, 239.5, -9.0, 0.0, math.pi - 0.3)
    LF.wagen(g, 230.5, 26.0, -math.pi / 2, r, last="plane", pferde=2)
    # Pfluggespann im Stoppelfeld und ein Schaefer mit Herde in der Ferne
    import leben as LB
    for k in range(2): I.put(g, LB.pferd((0.36, 0.26, 0.18), geschirr=True), 352.0 + k * 0.0, -88.0 + k * 1.0, 0.0, math.pi)
    I.add(g, leute(r, frau=False), I.place(357.0, -87.5, 0.0, math.pi))
    for k in range(34): I.put(g, LB.schaf(grast=r.random() < 0.7), 470.0 + r.uniform(-14, 14), 120.0 + r.uniform(-9, 9), 0.0, r.uniform(0, 6.28))
    I.add(g, leute(r, frau=False), I.place(456.0, 114.0, 0.0, 0.3))
    return g, feuer

def belg(D, r=None):
    """Belgien bei Nacht (Damm D, Kanal x ±8,5, gesprengte Strassenbruecke y = -24): Biwak suedlich der Bahn, Posten an der Bruecke."""
    r = np.random.default_rng(1412) if r is None else r; g = Geo(); feuer = []
    for (fx, fy) in ((21.0, -45.0), (40.0, -58.0), (-3.0, -66.0)):            # im Blick aus Wenzls Wagentuer (Kamera bei x ~27, Blick nach Sueden)
        lagerfeuer(g, r, fx, fy, 0.0, int(r.integers(4, 7))); feuer.append((fx, fy, 0.0))
    for k in range(6): I.put(g, __import__("leben").pferd(np.array((0.26, 0.20, 0.15)) * r.uniform(0.8, 1.2), kopf_unten=r.random() < 0.5), 50.0 + k * 1.6, -72.0, 0.0, math.pi / 2)
    I.limb(g, (48.0, -71.4, 1.1), (60.0, -71.4, 1.1), 0.05, 0.05, (0.40, 0.36, 0.28), 4)
    for (px, py, a) in ((-13.5, -21.0, 0.0), (13.5, -27.0, math.pi), (-12.0, -3.8, 0.0)): posten(g, px, py, D if abs(py) < 9 else 0.0, a, LF.FG, laterne=True)
    for k in range(5): kreuzgrab(g, 12.0 + k * 2.6, -33.0, 0.0, math.pi / 2)
    return g, feuer

def loewen(r=None):
    """Loewen bei Nacht (Gleise y = 0 und -5, Strasse y 8–15, Ruinenzeile y ~24–30, Bibliothek x ±23 bei y 27)."""
    r = np.random.default_rng(1413) if r is None else r; g = Geo(); feuer = []
    for k in range(3):                                                                                                 # Fluechtlinge mit Karren auf der Strasse
        x0 = -14.0 + k * 19.0 + r.uniform(-2, 2); handkarren(g, x0, 11.5, 0.0, math.pi, r)
        I.add(g, leute(r, frau=False), I.place(x0 - 2.4, 11.5, 0.0, math.pi))
        for j in range(int(r.integers(2, 4))): I.add(g, leute(r, kind=j == 2), I.place(x0 + 1.3 + j * 1.0, 10.6 + r.uniform(0, 1.8), 0.0, math.pi))
    for (px, a) in ((-6.0, 0.3), (-4.6, math.pi - 0.3)): posten(g, px, 9.2, 0.0, a, LF.FG, laterne=True)
    for k in range(6): kreuzgrab(g, -22.0 + k * 2.6, 17.0, 0.0, -math.pi / 2)
    fx, fy = 15.0, 19.5; lagerfeuer(g, r, fx, fy, 0.0, 4); feuer.append((fx, fy, 0.0))
    return g, feuer


class Strecke:
    """Haelt die Netze je Ort; f_fahrt ruft zeichne(w, t) nach der Welt (zwischen begin und end)."""
    def __init__(self, R): self.R = R; self.M = {}
    def netz(self, w, W):
        if w not in self.M:
            if w == "rued": g, f = rhein(W.rhein_h)
            elif w == "aachen": g, f = aachen()
            elif w == "belg": g, f = belg(W.DAMM)
            elif w == "loew": g, f = loewen()
            else: self.M[w] = None; return None
            self.M[w] = (self.R.mesh(g), self.R.mesh(glut_geo(f)) if f else None, f)
        return self.M[w]
    def lichter(self, w, W, t, staerke=1.0):
        """Feuerschein der Lagerfeuer als Punktlichter (vor begin setzen; hoechstens 4 im Renderer): ruhig, langsam atmend."""
        m = self.netz(w, W)
        if m is None or not m[2]: return []
        return [((x, y, z + 0.8), 9.0, tuple(c * staerke * (0.92 + 0.08 * math.sin(t * 1.3 + i * 2.1)) for c in (2.4, 1.25, 0.45))) for i, (x, y, z) in enumerate(m[2][:3])]
    def zeichne(self, w, W, t, rauch=None, hell=0.7):
        m = self.netz(w, W)
        if m is None: return
        R = self.R; R.draw(m[0])
        if m[1] is not None: R.draw(m[1], lit=0.0, alpha=0.92 + 0.06 * math.sin(t * 1.1))
        if rauch is not None and m[2]:
            import reise; reise.kaminrauch(R, rauch, [(x, y, z + 0.4) for (x, y, z) in m[2]], t, wind=(0.6, 0.3), hell=hell, jeder=1)
