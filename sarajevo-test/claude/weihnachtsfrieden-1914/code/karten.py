"""Gemeinsame Kartenstaende an den Uebergaben zwischen Szenen (damit beide Seiten bildgleich sind).
Uebergabe 152,0 s (c_aufbruch -> e_lechfeld): bayern(K, o, 1.0, route=0, lech=0) = ruhende Bayernkarte mit MUNICH.
e_lechfeld zeichnet danach die Strecke (route 0..1) und LECHFELD (lech 0..1) und taucht mit KG.Kartenflug(LECHFELD, …, BAYERN[:2], BAYERN[2], …, nord=…) ein."""
import gemein as KG, drei
from drei import AMBER, TEXT
MUENCHEN = (11.575, 48.137); LECHFELD = (10.857, 48.188); BAYERN = (11.30, 48.95, 5.4)          # lon0, lat0, Breite in Grad Laenge
FARBEN = lambda: {KG.Karte1914.D: (KG.FELDGRAU_T, 0.55)}; FLUSS = ("Donau", "Danube", "Rhein", "Rhine")
def bayern_bild(K, lon0=None, lat0=None, breite=None):
    b = BAYERN if lon0 is None else (lon0, lat0, breite); return K.bild(*b, FARBEN(), bayern=0.55, fluesse=FLUSS)
def bayern(K, o, a=1.0, route=0.0, lech=0.0, stand=None, loch=None, mu=1.0):
    """stand = (lon0, lat0, breite) waehrend eines Kartenflugs, sonst die ruhende Karte. -> px"""
    im, px = bayern_bild(K, *(stand or (None, None, None))); KG.karte_legen(o, im, a, loch); m, l = px(*MUENCHEN), px(*LECHFELD)
    if route > 0: KG.weg(o, [m, l], route, AMBER, a, 3.5)
    o.dot(m, 7, AMBER, a * mu, outline=(255, 255, 255)); o.text((m[0] + 16, m[1] - 40), "MUNICH", "Inter-Bold.otf", 26, AMBER, a * mu, "l", 2.5)
    if lech > 0: o.dot(l, 7, AMBER, a * lech, outline=(255, 255, 255)); o.text((l[0] - 16, l[1] - 40), "LECHFELD", "Inter-Bold.otf", 26, AMBER, a * lech, "r", 2.5)
    return px

# ---- Zuege auf Karten (Runde 3): eine Bahnstrecke wird nicht nur als Strich gezeigt, ein kleines Zugsymbol mit Rauchfahne faehrt sie sichtbar entlang.
import math
import drei
ZUG_AB, ZUG_AN = 150.6, 154.6                                    # Filmzeit: Abfahrt Muenchen, Ankunft Lager Lechfeld (dazwischen weich)
_ruhe = {}
def gleis(o, P, a=1.0, breite=3.0):
    """Bahnstrecke als Kartensignatur: dunkle Linie mit hellen Schwellenstrichen (P = Bildpunkte)."""
    if a <= 0.004: return
    o.line([tuple(p) for p in P], (24, 28, 36), breite + 2.0, a * 0.9); n = len(P)
    for i in range(n - 1):
        p, q = P[i], P[i + 1]; L = math.hypot(q[0] - p[0], q[1] - p[1]); k = max(1, int(L / 14.0))
        ua, ub = 0.0, 1.0                                        # nur die Schwellen im Bild zeichnen (tief im Kartenzoom ist die Strecke Millionen Bildpunkte lang: Minuten je Bild)
        for c, lo, hi in ((0, -40.0, drei.W + 40.0), (1, -40.0, drei.H + 40.0)):
            d = q[c] - p[c]
            if abs(d) < 1e-9:
                if not (lo <= p[c] <= hi): ua, ub = 1.0, 0.0
            else:
                t0, t1 = sorted(((lo - p[c]) / d, (hi - p[c]) / d)); ua, ub = max(ua, t0), min(ub, t1)
        if ua >= ub: continue
        for j in range(max(0, int(ua * k) - 1), min(k, int(ub * k) + 2)): u0, u1 = (j + 0.15) / k, (j + 0.55) / k; o.line([(p[0] + (q[0] - p[0]) * u0, p[1] + (q[1] - p[1]) * u0), (p[0] + (q[0] - p[0]) * u1, p[1] + (q[1] - p[1]) * u1)], (206, 212, 224), breite - 1.0, a * 0.85)
def zugsymbol(o, p, d, t, a=1.0, s=1.0, faehrt=1.0):
    """Kleines Zugsymbol an Bildpunkt p (Spitze der Lok), Fahrtrichtung d (Bildvektor), Filmzeit t (nur fuer die Rauchfahne), s = Groesse. Lok bernsteinfarben,
    drei Wagen hell; die Rauchfahne zieht hinter dem Schornstein nach hinten oben weg (reine Funktion der Zeit; faehrt = 0: der Rauch steigt senkrecht)."""
    if a <= 0.004: return
    n = math.hypot(d[0], d[1]) or 1.0; dx, dy = d[0] / n, d[1] / n; x, y = p; w = 11.0 * s
    for k in range(7):                                           # Rauch zuerst (liegt unter dem Zug)
        u = (t * 0.9 + k / 7.0) % 1.0; rx = x - dx * (9.0 * s + faehrt * 46.0 * s * u); ry = y - dy * (9.0 * s + faehrt * 46.0 * s * u) - (12.0 + 26.0 * u) * s
        o.dot((rx + 3.0 * s * math.sin(k * 2.1 + t * 1.3), ry), (4.0 + 9.0 * u) * s, (226, 228, 232), a * 0.55 * (1.0 - u) ** 1.3)
    q = (x, y)
    for k, (L, col) in enumerate(((22.0, AMBER), (18.0, (206, 212, 224)), (18.0, (206, 212, 224)), (18.0, (206, 212, 224)))):
        e = (q[0] - dx * L * s, q[1] - dy * L * s); o.line([q, e], (10, 15, 25), w + 4.0, a); o.line([q, e], col, w, a); q = (e[0] - dx * 4.0 * s, e[1] - dy * 4.0 * s)
    o.dot((x - dx * 8.0 * s, y - dy * 8.0 * s - 7.0 * s), 3.5 * s, (10, 15, 25), a)     # Schornstein
def zug_lage(t):
    """Anteil der Strecke Muenchen -> Lechfeld zur Filmzeit t (0 vor der Abfahrt, 1 nach der Ankunft, dazwischen weich an- und ausrollend)."""
    u = min(1.0, max(0.0, (t - ZUG_AB) / (ZUG_AN - ZUG_AB))); return u * u * (3.0 - 2.0 * u)
def zug_muenchen_lechfeld(o, t, px=None, a=1.0, K=None):
    """Gemeinsam fuer c_aufbruch (bis 152,0) und e_lechfeld (ab 152,0): Bahnstrecke Muenchen -> Lager Lechfeld und Zugsymbol mit Rauchfahne zur Filmzeit t auf der
    Bayernkarte. px = Abbildung (lon, lat) -> Bildpunkt des gerade gezeigten Kartenstands (Rueckgabe von bayern()/bayern_bild()); ohne px gilt die ruhende Karte.
    a = Deckkraft. Abfahrt 150,6 s, Ankunft 154,6 s; davor/danach steht der Zug am jeweiligen Ende. Die Strecke ist als gerade Verbindung vereinfacht (ANNAHME)."""
    if a <= 0.004: return
    if px is None:
        if "px" not in _ruhe: _ruhe["px"] = bayern_bild(K or KG.Karte1914())[1]
        px = _ruhe["px"]
    m, l = px(*MUENCHEN)[:2], px(*LECHFELD)[:2]; u = zug_lage(t); gleis(o, [m, l], a)
    p = (m[0] + (l[0] - m[0]) * u, m[1] + (l[1] - m[1]) * u); v = 4.0 * u * (1.0 - u); zugsymbol(o, p, (l[0] - m[0], l[1] - m[1]), t, a, 1.0, faehrt=min(1.0, 3.0 * v))
