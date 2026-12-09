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

TYPEN = tuple(G.MENGE_TYPEN) + ("sitz",)


def netz(name, fein):
    """Netz eines Typs der Menge; 'sitz' = am Boden Sitzender (Beine untergeschlagen)."""
    if name == "sitz": return G.gestalt(art="umhang", saum=0.22, sitz=0.10, fein=fein, exemplar=True, phase=2.2)
    return G.menge_netz(name, fein)

ABST = 0.95                                                                 # Mindestabstand zweier Gehender verschiedener Gruppen im Strom (m)
NAH, MITTEL = 12.0, 70.0                                                    # Grenzen der Feinheit (m, kleinster Abstand ueber den Abschnitt)
RAND = 1.3                                                                  # so weit bleiben Stehende vom Rand eines Stroms weg
GASSE = 0.95                                                                # halbe Breite der Kameragasse


def ring(x0, x1, y0, y1, ds=0.5, rund=9.0, schl=1.0):
    """Geschlossener Rundweg (Rechteck mit Kreisboegen in den Ecken, gegen den Uhrzeigersinn). -> Punkte (M,2) im Abstand ds."""
    r = min(rund, (x1 - x0) / 2, (y1 - y0) / 2); P = []
    for (cx, cy), a0 in (((x1 - r, y0 + r), -0.5), ((x1 - r, y1 - r), 0.0), ((x0 + r, y1 - r), 0.5), ((x0 + r, y0 + r), 1.0)):
        for a in np.linspace(a0, a0 + 0.5, 24) * math.pi: P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    P = _resample(np.array(P + P[:1]), 0.25); P = P + schl * _schlenker(P[:, 0], P[:, 1]); return _resample(np.concatenate([P, P[:1]]), ds)


def _resample(P, ds):
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1); cs = np.concatenate([[0], np.cumsum(seg)]); n = int(cs[-1] / ds)
    s = np.linspace(0, cs[-1], n, endpoint=False); return np.stack([np.interp(s, cs, P[:, 0]), np.interp(s, cs, P[:, 1])], 1)


def _schlenker(x, y):
    """Sanfte Verbiegung aller Wege (bis rund 4 m, Wellen von 50-90 m): kein Weg ist schnurgerade, ineinander liegende Wege kreuzen sich nicht."""
    return np.stack([4.6 * np.sin(y * 0.071 + 0.9) + 2.2 * np.sin(y * 0.117 + x * 0.031), 4.6 * np.sin(x * 0.063 + 2.2) + 2.2 * np.sin(x * 0.109 - y * 0.027 + 1.0)], 1)   # staerker geschwungen (Rueckmeldung 21)


# Stroeme von Tor zu Tor (Rueckmeldung 29, M4) statt geschlossener Rundwege. Jeder Strom ist ein offener Weg, dessen Enden im Dunkeln liegen:
# unten im Treppenschacht eines Hulda-Tunnels oder an der Rueckwand einer Halle (unter dem Dach, an einem Tor der Umfassung). Dort erscheint
# und verschwindet man, ohne dass es im Bild aufploppt: s(t) = (s0 + v t) mod L, im Schacht steigt man die Stufen, im Dunkeln ist die Figur dunkel.
# Richtung (ERSCHLOSSEN, quellen/entscheidungen.md): die meisten kommen durch das Dreifachtor (Osten) herauf, wenden sich nach rechts, gehen um
# den inneren Bezirk und verlassen den Berg durch das Doppeltor (Westen) - Mischna Middot 2,2. Ein kleinerer Strom geht den umgekehrten Weg
# (Middot 2,2: "ausser dem, dem etwas zugestossen ist"; Middot 1,3: beide Hulda-Tore dienen als Ein- und Ausgang).
# (Punkte, halbe Breite im Schacht, Faktor der Verbreiterung im Hof, Gewicht der Belegung, Enden)
SO_, SW_ = 40.5, -67.4                                                       # Achsen der beiden Schaechte (Dreifachtor Ost, Doppeltor West)
WEGE = [
    dict(name="A", p=[(SO_ + 5.1, -203.6), (SO_ + 5.1, -179.0), (52, -172), (62, -184), (70, -193.4), (78, -193.4), (86, -193.4), (94, -193.4), (101, -189), (102.5, -176), (103, -130), (103, -60), (102, 0), (101, 45), (92, 74), (60, 84),
                      (0, 88), (-70, 92), (-118, 80), (-128, 40), (-128, -40), (-126, -90), (-116, -130), (-94, -160), (SW_ - 4.9, -177.0), (SW_ - 4.9, -201.6)], hw=1.7, f=2.6, gew=2.1, enden=("schacht", "schacht")),
    dict(name="B", p=[(SO_ + 1.1, -203.6), (SO_ + 1.1, -179.0), (39, -164), (30, -140), (17, -105), (6, -80), (-20, -74), (-60, -71), (-88, -76), (-99, -100), (-93, -135), (-77, -160), (SW_ - 1.0, -177.0), (SW_ - 1.0, -201.6)],
         hw=1.7, f=2.4, gew=1.5, enden=("schacht", "schacht")),
    dict(name="C", p=[(SW_ + 3.7, -201.6), (SW_ + 3.7, -177.0), (-57, -166), (-25, -160), (10, -163), (30, -169), (SO_ - 4.3, -179.0), (SO_ - 4.3, -203.6)], hw=2.2, f=1.5, gew=1.0, enden=("schacht", "schacht")),
    dict(name="N1", p=[(-151, 150), (-138, 150), (-90, 148), (-25, 158), (35, 176), (60, 198), (66, 218), (66, 231)], hw=2.4, f=1.6, gew=0.7, enden=("halle", "halle")),
    dict(name="N2", p=[(137, 118), (124, 118), (80, 112), (10, 118), (-70, 112), (-125, 120), (-138, 120), (-151, 120)], hw=2.2, f=1.5, gew=0.6, enden=("halle", "halle")),
    dict(name="N3", p=[(-58, 233), (-58, 220), (-64, 200), (-100, 186), (-138, 186), (-151, 186)], hw=2.0, f=1.4, gew=0.6, enden=("halle", "halle")),
    # Rueckmeldung 33, Q2: auf dem Hof laufen alle - weitere Stroeme von Halle zu Halle quer ueber die freien Flaechen
    dict(name="D", p=[(137, -122), (124, -122), (80, -130), (20, -136), (-40, -130), (-100, -122), (-138, -114), (-151, -114)], hw=3.0, f=1.8, gew=1.2, enden=("halle", "halle")),
    dict(name="E", p=[(137, 44), (124, 44), (117, 10), (115, -60), (118, -105), (124, -148), (137, -148)], hw=2.6, f=1.6, gew=1.0, enden=("halle", "halle")),
    dict(name="F", p=[(-151, 64), (-140, 64), (-139, 10), (-139, -60), (-140, -150), (-151, -150)], hw=2.2, f=1.3, gew=0.9, enden=("halle", "halle")),
    dict(name="G", p=[(-30, 233), (-30, 220), (-10, 192), (45, 150), (100, 142), (124, 150), (137, 150)], hw=2.8, f=1.7, gew=1.0, enden=("halle", "halle")),
    dict(name="H", p=[(-151, 100), (-138, 100), (-80, 104), (-20, 100), (40, 98), (90, 94), (124, 84), (137, 84)], hw=2.6, f=1.6, gew=0.9, enden=("halle", "halle")),
    dict(name="I", p=[(20, 233), (20, 220), (10, 200), (-40, 172), (-100, 162), (-138, 166), (-151, 166)], hw=2.4, f=1.5, gew=0.8, enden=("halle", "halle")),
]
SCHACHT_TIEF, SCHACHT_STUFEN = 5.0, 20


def schacht_z(x, y):
    """Trittflaeche im Treppenschacht eines Hulda-Tunnels (0 im Hof, bis -5 m an der Tunnelmuendung); kurz vor jeder Stufe hebt sich der Fuss."""
    a, b, u, n, lg = T._kante("S"); x, y = np.asarray(x, float), np.asarray(y, float); d = (x - a[0]) * n[0] + (y - a[1]) * n[1]
    f = np.clip((d - T.T_D0) / (T.T_D1 - T.T_D0), 0.0, 1.0) * SCHACHT_STUFEN; i = np.floor(f); r = f - i
    z = -SCHACHT_TIEF + SCHACHT_TIEF / SCHACHT_STUFEN * np.minimum(i + 1 + np.clip((r - 0.78) / 0.22, 0, 1) ** 2, SCHACHT_STUFEN)
    return np.where(T.im_schacht(x, y, 0.2), z, 0.0)


def pfad(pts, ds=0.5):
    """Offener Weg durch die Punkte, Ecken weich gerundet (viermal Ecken abschneiden), Punkte im Abstand ds, Enden bleiben."""
    P = np.array(pts, float)
    for _ in range(4): P = np.concatenate([P[:1], np.stack([0.75 * P[:-1] + 0.25 * P[1:], 0.25 * P[:-1] + 0.75 * P[1:]], 1).reshape(-1, 2), P[-1:]])
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1); cs = np.concatenate([[0], np.cumsum(seg)]); n = int(cs[-1] / ds) + 1; s = np.linspace(0, cs[-1], n)
    return np.stack([np.interp(s, cs, P[:, 0]), np.interp(s, cs, P[:, 1])], 1)


def _weich(u): u = np.clip(u, 0.0, 1.0); return u * u * (3 - 2 * u)


def _lichtung(x, y):
    """Grossraeumiges Muster (Wellen von 70-150 m): wo es klein ist, bleibt das Pflaster frei."""
    return np.sin(x * 0.045 + 1.3) * np.sin(y * 0.038 + 0.4) + 0.6 * np.sin((x + y) * 0.027 + 2.0) + 0.5 * np.sin((x - 1.3 * y) * 0.021 + 5.0)


def _platz(ms, mo, S, O, L, kmax):
    """Ist fuer die Gruppe (ms, mo) im Strom Platz? Abstand ABST zu allen andern; in Kurven rueckt die Innenseite zusammen (Faktor 1 - kmax*|o|)."""
    if not len(S): return True
    ds = np.abs((S[None, :] - ms[:, None] + L / 2) % L - L / 2); do = np.abs(O[None, :] - mo[:, None]); fk = np.clip(1.0 - kmax * np.maximum(np.abs(O)[None, :], np.abs(mo)[:, None]), 0.25, 1.0)
    return bool((np.hypot(ds, do) > ABST).all() and (np.hypot(ds * fk, do) > 0.62).all())


class Menge:
    def __init__(self, R, n=11000, seed=11, anteil=0.33, fahrten=(), meiden=(), wege=WEGE, dicht=(), ausweichen=()):
        """fahrten: [(Fahrt, t0, t1)] – Kamerafahrten, deren Bodenspur (Auge unter 4 m) frei bleibt. meiden: [(x, y, radius)].
        dicht: [(x, y, radius, staerke)] – zusaetzliche Trauben Stehender. ausweichen: [(x, y, r_innen, r_aussen)] – die Stroeme teilen sich dort
        (man macht Platz), niemand kommt naeher als r_innen."""
        self.ausweichen = list(ausweichen)
        self.R = R; n = int(os.environ.get("MENGE_N", n)); rng = np.random.default_rng(seed); self.fahrten = list(fahrten)
        # ---- Wege
        self.ringe = []
        for wg in wege:
            P = pfad(wg["p"]); M = len(P); hw = wg["hw"]; L = (M - 1) * float(np.linalg.norm(P[1] - P[0]))
            t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; nrm = np.stack([-t[:, 1], t[:, 0]], 1); sP = np.linspace(0, L, M)
            ein = [26.0 if e == "schacht" else 7.0 for e in wg["enden"]]                                                     # so lang bleibt der Strom am Ende schmal (Schacht, Tor)
            fb = 1.0 + (wg["f"] - 1.0) * _weich((sP - ein[0]) / 22.0) * _weich((L - ein[1] - sP) / 22.0)                    # Verbreiterung im Hof
            hell = 0.05 + 0.95 * _weich((sP - 0.4) / 4.0) * _weich((L - 0.4 - sP) / 4.0)                                     # an den Enden im Dunkeln
            frei_ = np.array([(T.hof_frei(P[:, 0] + nrm[:, 0] * o * fb, P[:, 1] + nrm[:, 1] * o * fb, 0.5) | T.im_schacht(P[:, 0], P[:, 1], 0.5) | (hell < 0.999) | T.in_halle(P[:, 0], P[:, 1])) for o in (-hw, 0.0, hw)]).all(0)
            if not frei_.all(): print("Weg", wg["name"], "nicht frei an", np.round(P[~frei_][::8], 0).tolist()[:6])
            tt = np.roll(t, -8, 0) - np.roll(t, 8, 0); tt[:8] = 0; tt[-8:] = 0; kmax = 1.2 * float((np.linalg.norm(tt, axis=1) / (16 * 0.5)).max())
            self.ringe.append(dict(P=P, t=t, nrm=nrm, L=float(L), hw=hw, dir=1, kmax=kmax, fb=fb, hell=hell, gew=wg["gew"], name=wg["name"]))
        # ---- Gehende: Gruppen (allein, Paare, Familien bis 6) NEBENEINANDER, fleckig ueber die Breite des Stroms verteilt, Raender duenn
        anteil = float(os.environ.get("MENGE_ANTEIL", anteil)); ng = int(n * anteil); gsum = sum(r["L"] * r["hw"] * r["gew"] for r in self.ringe); Wr, Wg, Ws, Wo = [], [], [], []; ngrp = 0
        for ri, rg in enumerate(self.ringe):
            quote = int(round(ng * rg["L"] * rg["hw"] * rg["gew"] / gsum)); L = rg["L"]; hw = rg["hw"]; S_ = np.zeros(0); O_ = np.zeros(0); f_ = rng.uniform(0, 6.28, 4); n1, n2 = max(2, round(L / 110)), max(3, round(L / 37)); vers = 0
            while len(S_) < quote and vers < 400000:
                vers += 1; sc = rng.uniform(0, L); oc = rng.uniform(-hw, hw); a = 2 * math.pi * sc / L
                zug = min(1.0, max(0.0, (0.5 + 0.5 * math.sin(n1 * a + f_[0]) - 0.12) / 0.5)); dichte = zug * (0.62 + 0.38 * math.sin(n2 * a + f_[1] + 2.2 * oc / hw) * math.sin(0.9 * oc + f_[2])) * (1.0 - 0.55 * (oc / hw) ** 2)   # Zuege mit leeren Strecken dazwischen
                if rng.random() > dichte: continue
                g_ = min(int(rng.choice((1, 2, 3, 4, 5, 6), p=(0.20, 0.30, 0.22, 0.14, 0.09, 0.05))), quote - len(S_), 1 + int(2 * hw / 0.8))
                reihen = [g_] if g_ <= 3 else [(g_ + 1) // 2, g_ // 2]; ms, mo = [], []; schr = rng.uniform(-0.7, 0.7)                           # jede Gruppe schraeg und versetzt: keine parallelen Querreihen
                for q_, k_ in enumerate(reihen):
                    ab = rng.uniform(0.62, 0.80); ol = (np.arange(k_) - (k_ - 1) / 2) * ab + rng.uniform(-0.08, 0.08, k_) + q_ * rng.uniform(-0.3, 0.3); ms += list(sc - q_ * rng.uniform(0.95, 1.3) + schr * ol + rng.uniform(-0.32, 0.32, k_)); mo += list(oc + ol)
                ms = np.array(ms); mo = np.array(mo)
                if g_ > 1:                                                                                               # auch in der Gruppe tritt keiner dem andern auf die Fuesse (Kurve eingerechnet)
                    dq = np.hypot((ms[:, None] - ms[None, :]) * np.clip(1.0 - rg["kmax"] * np.abs(mo).max(), 0.25, 1.0), mo[:, None] - mo[None, :]) + np.eye(g_) * 9
                    if dq.min() < 0.58: continue
                ms = ms % L
                if np.abs(mo).max() > hw + 0.25 or not _platz(ms, mo, S_, O_, L, rg["kmax"]): continue
                S_ = np.concatenate([S_, ms]); O_ = np.concatenate([O_, mo]); Wr += [ri] * g_; Wg += [ngrp] * g_; ngrp += 1
            Ws += list(S_); Wo += list(O_)
        self.w_ring = np.array(Wr); self.w_grp = np.array(Wg); self.w_s0 = np.array(Ws); self.w_o = np.array(Wo); ng = len(self.w_s0)
        self.r_v = rng.uniform(0.90, 1.10, len(self.ringe)) * np.array([r['dir'] for r in self.ringe], float)                              # zuegiger Schritt (Rueckmeldung 26), innerer Strom gegenlaeufig
        # ---- Stehende: Familien, Paare, Einzelne, Trauben, Lehrkreise, Sitzende. Dichte waechst zu den Toren und zum Heiligtum, Schattensucher in den Hallen.
        weg = cKDTree(np.concatenate([r["P"] for r in self.ringe])); weg_hw = np.concatenate([r["hw"] * r["fb"] for r in self.ringe]); spur = self._bodenspur(); gasse = cKDTree(spur) if len(spur) else None
        sa, sb, su, sn, sl = T._kante("S"); soll = n - ng; hx, hy, _ = T.rahmen((T.HAUS_W + T.HAUS_O) / 2, 0.0); self.heiligtum = (hx, hy)
        tore = np.array([sa + su * s0 + sn * (T.T_D1 + 5.0) for s0, w in T.TUNNEL])
        durch = np.array(T.schranke()[1])[:, :2]; durch = (durch[0::2] + durch[1::2]) / 2                                # Mitten der 13 Durchlaesse der Schranke
        fr = np.random.default_rng(seed + 77 if isinstance(seed, int) else 77); flecken = [(fr.uniform(-150, 130), fr.uniform(-235, 235), fr.uniform(4.0, 11.0)) for _ in range(90)]
        def dichte(x, y):
            lx, ly = T.lokal(x, y); e = T.SOREG_D; dB = np.hypot(np.maximum(np.maximum(T.AZ_W - e - lx, lx - T.FR_O - e), 0), np.maximum(np.abs(ly) - T.BRA - e, 0))
            dT = np.min([np.hypot(x - p[0], y - p[1]) for p in tore], 0)
            fleck = np.clip(sum(np.exp(-((x - bx) ** 2 + (y - by) ** 2) / (2 * br * br)) for bx, by, br in flecken) * 1.35 - 0.35, 0.0, 1.0)   # unregelmaessige Gruppenflecken, dazwischen freies Pflaster (Rueckmeldung 17 c)
            dD = np.min([np.hypot(x - p[0], y - p[1]) for p in durch], 0)
            treppe = T.im_schacht(x, y, 7.0) & ~T.im_schacht(x, y, 0.6)
            extra = sum(st * np.exp(-((x - bx) ** 2 + (y - by) ** 2) / (2 * br * br)) for bx, by, br, st in dicht) if len(dicht) else 0.0
            # Dichte als Feld (Rueckmeldung 29): Flecken an Quellen und Zielen, dazwischen wenige lockere Gruppen und freies Pflaster
            r = 0.012 + 0.20 * fleck ** 2.0 + extra + 0.55 * np.exp(-dB / 9.0) * np.where(lx > T.FR_O, 1.0, 0.22) + 0.9 * np.exp(-dT / 14.0) + 0.6 * treppe + 1.1 * np.exp(-dD / 5.0)   # dicht nur an Toren, Treppen, Durchlaessen und vor dem Heiligtum   # Trauben an Toren und Durchlaessen
            return np.where(T.in_halle(x, y), np.where((x - sa[0]) * sn[0] + (y - sa[1]) * sn[1] < T.KS[3], 0.32, 0.10 + 0.22 * fleck), r)   # Gedraenge in der Koeniglichen Halle (Staende)                                                    # im Schatten der Hallen steht und sitzt man gern
        MANN, FRAU, KIND, SITZ = (0, 1, 2, 3), (4, 5), 6, 7
        P, grp, typ_s, art, sitzt = [], [], [], [], []; ngr = 0
        def dazu(px, py, ty, a):
            nonlocal ngr
            P.extend(zip(px, py)); typ_s.extend(ty); grp.extend([ngr] * len(px)); art.extend([a] * len(px)); ngr += 1
        while len(P) < soll * 4.5:
            x = rng.uniform(-160, 160, 30000); y = rng.uniform(-250, 250, 30000); ok = rng.random(30000) < dichte(x, y) / 2.05; halle = T.in_halle(x, y)
            for cx, cy, hl in zip(x[ok], y[ok], halle[ok]):
                w = rng.random(); m = lambda k: list(rng.choice(MANN, k, p=(0.36, 0.26, 0.26, 0.12))); f = lambda k: list(rng.choice(FRAU, k))
                if hl and w < 0.16:                                                                                         # Sitzende im Schatten, allein oder zu zweit, dreien
                    k = int(rng.choice((1, 2, 3), p=(0.5, 0.3, 0.2))); aa = rng.uniform(0, 6.28) + np.arange(k) * 6.28 / max(k, 2); rr = 0.0 if k == 1 else 0.55
                    dazu(cx + rr * np.cos(aa), cy + rr * np.sin(aa), [SITZ] * k, "kreis" if k > 1 else "frei")
                elif w < 0.20: dazu([cx], [cy], m(1) if rng.random() < 0.7 else f(1), "frei" if rng.random() < 0.5 else "heiligtum")
                elif w < 0.40:                                                                                              # Paar, einander zugewandt oder nebeneinander
                    aa = rng.uniform(0, 6.28); r = rng.uniform(0.33, 0.45); dazu([cx + r * math.cos(aa), cx - r * math.cos(aa)], [cy + r * math.sin(aa), cy - r * math.sin(aa)], m(1) + (f(1) if rng.random() < 0.5 else m(1)), "kreis" if rng.random() < 0.6 else "gleich")
                elif w < 0.86:                                                                                              # Familie: 3 bis 6, Eltern, Verwandte, Kinder
                    k = int(rng.choice((3, 4, 5, 6), p=(0.30, 0.32, 0.23, 0.15))); nk = int(min(k - 2, rng.choice((0, 1, 2, 3), p=(0.15, 0.40, 0.33, 0.12)))); ne = k - nk; nf = int(np.clip(rng.binomial(ne, 0.45), 1, ne - 1))
                    ty = m(ne - nf) + f(nf) + [KIND] * nk; r = 0.30 + 0.085 * k; aa = rng.uniform(0, 6.28) + (np.arange(k) + rng.uniform(-0.22, 0.22, k)) * 6.28 / k; rr = r * rng.uniform(0.85, 1.12, k); rr[ne:] *= 0.62
                    o = rng.permutation(k); dazu(cx + rr * np.cos(aa), cy + rr * np.sin(aa), [ty[i] for i in o], str(rng.choice(("kreis", "heiligtum", "gleich"), p=(0.55, 0.27, 0.18))))
                elif w < 0.965:                                                                                             # lockere Traube
                    k = int(rng.integers(7, 15)); r = 0.36 * math.sqrt(k) + 0.25; aa = rng.uniform(0, 6.28, k); rr = r * np.sqrt(rng.uniform(0.05, 1.0, k))
                    dazu(cx + rr * np.cos(aa), cy + rr * np.sin(aa), m(k - k // 3) + f(k // 3), str(rng.choice(("heiligtum", "gleich", "kreis"), p=(0.5, 0.2, 0.3))))
                else:                                                                                                       # Lehrkreis: einer steht, die Hoerer im Ring, die vorderen sitzen
                    k = int(rng.integers(9, 18)); r = rng.uniform(1.5, 2.2); aa = rng.uniform(0, 6.28) + np.arange(k) * 6.28 / k * 0.8; hin = rng.random(k) < 0.45
                    dazu(np.concatenate([[cx], cx + np.where(hin, r * 0.72, r) * np.cos(aa)]), np.concatenate([[cy], cy + np.where(hin, r * 0.72, r) * np.sin(aa)]), m(1) + [SITZ if h_ else int(rng.choice(MANN)) for h_ in hin], "lehr")
        P = np.array(P); grp = np.array(grp); typ_s = np.array(typ_s); art = np.array(art); x, y = P[:, 0], P[:, 1]; dS = (x - sa[0]) * sn[0] + (y - sa[1]) * sn[1]
        ok = T.hof_frei(x, y, 0.8) & ~((dS > T.KS[3] + 2.0) & (dS < T.KS[3] + 20.0)) & (lambda dq, iq: dq > weg_hw[iq] + RAND)(*weg.query(P))               # die Wege bleiben als Gassen frei
        if gasse is not None: ok &= gasse.query(P)[0] > GASSE
        import markt
        for mx, my, mr in list(meiden) + markt.halle()[3]: ok &= np.hypot(x - mx, y - my) > mr                           # Staende in der Koeniglichen Halle bleiben frei
        if hasattr(T, "saeulen"):
            sl_ = np.array(T.saeulen())[:, :2]; ok &= cKDTree(sl_).query(P)[0] > 1.05                                    # niemand steht in einer Saeule
        P = P[ok]; grp = grp[ok]; typ_s = typ_s[ok]; art = art[ok]; keep = np.ones(len(P), bool)
        for a_, b_ in cKDTree(P).query_pairs(0.52):
            if keep[a_] and keep[b_]: keep[b_ if grp[a_] != grp[b_] or b_ > a_ else a_] = False
        gz = np.bincount(grp[keep], minlength=grp.max() + 1); ganz = np.cumsum(np.concatenate([[0], gz]))                # nur ganze Gruppen behalten, bis die Zahl erreicht ist
        gmax = int(np.searchsorted(ganz, soll, side="right") - 1); keep &= grp < gmax
        P = P[keep]; grp = grp[keep]; typ_s = typ_s[keep]; art = art[keep]; ns = len(P); self.s_p = P; self.s_grp = grp
        gm = np.zeros((grp.max() + 1, 3)); np.add.at(gm, grp, np.concatenate([P, np.ones((ns, 1))], 1)); gm = gm[:, :2] / np.maximum(gm[:, 2:], 1)
        zum_h = np.arctan2(hy - P[:, 1], hx - P[:, 0]); mitte = np.arctan2(gm[grp, 1] - P[:, 1], gm[grp, 0] - P[:, 0]); grw = rng.uniform(0, 2 * math.pi, grp.max() + 1)[grp]
        allein = np.hypot(gm[grp, 0] - P[:, 0], gm[grp, 1] - P[:, 1]) < 0.12
        rot = np.where(art == "heiligtum", zum_h + rng.normal(0, 0.28, ns), np.where(art == "gleich", grw + rng.normal(0, 0.35, ns), np.where(art == "frei", rng.uniform(0, 2 * math.pi, ns), mitte + rng.normal(0, 0.32, ns))))
        rot = np.where(allein & (art != "heiligtum"), np.where(art == "lehr", grw, rng.uniform(0, 2 * math.pi, ns)), rot)
        ab = rng.random(ns) < 0.14; rot = np.where(ab & (art != "lehr"), rot + rng.normal(0, 1.3, ns), rot); self.s_rot = rot             # einer schaut immer woandershin
        # ---- Gestalt je Mensch (Gehende zuerst, dann Stehende); Kennung = laufende Nummer + 1
        N = ng + ns; self.n, self.ng = N, ng
        typ = np.concatenate([rng.choice(7, ng, p=[0.24, 0.17, 0.15, 0.07, 0.19, 0.10, 0.08]), typ_s]); frau = (typ == 4) | (typ == 5); kind = typ == 6; self.typ = typ
        self.tint = (np.where(frau[:, None], np.array(G.FARBEN + G.NATUR[:2])[rng.integers(len(G.FARBEN) + 2, size=N)], np.array(G.NATUR)[rng.integers(len(G.NATUR), size=N)]) * rng.uniform(0.90, 1.04, (N, 1))).astype(np.float32)
        self.gr = np.where(kind, rng.uniform(0.60, 0.78, N), np.where(frau, rng.uniform(0.97, 1.03, N), rng.uniform(0.95, 1.04, N))); self.kenn = np.arange(1, N + 1, dtype=np.float32)
        self.w_v = self.r_v[self.w_ring]; v = np.abs(self.w_v)
        # Rueckmeldung 31, P5: niemand geht im Gleichschritt - eigene Schrittlaenge je Mensch (+-13 %), und das Tempo schwankt: zwei langsame
        # Wellen laufen den Weg entlang (Stockungen und Luecken wie in einem echten Strom, rund +-0,15 bis 0,25 m/s). Weil die Verschiebung
        # eine glatte Funktion des Platzes im Strom ist (Steigung unter 0,26), ueberholt niemand durch einen anderen hindurch. Der Weg bleibt
        # eine geschlossene Formel der Zeit, die Gangphase folgt dem Weg (kein Rutschen).
        r5 = np.random.default_rng(977)                                                                                  # eigener Zufall: die uebrige Aufstellung bleibt, wie sie war
        self.w_schritt = self.gr[:ng] * (0.55 + 0.75 * np.abs(v)) * r5.uniform(0.87, 1.13, ng)                           # Weg je Doppelschritt
        self.w_tp = r5.uniform(0, 2 * math.pi, (2, len(self.ringe)))[:, self.w_ring]; Lr = np.array([rg["L"] for rg in self.ringe])[self.w_ring]
        self.w_tk = np.stack([2 * math.pi * np.maximum(1, np.round(Lr / 12.0)) / Lr, 2 * math.pi * np.maximum(1, np.round(Lr / 26.0)) / Lr])   # ganze Wellen je Umlauf: keine Naht
        self.w_ph0 = rng.uniform(0, 2 * math.pi, ng); self._raeume()
        self.netze = {}; self._plan = None

    def _naehe(self, idx=None):
        """Kleinster Abstand jedes Gehenden zur Kamera (in Kopfhoehe) ueber alle Fahrten."""
        d = np.full(self.n, 9e9)
        for f, t0, t1 in self.fahrten:
            for t in np.arange(t0, t1 + 0.05, 0.1):
                e = f.auge(t)
                if e[2] < 4.0: x, y, *_ = self.orte(t); d = np.minimum(d, np.hypot(x - e[0], y - e[1]))
        return d[:self.ng]

    def _raeume(self, frei=0.95):
        """Gruppen, die der Kamera naeher als 'frei' kaemen, als Ganzes in ihrem Strom versetzen (in eine Luecke)."""
        if not self.fahrten: return
        for runde in range(40):
            zu = np.where(self._naehe() < frei)[0]
            if not len(zu): break
            for g in np.unique(self.w_grp[zu]):
                mi = np.where(self.w_grp == g)[0]; ri = self.w_ring[mi[0]]; rg = self.ringe[ri]; L = rg["L"]; an = np.where((self.w_ring == ri) & (self.w_grp != g))[0]
                for k in range(1, 600):
                    s = (self.w_s0[mi] + (0.6 * k + 1.5 * runde) * (1 if k % 2 else -1)) % L
                    if _platz(s, self.w_o[mi], self.w_s0[an], self.w_o[an], L, rg["kmax"]): self.w_s0[mi] = s; break
        self.versetzt = int(runde)

    def _bodenspur(self):
        pts = []
        for f, t0, t1 in self.fahrten:
            for t in np.arange(t0, t1 + 0.4, 0.1):
                e = f.auge(t)
                if e[2] < 4.0: pts.append(e[:2])
        return np.array(pts) if pts else np.zeros((0, 2))

    def _lauf(self, t):
        """Laufzeit je Gehendem: t plus Verschiebung im Strom / Tempo (zwei Wellen ueber den Platz s0; das Tempo bleibt immer > 0)."""
        d = 0.35 * np.sin(self.w_tk[0] * self.w_s0 + 0.45 * t + self.w_tp[0]) + 0.30 * np.sin(self.w_tk[1] * self.w_s0 - 0.30 * t + self.w_tp[1])
        return t + d / np.maximum(np.abs(self.w_v), 0.5)

    def orte(self, t, cam=None):
        """-> x, y, Blickwinkel, Gangphase, Schrittweite/4 fuer alle (Gehende zuerst). Reine Funktion von t."""
        ng = self.ng; x = np.empty(self.n); y = np.empty(self.n); rot = np.empty(self.n); ph = np.zeros(self.n); amp = np.zeros(self.n); tl = self._lauf(t)
        hell = np.ones(self.n); seite = [np.ones(self.n) for _ in self.ausweichen]
        for ri, rg in enumerate(self.ringe):
            m = np.where(self.w_ring == ri)[0]; s = (self.w_s0[m] + self.w_v[m] * tl[m]) % rg["L"]; M = len(rg["P"]); f = s / rg["L"] * (M - 1); i0 = np.clip(np.floor(f).astype(int), 0, M - 2); i1 = i0 + 1; u = (f - i0)[:, None]
            p = rg["P"][i0] * (1 - u) + rg["P"][i1] * u; tg = rg["t"][i0] * (1 - u) + rg["t"][i1] * u; nr = rg["nrm"][i0] * (1 - u) + rg["nrm"][i1] * u; o = self.w_o[m][:, None] * (rg["fb"][i0][:, None] * (1 - u) + rg["fb"][i1][:, None] * u)
            x[m] = p[:, 0] + nr[:, 0] * o[:, 0]; y[m] = p[:, 1] + nr[:, 1] * o[:, 0]; sg = np.sign(self.w_v[m]); rot[m] = np.arctan2(tg[:, 1] * sg, tg[:, 0] * sg); hell[m] = rg["hell"][i0] * (1 - u[:, 0]) + rg["hell"][i1] * u[:, 0]
            for ai, (ax, ay, r1, r2) in enumerate(self.ausweichen):                                                      # feste Seite je Mensch (links oder rechts am Stehenden vorbei): kein Seitenwechsel im Gehen
                iK = int(np.argmin(np.hypot(rg["P"][:, 0] - ax, rg["P"][:, 1] - ay))); oK = (ax - rg["P"][iK, 0]) * rg["nrm"][iK, 0] + (ay - rg["P"][iK, 1]) * rg["nrm"][iK, 1]
                seite[ai][m] = np.where(self.w_o[m] * rg["fb"][iK] - oK >= 0, 1.0, -1.0) * sg
        for ai, (ax, ay, r1, r2) in enumerate(self.ausweichen):                                                                           # der Strom teilt sich: alle innerhalb r2 ruecken stetig in den Ring r1..r2
            # seitlich zur eigenen Gehrichtung ausweichen (kein Herumschleudern um den Ring): b' = sqrt(b^2 + r1^2 w(a)), a laengs, b quer
            cx, cy = np.cos(rot[:ng]), np.sin(rot[:ng]); dx, dy = x[:ng] - ax, y[:ng] - ay; a_ = dx * cx + dy * cy; b_ = dy * cx - dx * cy
            w_ = np.clip(1.0 - (a_ / (r2 * 1.2)) ** 2, 0.0, 1.0) ** 2; sd = np.where(np.abs(b_) > 2.5 * r1, np.where(b_ >= 0, 1.0, -1.0), seite[ai][:ng]); falsch = (sd * b_ < 0); bn = sd * (np.sqrt(b_ ** 2 + (r1 * 1.08) ** 2 * w_) - np.abs(b_) + falsch * 2 * np.abs(b_) * np.minimum(1.0, w_ * 4.0))
            x[:ng] += -cy * bn; y[:ng] += cx * bn
        self._hell = hell
        ph[:ng] = self.w_ph0 + 2 * math.pi * np.abs(self.w_v) * tl / self.w_schritt; amp[:ng] = self.w_schritt / 4.0
        x[ng:] = self.s_p[:, 0]; y[ng:] = self.s_p[:, 1]; rot[ng:] = self.s_rot
        return x, y, rot, ph, amp

    def plane(self, fahrt, t0, t1, schritt=0.25):
        """Feinheit je Mensch fuer den Abschnitt [t0, t1] festlegen (kleinster Abstand zur Kamera) und die Netze dafuer anlegen."""
        d = np.full(self.n, 1e9)
        for t in np.arange(t0, t1 + schritt, schritt):
            c = fahrt.cam(min(t, t1)); x, y, *_ = self.orte(min(t, t1), c); e = c.eye; d = np.minimum(d, np.sqrt((x - e[0]) ** 2 + (y - e[1]) ** 2 + (e[2] - 1.0) ** 2) * (c.fov / 38.0))
        fein = np.where(d < NAH, 2, np.where(d < MITTEL, 1, 0)); self._plan = []
        for k, name in enumerate(TYPEN):
            for f in (0, 1, 2):
                idx = np.where((self.typ == k) & (fein == f))[0]
                if not len(idx): continue
                key = (k, f)
                if key not in self.netze or self.R._ib[id(self.netze[key][0])][1] < len(idx): self.netze[key] = self.R.mesh(netz(name, f), platz=len(idx) + 64)
                self._plan.append((key, idx))
        self.fein = fein; return {f: int((fein == f).sum()) for f in (0, 1, 2)}

    def setze(self, t, cam):
        """Exemplare fuer das Bild zur Zeit t schreiben; -> Liste der Netze (fuer Schatten und Zeichnen)."""
        x, y, rot, ph, amp = self.orte(t, cam); z = welt.boden_z(x, y) + welt.SOHLE; z[:self.ng] += schacht_z(x[:self.ng], y[:self.ng])
        I = np.concatenate([np.stack([x, y, z, self.gr], 1), self.tint * self._hell[:, None], np.stack([rot, ph % (2 * math.pi), amp, self.kenn], 1)], 1).astype(np.float32); out = []
        for key, idx in self._plan: out.append(self.R.instances(self.netze[key], I[idx]))
        self._inst = I; return out


class Torwege:
    """Pilger vor der Suedmauer (Rueckmeldung 29, M4): sie kommen aus den Bauten auf dem Vorplatz (Tauchbaeder, ANNAHME), steigen die Stufen
    hinauf und verschwinden im Dunkel der Hulda-Tore; andere kommen heraus und gehen hinab. Wege in Kantenkoordinaten (s entlang der Suedmauer ab
    der SW-Ecke, d nach innen; aussen ist d negativ). Dazu Stehende und Sitzende auf den Stufen. Reine Funktion von t. Aufteilung der Tore ERSCHLOSSEN."""
    def __init__(self, R, n=520, seed=5):
        import berg as B
        rng = np.random.default_rng(seed); self.R = R; self.a, _, self.u, self.nr, _ = T._kante("S"); H = B.HULDA; zs = B.HULDA_Z; self.zs = zs
        s0w, s0o = T.TUNNEL[0][0], T.TUNNEL[1][0]; fuss = -30 * 0.62; b1 = (s0w + 40.0, s0w + 62.0); b2 = (s0w + 70.0, s0w + 88.0); dm = fuss - 9.5; ds = fuss - 16.0
        W = [  # (Punkte (s, d), halbe Breite, Anteil)
            ([((b1[0] + b1[1]) / 2, ds - 0.3), ((b1[0] + b1[1]) / 2, ds - 5.0), (b1[0] - 8, ds - 5.0), (H[1][0] + 6, fuss - 3.0), (H[1][0] + 1.0, fuss + 4.0), (H[1][0], -2.5), (H[1][0], 3.6)], 1.6, 0.30),   # hinauf ins Doppeltor (oestliche Oeffnung)
            ([(H[0][0], 3.6), (H[0][0], -2.5), (H[0][0] - 2.0, fuss + 4.0), (H[0][0] - 9, fuss - 4.0), (b1[0] - 26, dm + 2.0), (b1[0] - 6, dm), (b1[0] - 0.2, dm)][::1], 1.6, 0.32),                          # heraus aus dem Doppeltor (westliche Oeffnung), hinab
            ([((b2[0] + b2[1]) / 2, ds - 0.3), ((b2[0] + b2[1]) / 2, ds - 5.0), (b2[1] + 6, ds - 4.0), (H[3][0] + 2.8, fuss - 3.0), (H[3][0] + 2.8, fuss + 4.0), (H[3][0] + 2.8, -2.5), (H[3][0] + 2.8, 3.6)], 2.6, 0.28),   # hinauf ins Dreifachtor (Mitte und Osten)
            ([(H[2][0], 3.6), (H[2][0], -2.5), (H[2][0] - 1.0, fuss + 2.0), (H[2][0] - 5.0, fuss - 3.0), (b2[1] + 5.0, dm + 1.0), (b2[1] + 0.2, dm)], 1.3, 0.10)]                                              # heraus aus dem Dreifachtor (westliche Oeffnung)
        ng = int(n * 0.72); self.wege = []; ws, wo, wi = [], [], []
        for k, (pts, hw, ant) in enumerate(W):
            P = pfad(pts); M = len(P); L = (M - 1) * float(np.linalg.norm(P[1] - P[0])); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]
            sP = np.linspace(0, L, M); hell = 0.04 + 0.96 * _weich((sP - 0.3) / 3.0) * _weich((L - 0.3 - sP) / 3.0); self.wege.append(dict(P=P, t=t, n=np.stack([-t[:, 1], t[:, 0]], 1), L=L, hell=hell))
            q = int(ng * ant); S_ = np.zeros(0); O_ = np.zeros(0); v = 0
            while len(S_) < q and v < 60000:
                v += 1; g = min(int(rng.choice((1, 2, 3, 4), p=(0.35, 0.35, 0.2, 0.1))), q - len(S_)); sc = rng.uniform(0, L); oc = rng.uniform(-hw, hw) * 0.8
                ms = (sc + rng.uniform(-0.3, 0.3, g) + 0.5 * np.arange(g) % 2) % L; mo = oc + (np.arange(g) - (g - 1) / 2) * rng.uniform(0.62, 0.8)
                if np.abs(mo).max() > hw or (len(S_) and (np.hypot(np.abs((S_[None] - ms[:, None] + L / 2) % L - L / 2), O_[None] - mo[:, None]) < 0.9).any()): continue
                S_ = np.concatenate([S_, ms]); O_ = np.concatenate([O_, mo])
            ws += list(S_); wo += list(O_); wi += [k] * len(S_)
        self.w_s = np.array(ws); self.w_o = np.array(wo); self.w_i = np.array(wi); ng = len(ws); self.ng = ng; self.w_v = rng.uniform(0.75, 0.95, len(W))[self.w_i]   # auf Stufen langsamer
        # Stehende und Sitzende auf den breiten Stufen des Doppeltors und auf dem Vorplatz, ausserhalb der Wege
        ns = n - ng; ps, pd, pr, sitz = [], [], [], []
        wp = np.concatenate([w["P"] for w in self.wege])
        while len(ps) < ns:
            k = int(rng.integers(1, 6)); cs = rng.uniform(s0w - 30, s0w + 30); cd = rng.uniform(fuss - 12.0, -3.0)
            if np.hypot(wp[:, 0] - cs, wp[:, 1] - cd).min() < 3.4: continue
            w = rng.uniform(0, 6.28) + np.arange(k) * 6.28 / k; r = 0.5 + 0.1 * k; si = cd > fuss and rng.random() < 0.45
            ps += list(cs + r * np.cos(w)); pd += list((cd + r * 0.5 * np.sin(w)) if not si else np.full(k, cd)); pr += list((w + math.pi) if not si else np.full(k, -math.pi / 2) + rng.normal(0, 0.3, k)); sitz += [si] * k
            if si: ps[-k:] = list(cs + (np.arange(k) - (k - 1) / 2) * 0.7)
        self.s_s = np.array(ps[:ns]); self.s_d = np.array(pd[:ns]); self.s_r = np.array(pr[:ns]); sitz = np.array(sitz[:ns]); N = ng + ns
        self.typ = np.concatenate([rng.choice(7, ng, p=[0.24, 0.17, 0.15, 0.07, 0.19, 0.10, 0.08]), np.where(sitz, 7, rng.choice(7, ns, p=[0.24, 0.17, 0.15, 0.07, 0.19, 0.10, 0.08]))]); frau = (self.typ == 4) | (self.typ == 5); kind = self.typ == 6
        self.tint = (np.where(frau[:, None], np.array(G.FARBEN + G.NATUR[:2])[rng.integers(len(G.FARBEN) + 2, size=N)], np.array(G.NATUR)[rng.integers(len(G.NATUR), size=N)]) * rng.uniform(0.90, 1.04, (N, 1))).astype(np.float32)
        self.gr = np.where(kind, rng.uniform(0.60, 0.78, N), np.where(frau, rng.uniform(0.97, 1.03, N), rng.uniform(0.95, 1.04, N))); self.kenn = np.arange(60001, 60001 + N, dtype=np.float32)
        self.schritt = self.gr[:ng] * (0.55 + 0.75 * self.w_v); self.ph0 = rng.uniform(0, 2 * math.pi, ng)
        self.netze = [R.mesh(netz(TYPEN[k], 1), platz=int((self.typ == k).sum()) + 8) for k in range(8)]

    def _z(self, d):
        """Trittflaeche: Vorplatz, 30 Stufen (0,62 m tief, 0,21 m hoch), Schwelle; kurz vor jeder Stufe hebt sich der Fuss."""
        x = -np.asarray(d, float); f = np.clip((x - 0.25) / 0.62, 0.0, 30.0); i = np.floor(f); r = f - i                    # 0,25 m Vorhalt: kein Fuss sinkt in die hoehere Stufe
        return np.where(x >= 30 * 0.62 + 0.25, self.zs - 30 * 0.21 + 0.02, self.zs - 0.21 * np.minimum(i + np.clip((r - 0.6) / 0.4, 0, 1), 29.0))

    def setze(self, t):
        ng = self.ng; s = np.empty(ng); d = np.empty(ng); rot = np.empty(ng); hell = np.empty(ng)
        for k, w in enumerate(self.wege):
            m = self.w_i == k; q = (self.w_s[m] + self.w_v[m] * t) % w["L"]; M = len(w["P"]); f = q / w["L"] * (M - 1); i0 = np.clip(np.floor(f).astype(int), 0, M - 2); u = (f - i0)[:, None]
            p = w["P"][i0] * (1 - u) + w["P"][i0 + 1] * u; tg = w["t"][i0] * (1 - u) + w["t"][i0 + 1] * u; nr = w["n"][i0] * (1 - u) + w["n"][i0 + 1] * u; p = p + nr * self.w_o[m][:, None]
            s[m] = p[:, 0]; d[m] = p[:, 1]; hell[m] = w["hell"][i0] * (1 - u[:, 0]) + w["hell"][i0 + 1] * u[:, 0]
            rot[m] = np.arctan2(self.u[1] * tg[:, 0] + self.nr[1] * tg[:, 1], self.u[0] * tg[:, 0] + self.nr[0] * tg[:, 1])
        S_ = np.concatenate([s, self.s_s]); D_ = np.concatenate([d, self.s_d]); xy = self.a[None] + self.u[None] * S_[:, None] + self.nr[None] * D_[:, None]; z = self._z(D_) + welt.SOHLE
        ns = len(self.s_s); a0 = math.atan2(self.u[1], self.u[0]); rot = np.concatenate([rot, self.s_r + a0]); hl = np.concatenate([hell, np.ones(ns)])
        I = np.concatenate([np.stack([xy[:, 0], xy[:, 1], z, self.gr], 1), self.tint * hl[:, None],
                            np.stack([rot, np.concatenate([(self.ph0 + 2 * math.pi * self.w_v * t / self.schritt) % (2 * math.pi), np.zeros(ns)]), np.concatenate([self.schritt / 4.0, np.zeros(ns)]), self.kenn], 1)], 1).astype(np.float32)
        return [self.R.instances(m, I[self.typ == k]) for k, m in enumerate(self.netze)]
