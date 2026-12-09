"""Wochen-Zeitstrahl (Montag bis Sonntag der Passawoche), in Lage und Groesse wie zeit.zeitstrahl: Platte unten, y = 930.
Tage als Felder; "jetzt" als Bernstein-Marke; Marken (Tag + Anteil des Tages, Text). Wochentage nach dem Sprechertext;
Passa am Freitagabend nach der Zaehlung des Johannesevangeliums (siehe quellen/faktencheck.md, A16)."""
from drei import *

TAGE = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")


def wochenstrahl(o, ta, t0, t1, jetzt, marken=(), y=930, x0=330, x1=1590, a=1.0, blende=0.6):
    """jetzt = Tag als Zahl (0.0 = Montag frueh, 0.5 = Montag Mittag, 4.75 = Freitag 18 Uhr) oder (von, bis, ua, ub) fuer eine laufende Marke.
    marken = [(tag, text, einblendzeit, farbe)]."""
    ax = a * pulse(ta, t0, t1, blende, blende)
    if ax <= 0.004: return None
    xx = lambda d: x0 + (x1 - x0) * d / 7.0
    o.plate((x0 - 80, y - 92, x1 + 80, y + 74), ax * 0.82)
    o.line([(x0, y), (x1, y)], (120, 132, 152), 3.0, ax * 0.8)
    for k, name in enumerate(TAGE):
        o.line([(xx(k), y - 12), (xx(k), y)], (104, 116, 138), 2.0, ax * 0.9)
        o.text((xx(k + 0.5), y - 40), name, "Inter-Bold.otf", 17, TEXT_DIM, ax * 0.95, "m", 2.0, shadow=False)
    o.line([(xx(7), y - 12), (xx(7), y)], (104, 116, 138), 2.0, ax * 0.9)
    for d, lab, ein, col in marken:
        al = ax * ramp(ta, ein, ein + 0.3); x = xx(d); col = col or TEXT
        o.line([(x, y - 14), (x, y + 14)], col, 3.0, al); o.text((x, y + 26), lab, "Inter-Bold.otf", 22, col, al, "m", 2.0)
    jw = jetzt if isinstance(jetzt, (int, float)) else jetzt[0] + (jetzt[1] - jetzt[0]) * ramp(ta, jetzt[2], jetzt[3])
    x = xx(jw); o.line([(x, y - 18), (x, y + 18)], AMBER, 3.0, ax); o.dot((x, y), 7.0, AMBER, ax)
    return xx
