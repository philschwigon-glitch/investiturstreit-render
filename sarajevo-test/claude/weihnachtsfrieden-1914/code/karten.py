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
