"""k14 – Die Anklage vor Pilatus (17:25,0–19:18,2). Drehbuch Nr. 36–38: draussen die Anklaeger (eine kleine Gruppe Priester, nicht "das
juedische Volk"), drinnen der Angeklagte, Pilatus geht zwischen beiden hin und her (Joh 18,28–19,12); die drei Vorwuerfe (Lk 23,2);
"Bist du der Koenig der Juden?" – "Du sagst es", dann Schweigen (Mk 15,2–5); der Platz fuellt sich; Barabbas (Mk 15,6–15);
"… so bist du des Kaisers Freund nicht" (Joh 19,12); 2 300 km westlich Tiberius; die Beschwerde der Jerusalemer ueber Pilatus und die
Ruege des Kaisers (Philo, Legatio ad Gaium 299–305; die Liste "Bestechungen … Hinrichtungen ohne Urteil" ebd. 302; die Knueppel: Josephus,
Bell. 2.175–177, siehe k02); "ein paar Jahre spaeter": Abberufung 36/37 (Josephus, Ant. 18.88–89).
Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): Anfang 1048,4 ("… between the two." endet 1048,0, "Outside:" beginnt 1048,76),
Ende 1158,0 ("… what will happen to him" endet 1157,9, "Pilate has the prisoner brought out" beginnt 1158,5).
ANSCHLUSS: Anfang = Schlussbild von k13 (K_13_14, Sonne 97/15 Grad, Linie, Schilder INSIDE/OUTSIDE blenden hier aus), Ende = Anfangsbild von k15
(K_14_15, Sonne 104/30 Grad, Pilatus an der Bruestung, Anklaeger an der Linie, 330 Leute ALS FIGUREN, Tor zu). Aufstellung, Figuren und Kulisse
kommen deshalb aus k15_urteil (dieselben Netze und Orte wie k13/k15); k14 baut nur dazu, was es selbst braucht (Posen, Saal, Zelle, Villa, Karte).
5. RUNDE: (1) Die Menge besteht von Anfang an aus Figuren (K15.Volk): sie kommt ab 1066 s von der Ostseite auf den Platz GEGANGEN, waehrend die
Kamera bei Kaiphas und auf der Terrasse ist; nichts wird mehr im Bild von Klotz zu Figur. (2) Das Tor hat Fluegel (K15.torfluegel, im
Stadtmodell nur eine dunkle Flaeche): sie oeffnen sich, wenn Pilatus hineingeht (1075), wieder herauskommt (1085) und wenn Barabbas freikommt
(1108), und schliessen danach. ACHTUNG Nachbar: k13 zeichnet am Schluss noch die dunkle Flaeche ohne Fluegel – dort ebenso
"N.tor_zeichnen(0.0)" bzw. K15.torfluegel verwenden, sonst springt das Tor bei 1048,4 von dunkel auf Holz. (3) Schrift ausgeduennt (keine
Doppelungen Blase + Tafel), Schlussfahrt ruhiger (kein Auf und Ab mehr).

ANNAHMEN (im Bild dezent gekennzeichnet, wo sie eine Aussage tragen):
- Praetorium = Palast des Herodes; Platz, Terrasse und Tor im Osten sind Rekonstruktion des Modells (stadt.palast). Der Wechsel
  drinnen/draussen folgt Johannes; der Saal (Lupe) ist frei eingerichtet (Saeulen, roter Sockel, Amtsstuhl).
- Jesus ist waehrend dieser Szene DRINNEN (die Tonspur: "inside the palace, the accused"; erst danach "has the prisoner brought out").
  Die Barabbas-Wahl steht deshalb als zwei Lupen nebeneinander (Saal / Zelle); wo Barabbas einsass, ist unbekannt (Schild sagt es).
- Groesse der Menge unbekannt: 330 Figuren (im Bild: "number assumed"); dass sie von Osten kommt, ist frei gewaehlt. Die Passah-Amnestie ist nur in den Evangelien bezeugt (Schild).
- Tiberius lebte seit 26 n. Chr. auf Capri; 2 300 km = Luftlinie Jerusalem–Rom. Der Seeweg der Briefe ist schematisch (gestrichelt).
- Pilatus wie k13/k15 (weisse Tunika mit Purpurstreifen, roter Mantel); die Soldaten rot (Rom); Blau = Jesus (Marke, Schrift).
python3 code/k14_anklage.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen, blase
import k_gemein as KG
import k15_urteil as K15
from PIL import Image

A0, A1 = 1048.4, 1158.0
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)
# 6. Runde: Die Sonne steht still, solange das Modell zu sehen ist (97/15), und steigt NUR unter der Reichskarte (deckt 1120,0–1144,2) auf 104/30.
# Vorher stieg sie stetig (0,15 Grad/s): drei.py rechnet die Schattenkarte in 0,1-Grad-Schritten nach, bei 15 Grad Sonnenhoehe sprang jede
# Schattenkante alle 0,7 s um bis zu 0,3 m – das war das "Flimmern" der hellen Wand hinter Pilatus.
_ST = [A0, 1120.4, 1129.6, A1]
def sonne(ta): return float(np.interp(ta, _ST, [97.0, 97.0, 104.0, 104.0])), float(np.interp(ta, _ST, [15.0, 15.0, 30.0, 30.0]))   # k13 endet mit (97, 15), k15 beginnt mit (104, 30)
# Uebergangskameras: K_13_14 wie in k13_pilatus_weg._kamera, K_14_15 wie in k15_urteil (Mitte PALAST_PLATZ; Blick vom Palast nach Osten)
K_13_14 = lambda h, zp: (h[0] - 6.0, h[1], zp + 2.6, 52.0, 291.0, 24.0, 36.0)
K_14_15 = lambda zp: (K15._PM[0], K15._PM[1], zp + 2.0, 90.0, 100.0, 34.0, 36.0)
PX, GX = -604.35, -612.4                          # Pilatus: an der Bruestung / im Tor verschwunden (x; y = Mitte der Terrasse)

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
    steht=((0.05, 0.3), (0.05, 0.3), 0.0, 0.0, 0.0), hoert=((0.25, 1.35), (0.25, 1.35), 0.22, 0.0, 0.03), fragt=((0.05, 0.25), (1.15, 0.55), 0.05, 0.0, 0.04),
    staunt=((0.45, 0.95), (0.55, 1.05), -0.12, 0.0, -0.07), kinn=((0.20, 1.20), (0.95, 2.25), 0.20, 0.0, 0.0), bietet=((0.9, 0.35), (1.25, 0.25), 0.12, 0.0, 0.05),
    sorgt=((0.85, 0.45), (0.85, 0.45), 0.42, 0.0, 0.20), weicht=((0.30, 0.9), (0.30, 0.9), 0.10, 0.35, -0.08),
    k_steht=((0.05, 0.35), (0.05, 0.35), -0.10, 0.0, 0.0), k_zeigt=((0.05, 0.35), (2.05, 0.22), -0.34, 0.0, -0.03), k_ruft=((1.9, 0.5), (2.15, 0.22), -0.34, 0.0, -0.03))

def _mix(a, b, u): return tuple(_mix(x, y, u) if isinstance(x, tuple) else x + (y - x) * u for x, y in zip(a, b))

def pilatus(pose):
    """Pilatus (Figur aus k15) in einer Pose aus POSE."""
    al, ar, nod, turn, lean = pose; return K15.pilatus(None, arms=(al, ar), nod=nod, turn=turn, lean=lean)

def rufer(art, u):
    """Anklaeger (Figuren aus k15: Priester 0–2, Wache "w") mit zum Ruf erhobenem Arm (u 0..1)."""
    arms = _mix(((0.05, 0.3), (0.05, 0.3)), (((2.5, 0.45), (0.3, 0.9)) if art in (1, "w") else ((0.3, 0.9), (2.4, 0.4))), u)
    return K15.wache(None, arms=arms) if art == "w" else K15.priester(art, None, arms=arms, nod=-0.04 * art - 0.12 * u)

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
        self._pm = {}; self._km = {}; self.x1 = x1 = stadt.PALAST[2]
        # Aufstellung, Figuren und Kulisse von k15 (= k13): eine Hilfsszene in DERSELBEN Welt (keine zweite Stadt im Speicher)
        orig = KG.Welt; KG.Welt = lambda: Wt
        try: self.N = N = K15.Szene()
        finally: KG.Welt = orig
        self.g_pil = N.g_pil; self.g_kai = N.g_kai
        self.g_bar = KG.Geher(Wt, lambda ph: barabbas(walk=ph) if ph is not None else barabbas(kette=False), n=12, schritt=1.4)
        self.m_sold = R.mesh(KG.soldat_figur()); self.m_jes = [R.mesh(K15.jesus(None, nod=0.12)), R.mesh(K15.jesus(None, nod=-0.04))]; self.m_barz = R.mesh(barabbas()); self.m_tib = R.mesh(tiberius())
        self.B = B = KG.Buehne(Wt)
        B.rolle("pilatus", self._z_pil, fern=None); B.rolle("kaiphas", self._z_kai, fern=None); B.rolle("barabbas", self.g_bar, fern=None)
        # die Anklaeger an der Linie (Orte aus k15): Kaiphas vorn, acht Priester, zwei Tempelwachen; Blick zur Terrasse
        r = np.random.default_rng(41); self.K0 = N.kspot; self.zf = zf = zp + 0.03
        self.pp = [(q[0], q[1]) for q in N.priester[1:]]; arts = [q[2] for q in N.priester[1:]]
        self.m_pr = []
        for u in np.linspace(0.0, 1.0, 10):                                           # 6. Runde: 10 statt 4 Stufen
            g = Geo()
            for (x, y), art in zip(self.pp, arts): innen.put(g, rufer(art, u), x, y, zf, math.pi)
            self.m_pr.append(R.mesh(g))
        self.wachen = [(-610.37, yT - 22.17, 1.96), (-608.08, yT - 21.29, 3.08)]      # die zwei Tempelwachen, die den Gefangenen brachten (Endstand k13); sie gehen, waehrend die Karte liegt
        self.sold = [(x1 + 0.9, yT - 3.3, zt), (x1 + 0.9, yT + 3.3, zt), (x1 + 8.0, yT - 11.6, zt), (x1 + 8.0, yT + 11.6, zt)]   # nur fuer die Bodenschatten (Figuren: N.m_kul)
        # Menge: 330 (Orte, Farben, Groessen aus k15; Zahl ANNAHME) – als FIGUREN (K15.Volk). Sie kommen von Osten auf den Platz gegangen: die vorderen
        # zuerst (so laeuft keiner durch einen, der schon steht); Start 1066–1100 am Ostrand, wenn die Kamera bei Kaiphas / auf der Terrasse ist.
        N.V.gehen_bauen(); self.V = N.V; P = N.volk[:, :2]; n = len(P); self.cp = P; rk = np.argsort(np.argsort(P[:, 0])); a_, b_, c_, d_ = stadt.PALAST_PLATZ
        self.arr = 1084.0 + 17.0 * rk / n + r.uniform(-0.5, 0.5, n)
        self.cs = np.stack([c_ + 5.0 + r.uniform(0.0, 1.5, n), np.clip(P[:, 1] + r.normal(0, 2.0, n), b_ + 2.0, d_ - 2.0)], 1); self.cdur = np.hypot(*(P - self.cs).T) / 1.35
        self.cph = r.uniform(0, 1, n); self.ruf_i = np.where((rk < 200) & (np.arange(n) % 3 == 0))[0]; self.ruf_v = r.uniform(0, 0.5, n)
        self.p_b = KG.Punkte(Wt, 2)
        self.rufer = [int(i) for i in self.ruf_i[np.argsort(rk[self.ruf_i])][[1, 5, 9, 14, 20, 27, 33]]]
        # Innenraeume (Lupen)
        gs, self.fl_s = _saal(); self.m_saal = R.mesh(gs); self.sw, self.sd = gs.w, gs.d; self.m_zelle = R.mesh(_zelle()); self.m_villa = R.mesh(_villa())
        # Linien: der Satz der Anklaeger (rot) – von Kaiphas zu Pilatus und weiter nach Westen aus dem Bild
        self.l_satz = R.lines(KG.bogen((self.K0[0] - 1.6, self.K0[1], zp + 1.9), (PX, yT, zt + 1.85), 1.6, 32)); self.l_west = R.lines(KG.bogen((PX, yT, zt + 1.9), (-2600.0, yT + 160.0, 150.0), 40.0, 96))
        self.l_hin = R.lines(np.array([(x1 + 0.3, yT, zt + 0.07), (x1 + 8.2, yT, zt + 0.07)]))                       # wie k13: sein Weg zwischen draussen und drinnen
        # Karte
        self.kv = (24.4, 36.7, 36.0); self._karte = None
        self.JER = (35.23, 31.78); self.ROM = (12.48, 41.89); self.CAPRI = (14.24, 40.55)
        self.see = [(35.23, 31.78), (34.89, 32.50), (33.6, 33.25), (31.0, 33.8), (27.5, 34.2), (24.4, 34.3), (21.0, 35.3), (18.2, 36.6), (16.4, 37.4), (15.72, 37.95), (15.62, 38.22), (15.55, 38.55), (15.1, 39.4), (14.5, 40.2), (14.24, 40.55)]

    # -------------------------------------------------------------------------------------------- Posen (weich, in Stufen zwischengespeichert)
    def _pose_mesh(self, cache, fn, a, b, u):
        u = round(float(np.clip(u, 0, 1)) * 16) / 16.0;      # 6. Runde: 16 statt 5 Zwischenstufen (kein Ruckeln beim Setzen/Aufstehen)
         key = (a, b, u) if 0 < u < 1 else ((a,) if u <= 0 else (b,))
        if key not in cache: cache[key] = self.R.mesh(fn(POSE[a] if u <= 0 else POSE[b] if u >= 1 else _mix(POSE[a], POSE[b], ease(u))))
        return cache[key]

    def _z_pil(self, x, y, z, ang, strecke=None, pose=("steht", "steht", 0.0)):
        if strecke is not None: self.g_pil.draw(x, y, z, ang, strecke); return
        if pose[1] == "steht" and (pose[0] == "steht" or pose[2] >= 1.0): self.g_pil.draw(x, y, z, ang, 0.0, stehend=True); return      # genau die Standfigur von k13/k15
        self.R.draw(self._pose_mesh(self._pm, pilatus, *pose), M=innen.place(x, y, z, ang))

    def _z_kai(self, x, y, z, ang, strecke=None, pose=("k_steht", "k_steht", 0.0)):
        if strecke is not None: self.g_kai.draw(x, y, z, ang, strecke); return
        if pose[1] == "k_steht" and (pose[0] == "k_steht" or pose[2] >= 1.0): self.g_kai.draw(x, y, z, ang, 0.0, stehend=True); return
        fn = lambda p: KG.kaiphas_figur(arms=(p[0], p[1]), nod=p[2], turn=p[3], lean=p[4])
        self.R.draw(self._pose_mesh(self._km, fn, *pose), M=innen.place(x, y, z, ang))

    # -------------------------------------------------------------------------------------------- Zeitablauf der Figuren
    def pil_aussen(self, ta):
        """Pilatus auf der Terrasse: (x, winkel, strecke | None, pose, sichtbar)."""
        def gang(t0, xa, xb, v):
            d = abs(xb - xa); t1 = t0 + d / v; u = ramp(ta, t0, t1); return xa + (xb - xa) * u, (0.0 if xb > xa else math.pi), d * u, t1
        if ta < 1052.0: return PX, 0.0, None, ("steht", "hoert", ramp(ta, 1050.6, 1051.4)), True               # k13 hat ihn hier abgestellt; er wendet sich den Anklaegern zu
        if ta < 1072.7: return PX, 0.0, None, ("hoert", "hoert", 0.0), True                                # hoert die Anklage an
        if ta < 1077.2:                                                                                   # geht hinein ("Pilate takes a look at him")
            x, w, s, t1 = gang(1073.0, PX, GX, 2.2); return x, math.pi * ramp(ta, 1072.4, 1073.0), (s if 1073.0 <= ta < t1 else None), ("hoert", "steht", ramp(ta, 1072.3, 1072.9)), ta < t1
        if ta < 1085.5: return GX, 0.0, None, ("steht", "steht", 0.0), False
        if ta < 1089.6:                                                                                   # "Outside again"
            x, w, s, t1 = gang(1085.5, GX, PX, 2.0); return x, 0.0, (s if ta < t1 else None), ("steht", "steht", 0.0), True
        P_ = [(1089.6, "steht"), (1091.9, "kinn"), (1093.5, "bietet"), (1098.6, "steht"), (1107.6, "hoert"), (1113.0, "weicht"), (1119.0, "weicht"), (1143.0, "sorgt"), (1153.4, "sorgt"), (1154.4, "steht")]
        i = max(k for k in range(len(P_)) if P_[k][0] <= ta); a = P_[i - 1][1] if i else "steht"; b = P_[i][1]
        x = PX - 0.35 * ease(ramp(ta, 1113.0, 1113.8)) + 0.35 * ease(ramp(ta, 1143.0, 1144.0))             # der Satz trifft: ein Schritt zurueck
        return x, 0.0, None, (a, b, ramp(ta, P_[i][0], P_[i][0] + 0.7)), True

    def tor_auf(self, ta):
        """Das Tor (Fluegel aus k15): am Anfang offen wie am Ende von k13 (dunkle Oeffnung), schliesst 1050,4–1052,4; danach offen, wenn Pilatus hineingeht (Ebene des Tors 1076,4), herauskommt (1085,7) und wenn Barabbas freikommt (1109,4)."""
        return max(1.0 - ramp(ta, 1050.4, 1052.4), pulse(ta, 1074.8, 1078.6, 0.9, 1.0), pulse(ta, 1084.4, 1088.8, 0.9, 1.0), pulse(ta, 1108.2, 1112.6, 0.9, 1.0))

    def kai(self, ta):
        """Kaiphas vor seiner Gruppe: tritt vor (1063,2), zeigt hinauf (Vorwuerfe), ruft den Satz (1110,7–1118,6)."""
        x0, x1 = self.K0[0], self.K0[0] - 1.5; u = ramp(ta, 1063.2, 1064.6)                                # 1,5 m vor – er bleibt 2 m vor der Linie
        if 0 < u < 1: return x0 + (x1 - x0) * u, 1.5 * u, None
        x = x0 if (u <= 0 or ta >= 1126.0) else x1                                                          # zurueck in die Gruppe, waehrend die Karte liegt
        P_ = [(0.0, "k_steht"), (1065.7, "k_zeigt"), (1073.6, "k_steht"), (1110.7, "k_ruft"), (1114.4, "k_zeigt"), (1118.8, "k_steht")]
        i = max(k for k in range(len(P_)) if P_[k][0] <= ta); return x, None, (P_[i - 1][1] if i else "k_steht", P_[i][1], ramp(ta, P_[i][0], P_[i][0] + 0.6))

    def bar_weg(self, ta):
        """Barabbas kommt frei (1109,2): aus dem Tor, ueber die Terrasse, die Suedtreppe hinab, in die Menge."""
        zt, zp, yT = self.zt, self.zp, self.yT
        L = np.array([(-611.9, yT), (-607.2, yT - 1.5), (-607.6, yT - 12.6), (-609.6, yT - 13.2), (-609.6, yT - 19.2), (-606.0, yT - 21.5), (-594.0, yT - 20.0), (-587.5, yT - 17.0)])
        u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); s = float(np.clip((ta - 1109.2) * 1.75, 0, u[-1])); q, w = KG.auf_weg(L, s)
        d = yT - 13.0 - q[1]; z = zt if d <= 0 else max(zp, zt - 0.4 * math.ceil(min(d, 5.6) / 0.8)) if d < 5.61 else zp
        return q[0], q[1], z, w, s, s >= u[-1] - 1e-6

    def orte(self, ta, log):
        """Fuer die Abstandspruefung (kn/r5/k1415_abstand.py): Orte der Hauptfiguren und der Menge zur Zeit ta als (name, x, y, radius)."""
        yT = self.yT; px_, pw, ps, ppose, psicht = self.pil_aussen(ta)
        if psicht: log.append(("pilatus", px_ - (0.05 if ta >= 1126.0 else 0.0), yT + (1.0 if ta >= 1126.0 else 0.0), 0.30))
        log.append(("kaiphas", self.kai(ta)[0], self.K0[1], 0.30))
        if 1109.2 <= ta < 1126.0: b = self.bar_weg(ta); log.append(("barabbas", b[0], b[1], 0.30))
        for (x, y, w) in self.wachen: log.append(("wache", x, y, 0.30))
        for s_ in self.sold: log.append(("soldat", s_[0], s_[1], 0.30))
        n = len(self.cp); u = np.ones(n) if ta >= 1126.0 else np.clip((ta - (self.arr - self.cdur)) / self.cdur, 0.0, 1.0); Pk = self.cs + (self.cp - self.cs) * u[:, None]
        for i in np.nonzero(u > 0)[0]: log.append(("volk", float(Pk[i, 0]), float(Pk[i, 1]), 0.28))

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
            px = w + 0.6 - 4.0 * K15.trapez(K15.lin(ta, 1076.4, 1078.3)) + 4.0 * K15.trapez(K15.lin(ta, 1083.7, 1085.6)); geht = (1076.4 < ta < 1078.3) or (1083.7 < ta < 1085.6); ang = math.pi if ta < 1083.2 else math.pi * (1 - ramp(ta, 1083.2, 1083.8))
            if geht: m = self.g_pil.m[int(((w + 0.6 - px) / self.g_pil.schritt) % 1.0 * self.g_pil.n) % self.g_pil.n]
            else:
                P_ = [(0.0, "steht"), (1078.2, "fragt"), (1079.3, "steht"), (1081.4, "staunt"), (1082.9, "steht")]; i = max(q for q in range(len(P_)) if P_[q][0] <= ta)
                m = self._pose_mesh(self._pm, pilatus, P_[i - 1][1] if i else "steht", P_[i][1], ramp(ta, P_[i][0], P_[i][0] + 0.5))
            teile.append((m, innen.place(px, jy, 0.0, ang))); k["pilatus"] = (px, jy, 1.92)
            lc = Cam((5.9, 3.5, 1.30), 8.6, 356.0 + 5.0 * K15.lin(ta, 1075.0, 1086.5), 5.0, 30.0)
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
        if ta < 1130.0:
            return KG.fahrt([(A0, K_13_14(H, zp)), (1053.6, (-596.5, yT, zp + 2.4, 24, 312, 12, 36)), (1057.6, (-597.5, yT, zp + 2.6, 22, 316, 11, 36)),
                             (1061.6, (H[0] - 2, yT, zp + 2, 74, 303, 30, 36)), (1066.0, (-600.8, yT, zp + 3.2, 15.0, 338, 15, 36)), (1073.0, (-601.0, yT, zp + 3.3, 14.5, 344, 15, 36)),
                             (1077.0, (-606.5, yT, zt + 1.3, 23, 331, 10, 36)), (1085.4, (-606.0, yT, zt + 1.3, 25, 322, 11, 36)), (1090.2, (H[0] - 3, yT, zp + 2, 63, 291, 27, 36)),
                             (1095.6, (-599.5, yT, zt + 1.0, 46, 276, 14, 36)), (1106.6, (-599.0, yT, zt + 0.8, 43, 272, 13, 36)), (1110.4, (-597.5, yT, zp + 2.8, 34, 281, 13, 36)),
                             (1114.6, (-600.9, yT, zp + 3.6, 19.5, 298, 15, 36)), (1118.2, (-601.1, yT, zp + 3.7, 20.5, 294, 16, 36)), (1120.4, (-690, yT + 20, 80, 1500, 276, 58, 36)), (1130.0, (-690, yT + 20, 80, 1500, 276, 58, 36))], ta)
        # nach der Karte: Pilatus im Profil von Sueden (er schaut auf den Platz), dann hinter ihm hinauf zur Uebergangskamera (Blick nach Osten)
        nah = (-604.2, yT + 1.0, zt + 1.45, 8.5, 14.0, 4.0, 36.0)
        return KG.fahrt([(1130.0, nah), (1145.4, nah), (1149.4, (-604.1, yT + 1.0, zt + 1.45, 9.5, 24.0, 9.0, 36.0)), (1153.2, (-601.5, yT + 0.6, zt + 1.0, 30.0, 62.0, 25.0, 36.0)), (A1, K_14_15(zp))], ta)   # 5. Runde: ein Bogen, kein Auf und Ab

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
        py_ = yT + (1.0 if ta >= 1126.0 else 0.0); px_ -= 0.05 if ta >= 1126.0 else 0.0                    # waehrend die Karte liegt: an den Platz, an dem k15 ihn uebernimmt
        if psicht: B.stelle("pilatus", px_, py_, zt + 0.04, pw, **(dict(strecke=ps) if ps is not None else dict(pose=ppose)))
        else: B.weg("pilatus")
        kx, ks, kpose = self.kai(ta); B.stelle("kaiphas", kx, self.K0[1], self.zf, math.pi, **(dict(strecke=ks) if ks is not None else dict(pose=kpose)))
        bfrei = 1109.2 <= ta < 1126.0                                                                       # danach ist er einer in der Menge (Klotz wie alle)
        if bfrei:
            bx, by, bz, bw, bs, da = self.bar_weg(ta); B.stelle("barabbas", bx, by, bz, bw, strecke=bs, stehend=da)
        else: B.weg("barabbas")
        # Welt: die Sonne steigt (97/15 Grad wie am Ende von k13 -> 104/30 Grad wie am Anfang von k15); die Zeit der Welt laeuft aus k12/k13 weiter
        N = self.N; unter = ta >= 1126.0                                                                   # ab hier (unter der Karte) gilt die Aufstellung, die k15 uebernimmt
        hell = Wt.bild(cam, ta - 914.2, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True)
        hf = float(np.interp(ta, [A0, A1], [1.12, 1.10])); lupen = (aJ, aV, aW, aBz)
        # Menge auf dem Platz: Figuren, die von Osten kommen und stehen bleiben; beim Ruf heben einige den Arm (zwei Stufen). Ab 1126 (unter der Karte)
        # genau der Stand, den k15 uebernimmt.
        n = len(self.cp); V = self.V; t0 = self.arr - self.cdur; u = np.ones(n) if unter else np.clip((ta - t0) / self.cdur, 0.0, 1.0); Pk = self.cs + (self.cp - self.cs) * u[:, None]
        geht = (u > 0) & (u < 1); modus = np.where(geht, 1 + ((u * self.cdur * 1.35 / 1.4 + self.cph) % 1.0 * V.PH).astype(int) % V.PH, 0)
        lv = np.zeros(n); ri = self.ruf_i; lv[ri] = np.maximum(np.clip((ta - 1107.4 - self.ruf_v[ri]) / 0.35, 0, 1) * np.clip((1110.5 + self.ruf_v[ri] - ta) / 0.5, 0, 1), 0.8 * np.clip((ta - 1115.0 - self.ruf_v[ri]) / 0.5, 0, 1) * np.clip((1119.0 - ta) / 0.6, 0, 1))
        if not unter: modus = np.where(~geht & (lv > 0.66), 8, np.where(~geht & (lv > 0.22), 7, modus))
        P3 = np.concatenate([Pk, np.full((n, 1), self.zf)], 1); P3[:, 2] += 0.05 * np.maximum(np.sin(ta * 8.0 + np.arange(n)), 0) * (lv > 0.66)
        fl = [(B.o[nm][0], B.o[nm][1], B.o[nm][2], 0.36) for nm in B.o] + [(x, y, self.zf, 0.36) for x, y in self.pp] + [(s[0], s[1], s[2], 0.36) for s in self.sold]
        if not unter: fl += [(x, y, self.zf, 0.36) for (x, y, w) in self.wachen]
        if ta < 1126.0 or float(np.linalg.norm(cam.eye[:2] - np.array([self.x1, yT]))) < 45.0: innen.schatten(R, cam, fl, 0.42, ringe=8)   # k15 zeichnet keine Bodenflecken: in der Schlusstotale keine
        V.draw(hell, cam, sonne(ta)[0], P=P3, modus=modus, wahl=u > 0); hell(hf)
        # Priester (rufen 1110,7–1118,6), Tempelwachen, Kulisse (Soldaten, Richterstuhl), Hauptfiguren
        pr = pulse(ta, 1110.7, 1118.6, 0.5, 0.6); R.draw(self.m_pr[int(round(ease(pr) * (len(self.m_pr) - 1)))])
        if not unter:
            for (x, y, w) in self.wachen: N.g_wache.draw(x, y, self.zf, w, 0.0, stehend=True)
        B.nah(); R.draw(N.m_kul); N.tor_zeichnen(self.tor_auf(ta)); hell(1.0)
        # die Linie, die die Anklaeger nicht ueberschreiten (k13 -> k15), und Pilatus' Weg zwischen draussen und drinnen (klingt aus k13 aus)
        R.line(N.l_lin, BERN, 3.0, float(np.interp(ta, [A0, 1126.0, A1], [0.85, 0.75, 0.75])), emis=1.3, dash=0.0, depth="vorn", vor=0.02)
        ah = pulse(ta, 1044.6, 1053.4, 0.5, 0.5)
        if ah > 0: R.line(self.l_hin, BERN, 2.5, 0.7 * ah, emis=1.2, dash=0.0, depth="vorn", vor=0.02)
        # der Gefangene ist drinnen: blaue Marke hinter dem Tor (wie k13); unter der Karte wechselt sie in die Form, mit der k15 beginnt
        if not unter:
            q = (self.x1 - 5.0, yT, zt + 1.6); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.5, KG.BLAU, emis=0.55, alpha=0.6); R.ctx.depth_func = "<"
        else:
            x, y, z = N.gef(A1)[:3]; d = float(np.linalg.norm(cam.eye - np.array([x, y, z]))); g_ = float(np.clip(d / 150.0, 0.5, 4.0)) * float(np.clip((d - 55.0) / 45.0, 0, 1))
            if g_ > 0.01:
                q = (x, y, z + 2.5); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.9 * g_, KG.BLAU, emis=0.8, alpha=0.5); R.ctx.depth_func = "<"; self.p_b.draw([q], 0.9 * g_, KG.BLAU, emis=1.1)
        # "walking back and forth": sein Weg zwischen draussen und drinnen
        # der Satz: von Kaiphas zu Pilatus (1115,2) und weiter nach Westen (1117,0 "… of Caesar")
        R.line(self.l_satz, ROT, 3.4, pulse(ta, 1115.2, 1120.4, 0.1, 0.6), emis=2.6, to=ease(ramp(ta, 1115.2, 1116.9)), depth="vorn", vor=0.02)
        R.line(self.l_west, ROT, 3.4, pulse(ta, 1117.2, 1120.6, 0.1, 0.5), emis=2.6, to=ease(ramp(ta, 1117.2, 1119.6)), depth="vorn", vor=0.02)

        o = Overlay(cam); kopf_p = lambda nm, hoch=1.95: B.ort(nm, hoch)
        if ka < 0.995: self.schilder(o, cam, ta, 1.0 - ka, Ls, Lz, kopf, (aJ, aV, aW, aBz), P3)
        if ka > 0: self.reich(o, ta, ka, Lt, aT)
        self.tafeln(o, ta)
        KG.uhr(o, 5, 1.0, zusatz="6 A.M." if ta < 1086.2 else "MORNING")
        Wt.schluss(cam, ta - 914.2, 0.25); arr = R.end(None, bloom=0.6, thr=0.95, vig=0.38); im = Image.fromarray(arr).convert("RGBA")   # Schrift NACH dem Bild (wie k13/k15)
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                               # keine Blende: k13 endet hier, k15 beginnt hier

    # -------------------------------------------------------------------------------------------- Schilder und Lupen am Modell
    def schilder(self, o, cam, ta, al, Ls, Lz, kopf, a_, P3):
        B = self.B; zp, zt, yT = self.zp, self.zt, self.yT; aJ, aV, aW, aBz = a_; tor = (-611.8, yT, zt + 2.6)
        pk = B.ort("kaiphas", 1.98); pp = B.ort("pilatus", 2.0) if "pilatus" in B.o else None; gr = (-592.0, yT + 1.2, zp + 2.2)
        k13 = pulse(ta, 1038.9, 1053.2, 0.4, 0.5) * al                                                     # die beiden Schilder, mit denen k13 endet, klingen aus
        KG.schild(o, (self.K0[0] + 3.0, self.K0[1], zp + 2.0), "OUTSIDE: THE ACCUSERS", k13, dx=120, dy=130, size=28, fill=AMBER, dot=False)
        KG.schild(o, (self.x1 - 0.2, yT, zt + 3.6), "INSIDE: THE ACCUSED", k13, dx=-170, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        KG.quelle(o, "JOHN 18:28–29", pulse(ta, 1022.4, 1052.6, 0.5, 0.3) * al)
        if pp is not None: KG.schild(o, pp, "PILATE", pulse(ta, 1049.0, 1052.6, 0.3, 0.5) * al, dx=-80, dy=-90, size=26, fill=RED, sub="prefect of Judaea", dot=False)
        KG.schild(o, gr, "A SMALL GROUP OF PRIESTS", pulse(ta, 1053.7, 1056.3, 0.3, 0.4) * al, dx=-120, dy=-150, size=28, fill=AMBER, sub="not “the Jewish people”", dot=False)
        KG.schild(o, pk, "CAIAPHAS", pulse(ta, 1063.2, 1066.2, 0.3, 0.4) * al, dx=80, dy=-70, size=24, fill=AMBER, dot=False)
        # die Vorwuerfe: Blasen an Kaiphas' Kopf, aufs Wort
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
        KG.schild(o, (-578.0, yT + 6.0, zp + 2.4), "A CROWD GATHERS", pulse(ta, 1087.7, 1091.4, 0.4, 0.5) * al, dx=-330, dy=-170, size=28, fill=AMBER, sub="number assumed", dot=False)
        # die Wahl: zwei Lupen nebeneinander (1095,8 "this man" – 1097,0 "or a man called Barabbas")
        if Ls is not None and aW > 0 and an is not None:
            KG.lupe(o, Ls, (470, 360), 210, an, al, KG.BLAU_T, "JESUS OF NAZARETH", None, seite="u", ein=aW)
        if Lz is not None and aBz > 0 and an is not None:
            KG.lupe(o, Lz, (1450, 360), 210, an, al, AMBER, "BARABBAS", "place of custody unknown", seite="u", ein=aBz)
        # die Menge ruft (1107,4–1110): kleine Blasen ueber einzelnen Koepfen
        for j, i in enumerate(self.rufer):
            blase.zeichne(o, cam, (P3[i, 0], P3[i, 1], zp + 1.86), "k14_kette", pulse(ta, 1107.6 + 0.22 * j, 1110.3 + 0.1 * j, 0.2, 0.3) * al, "l" if j % 2 else "r", 0.62)
        if "barabbas" in B.o: KG.schild(o, B.ort("barabbas", 1.95), "BARABBAS", pulse(ta, 1109.6, 1114.2, 0.3, 0.5) * al, dx=70, dy=-80, size=24, fill=AMBER, dot=False)
        # der Satz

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
        o.text((S_[int(len(S_) * 0.36)][0], S_[int(len(S_) * 0.36)][1] + 18), "by sea (route schematic)", "Inter-Medium.otf", 17, TEXT_DIM, aS * (1 - ramp(ta, 1139.0, 1139.6)), "m", 0.8)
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
        KG.tafel(o, "ONE PRISONER RELEASED", "custom known only from the gospels", pulse(ta, 1093.6, 1103.4, 0.4, 0.4)); KG.quelle(o, "MARK 15:6–15", pulse(ta, 1093.6, 1110.6, 0.4, 0.5))
        KG.tafel(o, "“NO FRIEND OF CAESAR”", None, pulse(ta, 1117.0, 1119.4, 0.25, 0.4), farbe=RED); KG.quelle(o, "JOHN 19:12", pulse(ta, 1117.0, 1119.4, 0.25, 0.4))
        KG.tafel(o, "A COMPLAINT TO TIBERIUS", None, pulse(ta, 1129.8, 1136.0, 0.4, 0.5))
        KG.quelle(o, "PHILO  ·  EMBASSY TO GAIUS 299–305", pulse(ta, 1126.8, 1136.0, 0.4, 0.5))
        KG.tafel(o, "RECALLED TO ROME", None, pulse(ta, 1139.3, 1144.4, 0.3, 0.5), farbe=RED)
        a = pulse(ta, 1146.5, 1153.9, 0.3, 0.5)
        if a > 0:
            o.plate((70, 848, 700, 1024), 0.85 * a)
            for i, (tz, s) in enumerate(((1146.8, "BRIBES"), (1147.8, "CLUBS"), (1149.0, "EXECUTIONS WITHOUT TRIAL"))): o.text((96, 864 + 52 * i), s, "Inter-Bold.otf", 30, RED, a * ramp(ta, tz, tz + 0.25), "l", 1.5, shadow=False)
            KG.quelle(o, "PHILO  ·  EMBASSY TO GAIUS 302   ·   JOSEPHUS  ·  JEWISH WAR 2.175–177", a)
        a = pulse(ta, 1154.5, 1157.7, 0.35, 0.4)
        KG.tafel(o, "AD 36/37", "Pilate is recalled to Rome", a, farbe=RED); KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 18.88–89", a)

if __name__ == "__main__": run(Szene())
