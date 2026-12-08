"""Die Menge im Hof als reine Funktion der Zeit (Regie T1-T3).
- Rund ein Drittel GEHT auf festen Wegen: Ringe um den inneren Bezirk, die meisten gegen den Uhrzeigersinn (Mischna Middot 2,2: wer den
  Tempelberg betritt, wendet sich nach rechts und geht herum). Vier Spuren je Ring, je Spur ein Tempo – niemand laeuft durch den andern.
  Schrittphase = Wegstrecke / Schrittlaenge, die Fuesse rutschen nicht. Die Bewegung selbst rechnet der Vertex-Shader (drei.FIGUR).
- Die anderen stehen in Gruppen AUSSERHALB der Wege und bewegen sich sichtbar (Kopf, Rumpf, Gewicht) – ebenfalls im Shader.
- Kameragasse: entlang der Bodenspur einer Fahrt in Kopfhoehe wird niemand aufgestellt. Wer der Kamera auf seinem Weg begegnen
  wuerde, wird beim Aufbau ein Stueck auf seiner Spur versetzt (_raeume) – er ist dann einfach frueher oder spaeter dort.
  Nie wird eine Figur skaliert, ausgeblendet oder im Bild verschoben.
- Feinheit je Exemplar EINMAL je Fahrtabschnitt (plane()), aus dem kleinsten Abstand zur Kamera ueber den Abschnitt – kein Wechsel im Bild.
- Alle Fuesse stehen auf welt.boden_z."""
import math, os
import numpy as np
from scipy.spatial import cKDTree
import tempel2 as T
import gestalt as G
import welt

SPUR = 0.75; TEMPO = (0.58, 0.70, 0.70, 0.95); RICHT = (-1, 1, 1, 1)        # vier Spuren je Ring: Abstand, Tempo m/s, Richtung (+1 = gegen den Uhrzeigersinn)
NAH, MITTEL = 12.0, 70.0                                                    # Grenzen der Feinheit (m, kleinster Abstand ueber den Abschnitt)
GASSE = 1.15                                                                # halbe Breite der Kameragasse


def ring(x0, x1, y0, y1, ds=0.5, rund=9.0):
    """Geschlossener Rundweg (Rechteck mit runden Ecken, gegen den Uhrzeigersinn). -> Punkte (M,2) im Abstand ds."""
    E = np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float); P = []
    for i in range(4):
        e0, e1, e2 = E[i - 1], E[i], E[(i + 1) % 4]; a = e1 + (e0 - e1) / np.linalg.norm(e0 - e1) * rund; b = e1 + (e2 - e1) / np.linalg.norm(e2 - e1) * rund
        for u in np.linspace(0, 1, 14): P.append((1 - u) ** 2 * a + 2 * u * (1 - u) * e1 + u * u * b)
    P = np.array(P + P[:1]); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); cs = np.concatenate([[0], np.cumsum(seg)]); n = int(cs[-1] / ds)
    s = np.linspace(0, cs[-1], n, endpoint=False); return np.stack([np.interp(s, cs, P[:, 0]), np.interp(s, cs, P[:, 1])], 1)


# Rundwege: im grossen Suedhof und im Nordhof, je mehrere ineinander. (Der innere Bezirk reicht im Modell bis an die Osthalle,
# ein Rundgang um ihn herum ist nicht frei. Mischna Middot 2,2 – rechts herum – gilt hier je Hof.)
WEGE = [(-126 + k, 104 - k, -186 + k, -60 - k) for k in (18, 27, 36, 45)] + [(-126 + k, 118 - k, 60 + k, 200 - k) for k in (0, 9, 18)]


class Menge:
    def __init__(self, R, n=26000, seed=11, anteil=0.36, fahrten=(), meiden=(), wege=WEGE):
        """fahrten: [(Fahrt, t0, t1)] – Kamerafahrten, deren Bodenspur (Auge unter 4 m) frei bleibt. meiden: [(x, y, radius)]."""
        self.R = R; n = int(os.environ.get("MENGE_N", n)); rng = np.random.default_rng(seed); self.fahrten = list(fahrten)
        # ---- Wege
        self.ringe = []
        for d in wege:
            P = ring(*d)
            if not T.hof_frei(P[:, 0], P[:, 1], 2.2).all(): print('Weg nicht frei:', d); continue
            t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; L = len(P) * np.linalg.norm(P[1] - P[0])
            self.ringe.append(dict(P=P, t=t, nrm=np.stack([-t[:, 1], t[:, 0]], 1), L=float(L), d=d))
        # ---- Gehende
        ng = int(n * anteil); je = max(1, ng // (len(self.ringe) * 4)); Wr, Wj, Ws = [], [], []
        for ri, rg in enumerate(self.ringe):
            for j in range(4):
                gro = np.where(rng.random(je) < 0.45, rng.uniform(0.0, 0.25, je), rng.exponential(1.0, je)); frei = rg["L"] - 0.9 * je; gro = gro / gro.sum() * max(frei - 0.0, 1.0) * 0.999; s0 = np.cumsum(0.9 + gro) + rng.uniform(0, rg["L"])   # Mindestabstand 0,9 m, Rest in Trauben und Luecken
                Wr.append(np.full(je, ri)); Wj.append(np.full(je, j)); Ws.append(s0 % rg["L"])
        self.w_ring = np.concatenate(Wr); self.w_spur = np.concatenate(Wj); self.w_s0 = np.concatenate(Ws); ng = len(self.w_s0)
        # ---- Stehende in Gruppen, ausserhalb der Wege, der Kameragasse und der gemiedenen Orte
        weg = cKDTree(np.concatenate([r["P"] for r in self.ringe])); spur = self._bodenspur(); gasse = cKDTree(spur) if len(spur) else None
        sa, sb, su, sn, sl = T._kante("S"); P = []; grp = []; ngr = 0; soll = n - ng
        while len(P) < soll * 1.9:
            x = rng.uniform(-160, 160, 20000); y = rng.uniform(-250, 250, 20000)
            w = np.where(y < -40, 1.0, 0.42) * np.where(T.in_halle(x, y), 0.55, 1.0) * (0.35 + 0.65 * (np.sin(x * 0.11 + 1.3 * np.sin(y * 0.07)) * np.sin(y * 0.09 + 1.1 * np.sin(x * 0.05)) > -0.35))
            ok = rng.random(20000) < w
            for cx, cy in zip(x[ok], y[ok]):
                k = int(rng.choice((1, 2, 3, 4, 5, 6, 8), p=(0.22, 0.22, 0.18, 0.14, 0.10, 0.08, 0.06))); r = 0.34 * math.sqrt(k) + 0.15
                aa = rng.uniform(0, 6.28, k); rr = r * np.sqrt(rng.uniform(0.15, 1.0, k)) if k > 1 else np.zeros(1)
                P += list(zip(cx + rr * np.cos(aa), cy + rr * np.sin(aa))); grp += [ngr] * k; ngr += 1
        P = np.array(P); grp = np.array(grp); x, y = P[:, 0], P[:, 1]; dS = (x - sa[0]) * sn[0] + (y - sa[1]) * sn[1]
        ok = T.hof_frei(x, y, 0.8) & ~((dS > T.KS[3] + 2.0) & (dS < T.KS[3] + 20.0)) & (weg.query(P)[0] > 1.5 * SPUR + 0.75)
        if gasse is not None: ok &= gasse.query(P)[0] > GASSE
        for mx, my, mr in meiden: ok &= np.hypot(x - mx, y - my) > mr
        P = P[ok]; grp = grp[ok]; keep = np.ones(len(P), bool)
        for a, b in cKDTree(P).query_pairs(0.50): keep[b] = False
        P = P[keep][:soll]; grp = grp[keep][:soll]; ns = len(P); self.s_p = P
        rot = np.arctan2(T.H0[1] - P[:, 1], T.H0[0] - P[:, 0]) + rng.normal(0, 0.45, ns)                               # die meisten schauen zum Heiligtum
        frei_ = rng.random(ns) < 0.30; rot[frei_] = rng.uniform(0, 2 * math.pi, frei_.sum())
        gm = np.zeros((grp.max() + 1, 3)); np.add.at(gm, grp, np.concatenate([P, np.ones((ns, 1))], 1)); gm = gm[:, :2] / np.maximum(gm[:, 2:], 1)
        zur = np.hypot(gm[grp, 0] - P[:, 0], gm[grp, 1] - P[:, 1]) > 0.25; rede = zur & (rng.random(grp.max() + 1)[grp] < 0.45)
        rot[rede] = np.arctan2(gm[grp[rede], 1] - P[rede, 1], gm[grp[rede], 0] - P[rede, 0]) + rng.normal(0, 0.3, rede.sum()); self.s_rot = rot
        # ---- Gestalt je Mensch (Gehende zuerst, dann Stehende); Kennung = laufende Nummer + 1
        N = ng + ns; self.n, self.ng = N, ng
        typ = rng.choice(len(G.MENGE_TYPEN), N, p=[0.22, 0.15, 0.13, 0.06, 0.21, 0.11, 0.12]); frau = (typ == 4) | (typ == 5); kind = typ == 6; self.typ = typ
        self.tint = (np.where(frau[:, None], np.array(G.FARBEN + G.NATUR[:2])[rng.integers(len(G.FARBEN) + 2, size=N)], np.array(G.NATUR)[rng.integers(len(G.NATUR), size=N)]) * rng.uniform(0.90, 1.04, (N, 1))).astype(np.float32)
        self.gr = np.where(kind, rng.uniform(0.60, 0.78, N), np.where(frau, rng.uniform(0.97, 1.03, N), rng.uniform(0.95, 1.04, N))); self.kenn = np.arange(1, N + 1, dtype=np.float32)
        v = np.array(TEMPO)[self.w_spur] * np.array([1.0, 0.94, 1.06, 1.0, 0.97, 1.03])[self.w_ring % 6]; self.w_v = v * np.array(RICHT)[self.w_spur]
        self.w_schritt = self.gr[:ng] * (0.55 + 0.75 * np.abs(v))                                                        # Weg je Doppelschritt
        self.w_ph0 = rng.uniform(0, 2 * math.pi, ng); self.w_seit = rng.uniform(-0.12, 0.12, ng); self._raeume()
        self.netze = {}; self._plan = None

    def _naehe(self, idx=None):
        """Kleinster Abstand jedes Gehenden zur Kamera (in Kopfhoehe) ueber alle Fahrten."""
        d = np.full(self.n, 9e9)
        for f, t0, t1 in self.fahrten:
            for t in np.arange(t0, t1 + 0.05, 0.1):
                e = f.auge(t)
                if e[2] < 4.0: x, y, *_ = self.orte(t); d = np.minimum(d, np.hypot(x - e[0], y - e[1]))
        return d[:self.ng]

    def _raeume(self, frei=1.25):
        """Gehende, die der Kamera naeher als 'frei' kaemen, auf ihrer Spur versetzen (in eine Luecke von mindestens 0,85 m)."""
        if not self.fahrten: return
        for runde in range(40):
            zu = np.where(self._naehe() < frei)[0]
            if not len(zu): break
            for i in zu:
                L = self.ringe[self.w_ring[i]]["L"]; spur = np.where((self.w_ring == self.w_ring[i]) & (self.w_spur == self.w_spur[i]))[0]; spur = spur[spur != i]
                for k in range(1, 400):
                    s = (self.w_s0[i] + (0.45 * k + 1.2 * runde) * (1 if k % 2 else -1)) % L; ab = np.abs((self.w_s0[spur] - s + L / 2) % L - L / 2)
                    if ab.min() > 0.85: self.w_s0[i] = s; break
        self.versetzt = int(runde)

    def _bodenspur(self):
        pts = []
        for f, t0, t1 in self.fahrten:
            for t in np.arange(t0, t1 + 0.4, 0.1):
                e = f.auge(t)
                if e[2] < 4.0: pts.append(e[:2])
        return np.array(pts) if pts else np.zeros((0, 2))

    def orte(self, t, cam=None):
        """-> x, y, Blickwinkel, Gangphase, Schrittweite/4 fuer alle (Gehende zuerst). Reine Funktion von t."""
        ng = self.ng; x = np.empty(self.n); y = np.empty(self.n); rot = np.empty(self.n); ph = np.zeros(self.n); amp = np.zeros(self.n)
        for ri, rg in enumerate(self.ringe):
            m = np.where(self.w_ring == ri)[0]; s = (self.w_s0[m] + self.w_v[m] * t) % rg["L"]; M = len(rg["P"]); f = s / rg["L"] * M; i0 = np.floor(f).astype(int) % M; i1 = (i0 + 1) % M; u = (f - np.floor(f))[:, None]
            p = rg["P"][i0] * (1 - u) + rg["P"][i1] * u; tg = rg["t"][i0] * (1 - u) + rg["t"][i1] * u; nr = rg["nrm"][i0] * (1 - u) + rg["nrm"][i1] * u; o = ((self.w_spur[m] - 1.5) * SPUR + self.w_seit[m])[:, None]
            x[m] = p[:, 0] + nr[:, 0] * o[:, 0]; y[m] = p[:, 1] + nr[:, 1] * o[:, 0]; sg = np.sign(self.w_v[m]); rot[m] = np.arctan2(tg[:, 1] * sg, tg[:, 0] * sg)
        ph[:ng] = self.w_ph0 + 2 * math.pi * np.abs(self.w_v) * t / self.w_schritt; amp[:ng] = self.w_schritt / 4.0
        x[ng:] = self.s_p[:, 0]; y[ng:] = self.s_p[:, 1]; rot[ng:] = self.s_rot
        return x, y, rot, ph, amp

    def plane(self, fahrt, t0, t1, schritt=0.25):
        """Feinheit je Mensch fuer den Abschnitt [t0, t1] festlegen (kleinster Abstand zur Kamera) und die Netze dafuer anlegen."""
        d = np.full(self.n, 1e9)
        for t in np.arange(t0, t1 + schritt, schritt):
            c = fahrt.cam(min(t, t1)); x, y, *_ = self.orte(min(t, t1), c); e = c.eye; d = np.minimum(d, np.sqrt((x - e[0]) ** 2 + (y - e[1]) ** 2 + (e[2] - 1.0) ** 2) * (c.fov / 38.0))
        fein = np.where(d < NAH, 2, np.where(d < MITTEL, 1, 0)); self._plan = []
        for k, name in enumerate(G.MENGE_TYPEN):
            for f in (0, 1, 2):
                idx = np.where((self.typ == k) & (fein == f))[0]
                if not len(idx): continue
                key = (k, f)
                if key not in self.netze or self.R._ib[id(self.netze[key][0])][1] < len(idx): self.netze[key] = self.R.mesh(G.menge_netz(name, f), platz=len(idx) + 64)
                self._plan.append((key, idx))
        self.fein = fein; return {f: int((fein == f).sum()) for f in (0, 1, 2)}

    def setze(self, t, cam):
        """Exemplare fuer das Bild zur Zeit t schreiben; -> Liste der Netze (fuer Schatten und Zeichnen)."""
        x, y, rot, ph, amp = self.orte(t, cam); z = welt.boden_z(x, y) + welt.SOHLE
        I = np.concatenate([np.stack([x, y, z, self.gr], 1), self.tint, np.stack([rot, ph % (2 * math.pi), amp, self.kenn], 1)], 1).astype(np.float32); out = []
        for key, idx in self._plan: out.append(self.R.instances(self.netze[key], I[idx]))
        self._inst = I; return out
