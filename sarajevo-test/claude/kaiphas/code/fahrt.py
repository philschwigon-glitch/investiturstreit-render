"""Kamerafahrten als EIN durchgehender Zug (Regie T5): Catmull-Rom durch Stuetzpunkte fuer Auge, Ziel und Bildwinkel, die Zeit
der Stuetzpunkte ist der Kurvenparameter – also kein Anhalten an den Stuetzpunkten. Sanft nur am Anfang und Ende der Fahrt
(durch doppelte Endpunkte). Stuetzpunkte an Wortzeiten binden. Alles reine Funktion von t."""
import math
import numpy as np
from drei import Cam


def cam_fest(eye, ziel, fov=38.0, near=0.25, far=9000.0):
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; lg = float(np.linalg.norm(d))
    return Cam(z, lg, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / lg)), fov).tiefe(near, far)


class Fahrt:
    def __init__(self, punkte, near=0.25, far=9000.0):
        """punkte: [(zeit, auge, ziel, bildwinkel)], Zeiten aufsteigend."""
        self.t = np.array([p[0] for p in punkte], float); self.near, self.far = near, far
        self.w = np.array([[*p[1], *p[2], p[3]] for p in punkte], float)

    def _wert(self, t):
        T, Wt = self.t, self.w; t = min(max(t, T[0]), T[-1]); i = int(min(np.searchsorted(T, t, side="right") - 1, len(T) - 2))
        p1, p2 = Wt[i], Wt[i + 1]; h = T[i + 1] - T[i]
        m1 = (p2 - Wt[i - 1]) / (T[i + 1] - T[i - 1]) if i > 0 else np.zeros(7)                       # Steigungen: zentrale Differenzen, an den Enden 0 (sanfter Start/Halt)
        m2 = (Wt[i + 2] - p1) / (T[i + 2] - T[i]) if i + 2 < len(T) else np.zeros(7)
        u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
        return (2 * u3 - 3 * u2 + 1) * p1 + (u3 - 2 * u2 + u) * h * m1 + (-2 * u3 + 3 * u2) * p2 + (u3 - u2) * h * m2

    def auge(self, t): return self._wert(t)[:3]
    def ziel(self, t): return self._wert(t)[3:6]

    def cam(self, t):
        w = self._wert(t); return cam_fest(w[:3], w[3:6], float(w[6]), self.near, self.far)

    def pruefe(self, schritt=1 / 30):
        """Groesste Schwenkgeschwindigkeit (Grad/s) und groesste Fahrgeschwindigkeit (m/s) der Fahrt."""
        ts = np.arange(self.t[0], self.t[-1], schritt); E = np.array([self.auge(t) for t in ts]); Z = np.array([self.ziel(t) for t in ts]); d = Z - E; d /= np.linalg.norm(d, axis=1)[:, None]
        w = np.degrees(np.arccos(np.clip((d[1:] * d[:-1]).sum(1), -1, 1))) / schritt; v = np.linalg.norm(E[1:] - E[:-1], axis=1) / schritt
        return float(w.max()), float(v.max())
