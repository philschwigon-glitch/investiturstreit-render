"""Auf welcher Seite? (23:57-26:09 der Aufnahme), Fassung 3 (Rueckmeldung 5): die acht auf der Lichtung am Landeplatz, die Maenner
gehen los (Gehzyklus); was auf dem Spiel steht (Grenze mit Suchscheinwerfern UND Suchtrupps zu Fuss, die Huelle in den Baeumen,
die Muetter mit den Kindern; Karte beider Staaten ohne Lichter); Hinweise als Nahszenen (kleine Felder, Typenschild,
Polizeiwagen – die Strassenszene 1517,5-1538,8 ist unveraendert); die Karte zieht zurueck (18 km, 28 Minuten, klare Rangfolge);
die acht liegen sich in den Armen.
Kein Flimmern mehr: gleitender Ursprung (f_gemein.begin), Gehzyklen statt vier Haltungen, Lichtung statt schrumpfender Baeume.
Texte: nur Benennungen. Uebergaenge: Ueberblendungen (f_gemein.blende). Wald, Felder, Hof, Strasse, Wagen und Figuren sind
allgemeine Modelle (keine Portraets, kein bestimmtes Fabrikat) und im Bild so gekennzeichnet.
Rueckmeldung 6: Pause "ankunft" (die beiden Maenner fallen sich in die Arme und sinken auf die Knie, erst dann die Karte), Felder als
Vergleich nebeneinander im selben Massstab, Blaulicht-Streulicht ab C_RUN, Anfang blendet aus dem letzten Bild von c17 ueber."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I
import zeit as Z
import f_gemein as F
import schnitt as SN
from f_gemein import AM, RD, NAILA, LOB

A0, A1 = 1437.5, 1569.0
C_HIDE, C_EAST, C_BACK, C_KIDS, C_WEST, C_FIELD, C_SMALL, C_BIG, C_GOOD = 1445.5, 1449.6, 1459.8, 1466.4, 1473.8, 1490.0, 1493.2, 1496.0, 1500.6
T_LINE = 1485.8                                                         # "everything depends on which side of a line this field is on" (1485,87-1489,93): die Karte bleibt stehen, die EINE Grenzlinie tritt hervor;
                                                                        # "and they can't see the line" (1490,0): erst dann das dunkle Feld (C_FIELD), ohne jede Linie; "the fields here are small" (ab 1493,3): Aufsicht (C_SMALL)
C_FARM, C_ROAD, C_RUN, C_MAP, C_JOY = 1503.3, 1517.5, 1538.8, 1550.45, 1565.4
CUTS = (C_HIDE, (C_EAST, 0.35), (C_BACK, 0.35), C_KIDS, (C_WEST, 0.4), (C_FIELD, 0.4), C_SMALL, (C_FARM, 0.35), (C_ROAD, 0.35), (C_JOY, 0.4))   # Ueberblendungen (C_RUN bleibt ein harter Schnitt wie bisher; zur Karte wird nicht mehr geschnitten: die Kamera steigt aus der Strassenszene auf, T_LC)
T_GO, T_IN, T_HUG = 1447.4, 1567.0, 1568.0                              # die Maenner gehen los; sie sind zurueck; Umarmung
BLUE = (150, 195, 255)
# ---- Schnittplan (Rueckmeldung 6, Punkt 6): Pause "ankunft" nach "of course, where else?" – die beiden Maenner sinken auf die Knie
# und umarmen sich, erst danach die Karte. tc = durchlaufende Zeit (A0 + Szenenzeit), X(ta) rechnet Aufnahmezeit in tc um.
P_ANK, D_ANK = SN.pause("ankunft")
X = lambda ta: A0 + SN.szenenzeit(A0, ta)
CUTS_C = tuple((X(c[0]), c[1]) if isinstance(c, tuple) else X(c) for c in CUTS)
XF = 0.7                                                                # Ueberblendung aus dem letzten Bild von c17 (kein harter Schnitt)
# ---- Aufstieg aus der Strassenszene in die Karte (Rueckmeldung 7, Block 5: "now the map can finally pull back" 1550,23-1553,03 -> kein Schnitt
# mehr, die Kamera steigt ueber den beiden Maennern auf). Dafuer liegt die Strassenbuehne jetzt AUCH in der Welt (Klasse Ort): 1,15 km
# oestlich des Landeplatzes Richtung Naila – der wahre Ort der Begegnung ist im Projekt nicht belegt (angenommen), die Strasse ist ein
# allgemeines Modell. T_LC (durchlaufende Zeit): Beginn des Abhebens, noch in der Stille der Pause (die Maenner knien seit 2,9 s);
# T_UP: Dauer bis zum alten Kartenbild (17 km, Blick 40 Grad, Norden oben); XL0, XL: Beginn und Dauer der weichen Uebergabe Buehne -> Welt (gleiche
# Kamera, deckungsgleich) – erst wenn der Blick so weit gekippt ist, dass der Horizont aus dem Bild ist (dort unterscheiden sich ebene Buehne und Gelaende).
T_LC, T_UP, XL0, XL = P_ANK + 2.9, 8.8, 1.7, 0.6
TH_G = 26.0; TH = math.radians(TH_G)                                    # Drehung der Buehne in der Welt: die Kamera der Strassenszene (Azimut 26) blickt dann genau nach Norden -> Aufstieg ohne Drehung
ORT_UV = (1150.0, 100.0)                                                # Buehnen-Ursprung, Meter oestlich/noerdlich des Landeplatzes (angenommen)
P0 = (13.0, -1.0)                                                       # Buehnenpunkt bei Wagen und Maennern: im Umkreis von 40 m ist das Gelaende eben
_sm = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(v, float) - a) / (b - a), 0.0, 1.0))

def ort_matrix(w, Z):
    """Buehne -> Welt (ohne Biegung): Ursprung ORT_UV vom Landeplatz Z, um TH gedreht, auf der Gelaendehoehe bei P0."""
    c, s = math.cos(TH), math.sin(TH); S = (Z[0] + ORT_UV[0], Z[1] + ORT_UV[1])
    return I.tr(S[0], S[1], float(w.height(S[0] + c * P0[0] - s * P0[1], S[1] + s * P0[0] + c * P0[1])[0])) @ I.rz(TH)

class Ort:
    """Die Strassenbuehne in der Welt: dieselbe Strasse, dieselben Baeume, Buesche und Pfosten wie auf der ebenen Buehne, aber auf das
    echte Gelaende gelegt (bei Wagen und Maennern eingeebnet), dazu Wald und Gelaende bis in den Dunst (Wald schematisch wie am Landeplatz:
    f_gemein.Ziel.wald, also derselbe Wald mit Lichtung und Leitungsschneise um den Landeplatz). Buehnenkoordinaten (x, y) -> Welt:
    weit draussen biegt die Strasse sanft ab (bieg), damit sie von oben nicht als 5 km langer Strich im Gelaende liegt.
    Ort der Strasse, Verlauf und Wald sind angenommen (allgemeines Modell)."""
    def __init__(s, R, w, co, zl, r_inst, flach, dinge, seed=17):
        s.R, s.w, s.co, s.zl = R, w, co, zl; s.c, s.s = math.cos(TH), math.sin(TH); s.S = np.array([zl.Z[0] + ORT_UV[0], zl.Z[1] + ORT_UV[1]])
        s.M = ort_matrix(w, zl.Z); s.sh = float(s.M[2, 3]); rng = np.random.default_rng(seed)
        s.near = R.mesh(s._gel(-700, 700, 7.0)); s.near_h = R.mesh(s._gel(-700, 700, 7.0, dunkel=False)); s.mid = R.mesh(s._gel(-3500, 3500, 20.0, 700.0, dunkel=False)); s.fill = R.mesh(s._gel(-3500, 3500, 70.0, wald=False))
        s.far = R.mesh(w.terrain(-36000, 36000, -34000, 30000, 150.0, hole=(s.S[0] - 3400, s.S[0] + 3400, s.S[1] - 3400, s.S[1] + 3400), forest=False))
        # Baeume: die der Buehne (gleiche Exemplare, auf das Gelaende gesetzt) + Wald drumherum (erst abseits der Stelle, die die Strassenszene zeigt)
        A = np.asarray(r_inst, np.float32).copy(); X, Y = s.zu_welt(A[:, 0], A[:, 1]); A[:, 0], A[:, 1], A[:, 2] = X, Y, s.h(X, Y)
        n = 172000; x = rng.uniform(-2200, 2500, n); y = rng.uniform(-2200, 2200, n); X, Y = s.zu_welt(x, y); Fl, Fn = s._wald(X, Y, True)
        dd = np.maximum(-y - 9.5, 1.0); rs = np.where((x > -700) & (x < 1200) & (y < -9.5) & (y > -410), 4200 / 1900.0 / 1.6 / 400.0 * (dd / 400.0) ** -0.375, 0.0)
        dd = np.maximum(y - 8.0, 1.0); rs = rs + np.where((x > 140) & (x < 1200) & (y > 8) & (y < 308), 1500 / 1060.0 / 1.5 / 300.0 * (dd / 300.0) ** (-1 / 3.0), 0.0)
        rt = n / (4700.0 * 4400.0); p = np.maximum(Fl * np.clip(1 - rs / rt, 0, 1), Fn) * (np.hypot(x - P0[0], y - P0[1]) > 60.0)
        m = rng.uniform(0, 1, n) < p; k = int(m.sum()); tn = rng.uniform(0.75, 1.2, (k, 1)) * np.stack([rng.uniform(0.9, 1.1, k), np.ones(k), rng.uniform(0.9, 1.15, k)], 1)
        B = np.concatenate([X[m][:, None], Y[m][:, None], s.h(X[m], Y[m])[:, None], rng.uniform(13, 20, k)[:, None], tn], 1).astype(np.float32)
        s.trees = R.mesh(F.tree_geo(), np.concatenate([A, B], 0)); print("Ort: %d Baeume der Buehne + %d Wald" % (len(A), k), flush=True)
        s.flach = R.mesh(s.legen(flach)); s.dinge = R.mesh(s.legen(dinge))

    def bieg(s, x):
        a = np.clip(np.abs(x) - 260.0, 0.0, None); return -np.sign(x) * 1.2e-4 * a * a

    def zu_welt(s, x, y):
        x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float)); y = y + s.bieg(x)
        return s.S[0] + s.c * x - s.s * y, s.S[1] + s.s * x + s.c * y

    def von_welt(s, X, Y):
        dx, dy = np.asarray(X, float) - s.S[0], np.asarray(Y, float) - s.S[1]; x = s.c * dx + s.s * dy
        return x, -s.s * dx + s.c * dy - s.bieg(x)

    def eben(s, x, y):
        return 1.0 - _sm(np.hypot(x - P0[0], y - P0[1]), 40.0, 140.0)

    def h(s, X, Y):
        k = s.eben(*s.von_welt(X, Y)); return s.w.height(X, Y) * (1 - k) + s.sh * k

    def _wald(s, X, Y, teile=False):
        """Wald 0..1: der Wald der Buehne (suedlich der Strasse, nordoestlich ab x = 140 – weich berandet, kein Viereck) und, ausserhalb des
        Stuecks, das die Strassenszene offen zeigt, der schematische Wald des Landeplatzes (f_gemein.Ziel.wald)."""
        x, y = s.von_welt(X, Y); zl = s.zl; D = 420 + 70 * np.sin(x / 260 + 1) + 35 * np.sin(x / 97); xa = -760 + 60 * np.sin(y / 80); xb = 1300 + 50 * np.sin(y / 70)
        Ls = _sm(-y, 9.5, 15) * (1 - _sm(-y, D - 40, D)) * _sm(x, xa - 60, xa) * (1 - _sm(x, xb, xb + 60)); Dn = 330 + 50 * np.sin(x / 200)
        xw = 140 - _sm(y, 110, 300) * (150 + 0.35 * (y - 110)) - 22 * np.sin(y / 33.0) * _sm(y, 110, 160)                     # Westrand des Nordwalds: an der Strasse wie auf der Buehne (x = 140), weiter noerdlich wellig nach Westen
        Ln = _sm(y, 8, 14) * (1 - _sm(y, Dn - 40, Dn)) * _sm(x, xw - 6, xw) * (1 - _sm(x, xb, xb + 60)); Fl = np.maximum(Ls, Ln)
        q = np.hypot((x + 200) / 520, (y - 150) / 330) + 0.08 * np.sin(4 * np.arctan2(y - 150, x + 200) + 1)
        u, v = np.asarray(X, float) - zl.Z[0], np.asarray(Y, float) - zl.Z[1]; r = np.hypot(u, v); k = _sm(r, 150, 500)   # Waldraender unregelmaessig (abseits des Landeplatzes): von oben sonst runde Kleckse
        u2, v2 = u + k * (70 * np.sin(v / 95 + 0.6) + 28 * np.sin(v / 37 + 2.1)), v + k * (60 * np.sin(u / 83 + 1.9) + 30 * np.sin(u / 31 + 0.4))
        f = 0.5 * np.sin(u2 / 210 + 0.7) * np.cos(v2 / 170 - 0.4) + 0.35 * np.sin((u2 - v2) / 120 + 2.0) + 1.3 * np.exp(-(r / 330) ** 2) - 0.22       # wie Ziel.wald (ohne Leitungsschneise und Sichtschneisen)
        cu, cv, ra, rb = F.LICHTUNG; f = np.clip(f / 0.3 + 0.5, 0, 1) * np.clip((np.hypot((u - cu) / ra, (v - cv) / rb) - 1.0) / 0.12, 0, 1)
        Fn = f * _sm(q, 0.85, 1.1) * _sm(np.abs(y), 8, 13)
        aus = 1 - _sm(np.hypot(x, y), 1500, 2100)
        return (Fl * aus, Fn * aus) if teile else np.maximum(Fl, Fn) * aus

    def _gel(s, a, b, step, hole=None, wald=True, dunkel=True):
        """Gelaende um die Strasse (wie Ziel._gel): 5 cm unter der Strasse; nahe der Strasse die dunkle Bodenfarbe der Buehne."""
        from scipy.ndimage import gaussian_filter
        xs = np.arange(a, b + step * 0.5, step); U, V = np.meshgrid(xs, xs); X, Y = U + s.S[0], V + s.S[1]; Z = s.h(X, Y).reshape(U.shape) - (0.05 if dunkel else 0.03 if wald else 0.0)
        rng = np.random.default_rng(3); nz = gaussian_filter(rng.normal(0, 1, U.shape), 1.2); field = np.array([0.24, 0.33, 0.30]); wood = np.array([0.045, 0.10, 0.09])
        Fw = s._wald(X, Y).reshape(U.shape) if wald else np.zeros(U.shape)
        C = (field[None, None] * (1 - Fw[..., None]) + wood[None, None] * Fw[..., None]) * (1 + 0.10 * nz[..., None]) * (0.86 + 0.28 * np.clip((Z[..., None] - 350) / 450, 0, 1))
        if wald and dunkel:
            x, y = s.von_welt(X, Y); g = (1 - _sm(np.hypot(x - P0[0], y - P0[1]), 120.0, 700.0))[..., None]; C = C * (1 - g) + np.array([0.10, 0.135, 0.125])[None, None] * g
        P = np.stack([X, Y, Z], -1); gy, gx = np.gradient(Z, step); N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
        q = lambda A_: np.stack([A_[:-1, :-1], A_[:-1, 1:], A_[1:, 1:], A_[1:, :-1]], 2).reshape(-1, 4, A_.shape[-1])
        QP, QN, QC = q(P), q(N), q(C)
        if hole:
            c = QP.mean(1) - np.array([s.S[0], s.S[1], 0]); keep = ~((np.abs(c[:, 0]) < hole) & (np.abs(c[:, 1]) < hole)); QP, QN, QC = QP[keep], QN[keep], QC[keep]
        T = lambda A_: np.concatenate([A_[:, [0, 1, 2]], A_[:, [0, 2, 3]]], 0)
        return Geo().tris(T(QP), T(QC), 0.0, T(QN))

    def legen(s, geo):
        """Netz in Buehnenkoordinaten auf das Gelaende legen (Hoehe je Ecke, weit draussen die Biegung); gezeichnet wird es mit s.M."""
        d = geo.data().copy(); X, Y = s.zu_welt(d[:, 0], d[:, 1]); d[:, 1] += s.bieg(d[:, 0]); d[:, 2] += s.h(X, Y) - s.sh; return d

    def punkt(s, x, y, z=0.0):
        return tuple((s.M @ np.array([x, y, z, 1.0]))[:3])

    def ground(s, d, hell=1.0):
        """Gelaende; Wald und Feinheiten blenden in der Fernsicht weich in das schlichte Gelaende ueber (kein Wald-Fleck auf der Karte).
        hell = 0: der Boden an der Strasse hat die dunkle Farbe der Buehne (Uebergabe); 1: mondhelles Gelaende wie ueberall (blendet beim Steigen ein)."""
        R = s.R; fa = ramp(d, 4000.0, 11000.0); R.draw(s.co.t_wide); R.draw(s.far)
        if fa > 0: M = np.eye(4); M[2, 3] = -4.0; R.draw(s.fill, M)
        if fa < 1:
            R.draw(s.mid, alpha=1 - fa)
            if hell < 0.999: R.draw(s.near)
            if hell > 0.001: R.draw(s.near_h, alpha=min(hell, 1.0) * (1 - fa))

def vorbild(modul, klasse):
    """Letztes Bild der vorigen Szene (eigener Prozess: GL vertraegt nur eine Welt je Prozess) als RGB-Feld."""
    import subprocess, tempfile, importlib
    from PIL import Image
    m = importlib.import_module(modul); f = os.path.join(tempfile.mkdtemp(), modul + "-ende.png")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), modul + ".py"), "still", f, "%.4f" % (getattr(m, klasse).DUR - 1 / 30.0)], check=True, stdout=subprocess.DEVNULL)
    return np.asarray(Image.open(f).convert("RGB"), np.float32)

def _lerp(A, B, u):
    """Zwei Figuren gleicher Bauart (gleiche Eckenzahl) Ecke fuer Ecke ineinander ueberfuehren (kurze Uebergaenge zwischen Haltungen)."""
    a, b = A.data(), B.data()
    if a.shape != b.shape: return B if u > 0.5 else A
    d = a.copy(); d[:, :6] = a[:, :6] * (1 - u) + b[:, :6] * u; n = d[:, 3:6]; d[:, 3:6] = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    g = Geo(); I.add(g, d); return g

M_ORT = {"peter": np.array([11.6, -1.2]), "guenter": np.array([12.5, -2.5])}       # wo die beiden vor dem Polizisten stehen

def umarmung(ps):
    """Die beiden Maenner nach "of course, where else?" (ps = Sekunden seit Beginn der Pause): die hochgerissenen Arme sinken, sie
    drehen sich zueinander, fallen sich in die Arme und sinken gemeinsam auf die Knie. Haltung angenommen (allgemeine Figuren).
    Rueckgabe: {Name: Geo in Weltkoordinaten}, [Schattenorte]."""
    dv = M_ORT["guenter"] - M_ORT["peter"]; dv = dv / np.hypot(*dv); mid = (M_ORT["peter"] + M_ORT["guenter"]) / 2; nr = np.array([-dv[1], dv[0]]); out = {}; sch = []
    ang = {"peter": math.atan2(dv[1], dv[0]), "guenter": math.atan2(-dv[1], -dv[0])}
    ort = lambda k, sep: mid + (-0.5 if k == "peter" else 0.5) * sep * dv
    def arm(k, sep, kneel, lean, nod, hz):                                           # Umarmung: beide Haende auf dem Ruecken des anderen
        o_ = "guenter" if k == "peter" else "peter"; p, q = ort(k, sep), ort(o_, sep); a = ang[k]; r = q + (q - p) / np.hypot(*(q - p)) * 0.11
        f = I.cast(k, kneel=kneel, reach=(I.lokal((*(r + nr * 0.10), hz + 0.12), p[0], p[1], 0, a), I.lokal((*(r - nr * 0.12), hz - 0.12), p[0], p[1], 0, a)), lean=lean, nod=nod, turn=0.5)
        g = Geo(); I.put(g, f, p[0], p[1], 0, a); return g
    def offen(k, u):                                                                 # Arme sinken, drehen, einen Schritt aufeinander zu
        e = ease(ramp(u, 0.15, 1.0)); w = ease(ramp(u, 0.0, 0.65)); da = (ang[k] - 0.25 + math.pi) % (2 * math.pi) - math.pi; p = M_ORT[k] * (1 - e) + ort(k, 0.46) * e
        f = I.cast(k, arms=((mix(2.8, 1.25, w), mix(0.2, 0.35, w)), (mix(2.8, 1.25, w), mix(0.2, 0.35, w))), spread=mix(0.5, 0.45, w), nod=mix(-0.15, 0.0, w), step=mix(0.2, 0.0, e) + 0.45 * math.sin(math.pi * e))
        g = Geo(); I.put(g, f, p[0], p[1], 0, 0.25 + da * e); return g
    for k in ("peter", "guenter"):
        if ps < 1.0: g = offen(k, ps / 1.0); sep = mix(1.58, 0.46, ease(ramp(ps, 0.15, 1.0)))
        elif ps < 1.9: g = _lerp(offen(k, 1.0), arm(k, 0.46, False, 0.10, 0.25, 1.28), ease(ramp(ps, 1.0, 1.5))); sep = 0.46
        elif ps < 2.9: u = ease(ramp(ps, 1.9, 2.9)); g = _lerp(arm(k, 0.46, False, 0.10, 0.25, 1.28), arm(k, 0.72, True, 0.34, 0.42, 0.88), u); sep = mix(0.46, 0.72, u)
        else: b_ = math.sin((ps - 2.9) * 2.0 + (0.0 if k == "peter" else 1.1)); g = arm(k, 0.72, True, 0.34 + 0.02 * b_, 0.42 + 0.06 * b_, 0.88); sep = 0.72
        out[k] = g; sch.append(tuple(M_ORT[k]) if ps < 0.15 else tuple(ort(k, sep)))
    return out, sch

class Seite:
    name, out, DUR = "c18-seite", "probe-seite.mp4", SN.dauer(A0, A1)

    def __init__(self):
        self.co, self.um = co, um = F.welt(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(91)
        self.zl = zl = F.Ziel(R, w, co); self.Z = zl.Z; self.zh = zl.zh; self.L = float(np.hypot(*self.Z)); self.dirv = self.Z / self.L
        s = np.linspace(0, self.L, 200); xs, ys = self.dirv[0] * s, self.dirv[1] * s; self.L_track = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.nh = float(w.height(NAILA[0], NAILA[1])[0]); self.lobh = float(w.height(LOB[0], LOB[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((24, 7), np.float32))
        B = w.border(); i0 = int(np.argmin(np.hypot(B[:, 0] - self.dirv[0] * 8900, B[:, 1] - self.dirv[1] * 8900))); self.bx = B[i0]
        self.lamps = [B[i0 + k * 30 + 11] for k in range(-9, 10) if 0 <= i0 + k * 30 + 11 < len(B)]; self.cone = [R.mesh(g) for g in F.kegel()]
        self.trupps = F.Trupps(R, np.asarray(B, float), i0); self.gn = F.Grenznah(R, um, self.bx)
        GP = np.concatenate([np.asarray(L_, float)[:, :2] for L_ in um.grenze_pts]); self.b_tag = (*GP[int(np.argmin(np.hypot(GP[:, 0] + 100000, GP[:, 1] - 150000)))], 0.0)   # Punkt der Grenze fuer das Namensschild auf der Deutschlandkarte
        # ---- Landeplatz: Frauen und Kinder kauern bei den Bueschen, die beiden Maenner; lokale Koordinaten um den Landeplatz
        g = Geo(); k = Geo()
        I.put(g, I.cast("petra", kneel=True, reach=((0.30, 0.14, 0.70), (0.30, -0.10, 0.58)), lean=0.25, nod=0.4), 6.6, -2.2, 0, -1.0); I.put(k, I.cast("baby", sit=True, seat=0.0, legs_fwd=0.28, reach=((0.16, 0.10, 0.46), (0.16, -0.10, 0.46)), nod=0.2), 6.90, -2.50, 0.40, 2.14)
        I.put(g, I.cast("doris", kneel=True, reach=((0.36, 0.32, 0.72), (0.30, -0.10, 0.60)), lean=0.3, nod=0.2, turn=-0.6), 7.5, -3.3, 0, -1.4); I.put(k, I.cast("sohn", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.4, nod=0.5), 7.05, -2.95, 0, -0.9)
        I.put(k, I.cast("frank", kneel=True, arms=((0.5, 0.6), (1.2, 0.5)), lean=0.2, turn=0.7), 5.6, -3.6, 0, -0.5); I.put(k, I.cast("andreas", sit=True, seat=0.0, reach=((0.36, 0.12, 0.40), (0.36, -0.12, 0.40)), lean=0.3, nod=0.3), 6.3, -4.3, 0, -1.2)
        self.women, self.kids = R.mesh(g), R.mesh(k); self.camp = [(6.6, -2.2), (7.5, -3.3), (7.05, -2.95), (5.6, -3.6), (6.3, -4.3)]
        g = Geo(); I.put(g, I.cast("guenter", sit=True, seat=0.0, reach=((0.50, 0.10, 0.20), (0.46, -0.12, 0.26)), lean=0.45, nod=0.5), 3.6, -4.9, 0, 0.5); self.guenter0 = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", kneel=True, reach=(I.lokal((3.55, -4.78, 0.80), 4.5, -5.35, 0, 2.6), (0.28, -0.14, 0.62)), lean=0.2, nod=0.3), 4.5, -5.35, 0, 2.6); self.peter0 = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", turn=1.0, arms=((0.25, 0.3), (0.5, 0.5))), 4.4, -5.6, 0, -0.32); I.put(g, I.cast("guenter", turn=0.8, step=0.15), 2.9, -4.9, 0, -0.32); self.men_up = R.mesh(g)
        self.geh = {k_: F.Geher(R, k_, "walk") for k_ in ("peter", "guenter")}; self.lauf = {k_: F.Geher(R, k_, "jog") for k_ in ("peter", "guenter")}
        g, _ = F.acht(0.0, wer=("doris", "frank", "andreas", "petra", "sohn", "baby")); self.wait = R.mesh(g); g, _ = F.acht(1.0); self.hug = R.mesh(g)
        self.go = {k_: F.gang(R, k_, lean=0.22, nod=-0.05) for k_ in ("peter", "guenter")}                    # alte Folgen: nur noch Feld/Hof/Strasse
        self.duck = {k_: R.mesh(I.cast(k_, kneel=True, arms=((1.0, 0.6), (0.5, 0.8)), lean=0.3, turn=t_)) for k_, t_ in (("peter", 0.15), ("guenter", -0.1))}
        self.plate_look = R.mesh(I.cast("peter", kneel=True, arms=((1.45, 0.3), (0.5, 0.6)), lean=0.25, nod=0.1)); self.guard = R.mesh(I.cast("guenter", arms=((0.3, 0.5), (0.2, 0.3)), turn=1.1, step=0.2))
        # ---- Buehnen (allgemeine Modelle): Feldflur, Grossfeld, Hof, Strasse
        base = lambda: Geo().quads([[(-9000, -9000, -0.02), (9000, -9000, -0.02), (9000, 9000, -0.02), (-9000, 9000, -0.02)]], (0.10, 0.135, 0.125))
        tg = F.tree_geo()
        g = base(); cols = [(0.20, 0.26, 0.16), (0.30, 0.29, 0.17), (0.15, 0.24, 0.17), (0.25, 0.22, 0.15), (0.34, 0.33, 0.21), (0.17, 0.21, 0.13)]; x = -620.0; edges = []
        while x < 620:
            wd = rng.uniform(22, 55); y = -420.0 + rng.uniform(0, 40)
            while y < 60:
                ln = rng.uniform(70, 170); y1 = min(y + ln, 62.0); c = np.array(cols[rng.integers(6)]) * rng.uniform(0.85, 1.12)
                g.quads([[(x + 0.8, y + 0.8, 0.0), (x + wd - 0.8, y + 0.8, 0.0), (x + wd - 0.8, y1 - 0.8, 0.0), (x + 0.8, y1 - 0.8, 0.0)]], c)
                edges.append(np.array([[x, y, 0.08], [x + wd, y, 0.08], [x + wd, y1, 0.08], [x, y1, 0.08], [x, y, 0.08]], np.float32)); y += ln
            x += wd
        self.fields = R.mesh(g); self.edges = R.lines(edges)
        inst = [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(-900, 900, 5200), 70 + 520 * rng.uniform(0, 1, 5200) ** 1.5)] + [F.tree_inst(rng, x_, y_, 0.0, 6, 11) for x_, y_ in zip(rng.uniform(-900, 900, 260), rng.uniform(-900, -440, 260))]
        self.f_trees = R.mesh(tg, np.array(inst, np.float32))
        # (Rueckmeldung 7, Block 5: die zwei rot blinkenden Strichlinien im Feld sind gestrichen – sie bedeuteten nichts Wirkliches. Die "line" des
        # Sprechers ist die Grenze: sie steht als EINE rote Linie auf der Karte davor; im Feld selbst ist nichts zu sehen – "they can't see the line".)
        g = base(); g.quads([[(-7000, -7000, 0.0), (7000, -7000, 0.0), (7000, 7000, 0.0), (-7000, 7000, 0.0)]], (0.23, 0.25, 0.15)); self.big = R.mesh(g)
        # Vergleichsbild (Rueckmeldung 6, Punkt 42): derselbe Blick wie auf die kleinen Felder, aber EIN Schlag fuellt das Bild; Nachbarschlaege und ein Feldweg erst weit hinten
        xa, yb = -52.0, 36.0                                                          # linker und hinterer Rand des Schlags (im Bild sichtbar), nach rechts und vorn laeuft er aus dem Bild
        g = base(); g.quads([[(xa, -7000, 0.0), (7000, -7000, 0.0), (7000, yb, 0.0), (xa, yb, 0.0)]], (0.23, 0.25, 0.15)); g.quads([[(xa, yb + 8, 0.0), (7000, yb + 8, 0.0), (7000, 7000, 0.0), (xa, 7000, 0.0)]], (0.30, 0.29, 0.17))
        g.quads([[(-7000, -7000, 0.0), (xa - 8, -7000, 0.0), (xa - 8, 7000, 0.0), (-7000, 7000, 0.0)]], (0.17, 0.24, 0.16))
        g.quads([[(xa - 8, -7000, 0.01), (xa, -7000, 0.01), (xa, 7000, 0.01), (xa - 8, 7000, 0.01)], [(xa, yb, 0.01), (7000, yb, 0.01), (7000, yb + 8, 0.01), (xa, yb + 8, 0.01)]], (0.30, 0.28, 0.24))
        self.big2 = R.mesh(g); self.big_edge = R.lines([np.array([[xa, -7000, 0.08], [xa, yb, 0.08], [7000, yb, 0.08]], np.float32)])
        self.furrow = R.lines([np.array([[-7000, y, 0.05], [7000, y, 0.05]], np.float32) for y in np.arange(-1500, 3000, 9.0)])
        g = Geo(); dk = (0.32, 0.12, 0.10); g.box((-2.0, -0.9, 0.55), (1.6, 0.9, 1.9), (0.58, 0.16, 0.13)); g.box((1.6, -0.8, 0.55), (2.6, 0.8, 1.35), dk); g.box((0.2, -0.85, 1.9), (1.5, 0.85, 2.9), (0.10, 0.14, 0.20)); g.box((0.1, -0.9, 2.9), (1.6, 0.9, 3.0), dk)
        for sx, r in ((-1.0, 0.85), (2.0, 0.5)):
            for sy in (-1, 1): I.add(g, I.wheel(r, 0.4), I.tr(sx, sy * 1.15, r))
        self.tractor = R.mesh(g)
        # Hof: Scheune, Wohnhaus, Haenger mit Typenschild (ohne lesbaren Namen)
        g = base(); g.quads([[(-30, -22, 0.0), (30, -22, 0.0), (30, 22, 0.0), (-30, 22, 0.0)]], (0.22, 0.21, 0.19))
        I.put(g, I.house(16.0, 10.0, 5.0, (0.36, 0.27, 0.19), (0.24, 0.15, 0.13), lit=()), -3.0, 11.0); I.put(g, I.house(9.0, 8.0, 5.6, lit=()), 17.0, 9.0)
        g.box((-6.0, 5.9, 0.0), (0.0, 6.0, 3.6), (0.26, 0.19, 0.13)); c = (0.22, 0.36, 0.26)
        g.box((-2.2, -1.0, 0.9), (2.2, 1.0, 1.05), (0.3, 0.3, 0.32)); g.box((-2.2, -1.0, 1.05), (2.2, -0.94, 1.9), c); g.box((-2.2, 0.94, 1.05), (2.2, 1.0, 1.9), c); g.box((-2.2, -1.0, 1.05), (-2.14, 1.0, 1.9), c); g.box((2.14, -1.0, 1.05), (2.2, 1.0, 1.9), c)
        I.limb(g, (2.2, 0, 0.95), (3.7, 0, 0.6), 0.04, 0.04, (0.3, 0.3, 0.32), 6)
        for sx in (-1.0, 1.0):
            for sy in (-1, 1): I.add(g, I.wheel(0.45, 0.2), I.tr(sx, sy * 1.12, 0.45))
        I.limb(g, (8.0, 4.5, 0), (8.0, 4.5, 4.6), 0.07, 0.05, (0.3, 0.31, 0.33), 6); g.sphere((8.0, 4.5, 4.7), 0.16, (1.0, 0.85, 0.55), 1.6, 8, 6)
        for _ in range(5): I.put(g, F.bush(rng, 1.1), rng.uniform(-22, -9), rng.uniform(-9, 3))
        self.farm = R.mesh(g)
        g = Geo(); g.box((-0.5, -1.02, 1.30), (0.5, -1.0, 1.62), (0.92, 0.88, 0.70), 0.5)
        for k_ in range(2): g.box((-0.38, -1.03, 1.50 - 0.12 * k_), (0.38 - 0.25 * k_, -1.025, 1.55 - 0.12 * k_), (0.15, 0.15, 0.17))
        self.plate = R.mesh(g)
        # Strasse
        # Fahrbahn + Mittelstriche (gf) und Pfosten + Buesche (gd) getrennt vom Grund: dieselben Teile liegen fuer den Aufstieg auch in der Welt (Ort)
        gf = Geo(); gf.quads([[(x_, -3.1, 0.0), (x_ + 10.0, -3.1, 0.0), (x_ + 10.0, 3.1, 0.0), (x_, 3.1, 0.0)] for x_ in np.arange(-2500.0, 2500.0, 10.0)], (0.19, 0.19, 0.21)); gd = Geo()
        for x_ in np.arange(-400, 900, 9.0): gf.box((x_, -0.06, 0.0), (x_ + 4.0, 0.06, 0.012), (0.62, 0.62, 0.58))
        for x_ in np.arange(-300, 800, 25.0): gd.box((x_ - 0.05, 3.9, 0), (x_ + 0.05, 4.0, 0.9), (0.75, 0.75, 0.72)); gd.box((x_ - 0.06, 3.88, 0.6), (x_ + 0.06, 3.9, 0.85), (0.9, 0.2, 0.15), 0.4)
        for bx_, by_, s_ in ((11.6, -4.7, 1.0), (12.6, -5.5, 1.1), (13.4, -6.4, 0.9), (3.0, -6.6, 1.1), (-3.0, -5.4, 1.2), (19.0, -6.2, 1.3), (24.0, -5.5, 1.0)): I.put(gd, F.bush(rng, s_), bx_, by_)
        g = base(); I.add(g, gf); I.add(g, gd); self.road = R.mesh(g)
        inst = [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(-700, 1200, 4200), -(9.5 + 400 * rng.uniform(0, 1, 4200) ** 1.6))] + [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(140, 1200, 1500), 8 + 300 * rng.uniform(0, 1, 1500) ** 1.5)]
        inst = np.array(inst, np.float32)                                              # feste Sichtschneise statt R.hide (Rueckmeldung 7: Baeume bleiben stehen): Kamera der Strassen-Einstellungen einmal abtasten
        self.oM = ort_matrix(w, self.Z); import welt as _welt; inst = inst[_welt.freihalten(inst, _welt.sichtachsen(self.cam, C_ROAD + 0.01, T_LC - 0.06, 0.1), radius=7.0)]
        # ... und die Kamera des Aufstiegs (Buehnenkoordinaten), solange sie unter den Wipfeln ist
        inst = inst[_welt.freihalten(inst, _welt.sichtachsen(lambda t_: self.cam(t_, True), T_LC, T_LC + 4.2, 0.05), radius=6.0)]
        self.r_trees = R.mesh(tg, inst); self.ort = Ort(R, w, co, zl, inst, gf, gd)
        g = I.car((0.88, 0.88, 0.84), people=2); gr = (0.14, 0.40, 0.25)
        g.box((-1.25, -0.795, 0.42), (0.75, 0.795, 0.84), gr); g.box((1.0, -0.76, 0.80), (2.02, 0.76, 0.875), gr); self.car = R.mesh(g)
        self.beacon = R.mesh(Geo().revolve([(0.09, 1.40), (0.09, 1.55), (0.0, 1.58)], 10, (0.25, 0.45, 1.0), 2.0, center=(-0.3, 0, 0))); self.beams = R.mesh(I.beams(34.0))
        self.officer = R.mesh(I.figur(1.80, coat=(0.20, 0.36, 0.26), legs=(0.16, 0.20, 0.17), hair=(0.85, 0.85, 0.80), arms=((0.9, 0.9), (0.2, 0.3))))
        self.off_geh = F.Geher(R, None, "walk", h=1.80, coat=(0.20, 0.36, 0.26), legs=(0.16, 0.20, 0.17), hair=(0.85, 0.85, 0.80))

    # ---------------------------------------------------------------------------------------- Wege
    def carx(self, ta):
        return 16.0 + 260.0 * (1 - ramp(ta, 1518.0, 1541.6)) ** 2.0

    def men_site(self, ta):
        """Die beiden Maenner am Landeplatz (lokal): Ort, Richtung, Weg. Sie gehen im Schritt (1,25 m/s; Guenter hinkt hinterher)."""
        t = ta - T_GO if ta < C_EAST else (C_EAST - T_GO) + 5.0 + (ta - C_BACK)
        s = 1.25 * max(t - 0.25 * (1 - math.exp(-max(t, 0) / 0.25)), 0.0); a = -0.32
        return [(4.4 + s_ * math.cos(a) + dx, -5.6 + s_ * math.sin(a) + dy, a, s_) for s_, dx, dy in ((s, 0, 0), (s * 0.94, -1.5, 0.7))]

    MEN = (12.25, -1.75, 0.8)                                                         # Blickziel bei den knienden Maennern (Buehne)

    def steig(self, tc):
        """Kamera des Aufstiegs (Welt), tc = durchlaufende Zeit ab T_LC: EINE Bewegung von den knienden Maennern bis zum Kartenbild.
        Das Auge steigt steil (waagrechter Abstand zu den Maennern 6 -> 13 m, bis es ueber den Wipfeln ist – in der Schneise, in der die
        Kamera der Strassenszene schon steht), der Blick kippt dabei ruhig nach unten (13 -> 61 Grad, hoechstens rund 18 Grad/s) und hebt sich
        in grosser Hoehe wieder auf 40 Grad, damit die Grenze im Norden ins Bild kommt (ab etwa 1554,4: "... is behind them by several kilometers").
        Keine Drehung (Azimut 0 = Norden oben, von Anfang an). Hoehe waechst exponentiell: am Boden langsam (erste 1,2 s: 0,9 m), oben schnell;
        Anfang und Ende ohne Ruck (Steigung 0). Danach die alten Kartenschluessel."""
        zx, zy = self.Z; zh = self.zh; tau = tc - T_LC; K1 = (zx * 0.9, zy * 0.75, zh, 17000.0, 0.0, 40.0)
        if tau >= T_UP:
            return campath([(T_LC + T_UP - A0, K1), (X(1562.2) - A0, (zx * 0.6, zy * 0.55, zh, 46000, 0, 46)), (X(C_JOY) - A0, (-5000, 2000, 0, 150000, 0, 58))], tc - A0)
        if getattr(self, "_st", None) is None:
            from scipy.interpolate import PchipInterpolator as PI
            H1 = 17000.0 * math.sin(math.radians(40.0)); h0 = 6.4 * math.sin(math.radians(13.0))
            th = [(-0.5, h0), (0.0, h0), (1.2, 2.3), (2.3, 5.5), (3.3, 16.0), (4.0, 60.0), (4.8, 330.0), (5.5, 1700.0), (6.2, 4800.0), (7.2, 8300.0), (T_UP, H1), (T_UP + 0.5, H1)]
            he = [(h0 * 0.5, 13.0), (h0, 13.0), (2.3, 17.5), (3.5, 23.0), (5.5, 29.5), (9.0, 37.5), (16.0, 45.5), (30.0, 52.5), (60.0, 57.5), (150.0, 60.0), (400.0, 58.0), (1200.0, 51.0), (4000.0, 44.0), (8300.0, 41.0), (H1, 40.0), (H1 * 2, 40.0)]
            self._st = (PI([a for a, _ in th], [math.log(b) for _, b in th]), PI([math.log(a) for a, _ in he], [b for _, b in he]))
        lh = float(self._st[0](max(tau, 0.0))); el = float(self._st[1](lh)); d = math.exp(lh) / math.sin(math.radians(el))
        Mw = (self.oM @ np.array([*self.MEN, 1.0]))[:3]; q = d / 17000.0 * ramp(math.log(d), math.log(30.0), math.log(3000.0))      # das Blickziel wandert im Massstab des Bildes nach Norden: die Maenner bleiben im Bild, bis sie zu klein sind
        return Cam(Mw * (1 - q) + np.array(K1[:3]) * q, d, 0.0, el, 38.0)

    def cam(self, ta, buehne=False):
        """ta = durchlaufende Zeit tc. buehne=True: waehrend des Aufstiegs dieselbe Kamera in Buehnenkoordinaten (Uebergabe Buehne -> Welt)."""
        if T_LC <= ta < X(C_JOY):
            c = self.steig(ta)
            return Cam((np.linalg.inv(self.oM) @ np.array([*c.target, 1.0]))[:3], c.dist, c.az + TH_G, c.el, c.fov) if buehne else c
        zx, zy = self.Z; zh = self.zh; az = math.degrees(math.atan2(self.dirv[0], self.dirv[1])); cx = self.carx(ta)
        K = [(A0, (zx + 2, zy - 2, zh + 7, 58, 24, 11)), (1443.0, (zx + 5.6, zy - 3.8, zh + 1.0, 10.0, 16, 9)), (C_HIDE, (zx + 5.4, zy - 3.9, zh + 1.0, 8.6, 8, 8)),
             (C_HIDE, (zx + 6.6, zy - 3.6, zh + 0.9, 9.5, -42, 10)), (C_EAST, (zx + 8.2, zy - 4.4, zh + 1.0, 12.5, -54, 12)),
             (C_EAST, (self.bx[0] + 1800, self.bx[1] + 300, 700, 5600, az + 62, 24)), (C_BACK, (self.bx[0] + 600, self.bx[1], 700, 4500, az + 80, 21)),
             (C_BACK, (zx + 8, zy - 6, zh + 6.0, 30, -84, 7)), (C_KIDS, (zx + 6, zy - 5.5, zh + 6.5, 27, -80, 8)),
             (C_KIDS, (zx + 6.7, zy - 3.1, zh + 0.75, 6.4, -24, 9)), (C_WEST, (zx + 6.7, zy - 3.1, zh + 0.75, 5.4, -40, 10)),
             (C_WEST, (-70000, 80000, 0, 760000, 0, 84)), (T_LINE, (-60000, 70000, 0, 690000, 0, 86)), (C_FIELD, (-54000, 61000, 0, 630000, 0, 86)),   # "which side of a line": die Karte bleibt, rueckt nur wenig naeher an den Punkt auf der Linie
             (C_FIELD, (-4, 0, 1.1, 21, 30, 9)), (C_SMALL, (0, 0, 1.1, 18, 14, 10)),
             (C_SMALL, (14, -40, 0, 70, 6, 24)), (C_BIG, (20, -110, 0, 330, 0, 36)), (C_GOOD, (30, -120, 0, 340, -4, 38)), (C_FARM, (34, -110, 0, 300, -10, 34)),   # eine Fahrt; der Vergleich mit dem Osten schiebt sich als Bildhaelfte herein
             (C_FARM, (1.0, -1.0, 1.3, 19, 22, 11)), (1509.6, (0.1, -1.4, 1.35, 5.2, 4, 5)), (1512.6, (0.2, -1.4, 1.35, 5.6, -8, 6)), (C_ROAD, (2.0, -1.0, 1.4, 17, -34, 12)),
             (C_ROAD, (18, -3.4, 1.3, 16.5, 84, 7)), (1529.3, (17, -3.2, 1.2, 14.0, 80, 6)), (C_RUN, (15, -2.8, 1.2, 12.5, 74, 7)),
             (C_RUN, (13.0, -0.8, 1.1, 15, 18, 9)), (P_ANK, (13.2, -0.5, 1.2, 12, 4, 8)), (T_LC, (*self.MEN, 6.4, TH_G, 13)),   # in der Pause: langsam auf die beiden Maenner zu (bis T_LC, dann steigt die Kamera auf: steig)
             (C_JOY, (-5000, 2000, 0, 150000, 0, 58)),
             (C_JOY, (zx + 8.0, zy - 4.6, zh + 1.05, 9.0, 58, 8)), (T_IN, (zx + 7.5, zy - 4.5, zh + 1.05, 7.4, 62, 8)), (A1, (zx + 7.2, zy - 4.4, zh + 1.15, 5.4, 68, 9))]
        return campath([(X(t) - A0 if t != T_LC else t - A0, v) for t, v in K], ta - A0)       # Schluessel in Aufnahmezeit -> durchlaufende Zeit; Aufruf mit tc

    def beams_border(self, ta, cam):
        R = self.R
        for i, Lp in enumerate(self.lamps):
            a = i * 1.3 + ta * (0.35 + 0.05 * (i % 5)); tl = 0.75 + 0.45 * math.sin(a * 0.8 + i)
            dv = np.array([math.sin(tl) * math.cos(a), math.sin(tl) * math.sin(a), math.cos(tl)]); Mb = np.eye(4); ex = np.cross(dv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dv, ex)
            Mb[:3, 0], Mb[:3, 1], Mb[:3, 2], Mb[:3, 3] = ex, ey, dv, (Lp[0], Lp[1], Lp[2])
            for k, cm in enumerate(self.cone): R.draw(cm, Mb, alpha=(0.30, 0.17, 0.08)[k], lit=0, emis=1.0)
        R.draw(R.instances(self.mark, np.array([[Lp[0], Lp[1], Lp[2] + 10, 26.0, 1.0, 0.95, 0.8] for Lp in self.lamps], np.float32)), emis=2.0, lit=0)

    # ---------------------------------------------------------------------------------------- Bild
    def frame(self, t):
        img = F.blende(self.bild, t + A0, CUTS_C)
        if t < XF:                                                                    # Anfang: das letzte Bild von c17 (Stromleitung) blendet in den Landeplatz ueber
            if getattr(self, "_vor", None) is None: self._vor = vorbild("c17_flug", "Flug")
            u = ease(t / XF); img = (self._vor * (1 - u) + np.asarray(img, np.float32) * u + 0.5).astype(np.uint8)
        return img

    def felder(self, ta, cam, east):
        """Feldflur aus der Luft: die kleinen Felder (mit den beiden Maennern) oder, bei east, ein einziger Schlag im selben Massstab."""
        R = self.R; d = cam.dist; P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.off = None
        R.env.update(sunCol=(0.54, 0.62, 0.84), skyCol=(0.24, 0.28, 0.40), gndCol=(0.08, 0.09, 0.12)); R.lights = []
        R.begin(cam, fog=0.9 / 5200.0)
        if east:
            R.draw(self.big2); R.line(self.furrow, (0.13, 0.15, 0.09), 1.6, 0.9, 0.6, meters=True); R.line(self.big_edge, AMBER, 2.0, 0.9 * P(C_BIG + 0.5, C_GOOD + 1, 0.6, 0.3), 1.6, depth=False)
            for x_, y_ in ((-14, 31), (60, 148), (38, -150), (52, -150), (66, -150)): R.draw(self.tractor, I.place(x_, y_, 0, 0.0))
        else:
            R.draw(self.fields); R.draw(self.f_trees); R.line(self.edges, AMBER, 2.0, 0.9, 1.6, depth=False)
            x = -8.0 + 1.3 * (ta - C_FIELD)
            for k_, (dx, dy) in (("peter", (0, 0)), ("guenter", (-1.6, 0.9))): R.draw(self.geh[k_].netz(x + 40.0 + dx * 0.4), I.place(x + dx, dy, 0, 0.0), glow=tuple(c * 0.25 for c in AM))
            R.draw(R.instances(self.mark, np.array([[x, 0.4, 3.2, d / 150.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
        return R.end(None, bloom=1.0)

    def vergleich(self, ta, cam):
        """Kleine Felder hier | riesige Felder im Osten: gleiche Kamera, gleicher Massstab, nebeneinander (die Osthaelfte schiebt sich herein)."""
        A = self.felder(ta, cam, False).copy(); B = self.felder(ta, cam, True); wd = A.shape[1]; q = wd / W
        k = ease(ramp(ta, C_BIG, C_BIG + 0.7)) * (1 - ease(ramp(ta, C_GOOD - 0.7, C_GOOD))); sx = int(round(wd * (1 - 0.5 * k))); o = Overlay(cam); a = ramp(k, 0.6, 1.0)
        img = np.empty_like(A); off = (wd - sx) // 2; img[:, :sx] = A[:, off:off + sx]
        if sx < wd: img[:, sx:] = B[:, wd // 2 - (wd - sx) // 2: wd // 2 - (wd - sx) // 2 + (wd - sx)]
        if k > 0.02: o.line([(sx / q, 0), (sx / q, H)], (200, 210, 225), 2.0, 0.8 * min(1.0, k * 3))
        p0, p1 = cam.px((cam.target[0] - 50.0, cam.target[1], 0.0)), cam.px((cam.target[0] + 50.0, cam.target[1], 0.0)); L = abs(p1[0] - p0[0]) if p0 and p1 else 0.0
        for cx_, t1, t2 in ((W * 0.25, "THE FIELDS HERE", None), (W * 0.75, "FIELDS IN EAST GERMANY", "state-run collective farms")):
            o.plate((cx_ - 300, 60, cx_ + 300, 162 if t2 else 132), a * 0.8)
            o.text((cx_, 78), t1, "InterDisplay-Bold.otf", 32, TEXT, a, "m", 1.5)
            if t2: o.text((cx_, 124), t2, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "m", 2.0)
            if L > 20:                                                                # derselbe Massstab in beiden Haelften
                o.line([(cx_ - L / 2, 960), (cx_ + L / 2, 960)], TEXT, 3.0, a); o.line([(cx_ - L / 2, 952), (cx_ - L / 2, 968)], TEXT, 3.0, a); o.line([(cx_ + L / 2, 952), (cx_ + L / 2, 968)], TEXT, 3.0, a)
                o.text((cx_, 972), "100 M", "Inter-Bold.otf", 22, TEXT, a, "m", 2.0)
        o.note("Generic model of fields and figures – not the real fields", pulse(ta, C_FIELD + 0.5, C_FARM + 1, 0.4, 0.4))
        ov = np.asarray(o.im, np.float32); al = ov[..., 3:4] / 255.0
        return (img.astype(np.float32) * (1 - al) + ov[..., :3] * al + 0.5).astype(np.uint8)

    def steigen(self, tc, ta):
        """Aufstieg aus der Strassenszene und Karte (tc ab T_LC bis zum Schnitt C_JOY) in EINER Welt: unten die Strasse mit Wagen und den beiden
        knienden Maennern (dieselben Netze wie auf der Buehne, hier auf dem Gelaende), Wald bis in den Dunst, der Landeplatz mit der Huelle in
        den Baeumen; mit der Hoehe kommen die Grenze, Naila, der Flugweg dazu. Rangfolge Flugweg > Landeplatz > Grenze > Rest.
        Nichts poppt: was in der Hoehe zu klein wird (Baeume, Wagen, Figuren, Fahrbahn), blendet weit vorher weich aus; die Grenzlinie blendet ein,
        solange sie noch ausserhalb des Bildes liegt (vom Boden aus ist sie nicht zu sehen)."""
        R, co, um, zl, ot = self.R, self.co, self.um, self.zl, self.ort; cam = self.cam(tc); d = cam.dist; o = Overlay(cam); zx, zy = self.Z; zh = self.zh
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        ld = math.log10(d); far = ramp(ld, 4.85, 5.45); zs = (1.0 + 1.0 * ramp(ld, 3.4, 4.0)) * (1.0 - 0.999 * far)
        zt = P(1562.6, C_JOY + 1, 0.6, 0.4); dim = 1 - 0.45 * zt
        nah = 1 - ramp(d, 2500.0, 5000.0); wald = 1 - ramp(d, 3500.0, 9000.0); fb = 1 - ramp(d, 900.0, 2400.0); hoch = float(cam.eye[2] - ot.sh)
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.off = None
        cx = self.carx(ta); ph = tc * 2 * math.pi * 1.25; bl = 0.5 + 0.5 * math.sin(ph)      # Wagen steht; das Blaulicht dreht sich weiter (wie in der Strassenszene)
        R.lights = [(ot.punkt(*p_), r_, tuple(c_ * nah for c_ in col)) for p_, r_, col in (((cx - 9.0, 0, 1.4), 38.0, (1.5, 1.4, 1.1)), ((10, -4.5, 3.0), 9.0, (0.40, 0.45, 0.62)), ((cx + 1.0, -2.5, 3.0), 8.0, (0.7, 0.72, 0.8)),
                                                                                             ((cx - 0.3 + 3.2 * math.cos(ph), 0.9 + 3.2 * math.sin(ph), 2.6), 20.0, tuple(c * (0.35 + 0.75 * bl) for c in (0.16, 0.36, 1.0))))] if nah > 0 else []
        F.begin(R, cam, zs=zs, z0=0.0, sky=1.0 - far, fog=0.9 / max(d * 14.0, 1400.0))
        ot.ground(d, ramp(hoch, 10.0, 110.0)); kt = ramp(d, 2000.0, 4000.0)
        um.draw(cam, ta=0.0, tint=0.26, roads=0.35 * kt, border=0.0, lights=0.0, outline=0.6, orte=kt, natur=kt)
        if fb > 0.003:                                                                # Fahrbahn: in der Hoehe ohne Tiefenpruefung (liegt 5 cm ueber dem Gelaende – sonst Flimmern), blendet weich aus
            gl = __import__("moderngl")
            if hoch > 25.0: R.ctx.disable(gl.DEPTH_TEST)
            R.draw(ot.flach, ot.M, alpha=min(fb, 1.0), depth_write=hoch <= 25.0); R.ctx.enable(gl.DEPTH_TEST)
        if wald > 0.003: R.draw(ot.trees, alpha=min(wald, 1.0))
        if nah > 0.003:
            a_ = min(nah, 1.0); R.draw(ot.dinge, ot.M, alpha=a_); Mc = ot.M @ I.place(cx, 0.9, 0.0, math.pi)
            I.schatten(R, cam, [(*ot.punkt(cx, 0.9), 3.0, 1.5, TH)], 0.6 * a_, hub=0.03)
            hug = min(tc - P_ANK, D_ANK); gs, sch = umarmung(hug); I.schatten(R, cam, [(*ot.punkt(x_, y_), 0.46) for x_, y_ in sch], 0.4 * a_)
            R.draw(self.car, Mc, alpha=a_); R.draw(self.beacon, Mc, emis=0.7 + 1.3 * bl, lit=0, alpha=a_)
            R.draw(self.officer, ot.M @ I.place(cx - 0.3 - 0.75 * 1.5, -0.55 - 0.35 * 1.5, 0, math.pi + 0.45), alpha=a_)
            for k_, g_ in gs.items(): R.draw(F.frisch(R, "m" + k_, g_), ot.M, alpha=a_)
            R.draw(self.beams, Mc, alpha=0.11 * a_ * (1 - ramp(hoch, 6.0, 30.0)), lit=0)     # die Lichtkeile sind fuer die Sicht vom Boden gebaut: von oben bleibt der Lichtfleck auf der Fahrbahn
            zl.wrack(emis=0.16, cam=cam)                                              # die Huelle haengt 1,1 km westlich in den Baeumen (Landeplatz)
        R.line(next(g_ for lim, g_ in um._glod if ld < lim), RED, 2.6, 0.80 * dim * ramp(d, 300.0, 2500.0), 1.5, depth="vorn", vor=0.5)
        R.line(self.L_track, AMBER, 4.2, P(1556.0, C_JOY + 1) * dim, 2.2, to=ramp(ta, 1556.4, 1561.0), depth=False)
        R.draw(R.instances(self.mark, np.array([[zx, zy, zh * zs + 30, d / 100.0 * ramp(ta, 1553.9, 1554.8), 1.0, 0.85, 0.5], [0, 0, co.h0 * zs + 30, d / 230.0 * ramp(ta, 1557.4, 1558.0), 0.75, 0.78, 0.85]], np.float32)), emis=1.6 * dim, lit=0, zs=1.0)
        o.tag((zx, zy, (zh + 30) * zs), "LANDING SITE", P(1554.5, 1559.2), -150, 60, 24, AMBER)
        o.tag((NAILA[0], NAILA[1], (self.nh + 30) * zs), "NAILA", P(1556.8, C_JOY + 1) * dim * 0.9, 120, 46, 24, BLUE, sub="Bavaria · West Germany")
        o.tag((self.bx[0], self.bx[1], (self.bx[2] + 30) * zs), "THE BORDER", P(1554.9, 1559.4) * 0.85, 170, -40, 22, RED)
        o.tag((0, 0, (co.h0 + 30) * zs), "LAUNCH SITE", P(1557.6, C_JOY + 1) * dim * 0.7, -140, -36, 20, TEXT_DIM)
        a_ = P(1559.6, C_JOY + 1); o.text((W - 96, 150), "18 KM", "InterDisplay-Bold.otf", 76, AMBER, a_, "r", 1.0); o.text((W - 98, 104), "FLIGHT", "Inter-SemiBold.otf", 20, TEXT_DIM, a_, "r", 4.0)
        o.text((W - 98, 246), "28 MINUTES", "InterDisplay-Bold.otf", 40, AMBER, P(1561.2, C_JOY + 1), "r", 1.0)
        Z.faden(o, ta, 1562.0, C_JOY + 1, ["idee", "ballon1", "flug2", "flucht"], zahl="1½ YEARS SINCE THE DECISION", takt=0.25)      # "after a year and a half" ab 1563,0
        if zt < 0.5: o.note("Terrain: Mapzen terrain tiles · roads: today's map · track = straight line between launch and landing site · East / West from today's state borders", P(1554.0, 1562.4, 0.4, 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, fade=1.0)

    def bild(self, tc, buehne=False):
        ta, ps, pn = SN.zeit(A0, tc - A0, A1)                                         # ta = Aufnahmezeit (steht in der Pause), tc laeuft durch
        if tc >= T_LC and ta < C_JOY and not buehne:                                  # Aufstieg in die Karte; anfangs noch auf der Buehne, dann weiche Uebergabe an die Welt (gleiche Kamera)
            if tc >= T_LC + XL0 + XL: return self.steigen(tc, ta)
            if tc <= T_LC + XL0: return self.bild(tc, True)
            u = ease((tc - T_LC - XL0) / XL); A = np.array(self.bild(tc, True), np.float32); B = np.asarray(self.steigen(tc, ta), np.float32)
            return (A * (1 - u) + B * u + 0.5).astype(np.uint8)
        R, co, um, zl = self.R, self.co, self.um, self.zl; t = ta - A0; cam = self.cam(tc, buehne); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; zx, zy = self.Z; zh = self.zh
        if C_BIG <= ta < C_GOOD: return self.vergleich(ta, cam)
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        fade = 1.0
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.lights = []; R.off = None
        Lm = lambda x, y, z, a: zl.M @ I.place(x, y, z, a)
        W3 = lambda x, y, z=0.0: (zx + x, zy + y, zh + z)
        site = ta < C_EAST or C_BACK <= ta < C_WEST or ta >= C_JOY

        if site:                                                                      # ---- Landeplatz: Lichtung im Wald (Mondlicht, hell genug)
            joy = ta >= C_JOY
            R.env.update(sunCol=(0.56, 0.64, 0.86), skyCol=(0.25, 0.29, 0.41), gndCol=(0.08, 0.09, 0.12))
            R.hide = 0.0                                                              # kein Schrumpfen von Baeumen: feste Schneisen (f_gemein.SCHNEISEN)
            R.lights = [(W3(5, -8, 6.0), 30.0, (0.50, 0.56, 0.76) if not joy else (0.95, 0.80, 0.60)), (W3(7, 0, 3.5), 12.0, (0.30, 0.34, 0.46)), (W3(30, -14, 5.0), 22.0, (0.42, 0.47, 0.64)), (W3(-9, 3, 9.0), 30.0, (0.36, 0.40, 0.52))]
            F.begin(R, cam, fog=0.9 / 2600.0)
            zl.ground(); zl.wrack(emis=0.16, glow=G(C_BACK + 0.2, 1462.6, 0.20), cam=cam)
            sh = lambda pts, r=0.40: I.schatten(R, cam, [(zx + x_, zy + y_, zh, r) for x_, y_ in pts], 0.45)
            if joy:
                if ta < T_IN:                                                         # die Maenner laufen zurueck, die anderen sehen ihnen entgegen
                    R.draw(self.wait, zl.M); c_, s_ = math.cos(F.G_WINKEL), math.sin(F.G_WINKEL); rest = 9.5 * (1 - ramp(ta, C_JOY - 0.3, T_IN)) ** 1.6; pts = []
                    for k_, (gx, gy) in (("peter", F._ACHT["peter"][2]), ("guenter", F._ACHT["guenter"][2])):
                        x_, y_ = F.G_ORT[0] + c_ * (gx + rest) - s_ * gy, F.G_ORT[1] + s_ * (gx + rest) + c_ * gy; pts.append((x_, y_))
                        R.draw(self.lauf[k_].netz(9.5 - rest), Lm(x_, y_, 0, F.G_WINKEL + math.pi))
                    sh(pts)
                elif ta < T_HUG:                                                      # sie fallen sich in die Arme (Haltungen je Bild)
                    g_, _ = F.acht(ramp(ta, T_IN, T_HUG)); R.draw(F.frisch(R, "acht", g_), zl.M)
                else: R.draw(self.hug, zl.M, glow=tuple(c * 0.05 for c in AM))
            else:
                sh(self.camp, 0.42)
                R.draw(self.women, zl.M, glow=G(1445.6, 1447.5, 0.3)); R.draw(self.kids, zl.M, glow=tuple(max(a_, b_) for a_, b_ in zip(G(1445.6, 1447.5, 0.3), G(1468.8, C_WEST, 0.35, RD))))
                if ta < C_HIDE:
                    sh([(3.6, -4.9), (4.5, -5.35)]); R.draw(self.guenter0, zl.M, glow=G(1439.6, 1442.4, 0.4, RD)); R.draw(self.peter0, zl.M)
                elif ta < T_GO: sh([(4.4, -5.6), (2.9, -4.9)]); R.draw(self.men_up, zl.M)
                elif not (C_KIDS <= ta):
                    for k_, (u_, v_, a_, s_) in zip(("peter", "guenter"), self.men_site(ta)):
                        hz = float(zl.h(u_, v_)[0]) - zh; I.schatten(R, cam, [(zx + u_, zy + v_, zh + hz, 0.40)], 0.45); R.draw(self.geh[k_].netz(s_), Lm(u_, v_, hz, a_), glow=G(1447.7, C_EAST, 0.2))
                if C_KIDS <= ta: o.picture("zelle", ta, C_KIDS + 0.2, 1469.2, "r", 520, 200)
            o.note("Forest, clearing and figures are generic models (positions assumed) – not portraits", P(A0 + 0.6, C_EAST - 0.4, 0.4, 0.4) if ta < C_EAST else P(C_BACK + 0.4, C_WEST - 0.4, 0.4, 0.4) if ta < C_WEST else P(C_JOY + 0.4, A1 - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_EAST <= ta < C_BACK:                                                     # ---- wenn das noch der Osten ist: Scheinwerfer und Suchtrupps
            F.begin(R, cam, fog=0.9 / 60000.0)
            co.ground(9000.0); um.draw(F.fern(13000.0), ta=ta, tint=0.0, outline=0.0, roads=0.0, lights=0.0, border=0.0); self.gn.draw()
            self.beams_border(ta, cam); self.trupps.draw(ta, 64.0, ramp(ta, 1456.2, 1457.2))
            o.tag((self.bx[0], self.bx[1], self.bx[2] + 30), "THE BORDER", P(C_EAST + 0.6, C_BACK - 0.3), 150, 90, 26, RED)
            o.note("Symbolic: searchlights and search parties on foot (shown far larger than life) – number and positions are assumed", P(C_EAST + 0.5, C_BACK - 0.4, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_WEST <= ta < C_FIELD:                                                    # ---- wenn es der Westen ist: zwei Staaten, ein Volk (keine Lichter, eine Grenzlinie)
            R.begin(cam, sky=0.0)
            um.draw(cam, ta=0.0, tint=1.0, roads=0.0, lights=0.0, border=0.0)
            gw = P(1474.6, 1480.6, 0.5, 1.0); gb = P(1480.5, T_LINE + 0.7, 0.6, 0.9)
            # "everything depends on which side of a line this field is on" (1485,87-1489,93): die "line" ist die Grenze. Die Karte bleibt stehen:
            # beide Seiten treten zurueck, die EINE rote Linie tritt hervor und wird benannt; der Landepunkt (wahre Lage) sitzt in diesem Massstab
            # auf der Linie – auf welcher Seite, bleibt offen, bis die Kamera bei "now the map can finally pull back" aufsteigt.
            li = P(T_LINE + 0.5, C_FIELD + 1, 0.7, 0.4); fd = pulse(ta, 1488.5, C_FIELD + 1, 0.4, 0.4)      # "this field" ~1488,7
            R.ctx.disable(__import__("moderngl").DEPTH_TEST)
            if gw > 0: R.draw(um.c["west"], lit=0, tint=(0.35, 0.60, 0.95, 1), alpha=0.42 * gw, depth_write=False)
            if gb > 0:
                for k_ in ("west", "ost"): R.draw(um.c[k_], lit=0, tint=(1.0, 0.70, 0.30, 1), alpha=0.26 * gb, depth_write=False)
            if li > 0:
                for k_ in ("west", "ost"): R.draw(um.c[k_], lit=0, tint=(0.02, 0.03, 0.05, 1), alpha=0.38 * li, depth_write=False)
            R.ctx.enable(__import__("moderngl").DEPTH_TEST); R.line(um._glod[-1][1], RED, 3.2 + 1.4 * li, 0.9, 1.8 + 0.7 * li, depth="vorn", vor=0.5)
            R.draw(R.instances(self.mark, np.array([[zx, zy, 0, d / 190.0 * (1 + 0.35 * fd), 1.0, 0.85, 0.5]], np.float32)), emis=1.6 + 0.5 * fd, lit=0)
            o.tag(self.b_tag, "THE BORDER", P(T_LINE + 0.9, C_FIELD + 1, 0.5, 0.4), -120, 70, 24, RED)
            for p_, s_, c_ in (((-215000, -40000, 0), "WEST GERMANY", BLUE), ((85000, 175000, 0), "EAST GERMANY", (255, 170, 150))):
                q = cam.px(p_)
                if q: o.text((q[0], q[1]), s_, "Inter-Bold.otf", 26, c_, P(C_WEST + 0.4, C_FIELD + 1), "m", 4.0)
            o.note("East / West Germany from today's state borders (Natural Earth) · Berlin shown separately", P(C_WEST + 0.5, C_FIELD + 1, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # (die Karte "zieht zurueck": seit Rueckmeldung 7, Block 5 kein eigener Schnitt mehr, sondern der Aufstieg aus der Strassenszene -> steigen)

        # ---------------------------------------------------------------- Buehnen: Feld, Hof, Strasse
        if ta < C_FARM:
            R.env.update(sunCol=(0.54, 0.62, 0.84), skyCol=(0.24, 0.28, 0.40), gndCol=(0.08, 0.09, 0.12))    # Felder bei Nacht: heller, damit man etwas erkennt
            east = False                                                              # der Osten steht jetzt im Vergleichsbild (vergleich)
            R.lights = [((-8.0 + 1.3 * (ta - C_FIELD) + 2, -6, 5.0), 18.0, (0.55, 0.62, 0.85))] if ta < C_SMALL else []
            R.begin(cam, fog=0.9 / (2200.0 if d < 100 else 5200.0))
            if east:
                R.draw(self.big); R.line(self.furrow, (0.13, 0.15, 0.09), 1.6, 0.9, 0.6, meters=True); R.draw(self.tractor, I.place(-14, 31, 0, 0.0)); R.draw(self.tractor, I.place(60, 148, 0, 0.0))
                head("FIELDS IN EAST GERMANY", P(C_BIG + 0.3, C_GOOD + 1), "state-run collective farms", TEXT, 30)
            else:
                R.draw(self.fields); R.draw(self.f_trees)
                good = P(C_GOOD, C_FARM + 1, 0.4, 0.3); R.line(self.edges, AMBER, 2.0, P(1493.8, C_FARM + 1, 0.6, 0.3) * 0.9, 1.6, depth=False)
                x = -8.0 + 1.3 * (ta - C_FIELD)
                for k_, (dx, dy) in (("peter", (0, 0)), ("guenter", (-1.6, 0.9))):
                    if d < 40: I.schatten(R, cam, [(x + dx, dy, 0.0, 0.40)], 0.4)
                    R.draw(self.geh[k_].netz(x + 40.0 + dx * 0.4), I.place(x + dx, dy, 0, 0.0), glow=tuple(c * (0.25 if d > 40 else 0.0) for c in AM))
                if d > 40: R.draw(R.instances(self.mark, np.array([[x, 0.4, 3.2, d / 150.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
            o.note("Generic model of fields and figures – not the real fields", P(C_FIELD + 0.5, C_FARM + 1, 0.4, 0.4))
        elif ta < C_ROAD:
            R.lights = [((8.0, 4.5, 4.4), 17.0, (0.9, 0.72, 0.46)), ((0.0, -3.5, 2.2), 7.0, (0.55, 0.55, 0.62))]
            R.begin(cam, fog=0.9 / 1500.0)
            R.draw(self.farm); R.draw(self.plate, glow=G(1506.4, 1513.6, 0.4))
            I.schatten(R, cam, [(-0.75, -2.0, 0.0, 0.42), (1.9, -3.2, 0.0, 0.40)], 0.4)
            R.draw(self.plate_look, I.place(-0.75, -2.0, 0, math.pi / 2 + 0.3), glow=G(1506.4, 1509.6, 0.12)); R.draw(self.guard, I.place(1.9, -3.2, 0, -1.9))
            o.note("Generic farmyard, trailer and nameplate (the brand is not shown) · figures: generic models", P(C_FARM + 0.5, C_ROAD + 1, 0.4, 0.4))
        else:
            cx = self.carx(ta); seen = ramp(ta, 1529.3, 1531.6); run_ = ramp(ta, 1540.6, 1543.4)
            R.hide = 0.0
            R.lights = [((cx - 9.0, 0, 1.4), 38.0, (1.5, 1.4, 1.1)), ((10, -4.5, 3.0), 9.0, (0.40, 0.45, 0.62)), ((cx + 1.0, -2.5, 3.0), 8.0, tuple(c * seen for c in (0.7, 0.72, 0.8)))]
            bl = 0.0
            if ta >= C_RUN:                                                           # Blaulicht dreht sich: Streulicht auf Asphalt, Bueschen und Figuren (ab "this one is an Audi"; die Einstellung davor bleibt unveraendert)
                ph = tc * 2 * math.pi * 1.25; bl = 0.5 + 0.5 * math.sin(ph); R.lights.append(((cx - 0.3 + 3.2 * math.cos(ph), 0.9 + 3.2 * math.sin(ph), 2.6), 20.0, tuple(c * (0.35 + 0.75 * bl) for c in (0.16, 0.36, 1.0))))
            R.begin(cam, fog=0.9 / 1400.0)
            R.draw(self.road); R.draw(self.r_trees)
            I.schatten(R, cam, [(cx, 0.9, 0.0, 3.0, 1.5, 0.0)], 0.6, hub=0.03)
            Mc = I.place(cx, 0.9, 0.004 * (math.sin(7.3 * ta) + 0.5 * math.sin(13.1 * ta)) * (1 - ramp(ta, 1539.0, 1541.6)), math.pi)
            R.draw(self.car, Mc, tint=(0.02, 0.02, 0.03, 0.9 * (1 - seen)), glow=G(1538.9, 1541.5, 0.22)); R.draw(self.beacon, Mc, emis=(0.3 + 0.7 * seen) * (0.7 + 1.3 * bl if ta >= C_RUN else 1.0), lit=0)
            if ta < C_RUN:                                                            # unveraendert (Rueckmeldung 5: "super")
                for k_, (x0, y0) in (("peter", (9.3, -5.3)), ("guenter", (10.5, -6.2))): R.draw(self.duck[k_], I.place(x0, y0, 0, 0.35), glow=G(1520.9, 1526.2, 0.2))
            else:
                ow = 1.5 * ease(ramp(ta, 1543.0, 1544.6)); oa = ramp(ta, 1542.8, 1543.3)   # der Polizist steigt aus und kommt zwei Schritte entgegen
                if oa > 0: R.draw(self.off_geh.netz(ow) if ow < 1.49 else self.officer, I.place(cx - 0.3 - 0.75 * ow, -0.55 - 0.35 * ow, 0, math.pi + 0.45), alpha=oa)
                yes = ease(ramp(ta, 1548.0, 1549.2))
                hug = None if tc < P_ANK else min(tc - P_ANK, D_ANK)                  # nach durchlaufender Zeit: frueher sprang das Bild am Ende der Pause (tc = P_ANK + D_ANK
                                                                                      # genau auf einem Bild: ta == P_ANK, ps == 0, keine Pause) fuer EIN Bild in die alte Haltung zurueck
                if hug is not None:                                                   # Pause "ankunft": sie fallen sich in die Arme und sinken auf die Knie
                    gs, sch = umarmung(hug); I.schatten(R, cam, [(x_, y_, 0.0, 0.46) for x_, y_ in sch], 0.4)
                    for k_, g_ in gs.items(): R.draw(F.frisch(R, "m" + k_, g_))
                for k_, (x0, y0, x1, y1) in (("peter", (9.3, -5.3, 11.6, -1.2)), ("guenter", (10.5, -6.2, 12.5, -2.5))):
                    if hug is not None: continue
                    if run_ <= 0: R.draw(self.duck[k_], I.place(x0, y0, 0, 0.35), glow=G(1538.9, 1540.6, 0.15))
                    elif run_ < 1:
                        u_ = 1 - (1 - run_) ** 1.5; x, y = mix(x0, x1, u_), mix(y0, y1, u_); wl = math.hypot(x1 - x0, y1 - y0)
                        R.draw(self.lauf[k_].netz(wl * u_), I.place(x, y, 0, math.atan2(y1 - y0, x1 - x0)))
                    else:                                                             # stehen, fragen – und reissen die Arme hoch
                        f = I.cast(k_, arms=((0.5 + 2.3 * yes, 0.7 - 0.5 * yes), (0.3 + 2.5 * yes, 0.5 - 0.3 * yes)), spread=0.5 * yes, nod=-0.15 * yes, lean=0.08 * (1 - yes), step=0.2)
                        R.draw(F.frisch(R, "m" + k_, f), I.place(x1, y1, 0, 0.25))
            R.draw(self.beams, Mc, alpha=0.11, lit=0)
            if ta < C_RUN:
                o.picture("f-scheinwerfer", ta, 1521.4, 1529.0, "l", 600, 250)
            else:
                o.tag((cx - 1.2, 0.9, 1.5), "AUDI", P(C_RUN + 0.3, 1544.6), 60, -90, 26, AMBER, sub="a West German make")
                import blase                                                          # erzaehlter Wortwechsel als Sprechblasen mit Symbol (Rueckmeldung 7): "are we in the West?" 1545,1 -> Frage; "of course – where else?" 1548,0 -> Haken
                blase.wechsel(o, cam, ta, [(1545.1, 1547.7, (11.6, -1.2, 1.98), "frage", "l"), (1548.0, 1549.55, (cx - 1.425, -1.075, 2.02), "haken", "r")])
            o.note("Generic models: road, figures and patrol car (not a model of the real car)", P(C_ROAD + 0.5, C_MAP + 1, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Seite())
