"""k14 – Die Anklage vor Pilatus (17:25,0–19:18,2). Drehbuch Nr. 36–38: draussen die Anklaeger (eine kleine Gruppe Priester, nicht "das
juedische Volk"), drinnen der Angeklagte, Pilatus geht zwischen beiden hin und her (Joh 18,28–19,12); die drei Vorwuerfe (Lk 23,2);
"Bist du der Koenig der Juden?" – "Du sagst es", dann Schweigen (Mk 15,2–5); der Platz fuellt sich; Barabbas (Mk 15,6–15);
"… so bist du des Kaisers Freund nicht" (Joh 19,12); 2 300 km westlich Tiberius; die Beschwerde der Jerusalemer ueber Pilatus und die
Ruege des Kaisers (Philo, Legatio ad Gaium 299–305; die Liste "Bestechungen … Hinrichtungen ohne Urteil" ebd. 302; die Knueppel: Josephus,
Bell. 2.175–177, siehe k02); "ein paar Jahre spaeter": Abberufung 36/37 (Josephus, Ant. 18.88–89).
Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): Anfang 1045,0 (mitten im Satz "… and Pilate / walking back and forth between
the two", OHNE Schnitt aus k13), Ende 1158,2 (zwischen "… what will happen to him" 1157,9 und "Pilate has the prisoner brought out" 1158,5).

ANNAHMEN (im Bild dezent gekennzeichnet, wo sie eine Aussage tragen):
- Praetorium = Palast des Herodes; Platz, Terrasse und Tor im Osten sind Rekonstruktion des Modells (stadt.palast). Der Wechsel
  drinnen/draussen folgt Johannes; der Saal (Lupe) ist frei eingerichtet (Saeulen, roter Sockel, Amtsstuhl).
- Jesus ist waehrend dieser Szene DRINNEN (die Tonspur: "inside the palace, the accused"; erst danach "has the prisoner brought out").
  Die Barabbas-Wahl steht deshalb als zwei Lupen nebeneinander (Saal / Zelle); wo Barabbas einsass, ist unbekannt (Schild sagt es).
- Groesse der Menge unbekannt: etwa 300 Figuren ("a few hundred assumed"). Die Passah-Amnestie ist nur in den Evangelien bezeugt (Schild).
- Tiberius lebte seit 26 n. Chr. auf Capri; 2 300 km = Luftlinie Jerusalem–Rom. Der Seeweg der Briefe ist schematisch (gestrichelt).
- Pilatus: weisse Tunika, Toga mit Purpursaum (wie k02); die Soldaten rot (Rom), Jesus blau nur in Schrift/Ring.
python3 code/k14_anklage.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen, blase
import k_gemein as KG
from PIL import Image

A0, A1 = 1045.0, 1158.2
TAG0, TAG1 = 0.300, 0.372                        # frueher Morgen -> Vormittag (Sonnenhoehe etwa 18 -> 40 Grad)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)
# Uebergangskameras (Ziel = Mitte des Platzes + 2 m). Der Auftrag nannte az 120 bzw. 100: das schaut vom Palast ueber das Dach der Vorhalle
# (die Terrasse waere verdeckt). Gemeint ist der Blick von Osten AUF die Terrasse: az 300 bzw. 280 (sonst wie vereinbart).
K_13_14 = lambda h: (h[0], h[1], h[2] + 2.0, 60.0, 300.0, 26.0, 36.0)
K_14_15 = lambda h: (h[0], h[1], h[2] + 2.0, 90.0, 280.0, 34.0, 36.0)
PX, GX = -604.9, -612.4                          # Pilatus: an der Bruestung / im Tor verschwunden (x; y = Mitte der Terrasse)

# ---------------------------------------------------------------------------------------------- Symbole der Blasen
T_, R_, B_, G_ = blase.TINTE, blase.ROT, blase.BERN, blase.GRUEN
def _krone(d, P, s, dx=0.0, k=1.0, col=B_):
    d.polygon([P(dx - 0.85 * k, 0.55 * k), P(dx - 0.95 * k, -0.45 * k), P(dx - 0.42 * k, 0.05 * k), P(dx, -0.75 * k), P(dx + 0.42 * k, 0.05 * k), P(dx + 0.95 * k, -0.45 * k), P(dx + 0.85 * k, 0.55 * k)], fill=col, outline=T_)
    d.rectangle([*P(dx - 0.85 * k, 0.55 * k), *P(dx + 0.85 * k, 0.80 * k)], fill=T_)
def _s_krone(d, P, linie, s): _krone(d, P, s)
def _s_krone_frage(d, P, linie, s):
    _krone(d, P, s, -0.55, 0.78); w = max(2, int(s * 0.24))
    d.arc([*P(0.55, -0.85), *P(1.35, -0.05)], 180, 90, fill=T_, width=w); linie([(0.95, -0.05), (0.95, 0.25)], T_, w); q = P(0.95, 0.66); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=T_)
def _s_volk(d, P, linie, s):                     # "stirring up the people": Koepfe mit erhobenen Faeusten
    for x in (-0.95, 0.0, 0.95):
        d.ellipse([*P(x - 0.22, -0.20), *P(x + 0.22, 0.24)], fill=T_); d.pieslice([*P(x - 0.36, 0.26), *P(x + 0.36, 1.25)], 180, 360, fill=T_)
        linie([(x + 0.30, 0.50), (x + 0.42, -0.62)], R_, max(2, int(s * 0.16))); q = P(x + 0.42, -0.72); rr = s * 0.15; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=R_)
def _muenze(d, P, s, lorbeer=True):
    d.ellipse([*P(-0.82, -0.82), *P(0.82, 0.82)], fill=B_, outline=T_, width=max(2, int(s * 0.10)))
    d.ellipse([*P(-0.26, -0.50), *P(0.22, -0.02)], fill=T_); d.pieslice([*P(-0.50, 0.02), *P(0.42, 1.0)], 180, 360, fill=T_); d.polygon([P(0.18, -0.30), P(0.40, -0.20), P(0.18, -0.12)], fill=T_)   # Kopf im Profil
    if lorbeer: d.arc([*P(-0.36, -0.60), *P(0.30, 0.06)], 150, 330, fill=G_, width=max(2, int(s * 0.13)))
def _s_steuer(d, P, linie, s): _muenze(d, P, s); linie([(-0.95, 0.95), (0.95, -0.95)], R_, max(3, int(s * 0.26)))
def _s_caesar(d, P, linie, s): _muenze(d, P, s)
def _s_dusagst(d, P, linie, s):                  # "You say so": die Krone geht an den Frager zurueck (Pfeil)
    _krone(d, P, s, 0.50, 0.62); w = max(2, int(s * 0.18)); linie([(0.0, 0.62), (-0.85, 0.62)], T_, w); linie([(-0.55, 0.36), (-0.9, 0.62), (-0.55, 0.88)], T_, w)
def _s_still(d, P, linie, s):                    # Schweigen: geschlossener Mund
    linie([(-0.75, 0.0), (0.75, 0.0)], T_, max(3, int(s * 0.24)))
def _s_kette(d, P, linie, s):                    # gesprengte Kette: frei
    w = max(2, int(s * 0.20))
    for x, y in ((-0.72, 0.18), (0.72, -0.18)): d.ellipse([*P(x - 0.48, y - 0.30), *P(x + 0.48, y + 0.30)], outline=T_, width=w)
    for a in (-0.5, 0.0, 0.5): linie([(a * 0.3, -0.25 + abs(a) * 0.2), (a * 0.9, -0.85)], R_, max(2, int(s * 0.12)))
def _s_beutel(d, P, linie, s):                   # Bestechung: Geldbeutel
    d.ellipse([*P(-0.72, -0.25), *P(0.72, 0.95)], fill=B_, outline=T_, width=max(2, int(s * 0.10))); d.polygon([P(-0.30, -0.25), P(-0.48, -0.90), P(0.48, -0.90), P(0.30, -0.25)], fill=B_, outline=T_)
    linie([(-0.38, -0.30), (0.38, -0.30)], T_, max(2, int(s * 0.16)))
def _s_keule(d, P, linie, s):                    # die Knueppel (Bell. 2.176)
    linie([(-0.75, 0.80), (0.10, -0.10)], T_, max(3, int(s * 0.22))); linie([(0.10, -0.10), (0.70, -0.72)], T_, max(4, int(s * 0.46)))
def _s_schwert(d, P, linie, s):                  # Hinrichtungen ohne Urteil
    linie([(0.0, 0.95), (0.0, -0.55)], T_, max(3, int(s * 0.20))); d.polygon([P(-0.12, -0.55), P(0.0, -0.98), P(0.12, -0.55)], fill=T_); linie([(-0.45, 0.45), (0.45, 0.45)], R_, max(3, int(s * 0.20)))
def _s_ende(d, P, linie, s):                     # der leere Amtsstuhl, durchgestrichen
    w = max(2, int(s * 0.17)); linie([(-0.7, -0.1), (0.7, -0.1)], T_, w); linie([(-0.6, -0.1), (0.5, 0.85)], T_, w); linie([(0.6, -0.1), (-0.5, 0.85)], T_, w); linie([(-0.7, -0.1), (-0.7, -0.6)], T_, w); linie([(0.7, -0.1), (0.7, -0.6)], T_, w)
    linie([(-0.9, -0.9), (0.9, 0.9)], R_, max(3, int(s * 0.24)))
for n_, f_ in (("krone", _s_krone), ("krone_frage", _s_krone_frage), ("volk", _s_volk), ("steuer", _s_steuer), ("caesar", _s_caesar), ("dusagst", _s_dusagst), ("still", _s_still),
               ("kette", _s_kette), ("beutel", _s_beutel), ("keule", _s_keule), ("schwert", _s_schwert), ("ende", _s_ende)): blase.EXTRA["k14_" + n_] = f_

# ---------------------------------------------------------------------------------------------- Figuren
POSE = dict(                                      # (Arm links, Arm rechts, nod, turn, lean)
    steht=((0.05, 0.25), (0.05, 0.25), 0.05, 0.0, 0.0), hoert=((0.25, 1.35), (0.25, 1.35), 0.22, 0.0, 0.03), fragt=((0.05, 0.25), (1.15, 0.55), 0.05, 0.0, 0.04),
    staunt=((0.45, 0.95), (0.55, 1.05), -0.12, 0.0, -0.07), kinn=((0.20, 1.20), (0.95, 2.25), 0.20, 0.0, 0.0), bietet=((0.9, 0.35), (1.25, 0.25), 0.12, 0.0, 0.05),
    sorgt=((0.85, 0.45), (0.85, 0.45), 0.42, 0.0, 0.20), weicht=((0.30, 0.9), (0.30, 0.9), 0.10, 0.35, -0.08),
    k_steht=((0.05, 0.35), (0.05, 0.35), -0.22, 0.0, 0.0), k_zeigt=((0.05, 0.35), (2.05, 0.22), -0.34, 0.0, -0.03), k_ruft=((1.9, 0.5), (2.15, 0.22), -0.34, 0.0, -0.03))

def _mix(a, b, u): return tuple(_mix(x, y, u) if isinstance(x, tuple) else x + (y - x) * u for x, y in zip(a, b))

def pilatus(pose=None, walk=None):
    """Praefekt: weisse Tunika, Toga (Ueberwurf) mit Purpursaum, bartlos, kurzes Haar – wie in k02."""
    kw = dict(kopf=None, bart=None, haar=(0.26, 0.21, 0.16), haarstil="kurz", ueberwurf=(0.94, 0.92, 0.86), saum=(0.46, 0.12, 0.36), guertel=(0.46, 0.12, 0.36), sandalen=(0.34, 0.22, 0.14), falten=0.05)
    if walk is not None: return KG.gewandfigur(1.76, (0.95, 0.94, 0.90), walk=walk, **kw)
    al, ar, nod, turn, lean = pose; return KG.gewandfigur(1.76, (0.95, 0.94, 0.90), arms=(al, ar), nod=nod, turn=turn, lean=lean, **kw)

def priester(i, u=0.0):
    """Priester der Anklage (u 0..1: Arm zum Ruf erhoben)."""
    c = [(0.93, 0.91, 0.84), (0.88, 0.86, 0.78), (0.95, 0.94, 0.90), (0.84, 0.80, 0.70)][i % 4]; b = [(0.30, 0.26, 0.22), (0.55, 0.53, 0.50), (0.20, 0.16, 0.13), (0.72, 0.70, 0.68)][(i * 3) % 4]
    arms = _mix(((0.05, 0.3), (0.05, 0.3)), (((2.5, 0.45), (0.3, 0.9)) if i % 2 else ((0.3, 0.9), (2.4, 0.4))), u)
    return KG.gewandfigur(1.64 + 0.03 * (i % 5), c, kopf=(0.96, 0.95, 0.90), kopfart=("turban" if i % 3 else "bund"), bart=b, guertel=[(0.30, 0.34, 0.56), (0.50, 0.24, 0.22), (0.36, 0.44, 0.30)][i % 3],
                          schaerpe=(i % 2 == 0), arms=arms, nod=-0.18 - 0.1 * u, turn=0.12 * math.sin(i * 2.1))

def jesus(nod=0.10):
    """Der Angeklagte: die Haende vor dem Leib gebunden (Strick)."""
    g = KG.jesus_figur(reach=((0.17, 0.045, 0.93), (0.17, -0.045, 0.93)), nod=nod)
    for k in (-1, 1): innen.limb(g, (0.165, k * 0.075, 0.955), (0.165, k * 0.005, 0.955), 0.034, 0.034, (0.52, 0.42, 0.28), 10)
    innen.limb(g, (0.17, -0.02, 0.93), (0.19, 0.0, 0.62), 0.009, 0.009, (0.52, 0.42, 0.28), 6); return g

def barabbas(walk=None, kette=True):
    kw = dict(kopf=None, bart=(0.16, 0.12, 0.09), haar=(0.15, 0.11, 0.08), haarstil="lang", guertel=(0.26, 0.19, 0.13), sandalen=None, falten=0.06)
    if walk is not None: return KG.gewandfigur(1.78, (0.50, 0.37, 0.25), walk=walk, **kw)
    g = KG.gewandfigur(1.78, (0.50, 0.37, 0.25), reach=((0.20, 0.10, 0.90), (0.20, -0.10, 0.90)), nod=-0.05, **kw)
    if kette:
        for i in range(7): innen.limb(g, (0.20, -0.09 + 0.03 * i, 0.90 - 0.012 * (i % 2)), (0.20, -0.06 + 0.03 * i, 0.90 - 0.012 * ((i + 1) % 2)), 0.012, 0.012, (0.30, 0.30, 0.32), 6)
    return g

def tiberius():
    """Der Kaiser (um 70 Jahre alt) liest einen Brief: sitzend, Toga mit Purpur, Lorbeerkranz."""
    g = KG.gewandfigur(1.74, (0.95, 0.94, 0.90), kopf=None, bart=None, haar=(0.74, 0.74, 0.74), haarstil="kurz", ueberwurf=(0.50, 0.13, 0.38), saum=(0.80, 0.66, 0.30), sandalen=(0.34, 0.22, 0.14), sitz=0.47, haltend=True, nod=0.30)
    h = np.asarray(g.halt, float); innen.limb(g, (h[0], h[1] - 0.17, h[2] + 0.02), (h[0], h[1] + 0.17, h[2] + 0.02), 0.024, 0.024, (0.86, 0.80, 0.62), 10)                 # die Rolle
    g.quads([[(h[0] - 0.005, h[1] - 0.13, h[2] + 0.02), (h[0] - 0.005, h[1] + 0.13, h[2] + 0.02), (h[0] + 0.10, h[1] + 0.13, h[2] - 0.20), (h[0] + 0.10, h[1] - 0.13, h[2] - 0.20)]], (0.90, 0.86, 0.72))
    Hd = np.asarray(g.Hd, float); hr = g.hr
    for a in np.linspace(0.5, 2 * math.pi - 0.5, 15):                                                                                            # Lorbeer: Blaetter rund um den Hinterkopf
        p = Hd @ np.array([-math.cos(a) * hr * 1.02, math.sin(a) * hr * 1.02, hr * 0.42 + 0.10 * hr * math.cos(a), 1.0])
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.36, 0.52, 0.22), 0.0, 8, 5), innen.tr(*p[:3]) @ innen.sc(hr * 0.20, hr * 0.20, hr * 0.11))
    return g

def _saal():
    """Saal im Praetorium (frei eingerichtet): Marmorplatten, roter Sockel, Saeulen, Tor nach Osten (Tageslicht), Amtsstuhl und Tisch."""
    w, d, h = 11.0, 7.2, 4.8
    g = innen.raum(w, d, h, wand=(0.80, 0.72, 0.58), boden=(0.74, 0.71, 0.66), offen=("s",), tuer=("e", 3.6, 2.2, 3.2, 1.35), nischen=[("n", 2.6, 0.7, 1.5, 2.6), ("n", 8.4, 0.7, 1.5, 2.6)], platte=0.9)
    rot = (0.52, 0.15, 0.11)
    innen.rbox(g, (0.0, d - 0.03, 0.0), (w, d - 0.012, 1.25), rot, 0.0); innen.rbox(g, (0.012, 0.0, 0.0), (0.03, d, 1.25), rot, 0.0)                        # Sockel (Nord, West), steht 1–3 cm vor der Wand
    innen.rbox(g, (0.0, d - 0.045, 1.25), (w, d - 0.012, 1.33), (0.86, 0.72, 0.36), 0.0)
    for x in (1.2, 4.2, 6.9, 9.8): innen.put(g, innen.saeule(h - 0.12, 0.26, (0.88, 0.86, 0.82)), x, d - 0.75, 0.0)
    fl = []
    for (x, y) in ((0.9, 5.6), (10.1, 5.9)): st = innen.lampenstaender(1.45); innen.put(g, st, x, y, 0.0); fl.append((x + st.flamme[0], y + st.flamme[1], st.flamme[2]))
    for i, q in enumerate(g.nischen): innen.put(g, innen.krug(0.36, col=(0.62, 0.50, 0.30) if i else innen.TON), q[0], q[1], q[2])
    innen.rbox(g, (0.9, 2.7, 0.0), (2.6, 4.5, 0.22), (0.66, 0.63, 0.58), 0.02)                                                                  # Podest mit Amtsstuhl (sella curulis)
    for k in (-1, 1):
        innen.limb(g, (1.45, 3.6 + k * 0.26, 0.22), (2.05, 3.6 + k * 0.26, 0.70), 0.022, 0.022, (0.80, 0.66, 0.30), 8); innen.limb(g, (2.05, 3.6 + k * 0.26, 0.22), (1.45, 3.6 + k * 0.26, 0.70), 0.022, 0.022, (0.80, 0.66, 0.30), 8)
    innen.rbox(g, (1.42, 3.30, 0.70), (2.08, 3.90, 0.76), (0.50, 0.13, 0.20), 0.02)
    innen.put(g, innen.tisch_niedrig(0.8, 0.62), 1.6, 1.5, 0.0)
    for i, c in enumerate(((0.84, 0.78, 0.60), (0.70, 0.44, 0.28), (0.80, 0.74, 0.58))): innen.limb(g, (1.38, 1.36 + 0.13 * i, 0.66), (1.80, 1.42 + 0.13 * i, 0.66), 0.03, 0.03, c, 10)
    g.w, g.d, g.h = w, d, h; return g, fl

def _zelle():
    w, d, h = 3.6, 3.0, 2.7
    g = innen.raum(w, d, h, wand=(0.44, 0.42, 0.40), boden=(0.34, 0.32, 0.30), offen=("s",), tuer=("e", 1.5, 0.9, 1.95, 0.0), fenster=[("n", 2.7, 0.55, 2.0, 2.4)], platte=0.5)
    for i in range(4): innen.limb(g, (2.45 + 0.17 * i, d - 0.2, 2.0), (2.45 + 0.17 * i, d - 0.2, 2.4), 0.014, 0.014, (0.20, 0.20, 0.22), 6)                       # Gitter
    innen.put(g, innen.krug(0.28, henkel=False), 0.45, 2.5, 0.0)
    innen.rbox(g, (0.25, 0.9, 0.0), (0.95, 2.1, 0.06), (0.52, 0.45, 0.30), 0.02)                                                                # Strohmatte
    g.w, g.d, g.h = w, d, h; return g

def _villa():
    """Ein Zimmer der Villa auf Capri (frei): Marmor, Saeulen, Blick aufs Meer; Tisch mit Briefen, Korb mit Rollen."""
    w, d, h = 7.0, 5.2, 3.8
    g = innen.raum(w, d, h, wand=(0.84, 0.78, 0.66), boden=(0.80, 0.78, 0.74), offen=("s", "n"), platte=0.8, nischen=[("w", 2.6, 0.6, 1.3, 2.2)])
    innen.rbox(g, (0.012, 0.0, 0.0), (0.03, d, 1.1), (0.52, 0.15, 0.11), 0.0); innen.rbox(g, (w - 0.03, 0.0, 0.0), (w - 0.012, d, 1.1), (0.52, 0.15, 0.11), 0.0)
    for x in (0.5, 2.5, 4.5, 6.5): innen.put(g, innen.saeule(h - 0.1, 0.22, (0.90, 0.88, 0.84)), x, d - 0.1, 0.0)
    innen.rbox(g, (-0.3, d + 0.25, 0.0), (w + 0.3, d + 0.42, 0.85), (0.86, 0.84, 0.80), 0.02)                                                    # Bruestung der Terrasse
    g.quads([[(-900, d + 3, -40), (900, d + 3, -40), (900, d + 2500, -40), (-900, d + 2500, -40)]], (0.10, 0.30, 0.46))                         # das Meer
    g.tris([[(-260, d + 1500, -40), (-40, d + 1500, 70), (220, d + 1500, -40)]], (0.36, 0.42, 0.44))                                           # ferne Kueste (Sorrent), angedeutet
    innen.put(g, innen.table(1.5, 0.8, 0.72, col=innen.WOOD_D), 4.4, 2.6, 0.0)
    for i, c in enumerate(((0.86, 0.80, 0.62), (0.72, 0.46, 0.30), (0.82, 0.76, 0.58), (0.88, 0.84, 0.70), (0.66, 0.40, 0.26))): innen.limb(g, (3.95 + 0.2 * i, 2.40 + 0.07 * (i % 3), 0.75), (4.02 + 0.2 * i, 2.82 + 0.05 * (i % 2), 0.75), 0.028, 0.028, c, 10)
    kb = Geo(); kb.revolve([(0.20, 0.0), (0.22, 0.45), (0.21, 0.47)], 16, (0.46, 0.30, 0.16)); innen.put(g, kb, 5.9, 1.6, 0.0)                    # capsa: Korb mit Rollen
    for i in range(6): a = i * 1.05; innen.limb(g, (5.9 + 0.11 * math.cos(a), 1.6 + 0.11 * math.sin(a), 0.1), (5.9 + 0.12 * math.cos(a), 1.6 + 0.12 * math.sin(a), 0.62), 0.03, 0.03, (0.86, 0.80, 0.62), 8)
    innen.rbox(g, (2.55, 2.30, 0.0), (3.15, 2.90, 0.47), (0.50, 0.13, 0.20), 0.03)                                                              # Sitz
    st = innen.lampenstaender(1.4); innen.put(g, st, 0.8, 1.0, 0.0)
    g.w, g.d, g.h = w, d, h; return g

def _brief(o, x, y, col, alpha, gross=1.0):
    if alpha <= 0.004: return
    a, b = 15 * gross, 10 * gross
    o.plate((x - a, y - b, x + a, y + b), alpha, fill=(236, 228, 208), border=col, radius=3); o.line([(x - a, y - b), (x, y + 1), (x + a, y - b)], col, 2.0, alpha)

def _auf(P, u):
    P = np.asarray(P, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); s = float(np.clip(u, 0, 1)) * L[-1]
    return float(np.interp(s, L, P[:, 0])), float(np.interp(s, L, P[:, 1]))


class Szene:
    name = "k14"; DUR = A1 - A0; out = "k14_anklage.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S
        self.H = H = tuple(stadt.PALAST_HOF); self.zp = zp = H[2]; self.zt = zt = zp + 3.2; self.yT = yT = stadt.PALAST_TERRASSE[1]
        self._pm = {}; self._km = {}
        # Darsteller
        self.g_pil = KG.Geher(Wt, lambda ph: pilatus(walk=ph) if ph is not None else pilatus(POSE["steht"]), n=12, schritt=1.45)
        self.g_kai = KG.Geher(Wt, lambda ph: KG.kaiphas_figur(walk=ph) if ph is not None else KG.kaiphas_figur(), n=12, schritt=1.2)
        self.g_bar = KG.Geher(Wt, lambda ph: barabbas(walk=ph) if ph is not None else barabbas(kette=False), n=12, schritt=1.4)
        self.m_sold = R.mesh(KG.soldat_figur()); self.m_jes = [R.mesh(jesus(0.12)), R.mesh(jesus(-0.04))]; self.m_barz = R.mesh(barabbas()); self.m_tib = R.mesh(tiberius())
        self.B = B = KG.Buehne(Wt)
        B.rolle("pilatus", self._z_pil, fern=None); B.rolle("kaiphas", self._z_kai, fern=None); B.rolle("barabbas", self.g_bar, fern=None)
        # Priester: kleine Gruppe hinter (oestlich/noerdlich von) Kaiphas, Blick zur Terrasse
        r = np.random.default_rng(41); self.K0 = (-596.4, yT)
        self.pp = [(-594.2, yT + 1.3), (-594.0, yT - 0.9), (-592.6, yT + 2.6), (-592.4, yT + 0.3), (-592.5, yT - 2.0), (-591.0, yT + 3.8), (-590.8, yT + 1.5), (-590.9, yT - 0.8), (-589.3, yT + 2.7), (-589.4, yT + 0.2), (-594.3, yT + 3.6)]
        self.m_pr = []
        for u in (0.0, 0.34, 0.67, 1.0):
            g = Geo()
            for i, (x, y) in enumerate(self.pp): innen.put(g, priester(i, u), x, y, zp, math.atan2(yT - y, -604.0 - x) + 0.10 * math.sin(i * 1.7))
            self.m_pr.append(R.mesh(g))
        # Soldaten: am Tor, an den Treppen, auf dem Platz
        self.sold = [(-610.6, yT - 3.6, zt, 0.0), (-610.6, yT + 3.6, zt, 0.0), (-609.8, yT - 20.2, zp, -0.5), (-609.8, yT + 20.2, zp, 0.5), (-601.6, yT - 15.0, zp, 0.2), (-601.6, yT + 15.0, zp, -0.2)]
        # Menge: etwa 300 (Annahme). Die vordersten 60 als Figuren (3 Gruppen x 3 Armhaltungen), die uebrigen Klotzfiguren. Sie kommen nach und nach.
        P = []
        while len(P) < 300:
            c = np.array([r.uniform(-588.0, -568.5), r.uniform(yT - 28.5, yT + 28.5)])
            if all(np.hypot(*(c - q)) > 0.95 for q in P): P.append(c)
        P = np.array(P); P = P[np.argsort(np.hypot(P[:, 0] + 588.0, (P[:, 1] - yT) * 0.55))]; self.cp = P; n = len(P); self.ND = ND = 60
        arr = np.empty(n); arr[:ND] = 1079.0 + 9.5 * (np.arange(ND) / ND) + r.uniform(-0.8, 0.8, ND); rest = np.arange(ND, n); arr[rest] = 1084.0 + 22.0 * ((rest - ND) / (n - ND)) ** 0.9 + r.uniform(-2.0, 2.0, n - ND)
        frueh = r.choice(rest, 16, replace=False); arr[frueh] = 900.0; self.arr = arr                                                         # ein paar Fruehaufsteher stehen schon da
        ost = r.random(n) < 0.6; S0 = P.copy(); S0[ost, 0] = -565.2; S0[ost, 1] += r.normal(0, 4.0, ost.sum()); S0[~ost, 1] = np.where(P[~ost, 1] > yT, yT + 31.0, yT - 31.0); S0[~ost, 0] += r.normal(0, 3.0, (~ost).sum())
        self.cs = S0; self.cdur = np.hypot(*(P - S0).T) / 1.35
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.cc = pal[r.integers(0, 6, n)]
        self.p_volk = KG.Punkte(Wt, n, figur=True); self.grp = np.arange(ND) % 3; self.m_vg = []; self.tg = [float(arr[:ND][self.grp == k].max()) + 0.3 for k in range(3)]
        ARM = (None, ((1.5, 1.0), (0.1, 0.3)), ((2.75, 0.5), (0.1, 0.3)))
        self.cw = np.arctan2(yT - P[:ND, 1], -604.0 - P[:ND, 0]) + r.normal(0, 0.18, ND)
        for k in range(3):
            L = []
            for a in ARM:
                g = Geo()
                for i in np.where(self.grp == k)[0]:
                    ar_ = a if (a is None or i % 4) else (a[1], a[0])
                    innen.put(g, KG.pilger_figur(int(i), h=1.58 + 0.03 * (i % 6), frau=(i % 4 == 1), **({} if ar_ is None else dict(arms=ar_))), P[i, 0], P[i, 1], zp, self.cw[i])
                L.append(R.mesh(g))
            self.m_vg.append(L)
        self.rufer = [int(i) for i in (2, 9, 17, 26, 34, 45, 52)]
        # Innenraeume (Lupen)
        gs, self.fl_s = _saal(); self.m_saal = R.mesh(gs); self.sw, self.sd = gs.w, gs.d; self.m_zelle = R.mesh(_zelle()); self.m_villa = R.mesh(_villa())
        # Linien: der Satz der Anklaeger (rot) – von Kaiphas zu Pilatus und weiter nach Westen aus dem Bild
        self.l_satz = R.lines(KG.bogen((-598.4, yT, zp + 1.9), (PX, yT, zt + 1.85), 1.6, 32)); self.l_west = R.lines(KG.bogen((PX, yT, zt + 1.9), (-2600.0, yT + 160.0, 150.0), 40.0, 96))
        self.l_hin = R.lines(np.array([[PX, yT, zt + 0.06], [-611.6, yT, zt + 0.06]]))
        # Karte
        self.kv = (24.4, 36.7, 36.0); self._karte = None
        self.JER = (35.23, 31.78); self.ROM = (12.48, 41.89); self.CAPRI = (14.24, 40.55)
        self.see = [(35.23, 31.78), (34.89, 32.50), (33.6, 33.25), (31.0, 33.8), (27.5, 34.2), (24.4, 34.3), (21.0, 35.3), (18.2, 36.6), (16.4, 37.4), (15.72, 37.95), (15.62, 38.22), (15.55, 38.55), (15.1, 39.4), (14.5, 40.2), (14.24, 40.55)]

    # -------------------------------------------------------------------------------------------- Posen (weich, in Stufen zwischengespeichert)
    def _pose_mesh(self, cache, fn, a, b, u):
        u = round(float(np.clip(u, 0, 1)) * 5) / 5.0; key = (a, b, u) if 0 < u < 1 else ((a,) if u <= 0 else (b,))
        if key not in cache: cache[key] = self.R.mesh(fn(POSE[a] if u <= 0 else POSE[b] if u >= 1 else _mix(POSE[a], POSE[b], ease(u))))
        return cache[key]

    def _z_pil(self, x, y, z, ang, strecke=None, pose=("steht", "steht", 0.0)):
        if strecke is not None: self.g_pil.draw(x, y, z, ang, strecke); return
        self.R.draw(self._pose_mesh(self._pm, pilatus, *pose), M=innen.place(x, y, z, ang))

    def _z_kai(self, x, y, z, ang, strecke=None, pose=("k_steht", "k_steht", 0.0)):
        if strecke is not None: self.g_kai.draw(x, y, z, ang, strecke); return
        fn = lambda p: KG.kaiphas_figur(arms=(p[0], p[1]), nod=p[2], turn=p[3], lean=p[4])
        self.R.draw(self._pose_mesh(self._km, fn, *pose), M=innen.place(x, y, z, ang))

    # -------------------------------------------------------------------------------------------- Zeitablauf der Figuren
    def pil_aussen(self, ta):
        """Pilatus auf der Terrasse: (x, winkel, strecke | None, pose, sichtbar)."""
        def gang(t0, xa, xb, v):
            d = abs(xb - xa); t1 = t0 + d / v; u = ramp(ta, t0, t1); return xa + (xb - xa) * u, (0.0 if xb > xa else math.pi), d * u, t1
        MX = -609.2
        if ta < 1045.3: return PX, 0.0, None, ("steht", "steht", 0.0), True
        if ta < 1048.5:                                                                                   # "walking back and forth between the two"
            x, w, s, t1 = gang(1045.5, PX, MX, 1.5); return x, (math.pi if ta >= 1045.5 else math.pi * ease(ramp(ta, 1045.3, 1045.5))), (s if 1045.5 <= ta < t1 else None), ("steht", "steht", 0.0), True
        if ta < 1052.0:
            x, w, s, t1 = gang(1048.75, MX, PX, 1.5); return x, (0.0 if ta >= 1048.75 else math.pi * (1 - ease(ramp(ta, 1048.5, 1048.75)))), (s if 1048.75 <= ta < t1 else None), ("steht", "hoert", ramp(ta, t1, t1 + 0.6)), True
        if ta < 1072.7: return PX, 0.0, None, ("hoert", "hoert", 0.0), True                                # hoert die Anklage an
        if ta < 1077.2:                                                                                   # geht hinein ("Pilate takes a look at him")
            x, w, s, t1 = gang(1073.2, PX, GX, 2.0); return x, math.pi * ease(ramp(ta, 1072.7, 1073.2)), (s if 1073.2 <= ta < t1 else None), ("hoert", "steht", ramp(ta, 1072.7, 1073.1)), ta < t1
        if ta < 1085.5: return GX, 0.0, None, ("steht", "steht", 0.0), False
        if ta < 1089.6:                                                                                   # "Outside again"
            x, w, s, t1 = gang(1085.5, GX, PX, 2.0); return x, 0.0, (s if ta < t1 else None), ("steht", "steht", 0.0), True
        P_ = [(1089.6, "steht"), (1091.9, "kinn"), (1093.5, "bietet"), (1098.6, "steht"), (1107.6, "hoert"), (1113.0, "weicht"), (1119.0, "weicht"), (1143.0, "sorgt"), (1153.4, "sorgt"), (1154.4, "steht")]
        i = max(k for k in range(len(P_)) if P_[k][0] <= ta); a = P_[i - 1][1] if i else "steht"; b = P_[i][1]
        x = PX - 0.35 * ease(ramp(ta, 1113.0, 1113.8)) + 0.35 * ease(ramp(ta, 1143.0, 1144.0))             # der Satz trifft: ein Schritt zurueck
        return x, 0.0, None, (a, b, ramp(ta, P_[i][0], P_[i][0] + 0.7)), True

    def kai(self, ta):
        """Kaiphas vor seiner Gruppe: tritt vor (1063,2), zeigt hinauf (Vorwuerfe), ruft den Satz (1110,7–1118,6)."""
        x0, x1 = self.K0[0], self.K0[0] - 2.1; u = ramp(ta, 1063.2, 1065.0)
        if 0 < u < 1: return x0 + (x1 - x0) * u, 2.1 * u, None
        x = x0 if u <= 0 else x1
        P_ = [(0.0, "k_steht"), (1065.7, "k_zeigt"), (1073.6, "k_steht"), (1110.7, "k_ruft"), (1114.4, "k_zeigt"), (1118.8, "k_steht")]
        i = max(k for k in range(len(P_)) if P_[k][0] <= ta); return x, None, (P_[i - 1][1] if i else "k_steht", P_[i][1], ramp(ta, P_[i][0], P_[i][0] + 0.6))

    def bar_weg(self, ta):
        """Barabbas kommt frei (1109,2): aus dem Tor, ueber die Terrasse, die Suedtreppe hinab, in die Menge."""
        zt, zp, yT = self.zt, self.zp, self.yT
        L = np.array([(-611.9, yT), (-607.2, yT - 1.5), (-607.6, yT - 12.6), (-609.6, yT - 13.2), (-609.6, yT - 19.2), (-606.0, yT - 21.5), (-594.0, yT - 20.0), (-587.5, yT - 17.0)])
        u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); s = float(np.clip((ta - 1109.2) * 1.75, 0, u[-1])); q, w = KG.auf_weg(L, s)
        d = yT - 13.0 - q[1]; z = zt if d <= 0 else max(zp, zt - 0.4 * math.ceil(min(d, 5.6) / 0.8)) if d < 5.61 else zp
        return q[0], q[1], z, w, s, s >= u[-1] - 1e-6

    # -------------------------------------------------------------------------------------------- Innenbilder (Lupen)
    def _innen(self, lc, teile, lights, env, sch_dir=(0, 0, -1), sch_fov=150.0):
        R = self.R; e0, l0 = dict(R.env), list(R.lights); R.lights = lights; R.shadow(lights[0][0], teile, dir=sch_dir, fov=sch_fov, soft=0.06); R.env = env
        R.begin(lc, fog=0.0, innen=True)
        for m in teile: (R.draw(m[0], M=m[1]) if (isinstance(m, tuple) and len(m) == 2 and isinstance(m[1], np.ndarray)) else R.draw(m))
        a = R.end(None, bloom=0.4, thr=1.0, vig=0.0); R.env, R.lights = e0, l0; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def saalbild(self, ta, art="verhoer"):
        """Der Saal: Jesus gebunden zwischen zwei Soldaten; im Verhoer tritt Pilatus durch das Tor (Osten, Tageslicht). Gibt (Bild, {name: (u, v)}) zurueck."""
        w, d = self.sw, self.sd; jx, jy = 4.6, 3.6; teile = [self.m_saal]
        teile.append((self.m_jes[1 if 1077.0 < ta < 1080.4 else 0], innen.place(jx, jy, 0.0, 0.0)))
        for (x, y) in ((jx - 1.0, jy - 0.95), (jx - 1.0, jy + 0.95)): teile.append((self.m_sold, innen.place(x, y, 0.0, 0.0)))
        k = {}
        if art == "verhoer":
            px = w + 0.6 - 4.0 * ramp(ta, 1075.6, 1077.6) + 4.0 * ramp(ta, 1084.9, 1086.6); geht = (1075.6 < ta < 1077.6) or (1084.9 < ta < 1086.6); ang = math.pi if ta < 1084.6 else math.pi * (1 - ease(ramp(ta, 1084.6, 1084.9)))
            if geht: m = self.g_pil.m[int(((w + 0.6 - px) / self.g_pil.schritt) % 1.0 * self.g_pil.n) % self.g_pil.n]
            else:
                P_ = [(0.0, "steht"), (1076.9, "fragt"), (1078.9, "steht"), (1082.9, "staunt"), (1084.5, "steht")]; i = max(q for q in range(len(P_)) if P_[q][0] <= ta)
                m = self._pose_mesh(self._pm, pilatus, P_[i - 1][1] if i else "steht", P_[i][1], ramp(ta, P_[i][0], P_[i][0] + 0.5))
            teile.append((m, innen.place(px, jy, 0.0, ang))); k["pilatus"] = (px, jy, 1.92)
            lc = Cam((5.9, 3.5, 1.30), 8.6, 356.0 + 5.0 * ramp(ta, 1075.0, 1086.5), 5.0, 30.0)
        else: lc = Cam((jx - 0.2, jy, 1.22), 6.4, 8.0, 5.0, 28.0)
        k["jesus"] = (jx, jy, 1.90)
        F = self.fl_s; L = [((w - 0.9, 3.6, 2.7), 16.0, (1.25, 1.18, 1.05)), innen.oellicht(F[0], ta, 0.75, 9.0, nr=0), innen.oellicht(F[1], ta, 0.6, 8.0, nr=1), ((5.0, 0.6, 3.6), 12.0, (0.42, 0.44, 0.50))]
        env = dict(sunDir=(0.5, -0.4, 0.75), sunCol=(0.10, 0.10, 0.10), skyCol=(0.20, 0.20, 0.23), gndCol=(0.10, 0.09, 0.08), stars=0.0, fogCol=(0.78, 0.74, 0.68), zenith=(0.78, 0.74, 0.68))
        im = self._innen(lc, teile, L, env, sch_dir=(-1.0, 0.0, -0.35), sch_fov=140.0)
        return im, {n: ((q[0] - 960) / 540.0, (q[1] - 540) / 540.0) for n, q in ((n, lc.px(p)) for n, p in k.items()) if q is not None}

    def zellenbild(self, ta):
        lc = Cam((1.75, 1.5, 1.15), 5.6, 352.0, 5.0, 28.0)
        L = [((2.7, 2.55, 2.25), 9.0, (0.80, 0.88, 1.05)), ((1.8, 0.3, 2.2), 7.0, (0.26, 0.24, 0.24))]
        env = dict(sunDir=(0.2, -0.5, 0.8), sunCol=(0.03, 0.03, 0.04), skyCol=(0.10, 0.10, 0.12), gndCol=(0.05, 0.05, 0.05), stars=0.0, fogCol=(0.03, 0.03, 0.04), zenith=(0.03, 0.03, 0.04))
        return self._innen(lc, [self.m_zelle, (self.m_barz, innen.place(1.7, 1.75, 0.0, -1.57 + 0.5))], L, env, sch_dir=(-0.4, -0.6, -0.7), sch_fov=140.0)

    def villabild(self, ta):
        lc = Cam((3.3, 2.7, 1.15), 7.2, 338.0 + 3.0 * ramp(ta, 1121.5, 1136.0), 6.0, 30.0)
        L = [((3.5, 4.6, 3.2), 16.0, (1.20, 1.14, 1.02)), ((3.0, 0.5, 3.0), 12.0, (0.50, 0.50, 0.56))]
        env = dict(sunDir=(0.4, 0.5, 0.75), sunCol=(0.55, 0.52, 0.46), skyCol=(0.34, 0.37, 0.44), gndCol=(0.16, 0.15, 0.14), stars=0.0, fogCol=(0.62, 0.74, 0.86), zenith=(0.30, 0.50, 0.78))
        return self._innen(lc, [self.m_villa, (self.m_tib, innen.place(2.85, 2.6, 0.0, 0.0))], L, env, sch_dir=(0.0, -0.5, -0.85), sch_fov=140.0)

    # -------------------------------------------------------------------------------------------- Kamera
    def kamera(self, ta):
        H, zp, zt, yT = self.H, self.zp, self.zt, self.yT
        nah = (-604.4, yT, zt + 1.42, 9.5, 292.0, 2.0, 36.0)
        if ta < 1130.0:
            return KG.fahrt([(1045.0, K_13_14(H)), (1048.8, (H[0] - 5, yT, zp + 2.2, 52, 299, 23, 36)), (1053.6, (-596.5, yT, zp + 2.4, 24, 312, 12, 36)), (1057.6, (-597.5, yT, zp + 2.6, 22, 316, 11, 36)),
                             (1061.6, (H[0] - 2, yT, zp + 2, 74, 303, 30, 36)), (1066.0, (-601.8, yT, zp + 3.2, 14.5, 338, 15, 36)), (1073.0, (-602.0, yT, zp + 3.3, 14.0, 344, 15, 36)),
                             (1077.0, (-606.5, yT, zt + 1.3, 23, 331, 10, 36)), (1085.4, (-606.0, yT, zt + 1.3, 25, 322, 11, 36)), (1090.2, (H[0] - 3, yT, zp + 2, 63, 291, 27, 36)),
                             (1095.6, (-603.0, yT, zt + 1.0, 44, 276, 14, 36)), (1106.6, (-602.5, yT, zt + 0.8, 41, 272, 13, 36)), (1110.4, (-600.5, yT, zp + 2.8, 31, 281, 13, 36)),
                             (1114.6, (-602.4, yT, zp + 3.6, 18.0, 298, 15, 36)), (1118.2, (-602.6, yT, zp + 3.7, 19.0, 294, 16, 36)), (1120.4, (-690, yT + 20, 80, 1500, 276, 58, 36)), (1130.0, (-690, yT + 20, 80, 1500, 276, 58, 36))], ta)
        return KG.fahrt([(1130.0, nah), (1146.0, nah), (1152.6, (-604.2, yT, zt + 1.40, 10.5, 297.0, 3.0, 36.0)), (1154.6, (-603.6, yT, zt + 1.2, 13.0, 296.0, 5.0, 36.0)), (1158.2, K_14_15(H))], ta)

    def karte(self):
        if self._karte is None: im, px = self.W.karte.bild(*self.kv); self._karte = (im.convert("RGBA"), px)
        return self._karte

    # -------------------------------------------------------------------------------------------- Bild
    def frame(self, t):
        R = self.R; Wt = self.W; B = self.B; ta = A0 + t; zp, zt, yT = self.zp, self.zt, self.yT
        cam = self.kamera(ta); ka = pulse(ta, 1119.0, 1145.2, 1.0, 1.0)                                     # Karte (Reich) liegt ueber dem Modell
        # Lupenbilder zuerst (eigene Renderlaeufe)
        aJ = pulse(ta, 1056.1, 1060.2, 0.6, 0.6); aV = pulse(ta, 1075.3, 1086.4, 0.6, 0.6); aW = pulse(ta, 1095.7, 1106.6, 0.6, 0.6); aBz = pulse(ta, 1096.7, 1109.4, 0.6, 0.5); aT = pulse(ta, 1122.2, 1136.2, 0.7, 0.7)
        Ls = Lz = Lt = None; kopf = {}
        if aV > 0: Ls, kopf = self.saalbild(ta, "verhoer")
        elif max(aJ, aW) > 0: Ls, kopf = self.saalbild(ta, "allein")
        if aBz > 0: Lz = self.zellenbild(ta)
        if aT > 0: Lt = self.villabild(ta)
        # Darsteller an ihren Ort
        px_, pw, ps, ppose, psicht = self.pil_aussen(ta)
        if psicht: B.stelle("pilatus", px_, yT, zt, pw, **(dict(strecke=ps) if ps is not None else dict(pose=ppose)))
        else: B.weg("pilatus")
        kx, ks, kpose = self.kai(ta); B.stelle("kaiphas", kx, yT, zp, math.pi, **(dict(strecke=ks) if ks is not None else dict(pose=kpose)))
        bfrei = ta >= 1109.2
        if bfrei:
            bx, by, bz, bw, bs, da = self.bar_weg(ta); B.stelle("barabbas", bx, by, bz, bw, strecke=bs, stehend=da)
        else: B.weg("barabbas")
        # Welt: der Morgen schreitet fort; der Tempelhof ist von hier nicht zu sehen
        tag = TAG0 + (TAG1 - TAG0) * ramp(ta, A0, A1)
        hell = Wt.bild(cam, t, tag=tag, wege=False, kaiphas=False, volk=False, himmel_=False)
        # Menge auf dem Platz: kommt als Klotzfiguren, die vordersten werden am Platz zu Figuren
        n = len(self.cp); u = np.clip((ta - (self.arr - self.cdur)) / np.maximum(self.cdur, 0.1), 0, 1); Pk = self.cs + (self.cp - self.cs) * u[:, None]; gr = np.clip((ta - (self.arr - self.cdur)) / 0.8, 0, 1) * 1.1
        ruf = [pulse(ta, 1107.5 + 0.14 * k, 1110.4 + 0.1 * k, 0.35, 0.5) + 0.75 * pulse(ta, 1115.0 + 0.2 * k, 1118.9, 0.5, 0.6) * (k != 1) for k in range(3)]
        fg = [ease(ramp(ta, self.tg[k], self.tg[k] + 0.8)) for k in range(3)]
        for k in range(3): gr[:self.ND][self.grp == k] *= 1.0 - fg[k]
        sp = 0.045 * np.sin(ta * 9.0 + np.arange(n)) * max(ruf) ; P3 = np.concatenate([Pk, np.full((n, 1), zp)], 1); P3[:, 2] += np.maximum(sp, 0)
        fl = [(B.o[nm][0], B.o[nm][1], B.o[nm][2], 0.36) for nm in B.o] + [(x, y, zp, 0.36) for x, y in self.pp] + [(s[0], s[1], s[2], 0.36) for s in self.sold]
        innen.schatten(R, cam, fl, 0.42, ringe=8)
        hell(1.25); kk = gr > 0.01
        if kk.any(): self.p_volk.draw(P3[kk], gr[kk], self.cc[kk])
        for k in range(3):
            if fg[k] > 0.004:
                M = np.eye(4); f = max(fg[k], 1e-3); M[2, 2] = f; M[2, 3] = zp * (1 - f) + 0.05 * max(0.0, math.sin(ta * 8.0 + k * 2.1)) * min(ruf[k], 1.0)
                R.draw(self.m_vg[k][0 if ruf[k] < 0.25 else 1 if ruf[k] < 0.75 else 2], M=M)
        # Priester (rufen 1110,7–1118,6), Soldaten, Hauptfiguren
        pr = pulse(ta, 1110.7, 1118.6, 0.5, 0.6); hell(1.6); R.draw(self.m_pr[int(round(pr * 3))])
        for (x, y, z, w) in self.sold: R.draw(self.m_sold, M=innen.place(x, y, z, w))
        hell(1.45); B.nah()
        hell(1.0)
        # "walking back and forth": sein Weg zwischen draussen und drinnen
        R.line(self.l_hin, BERN, 3.0, pulse(ta, 1045.4, 1052.2, 0.3, 0.8), emis=2.0, depth="vorn", vor=0.02)
        # der Satz: von Kaiphas zu Pilatus (1115,2) und weiter nach Westen (1117,0 "… of Caesar")
        R.line(self.l_satz, ROT, 3.4, pulse(ta, 1115.2, 1120.4, 0.1, 0.6), emis=2.6, to=ease(ramp(ta, 1115.2, 1116.9)), depth="vorn", vor=0.02)
        R.line(self.l_west, ROT, 3.4, pulse(ta, 1117.2, 1120.6, 0.1, 0.5), emis=2.6, to=ease(ramp(ta, 1117.2, 1119.6)), depth="vorn", vor=0.02)

        o = Overlay(cam); kopf_p = lambda nm, hoch=1.95: B.ort(nm, hoch)
        if ka < 0.995: self.schilder(o, cam, ta, 1.0 - ka, Ls, Lz, kopf, (aJ, aV, aW, aBz), P3)
        if ka > 0: self.reich(o, ta, ka, Lt, aT)
        self.tafeln(o, ta)
        KG.uhr(o, 5, 1.0, zusatz="MORNING")
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)                               # keine Blende: k13 endet hier, k15 beginnt hier

    # -------------------------------------------------------------------------------------------- Schilder und Lupen am Modell
    def schilder(self, o, cam, ta, al, Ls, Lz, kopf, a_, P3):
        B = self.B; zp, zt, yT = self.zp, self.zt, self.yT; aJ, aV, aW, aBz = a_; tor = (-611.8, yT, zt + 2.6)
        pk = B.ort("kaiphas", 1.98); pp = B.ort("pilatus", 2.0) if "pilatus" in B.o else None; gr = (-592.0, yT + 1.2, zp + 2.2)
        KG.schild(o, tor, "INSIDE", pulse(ta, 1044.0, 1048.6, 0.3, 0.5) * al, dx=-70, dy=-120, size=26, sub="the accused", dot=False)
        KG.schild(o, gr, "OUTSIDE", pulse(ta, 1044.0, 1048.6, 0.3, 0.5) * al, dx=90, dy=-110, size=26, sub="the accusers", dot=False)
        if pp is not None: KG.schild(o, pp, "PILATE", pulse(ta, 1045.2, 1052.4, 0.3, 0.5) * al, dx=-80, dy=-90, size=26, fill=RED, sub="prefect of Judaea", dot=False)
        KG.schild(o, gr, "A SMALL GROUP OF PRIESTS", pulse(ta, 1053.7, 1056.3, 0.3, 0.4) * al, dx=-120, dy=-150, size=28, fill=AMBER, sub="not “the Jewish people”", dot=False)
        KG.schild(o, pk, "CAIAPHAS", pulse(ta, 1063.2, 1066.2, 0.3, 0.4) * al, dx=80, dy=-70, size=24, fill=AMBER, dot=False)
        # die Vorwuerfe: Blasen an Kaiphas' Kopf, aufs Wort
        for t0, t1, sym in ((1066.0, 1067.8, "k14_volk"), (1067.9, 1070.8, "k14_steuer"), (1071.0, 1074.3, "k14_krone")):
            blase.zeichne(o, cam, pk, sym, pulse(ta, t0, t1, 0.2, 0.25) * al, "r", 0.85)
        # Lupe: der Angeklagte drinnen (1055,98) – der Saal liegt hinter dem Tor
        an = cam.px(tor); an = None if an is None else (an[0], an[1])
        if Ls is not None and aJ > 0 and an is not None:
            KG.lupe(o, Ls, (1510, 360), 205, an, al, KG.BLAU_T, "THE ACCUSED", "a Jew, like his followers", seite="u", ein=aJ)
        # Lupe: das Verhoer (1075,3–1086,4)
        if Ls is not None and aV > 0 and an is not None:
            m, r = (1335, 520), 320; e = ease(min(1.0, aV)); KG.lupe(o, Ls, m, r, an, al, AMBER, "INSIDE THE PRAETORIUM", "hall reconstructed", seite="u", ein=aV)
            if e > 0.9:
                def hp(nm): return (m[0] + kopf[nm][0] * r, m[1] + kopf[nm][1] * r - 4)
                if "pilatus" in kopf:
                    blase.zeichne_px(o, hp("pilatus"), "k14_krone_frage", pulse(ta, 1077.0, 1078.9, 0.2, 0.25) * al, "l", 1.0)
                    blase.zeichne_px(o, hp("pilatus"), "frage", pulse(ta, 1083.0, 1085.2, 0.3, 0.3) * al, "l", 1.0, form="gedanke")
                blase.zeichne_px(o, hp("jesus"), "k14_dusagst", pulse(ta, 1079.0, 1080.4, 0.2, 0.25) * al, "r", 1.0)
                blase.zeichne_px(o, hp("jesus"), "k14_still", pulse(ta, 1080.9, 1083.0, 0.3, 0.3) * al, "r", 1.0)
        # der Platz fuellt sich
        KG.schild(o, (-578.0, yT + 6.0, zp + 2.4), "A CROWD GATHERS", pulse(ta, 1087.7, 1091.4, 0.4, 0.5) * al, dx=90, dy=-150, size=28, fill=AMBER, sub="size unknown – a few hundred assumed", dot=False)
        # die Wahl: zwei Lupen nebeneinander (1095,8 "this man" – 1097,0 "or a man called Barabbas")
        if Ls is not None and aW > 0 and an is not None:
            KG.lupe(o, Ls, (470, 360), 210, an, al, KG.BLAU_T, "JESUS OF NAZARETH", "held inside", seite="u", ein=aW)
        if Lz is not None and aBz > 0 and an is not None:
            KG.lupe(o, Lz, (1450, 360), 210, an, al, AMBER, "BARABBAS", ("in prison – place unknown" if ta < 1098.9 else "murder during the uprising  ·  Mark 15:7"), seite="u", ein=aBz)
        # die Menge ruft (1107,4–1110): kleine Blasen ueber einzelnen Koepfen
        for j, i in enumerate(self.rufer):
            blase.zeichne(o, cam, (P3[i, 0], P3[i, 1], zp + 1.86), "k14_kette", pulse(ta, 1107.6 + 0.22 * j, 1110.3 + 0.1 * j, 0.2, 0.3) * al, "l" if j % 2 else "r", 0.62)
        if "barabbas" in B.o: KG.schild(o, B.ort("barabbas", 1.95), "BARABBAS", pulse(ta, 1109.6, 1114.2, 0.3, 0.5) * al, dx=70, dy=-80, size=24, fill=AMBER, sub="released", dot=False)
        # der Satz
        blase.zeichne(o, cam, pk, "k14_caesar", pulse(ta, 1116.9, 1119.2, 0.2, 0.3) * al, "r", 0.9)
        # Pilatus allein mit der Rechnung (1144,4–1153,8): Gedanken ueber seinem Kopf
        if pp is not None:
            for t0, t1, sym in ((1146.8, 1147.75, "k14_beutel"), (1147.8, 1148.95, "k14_keule"), (1149.0, 1151.2, "k14_schwert"), (1152.6, 1154.3, "k14_ende")):
                blase.zeichne(o, cam, pp, sym, pulse(ta, t0, t1, 0.15, 0.2) * al, "l", 1.15, form="gedanke")

    # -------------------------------------------------------------------------------------------- Karte des Reichs (1119,0–1145,2)
    def reich(self, o, ta, ka, Lt, aT):
        im, px = self.karte(); im = im.copy(); im.putalpha(int(round(255 * ka * ka * (3 - 2 * ka)))); o.im.alpha_composite(im); o.used = True
        J = px(*self.JER); Rm = px(*self.ROM); C = px(*self.CAPRI); a = ka
        o.dot(J, 7, AMBER, a); o.text((J[0] + 16, J[1] - 14), "JERUSALEM", "Inter-Bold.otf", 24, AMBER, a, "l", 1.5)
        o.text((J[0] + 16, J[1] + 16), "PILATE", "Inter-Bold.otf", 19, RED, a * (1 - ramp(ta, 1140.0, 1140.4)), "l", 1.5)
        # 1119,4 "2,300 kilometres to the west": die rote Linie des Satzes laeuft weiter bis Rom
        u = ease(ramp(ta, 1119.3, 1121.4)); G_ = [(J[0] + (Rm[0] - J[0]) * s, J[1] + (Rm[1] - J[1]) * s - 60.0 * 4 * s * (1 - s)) for s in np.linspace(0, 1, 60)]
        KG.strich(o, G_, u, RED, 3.2, a * (1 - 0.55 * ramp(ta, 1124.4, 1126.0)))
        o.dot(Rm, 7, TEXT, a * ramp(ta, 1120.9, 1121.4)); o.text((Rm[0] - 16, Rm[1] - 30), "ROME", "Inter-Bold.otf", 24, TEXT, a * ramp(ta, 1120.9, 1121.4), "r", 1.5)
        mi = G_[30]; a23 = a * pulse(ta, 1120.3, 1136.0, 0.5, 0.6)
        if a23 > 0.004: o.plate((mi[0] - 112, mi[1] - 74, mi[0] + 112, mi[1] - 8), 0.85 * a23); o.text((mi[0], mi[1] - 68), "2,300 KM", "Inter-Bold.otf", 30, RED, a23, "m", 1.5, shadow=False); o.text((mi[0], mi[1] - 32), "as the crow flies", "Inter-Medium.otf", 17, TEXT_DIM, a23, "m", 0.8, shadow=False)
        # 1122,4 Tiberius: Capri, Lupe ins Zimmer
        aC = a * ramp(ta, 1122.2, 1122.8); o.dot(C, 6, AMBER, aC)
        if Lt is not None and aT > 0: KG.lupe(o, Lt, (300, 615), 180, C, a, AMBER, "TIBERIUS", "emperor  ·  on Capri since AD 26", seite="u", ein=aT)
        # 1124,5 "letters from the provinces": der Seeweg (schematisch, gestrichelt)
        S_ = [px(*q) for q in KG.glatt(self.see, 2)]; aS = a * ramp(ta, 1124.3, 1125.4) * (1 - ramp(ta, 1143.6, 1144.6))
        KG.strich(o, S_, 1.0, AMBER, 2.0, 0.55 * aS, luecke=7.0)
        o.text((S_[int(len(S_) * 0.36)][0], S_[int(len(S_) * 0.36)][1] + 18), "by sea  ·  weeks each way (route schematic)", "Inter-Medium.otf", 17, TEXT_DIM, aS * (1 - ramp(ta, 1139.0, 1139.6)), "m", 0.8)
        # 1129,8 die Beschwerde reist nach Westen; 1132,8 die Ruege kommt zurueck
        u1 = ease(ramp(ta, 1129.6, 1132.5)); a1 = a * pulse(ta, 1129.4, 1133.0, 0.25, 0.4); _brief(o, *_auf(S_, u1), AMBER, a1)
        u2 = ease(ramp(ta, 1132.9, 1135.6)); a2 = a * pulse(ta, 1132.8, 1136.4, 0.25, 0.6); _brief(o, *_auf(S_, 1.0 - u2), RED, a2)
        # 1136,2 "what a letter to Rome can mean": noch ein Brief (gedacht) – 1139,3 "recall him" – 1140,9 "summon him to Rome"
        u3 = ease(ramp(ta, 1136.9, 1139.2)); a3 = a * pulse(ta, 1136.8, 1139.6, 0.25, 0.4); _brief(o, *_auf(S_, u3), AMBER, 0.8 * a3)
        u4 = ease(ramp(ta, 1140.0, 1143.2)); a4 = a * pulse(ta, 1139.9, 1145.0, 0.2, 0.5)
        if a4 > 0.004:
            q = _auf(S_, min(u4, 0.93) + 0.0); q = q if u4 < 0.93 else (q[0] + (Rm[0] - q[0]) * (u4 - 0.93) / 0.07, q[1] + (Rm[1] - q[1]) * (u4 - 0.93) / 0.07)
            o.dot(q, 9, RED, a4); o.text((q[0] + 16, q[1] - 12), "PILATE", "Inter-Bold.otf", 19, RED, a4, "l", 1.5)

    # -------------------------------------------------------------------------------------------- Tafeln unten links, Quellen
    def tafeln(self, o, ta):
        # die drei Vorwuerfe (Lk 23,2), aufs Wort; 1072,8 "an insurgent"
        a = pulse(ta, 1065.6, 1074.6, 0.35, 0.5)
        if a > 0:
            rot = ramp(ta, 1072.9, 1073.4); col = KG._mix(AMBER, RED, rot); o.plate((70, 848, 640, 1024), 0.85 * a)
            for i, (tz, s) in enumerate(((1066.0, "STIRS UP THE PEOPLE"), (1067.9, "FORBIDS TAXES TO CAESAR"), (1071.0, "CALLS HIMSELF KING"))):
                ai = a * ramp(ta, tz, tz + 0.3); o.text((96, 864 + 52 * i), str(i + 1), "Inter-Bold.otf", 30, TEXT_DIM, ai, "l", 0, shadow=False); o.text((136, 864 + 52 * i), s, "Inter-Bold.otf", 30, col, ai, "l", 1.5, shadow=False)
            KG.quelle(o, "LUKE 23:2", a)
        KG.quelle(o, "MARK 15:2–5  ·  JOHN 18:33–38", pulse(ta, 1076.6, 1086.0, 0.4, 0.5))
        KG.tafel(o, "EARLY MORNING", "most pilgrims are still asleep", pulse(ta, 1060.0, 1063.0, 0.4, 0.5))
        KG.tafel(o, "ONE PRISONER RELEASED", "a Passover custom known only from the gospels", pulse(ta, 1093.6, 1103.4, 0.4, 0.4)); KG.quelle(o, "MARK 15:6–15", pulse(ta, 1093.6, 1110.6, 0.4, 0.5))
        KG.tafel(o, "AN UPRISING", "in the city, shortly before", pulse(ta, 1103.7, 1107.2, 0.3, 0.4), farbe=RED)
        KG.tafel(o, "“NO FRIEND OF CAESAR”", "the accusers to Pilate", pulse(ta, 1117.0, 1119.4, 0.25, 0.4), farbe=RED); KG.quelle(o, "JOHN 19:12", pulse(ta, 1117.0, 1119.4, 0.25, 0.4))
        KG.tafel(o, "A COMPLAINT TO TIBERIUS", ("from the leading men of Jerusalem" if ta < 1132.8 else "the emperor rebukes Pilate at once"), pulse(ta, 1129.8, 1136.0, 0.4, 0.5), farbe=(RED if ta >= 1132.8 else AMBER))
        KG.quelle(o, "PHILO  ·  EMBASSY TO GAIUS 299–305", pulse(ta, 1126.8, 1136.0, 0.4, 0.5))
        KG.tafel(o, "RECALLED TO ROME", "what one more letter could bring", pulse(ta, 1139.3, 1144.4, 0.3, 0.5), farbe=RED)
        a = pulse(ta, 1146.5, 1153.9, 0.3, 0.5)
        if a > 0:
            o.plate((70, 848, 700, 1024), 0.85 * a)
            for i, (tz, s) in enumerate(((1146.8, "BRIBES"), (1147.8, "CLUBS"), (1149.0, "EXECUTIONS WITHOUT TRIAL"))): o.text((96, 864 + 52 * i), s, "Inter-Bold.otf", 30, RED, a * ramp(ta, tz, tz + 0.25), "l", 1.5, shadow=False)
            KG.quelle(o, "PHILO  ·  EMBASSY TO GAIUS 302   ·   JOSEPHUS  ·  JEWISH WAR 2.175–177", a)
        a = pulse(ta, 1154.5, 1158.6, 0.35, 0.3)
        KG.tafel(o, "AD 36/37", "Pilate is recalled to Rome", a, farbe=RED); KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 18.88–89", a)

if __name__ == "__main__": run(Szene())
