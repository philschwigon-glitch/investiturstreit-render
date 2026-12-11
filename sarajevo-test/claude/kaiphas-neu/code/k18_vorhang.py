"""k18 – Der Vorhang, der Hauptmann, der Satz des Tacitus (22:25,5–23:21,7). Drehbuch Nr. 46–47.
Text: "Three of the gospels report what happens at that same moment, 600 meters to the east, in the temple. In front of the innermost room,
the one only Caiaphas may enter, hangs a heavy curtain. It tears from top to bottom. The room where God lives is standing open. There's no
source for that outside the Bible … The only Roman who says anything about this death in the gospels is standing right at the cross. He's the
centurion in charge of the execution. In Mark he says: 'Truly this man was the Son of God.' And this is the moment Rome itself wrote down.
A Roman senator, a man who despises Christians, later records one dry sentence: this Christus was executed under the emperor Tiberius by
Pontius Pilate."

Ablauf: Golgatha (duester, 3 PM) – Linie 600 m nach Osten – Front des Heiligtums – Ueberblendung in den Innenraum (Hekhal): der Vorhang
reisst von oben nach unten, die Haelften schwingen auseinander, dahinter Dunkel – zurueck nach Golgatha (es wird wieder hell): der Centurio
in der Lupe – Landkarte Jerusalem–Rom, Tacitus am Schreibtisch (Lupe), sein Satz lateinisch/englisch aufs Wort – zurueck auf K_18_19.

ANNAHMEN / REKONSTRUKTION (im Bild dezent gekennzeichnet):
- Innenraum des Heiligtums: Masse nach Mischna Middot 4,6–7 (Hekhal 40 x 20 Ellen, 40 hoch); goldverkleidete Waende, Leuchter (Sueden),
  Schaubrottisch (Norden), Raeucheraltar: Josephus, Bell. 5,215–218. Einzelformen frei.
- Vorhang: Farben Blau, Purpur, Scharlach, Leinen (Josephus, Bell. 5,212–214, dort fuer den Vorhang am Eingang beschrieben; fuer den inneren
  Vorhang 5,219 nur genannt). Groesse (hier 9,6 x 20,2 m) und Muster sind angenommen. Der Raum dahinter war leer (Bell. 5,219): nur Dunkel.
- Das Zerreissen berichten nur die Evangelien (Mk 15,38; Mt 27,51; Lk 23,45) – Tafel GOSPELS ONLY.
- Golgatha: Kreuze (ferne Umrisse), Felsaufstellung, Soldaten, Frauen, Vorbeigehende = k17 (importiert). Der Centurio steht an der Stelle des
  k17-Soldaten Nr. 1 am Fuss des Felsens: Helmbusch quer (Rangzeichen), Rebstock. Standort frei.
- Tacitus, Annalen 15,44 (geschrieben um 116): "auctor nominis eius Christus Tiberio imperitante per procuratorem Pontium Pilatum supplicio
  adfectus erat". Schreibzimmer und Figur frei gestaltet. Kuesten der Karte von heute.
- Licht: 3 PM (Sonne 246 Grad / 39 Grad, wie am Ende von k17). Die Finsternis (Mk 15,33: bis zur neunten Stunde; Rezeptur aus k17: Licht 40 %,
  kuehl getoent) weicht ab 1362 weich (duester()). Kreuze, Soldaten, Frauen, Vorbeigehende: Netze und Orte aus k17_golgatha importiert.
python3 code/k18_vorhang.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
from stadt import HOF, TA, ELLE, Rahmen
import k_gemein as KG, innen
import k17_golgatha as K17                    # Anschluss: Schlusskamera, Kreuze, Soldaten, Frauen, Finsternis – alles aus k17, damit beides identisch ist
from PIL import Image

A0, A1 = 1345.2, 1401.7      # = K17.A1; Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "dies" 1344,1 | "three (of the gospels)" 1345,54 … "Pilate" 1400,75–1401,2 | "it (took six hours)" 1401,89
T_IN, T_OUT = 1353.1, 1370.75                 # Ueberblendung in den Innenraum und zurueck
T_RISS0, T_RISS1 = 1358.85, 1360.95           # "It tears" 1358,74 … "top" 1360,32 "to bottom" 1360,91
MAP_EIN, MAP_AUS = 1386.45, 1396.1            # Landkarte: "And this is the moment Rome itself wrote down" 1386,43; ab 1396,1 blendet sie auf das Schlussbild ueber
T_K19 = 1391.0                                # ab hier (unter der Landkarte) zeichnet k18 das Bild von k19: Ende k18 = Anfang k19
T_SATZ_AUS = 1401.05                          # der Satz blendet aus ("Pilate" 1400,75–1401,2); ab 1401,45 steht das Bild ohne Schrift
SONNE = (246.0, 39.0)                         # 3 PM, wie am Ende von k17 (K17.SONNE[-1])

def duester(ta):
    """Anteil der Finsternis 0..1 (= "dunkel" in k17: Licht 40 %, kuehl getoent): am Anfang voll, weicht nach dem Tod weich (1362–1379)."""
    return 1.0 - ease(ramp(ta, 1362.0, 1379.0))

GOLD = (0.76, 0.58, 0.22); GOLD_D = (0.50, 0.35, 0.13); ZEDER = (0.24, 0.15, 0.09)
HL, HB, HH = 40 * ELLE, 20 * ELLE, 40 * ELLE          # Hekhal: 21 x 10,5 x 21 m (lokal: x = nach Westen zum Vorhang, y = nach Sueden, z = hoch)
VX, VW, VH = HL - 0.45, 4.8, 20.2                     # Vorhang: Ebene, halbe Breite, Hoehe (Annahme)
VF = np.array([[0.16, 0.24, 0.52], [0.40, 0.14, 0.42], [0.66, 0.12, 0.10], [0.82, 0.78, 0.68]])   # Blau, Purpur, Scharlach, Leinen

def _halle():
    """Der Hekhal im Schnitt (Ostwand offen/hinter der Kamera). Gibt (Geo, Flammenorte, Ort des Raeucheraltars) zurueck."""
    g = Geo(); r = np.random.default_rng(5); K = innen._kasten; b = HB / 2
    Q, C = [], []
    for i in range(20):                                                                           # Boden: Steinplatten in einer Ebene, Tonwerte
        for j in range(10):
            x0, y0 = i * HL / 20, -b + j * HB / 10; Q.append([(x0, y0, 0), (x0 + HL / 20, y0, 0), (x0 + HL / 20, y0 + HB / 10, 0), (x0, y0 + HB / 10, 0)]); C.append(np.array([0.62, 0.55, 0.42]) * r.uniform(0.9, 1.06))
    g.quads(np.array(Q), np.array(C, np.float32))
    K(g, (-1.0, -b - 0.6, -0.6), (HL + 12.0, b + 0.6, -0.03), (0.12, 0.10, 0.09))
    for s in (-1, 1):                                                                             # Laengswaende: Gold, Sockel aus Marmor, Pilaster, Gesims
        K(g, (-1.0, s * b, 0), (HL + 0.5, s * (b + 0.6), HH + 0.5), GOLD)
        K(g, (-1.0, s * (b - 0.09), 0), (HL - 0.55, s * b, 1.25), (0.78, 0.74, 0.66)); K(g, (-1.0, s * (b - 0.13), 1.25), (HL - 0.55, s * b, 1.42), GOLD_D)
        for x in np.arange(1.3, HL - 1.0, 2.6): innen.rbox(g, (x - 0.28, s * (b - 0.16) if s > 0 else s * b, 1.42), (x + 0.28, s * b if s > 0 else s * (b - 0.16), 18.6), tuple(c * 1.06 for c in GOLD), 0.03)
        K(g, (-1.0, s * (b - 0.26), 18.6), (HL - 0.55, s * b, 19.3), GOLD_D); K(g, (-1.0, s * (b - 0.16), 19.3), (HL - 0.55, s * b, 19.75), tuple(c * 1.1 for c in GOLD))
        for x in np.arange(2.6, HL - 1.0, 2.6): K(g, (x - 0.8, s * (b - 0.05), 4.0), (x + 0.8, s * b, 16.5), tuple(c * 0.90 for c in GOLD))   # Felder zwischen den Pilastern
    K(g, (-1.0, -b - 0.6, HH), (HL + 0.5, b + 0.6, HH + 0.5), ZEDER)                              # Decke: Zedernbalken
    for x in np.arange(0.6, HL - 0.6, 1.75): K(g, (x - 0.2, -b, HH - 0.38), (x + 0.2, b, HH + 0.1), tuple(c * 1.25 for c in ZEDER))
    K(g, (-1.0, -b, 0), (-0.5, b, HH), (0.40, 0.30, 0.14))                                        # Ostwand (hinter der Kamera)
    for s in (-1, 1): K(g, (HL - 0.5, s * (VW + 0.12), 0), (HL + 0.5, s * b, HH), GOLD_D)         # Trennwand zum Allerheiligsten: Pfosten und Sturz
    K(g, (HL - 0.5, -VW - 0.12, VH + 0.12), (HL + 0.5, VW + 0.12, HH), GOLD_D)
    innen.limb(g, (VX - 0.02, -VW - 0.25, VH + 0.02), (VX - 0.02, VW + 0.25, VH + 0.02), 0.07, 0.07, (0.80, 0.60, 0.22), 12)     # Stange
    dk = (0.030, 0.028, 0.032)                                                                    # das Allerheiligste: leer und dunkel (20 x 20 Ellen)
    x0, x1 = HL + 0.5, HL + 0.5 + HB
    g.quads(np.array([[(x0, -b, 0.004), (x1, -b, 0.004), (x1, b, 0.004), (x0, b, 0.004)], [(x1, -b, 0), (x1, b, 0), (x1, b, HH), (x1, -b, HH)],
                      [(x0, -b + 0.01, 0), (x1, -b + 0.01, 0), (x1, -b + 0.01, HH), (x0, -b + 0.01, HH)], [(x0, b - 0.01, 0), (x1, b - 0.01, 0), (x1, b - 0.01, HH), (x0, b - 0.01, HH)],
                      [(x0, -b, HH - 0.01), (x1, -b, HH - 0.01), (x1, b, HH - 0.01), (x0, b, HH - 0.01)]]), dk)
    # Leuchter (Sueden): Fuss, Schaft, drei Bogenpaare, sieben Lampen
    fl = []; mx, my = 14.6, 3.1; go = (0.86, 0.64, 0.22)
    g.revolve(innen._chaikin([(0.26, 0.0), (0.27, 0.04), (0.10, 0.10), (0.045, 0.22), (0.04, 0.30)], 1), 14, go, center=(mx, my, 0))
    innen.limb(g, (mx, my, 0.28), (mx, my, 1.62), 0.035, 0.03, go, 10)
    for rad in (0.24, 0.44, 0.64):
        a = np.linspace(math.pi, 2 * math.pi, 15); P = [(mx, my + rad * math.cos(w), 1.58 + rad * math.sin(w) * 0.9 - 0.0) for w in a]
        for p, q in zip(P[:-1], P[1:]): innen.limb(g, p, q, 0.022, 0.022, go, 8)
    for yy in (-0.64, -0.44, -0.24, 0.0, 0.24, 0.44, 0.64):
        g.sphere((mx, my + yy, 1.63), 0.045, go, 0.0, 10, 6); g.sphere((mx, my + yy, 1.72), 0.022, (1.0, 0.74, 0.32), 7.0, 8, 6); fl.append((mx, my + yy, 1.74))
    # Schaubrottisch (Norden): goldener Tisch, zwoelf Brote in zwei Stapeln
    tx, ty = 14.4, -3.1; innen.rbox(g, (tx - 0.52, ty - 0.27, 0.70), (tx + 0.52, ty + 0.27, 0.78), go, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): innen.rbox(g, (tx + sx * 0.44 - 0.04, ty + sy * 0.20 - 0.04, 0), (tx + sx * 0.44 + 0.04, ty + sy * 0.20 + 0.04, 0.70), GOLD_D, 0.01)
    for sx in (-1, 1):
        for k in range(6): innen.rbox(g, (tx + sx * 0.25 - 0.17, ty - 0.11, 0.785 + 0.05 * k), (tx + sx * 0.25 + 0.17, ty + 0.11, 0.825 + 0.05 * k), (0.78, 0.62, 0.38), 0.018)
    # Raeucheraltar (Mitte, vor dem Vorhang)
    ax = 17.6; innen.rbox(g, (ax - 0.27, -0.27, 0), (ax + 0.27, 0.27, 1.02), go, 0.02); innen.rbox(g, (ax - 0.31, -0.31, 0.96), (ax + 0.31, 0.31, 1.05), GOLD_D, 0.015)
    for sx in (-1, 1):
        for sy in (-1, 1): innen.limb(g, (ax + sx * 0.26, sy * 0.26, 1.04), (ax + sx * 0.27, sy * 0.27, 1.18), 0.04, 0.012, go, 8)
    g.sphere((ax, 0, 1.07), 0.11, (1.0, 0.42, 0.14), 3.0, 10, 6)
    return g, fl, (ax, 0.0, 1.15)

def _vorhang(seite, ta):
    """Eine Haelfte des Vorhangs (seite = -1 / +1) zur Zeit ta: Stoff mit Falten; der Riss laeuft von oben nach unten (T_RISS0..T_RISS1),
    die gerissenen Teile raffen sich zur Aussenkante und schwingen unten auseinander."""
    nu, nz = 64, 128; u = np.linspace(0, 1, nu)[None, :]; z = np.linspace(0.06, VH, nz)[:, None]
    p = ramp(ta, T_RISS0, T_RISS1) ** 1.25; zr = VH + 0.8 - (VH + 2.4) * p                        # Hoehe der Rissspitze
    torn = np.clip((z - zr) / 1.4, 0, 1); S = ease(ramp(ta, T_RISS1 - 0.5, T_RISS1 + 4.6)); tief = (1 - z / VH) ** 0.8
    schw = 0.035 * math.sin(2.1 * (ta - T_RISS1)) * math.exp(-max(ta - T_RISS1, 0) / 2.6) * (ta > T_RISS1)
    o = torn * (0.035 + (0.25 * S + schw) * tief + 0.04 * S)                                      # Oeffnung je Hoehe (oben an der Stange haengt der Stoff)
    zack = 0.045 * np.sin(z * 8.7) + 0.03 * np.sin(z * 21.3 + 1.0)                                # ausgefranste Risskante (beide Haelften passen aneinander)
    ya = VW - (1 - u) * VW * (1 - o); y = seite * ya + zack * (1 - u) ** 3 * (0.25 + 0.75 * torn)
    amp = 0.085 + 0.30 * o; ph = 2 * math.pi * (u * 5.5 * (1.0 if seite > 0 else 1.07) + 0.13 * seite)
    x = VX - 0.02 + amp * np.sin(ph) + 0.03 * np.sin(z * 0.9 + u * 3.0 + seite) - (0.75 * o * (1 - u) ** 2) - 0.10 * torn * (1 - u) ** 2 * math.sin(3.0 * (ta - T_RISS0) + 2.0 * seite) * math.exp(-max(ta - T_RISS1, 0) / 3.0)
    P = np.stack([x + 0 * z, y + 0 * z, z + 0 * u], -1)
    uu = (seite * (1 - u) * VW + 0 * z)[:-1, :-1]; zz = (z + 0 * u)[:-1, :-1]                     # Muster haengt am Stoff (nicht am Ort)
    a_ = (uu + zz) / 1.25; b_ = (uu - zz) / 1.25; fa = a_ - np.floor(a_); fb = b_ - np.floor(b_)   # Rautenfeld: Blau und Purpur, scharlachrote Baender, Leinen in den Mitten
    idx = (np.floor(a_).astype(int) + np.floor(b_).astype(int)) % 2; idx[np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)) < 0.085] = 2; idx[(np.abs(fa - 0.5) + np.abs(fb - 0.5)) < 0.17] = 3
    C = VF[idx] * (0.92 + 0.10 * np.sin(zz * 3.0 + uu * 2.0))[..., None]
    C[(zz < 0.45) | (zz > VH - 0.5)] = (0.78, 0.58, 0.20)                                         # goldene Borten
    g = Geo(); innen.gitter(g, P.transpose(1, 0, 2), C.transpose(1, 0, 2), wrap=False, out=(-200.0, 0, 10.0)); return g

def _centurio(nod):
    """(= K17.centurio; hier belassen, weil k19 K18._centurio aufruft.) Centurio: rote Tunika, Kettenhemd, Helm mit QUEREM Busch (Rangzeichen), roter Mantel ueber der linken Schulter, Rebstock in der Rechten.
    Kein Schild, keine Lanze. nod < 0 = er blickt hinauf."""
    rot = (0.72, 0.12, 0.09)
    g = innen.figur(h=1.78, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), nod=nod, reach=((0.10, 0.26, 1.02), (0.20, -0.27, 1.00)))
    rk = Geo(); rk.revolve([(0.20, 1.04), (0.235, 0.72), (0.25, 0.58), (0.22, 0.56)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.02), (0.232, 1.12), (0.238, 1.40), (0.20, 1.50)], 18, (0.56, 0.56, 0.58)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))
    Hd, hr = g.Hd, g.hr; E = lambda col: Geo().sphere((0, 0, 0), 1.0, col, 0.0, 18, 10)
    innen.add(g, E((0.66, 0.62, 0.50)), Hd @ innen.tr(-hr * 0.08, 0, hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))                     # Helm
    innen.add(g, E((0.78, 0.13, 0.09)), Hd @ innen.tr(-hr * 0.08, 0, hr * 1.28) @ innen.sc(hr * 0.16, hr * 1.30, hr * 0.52))                     # Busch quer
    mt = Geo(); mt.revolve(innen._chaikin([(0.10, 1.50), (0.26, 1.44), (0.275, 1.10), (0.27, 0.62), (0.25, 0.56)], 2), 20, (0.60, 0.10, 0.08)); innen.add(g, mt, innen.tr(-0.05, 0.04, 0) @ innen.sc(0.62, 0.98, 1))   # Mantel im Ruecken
    innen.limb(g, (0.20, -0.27, 0.62), (0.26, -0.27, 1.34), 0.014, 0.017, (0.36, 0.26, 0.16), 8)                                                 # Rebstock (vitis)
    return g

def _zimmer():
    """Schreibzimmer in Rom (frei gestaltet): Putzwaende, Fenster, Regal mit Buchrollen, Tisch, Hocker, Lampe. -> (Geo, Flammenort, Tischhoehe)"""
    g = innen.raum(5.4, 4.2, 3.0, offen=("s",), fenster=[("e", 2.0, 0.8, 1.2, 2.2)], nischen=[("n", 1.3, 0.9, 0.9, 1.5), ("n", 1.3, 0.9, 1.65, 2.25), ("n", 4.2, 0.6, 1.1, 1.7)], decke="balken", wand=(0.80, 0.75, 0.66))
    innen.put(g, innen.rug(3.0, 1.8, (0.20, 0.26, 0.40)), 2.7, 2.0, 0.004); innen.put(g, innen.table(1.5, 0.8, 0.74), 2.9, 2.2, 0.0); innen.put(g, innen.chair(seat=0.46), 2.9, 3.0, 0.0, -math.pi / 2)
    r = np.random.default_rng(2)
    for i, q in enumerate(g.nischen[:2]):                                                         # Buchrollen im Regal
        for k in range(7): innen.limb(g, (q[0] - 0.36 + 0.12 * k, q[1] - 0.02, q[2] + 0.05 + 0.0), (q[0] - 0.36 + 0.12 * k, q[1] - 0.20, q[2] + 0.05), 0.045, 0.045, tuple(np.array([0.80, 0.72, 0.52]) * r.uniform(0.8, 1.05)), 10)
    q = g.nischen[2]; innen.put(g, innen.krug(0.30), q[0], q[1], q[2])
    for k in range(3): innen.limb(g, (3.30, 2.30 + 0.10 * k, 0.775), (3.55, 2.34 + 0.10 * k, 0.775), 0.03, 0.03, (0.80, 0.72, 0.52), 10)   # Rollen auf dem Tisch
    innen.rbox(g, (2.62, 2.26, 0.742), (3.12, 2.52, 0.752), (0.88, 0.83, 0.68), 0.004)                # das Blatt, auf dem er schreibt
    la = innen.oellampe(BRONZE if False else innen.BRONZE); innen.put(g, la, 2.32, 2.05, 0.74, 0.4); st = innen.lampenstaender(1.35); innen.put(g, st, 4.7, 3.5, 0.0)
    f1 = tuple((innen.place(2.32, 2.05, 0.74, 0.4) @ np.array([*la.flamme, 1.0]))[:3]); f2 = tuple((innen.place(4.7, 3.5, 0.0) @ np.array([*st.flamme, 1.0]))[:3])
    return g, (f1, f2)

class Szene:
    name = "k18"; DUR = A1 - A0; out = "k18_vorhang.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T
        gx, gy = stadt.GOLGATHA; self.gz = gz = float(G.h(gx, gy)); self.gol = (gx, gy, gz)
        orig = KG.Welt; KG.Welt = lambda: Wt                                                      # k17 auf DERSELBEN Welt aufbauen (kein zweites Stadtmodell im Speicher)
        try: self.k17 = k = K17.Szene()
        finally: KG.Welt = orig
        self.K_17_18 = K17.K_17_18(G)                                                             # Anschluss an k17 (3 PM, Finsternis)
        self.K_18_19 = (gx, gy, gz + 3.0, 150.0, 200.0, 32.0, 36.0)                               # Schluss: k19 beginnt genau hier
        self.zt = zt = k.zt; self.Rg = Rg = k.T
        xv = 81.4 - 76 * ELLE; ZH = HOF + 3.0 + 3.75 + 3.15; self.front = (*T.P(xv, 0.0), ZH + 11.0)   # Eingang des Heiligtums (Ostfront)
        self.haus = (*T.P(xv - 22.0, 0.0), ZH + 16.0)                                             # Mitte des Heiligtums (Anflug von Westen)
        self.kopf = (*Rg.P(0.0, 0.0), zt + 2.4)
        a, b = np.array(self.kopf), np.array(self.front); self.l_600 = R.lines(KG.bogen(tuple(a), tuple(b), 45.0, 96)); self.d600 = float(np.hypot(*(b - a)[:2]))
        # Centurio = der Soldat Nr. 1 von k17 (am Fuss des Felsens, gleicher Ort), Blick zu den Kreuzen; die anderen Soldaten bleiben, wo k17 sie hat
        self.ci = 1; c = k.sold[self.ci]; self.cp = (float(c[0]), float(c[1]), float(c[2])); self.c_ang = math.atan2(gy - c[1], gx - c[0])
        self.NN = 29; self.m_cent = [R.mesh(_centurio(-0.34 - 0.16 * i / (self.NN - 1))) for i in range(self.NN)]      # Anfang = k17 (-0,34), Schluss = k19 (-0,50)
        # Innenraum
        gh, self.fl, self.altar = _halle(); self.m_halle = R.mesh(gh)
        self.m_v0 = [R.mesh(_vorhang(s, T_RISS0 - 1.0)) for s in (-1, 1)]; self.m_v1 = [R.mesh(_vorhang(s, T_RISS1 + 30.0)) for s in (-1, 1)]; self._tmp = []
        # Tacitus
        gz_, self.zfl = _zimmer(); self.m_zim = R.mesh(gz_); self.NT = 8; self.m_tac = []
        for i in range(self.NT):
            w = 2 * math.pi * i / self.NT; hand = (0.34 + 0.035 * math.cos(w), -0.10 + 0.05 * math.sin(w), 0.80 + 0.012 * max(0.0, math.sin(2 * w)))
            f = KG.gewandfigur(1.72, (0.93, 0.91, 0.86), bart=None, haar=(0.55, 0.53, 0.50), haarstil="kurz", ueberwurf=(0.90, 0.88, 0.82), saum=(0.42, 0.12, 0.36), sitz=0.46, lean=0.22, nod=0.42,
                               reach=((0.36, 0.20, 0.79), hand), sandalen=(0.32, 0.22, 0.14))
            innen.limb(f, (hand[0] + 0.02, hand[1], hand[2] - 0.04), (hand[0] - 0.03, hand[1] - 0.02, hand[2] + 0.12), 0.006, 0.008, (0.30, 0.22, 0.12), 6)   # Rohrfeder
            self.m_tac.append(R.mesh(f))
        self.karte = Wt.karte; self._kb = {}
        # Schlussbild = k19 selbst (auf derselben Welt und demselben k17): was k19 bei 1401,7 zeigt, zeigt k18 ab dem Ende der Landkarte
        import k19_grab as K19
        o1, o2 = KG.Welt, K17.Szene; KG.Welt = lambda: Wt; K17.Szene = lambda: k
        try: self.k19 = K19.Szene()
        finally: KG.Welt, K17.Szene = o1, o2

    # ------------------------------------------------------------------------------------------------ Kameras
    def cam_stadt(self, ta):
        g = self.gol; f = self.haus; k0 = self.K_17_18; ae = 90.0 - math.degrees(TA)                 # Blick nach Osten entlang der Tempelachse (von hinten ueber das Heiligtum)
        if ta < 1362.0:
            ym = (g[1] + f[1]) / 2                                                                   # Runde 6: kein Flug zum Tempel – ruhig steigen, Golgatha vorn, Tempel hinten; der Wechsel nach innen ist die Blende bei T_IN
            return KG.fahrt([(A0, k0), (1349.2, (k0[0] + 60, k0[1] * 0.6 + ym * 0.4, k0[2] + 10, 330, 96.0 * 0.6 + ae * 0.4, 20, 36)),
                             (1354.4, (k0[0] + 120, ym, k0[2] + 20, 540, ae, 31, 36))], ta)
        if ta < T_K19:                                                                               # der Centurio steht noerdlich vor den Kreuzen: von Nordosten, mittlere Distanz, fast stehend
            return KG.fahrt([(1370.0, (g[0], g[1] + 3, self.zt + 0.5, 120, 232, 19, 36)), (1377.0, (g[0] - 1, g[1] + 5, self.zt + 0.2, 74, 226, 15, 36)), (1386.6, (g[0] - 1, g[1] + 5, self.zt + 0.2, 78, 221, 15, 36))], ta)
        return drei.Cam(self.K_18_19[:3], *self.K_18_19[3:])                                         # Schluss: steht (= Anfang k19)

    def cam_innen(self, ta):
        return KG.fahrt([(1352.4, (VX, 0.0, 9.6, 21.6, 90, -17, 56)), (1358.6, (VX, 0.0, 10.2, 20.4, 90, -19, 56)), (1361.2, (VX, 0.0, 9.8, 19.6, 90, -18, 55)),
                         (1366.2, (VX, 0.15, 5.4, 11.5, 91, -7, 48)), (1371.4, (VX + 0.5, 0.2, 4.4, 9.2, 91.5, -4, 46))], ta)

    # ------------------------------------------------------------------------------------------------ Innenraum
    def _temp(self, geo):
        m = self.R.mesh(geo); self._tmp.append(m); return m

    def _frei(self):
        R = self.R
        for m in self._tmp:
            vbo = R._vbo.pop(id(m[0]), None); sv = R._svao.pop(id(m[0]), None)
            for x in (sv, m[0], vbo):
                if x is not None: x.release()
        self._tmp = []

    def innenbild(self, ta, cam):
        R = self.R; env, li = dict(R.env), list(R.lights); d = duester(ta)
        if ta < T_RISS0 - 0.05: V = self.m_v0
        elif ta > T_RISS1 + 12.0: V = self.m_v1
        else: V = [self._temp(_vorhang(s, ta)) for s in (-1, 1)]
        F = self.fl; tag = 0.34 + 0.50 * (1 - d)                                                      # Tageslicht durch den Eingang (waechst, wenn die Finsternis weicht)
        R.lights = [innen.oellicht(F[3], ta, 1.5, 17.0, nr=0), innen.oellicht(F[0], ta, 0.8, 12.0, nr=1), innen.oellicht(F[6], ta, 0.8, 12.0, nr=2), innen.oellicht(self.altar, ta, 0.55, 8.0, (1.0, 0.45, 0.2), nr=3)]
        R.shadow(R.lights[0][0], [self.m_halle] + V, dir=(0.8, -0.45, 0.4), fov=150.0, soft=0.08, far=45.0)
        R.env = dict(sunDir=(-0.86, -0.12, 0.50), sunCol=(0.60 * tag, 0.58 * tag, 0.56 * tag), skyCol=(0.26 * tag + 0.06, 0.22 * tag + 0.05, 0.16 * tag + 0.03), gndCol=(0.10, 0.075, 0.045), stars=0.0, fogCol=(0.02, 0.016, 0.012), zenith=(0.02, 0.016, 0.012))
        R.begin(cam, fog=0.0, innen=True); R.draw(self.m_halle)
        for m in V: R.draw(m)
        R.env, R.lights = env, li
        o = Overlay(cam)
        KG.schild(o, (VX - 0.6, 0.0, 12.5), "THE INNERMOST ROOM", pulse(ta, 1353.4, 1357.0, 0.35, 0.4), dx=150, dy=-70, size=30, fill=AMBER, sub="behind the curtain  ·  only the high priest may enter", dot=False)
        KG.quelle(o, "MARK 15:38  ·  MATTHEW 27:51  ·  LUKE 23:45", pulse(ta, 1357.3, 1365.3, 0.35, 0.4), y=1000)
        KG.tafel(o, "GOSPELS ONLY", "no Roman or Jewish historian mentions it", pulse(ta, 1365.9, 1371.4, 0.35, 0.4))
        o.text((1824, 1040), "INTERIOR: RECONSTRUCTION  ·  CURTAIN SIZE AND PATTERN ASSUMED", "Inter-Medium.otf", 15, TEXT_DIM, 0.9 * pulse(ta, 1353.6, 1371.2, 0.4, 0.4), "r", 1.2)
        KG.uhr(o, 5, 1.0, zusatz="3 PM")
        a = R.end(o.im if o.used else None, bloom=0.55, thr=0.95, vig=0.45); R.shadow(None); self._frei(); return a

    # ------------------------------------------------------------------------------------------------ Lupen
    def tacitus_lupe(self, ta):
        R = self.R; env, li = dict(R.env), list(R.lights); f1, f2 = self.zfl
        m = self.m_tac[int((ta * 1.7) % 1.0 * self.NT) % self.NT]; M = innen.place(2.9, 2.92, 0.0, -math.pi / 2)
        lc = drei.Cam((2.85, 2.5, 1.02), 4.6, 28.0 - 5.0 * ramp(ta, 1389.5, 1396.0), 12.0, 30.0)
        NEU_ = (1.0, 0.84, 0.64); R.lights = [innen.oellicht(f1, ta, 0.85, 7.0, NEU_, nr=0), innen.oellicht(f2, ta, 0.55, 7.0, NEU_, nr=1)]; R.shadow(R.lights[0][0], [self.m_zim, (m, M)], soft=0.06)
        R.env = dict(sunDir=(0.7, -0.4, 0.6), sunCol=(0.30, 0.30, 0.31), skyCol=(0.24, 0.24, 0.26), gndCol=(0.07, 0.06, 0.05), stars=0.0, fogCol=(0.42, 0.50, 0.62), zenith=(0.30, 0.42, 0.62))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_zim); R.draw(m, M=M)
        a = R.end(None, bloom=0.4, thr=1.0, vig=0.0); R.env, R.lights = env, li; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def extras(self, hell, ta, dk, lupe=False, cam=None, glow=(0.0, 0.0, 0.0)):
        """Golgatha = k17.aufstellung(ta): dieselbe Funktion der Tonzeit wie in k16/k17 (Felsbank, Kreuze, Soldaten, Zuschauer, Frauen, Leute auf der
        Strasse – echte Figuren, keine Kloetze). Nur der Centurio hat hier ein eigenes Netz (er hebt den Kopf)."""
        k = self.k17; k.aufstellung(ta, hell, dk, lupe=lupe, glow=glow, cent=self.m_cent[self._ci], fern=not lupe)
        if cam is not None: k.marken(ta, hell, cam, dk, duester(ta))

    # ------------------------------------------------------------------------------------------------ Stadtbild (mit Karte)
    def stadtbild(self, ta, t, cam):
        """Gibt (Bild oder None, Overlay) zurueck. Bis zur Landkarte: Golgatha wie k17. Nach der Landkarte (ab T_K19): das Bild von k19 selbst
        (k19.bild_haupt), damit das Ende von k18 und der Anfang von k19 dasselbe zeigen."""
        R = self.R; Wt = self.W; d = duester(ta); dk = 1.0 - 0.60 * d; ka = ramp(ta, MAP_EIN, MAP_EIN + 0.7) * (1 - ramp(ta, MAP_AUS, MAP_AUS + 0.7))
        self._ci = int(round(ease(ramp(ta, 1381.6, 1383.0)) * (self.NN - 1))); self._vig = 0.35 + 0.15 * d; A = None
        orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):                                                            # Finsternis: dieselbe Rezeptur wie k17.frame (dunkel = d)
            orig(R_, nacht_, sonne)
            if d > 0:
                e = dict(R_.env); d_ = d
                e["sunCol"] = tuple(c * f for c, f in zip(e["sunCol"], (1 - 0.42 * d_, 1 - 0.30 * d_, 1 - 0.10 * d_))); e["skyCol"] = tuple(c * f for c, f in zip(e["skyCol"], (1 - 0.10 * d_, 1.0, 1 + 0.22 * d_)))
                e["fogCol"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["fogCol"], (0.36, 0.40, 0.50))); e["zenith"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["zenith"], (0.16, 0.20, 0.30))); R_.env = e
        aL = pulse(ta, 1375.4, 1386.2, 0.5, 0.5); L = None
        if ta >= T_K19:
            if ka < 0.999: A = self.k19.bild_haupt(cam, ta, ta - A1)                                  # k19 fuer Zeiten vor seinem Anfang: Stand wie bei 1401,7, die Leute auf der Strasse gehen weiter
            else: R.begin(cam, fog=0.00016); A = R.end(None, bloom=0.0, thr=1.0, vig=0.0)
        else:
            KG.licht_misch = misch
            try:
                if aL > 0 and ka < 0.999:
                    az = 90.0 - math.degrees(self.c_ang) + 158.0                                      # von schraeg vorn: die Lupe schaut VON den Kreuzen WEG
                    lc = KG.lupencam(self.cp, az - 6.0 * ramp(ta, 1375.4, 1386.2), el=5.0, dist=4.3 - 0.5 * ease(ramp(ta, 1381.0, 1384.0)), hoch=1.30, fov=24.0)
                    L = Wt.lupenbild(lc, t, extra=lambda h: self.extras(h, ta, 1.5, lupe=True), sonne=SONNE, kaiphas=False, wege=False, himmel_=False)
                if ka < 0.999:
                    hell = Wt.bild(cam, t, dk=dk, vk=dk, sonne=SONNE, kaiphas=False, himmel_=True, wege=False, fog=0.00016 + 0.00010 * d)
                    dcam = float(np.linalg.norm(np.asarray(cam.eye) - np.array(self.k17.kopf))); kon = d * (0.5 + 0.5 * ramp(dcam, 150.0, 450.0))   # fahle Kontur wie k17
                    self.extras(hell, ta, dk, cam=cam, glow=(0.62 * kon, 0.68 * kon, 0.84 * kon))
                    hell(1.0); R.line(self.l_600, AMBER, 3.0, pulse(ta, 1348.9, 1353.4, 0.2, 0.5), emis=2.4, to=ease(ramp(ta, 1349.0, 1351.4)), depth="vorn", vor=0.01)
                    hell(dk); Wt.schluss(cam, ta - 1158.0, 0.42 * dk)                                       # 7. Runde: dieselbe Rauch-Zeit wie k16/k17 (vorher sprang die Rauchsaeule bei 1345,2 um 69,6 s Phase)
                else: R.begin(cam, fog=0.00016)
            finally: KG.licht_misch = orig
        o = Overlay(cam); self.k17.stunden(o, K17.A1, (1 - ka) * (1 - ramp(ta, 1345.7, 1346.5)))        # Stundenleiste von k17 steht noch und blendet aus
        KG.tafel(o, "MATTHEW  ·  MARK  ·  LUKE", "at that same moment", pulse(ta, 1346.3, 1349.0, 0.4, 0.4))
        mid = tuple((np.array(self.kopf) + np.array(self.front)) / 2 + np.array([0, 0, 40.0]))
        KG.schild(o, mid, "≈ 600 M", pulse(ta, 1349.2, 1352.4, 0.3, 0.4), dx=40, dy=-70, size=32, fill=AMBER, sub="east  ·  the temple", dot=False)
        if L is not None:
            KG.lupe(o, L, (1420, 500), 250, cam.px((self.cp[0], self.cp[1], self.cp[2] + 1.2))[:2], 1.0, RED, "THE CENTURION", "in charge of the execution" if ta >= 1378.6 else None, seite="u", ein=aL)
        KG.quelle(o, "MARK 15:39", pulse(ta, 1380.6, 1386.3, 0.4, 0.35))
        if ka > 0: self.landkarte(o, ta, ka)
        self.satz(o, ta)
        KG.uhr(o, 5, 1.0 - ka, zusatz="3 PM")
        return A, o

    def landkarte(self, o, ta, ka):
        """Rom schreibt es auf: Karte Jerusalem–Rom, Tacitus in der Lupe, darunter der Zeitstrahl AD 30 – c. AD 116 (Jahrzehnte beschriftet)."""
        J = (35.23, 31.78); Rm = (12.5, 41.9); br = 38.0 - 1.0 * ramp(ta, MAP_EIN, MAP_AUS + 0.7); key = round(br, 2)
        if key not in self._kb: self._kb = {key: self.karte.bild(23.6, 34.4, br)}
        im, px = self._kb[key]; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        q = px(*J); o.dot(q, 6, AMBER, ka); o.text((q[0] + 16, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
        P = KG.glatt([px(*p) for p in [J, (33.5, 32.4), (24.5, 34.3), (16.5, 36.6), (15.2, 38.6), Rm]])
        KG.strich(o, P, ease(ramp(ta, 1387.2, 1388.9)), RED, 3.4, ka, luecke=7)
        r_ = px(*Rm); a = ka * ramp(ta, 1387.7, 1388.1); o.dot(r_, 8, RED, a); o.text((r_[0] + 20, r_[1] - 26), "ROME", "Inter-Bold.otf", 40, RED, a, "l", 5.0)
        o.text((96, 1040), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.9, "l", 1.5)
        aT = pulse(ta, 1389.9, MAP_AUS + 0.1, 0.5, 0.45)
        if aT > 0:
            KG.lupe(o, self.tacitus_lupe(ta), (330, 400), 205, r_, 1.0, RED, "TACITUS", "Roman senator and historian", seite="u", ein=aT * ka)
        # ---- Zeitstrahl: "later records" 1393,4 – ein breites Band, Jahrzehnte beschriftet, die rote Strecke laeuft von 30 bis 116
        aZ = ka * ramp(ta, 1392.3, 1392.9); x0, x1, yz = 300, 1620, 902; X = lambda j: x0 + (x1 - x0) * (j - 30) / 90.0
        if aZ > 0:
            o.plate((170, 760, 1750, 1004), 0.93 * aZ); o.line([(x0, yz), (x1, yz)], TEXT_DIM, 2.5, aZ)
            for j in range(30, 121, 10):
                o.line([(X(j), yz - 11), (X(j), yz + 11)], TEXT_DIM, 2.5, aZ); o.text((X(j), yz + 26), ("AD %d" % j) if j == 30 else str(j), "Inter-Medium.otf", 24, TEXT_DIM, aZ, "m", 1.0, shadow=False)
            u = ease(ramp(ta, 1393.4, 1395.2)); je = 30 + 86 * u
            o.dot((X(30), yz), 11, AMBER, aZ); o.text((X(30), yz - 118), "AD 30", "Inter-Bold.otf", 40, AMBER, aZ, "m", 2.0, shadow=False); o.text((X(30), yz - 62), "THE CRUCIFIXION", "Inter-Medium.otf", 20, TEXT, aZ, "m", 1.5, shadow=False)
            if u > 0: o.line([(X(30), yz), (X(je), yz)], RED, 9.0, aZ); o.dot((X(je), yz), 11, RED, aZ); o.dot((X(30), yz), 11, AMBER, aZ)
            a2 = aZ * ramp(u, 0.9, 1.0)
            o.text((X(116), yz - 118), "c. AD 116", "Inter-Bold.otf", 40, RED, a2, "m", 2.0, shadow=False); o.text((X(116), yz - 62), "TACITUS WRITES", "Inter-Medium.otf", 20, TEXT, a2, "m", 1.5, shadow=False)
            o.text(((X(30) + X(116)) / 2, yz - 104), "≈ 85 YEARS", "Inter-Bold.otf", 34, TEXT, a2, "m", 3.0, shadow=False)

    def satz(self, o, ta):
        """Der Satz des Tacitus, englisch, Stueck fuer Stueck aufs Wort; steht ueber dem Schlussbild und ist bei 1401,45 weg."""
        aS = ramp(ta, 1396.0, 1396.5) * (1 - ramp(ta, T_SATZ_AUS, T_SATZ_AUS + 0.4))
        if aS <= 0: return
        bx0, by0, bx1, by1 = 330, 800, 1590, 1004; o.plate((bx0, by0, bx1, by1), 0.93 * aS)
        teile = [("“Christus", 1396.55), ("was executed", 1397.3), ("in the reign of Tiberius", 1398.2), ("by the procurator Pontius Pilatus.”", 1399.95)]
        f1 = drei.font("Inter-Bold.otf", 40); QS = drei.QS; x = bx0 + 40; y = by0 + 30
        for s, tz in teile:
            wd = f1.getlength(s) / QS
            if x + wd > bx1 - 40: x = bx0 + 40; y += 58
            aw = ramp(ta, tz, tz + 0.3); o.text((x, y), s, "Inter-Bold.otf", 40, AMBER if aw < 1 or ta < tz + 1.0 else TEXT, aS * (0.14 + 0.86 * aw), "l", 0.0, shadow=False); x += wd + 13
        o.text((bx0 + 40, by1 - 44), "TACITUS  ·  ANNALS 15.44  ·  c. AD 116", "Inter-Bold.otf", 18, RED, aS, "l", 2.0, shadow=False)

    def frame(self, t):
        R = self.R; ta = A0 + t                                                                       # keine Auf-/Abblende: k17 endet auf K_17_18, k19 beginnt auf K_18_19
        inn = ramp(ta, T_IN - 0.45, T_IN + 0.45) * (1 - ramp(ta, T_OUT - 0.45, T_OUT + 0.45)); A = None
        if inn < 1.0:
            cam = self.cam_stadt(ta); A, o = self.stadtbild(ta, t, cam)
            if A is None: A = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=self._vig)
            elif o.used: im = Image.fromarray(A).convert("RGBA"); im.alpha_composite(o.im); A = np.asarray(im.convert("RGB"))     # wie k19.frame
            if inn <= 0: return A
            A = A.copy()
        B = self.innenbild(ta, self.cam_innen(ta))
        if A is None: return B
        return (A.astype(np.float32) * (1 - inn) + B.astype(np.float32) * inn + 0.5).astype(np.uint8)

if __name__ == "__main__": run(Szene())
