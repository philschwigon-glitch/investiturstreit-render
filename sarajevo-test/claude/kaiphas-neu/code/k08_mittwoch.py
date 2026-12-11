"""k08 – Mittwoch: der Rat im Haus des Hohepriesters, Judas (9:50,5–11:08,0). Drehbuch Nr. 22–23.
Runde 5 (Rueckmeldung des Nutzers, quellen/rueckmeldung-5.md Block 2):
- Zeituebergang Montagnacht -> Mittwoch OHNE Bildwechsel am stehenden Ort: die Kamera faehrt in einem ruhigen Bogen weiter, die Wochenuhr waechst und
  ihr Zeiger gleitet sichtbar von MON ueber TUE nach WED (uhr_lauf), dazu zieht der Dienstag als Sonnenlauf vorbei (Helligkeit ausgeglichen: gewinn()).
  Bei 590,5 bildgleich mit dem Ende von k07 (k07 zeichnet als Gast mit dieser Kamera und dieser Uhr), gemischt wird nur das Licht.
- "surrounded by thousands" (598,9): dichte, zu ihm gewandte Menge von rund 6.900 Menschen um Jesus (innen ~590 echte Figuren, aussen Klotzfiguren; der Rand laeuft unregelmaessig und weich in die Hofmenge aus),
  Kamera 210–250 m. Lk 21,38 (das Volk kommt frueh zu ihm in den Tempel); Mk 12,37 (die grosse Menge hoert ihn gern). Die Zahl ist eine Annahme.
- Flug zum Haus des Hohepriesters (Lage = Annahme, Oberstadt), die Nordwand des Saals oeffnet sich – Mk 14,1–2 · Joh 11,50 (bei Johannes faellt der
  Satz schon VOR der Festwoche im Rat, Joh 11,47–53; der Sprecher sagt "in that room") · die Rechnung mit den 2.000 Kreuzen (Josephus, Bell. 2,75).
- Judas (Mk 14,10–11; Mt 26,14–16; 30 Silberstuecke nur bei Matthaeus): ALLE im Raum wenden sich ihm zu und folgen ihm mit dem Blick, bis die Muenzen
  gezaehlt werden. Runde, Saal und Schatzmeister sind frei gestaltet (Annahme).
- Schluss: aus dem Haus hinaus, weiter im selben Drehsinn; Suchlinien zu drei Stellen am Oelberg ("where this man is at night" – Lk 21,37; Lk 22,39;
  die genaue Stelle nennt keine Quelle); bei "Thursday" (666,6) laeuft der Zeiger von WED nach THU, der Morgen daemmert, die Kamera kommt bei 668,0
  auf der Anfangskamera von k09 zur Ruhe (dort bildgleich: Licht, Hof, Uhr wie k09).
Text ausgeduennt: keine Unterzeilen, die den Sprecher wiederholen; Quellenstellen bleiben.
python3 code/k08_mittwoch.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
from PIL import Image
import stadt
from stadt import HOF, SW, SO, kante
import k_gemein as KG
import innen, blase
import k03_einsatz as K3   # Marktvolk (Runde 5): bei Tag stehen wieder Kaeufer zwischen den Staenden (Annahme, siehe modell())
import k07_abend as K7     # das Schlussbild von k07 wird am Anfang mit dessen eigenem Code gezeichnet (gleiches Licht, gleiche Lichterketten)

A0, A1 = 590.5, 668.0       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
T_IN, T_OUT = 607.5, 660.6  # Mitte der Ueberblendungen: die Nordwand oeffnet / schliesst sich
K7_CAM = (-150, -290, 40, 1420, 343 - 360, 28, 36); K7_DAUER = K7.A1 - K7.A0             # Schlussbild von k07 (Kamera; Szenenlaenge fuer die durchlaufende Zeit)
K9_CAM = (-150, -230, 30, 1500, 294, 19, 36); K9_SONNE = (84.0, 25.0)                    # Anfangsbild von k09 (Kamera; Sonnenstand bei 668,0, voller Hof)
UN = 1.86                                                                                # Tagesbruchteil der Nacht zum Donnerstag (Vollmond im Suedosten)
BERN = (1.0, 0.72, 0.27)
IN_ENV = dict(sunCol=(0.20, 0.23, 0.33), skyCol=(0.15, 0.145, 0.16), gndCol=(0.055, 0.05, 0.045))     # im Saal: schwaches Mondlicht durch die offene Wand
CR_ENV = dict(sunDir=(-0.75, 0.2, 0.30), sunCol=(1.10, 0.55, 0.30), skyCol=(0.30, 0.22, 0.24), gndCol=(0.10, 0.07, 0.06), fogCol=(0.50, 0.30, 0.24), zenith=(0.16, 0.14, 0.24), stars=0.0)
PUTZ = (0.80, 0.75, 0.64); BODEN = (0.56, 0.52, 0.46); SILBER = (0.60, 0.62, 0.67); BANK = (0.60, 0.56, 0.49)
RW, RD, RH = 9.0, 6.5, 4.2; TY0, TY1 = 2.55, 3.85; TH = 2.25   # Saal (lokal: x 0..RW, y 0..RD, offene Seite y = 0); Tuer in der Wand x = RW
TISCH = (3.7, 3.0, 0.58)                                      # Tischmitte, Plattenhoehe
RM, RF = 13.5, 13.0                                           # Menge um Jesus: nur der Kern (RM) ersetzt die Hofmenge, bis RF echte Figuren; weiter aussen kommt die dichte Menge ZUR Hofmenge hinzu und laeuft weich aus
FRAG = ((420.0, 140.0), (480.0, -180.0), (400.0, -450.0))       # "where this man is at night": drei Stellen am Oelberg (Lk 21,37; genaue Stelle unbekannt)
JZIEL = (4.95, 2.20)                                          # hier bleibt Judas stehen: vor der rechten Tischecke (verdeckt weder Kaiphas noch den Schatzmeister)


# ---------------------------------------------------------------- eigene Zeichen fuer die Sprechblasen
def _s_tempel(d, P, linie, s):
    d.rectangle((*P(-0.80, -0.30), *P(0.80, 0.62)), fill=blase.BERN); d.polygon([P(-0.98, -0.30), P(0, -0.86), P(0.98, -0.30)], fill=blase.BERN)
    for x in (-0.52, -0.17, 0.17, 0.52): linie([(x, -0.20), (x, 0.60)], w=max(2, int(s * 0.10)))
    linie([(-1.0, 0.66), (1.0, 0.66)]); linie([(-0.98, -0.30), (0, -0.86), (0.98, -0.30), (-0.98, -0.30)])
def _kreuz_rot(d, P, linie, s): linie([(-1.05, -0.86), (1.05, 0.86)], blase.ROT, int(s * 0.26)); linie([(-1.05, 0.86), (1.05, -0.86)], blase.ROT, int(s * 0.26))
def _s_tempel_nein(d, P, linie, s): _s_tempel(d, P, linie, s); _kreuz_rot(d, P, linie, s)
def _s_fest_nein(d, P, linie, s):                             # die Woche der Uhr: sieben Punkte, das Fest (FRI) gross – durchgestrichen
    linie([(-1.25, 0.20), (1.25, 0.20)], w=max(2, int(s * 0.07)))
    for i in range(7):
        x = -1.2 + 0.4 * i; r = 0.30 if i == 5 else 0.09; q = P(x, 0.20); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.BERN if i == 5 else blase.TINTE)
    q = P(0.80, -0.55); r = 0.26; d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.TINTE); q = P(0.92, -0.62); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.GRUND)   # Mond
    linie([(0.25, -0.50), (1.35, 0.90)], blase.ROT, int(s * 0.24)); linie([(0.25, 0.90), (1.35, -0.50)], blase.ROT, int(s * 0.24))
def _s_aufruhr(d, P, linie, s):                               # erhobene Faeuste, Flammen dahinter
    d.polygon([P(-1.1, 0.85), P(-0.85, -0.15), P(-0.5, 0.35), P(-0.15, -0.75), P(0.25, 0.25), P(0.6, -0.45), P(0.85, 0.3), P(1.1, -0.1), P(1.15, 0.85)], fill=blase.ROT)
    for x, y in ((-0.62, 0.10), (0.0, -0.22), (0.62, 0.14)):
        linie([(x, 0.90), (x, y + 0.25)], w=int(s * 0.22)); q = P(x, y); r = 0.21 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.TINTE)
def _s_muenze_frage(d, P, linie, s):
    for i, (x, y) in enumerate(((-0.78, 0.50), (-0.52, 0.18), (-0.82, -0.14))):
        q = P(x, y); r = 0.36 * s; d.ellipse((q[0] - r, q[1] - r * 0.62, q[0] + r, q[1] + r * 0.62), fill=(150, 156, 168), outline=blase.TINTE, width=max(2, int(s * 0.07)))
    w = int(s * 0.20); r = 0.42; cx, cy = P(0.55, 0)
    d.arc((cx - r * s, cy - 0.85 * s, cx + r * s, cy - 0.85 * s + 2 * r * s), 180, 90, fill=blase.TINTE, width=w); linie([(0.55, 0.02), (0.55, 0.30)], w=w)
    q = P(0.55, 0.72); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=blase.TINTE)
def _s_waage(d, P, linie, s):                                 # ein Mann gegen viele Kreuze: die Schale mit den Kreuzen sinkt
    linie([(0, -0.90), (0, 0.80)]); linie([(-0.45, 0.84), (0.45, 0.84)]); linie([(-1.05, -0.80), (1.05, -0.40)])
    linie([(-1.05, -0.80), (-1.40, -0.15)], w=max(2, int(s * 0.07))); linie([(-1.05, -0.80), (-0.70, -0.15)], w=max(2, int(s * 0.07))); linie([(-1.45, -0.15), (-0.65, -0.15)])
    linie([(1.05, -0.40), (0.62, 0.42)], w=max(2, int(s * 0.07))); linie([(1.05, -0.40), (1.48, 0.42)], w=max(2, int(s * 0.07))); linie([(0.55, 0.42), (1.55, 0.42)])
    q = P(-1.05, -0.52); r = 0.11 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=(60, 110, 200)); linie([(-1.05, -0.40), (-1.05, -0.18)], (60, 110, 200), int(s * 0.16))
    for x in (0.74, 1.05, 1.36):
        linie([(x, 0.02), (x, 0.40)], blase.ROT, int(s * 0.10)); linie([(x - 0.11, 0.13), (x + 0.11, 0.13)], blase.ROT, int(s * 0.10))
def _s_nacht_frage(d, P, linie, s):                           # Mond und Fragezeichen: wo ist er nachts?
    q = P(-0.62, -0.10); r = 0.50; d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.TINTE); q = P(-0.40, -0.24); d.ellipse((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fill=blase.GRUND)
    w = int(s * 0.22); r = 0.44; cx, cy = P(0.62, 0); B = (60, 110, 200)
    d.arc((cx - r * s, cy - 0.88 * s, cx + r * s, cy - 0.88 * s + 2 * r * s), 180, 90, fill=B, width=w); linie([(0.62, 0.0), (0.62, 0.30)], B, w)
    q = P(0.62, 0.74); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=B)
blase.EXTRA.update(k8_tempel_nein=_s_tempel_nein, k8_fest_nein=_s_fest_nein, k8_aufruhr=_s_aufruhr, k8_muenze=_s_muenze_frage, k8_waage=_s_waage, k8_nacht=_s_nacht_frage)


def zitat(o, zeilen, quelle, a, y=842, col=AMBER):
    """Zitat als Schrift (Quelle, nicht Nacherzaehlung): Platte unten Mitte, Quellenzeile darunter."""
    if a <= 0.004: return
    f = drei.font("Inter-Bold.otf", 36); w = max((sum(f.getlength(c) for c in z) + 1.5 * drei.QS * (len(z) - 1)) / drei.QS for z in zeilen) + 90; h = 52 * len(zeilen) + 74
    o.plate((960 - w / 2, y, 960 + w / 2, y + h), 0.88 * a)
    for i, z in enumerate(zeilen): o.text((960, y + 22 + 52 * i), z, "Inter-Bold.otf", 36, col, a, "m", 1.5, shadow=False)
    o.text((960, y + 30 + 52 * len(zeilen)), quelle, "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 1.5, shadow=False)


def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
def glatt(u): u = float(np.clip(u, 0, 1)); return u * u * (3 - 2 * u)
def kmix(a, b, u):
    """Zwei Kamera-Tupel mischen (Abstand logarithmisch)."""
    a = np.array(a, float); b = np.array(b, float); v = a + (b - a) * u; v[3] = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * u); return tuple(v)

# Tagesbruchteil ueber der Zeit (0 = Mitternacht zum Dienstag): Nacht Mo/Di – der Dienstag zieht vorbei (Mittag 593,2) – Nacht – Mittwoch im Takt
# des Sprechers (595,8 "in the morning" · 602,1 "in the evening") – Nacht zum Donnerstag (der Mond wandert ab 663,9) – Donnerstagmorgen (k09)
TU = [(590.5, 0.17), (591.8, 0.215), (592.5, 0.27), (593.2, 0.50), (593.9, 0.73), (594.4, 0.80), (595.0, 1.19), (595.5, 1.245), (597.6, 1.31), (600.6, 1.60), (601.6, 1.715), (603.0, 1.785), (603.9, UN),
      (663.9, UN), (666.4, 2.215), (667.3, 2.295), (668.2, 2.31)]
# Helligkeitsausgleich (Runde 5): der Tageslauf hat kurz vor Sonnenaufgang und nach -untergang ein dunkles Loch (Sonne weg, Mond noch flach) und
# eine sehr helle Mondnacht – im Zeitraffer waere das ein doppeltes Flackern. _GB = gemessene mittlere Bildhelligkeit ueber dem Tagesbruchteil
# (Totale K7_CAM); gewinn(u) hebt/senkt das Licht so, dass die Helligkeit einsinnig von der Nacht (NACHT) zum Tag und zurueck laeuft.
_D = [(0.222, 34.7), (0.224, 33.5), (0.226, 32.7), (0.228, 32.1), (0.23, 31.5), (0.232, 30.3), (0.234, 28.8), (0.236, 29.0), (0.238, 30.1), (0.24, 31.7), (0.242, 34.4), (0.244, 39.4), (0.246, 44.4), (0.248, 48.1), (0.25, 51.8),
      (0.252, 55.4), (0.254, 59.0), (0.256, 60.1), (0.258, 61.6), (0.26, 63.1), (0.262, 64.6)]
_G = [(0.0, 92.3), (0.1, 82.6), (0.12, 78.1), (0.14, 72.4), (0.16, 65.3), (0.18, 56.9), (0.2, 47.4), (0.21, 42.5)] + _D + [(0.27, 72.1), (0.28, 78.7), (0.29, 84.6), (0.3, 90.7), (0.7, 81.6), (0.71, 76.4), (0.72, 71.6), (0.73, 66.3)] + \
     [(1.0 - a, b) for a, b in _D[::-1]][3:-3] + [(0.78, 43.6), (0.79, 52.6), (0.8, 58.0), (0.82, 67.9), (0.84, 76.3), (0.86, 82.9), (0.88, 87.6), (0.9, 90.6), (1.0, 92.3)]
_GU = np.array([a for a, b in _G]); _GB = np.array([b for a, b in _G]); NACHT = 62.0; assert (np.diff(_GU) > 0).all()
def gewinn(u):
    v = u % 1.0
    if 0.30 <= v <= 0.70: return 1.0
    T = NACHT if (v < 0.225 or v > 0.775) else NACHT + (90.7 - NACHT) * glatt((v - 0.225) / 0.075) if v < 0.30 else 81.6 + (NACHT - 81.6) * glatt((v - 0.70) / 0.075)
    g = float(T / np.interp(v, _GU, _GB)) * float(np.interp(v, [0.74, 0.75, 0.76, 0.77, 0.78, 0.787, 0.80, 0.84], [1.0, 1.15, 1.0, 0.85, 0.95, 1.02, 1.10, 1.0]))   # Nachmessung am Abend (602–603 s, 594,3 s): Buckel bei 0,77 weg, Loch bei 0,75 und 0,79 zu
    return g ** 1.35 if g > 1 else g                    # im Loch staerker heben (gemessen: sonst bleibt eine Delle von 20–30 %)
def tagu(ta): return float(np.mean(np.interp(ta + np.linspace(-0.22, 0.22, 7), [k[0] for k in TU], [k[1] for k in TU])))


def uhr_lauf(o, tagf, G=1.0, marke=None, spanne=None, rot=0.0, ziel=None, spur=None, zusatz=None, tief=None, puls=0.0):
    """Die Wochenuhr wie KG.uhr (bei G = 1 und ganzem tagf deckungsgleich), aber mit GLEITENDEM Zeiger und in der Groesse G – die Tafel bleibt
    oben rechts verankert und waechst nach links unten. tagf = Ort des Zeigers (1.0 = MON … 3.0 = WED), spur = (von_tag, alpha): Strich vom
    Ausgangstag bis zum Zeiger, ziel = (tag, alpha): der Zieltag wird hell, zusatz = ("6 PM", alpha) unter dem Zeiger, puls = Zeiger kurz groesser."""
    A = drei.AMBER; HV = KG._mix(A, drei.RED, rot); xr, yt = 1920 - 44, KG.UY - 22; dx = KG.UDX * G; x0 = xr - 26 * G - 7 * dx; y = yt + 22 * G; yy = y + 28 * G
    if tief is None: tief = max(marke[2] if marke is not None else 0.0, spanne[3] if spanne is not None else 0.0, zusatz[1] if zusatz else 0.0)
    o.plate((x0 - 26 * G, yt, xr, y + (46 + 58 * tief) * G), 0.88)
    o.line([(x0, yy), (x0 + 7 * dx, yy)], TEXT_DIM, 1.2 * G, 0.5)
    for i, s_ in enumerate(KG.TAGE):
        x = x0 + i * dx; w = float(np.clip(1.0 - abs(i - tagf), 0, 1)); mk = marke is not None and marke[0] == i and marke[2] > 0.5; z = ziel[1] if ziel is not None and ziel[0] == i else 0.0
        col = KG._mix(KG._mix(TEXT if mk else TEXT_DIM, TEXT, z), A, w); r0 = 4.5 if mk else 3.0 + 1.5 * z
        o.text((x, y - 8 * G), s_, "Inter-Bold.otf" if w > 0.5 or mk or z > 0.5 else "Inter-Medium.otf", int(round(19 * G)), col, 1.0, "m", 1.0, shadow=False)
        o.dot((x, yy), (r0 + (5.5 - r0) * w) * G, col, 1.0)
    xz = x0 + tagf * dx
    if spur is not None and spur[1] > 0.004 and abs(tagf - spur[0]) > 0.02: o.line([(x0 + spur[0] * dx, yy), (xz, yy)], A, 3.0 * G, spur[1])
    if abs(tagf - round(tagf)) > 0.004 or puls > 0: o.dot((xz, yy), 5.5 * G * (1.0 + 0.45 * puls), A, 1.0)
    if zusatz and zusatz[1] > 0.004: o.text((xz, y + 58 * G), zusatz[0], "Inter-Medium.otf", int(round(15 * G)), A, zusatz[1], "m", 1.0)
    if spanne is not None and spanne[3] > 0.004:
        a, b, txt, al, u = spanne; xa, xb = x0 + a * dx, x0 + a * dx + (b - a) * dx * u
        o.line([(xa, yy), (xb, yy)], HV, (3.0 + 2.0 * rot) * G, al)
        if u > 0.6: o.text(((xa + x0 + b * dx) / 2 - 20 * G, y + 44 * G), txt, "Inter-Bold.otf", int(round((15 + 3 * rot) * G)), HV, al * ramp(u, 0.6, 1.0), "m", 1.5)
    if marke is not None and marke[2] > 0.004:
        xm = x0 + marke[0] * dx; o.line([(xm, y + 34 * G), (xm, y + 70 * G)], HV, (2.0 + rot) * G, marke[2]); o.dot((xm, yy), (6.5 + 3 * rot) * G, HV, marke[2])
        o.text((xm, y + 76 * G), marke[1], "Inter-Bold.otf", int(round((17 + 4 * rot) * G)), HV, marke[2], "m", 2.0, shadow=False)


class Szene:
    name = "k08"; DUR = A1 - A0; out = "k08_mittwoch.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T
        self._k7 = None
        rl = np.random.default_rng(77); self.lw = []                                                       # Pilgerlichter auf allen Wegen bis zum Gelaenderand: dieselben Daten wie in k07
        for Wg in stadt.WEGE_LANG:
            P = np.array(Wg, float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); uf = np.arange(0.0, u[-1], 6.0)
            xf = np.interp(uf, u, P[:, 0]); yf = np.interp(uf, u, P[:, 1]); zf = stadt.weg_h(G, xf, yf) + 2.3; n = int(u[-1] / 9.0)
            self.lw.append((uf, xf, yf, zf, rl.uniform(0, uf[-1], n), rl.normal(0, 1.5, n), rl.uniform(3.0, 4.6, n)))
        self.p_pl = KG.Punkte(Wt, sum(len(w_[4]) for w_ in self.lw))
        self.J = J = np.array([Wt.jp[0], Wt.jp[1], HOF])
        # sein Weg: ueber den Oelberg herab – Kidron – Osttor – Suedhof (morgens herein, abends hinaus)
        L = [(a, b, float(G.h(a, b)) + 2.0) for a, b in stadt.WEGE[0][1:9]][::-1] + [(209.6, -6.5, HOF + 1), (*T.P(197, -12), HOF + 1), (*T.P(190, -78), HOF + 1), (J[0], J[1], HOF + 1)]
        self.ein, self.ein_u = KG.weg(L, 3.0); self.l_ein = R.lines(self.ein)
        self.p_bl = KG.Punkte(Wt, 13)
        self.oel = (560.0, 175.0, float(G.h(560, 175)) + 8)
        kx, ky = stadt.KAIPHAS; self.kh = (kx, ky, float(G.h(kx, ky)) + 11.0); self.haus7 = (kx, ky, float(G.h(kx, ky)) + 7.0)
        self.frag = [(a, b, float(G.h(a, b)) + 10.0) for a, b in FRAG]                                      # wo ist er nachts? Lk 21,37: "am Oelberg" – wo genau, sagt keine Quelle (drei Stellen am Hang = Annahme)
        self.l_such = [R.lines(KG.bogen(self.kh, f, 260 + 60 * i, 64)) for i, f in enumerate(self.frag)]
        # im Tempel: die Nahen als Figuren (weich ueber die Entfernung), Jesus und die Zwoelf in der Mitte
        # "surrounded by thousands" (Lk 21,38: "alles Volk machte sich frueh auf zu ihm, um ihn im Tempel zu hoeren"): im Umkreis von RM Metern ersetzt eine
        # dichte, zu ihm gewandte Menge die verstreute Hofmenge – innen (bis RF) echte Figuren, die zuhoeren, aussen Klotzfiguren (Kamera bleibt > 200 m entfernt).
        # Zahl = Annahme (das Wort des Sprechers; kein Zaehler im Bild).
        self.men = Wt.menge_um((J[0], J[1]), r_nah=RM, r_frei=RM, blick=(J[0], J[1]), n_max=1)             # raeumt nur den Kreis frei (keine eigenen Figuren)
        self.markt = K3.Marktvolk(Wt); Rs, _ = kante(SW, SO); r = np.random.default_rng(83); q = np.arange(-84, 85)
        gx, gy = np.meshgrid(q * 0.98, q * 0.85); gx = gx + 0.49 * (np.arange(len(q))[:, None] % 2); x = J[0] + gx.ravel() + r.normal(0, 0.16, gx.size); y = J[1] + gy.ravel() + r.normal(0, 0.16, gx.size)
        rad = np.hypot(x - J[0], y - J[1]); ys = -(x - SW[0]) * Rs.s + (y - SW[1]) * Rs.c; xl = x * T.c + y * T.s; yl = -x * T.s + y * T.c; mx = self.markt.xy
        # Nachbesserung: kein Kreis mit Kante – der dichte Kern hat einen unregelmaessigen Rand (R0 je Richtung, dazu grobes Rauschen), dahinter nimmt die
        # Dichte ueber rund 32 m weich bis auf die Dichte des uebrigen Hofs ab; wer zu nah an einem Menschen der Hofmenge stuende, entfaellt.
        th = np.arctan2(y - J[1], x - J[0]); R0 = 21.0 + 5.0 * np.sin(2 * th + 0.7) + 3.5 * np.sin(3 * th + 2.1) + 2.5 * np.sin(5 * th + 4.0)
        ns = 4.0 * np.sin(x * 0.21 + 1.3) * np.sin(y * 0.17 + 0.4) + 3.0 * np.sin(x * 0.09 - y * 0.13)
        pd = 1.0 - np.clip((rad + ns - R0) / 32.0, 0, 1); pd = pd * pd * (3 - 2 * pd)
        ok = (rad > 3.7) & (r.random(len(x)) < pd ** 1.4) & (ys > 64) & ~((xl > -42) & (xl < 180) & (np.abs(yl) < 60)) & stadt.inpoly(x, y, stadt.PLATT) & (stadt.dist_linie(x, y, np.concatenate([stadt.PLATT, stadt.PLATT[:1]])) > 19)
        x, y, rad = x[ok], y[ok], rad[ok]; mn = mx[np.hypot(mx[:, 0] - J[0], mx[:, 1] - J[1]) < 85.0].astype(np.float32)             # nicht in die Marktleute hinein
        if len(mn): ok = np.array([float(np.hypot(mn[:, 0] - a_, mn[:, 1] - b_).min()) > 1.1 for a_, b_ in zip(x, y)]); x, y, rad = x[ok], y[ok], rad[ok]
        vv = self.S.volk; vv = vv[np.hypot(vv[:, 0] - J[0], vv[:, 1] - J[1]) > RM][:, :2].astype(np.float32)                                  # die stehende Hofmenge ausserhalb des Kerns bleibt
        vv = vv[np.argsort(vv[:, 0])]
        def frei_(a_, b_):
            i0, i1 = np.searchsorted(vv[:, 0], [a_ - 0.75, a_ + 0.75]); return i0 == i1 or float(np.abs(vv[i0:i1, 1] - b_).min()) > 0.75
        ok = np.array([frei_(a_, b_) for a_, b_ in zip(x, y)]); x, y, rad = x[ok], y[ok], rad[ok]
        w = np.arctan2(J[1] - y, J[0] - x); nah = rad < RF; self.n_menge = (int(nah.sum()), int((~nah).sum()))
        F = [KG.pilger_figur(i, h=1.60 + 0.03 * i, frau=(i % 3 == 1), kind=(i == 5), nod=-0.04) for i in range(6)]
        self.m_hoerer = [R.mesh(f) for f in F]; self.hoerer = [(int(r.integers(0, 6)), innen.place(x[k], y[k], HOF, w[k] + r.normal(0, 0.14))) for k in np.where(nah)[0]]   # je Figur eine Matrix (kein Riesennetz)
        g = Geo(); xf, yf, wf = x[~nah], y[~nah], w[~nah] + r.normal(0, 0.2, int((~nah).sum())); n = len(xf); h = r.uniform(1.5, 1.75, n)
        pal = np.array([[0.86, 0.82, 0.72], [0.72, 0.62, 0.46], [0.55, 0.44, 0.33], [0.80, 0.76, 0.66], [0.42, 0.42, 0.50], [0.62, 0.36, 0.28]])
        col = pal[r.choice(6, n, p=[0.3, 0.22, 0.16, 0.2, 0.07, 0.05])] * (0.85 + 0.25 * r.random(n))[:, None]
        stadt.kisten(g, xf, yf, 0.19, 0.26, wf, np.full(n, HOF), HOF + h - 0.22, col.astype(np.float32), 0.0); stadt.oktaeder(g, xf, yf, HOF + h - 0.10, 0.13, 0.14, (0.62, 0.47, 0.36), 0.0)
        self.m_dicht = R.mesh(g)
        self.m_jes = R.mesh(KG.jesus_figur(arms=((0.15, 0.40), (0.95, 0.80)), turn=0.2)); bl = ((0.36, 0.48, 0.72), (0.44, 0.54, 0.74), (0.30, 0.40, 0.62), (0.52, 0.60, 0.76))
        self.m_jue = [R.mesh(KG.gewandfigur(1.62 + 0.03 * (i % 5), bl[i % 4], bart=(0.22, 0.17, 0.13) if i % 3 else (0.40, 0.34, 0.28), mantel=tuple(c * 0.8 for c in bl[(i + 1) % 4]) if i % 2 else None, turn=0.3 * math.sin(i * 1.9), nod=0.05)) for i in range(12)]
        self.jue = [(J[0] + (2.2 + 0.9 * (i % 2)) * math.cos(0.5236 * i + 0.3), J[1] + (2.2 + 0.9 * (i % 2)) * math.sin(0.5236 * i + 0.3)) for i in range(12)]
        # der Saal: im Obergeschoss des Nordfluegels (stadt.KAIPHAS_SAAL), die offene Seite ist die Nordwand des Hauses
        Rk = stadt.Rahmen(stadt.KAIPHAS, stadt.KAIPHAS_DREH); cx, cy = Rk.P(0.0, 16.45); self.dreh = math.pi + stadt.KAIPHAS_DREH
        self.MW = innen.place(cx, cy, float(stadt.KAIPHAS_SAAL[2]), self.dreh) @ innen.tr(-RW / 2, -RD / 2, 0.0); self.daz = 180.0 - math.degrees(stadt.KAIPHAS_DREH)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 16, 10); self.m_fern = R.mesh(g)
        self._raum(); self._kreuze(); self._kamera()

    @property
    def k7(self):
        """k07 als Gast in DERSELBEN Welt (erst angelegt, wenn die ersten Bilder gebraucht werden): zeichnet sein Schlussbild selbst."""
        if self._k7 is None:
            alt = KG.Welt; KG.Welt = lambda: self.W
            try: self._k7 = K7.Szene()
            finally: KG.Welt = alt
        return self._k7

    def W3(self, p): return tuple((self.MW @ np.array([p[0], p[1], p[2], 1.0]))[:3])
    def ML(self, x, y, z=0.0, ang=0.0, s=1.0): return self.MW @ innen.place(x, y, z, ang, s)
    def wk(self, k): return (*self.W3(k[:3]), k[3], k[4] + self.daz, k[5], k[6])

    def _kamera(self):
        J = self.J; kh = self.kh; tx, ty = TISCH[0] + 0.36, TISCH[1] + 0.05
        saal = [(607.9, (4.4, 3.7, 1.25, 11.0, -5, 13, 36)), (613.0, (4.3, 3.8, 1.20, 9.8, -3, 12, 36)), (618.6, (4.5, 3.9, 1.25, 9.4, 3, 12, 36)), (628.6, (5.4, 4.0, 1.45, 6.6, 12, 9, 36)), (635.4, (5.5, 4.0, 1.50, 6.2, 15, 8, 36)),
                (638.4, (5.6, 3.6, 1.30, 8.6, 12, 11, 36)), (645.0, (5.7, 3.5, 1.30, 7.6, 14, 10, 36)), (650.0, (5.6, 3.3, 1.30, 7.0, 13, 11, 36)), (653.4, (5.2, 3.2, 1.25, 7.0, 12, 13, 36)),   # Runde 5: flacherer Winkel – die Saeule der offenen Seite bleibt ausserhalb des Bildes
                (656.0, (tx - 0.1, ty - 0.12, 0.60, 2.7, 24, 60, 36)), (658.6, (tx - 0.1, ty - 0.12, 0.60, 2.6, 26, 62, 36)), (660.5, (4.5, 3.6, 1.30, 11.5, 28, 14, 36))]
        # Runde 5: EIN ruhiger Bogen um die Stadt (Azimut waechst stetig, < 15 Grad/s): Sued (k07) – der Oelberg kommt ins Bild – ueber dem Hof
        # ("thousands": 210–250 m, die ganze Menge im Bild) – weiter zum Haus des Hohepriesters; am Schluss derselbe Drehsinn bis auf die Anfangskamera von k09.
        d = self.daz
        self.K = [(590.5, K7_CAM), (593.5, (-60, -220, 40, 1450, 8, 26, 36)), (596.0, (150, -80, 45, 1300, 38, 22, 36)), (598.0, (240, -20, 48, 800, 62, 22, 36)),
                  (599.5, (J[0] + 5, J[1], HOF + 2, 210, 78, 27, 36)), (601.5, (J[0] + 5, J[1], HOF + 2, 250, 94, 26, 36)), (603.5, (150, -60, 50, 800, 119, 20, 36)),
                  (605.3, (kh[0], kh[1], kh[2] - 6, 420, 143, 34, 36)), (606.7, (*self.W3((4.5, 3.4, 1.3)), 55, 160, 22, 36))] + [(a, self.wk(k)) for a, k in saal] + \
                 [(661.9, (*self.W3((4.5, 3.4, 1.3)), 70, d + 44, 24, 36)), (663.6, (kh[0] + 40, kh[1] + 60, kh[2], 520, d + 69, 27, 36)), (665.6, (-120, -290, 40, 1380, d + 96, 25, 36)), (668.0, K9_CAM)]

    def cam(self, ta): return KG.fahrt(self.K, ta)

    # ---------------------------------------------------------------- der Saal im Haus des Hohepriesters
    def _raum(self):
        R = self.R; t = 0.38
        g = innen.raum(RW, RD, RH, wand=PUTZ, boden=BODEN, offen=("s",), tuer=("e", RD - (TY0 + TY1) / 2, TY1 - TY0, TH), decke="holz", blatt=False,
                       nischen=[("n", 1.95, 0.56, 1.45, 2.05), ("n", 7.25, 0.56, 1.45, 2.05), ("w", 3.25, 0.56, 1.45, 2.05)])
        self.tuer = g.tuer; nis = list(g.nischen)
        # Wandfelder (Stuck, bemalt wie in den Haeusern der Oberstadt): Platten 2,5 cm vor der Wand, Feld noch 1,5 cm davor; Gesims
        ROTF = (0.50, 0.19, 0.14); OCK = (0.70, 0.55, 0.30); GES = (0.86, 0.82, 0.72)
        def feld(wand, u0, u1, z0=0.62, z1=2.55):
            if wand == "n": innen.rbox(g, (u0, RD - 0.025, z0), (u1, RD, z1), OCK, 0.006); innen.rbox(g, (u0 + 0.09, RD - 0.040, z0 + 0.09), (u1 - 0.09, RD - 0.02, z1 - 0.09), ROTF, 0.006)
            elif wand == "w": innen.rbox(g, (0, u0, z0), (0.025, u1, z1), OCK, 0.006); innen.rbox(g, (0.02, u0 + 0.09, z0 + 0.09), (0.040, u1 - 0.09, z1 - 0.09), ROTF, 0.006)
            else: innen.rbox(g, (RW - 0.025, u0, z0), (RW, u1, z1), OCK, 0.006); innen.rbox(g, (RW - 0.040, u0 + 0.09, z0 + 0.09), (RW - 0.02, u1 - 0.09, z1 - 0.09), ROTF, 0.006)
        for a, b in ((0.30, 1.45), (2.45, 3.05), (5.95, 6.75), (7.75, 8.70)): feld("n", a, b)
        for a, b in ((0.45, 2.75), (3.75, 6.05)): feld("w", a, b)
        for a, b in ((0.45, 2.15), (4.25, 6.05)): feld("e", a, b)
        innen.rbox(g, (0.0, RD - 0.07, 2.78), (RW, RD, 2.92), GES, 0.02); innen.rbox(g, (0.0, 0.0, 2.78), (0.07, RD - 0.07, 2.92), GES, 0.02); innen.rbox(g, (RW - 0.07, 0.0, 2.78), (RW, RD - 0.07, 2.92), GES, 0.02)
        innen.rbox(g, (3.30, RD - 0.030, 1.12), (5.70, RD, 2.62), (0.34, 0.18, 0.19), 0.01); innen.rbox(g, (3.44, RD - 0.058, 1.26), (5.56, RD - 0.02, 2.48), (0.50, 0.29, 0.21), 0.01)      # Wandbehang
        for x in (3.62, 4.5, 5.38): innen.rbox(g, (x - 0.05, RD - 0.075, 1.36), (x + 0.05, RD - 0.05, 2.38), (0.70, 0.56, 0.30), 0.006)
        # Steinbaenke mit Polstern an Rueck- und Westwand
        pol = ((0.50, 0.20, 0.18), (0.36, 0.30, 0.46), (0.55, 0.42, 0.20))
        innen._kasten(g, (0.9, RD - 0.62, 0), (8.3, RD, 0.40), BANK); innen._kasten(g, (0, 0.9, 0), (0.62, RD - 0.62, 0.40), BANK)
        for i in range(5): innen.rbox(g, (1.05 + i * 1.45, RD - 0.60, 0.40), (2.35 + i * 1.45, RD - 0.05, 0.46), pol[i % 3], 0.02)
        for i in range(3): innen.rbox(g, (0.05, 1.1 + i * 1.5, 0.40), (0.60, 2.4 + i * 1.5, 0.46), pol[(i + 1) % 3], 0.02)
        # Saeulen an der offenen Seite (tragen die Balkendecke), Teppich, Tisch, Krug und Becher
        for x in (0.34, RW - 0.34): innen.put(g, innen.saeule(RH - 0.21, 0.19, (0.80, 0.76, 0.68)), x, 0.42)
        innen.add(g, innen.rug(4.4, 2.6, (0.46, 0.20, 0.16)), innen.tr(TISCH[0] + 0.3, TISCH[1], 0.0))
        innen.put(g, innen.table(1.7, 0.95, TISCH[2], innen.WOOD_D), TISCH[0], TISCH[1])
        innen.put(g, innen.krug(0.30), TISCH[0] - 0.62, TISCH[1] - 0.22, TISCH[2]); innen.put(g, innen.becher(), TISCH[0] - 0.42, TISCH[1] - 0.30, TISCH[2]); innen.put(g, innen.becher(), TISCH[0] - 0.74, TISCH[1] + 0.02, TISCH[2])
        innen.put(g, innen.krug(0.72, (0.60, 0.42, 0.30)), RW - 0.45, RD - 0.38); innen.put(g, innen.krug(0.62, (0.66, 0.46, 0.32), henkel=False), 0.38, 0.48 + 0.75)
        # Licht: zwei bronzene Lampenstaender, eine Lampe auf dem Tisch, zwei in den Nischen
        self.fl = []
        for (x, y, h_, a) in ((2.15, 1.50, 1.50, 0.6), (RW - 0.50, RD - 1.15, 1.40, 2.6)):
            ls = innen.lampenstaender(h_); innen.put(g, ls, x, y, 0.0, a); self.fl.append(self.W3((innen.place(x, y, 0.0, a) @ np.array([*ls.flamme, 1.0]))[:3]))
        la = innen.oellampe(); x, y = TISCH[0] - 0.60, TISCH[1] + 0.30; innen.put(g, la, x, y, TISCH[2], 0.4); self.fl.append(self.W3((innen.place(x, y, TISCH[2], 0.4) @ np.array([*la.flamme, 1.0]))[:3]))
        for k, (x, y, z) in enumerate(nis):
            if k < 2: innen.put(g, innen.oellampe(), x, y, z, -math.pi / 2)
            else: innen.put(g, innen.krug(0.30, (0.62, 0.46, 0.22)), x, y, z)
        # Gang hinter der Tuer (fuehrt zur Treppe im Westfluegel)
        x0 = RW + t; DK = (0.42, 0.39, 0.34)
        innen._kasten(g, (x0, 1.7, -0.30), (x0 + 3.2, 4.7, 0.0), tuple(c * 0.8 for c in BODEN)); innen._kasten(g, (x0, 1.5, -0.30), (x0 + 3.4, 1.7, 2.8), DK); innen._kasten(g, (x0, 4.7, -0.30), (x0 + 3.4, 4.9, 2.8), DK)
        innen._kasten(g, (x0 + 3.2, 1.7, -0.30), (x0 + 3.4, 4.7, 2.8), DK); innen._kasten(g, (x0, 1.5, 2.8), (x0 + 3.4, 4.9, 2.95), tuple(c * 0.7 for c in DK))
        self.m_raum = R.mesh(g); self.m_tuer = R.mesh(innen.tuer_antik(TY1 - TY0 - 0.024, TH - 0.045))
        # die Runde: 5 auf der Bank an der Rueckwand, 3 an der Westwand (Oberpriester und Aelteste; Zahl frei gewaehlt)
        kp = self.kpos = (6.15, 4.15); self.tuerp = (RW - 0.2, (TY0 + TY1) / 2)
        kleid = ((0.93, 0.91, 0.85), (0.90, 0.87, 0.78), (0.93, 0.91, 0.85), (0.86, 0.82, 0.70), (0.93, 0.91, 0.85), (0.88, 0.85, 0.76), (0.93, 0.91, 0.85), (0.84, 0.80, 0.70))
        ueb = ((0.62, 0.52, 0.34), None, (0.44, 0.30, 0.30), (0.56, 0.42, 0.34), None, (0.40, 0.42, 0.36), (0.50, 0.38, 0.52), None)
        sitz = [(1.7 + i * 1.45, RD - 0.36, -math.pi / 2) for i in range(5)] + [(0.36, 1.75 + i * 1.5, 0.0) for i in range(3)]
        # Runde 5: jeder Sitzende hat NK Kopfstellungen ueber SEINEN ganzen Blickbereich (Kaiphas – Tuer – Judas auf seinem Weg – Muenzen auf dem Tisch);
        # im Bild folgt der Blick dem Ziel (blick()). Kopfdrehung hoechstens 1,2 rad, der Oberkoerper neigt sich mit.
        self.koepfe = []; self.runde = []; self.NK = 13; self.mzziel = (TISCH[0] + 0.36, TISCH[1] + 0.06)
        ziele = [kp, self.tuerp, self.mzziel] + [tuple(q) for q in np.array([(RW + 2.4, 3.25), (RW - 0.3, 3.22), (7.55, 3.12), JZIEL])] + [tuple(np.array((7.55, 3.12)) + (np.array(JZIEL) - np.array((7.55, 3.12))) * f) for f in (0.25, 0.5, 0.75)]
        for i, (x, y, a) in enumerate(sitz):
            W_ = [float(np.clip(wrap(math.atan2(q[1] - y, q[0] - x) - a), -1.2, 1.2)) for q in ziele]; lo, hi = min(W_), max(W_); alt = i in (1, 4, 6); M = self.ML(x, y, 0.0, a); L = []
            for k in range(self.NK):
                tu = lo + (hi - lo) * k / (self.NK - 1); u = abs(tu - W_[0]) / max(hi - lo, 1e-6)
                f = KG.gewandfigur(1.66 + 0.03 * (i % 4), kleid[i], kopf=(0.95, 0.94, 0.90) if i % 3 != 1 else (0.72, 0.62, 0.44), kopfart="turban" if i % 3 == 0 else "bund", bart=(0.80, 0.79, 0.76) if alt else (0.26, 0.22, 0.19),
                                   ueberwurf=ueb[i], mantel=None if ueb[i] else (0.60, 0.50, 0.40) if i == 1 else None, sitz=0.46, turn=tu, nod=0.04 + 0.07 * (i % 2) - 0.05 * u, lean=0.03 + 0.05 * (i % 3) + 0.07 * u)
                L.append(R.mesh(f))
                if k == 0: hd = np.asarray(f.head); self.koepfe.append(tuple((M @ np.array([hd[0], hd[1], hd[2] + f.hr + 0.06, 1.0]))[:3]))
            self.runde.append((L, M, (x, y, a, lo, hi)))
        # Kaiphas steht: ruhig – redet (rechte Hand erhoben) – denkt (Hand am Bart); die Haltungen gehen in Stufen ineinander ueber
        PN = np.array([-0.02, 0.0, 0.05, 0.35, 0.05, 0.35]); PR = np.array([-0.08, 0.15, 0.10, 0.30, 1.05, 0.95]); PD = np.array([0.16, -0.10, 0.25, 1.90, 0.10, 0.35])
        def kfig(p): return R.mesh(KG.kaiphas_figur(nod=p[0], turn=p[1], arms=((p[2], p[3]), (p[4], p[5]))))
        self.k_rede = [kfig(PN + (PR - PN) * k / 8) for k in range(9)]; self.k_denk = [self.k_rede[0]] + [kfig(PN + (PD - PN) * k / 8) for k in range(1, 9)]
        # der Schatzmeister hinter dem Tisch: steht – beugt sich vor – zaehlt (die Hand geht die Reihe entlang)
        self.spos = (TISCH[0] + 0.40, TISCH[1] + 0.695, -math.pi / 2)
        self.mzx = lambda c: TISCH[0] + 0.05 + 0.068 * c; self.mzy = lambda r_: TISCH[1] - 0.02 + 0.08 * r_
        kw = dict(h=1.70, kleid=(0.88, 0.84, 0.74), kopf=(0.70, 0.60, 0.42), bart=(0.22, 0.19, 0.16), ueberwurf=(0.50, 0.40, 0.24))
        f0 = KG.gewandfigur(turn=-0.5, nod=0.05, **kw); h0 = np.asarray(f0.hands[1], float)
        sx, sy, sa = self.spos; self.s_t0 = t0 = float(np.clip(wrap(math.atan2(JZIEL[1] - sy, JZIEL[0] - sx) - sa), -1.1, 1.1))      # sein Blick zu Judas (wenn der am Tisch steht)
        self.s_blick = [R.mesh(KG.gewandfigur(turn=-0.5 + 1.6 * k / 10, nod=0.05, **kw)) for k in range(11)]                       # Kopf von -0,5 (zur Westbank) bis 1,1 (zur Tuer)
        def greif(c, u):
            z = np.array([self.mzx(c), self.mzy(1), TISCH[2] + 0.07]) - np.array([self.spos[0], self.spos[1], 0.0]); zf = np.array([-z[1], z[0], z[2]])       # Figur schaut nach -y: fx = -dy, fy = dx
            return KG.gewandfigur(turn=t0 * (1 - u), nod=0.05 + 0.40 * u, lean=0.34 * u, reach=(None, tuple(h0 + (zf - h0) * u)), **kw)
        self.s_steh = R.mesh(f0); self.s_ein = [R.mesh(greif(0, k / 5)) for k in range(1, 5)]; self.s_aus = [R.mesh(greif(9, k / 5)) for k in range(1, 5)]; self.s_zahl = [R.mesh(greif(c, 1.0)) for c in range(10)]
        # Judas: Blau = der Kreis um Jesus
        jk = dict(h=1.70, kleid=(0.30, 0.46, 0.80), bart=(0.20, 0.15, 0.11), guertel=(0.20, 0.26, 0.42), haar=(0.18, 0.13, 0.09), ueberwurf=(0.24, 0.36, 0.66), sandalen=(0.30, 0.20, 0.13))
        self.judas = KG.Geher(self.W, lambda ph: KG.gewandfigur(walk=ph, **jk), n=16, steh=KG.gewandfigur(arms=((0.15, 0.5), (0.95, 0.75)), turn=0.1, **jk))
        self.j_still = R.mesh(KG.gewandfigur(arms=((0.10, 0.30), (0.12, 0.35)), nod=0.10, **jk))
        self.jweg = np.array([(RW + 2.4, 3.25), (RW - 0.3, 3.22), (7.55, 3.12), JZIEL])
        # 30 Silberstuecke (drei Reihen zu zehn) und der Beutel
        g = Geo(); g.revolve([(0.0, 0.0), (0.024, 0.0), (0.026, 0.0025), (0.026, 0.0055), (0.023, 0.008), (0.020, 0.0065), (0.0, 0.0072)], 20, SILBER, 0.0); self.m_mz = R.mesh(g, instances=np.zeros((30, 7), np.float32))
        rj = np.random.default_rng(30).uniform(-0.005, 0.005, (30, 2)); self.mz = np.array([self.W3((self.mzx(i % 10) + rj[i, 0], self.mzy(i // 10) + rj[i, 1], TISCH[2] + 0.001)) for i in range(30)])
        g = Geo(); g.revolve(innen._chaikin([(0.0, 0.0), (0.085, 0.004), (0.105, 0.05), (0.085, 0.11), (0.030, 0.150), (0.024, 0.165), (0.050, 0.205), (0.0, 0.200)], 2), 16, (0.44, 0.31, 0.20)); g.revolve([(0.031, 0.150), (0.037, 0.158), (0.031, 0.166)], 12, (0.26, 0.18, 0.11))
        self.m_beutel = R.mesh(g)

    def _kreuze(self):
        """Gedankenbild: die 2.000 Kreuze an den Strassen (4 v. Chr., Motiv aus k02) – eigene kleine Kulisse fuer die Gedanken-Lupe."""
        R = self.R; g = Geo(); c = (0.20, 0.13, 0.10); g.box((-0.10, -0.10, 0), (0.10, 0.10, 3.1), c); g.box((-0.08, -0.85, 2.35), (0.08, 0.85, 2.55), c)
        n = 2000; i = np.arange(n); r = np.random.default_rng(4); reihe = i % 4; x = 6.0 + (i // 4) * 5.2 + r.normal(0, 0.5, n); y = np.where(reihe < 2, -1, 1) * (4.5 + 3.6 * (reihe % 2)) + r.normal(0, 0.4, n)
        I = np.stack([x, y, np.zeros(n), r.uniform(0.92, 1.08, n), np.ones(n), np.ones(n), np.ones(n)], 1).astype(np.float32); self.m_kr = R.mesh(g, instances=I); self.kr_I = I
        g = Geo(); g.quads([[(-200, -900, 0), (4000, -900, 0), (4000, 900, 0), (-200, 900, 0)]], (0.46, 0.38, 0.28)); g.quads([[(-200, -2.6, 0.02), (4000, -2.6, 0.02), (4000, 2.6, 0.02), (-200, 2.6, 0.02)]], (0.62, 0.54, 0.42)); self.m_krb = R.mesh(g)

    def gedankenbild(self, ta):
        R = self.R; R.env = dict(CR_ENV); R.lights = []; R.shadow(None); u = ramp(ta, 629.0, 636.0)
        cam = drei.Cam((60 + 30 * u, 0, 2.0), 46.0, 90 - 7, 7.0, 34); R.begin(cam, fog=0.0016); R.draw(self.m_krb); R.draw(R.instances(self.m_kr, self.kr_I))
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2; return Image.fromarray(a[:, x0:x0 + h].copy())

    # ---------------------------------------------------------------- die Welt
    def _morgen(self):
        """Schattenkarte zurueck auf das Morgenlicht (nach Bildern mit Sonnenlauf), fuer das k07-Schlussbild und das k09-Anfangsbild."""
        Wt = self.W; KG.licht(self.R); d = np.array(self.R.env["sunDir"], float); d0 = Wt._sch["dir"]
        if float(d0 @ d) / (np.linalg.norm(d0) * np.linalg.norm(d)) < 0.9999 or not Wt._sch["volk"]: Wt.schatten(True)

    def wegelichter(self, tw, a, cam):
        """Die Pilgerlichter auf allen Wegen bis zum Gelaenderand – dieselben wie in k07 (dessen Daten und Zeit)."""
        if a <= 0.01: return
        Q = []
        for (uf, xf, yf, zf, s0, lat, v) in self.lw:
            s_ = (s0 - v * tw) % uf[-1]; x_ = np.interp(s_, uf, xf); y_ = np.interp(s_, uf, yf); i_ = np.clip(np.searchsorted(uf, s_), 1, len(uf) - 1)
            dx = xf[i_] - xf[i_ - 1]; dy = yf[i_] - yf[i_ - 1]; dn = np.maximum(np.hypot(dx, dy), 1e-9)
            Q.append(np.stack([x_ - dy / dn * lat, y_ + dx / dn * lat, np.interp(s_, uf, zf), np.clip(s_ / 14.0, 0, 1) * np.clip((uf[-1] - s_) / 60.0, 0, 1)], 1))
        Q = np.concatenate(Q); dq = np.linalg.norm(Q[:, :3] - np.asarray(cam.eye)[None], axis=1)
        self.p_pl.draw(Q[:, :3], 2.6 * a * Q[:, 3] * np.clip(dq / 1500.0, 1.0, 5.0) ** 0.85, (1.0, 0.70, 0.30), emis=1.0)

    def start7(self, ta, t):
        """Die Nacht von k07, von k07 selbst gezeichnet (seine Zeit laeuft weiter) – mit DIESER Kamera und DIESER Uhr: bei 590,5 bildgleich mit dem Ende von k07."""
        k7 = self.k7; k7.cam_gast = self.cam; k7.uhr_gast = self.uhr
        self.R.lights = []; self.R.shadow(None); return k7.frame(ta - K7.A0)

    def k9(self, ta, t, cam):
        """Das Anfangsbild von k09 (Donnerstagmorgen, Licht und Hof wie dort bei 668,0) aus der LAUFENDEN Kamera: Ziel der letzten Lichtueberblendung;
        bei 668,0 steht die Kamera auf K9_CAM."""
        R = self.R; Wt = self.W; R.lights = []; R.shadow(None); t9 = ta - A1
        Wt.bild(cam, t9, vk=1.0, volk=True, kaiphas=False, leer=0.0, wege=1.0, sonne=K9_SONNE)
        Wt.schluss(cam, t9, 0.42); o = Overlay(cam); self.uhr(o, ta)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

    def tagwelt(self, cam, ta, t, **kw):
        """Stadt im Sonnenlauf: Licht, Himmel, Schatten folgen dem Tagesbruchteil; nachts Fensterlichter und die Lichter auf den Wegen."""
        R = self.R; Wt = self.W; R.lights = []; u = tagu(ta); gw = gewinn(u); el = KG.sonnenstand(u)[1]; dl = glatt((el + 4.0) / 12.0); tw = t + K7_DAUER
        if ta < 604.2 or ta > 663.8: Wt._sch["dir"] = -np.array(KG._richtung(*KG.sonnenstand(u)), float) if el > -3 else Wt._sch["dir"]          # im Zeitraffer wandern die Schatten in jedem Bild
        orig = KG.licht_misch
        def heller(R_, nacht, sonne=None):                                                                 # die Nacht bleibt lesbar (wie in k07): Mondlicht kraeftiger
            orig(R_, nacht, sonne); n = R_.himmel["nacht"]
            for k_, f in (("sunCol", 2.1), ("skyCol", 2.1), ("gndCol", 2.1), ("fogCol", 1.6), ("zenith", 1.3)): R_.env[k_] = tuple(v * (1 + (f - 1) * n) for v in R_.env[k_])
            for k_ in ("sunCol", "skyCol", "gndCol"): R_.env[k_] = tuple(v * gw for v in R_.env[k_])
            R_.env["fogCol"] = tuple(v * gw ** 0.5 for v in R_.env["fogCol"])
            if gw > 1.0:                                                                                   # Daemmerung: das stark angehobene Rot-Braun entsaettigen (kuehles Grau-Blau statt trueber Brauntoene)
                h_ = min(1.0, (gw - 1.0) / 0.8) * 0.75
                for k_ in ("sunCol", "skyCol", "gndCol", "fogCol", "zenith"):
                    c_ = R_.env[k_]; m_ = sum(c_) / 3.0; R_.env[k_] = tuple(a_ + (m_ * f_ - a_) * h_ for a_, f_ in zip(c_, (0.88, 0.97, 1.15)))
        KG.licht_misch = heller
        try: hell = Wt.bild(cam, tw, vk=0.2 + 0.8 * dl, kaiphas=False, tag=u, leer=1.0 - dl, volk=dl > 0.004, **kw)
        finally: KG.licht_misch = orig
        if dl < 0.99: R.ctx.depth_func = "<="; hell(1.0); R.draw(self.S.m_licht, emis=1.6 * (1 - dl)); R.ctx.depth_func = "<"; self.wegelichter(tw, 1 - dl, cam)
        hell(1.0); return hell, dl, tw

    def innen_an(self, cam):
        """Mitten im Bild von der Welt auf den Saal umschalten: Tiefe leeren (der Saal steht IM Hausblock des Stadtmodells und wird davor
        gezeichnet – die Nordwand ist aufgeschnitten), Innenlicht mit dem Schatten der ersten Lampe, kein Dunst."""
        R = self.R; p = R.prog
        R.ctx.depth_func = "1"; R.draw(self.m_fern, M=innen.tr(*cam.eye) @ innen.sc(2000.0, 2000.0, 2000.0), depth_only=True); R.ctx.depth_func = "<"      # Tiefe ueberall auf 'fern' (Farbe bleibt)
        p["inn"].value = 1.0; p["sunSh"].value = 0.0; p["fogD"].value = 0.0
        if R._sh is not None: p["shVP"].write(R._sh[0].T.astype("f4").tobytes()); p["shSoft"].value = R._sh[1]; p["shOn"].value = 1.0; R._shfbo[0].use(5)
        a = self.dreh; d = np.array([0.25, -0.60, 0.75]); d = np.array([d[0] * math.cos(a) - d[1] * math.sin(a), d[0] * math.sin(a) + d[1] * math.cos(a), d[2]]); d /= np.linalg.norm(d)
        p["sunDir"].value = tuple(d); p["sunCol"].value = IN_ENV["sunCol"]; p["skyCol"].value = IN_ENV["skyCol"]; p["gndCol"].value = IN_ENV["gndCol"]
        L = (self.lampen + [((0, 0, 0), 1.0, (0, 0, 0))] * 4)[:4]
        p["pl"].write(np.array([[l[0][0], l[0][1], l[0][2], l[1]] for l in L], "f4").tobytes()); p["plc"].write(np.array([l[2] for l in L], "f4").tobytes())

    # ---------------------------------------------------------------- Modell: Zeitraffer, Anflug und Schluss
    def modell(self, ta, t, cam):
        R = self.R; Wt = self.W; J = self.J; kh = self.kh; R.shadow(None)
        fa = KG.nah_anteil(cam, J, 260.0, 520.0) if ta < 604 else 0.0
        hell, dl, tw = self.tagwelt(cam, ta, t, **(dict(menge=self.men, menge_a=1.0) if ta < 604 else {}))
        if ta < 604 and dl > 0.004:
            # bei Tag: die dichte Menge um ihn (waechst mit dem Morgen wie die uebrige Hofmenge, Lk 21,38) und das Marktvolk zwischen den Staenden.
            # Annahme: nach der Vertreibung am Montag (k06, Mk 11,15) laeuft der Handel fuer die Festopfer an den folgenden Tagen wieder.
            Mz = Wt._zs(glatt(dl)); vk_ = 0.2 + 0.8 * dl; hell(vk_); R.draw(self.markt.m, M=Mz)
            hell(vk_ * 1.22); R.draw(self.m_dicht, M=Mz); hell(vk_ * 1.22)                         # etwas heller: dicht an dicht sieht man kaum hellen Boden – die Menge soll nicht als dunkler Fleck wirken
            for k, M in self.hoerer: R.draw(self.m_hoerer[k], M=Mz @ M)
            hell(1.0)
        if ta < 640:
            # die blaue Marke mit den Zwoelf: herein (u 0→1), steht, hinaus (1→0) – Dienstag im Flug, Mittwoch im Takt des Sprechers
            if ta < 595.3: u = ease(ramp(ta, 592.5, 593.1)) * (1 - ease(ramp(ta, 593.4, 594.0))); da = ramp(ta, 592.4, 592.7) * (1 - ramp(ta, 593.9, 594.2))
            else: u = ease(ramp(ta, 595.9, 598.0)) * (1 - ease(ramp(ta, 601.3, 603.4))); da = ramp(ta, 595.7, 596.2) * (1 - ramp(ta, 603.0, 603.6))
            if da > 0:
                s = u * self.ein_u[-1]; steht = ease(ramp(u, 0.94, 1.0)); ff = fa * ramp(u, 0.985, 1.0)
                def ort(s_): return np.array([np.interp(max(s_, 0.0), self.ein_u, self.ein[:, k_]) for k_ in range(3)])
                gz = float(np.clip(np.linalg.norm(np.asarray(cam.eye, float) - ort(s)) / 1000.0, 0.22, 1.4)); gro = (15.0 - 6.0 * u) * gz * (1 - 0.45 * ff)
                Pb = [ort(s)] + [(ort(s - 5.0 - 3.2 * i) + np.array([math.sin(i * 2.4) * 3.0, math.cos(i * 1.7) * 3.0, 0])) * (1 - steht) + np.array([self.jue[i][0], self.jue[i][1], HOF + 1.0]) * steht for i in range(12)]
                Pb = np.array(Pb); Pb[:, 2] += 2.4 * ff
                if ff > 0.01:                                                                              # nah: Jesus und die Zwoelf als Figuren
                    hell(1.15); R.draw(self.m_jes, M=innen.place(J[0], J[1], HOF, 0.4, ff))
                    for i, (x, y) in enumerate(self.jue): R.draw(self.m_jue[i], M=innen.place(x, y, HOF, math.atan2(J[1] - y, J[0] - x) + 0.5 * math.sin(i * 2.1), ff))
                hell(1.0); self.p_bl.draw(Pb, np.array([gro] + [gro * 0.42] * 12) * da, KG.BLAU, emis=0.6)
                R.line(self.l_ein, KG.BLAU, 3.2, 0.8 * da * (1.0 if 0.02 < u < 0.985 else 0.0), emis=2.0, to=u, frm=max(0.0, u - 0.22), depth="vorn", vor=0.02)
        else:
            for i, ln in enumerate(self.l_such): R.line(ln, KG.BLAU, 2.4, 0.8 * pulse(ta, 663.6 + 0.3 * i, 666.8, 0.4, 0.5), emis=2.0, to=ease(ramp(ta, 663.6 + 0.3 * i, 665.4 + 0.3 * i)), dash=14.0, depth="vorn", vor=0.02)
        hell(1.0); Wt.schluss(cam, tw, 0.42 * (0.4 + 0.6 * dl))
        o = Overlay(cam)
        if ta < 640:
            KG.schild(o, self.oel, "MOUNT OF OLIVES", pulse(ta, 595.9, 597.9, 0.3, 0.4), dx=-60, dy=-110, size=26)
            KG.schild(o, kh, "HOUSE OF THE HIGH PRIEST", ramp(ta, 604.0, 604.7) * (1 - ramp(ta, 606.6, 607.2)), dx=80, dy=-120, size=28, fill=AMBER, sub="location assumed · upper city")
        else:
            for i, f in enumerate(self.frag): blase.zeichne(o, cam, f, "k8_nacht", pulse(ta, 665.3 + 0.3 * i, 666.8, 0.3, 0.4), "l" if i % 2 == 0 else "r", 0.95)
        self.uhr(o, ta)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

    def uhr(self, o, ta):
        """Die Woche laeuft sichtbar: 590,5 (wie am Ende von k07: MON, "4 DAYS" rot) – die Tafel waechst, bei "Wednesday" (590,7) wird WED hell, der Zeiger
        gleitet im Takt des Sonnenlaufs ueber TUE (Dienstagmittag 593,2) nach WED (595,5, kurzer Puls), die Tafel geht zurueck. Am Schluss dasselbe
        von WED nach THU ("Thursday" 666,6); bei 668,0 steht sie genau wie am Anfang von k09 (THU, "6 PM")."""
        if 596.5 <= ta <= 665.8: KG.uhr(o, 3, 1.0, marke=(5, "PASSOVER", 1.0)); return
        if ta < 596.5:
            G = 1.0 + 0.7 * ease(ramp(ta, 590.5, 591.3)) * (1 - ease(ramp(ta, 595.8, 596.5))); a4 = 1.0 - ramp(ta, 590.5, 591.1); x = ramp(ta, 590.9, 595.5)
            uhr_lauf(o, 1.0 + 2.0 * (0.5 * x + 0.5 * glatt(x)), G, marke=(5, "PASSOVER", 1.0), spanne=(1, 5, "4 DAYS", a4, 1.0), rot=a4, tief=1.0,
                     ziel=(3, pulse(ta, 590.7, 595.4, 0.2, 0.2)), spur=(1, 0.9 * (1 - ramp(ta, 595.9, 596.4))), puls=pulse(ta, 595.3, 596.1, 0.2, 0.5))
        else:
            G = 1.0 + 0.7 * ease(ramp(ta, 665.8, 666.5)) * (1 - ease(ramp(ta, 667.35, 667.95))); x = ramp(ta, 666.5, 667.4)
            uhr_lauf(o, 3.0 + glatt(x), G, marke=(5, "PASSOVER", 1.0 - ramp(ta, 667.0, 667.5)), zusatz=("6 PM", ramp(ta, 667.4, 667.9)), tief=1.0,
                     ziel=(4, pulse(ta, 666.5, 667.3, 0.15, 0.2)), spur=(3, 0.9 * (1 - ramp(ta, 667.5, 667.9))), puls=pulse(ta, 667.3, 667.95, 0.15, 0.4))

    # ---------------------------------------------------------------- der Saal
    def judas_ort(self, ta):
        P = self.jweg; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        s = L[2] * ease(ramp(ta, 637.3, 641.2)) + (L[3] - L[2]) * ease(ramp(ta, 645.2, 647.4)); q, ang = KG.auf_weg(P, s)
        steht = not (637.3 < ta < 641.2 or 645.2 < ta < 647.4); return q, ang, s, steht

    def saal(self, ta, t, cam):
        R = self.R; kx, ky = self.kpos
        GB = self.gedankenbild(ta) if 629.0 < ta < 636.4 else None
        tz = ease(ramp(ta, 635.9, 637.2))                                                                    # die Tuer geht auf
        # Kaiphas: Richtung (zur Runde – dreht sich zur Tuer – zum Tisch) und Haltung
        aK = math.pi + 0.42 + 0.12 * math.sin(ta * 0.5); aT = math.atan2(self.tuerp[1] - ky, self.tuerp[0] - kx); aM = math.atan2(TISCH[1] - ky, TISCH[0] - kx) + 2 * math.pi
        (jx, jy), jang, js, jsteht = self.judas_ort(ta)
        aJ = math.atan2(jy - ky, jx - kx); dreh = ease(ramp(ta, 636.6, 638.2)); zur = ease(ramp(ta, 655.2, 656.6))                  # er wendet sich zur Tuer, folgt Judas mit dem Koerper, erst beim Zaehlen zum Tisch
        ang = aK + wrap(aJ - aK) * dreh; ang = ang + wrap(aM - ang) * zur
        wr = ease(ramp(ta, 618.7, 619.6)) * (1 - ease(ramp(ta, 628.5, 629.4))); wd = ease(ramp(ta, 629.5, 630.5)) * (1 - ease(ramp(ta, 635.4, 636.3)))
        mk = self.k_denk[int(round(wd * 8))] if wd > 0 else self.k_rede[int(round(wr * (0.86 + 0.14 * math.sin(ta * 2.4)) * 8))]
        MT = self.ML(self.tuer[0], self.tuer[1], 0.03, self.tuer[2] - 1.47 * tz)
        # der Schatzmeister: 654,0 beugt sich vor, 654,6–657,9 zaehlt (je Muenze 0,11 s), richtet sich wieder auf
        kn = (ta - 654.6) / 0.11; nm = int(np.clip(math.floor(kn) + 1, 0, 30)) if ta >= 654.6 else 0
        sx, sy, sa = self.spos; sb = -0.5 + (float(np.clip(wrap(math.atan2(jy - sy, jx - sx) - sa), -0.5, 1.1)) + 0.5) * ease(ramp(ta, 636.5, 637.4))      # der Schatzmeister sieht Judas an (Kopf folgt ihm)
        if ta < 654.0 or ta > 658.9: ms = self.s_blick[int(round((sb + 0.5) / 1.6 * 10))]
        elif ta < 654.6: ms = ([self.s_steh] + self.s_ein + [self.s_zahl[0]])[int(round(ease(ramp(ta, 654.0, 654.6)) * 5))]
        elif ta < 658.0: ms = self.s_zahl[int(np.clip(kn, 0, 29)) % 10]
        else: ms = ([self.s_zahl[9]] + self.s_aus[::-1] + [self.s_steh])[int(round(ease(ramp(ta, 658.0, 658.9)) * 5))]
        netze = [(self.m_raum, self.MW), (mk, self.ML(kx, ky, 0.0, ang)), (ms, self.ML(*self.spos[:2], 0.0, self.spos[2])), (self.m_tuer, MT)]
        for i, (L, M, (x, y, a, lo, hi)) in enumerate(self.runde):
            # Blick: zu Kaiphas – die Tuer geht auf: einer nach dem anderen dreht sich hin – ALLE folgen Judas mit Kopf und Oberkoerper, solange er im Raum
            # geht und spricht (bis 655) – beim Zaehlen (654,6–657,9) auf die Muenzen
            def w(q): return float(np.clip(wrap(math.atan2(q[1] - y, q[0] - x) - a), lo, hi))
            p1 = ease(ramp(ta, 636.2 + 0.09 * ((i * 5) % 8), 636.9 + 0.09 * ((i * 5) % 8))); p2 = ease(ramp(ta, 655.0 + 0.07 * i, 655.9 + 0.07 * i))
            tu = w(self.kpos) + (w((jx, jy)) - w(self.kpos)) * p1; tu = tu + (w(self.mzziel) - tu) * p2
            netze.append((L[int(round((tu - lo) / max(hi - lo, 1e-6) * (self.NK - 1)))], M))
        if ta > 636.4:
            if not jsteht: jm = self.judas.m[int((js / self.judas.schritt) % 1.0 * self.judas.n) % self.judas.n]; ja = jang
            else: jm = self.judas.ms if 647.4 <= ta < 650.6 else self.j_still; ja = jang if ta < 641.2 else jang + wrap(math.atan2(ky - jy, kx - jx) - jang) * ease(ramp(ta, 647.4, 648.1))
            if 641.2 <= ta < 645.2: ja = jang + wrap(math.atan2(ky - jy, kx - jx) - jang) * ease(ramp(ta, 641.2, 642.0))
            netze.append((jm, self.ML(jx, jy, 0.0, ja)))
        self.lampen = [innen.oellicht(self.fl[0], ta, 1.25, 9.5), innen.oellicht(self.fl[1], ta, 0.85, 7.5, nr=1), innen.oellicht(self.fl[2], ta, 0.50, 4.5, nr=2), (self.W3((4.5, -2.5, 3.0)), 12.0, (0.07, 0.085, 0.13))]
        R.shadow(self.lampen[0][0], netze, soft=0.06)
        self.tagwelt(cam, ta, t); self.innen_an(cam)
        for m_, M in netze: R.draw(m_, M=M)
        if nm > 0:
            I = np.zeros((nm, 7), np.float32); I[:, :3] = self.mz[:nm]; I[:, 3] = 1.0; I[:, 4:] = 1.0; k = nm - 1; u = float(np.clip((ta - 654.6 - k * 0.11) / 0.11, 0, 1))
            I[k, 2] += 0.05 * (1 - u) ** 2; I[k, 3] = 0.6 + 0.4 * u; R.draw(R.instances(self.m_mz, I), glow=(0.012, 0.012, 0.016))
        if ta > 653.6: R.draw(self.m_beutel, M=self.ML(TISCH[0] - 0.22, TISCH[1] + 0.10, TISCH[2], 0.0, ease(ramp(ta, 653.6, 654.3))))
        R.shadow(None)

        o = Overlay(cam); kh = self.W3((kx, ky, 1.95)); kf = self.koepfe
        # "they can't touch him in the temple" 608,8 · "and during the festival even less" 610,9 · "or the people will riot" 616,3
        blase.wechsel(o, cam, ta, [(608.9, 611.2, kf[1], "k8_tempel_nein", "l"), (611.0, 613.4, kf[6], "k8_fest_nein", "r"), (613.4, 615.6, kf[3], "k8_fest_nein", "l"), (616.2, 618.5, kf[2], "k8_aufruhr", "l"), (616.7, 618.5, kf[5], "k8_aufruhr", "r")], gross=0.82)
        KG.quelle(o, "MARK 14:2", pulse(ta, 613.2, 618.4, 0.35, 0.4))
        KG.schild(o, kh, "CAIAPHAS", pulse(ta, 619.2, 623.6, 0.3, 0.4), dx=110, dy=-90, size=28, fill=AMBER, dot=False)
        zitat(o, ["“IT IS BETTER FOR ONE MAN TO DIE", "THAN FOR THE WHOLE NATION TO PERISH.”"], "JOHN 11:50  ·  words the Gospel of John gives to Caiaphas", pulse(ta, 624.6, 629.6, 0.35, 0.4))
        # "he's doing the sums with 2,000 crosses" 632,4: Gedankenbild (Lupe an seinem Kopf) + Waage
        if GB is not None:
            a = pulse(ta, 630.0, 635.9, 0.5, 0.4); kpx = cam.px(self.W3((kx, ky, 1.80))); cx, cy = 520, 400
            if kpx is not None:
                for i, f in enumerate((0.30, 0.52, 0.72)): o.dot((cx + 215 + (kpx[0] - cx - 215) * f, cy + 60 + (kpx[1] - cy - 60) * f), 7 + 5 * (2 - i), (238, 232, 218), a * ramp(ta, 630.0 + 0.12 * (2 - i), 630.3 + 0.12 * (2 - i)))
            KG.lupe(o, GB, (cx, cy), 205, None, a, (238, 232, 218), "2,000 CROSSES", "4 BC  ·  Josephus, Jewish War 2.75", seite="u")
            blase.zeichne_px(o, (cx + 330, cy - 120), "k8_waage", pulse(ta, 632.3, 635.9, 0.3, 0.4), "l", 1.2)
        # Judas
        jh = self.W3((jx, jy, 1.86))
        if ta > 637.0:
            KG.schild(o, jh, "ONE OF THE TWELVE" if ta < 644.3 else "JUDAS", pulse(ta, 639.5, 643.9, 0.3, 0.3) if ta < 644.3 else pulse(ta, 645.4, 649.6, 0.3, 0.4), dx=90, dy=-120, size=28, fill=KG.BLAU_T, dot=False)
            blase.zeichne(o, cam, jh, "k8_muenze", pulse(ta, 647.4, 650.5, 0.25, 0.3), "r", 0.9)
            blase.zeichne(o, cam, jh, "frage", pulse(ta, 650.9, 653.4, 0.25, 0.3), "r", 0.85)
            KG.tafel(o, "MOTIVE UNKNOWN", None, pulse(ta, 651.4, 653.8, 0.3, 0.3))
        # 30 Silberstuecke: Zaehler, und jede Muenze blitzt kurz auf
        a = pulse(ta, 654.5, 660.0, 0.3, 0.4)
        if a > 0:
            KG.tafel(o, f"{max(nm, 1)}" if nm < 30 else "30 PIECES OF SILVER", "pieces of silver" if nm < 30 else None, a, farbe=(214, 220, 232), breite=470); KG.quelle(o, "MATTHEW 26:15", a)
            if 0 < nm and kn < 30.5:
                q = cam.px(tuple(self.mz[nm - 1])); b = 1.0 - float(np.clip((kn - (nm - 1)) / 1.0, 0, 1))
                if q is not None and b > 0: o.dot((q[0], q[1]), 3.0 + 7.0 * b, (255, 255, 255), 0.55 * b * a)
        self.uhr(o, ta)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.40)

    def frame(self, t):
        ta = A0 + t; d = 0.5; cam = self.cam(ta)
        def misch(a, b, u): return (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)
        # Zeituebergang (Runde 5): KEIN Bildwechsel am stehenden Ort mehr – Kamera und Uhr sind in beiden Bildern dieselben, gemischt wird nur das LICHT
        # (k07-Nacht -> Nacht des Tageslaufs, 590,6–592,0; danach daemmert der Dienstag). Am Schluss ebenso: Morgen des Tageslaufs -> Licht von k09.
        if ta < 590.6: return self.start7(ta, t)
        if ta < 592.0: return misch(self.start7(ta, t), self.modell(ta, t, cam), ease(ramp(ta, 590.6, 592.0)))
        if ta > 666.9: return misch(self.modell(ta, t, cam), self.k9(ta, t, cam), ease(ramp(ta, 666.9, 667.95)))
        if ta < T_IN - d or ta > T_OUT + d: return self.modell(ta, t, cam)
        if T_IN + d < ta < T_OUT - d: return self.saal(ta, t, cam)
        u = ease(ramp(ta, T_IN - d, T_IN + d)) if ta < 630 else 1.0 - ease(ramp(ta, T_OUT - d, T_OUT + d))   # die Nordwand loest sich auf / schliesst sich
        return misch(self.modell(ta, t, cam), self.saal(ta, t, cam), u)


if __name__ == "__main__": run(Szene())
