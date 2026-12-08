"""Gemeinsame Nahszene fuer c06 und c07: das Wohnzimmer (orte.wohnzimmer) mit den acht Personen als einzelne Netze,
damit jede Figur fuer sich aufleuchten kann. Innenlicht mit Schatten (orte.licht), Haende per reach= (nichts durchdringt
Tisch, Heft oder Blatt). Alles allgemeine Modelle – keine Portraets, Sitzordnung und Haltung angenommen."""
import math
import numpy as np
from drei import *
import innen as I, orte

AM = (1.0, 0.62, 0.18)
ADULTS = ("peter", "doris", "guenter", "petra"); KIDS = ("frank", "andreas", "sohn", "baby")
TZ = 0.76                                                # Oberkante Tischtuch
HEFT = (4.05, 2.40)                                      # wo die Zeitschrift auf dem Tisch liegt (Nordende, vor dem Besuch)
BLATT = (4.05, 1.70)                                     # Skizzenblatt zwischen den beiden Maennern
NG, T_GESTE = 1, 1.7                                     # (frueher: Umlauf wilder Gesten; Rueckmeldung 7: fast still – siehe pose("rede") und verlauf())

def _T(side, dx=0.39, dy=0.14, dz=0.0): return (dx, side * dy, TZ + 0.047 + dz)            # Hand auf der Tischplatte (Figurkoordinaten)
def _S(key, side):                                                                          # Hand im Schoss
    s = I.CAST[key]["h"] / 1.75; return (0.24 * s, side * 0.11 * s, 0.46 + 0.09 * s + 0.115 * s)

def _K(side, dx=0.33, dy=0.24):                                                             # Hand ruht nahe der Tischkante vor der Schulter, neben dem Teller
    """Ersetzt am Esstisch die Hand im Schoss: dort verschwand der Unterarm im herabhaengenden Tischtuch (Durchdringung)."""
    return (dx, side * dy, TZ + 0.047)

GR_P, GR_G = (0.56, 0.30), (0.46, 0.30)                  # "gruebeln": Rumpfneigung und Kopfsenken von Peter und Guenter
_KOPF = {}
def _am_kopf(key, lean, nod, off):
    """Punkt am Kopf (Figurkoordinaten) fuer eine Hand: off = Versatz im Kopfsystem (x vorn, y links, z oben)."""
    k = (key, round(lean, 3), round(nod, 3))
    if k not in _KOPF: _KOPF[k] = np.array(I.cast(key, sit=True, lean=lean, nod=nod).head, float)
    return tuple(_KOPF[k] + I.ry(lean + nod)[:3, :3] @ np.asarray(off, float))

def _world(x, y, z, a, p):
    return (I.place(x, y, z, a) @ np.array([p[0], p[1], p[2], 1.0]))[:3]

def _zu(x, y, a, p):
    """Kopfdrehung einer Figur am Platz (x, y, Blick a) zum Punkt p."""
    d = math.atan2(p[1] - y, p[0] - x) - a
    return max(-1.0, min(1.0, (d + math.pi) % (2 * math.pi) - math.pi))

def pose(name, key, x, y, a, u=0.0):
    """Haltung eines Erwachsenen am Tisch -> Argumente fuer I.cast. u = Phase 0..1 (nur "rede")."""
    mann = key in ("peter", "guenter"); L = lambda p: I.lokal(p, x, y, 0, a); mitte = (4.05, 2.0)
    if name == "alltag":
        return dict(peter=dict(lean=0.10, nod=0.05, turn=-0.12, reach=(_T(1), _K(-1))), doris=dict(lean=0.05, nod=0.08, turn=-0.35, reach=(_K(1), _T(-1))),
                    guenter=dict(lean=0.12, nod=0.05, turn=0.12, reach=(_K(1, 0.35, 0.23), _T(-1, 0.37, 0.19))), petra=dict(lean=0.04, nod=0.10, turn=0.35, reach=(_K(1, 0.31), _T(-1, 0.36, 0.15))))[key]
    if name == "leise":                                  # die Koepfe zusammen, Haende weit auseinander an der eigenen Tischkante
        if mann: return dict(lean=0.30, nod=0.02, turn=0.0, reach=(_T(1, 0.36, 0.20), _T(-1, 0.36, 0.20)))
        return dict(lean=0.10, nod=0.06, turn=_zu(x, y, a, (4.05, 1.65)) * 0.8, reach=(_K(1, 0.31), _T(-1, 0.34, 0.16)))
    if name == "rede":                                   # "we want out": fast still (Rueckmeldung 7). u = Staerke EINER kleinen Geste 0..1:
        if key == "peter":                               # Peter nickt einmal langsam
            return dict(lean=0.16 + 0.02 * u, nod=0.02 + 0.20 * u, turn=0.0, reach=(_T(1, 0.36, 0.19), _T(-1, 0.34, 0.22)))
        if key == "guenter":                             # Guenter hebt die Unterarme leicht an (Haende 6 cm ueber dem Tisch, etwas auseinander)
            return dict(lean=0.14 - 0.02 * u, nod=0.03, turn=0.0, reach=(_T(1, 0.35 + 0.02 * u, 0.20 + 0.03 * u, 0.065 * u), _T(-1, 0.36 + 0.02 * u, 0.21 + 0.03 * u, 0.055 * u)))
        return dict(lean=0.12, nod=0.02 + 0.10 * u, turn=_zu(x, y, a, (4.05, 1.65)) * 0.85, reach=(_K(1, 0.31), _T(-1, 0.36, 0.15)) if key == "doris" else (_K(1), _T(-1, 0.34, 0.17)))
    if name == "gruebeln":                               # "how do you get four children across that border": angestrengtes Nachdenken, nicht bei allen
        if key == "peter":                               # stuetzt den Kopf in beide Haende, die Ellbogen auf dem Tisch
            ln, nd = GR_P; return dict(lean=ln, nod=nd, turn=0.0, dx=-0.07, pole=((1.0, 0.35, -0.5), (1.0, -0.35, -0.5)),
                                       reach=(_am_kopf(key, ln, nd, (0.07, 0.165, 0.01)), _am_kopf(key, ln, nd, (0.07, -0.165, 0.01))))
        if key == "guenter":                             # stuetzt die Stirn auf eine Hand und reibt sie langsam (u = Versatz der Hand in m), die andere bleibt auf dem Tisch
            ln, nd = GR_G; return dict(lean=ln, nod=nd, turn=0.0, dx=-0.05, pole=(None, (1.0, -0.5, -0.6)), reach=(_K(1, 0.35, 0.23), _am_kopf(key, ln, nd, (0.170, -0.015 + u, 0.03))))
        if key == "doris": return dict(lean=0.08, nod=0.26, turn=-0.10, reach=(_K(1), _T(-1)))                # schaut vor sich auf den Tisch
        return dict(lean=0.04, nod=0.10, turn=0.35, reach=(_K(1, 0.31), _T(-1, 0.36, 0.15)))                  # Petra bleibt, wie sie sitzt (schaut zu den Kindern)
    if name == "heft":                                   # alle schauen auf die Zeitschrift
        tn = _zu(x, y, a, HEFT)
        if mann: return dict(lean=0.24, nod=0.34, turn=tn, reach=(_T(1, 0.34, 0.18), _K(-1)) if key == "peter" else (_K(1), _T(-1, 0.34, 0.20)))
        return dict(lean=0.20, nod=0.42, turn=tn, reach=(_K(1, 0.31), _T(-1, 0.35, 0.15)))
    if name == "skizze":                                 # ueber das Blatt gebeugt: einer zeichnet, einer zeigt
        tn = _zu(x, y, a, BLATT)
        if key == "peter": return dict(lean=0.30, nod=0.36, turn=tn, reach=(_T(1, 0.34, 0.22), L((BLATT[0] - 0.09, BLATT[1] - 0.03, TZ + 0.058))))
        if key == "guenter": return dict(lean=0.22, nod=0.38, turn=tn, reach=(_T(1, 0.33, 0.21), _T(-1, 0.33, 0.21)))      # Haende an der eigenen Tischkante (kein Haendchenhalten)
        return dict(lean=0.06, nod=0.10, turn=_zu(x, y, a, BLATT) * 0.7, reach=(_K(1, 0.31), _T(-1, 0.35, 0.15)))
    raise KeyError(name)

_POLE = lambda side: (-0.35, side * 0.75, -1.0)           # Vorgabe von innen.figur fuer den Ellbogen

def misch(ka, kb, u):
    """Zwei Haltungen weich mischen (u = 0..1, schon geglaettet): Zahlen linear (auch dx = Rutschen auf dem Stuhl), Ellbogenrichtung
    linear, Haende auf geradem Weg mit kleinem Bogen nach oben (damit eine Hand, die ueber den Tisch wandert, nicht durch Teller
    oder Tasse schleift)."""
    if u <= 0.0: return ka
    if u >= 1.0: return kb
    k = {}
    for n in set(ka) | set(kb):
        if n == "reach":
            r = []
            for pa, pb in zip(ka[n], kb[n]):
                pa, pb = np.asarray(pa, float), np.asarray(pb, float); d = float(np.linalg.norm(pb - pa)); q = pa + (pb - pa) * u
                q[2] += min(0.05, 0.5 * d) * math.sin(math.pi * u); r.append(tuple(q))
            k[n] = tuple(r)
        elif n == "pole":
            pa, pb = ka.get(n) or (None, None), kb.get(n) or (None, None)
            k[n] = tuple(tuple(np.asarray(a_ or _POLE(sd), float) * (1 - u) + np.asarray(b_ or _POLE(sd), float) * u) for a_, b_, sd in zip(pa, pb, (1, -1)))
        else: k[n] = ka.get(n, 0.0) + (kb.get(n, 0.0) - ka.get(n, 0.0)) * u
    return k

def verlauf(plan, key, x, y, a, ta, gest=None):
    """Haltung eines Erwachsenen am Tisch zur Zeit ta. plan = [(ta_beginn, name, dauer_des_wechsels), …] (aufsteigend; der erste
    Eintrag gilt von Anfang an). gest = {(name, key): funktion(ta) -> u} fuer pose(…, u). Wechsel sind langsame, weiche Bewegungen
    – nie ein Sprung (Rueckmeldung 7: kein Zucken in eine andere Haltung)."""
    gest = gest or {}; P = lambda nm: pose(nm, key, x, y, a, gest[(nm, key)](ta) if (nm, key) in gest else 0.0)
    kw = P(plan[0][1])
    for t0, nm, dur in plan[1:]:
        if ta <= t0: break
        kw = misch(kw, P(nm), ease((ta - t0) / dur) if dur > 0 else 1.0)
    return kw

def glocke(ta, t0, t1, halt=0.0):
    """Eine einzelne langsame Geste: 0 -> 1 -> 0 zwischen t0 und t1 (weich), dazwischen `halt` s gehalten."""
    r = (t1 - t0 - halt) / 2
    return min(ramp(ta, t0, t0 + r), 1 - ramp(ta, t1 - r, t1)) if r > 0 else 0.0

def kinder(an):
    """Plaetze und Haltungen der vier Kinder im Wohnzimmer: name -> (x, y, winkel, z, Argumente fuer I.cast). Koerperlogik: der Kleine
    sitzt hinten AUF dem Sofapolster, die Beine liegen ausgestreckt auf der Sitzflaeche (innen.figur macht das bei Kleinkindern von
    selbst); der Junge am Boden sitzt mit angezogenen Knien auf dem Teppich (frueher: Beinstummel im Teppich)."""
    tz = an["teppich"][2]; x2, y2, a2 = an["sofa"][2]; x1, y1, a1 = an["sofa"][1]
    return dict(frank=(x2, y2, a2, 0.0, dict(sit=True, seat=0.47, reach=(_S("frank", 1), _S("frank", -1)), nod=0.08, turn=-0.30, lean=0.02)),
                baby=(x1 - 0.09, y1 - 0.1, a1, 0.0, dict(sit=True, seat=0.474, legs_fwd=0.36, arms=((0.75, 0.75), (0.6, 0.95)), nod=0.15, turn=0.5)),
                andreas=(2.50, 2.10, -math.pi / 2, tz, dict(sit=True, seat=0.16 * 0.777, beine=((0.40, -0.19), (0.02, -0.19), math.pi), arms=((0.7, 0.8), (0.9, 0.5)), nod=0.35, lean=0.15)),   # Fersensitz (das alte Knien sah aus wie Sitzen in der Luft)
                sohn=(2.52, 0.92, math.pi / 2, tz, dict(sit=True, seat=0.0, beine=((0.27, 0.27), (0.52, -0.02)), arms=((0.9, 0.6), (1.0, 0.4)), nod=0.35, lean=0.2)))

def sitzend(key, x, y, a, z=0.0, dx=0.0, **kw):
    """Figur auf einem Platz (x, y, Blickwinkel a) -> (Geo, Kopfpunkt in Weltkoordinaten). dx = auf dem Stuhl nach vorn (+) /
    hinten (-) gerutscht (wer sich weit ueber den Tisch beugt, rutscht zurueck – sonst steckt der Bauch in der Tischkante)."""
    x, y = x + dx * math.cos(a), y + dx * math.sin(a)
    f = I.cast(key, **kw); g = Geo(); I.put(g, f, x, y, z, a)
    return g, _world(x, y, z, a, f.head)

def magazine():
    """Aufgeschlagene Illustrierte, 42 x 29 cm (Sinnbild – keine echte Seite). Nach der Bauregel: EIN Koerper, 1 cm hoch, die Seiten
    sind Tonwerte in einer einzigen Flaeche (5-mm-Raster), nichts liegt in duennen Schichten uebereinander. Unterkante 1,2 cm im Tisch."""
    w, d, z1, z0 = 0.21, 0.145, 0.010, -0.012; nx, ny = 84, 58; pap = np.array((0.86, 0.84, 0.78), np.float32)
    C = np.tile(pap, (ny, nx, 1)); E = np.full((ny, nx), 0.22, np.float32)
    X, Y = np.meshgrid((np.arange(nx) + 0.5) * 0.5 - 21.0, (np.arange(ny) + 0.5) * 0.5 - 14.5)                 # Zellmitten in cm
    def rect(x0, x1, y0, y1, col, e=0.22): m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); C[m] = col; E[m] = e
    rect(-0.5, 0.5, -15, 15, (0.70, 0.68, 0.63))                                                               # Falz
    rect(-19.5, -1.8, -4.5, 13.0, (0.30, 0.52, 0.80), 0.55); rect(1.8, 19.5, 1.0, 13.0, (0.34, 0.56, 0.82), 0.55)   # zwei Fotos: Himmel
    rect(-19.5, -1.8, -12.5, -6.5, (0.74, 0.72, 0.67)); rect(1.8, 10.0, -12.5, -1.0, (0.74, 0.72, 0.67)); rect(11.3, 19.5, -12.5, -1.0, (0.74, 0.72, 0.67))   # Textspalten als Tonflaechen
    for (bx, by, r, col) in ((-14.5, 6.5, 2.6, (0.90, 0.22, 0.15)), (-8.5, 9.0, 1.9, (0.95, 0.80, 0.22)), (-5.0, 2.5, 2.3, (0.95, 0.50, 0.12)), (-12.0, -0.5, 1.6, (0.30, 0.68, 0.40)),
                             (6.0, 8.5, 2.4, (0.88, 0.30, 0.50)), (12.5, 6.0, 1.8, (0.95, 0.85, 0.30)), (16.5, 10.0, 1.5, (0.85, 0.20, 0.15))):
        m = ((X - bx) / r) ** 2 + ((Y - by) / (r * 1.12)) ** 2 < 1.0; C[m] = col; E[m] = 0.75                    # Ballons als Farbflecken
        rect(bx - 0.5, bx + 0.5, by - r * 1.12 - 1.4, by - r * 1.12 - 0.4, (0.40, 0.28, 0.16), 0.4)             # Korb
    xs = np.linspace(-w, w, nx + 1); ys = np.linspace(-d, d, ny + 1); g = Geo()
    Q = np.array([[(xs[i], ys[j], z1), (xs[i + 1], ys[j], z1), (xs[i + 1], ys[j + 1], z1), (xs[i], ys[j + 1], z1)] for j in range(ny) for i in range(nx)], np.float32)
    g.quads(Q, C.reshape(-1, 3), E.reshape(-1))
    rim = (0.66, 0.64, 0.58)
    g.quads([[(-w, -d, z0), (w, -d, z0), (w, -d, z1), (-w, -d, z1)], [(w, -d, z0), (w, d, z0), (w, d, z1), (w, -d, z1)],
             [(w, d, z0), (-w, d, z0), (-w, d, z1), (w, d, z1)], [(-w, d, z0), (-w, -d, z0), (-w, -d, z1), (-w, d, z1)]], rim, 0.1)
    return g

def blatt(w=0.30, d=0.42):
    """Skizzenblatt auf dem Tisch: 6 mm ueber dem Tuch, Unterkante im Tisch (keine duenne Schicht); Bleistift liegt satt auf."""
    g = Geo(); z1 = 0.006; col = (0.90, 0.88, 0.80)
    g.quads([[(-w / 2, -d / 2, z1), (w / 2, -d / 2, z1), (w / 2, d / 2, z1), (-w / 2, d / 2, z1)]], col, 0.22)
    g.quads([[(-w / 2, -d / 2, -0.01), (w / 2, -d / 2, -0.01), (w / 2, -d / 2, z1), (-w / 2, -d / 2, z1)], [(w / 2, -d / 2, -0.01), (w / 2, d / 2, -0.01), (w / 2, d / 2, z1), (w / 2, -d / 2, z1)],
             [(w / 2, d / 2, -0.01), (-w / 2, d / 2, -0.01), (-w / 2, d / 2, z1), (w / 2, d / 2, z1)], [(-w / 2, d / 2, -0.01), (-w / 2, -d / 2, -0.01), (-w / 2, -d / 2, z1), (-w / 2, d / 2, z1)]], tuple(c * 0.8 for c in col), 0.1)
    return g

class Heim:
    def __init__(self, R, poses=("alltag",), besuch=False):
        self.R = R; g, an = orte.wohnzimmer(); self.an = an
        # Alltag auf dem Tisch: Teller mit Tasse (leicht eingesenkt, keine Fuge), zwei Flaschen in der Mitte (zwischen Blatt und Heft)
        for (x, y, a) in ((3.76, 1.62, 0.0), (3.76, 2.38, 0.0), (4.34, 1.68, math.pi), (4.34, 2.32, math.pi)): I.put(g, I.plate_set(), x, y, TZ - 0.001, a, 0.8)
        I.put(g, I.bottle(), 4.01, 2.05, TZ - 0.002); I.put(g, I.bottle((0.45, 0.30, 0.14)), 4.11, 2.01, TZ - 0.002)
        I.put(g, I.bausteine(), 2.50, 1.50, an["teppich"][2])                           # Spielzeug auf dem Teppich
        I.put(g, I.book((0.2, 0.3, 0.5)), 1.55, 1.45, 0.451, 0.3); I.put(g, I.paper(), 1.9, 1.62, 0.451, -0.2)
        self.room = R.mesh(g)
        self.fig, self.kopf = {}, {}
        def reg(name, gk):
            self.fig[name] = R.mesh(gk[0]); self.kopf[name] = tuple(gk[1] + np.array([0, 0, 0.20]))
        self.platz = {key: (x + 0.06 * math.cos(a), y, a) for key, (x, y, a) in zip(ADULTS, an["stuehle"])}
        for ps in poses:
            for key in ADULTS:
                x, y, a = self.platz[key]
                reg((ps, key), sitzend(key, x, y, a, sit=True, **pose(ps, key, x, y, a)))
        self.kinder = kinder(an)
        for key, (x, y, a, z, kw) in self.kinder.items(): reg(key, sitzend(key, x, y, a, z=z, **kw))
        if besuch:                                                                     # Verwandte aus dem Westen: an der Tuer / am Tisch
            kw = dict(h=1.68, coat=(0.22, 0.46, 0.56), legs=(0.22, 0.20, 0.22), hair=(0.52, 0.40, 0.22), skirt=1, style="dutt")
            bx, by, ba = 0.95, 3.35, -0.50                                              # in der Tuer, das Heft in der Hand
            f = I.figur(reach=((0.30, 0.16, 1.02), None), arms=((0.1, 0.2), (0.1, 0.2)), turn=-0.2, step=0.4, **kw); gg = Geo(); I.put(gg, f, bx, by, 0, ba)
            hp = _world(bx, by, 0, ba, f.hands[0]); I.put(gg, I.book((0.75, 0.25, 0.2), 0.20, 0.28, 0.014), hp[0] + 0.03, hp[1], hp[2] + 0.045, ba + 0.3)
            self.fig["besuch_tuer"] = R.mesh(gg); self.kopf["besuch_tuer"] = tuple(_world(bx, by, 0, ba, f.head) + np.array([0, 0, 0.20]))
            bx, by, ba = HEFT[0] - 0.02, 3.10, -math.pi / 2                             # am Kopfende des Tisches, eine Hand noch am Heft
            f = I.figur(reach=(None, I.lokal((HEFT[0] - 0.13, HEFT[1] + 0.17, TZ + 0.058), bx, by, 0, ba)), arms=((0.15, 0.3), (0.2, 0.2)), lean=0.34, nod=0.30, **kw); gg = Geo(); I.put(gg, f, bx, by, 0, ba)
            self.fig["besuch_tisch"] = R.mesh(gg); self.kopf["besuch_tisch"] = tuple(_world(bx, by, 0, ba, f.head) + np.array([0, 0, 0.20]))
            gm = Geo(); I.put(gm, magazine(), HEFT[0], HEFT[1], TZ, math.pi / 2); self.heft = R.mesh(gm)
        self._now = []

    def geste(self, key, ta):
        """Frueher: Netz der laufenden (wilden) Geste. Jetzt ruht die Haltung "rede"; kleine Gesten laufen ueber verlauf() + c06.Leben."""
        return self.fig[("rede", key)]

    def _mesh(self, pose_, key):
        m = self.fig.get((pose_, key)) or self.fig.get(("alltag", key))
        if m is None: m = next(v for kk, v in self.fig.items() if isinstance(kk, tuple) and kk[1] == key)
        return m

    def begin(self, cam, pose_="alltag", skip=(), extra=(), subst=None, kraft=1.0, cold=0.0, netze=()):
        """Licht (mit Schatten aller gezeigten Figuren) setzen und das Bild beginnen. subst = {name: netz} ersetzt einzelne Figuren
        (laufende Gesten), netze = weitere Schattenwerfer (Requisiten). cold = 0..1: kuehler, duesterer."""
        R = self.R; subst = subst or {}
        self._now = [(k, subst.get(k) or self._mesh(pose_, k)) for k in ADULTS if k not in skip] + [(k, self.fig[k]) for k in KIDS + tuple(extra) if k not in skip]
        orte.licht(R, self.an, [self.room] + [m for _, m in self._now] + list(netze), kraft=kraft * (1 - 0.12 * cold))
        if cold > 0:
            f = (1 - 0.26 * cold, 1 - 0.08 * cold, 1 + 0.34 * cold); R.lights = [(p, r, tuple(c * k for c, k in zip(col, f))) for p, r, col in R.lights]
        R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.10, 0.12, 0.18), skyCol=(0.10, 0.11, 0.16), gndCol=(0.04, 0.04, 0.055), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        R.hide = 0.0; R.begin(cam, fog=0.0, innen=True)

    def draw(self, glow=None):
        """glow: {name: staerke 0..1}; Namen: peter, doris, guenter, petra, frank, andreas, sohn, baby, besuch_tuer, besuch_tisch."""
        R = self.R; glow = glow or {}; R.draw(self.room)
        for key, m in self._now: R.draw(m, glow=tuple(c * glow.get(key, 0.0) for c in AM))

    def head(self, key, pose_="alltag"):
        return self.kopf.get((pose_, key)) or self.kopf.get(key) or self.kopf[("alltag", key)]

def label(o, cam, p3, lines, alpha=1.0, dy=-18, dx=0):
    """Namensschild an einem Kopf: dunkle Platte (lesbar auch vor heller Tapete), Zeilen von oben nach unten.
    lines: [(text, groesse, farbe, alpha)]; Zeilen mit alpha 0 nehmen keinen Platz ein."""
    q = cam.px(p3) if p3 is not None else None
    L = [l for l in lines if l[3] > 0.004]
    if q is None or alpha <= 0.004 or not L: return
    wd = max(font("Inter-Bold.otf", s).getlength(t) / QS + 1.6 * (len(t) - 1) for t, s, c, a in L) + 28; ht = sum(s + 9 for t, s, c, a in L) + 20
    x = min(max(q[0] + dx, wd / 2 + 20), W - wd / 2 - 20); y1 = q[1] + dy; y0 = max(y1 - ht, 16); y1 = y0 + ht
    o.plate((x - wd / 2, y0, x + wd / 2, y1), alpha * 0.92); y = y0 + 9
    for t, s, c, a in L:
        o.text((x, y), t, "Inter-Bold.otf", s, c, alpha * a, "m", 1.6, shadow=False); y += s + 9

def blende(a, b, u):
    """Zwei fertige Bilder weich ueberblenden (u = 0..1)."""
    if u <= 0.001: return a
    if u >= 0.999: return b
    return (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)
