"""Kamerafahrten als EIN durchgehender Zug (Regie T5): Catmull-Rom durch Stuetzpunkte fuer Auge, Ziel und Bildwinkel, die Zeit
der Stuetzpunkte ist der Kurvenparameter – also kein Anhalten an den Stuetzpunkten. Sanft nur am Anfang und Ende der Fahrt
(durch doppelte Endpunkte). Stuetzpunkte an Wortzeiten binden. Alles reine Funktion von t."""
import math, os
import numpy as np
from drei import Cam


def cam_fest(eye, ziel, fov=38.0, near=0.25, far=9000.0):
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; lg = float(np.linalg.norm(d))
    return Cam(z, lg, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / lg)), fov).tiefe(near, far)


class Fahrt:
    def __init__(self, punkte, near=0.25, far=9000.0, frei=(False, False)):
        """punkte: [(zeit, auge, ziel, bildwinkel)], Zeiten aufsteigend. frei = (Anfang, Ende): dort laeuft die Bewegung schon bzw. weiter
        (Beschleunigung 0 statt Tempo 0) - fuer Fahrten, die aus einer Blende oder dem Dunkel kommen oder dorthin gehen."""
        self.frei = frei
        self.t = np.array([p[0] for p in punkte], float); self.near, self.far = near, far
        self.w = np.array([[*p[1], *p[2], p[3]] for p in punkte], float)

    def _wert(self, t):
        # Rueckmeldung 33, Q5: EINE zweifach stetige Kurve durch alle Stuetzpunkte (kubischer Spline, Tempo an beiden Enden 0) statt
        # Catmull-Rom je Abschnitt - dessen Beschleunigung sprang an jedem Stuetzpunkt (Ruck alle 1,2 bis 1,5 s). STETIG=1 nimmt die alte Kurve.
        T, Wt = self.t, self.w; t = min(max(t, T[0]), T[-1])
        if os.environ.get("STETIG", "2") != "1" and len(T) > 2:
            if not hasattr(self, "_sp"):
                from scipy.interpolate import CubicSpline
                self._sp = CubicSpline(T, Wt, axis=0, bc_type=tuple((2, np.zeros(7)) if f_ else (1, np.zeros(7)) for f_ in self.frei))
            return self._sp(t)
        i = int(min(np.searchsorted(T, t, side="right") - 1, len(T) - 2))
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


class Gimbal:
    """Kamerakopf wie an einer Drohne (Rueckmeldung 31, P4): Der Weg des Auges bleibt, die Blickrichtung einer Fahrt wird so nachgefuehrt,
    dass sie nie schneller als `grenze` Grad/s dreht und weich ein- und auslaeuft. Gesucht ist die Richtungskurve, die der gewuenschten am
    naechsten bleibt (kleinste Quadrate, Gewicht je Zeitpunkt), unter der Schranke fuer die Drehrate; danach geglaettet (sigma s).
    Einmal beim Aufbau gerechnet, danach reine Funktion der Zeit. roh(t) -> Cam, gewicht(t) -> wie wichtig der genaue Blick dort ist."""
    def __init__(self, roh, t0, t1, grenze=15.0, sigma=0.5, hz=60, near=0.3, far=9000.0, gewicht=None):
        from scipy.optimize import minimize
        from scipy.ndimage import gaussian_filter1d
        self.t0, self.t1, self.near, self.far = t0, t1, near, far; n = int(round((t1 - t0) * hz)) + 1; self.ts = ts = np.linspace(t0, t1, n); dt = (t1 - t0) / (n - 1)
        cs = [roh(min(t, t1 - 1e-6)) for t in ts]; self.E = E = np.array([c.eye for c in cs], float); D = np.array([np.asarray(c.target, float) - np.asarray(c.eye, float) for c in cs])
        self.lg = np.linalg.norm(D, axis=1); D /= self.lg[:, None]; self.fov = np.array([c.fov for c in cs], float)
        az = np.degrees(np.unwrap(np.arctan2(D[:, 1], D[:, 0]))); nk = np.degrees(np.arcsin(np.clip(D[:, 2], -1, 1)))
        w = np.ones(n) if gewicht is None else np.array([gewicht(t) for t in ts], float)
        def fuehre(o, gr):
            gr = np.broadcast_to(gr, (n - 1,)) * dt
            def f(p):
                x = p[0] + np.concatenate([[0.0], np.cumsum(p[1:])]); r = w * (x - o); g = 2 * r
                return float((r * (x - o)).sum()), np.concatenate([[g.sum()], np.cumsum(g[::-1])[::-1][1:]])
            p0 = np.concatenate([[o[0]], np.clip(np.diff(o), -gr, gr)])
            res = minimize(f, p0, jac=True, method="L-BFGS-B", bounds=[(None, None)] + [(-g_, g_) for g_ in gr], options=dict(maxiter=4000, maxfun=8000, ftol=1e-13, gtol=1e-9))
            return gaussian_filter1d(res.x[0] + np.concatenate([[0.0], np.cumsum(res.x[1:])]), sigma / dt, mode="nearest")
        # Die Schranke gilt fuer die ganze Drehung: je Zeitpunkt wird sie nach dem Bedarf auf Seite und Neigung verteilt (jede mindestens ein Viertel)
        c_ = np.maximum(np.cos(np.radians(0.5 * (nk[1:] + nk[:-1]))), 0.04); ra = gaussian_filter1d(np.abs(np.diff(az)) * c_, 0.7 / dt, mode="nearest") + 1e-6
        rn = gaussian_filter1d(np.abs(np.diff(nk)), 0.7 / dt, mode="nearest") + 1e-6; ga = np.maximum(ra / np.hypot(ra, rn), 0.25); gn = np.maximum(rn / np.hypot(ra, rn), 0.25)
        q = 0.96 * grenze / np.hypot(ga, gn); self.nk = fuehre(nk, q * gn); self.az = fuehre(az, q * ga / c_); self.abw = np.hypot((self.az - az) * np.cos(np.radians(nk)), self.nk - nk)

    def cam(self, t):
        u = min(max((t - self.t0) / (self.t1 - self.t0), 0.0), 1.0) * (len(self.ts) - 1); i = min(int(u), len(self.ts) - 2); u -= i
        e = self.E[i] * (1 - u) + self.E[i + 1] * u; a = math.radians(self.az[i] * (1 - u) + self.az[i + 1] * u); k = math.radians(self.nk[i] * (1 - u) + self.nk[i + 1] * u)
        lg = self.lg[i] * (1 - u) + self.lg[i + 1] * u; d = np.array([math.cos(a) * math.cos(k), math.sin(a) * math.cos(k), math.sin(k)])
        return cam_fest(e, e + d * lg, float(self.fov[i] * (1 - u) + self.fov[i + 1] * u), self.near, self.far)
