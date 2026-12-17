"""r_hand_hof · Der Stabshof aus l_stimmen (Szene._hof, unveraendert aufgerufen – l_stimmen.py wird nicht geaendert), fuer r_hand am 26. 12. mit Schnee.
l_stimmen baut den Hof im Messines-Modell auf (640, 760) mit dem Gelaende W.H; hier steht er auf einer kleinen ebenen Schneeflaeche (W.H = 0, eigene Welt).
Schnee: von allen nach oben weisenden Flaechen des Hofnetzes (Daecher, Mauerkronen, Wagenladung, Holzstapel, Pferderuecken nicht – nur Flaechen ueber
0,25 m) wird eine 4 cm hoehere Schneekopie gelegt; Pfuetzen werden zu Eis, der Lehmweg zu zertretenem Schnee mit Lehm.
ANNAHME: gleicher Hof wie Mitte Dezember (l_stimmen), Schneelage wie im Graben am 26. 12. (graben.py); Pferde, Wagen, Maenner im Hof wie in l_stimmen."""
import types
import numpy as np
import drei, l_stimmen as LS
from drei import Geo

SCHNEE = np.array((0.86, 0.89, 0.95)); EIS = np.array((0.84, 0.86, 0.89))                                # grauweisses Eis

class _Welt:
    def H(self, x, y): return np.zeros(np.shape(x)) if np.ndim(x) else 0.0
    def __init__(self): self.w_ab = (np.array([[700.0, 700.0], [720.0, 690.0]]), np.array([0.0, 22.4]))

# Runde 12 (Nutzer 11:05-11:13: Hintergrund unsauber, v. a. die Kutsche; Soldaten links/rechts detaillierter):
#  - Schnee nur noch auf GROSSEN nach oben weisenden Flaechen (Dreieck > 0,012 m^2): vorher bekam jede Speiche, Felge und Runge des Wagens eine eigene
#    4 cm hoehere Schneekopie – das gab die zerfaserten weissen Splitter an den Raedern.
#  - mit maenner=False werden die fuenf Mengenfiguren (LF.mann, ohne Gesicht/Ausruestung) aus dem Hofnetz genommen; r_hand stellt dort ausgearbeitete
#    Landser hin (MAENNER: Ort relativ zum Hof, Blickwinkel, sitzt?) – Orte und Winkel wie in l_stimmen._hof.
MAENNER = ((-7.2, 3.4, -0.6, False), (-8.0, 4.6, -2.2, False), (-6.4, 5.0, 2.6, False), (-6.1, 3.6, 1.5707963, True), (-11.6, -7.0, 2.2, False))

def stabshof(R, seed=None, maenner=True):
    """Rueckgabe: Namensraum mit m_hof (mit Schnee), m_pfad, hof (fx, fy), tuer, kamin_h, melder(**kw) (Figur wie in l_stimmen)."""
    fang = []; alt = R.mesh
    def mesh(geo, *a, **k): m = alt(geo, *a, **k); fang.append((geo, m)); return m
    s = types.SimpleNamespace(R=types.SimpleNamespace(mesh=mesh, lines=R.lines), W=_Welt())
    s.melder = lambda **kw: LS.Szene.melder(s, **kw)
    LS.Szene._hof(s, np.random.default_rng(16) if seed is None else seed)                         # wie l_stimmen: der Hof bekommt dort den Zufallsgenerator der Szene
    geo = next(g for g, m in fang if m is s.m_hof); D = np.array(geo.data(), np.float32).reshape(-1, 3, 10)
    C = D[..., 6:9]; Z = D[..., 2]; zh = s.zh
    flach = (np.abs(Z - Z[:, :1]) < 1e-4).all(1); zr = Z[:, 0] - zh                                    # Pfuetzen: flache Scheiben 3,0 / 3,5 cm ueber dem Boden (Farben in l_stimmen koennen sich aendern)
    pf = flach & (np.abs(zr - 0.03) < 0.003) | flach & (np.abs(zr - 0.035) < 0.003)
    D[pf, :, 6:9] = EIS * np.where((np.abs(zr[pf] - 0.03) < 0.003)[:, None, None], 0.80, 1.02)          # Rand (aeussere Scheibe) etwas dunkler
    P = D[..., :3].astype(float); n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); ln = np.linalg.norm(n, axis=1); ok = ln > 1e-9; n[ok] /= ln[ok, None]
    fl = 0.5 * ln; oben = ok & (n[:, 2] > 0.45) & (Z.min(1) > zh + 0.25) & ~pf & (fl > 0.012)
    if not maenner:                                                                                    # die Mengenfiguren heraus (alle drei Ecken im Umkreis 0,6 m, unter 1,95 m)
        fx, fy = s.hof; weg = np.zeros(len(D), bool)
        for (dx, dy, _a, _s) in MAENNER: weg |= ((np.hypot(P[..., 0] - fx - dx, P[..., 1] - fy - dy) < 0.6).all(1) & (Z.max(1) < zh + 1.95))
        D = D[~weg]; oben = oben[~weg]; n = n[~weg]
    S = D[oben].copy(); S[..., :3] += (n[oben] * 0.04 + np.array((0, 0, 0.012)))[:, None, :]; S[..., 3:6] = n[oben][:, None, :]; S[..., 6:9] = SCHNEE * 0.98; S[..., 9] = 0.0
    g = Geo(); import innen as I; I.add(g, np.concatenate([D, S]).reshape(-1, 10)); s.m_hof_s = R.mesh(g)
    gp = next(g for g, m in fang if m is s.m_pfad); E = np.array(gp.data(), np.float32).reshape(-1, 3, 10); zz = E[..., 2].min(1)        # Weg: Lehm -> zertretener Schnee, Wasserflecken -> Eis
    E[..., 6:9] = np.where((zz > 0.08)[:, None, None], EIS * 0.95, SCHNEE * np.array((0.80, 0.79, 0.80))); s.m_pfad_s = R.mesh(E.reshape(-1, 10))
    return s
