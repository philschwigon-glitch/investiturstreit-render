"""Lagebezug: Rahmen des Tempelbergs in echten Koordinaten.
Rahmen (alle Modelle): Meter; y-Achse laeuft entlang der Westmauer (zeigt 10,3 Grad westlich von Nord), z = 0 auf Hofhoehe (738 m ue. M.).
Ecken der Plattform aus OpenStreetMap (Relation 5862584 "Temple Mount", heutiger Haram = herodianische Umfassung):
Suedmauer 281 m, Ostmauer 470 m, Nordmauer 319 m, Westmauer 492 m – deckt sich mit der Literatur (280/470/315/488).
Hoehen: data/hoehen-jerusalem.npz (Terrarium-Kacheln, HEUTIGES Gelaende). Antike Taeler lagen tiefer (Schutt von 2000 Jahren):
tal_antik() vertieft Tyropoion und Kidron nach Grabungsangaben – Annahme, im Bild gekennzeichnet."""
import math, os
import numpy as np

LON0, LAT0 = 35.2354, 31.7780                      # Bezugspunkt (etwa Hofmitte)
MX, MY = 111320.0 * math.cos(math.radians(LAT0)), 110950.0
A = math.radians(10.26)                            # Drehung Welt -> Rahmen
Z0 = 738.0                                         # Hofhoehe ue. M.
_E = [(35.23462, 31.77567), (35.23756, 31.77608), (35.23706, 31.7803), (35.2337, 31.78003)]   # SW, SO, NO, NW (lon, lat)


def _roh(lon, lat):
    x, y = (np.asarray(lon) - LON0) * MX, (np.asarray(lat) - LAT0) * MY
    return x * math.cos(A) + y * math.sin(A), -x * math.sin(A) + y * math.cos(A)


_c = [_roh(*e) for e in _E]
_OX, _OY = (min(c[0] for c in _c) + max(c[0] for c in _c)) / 2, (min(c[1] for c in _c) + max(c[1] for c in _c)) / 2


def rahmen(lon, lat):
    """Laenge/Breite -> Rahmen (x, y) in Metern."""
    x, y = _roh(lon, lat); return x - _OX, y - _OY


def welt(x, y):
    """Rahmen -> (lon, lat)."""
    x, y = np.asarray(x) + _OX, np.asarray(y) + _OY
    wx, wy = x * math.cos(A) - y * math.sin(A), x * math.sin(A) + y * math.cos(A)
    return LON0 + wx / MX, LAT0 + wy / MY


SW, SO, NO, NW = [tuple(float(v) for v in rahmen(*e)) for e in _E]
ECKEN = [SW, SO, NO, NW]
NORD = (math.sin(A), math.cos(A))                  # Nordrichtung im Rahmen
OST = (math.cos(A), -math.sin(A))

_D = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "hoehen-jerusalem.npz"))
_H = _D["h"]; _lon0, _lon1, _lat0, _lat1 = float(_D["lon0"]), float(_D["lon1"]), float(_D["lat0"]), float(_D["lat1"])
_n = 2 ** 14


def _merc(lat):
    return (1 - np.arcsinh(np.tan(np.radians(lat))) / math.pi) / 2 * _n


_y_oben, _y_unten = float(_merc(_lat1)), float(_merc(_lat0))


def hoehe_heute(x, y):
    """Heutige Gelaendehoehe (m ue. M.) an Rahmenpunkten, bilinear."""
    lon, lat = welt(x, y); h, w = _H.shape
    u = np.clip((lon - _lon0) / (_lon1 - _lon0) * w - 0.5, 0, w - 1.001); v = np.clip((_merc(lat) - _y_oben) / (_y_unten - _y_oben) * h - 0.5, 0, h - 1.001)
    i, j = v.astype(int), u.astype(int); a, b = v - i, u - j
    return (_H[i, j] * (1 - a) * (1 - b) + _H[i, j + 1] * (1 - a) * b + _H[i + 1, j] * a * (1 - b) + _H[i + 1, j + 1] * a * b)


def in_plattform(x, y, rand=0.0):
    """True innerhalb des Trapezes (rand > 0 = nach innen eingerueckt)."""
    x, y = np.asarray(x, float), np.asarray(y, float); ok = np.ones(np.broadcast(x, y).shape, bool)
    for (ax, ay), (bx, by) in zip(ECKEN, ECKEN[1:] + ECKEN[:1]):
        L = math.hypot(bx - ax, by - ay); ok &= ((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / L >= rand
    return ok


if __name__ == "__main__":
    print("Ecken SW SO NO NW:", [tuple(round(v, 1) for v in e) for e in ECKEN])
    for nm, lo, la in (("Hof", 35.2354, 31.778), ("Oelberg", 35.2445, 31.779), ("Kidron", 35.2388, 31.7775), ("Oberstadt", 35.2295, 31.7745), ("Siloah", 35.2350, 31.7705)):
        x, y = rahmen(lo, la); print(nm, round(float(x)), round(float(y)), round(float(hoehe_heute(np.array([x]), np.array([y]))[0]) - Z0, 1))
