"""Die deutsche Stellung bei Tag (26. Dezember 1914), von aussen gesehen: gewundener Graben mit Schulterwehren, Sandsaecke mit Schnee,
Posten auf dem Auftritt (Blick nach Westen), Laufroste, Drahtpfaehle, Trichter, kahle Baeume, zerschossenes Gehoeft, drueben die britische Linie.
Eigener Nahbereich fuer die Tagszene (die Nachtszene mit dem aufgeschnittenen Unterstand bleibt in front.py). Gelaendehoehen aus front.Front.h.
Belegt/angenommen: quellen/annahmen-modell.md (Verlauf, Abstand und Ausbau der Graeben sind Annahmen; Frost und duenner Schnee nach den Berichten).
Figuren: lechfeld.landser (Ausruestung des R.I.R. 16; im Graben ohne Rucksack, Feldmuetze – Maentel/Kopfschuetzer, die im Dezember sicher getragen wurden, fehlen: ANNAHME/Vereinfachung).
Leben (alles ANGENOMMEN, als Alltag im Graben allgemein belegt): ein Essentraeger geht mit zwei Kochgeschirren ueber den Laufrost, einer sitzt auf dem Auftritt und
loeffelt aus dem dampfenden Kochgeschirr, Atemwolken in der Frostluft, Kraehen im Niemandsland, Spaten und Leiter an der Grabenwand.
Gefallene zwischen den Linien (ANGENOMMEN fuer diesen Abschnitt; allgemein belegt: die Toten der Angriffe vom 18./19.12. lagen bis zur Waffenruhe unbestattet im Niemandsland und wurden
an Weihnachten gemeinsam begraben): nur als verschneite Formen mit Stiefel, Aermel, Gewehr – kein Blut. Die Kraehen picken daneben und fliegen kurz auf, wenn sich im Graben etwas bewegt."""
import math
import numpy as np
import drei, innen as I
from drei import Geo
from front import soldat, _rausch, _sm, ERDE

SONNE = (-0.8596, -0.4963, 0.1219)                                     # Richtung zur Sonne: Azimut 240 Grad, 7 Grad hoch
GASSEN = (-17.0, -6.5, 4.0, 14.5, 25.0, 35.5, 48.5); GASSE = 2.6                    # Gassen im Draht (v-Mitte, halbe Breite): hier gehen Figuren durch den Verhau
SCHNEE = np.array((0.86, 0.89, 0.95)); ERDE_T = np.array((0.34, 0.27, 0.21)); SACK = np.array((0.50, 0.45, 0.36)); HOLZ = (0.30, 0.22, 0.15); KHAKI_ = (0.46, 0.40, 0.26); FG_ = (0.34, 0.37, 0.33)
ZIEGEL = np.array((0.31, 0.24, 0.22))

# Runde 9b (aus r_hand_feld, damit p/q/r dieselbe Ruine zeigen): zerschossenes flaemisches Gehoeft – Mauerreste mit Fensterhoehlen, Giebelrest, Kaminstumpf,
# verkohlte Sparren, Schutt, Schnee auf den Kanten, gedeckter Ziegel. ANNAHME: Aussehen frei gestaltet.
def ruine(g, ax, ay, z, r):
    nw = [0]; WK = []                                                                                 # WK: Wandkaesten (fuer den Schutt unten)
    def wand(p0, p1, prof, fenster=(), dick=0.42):
        (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L / 0.55)); ps, ph = zip(*prof)
        for i in range(n):
            a, b = i / n, (i + 1) / n; sm = (a + b) / 2 * L; h = float(np.interp(sm, ps, ph)) + r.uniform(-0.16, 0.16); c = tuple(ZIEGEL * r.uniform(0.94, 1.06))
            xa, xb = sorted((ax + x0 + (x1 - x0) * a, ax + x0 + (x1 - x0) * b)); ya, yb = sorted((ay + y0 + (y1 - y0) * a, ay + y0 + (y1 - y0) * b)); d = dick / 2 + 0.017 * nw[0]
            ex, ey = (0.0, d) if abs(y1 - y0) < 1e-6 else (d, 0.0)                                    # Runde 12 (Nutzer: rote Ruine flimmert): Stuecke nur QUER zur Wand verbreitern – vorher ueberlappten Nachbarn mit
            ex2 = (d if i == 0 else 0.0, d if i == n - 1 else 0.0) if ex == 0.0 else (0.0, 0.0); ey2 = (d if i == 0 else 0.0, d if i == n - 1 else 0.0) if ey == 0.0 else (0.0, 0.0)   # deckungsgleichen Flaechen in anderer Farbe
            f = next((F for F in fenster if F[0] < sm < F[1]), None)
            teile = [(-0.4, h)] if f is None else ([(-0.4, f[2])] if f[2] > 0 else []) + ([(f[3], h)] if h > f[3] + 0.35 else [])
            for (u_, o_) in teile:
                if o_ <= u_: continue
                g.box((xa - ex - ex2[0], ya - ey - ey2[0], z + u_), (xb + ex + ex2[1], yb + ey + ey2[1], z + o_), c); WK.append((np.array((xa - ex - ex2[0], ya - ey - ey2[0], z + u_)), np.array((xb + ex + ex2[1], yb + ey + ey2[1], z + o_ + 0.08))))
                g.box((xa - ex - ex2[0] - (0.03 if ex else 0.0), ya - ey - ey2[0] - (0.03 if ey else 0.0), z + o_), (xb + ex + ex2[1] + (0.03 if ex else 0.0), yb + ey + ey2[1] + (0.03 if ey else 0.0), z + o_ + 0.08), tuple(SCHNEE))
        nw[0] += 1
    wand((-6, -4.5), (6, -4.5), ((0, 3.3), (2, 3.4), (4, 2.6), (5.6, 1.5), (7.5, 2.9), (10, 3.2), (11, 2.0), (12, 1.1)), ((1.4, 2.5, 0.95, 2.2), (5.0, 6.1, 0.0, 2.3), (8.3, 9.4, 0.95, 2.2)))
    wand((-6, -4.5), (-6, 4.5), ((0, 3.3), (2.2, 4.9), (4.5, 6.3), (6.2, 4.6), (7.6, 2.8), (9, 1.5)), ((1.3, 2.3, 0.95, 2.2), (4.0, 4.9, 3.6, 4.7)))
    wand((6, -4.5), (6, 1.5), ((0, 1.1), (2, 2.3), (4, 1.3), (6, 0.5)))
    wand((-6, 4.5), (1.0, 4.5), ((0, 1.5), (3, 2.9), (5, 1.3), (7, 0.5)), ((2.0, 3.1, 0.95, 2.2),))
    g.box((ax + 1.4, ay - 0.5, z - 0.3), (ax + 2.4, ay + 0.5, z + 4.6), tuple(ZIEGEL * 0.92)); g.box((ax + 1.55, ay - 0.35, z + 4.6), (ax + 2.25, ay + 0.35, z + 5.4), tuple(ZIEGEL * 0.86)); g.box((ax + 1.5, ay - 0.4, z + 5.4), (ax + 2.3, ay + 0.4, z + 5.49), tuple(SCHNEE))   # Kaminstumpf
    WK.append((np.array((ax + 1.4, ay - 0.5, z - 0.3)), np.array((ax + 2.4, ay + 0.5, z + 5.49)))); kohle = (0.14, 0.115, 0.10)
    for k in range(5):                                                                                # verkohlte Sparren, vom Giebel heruntergebrochen
        y = ay - 3.6 + 1.8 * k; e = (ax - 1.6 + r.uniform(-1.2, 1.2), y + r.uniform(-0.5, 0.5), z + 0.25); I.limb(g, (ax - 5.7, y, z + 3.0 + (1.6 if k in (1, 2, 3) else 0.0)), e, 0.09, 0.08, kohle, 6)
    I.limb(g, (ax - 5.8, ay - 4.2, z + 3.2), (ax + 0.5, ay - 4.3, z + 2.3), 0.10, 0.09, kohle, 6)
    for k in range(46):                                                                               # Schutt am Mauerfuss, halb unter Schnee
        w = r.uniform(0, 6.283); d = r.uniform(0.0, 1.0); x = ax + (6.4 + 1.6 * d) * math.cos(w) * 0.95; y = ay + (4.9 + 1.4 * d) * math.sin(w)
        if k % 3 == 0: x, y = ax + r.uniform(-5, 5), ay + r.uniform(-3.8, 3.8)
        s = r.uniform(0.22, 0.5); b = Geo(); b.box((-s, -s * 0.7, -s * 0.5), (s, s * 0.7, s * 0.5), tuple((ZIEGEL * r.uniform(0.85, 1.05)) if k % 2 else SCHNEE * 0.99)); Mr = I.rz(r.uniform(0, 3.1)) @ I.rx(r.uniform(-0.4, 0.4))
        # Runde 15 (Nutzer: „bei der Farm unten links flimmert ein weisser Punkt“, r_hand 1368–1380 und v_augenblicke ~1793): Schuttbrocken steckten halb in
        # der Mauer – von einem Schneebrocken schaute nur eine Ecke von 1–2 Bildpunkten aus dem Ziegel und blinkte. Jetzt wird jeder Brocken quer zur Mauer
        # aus ihr herausgeschoben (zur Seite, auf der seine Mitte liegt); die Zufallsfolge bleibt gleich, nur die Lage aendert sich um Zentimeter.
        E = np.array([[sx * s, sy * s * 0.7, sz * s * 0.5, 1.0] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]) @ Mr.T
        for _ in range(4):
            P = E[:, :3] + (x, y, z + s * 0.2); lo, hi = P.min(0) - 0.03, P.max(0) + 0.03; tr_ = None
            for (wa, wb) in WK:
                if (lo < wb).all() and (hi > wa).all():
                    ax_ = 0 if (wb[0] - wa[0]) < (wb[1] - wa[1]) else 1; mi = (wa[ax_] + wb[ax_]) / 2; c_ = (lo[ax_] + hi[ax_]) / 2
                    tr_ = (ax_, (wb[ax_] - lo[ax_]) if c_ >= mi else (wa[ax_] - hi[ax_])); break
            if tr_ is None: break
            if tr_[0] == 0: x += tr_[1]
            else: y += tr_[1]
        I.add(g, b, I.tr(x, y, z + s * 0.2) @ Mr)



HECKE_ALT = False                                                    # True = Runde-12-Hecken (Kugel + Schneekugel, schneiden sich -> Flimmern)
def hecke(g, st, sn, laub=(0.31, 0.26, 0.23), richtung=None):
    """Runde 13 (Nutzer, s_ruhe 1505/1518/1536/1554: Schneekuppen auf den dunklen Buschen flimmern; „ich weiss gar nicht, was das sein soll“):
    EIN durchgehender Heckenkoerper je Strang statt Kugel + Schneekugel. Vorher schnitten sich zwei Kugeln (Schneehaube steckte in der Buschkugel) –
    an der Schnittlinie und an den vielen kleinen weissen Tupfen auf fast schwarzem Grund flimmerte es in der Ferne. Jetzt: ein Schlauch mit gewoelbtem
    Querschnitt (ellipsenfoermig, oben voll), Schnee als Band oben (zwei Toene, weicher Uebergang), Seiten graubraun (Weissdorn/Hainbuche im Winter, ANNAHME),
    Enden verjuengt. Keine sich durchdringenden Flaechen, lange ruhige Kanten statt Tupfen.
    st = [(x, y, z, rr), …] Stationen entlang der Hecke (Abstand ~1,3 m)."""
    if not st: return
    P = np.array([(x, y) for x, y, z, rr in st], float); Z = np.array([z for x, y, z, rr in st], float); RR = np.array([rr for x, y, z, rr in st], float)
    if len(st) == 1: d = np.array(richtung if richtung is not None else (1.0, 0.0), float); d /= max(1e-6, float(np.linalg.norm(d)))
    else: d = P[-1] - P[0]; d /= max(1e-6, float(np.linalg.norm(d)))
    # Enden: je eine verjuengte Station 0,7 m und eine fast geschlossene 1,0 m ueber das Ende hinaus
    P = np.concatenate([[P[0] - 1.0 * d, P[0] - 0.65 * d], P, [P[-1] + 0.65 * d, P[-1] + 1.0 * d]]); Z = np.concatenate([[Z[0], Z[0]], Z, [Z[-1], Z[-1]]])
    k = np.convolve(np.pad(RR, 1, mode="edge"), (0.25, 0.5, 0.25), "valid")                  # Hoehe/Breite gleiten (keine Spruenge von Busch zu Busch)
    ph = P[0, 0] * 0.37 + P[0, 1] * 0.11; ii = np.arange(len(k))                                 # Buckel (Strauch an Strauch, ~4 m), damit es als Hecke lesbar ist
    bu = 1.0 + 0.16 * np.sin(ii * 1.55 + ph) + 0.07 * np.sin(ii * 0.61 + 2.0 * ph)
    w0, h0 = (0.95 + 0.30 * k) * (0.94 + 0.06 * bu), (1.05 + 0.75 * k) * bu
    W = np.concatenate([[0.05, 0.62 * w0[0]], w0, [0.62 * w0[-1], 0.05]]); H = np.concatenate([[0.12, 0.68 * h0[0]], h0, [0.68 * h0[-1], 0.12]])
    th = np.linspace(-math.pi / 2, math.pi / 2, 11)                                          # Querschnitt von links unten ueber die Krone nach rechts unten
    n_ = len(P); T = np.zeros((n_, 2))
    for i in range(n_): a, b = P[max(0, i - 1)], P[min(n_ - 1, i + 1)]; t_ = b - a; T[i] = t_ / max(1e-6, float(np.linalg.norm(t_)))
    Nq = np.stack([-T[:, 1], T[:, 0]], 1)                                                    # quer zur Hecke (waagerecht)
    V = np.zeros((n_, len(th), 3)); NN = np.zeros((n_, len(th), 3))
    for i in range(n_):
        for j, a in enumerate(th):
            s_, c_ = math.sin(a), max(0.0, math.cos(a)); up = H[i] * c_ ** 0.62
            V[i, j] = (P[i, 0] + Nq[i, 0] * W[i] * s_, P[i, 1] + Nq[i, 1] * W[i] * s_, Z[i] - 0.15 + up)
            nx, nz = s_ / max(W[i], 0.05), c_ / max(H[i], 0.05); L = math.hypot(nx, nz) or 1.0; NN[i, j] = (Nq[i, 0] * nx / L, Nq[i, 1] * nx / L, nz / L)
    sn = np.asarray(sn, float); sn2 = sn * np.array((0.90, 0.93, 0.98)); lb = np.asarray(laub, float)
    Tr, Nr, Cr = [], [], []
    for i in range(n_ - 1):
        f_ = 0.92 + 0.08 * math.sin(i * 2.3 + P[0, 0] * 0.1)
        for j in range(len(th) - 1):
            m = abs(0.5 * (th[j] + th[j + 1])); col = sn if m < 0.42 else (sn2 if m < 0.66 else lb * f_ * (0.86 if m > 1.2 else 1.0))
            q = (V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1]); nq = (NN[i, j], NN[i + 1, j], NN[i + 1, j + 1], NN[i, j + 1])
            for ix in ((0, 1, 2), (0, 2, 3)): Tr.append([q[a] for a in ix]); Nr.append([nq[a] for a in ix]); Cr.append(col)
    g.tris(np.array(Tr), np.array(Cr), 0.0, np.array(Nr))

def kopfweide(g, c, weide, r_=0.42):
    """Runde 13: Kopf der Kopfweide mit Schneehaube als EIN Koerper (vorher Kugel in Kugel -> flimmernde Schnittlinie): obere Ringe weiss."""
    th = np.linspace(-math.pi / 2, math.pi / 2, 9); prof = [(max(1e-4, r_ * math.cos(x)), r_ * (0.85 if x > 0 else 1.0) * math.sin(x)) for x in th]
    col = np.array([[SCHNEE if i >= 5 else (SCHNEE * np.array((0.88, 0.91, 0.97)) if i == 4 else np.asarray(weide, float))] * 10 for i in range(8)], np.float32)
    g.revolve(prof, 10, col, 0.0, c)


class Graben:
    def __init__(self, R, F, furchen=True):                                                       # furchen=False: Ackerfurchen im Niemandsland weglassen (Nahbilder p/q/r – bei tiefer Sonne harte Bahnen)
        self.furchen = furchen
        self.R, self.F = R, F; x0, y0 = F.x0, F.y0; self.x0, self.y0 = x0, y0
        i = int(np.argmin(np.hypot(F.bl[:, 0] - x0, F.bl[:, 1] - y0))); self.ab = float(np.clip(abs(F.bl[i, 0] - x0), 140.0, 190.0))          # Abstand der Linien hier (Annahme, wie front.py)
        r = np.random.default_rng(26)
        self.krater = [(u, v, c) for u, v, c in zip(r.uniform(-self.ab + 14, -13, 34), r.uniform(-190, 190, 34), r.uniform(1.6, 4.2, 34))] + [(r.uniform(9, 45), r.uniform(-180, 180), r.uniform(1.5, 3.0)) for _ in range(9)]
        self._boden(); self._ausbau(r); self._leute(r); self._feld(r)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.62), 1.0, 24, 16); self.m_sonne = R.mesh(g)

    # ------------------------------------------------------------------------------------------- Verlauf und Profil
    def uc(self, v):
        """Ost-Versatz der deutschen Grabenmitte: Feuerbuchten von ~8 m, dazwischen Schulterwehren (Versatz 3,4 m), dazu ein weiter Bogen."""
        v = np.asarray(v, float); p = ((v - 0.5) / 22.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0))
        return -1.7 + 3.4 * z + 5.0 * np.sin(v / 67.0) + 2.5 * np.sin(v / 29.0 + 1.0) - 2.5 * math.sin(1.0)
    def ub(self, v):
        v = np.asarray(v, float); p = ((v + 6.0) / 26.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0))
        return -self.ab - 1.5 + 3.0 * z + 7.0 * np.sin(v / 80.0 + 2.0) + 3.0 * np.sin(v / 33.0)
    def rel(self, U, V):
        """Hoehe relativ zum Gelaende: deutscher Graben (Auftritt und Brustwehr im Westen), britischer Graben (Brustwehr im Osten), Trichter."""
        d = U - self.uc(V)
        z = -1.95 * (1 - _sm(np.abs(d), 0.80, 1.20)) + 1.0 * ((d > -0.86) & (d < -0.22)) + 0.22 * np.exp(-((d + 2.1) / 1.0) ** 2) + 0.38 * np.exp(-((d - 2.1) / 0.85) ** 2)
        b = U - self.ub(V); z = z - 1.7 * (1 - _sm(np.abs(b), 0.8, 1.3)) + 0.45 * np.exp(-((b - 2.2) / 1.0) ** 2) + 0.25 * np.exp(-((b + 2.1) / 0.9) ** 2)
        for a, c, w in self.krater:
            q = ((U - a) ** 2 + (V - c) ** 2) / (w * w); z = z - 0.32 * w * np.exp(-q) + 0.10 * w * np.exp(-((np.sqrt(q) - 1.25) / 0.32) ** 2)
        return z
    def farbe(self, U, V):
        n2 = _rausch(U + 50, V, 1.3, 7); C = self.grund(U, V) * (0.96 + 0.05 * n2)[..., None]
        d = U - self.uc(V); b = U - self.ub(V)
        for dd, k in ((d, 1.0), (b, 0.9)):
            inn = (1 - _sm(np.abs(dd), 1.10, 1.50))[..., None]; C = C * (1 - inn) + ERDE_T * (0.75 + 0.3 * n2)[..., None] * inn                          # Grabenwaende und -sohle: Erde
            auf = (np.exp(-((dd - 2.1 * k) / 1.5) ** 2) * 0.55 + np.exp(-((dd + 2.1) / 1.6) ** 2) * 0.35)[..., None] * _sm(n2, 0.2, 0.7)[..., None]
            C = C * (1 - auf) + ERDE_T * 1.15 * auf                                                                                               # Aufwurf: halb verschneit
        pf = (np.exp(-((d - 4.4 - 0.6 * np.sin(V / 9.0)) / 0.45) ** 2) * 0.6)[..., None]; C = C * (1 - pf) + np.array((0.52, 0.50, 0.48)) * pf           # Trampelpfad hinter der Rueckenwehr
        for a, c, w in self.krater:
            q = np.sqrt((U - a) ** 2 + (V - c) ** 2) / w; k = (1 - _sm(q, 0.25, 1.15))[..., None]; C = C * (1 - k) + ERDE_T * (0.72 + 0.25 * n2)[..., None] * k
        return C

    def grund(self, U, V):
        """Duenne Schneedecke: fast weiss, in weiten weichen Flecken schaut Stoppel/Erde durch (schwach, ohne harte Raender)."""
        n1 = 0.6 * _rausch(U, V, 38.0, 4) + 0.4 * _rausch(U + 300, V - 200, 15.0, 6); n3 = _rausch(U, V - 80, 120.0, 2)
        C = SCHNEE * (0.95 + 0.04 * n3)[..., None]; fleck = (0.22 * _sm(n1, 0.52, 0.80))[..., None]; return C * (1 - fleck) + np.array((0.50, 0.47, 0.40)) * fleck
    def _netz(self, gu, gv, loch=None):
        F = self.F; U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; Z = F.h(X, Y) + self.rel(U, V) * self._rand(U, V); C = self.farbe(U, V); P = np.stack([X, Y, Z], -1)
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)
        k = None
        if loch is not None: k = ~loch((U[:-1, :-1] + U[1:, 1:]) / 2, (V[:-1, :-1] + V[1:, 1:]) / 2); Q, CQ = Q[k], CQ[k]
        else: Q, CQ = Q.reshape(-1, 4, 3), CQ.reshape(-1, 4, 3)
        gy_, gx_ = np.gradient(Z, gv, gu); N = np.stack([-gx_, -gy_, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)                # weich schattiert (sonst Saegezaehne an den Grabenwaenden)
        NQ = np.stack([N[:-1, :-1], N[:-1, 1:], N[1:, 1:], N[1:, :-1]], 2); NQ = NQ[k] if loch is not None else NQ.reshape(-1, 4, 3)
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]), N=np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]])); return g
    def _rand(self, U, V):
        u0, u1, v0, v1 = self.gr; return _sm(np.minimum(np.minimum(U - u0, u1 - U), np.minimum(V - v0, v1 - V)), 0.0, 12.0)

    def _boden(self):
        """Drei Netze ohne Ueberlappung: Band am deutschen Graben 0,25 m, Feld 0,5 m, Umland 20 m (an den Rasterlinien der Hoehendaten, damit die Naehte schliessen)."""
        F, R = self.F, self.R; D = F.d / 2.0
        snap = lambda w, o, f: (f((w + o + F.r) / D) * D - F.r) - o
        self.gr = (snap(-self.ab - 90.0, self.x0, math.floor), snap(80.0, self.x0, math.ceil), snap(-220.0, self.y0, math.floor), snap(220.0, self.y0, math.ceil)); u0, u1, v0, v1 = self.gr; B = 14.0
        band = self._netz(np.arange(-B, B + 0.01, 0.25), np.arange(v0, v1 + 0.01, 0.25)); feld = self._netz(np.arange(u0, u1 + 0.01, 0.5), np.arange(v0, v1 + 0.01, 0.5), loch=lambda U, V: np.abs(U) < B)
        self.m_band = R.mesh(band); self.m_feld = R.mesh(feld)
        E = 2400.0; gu = np.arange(snap(-E, self.x0, math.floor), snap(E, self.x0, math.ceil) + 1, D); gv = np.arange(snap(-E, self.y0, math.floor), snap(E, self.y0, math.ceil) + 1, D)
        U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; Z = F.h(X, Y); C = self.grund(U, V) * 0.985; P = np.stack([X, Y, Z], -1)
        k = ~(((U[:-1, :-1] + D / 2) > u0) & ((U[:-1, :-1] + D / 2) < u1) & ((V[:-1, :-1] + D / 2) > v0) & ((V[:-1, :-1] + D / 2) < v1))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        zr = float(Z.min()) - 6.0; W = 90000.0; a, b, c, d = gu[0] + self.x0, gu[-1] + self.x0, gv[0] + self.y0, gv[-1] + self.y0; col = tuple(SCHNEE * 0.95)
        g.quads([[(-W, -W, zr), (W, -W, zr), (W, c, zr), (-W, c, zr)], [(-W, d, zr), (W, d, zr), (W, W, zr), (-W, W, zr)], [(-W, c, zr), (a, c, zr), (a, d, zr), (-W, d, zr)], [(b, c, zr), (W, c, zr), (W, d, zr), (b, d, zr)]], col)
        self.m_um = R.mesh(g)

    def z(self, u, v):
        return float(self.F.h(self.x0 + u, self.y0 + v) + self.rel(np.array(u, float), np.array(v, float)) * self._rand(np.array(u, float), np.array(v, float)))
    def _pfad(self, fn, off, v0, v1, schritt):
        """Punkte im Abstand schritt entlang einer Grabenlinie (Versatz off quer): (u, v, Winkel der Laengsrichtung in rad)."""
        vv = np.arange(v0, v1, 0.05); uu = fn(vv) + off; s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))]); q = np.arange(0, s[-1], schritt)
        u, v = np.interp(q, s, uu), np.interp(q, s, vv); du = np.gradient(uu, vv); w = np.arctan2(1.0, np.interp(q, s, du)); return u, v, w

    def _ausbau(self, r):
        """Sandsaecke (mit Schneehaube), Laufroste, Stuetzpfosten, Drahtpfaehle."""
        R = self.R; g = Geo(); sack = []
        for k in range(4):
            b = Geo(); c = SACK * (0.88 + 0.08 * k); I.rbox(b, (-0.27, -0.155, 0.0), (0.27, 0.155, 0.17), c, 0.08); I.rbox(b, (-0.22, -0.115, 0.13), (0.22, 0.115, 0.20), SCHNEE * (0.97 + 0.01 * k), 0.033); sack.append(b)
        for fn, offs, v0, v1 in ((self.uc, (-1.42, -1.74), -150.0, 150.0), (self.ub, (1.45, 1.76), -120.0, 120.0)):
            for j, off in enumerate(offs):
                u, v, w = self._pfad(fn, off, v0 + 0.26 * j, v1, 0.535)
                for a, b_, c in zip(u, v, w):
                    if r.random() < 0.04: continue
                    zz = self.z(a, b_) - 0.03; I.add(g, sack[r.integers(4)], I.place(self.x0 + a, self.y0 + b_, zz, c + r.uniform(-0.12, 0.12)))
                    if j == 0 and r.random() < 0.22: I.add(g, sack[r.integers(4)], I.place(self.x0 + a + (0.16 if fn is self.uc else -0.16) * math.sin(c), self.y0 + b_, zz + 0.16, c + r.uniform(-0.3, 0.3)))
        rost = Geo(); rost.box((-0.62, -0.06, 0.0), (0.62, 0.06, 0.04), (0.36, 0.28, 0.20)); rost.box((-0.62, -0.03, 0.04), (0.62, 0.03, 0.05), tuple(SCHNEE * 0.92))
        u, v, w = self._pfad(self.uc, 0.32, -150.0, 150.0, 0.30)
        for a, b_, c in zip(u, v, w): I.add(g, rost, I.place(self.x0 + a, self.y0 + b_, self.z(a, b_) + 0.01, c + math.pi / 2))
        u, v, w = self._pfad(self.uc, 0.98, -150.0, 150.0, 1.9)                                                                                # Pfosten der Faschinen an der Rueckwand
        for a, b_, c in zip(u, v, w): zz = self.z(a + 0.4, b_); g.box((self.x0 + a - 0.05, self.y0 + b_ - 0.05, zz - 1.9), (self.x0 + a + 0.05, self.y0 + b_ + 0.05, zz + 0.08), HOLZ)
        dr = []
        for fn, sgn, v0, v1 in ((self.uc, -1, -200.0, 200.0), (self.ub, 1, -200.0, 200.0)):
            for off in (13.0, 16.0, 19.0):
                u, v, w = self._pfad(fn, sgn * off, v0 + off * 0.3, v1, 3.4); P = []; LU = []
                for a, b_ in zip(u, v):
                    a += r.uniform(-0.5, 0.5); b_ += r.uniform(-0.6, 0.6); zz = self.z(a, b_); h_ = r.uniform(0.95, 1.2); x, y = self.x0 + a, self.y0 + b_
                    lu = any(abs(b_ - c) < GASSE for c in GASSEN); LU.append(lu)                                  # Runde 10: Gassen im Draht (Nutzer 7:31: lief durch den Zaun)
                    if not lu: g.box((x - 0.045, y - 0.045, zz - 0.2), (x + 0.045, y + 0.045, zz + h_), HOLZ); g.box((x - 0.05, y - 0.05, zz + h_), (x + 0.05, y + 0.05, zz + h_ + 0.035), tuple(SCHNEE))
                    P.append((x, y, zz + h_ - 0.08))
                P = np.array(P); st = 0
                for i in range(len(P) + 1):
                    if i == len(P) or LU[i]:
                        if i - st >= 2:
                            S_ = P[st:i]; dr += [S_, S_ - (0, 0, 0.42)]
                            if off < 19: Q = S_.copy(); Q[1::2, 0] += sgn * 3.0; Q[1::2, 2] -= 0.5; dr.append(Q)
                        st = i + 1
        self.l_draht = R.lines(dr); self.m_ausbau = R.mesh(g)

    def _leute(self, r):
        """Posten auf dem Auftritt, Blick nach Westen; alle in EIN Netz gebacken (wirft Sonnenschatten)."""
        import lechfeld as LF, volk as VK                                                  # volk.landser = lechfeld.landser mit geschlossenem Muetzendeckel
        g = Geo(); typ = []; self.koepfe = []
        for k in range(6):
            arme = ((0.50, 0.17, 1.26), (0.50, -0.17, 1.26)) if k % 3 == 0 else (((0.50, 0.17, 1.26), None) if k % 3 == 1 else None)    # Unterarme auf der Brustwehr
            typ.append(VK.landser(None, rucksack=False, wenzl=(k == 0), nah=True, art=30 + k, bart="schnauz" if k in (2, 4) else None, h=(lambda hh: 1.68 if k == 0 else hh)(r.uniform(1.69, 1.80)), reach=arme, arms=((0.15, 0.3), (0.1, 0.2)), turn=r.uniform(-0.25, 0.25), nod=r.uniform(-0.05, 0.08), hair=tuple(c * r.uniform(0.7, 1.2) for c in (0.30, 0.22, 0.13))))
        gew = Geo(); I.limb(gew, (0.0, 0.0, 0.0), (1.02, 0.0, 0.0), 0.030, 0.022, (0.26, 0.17, 0.10), 8); I.limb(gew, (0.95, 0.0, 0.0), (1.25, 0.0, 0.0), 0.012, 0.012, (0.16, 0.16, 0.18), 6)
        self.wenzl = None; orte = []
        for v in np.arange(-64.0, 64.0, 0.25):
            p = ((v - 0.5) / 22.0) % 1.0
            if not ((0.03 < p < 0.33) or (0.53 < p < 0.83)): continue                                            # nur in den geraden Buchten
            if orte and v - orte[-1] < 1.45: continue
            if abs(v - 4.5) > 0.8 and (r.random() < 0.45 or (0.0 < v - 4.5 < 3.2)): continue
            orte.append(v)
        for n, v in enumerate(orte):
            u = float(self.uc(v)) - 0.56; zz = self.z(u, v); k = 0 if abs(v - 4.5) <= 0.8 and self.wenzl is None else 1 + int(r.integers(5)); w = math.pi + r.uniform(-0.2, 0.2) * (k > 0)
            I.add(g, typ[k], I.place(self.x0 + u, self.y0 + v, zz, w))
            if k == 0: self.wenzl = (self.x0 + u, self.y0 + v, zz + typ[0].Hd[2, 3] if hasattr(typ[0], "Hd") else zz + 1.6)
            self.koepfe.append((self.x0 + u - 0.14, self.y0 + v, zz + float(typ[k].Hd[2, 3]) + 0.06))
            if n % 3 == 1: I.add(g, gew, I.place(self.x0 + u - 0.30, self.y0 + v + 0.62, zz + 1.24, math.pi + 0.05) @ I.ry(-0.06))          # Gewehr auf der Brustwehr
        tom = []
        for k in range(3): tom.append(soldat(deutsch=False, h=r.uniform(1.70, 1.80), arms=((0.15, 0.3), (0.1, 0.2)), turn=r.uniform(-0.3, 0.3)))
        for v in np.arange(-70.0, 70.0, 6.5):
            vv = v + r.uniform(-2, 2); u = float(self.ub(vv)) + 0.45; I.add(g, tom[int(r.integers(3))], I.place(self.x0 + u, self.y0 + vv, self.z(u, vv) + 0.75, r.uniform(-0.3, 0.3)))
        self._leben(g, LF, r)
        self.m_leute = self.R.mesh(g)
        self.p_deutsch = (self.x0 + float(self.uc(-34.0)), self.y0 - 34.0, self.z(float(self.uc(-34.0)) - 2.0, -34.0) + 0.6); self.p_brit = (self.x0 + float(self.ub(-20.0)), self.y0 - 20.0, self.z(float(self.ub(-20.0)) + 2.2, -20.0) + 0.6)

    def _leben(self, g, LF, r):
        """Kleines Leben im Graben (ANGENOMMEN): Sitzender mit dampfendem Kochgeschirr auf dem Auftritt noerdlich von Wenzl, Essentraeger (16 Gangphasen) auf dem Laufrost,
        Kraehen vor dem Draht, Spaten/Leiter. Feste Teile kommen in das Netz der Posten (werfen Sonnenschatten)."""
        import leben as LB, volk as VK
        R = self.R; kessel = lambda: (lambda q: (q.revolve([(0.0, 0.0), (0.075, 0.0), (0.075, 0.13), (0.068, 0.13), (0.068, 0.012), (0.0, 0.012)], 12, (0.20, 0.21, 0.20)), q)[1])(Geo())
        v = 6.3; u = float(self.uc(v)) - 0.60; zt = self.z(u, v)                                               # Oberkante Auftritt
        f = VK.landser(None, rucksack=False, nah=True, art=41, bart="schnauz", h=1.74, sit=True, seat=0.46, legs_fwd=0.36, nod=0.42, lean=0.16, reach=((0.30, 0.07, 0.66), (0.33, -0.10, 0.74)))
        hl, hr_ = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); I.add(f, kessel(), I.tr(hl[0] + 0.02, hl[1] - 0.06, hl[2] - 0.10) @ I.sc(1.0, 0.62, 1.0)); I.limb(f, hr_, (hl[0] + 0.03, hl[1] - 0.06, hl[2] + 0.02), 0.006, 0.006, (0.55, 0.55, 0.57), 5)   # Loeffel aus der rechten Hand in das Geschirr
        M = I.place(self.x0 + u, self.y0 + v, zt - 0.46, 0.0); I.add(g, f, M); self.dampf_o = tuple(float(c) for c in (M @ np.array((hl[0] + 0.02, hl[1] - 0.06, hl[2] + 0.05, 1.0)))[:3])
        for (vv, off, hh) in ((2.3, 0.70, 1.05), (17.2, 0.72, 1.0)):                                            # Spaten an der Rueckwand
            a = float(self.uc(vv)); zz = self.z(a + 0.3, vv); x, y = self.x0 + a + off, self.y0 + vv; I.limb(g, (x - 0.14, y, zz), (x, y, zz + hh), 0.018, 0.018, (0.30, 0.21, 0.12), 6); g.box((x - 0.19, y - 0.09, zz), (x - 0.12, y + 0.09, zz + 0.24), (0.22, 0.22, 0.24))
        vv = 13.6; a = float(self.uc(vv)); zz = self.z(a + 0.3, vv); x, y = self.x0 + a + 0.72, self.y0 + vv                     # Leiter an der Rueckwand
        for dy in (-0.2, 0.2): I.limb(g, (x - 0.42, y + dy, zz), (x + 0.10, y + dy, zz + 2.15), 0.025, 0.025, HOLZ, 5)
        for k in range(6): q = 0.12 + 0.15 * k; I.limb(g, (x - 0.42 + 0.52 * q, y - 0.2, zz + 2.15 * q), (x - 0.42 + 0.52 * q, y + 0.2, zz + 2.15 * q), 0.018, 0.018, HOLZ, 4)
        # Essentraeger: geht auf dem Laufrost nach Norden hinter den Posten vorbei, in jeder Hand ein Kochgeschirr am Buegel
        self.m_traeger = []; self.tr_zy = I.zyklus(None, "walk", 1.76)
        for k in range(16):
            f = VK.landser(None, rucksack=False, nah=True, art=43, h=1.76, walk=k / 16.0, reach=((0.06, 0.27, 0.80), (0.06, -0.27, 0.80)), nod=0.08)
            for hd in f.hands: h_ = np.asarray(hd, float); I.limb(f, h_, (h_[0], h_[1], h_[2] - 0.10), 0.004, 0.004, (0.5, 0.5, 0.52), 4); I.add(f, kessel(), I.tr(h_[0], h_[1], h_[2] - 0.23) @ I.sc(1.0, 0.62, 1.0))
            self.m_traeger.append(R.mesh(f))
        vv = np.arange(-14.0, 30.0, 0.05); uu = self.uc(vv) + 0.38; k_ = np.ones(21) / 21.0; uu[10:-10] = np.convolve(uu, k_, "valid"); self.tr_u, self.tr_v = uu, vv; self.tr_s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))])
        self.tr_z = np.array([self.z(float(a), float(b)) for a, b in zip(uu[::10], vv[::10])]); self.tr_s0 = float(np.interp(1.0, vv, self.tr_s))
        def kraehe(v_, kopf, gang, amp, flug=None):
            """kopf 0..1 = Picken: der ganze Vogel kippt nach vorn, der Schnabel stoesst bis in den Schnee, der Schwanz hebt sich; flug = Fluegelschlag (rad) oder None."""
            q = Geo(); c = np.array((0.055, 0.055, 0.065)); b = Geo(); b.sphere((0, 0, 0), 0.11, c, 0.0, 7, 5); I.add(q, b, I.tr(0, 0, 0.22 - 0.02 * kopf) @ I.ry(-0.30 + 0.80 * kopf) @ I.sc(1.7, 0.95, 0.95))
            kp = np.array((0.17, 0, 0.36)) * (1 - kopf) + np.array((0.235, 0, 0.045)) * kopf; I.limb(q, (0.10, 0, 0.25 - 0.07 * kopf), kp, 0.06, 0.045, c, 5); q.sphere(kp, 0.052, c * 1.1, 0.0, 6, 4)
            sn = np.array((0.12, 0, -0.03)) * (1 - kopf) + np.array((0.075, 0, -0.085)) * kopf; I.limb(q, (kp[0] + 0.03, 0, kp[2] - 0.005), kp + sn, 0.020, 0.005, (0.10, 0.10, 0.11), 4)
            I.limb(q, (-0.15, 0, 0.24 + 0.05 * kopf), (-0.36, 0, 0.20 + 0.22 * kopf), 0.075, 0.035, c * 0.9, 5); a_ = 0.0 if gang is None else 0.5 * amp * math.sin(gang)
            if flug is None:
                for sd in (-1, 1): I.limb(q, (0.0, sd * 0.045, 0.15), (0.10 * a_ * sd, sd * 0.045, 0.012), 0.014, 0.012, (0.10, 0.10, 0.11), 4)
            else:
                h_ = math.sin(flug)
                for sd in (-1, 1):
                    w_ = Geo(); w_.sphere((0, 0, 0), 1.0, c * 0.85, 0.0, 8, 5); m0 = np.array((-0.02, sd * 0.07, 0.27)); m1 = np.array((-0.06, sd * 0.30, 0.27 + 0.20 * h_)); m2 = np.array((-0.12, sd * 0.52, 0.27 + 0.34 * h_ - 0.05))
                    for A_, B_ in ((m0, m1), (m1, m2)): I.limb(q, A_, B_, 0.075, 0.05, c * 0.85, 5); I.limb(q, A_ + (-0.10, 0, 0), B_ + (-0.10, 0, 0), 0.06, 0.04, c * 0.8, 5)
                    I.limb(q, (0.0, sd * 0.04, 0.16), (-0.10, sd * 0.04, 0.12), 0.012, 0.010, (0.10, 0.10, 0.11), 4)
            return q
        self.kr_o = [(self.x0 + float(self.uc(vv_)) - 9.0 - 1.8 * (i % 2), self.y0 + vv_) for i, vv_ in enumerate((-7.0, -4.0, -1.2, 10.5, 13.5))]
        self.h_kr = LB.Herde(R, kraehe, len(self.kr_o), np.random.default_rng(77), farben=1, tempo=0.5, schritt=0.20, T=(4.0, 9.0), streu=0.9, gr=(0.68, 0.80), kopf_geh=0.2, schau=0.3)
        self.m_krflug = [R.mesh(kraehe(0, 0.15, None, 0.0, flug=2 * math.pi * p / 6)) for p in range(6)]
        self.kr_t0 = (99.0, 2.4, 1.7, 7.1, 10.0)                                                          # wann die Kraehe kurz auffliegt: wenn der Essentraeger im Graben auf ihrer Hoehe vorbeikommt bzw. losgeht
        # Gefallene im Niemandsland (ANGENOMMEN: seit den Angriffen vom 18./19. Dezember unbestattet zwischen den Linien): nur verschneite Formen – ein Stiefel, ein Aermel, ein Gewehr schauen heraus; kein Blut
        for k, ((ox, oy), dx, dy, w_, farbe) in enumerate(zip((self.kr_o[2], self.kr_o[1], self.kr_o[3], self.kr_o[0]), (-0.55, 0.5, -0.4, 0.6), (0.35, -0.5, 0.5, 0.3), (0.5, 2.3, -0.7, 1.4), (KHAKI_, KHAKI_, FG_, KHAKI_))):
            x, y = ox + dx, oy + dy; zz = float(self.F.h(x, y)) + float(self.rel(np.array(x - self.x0), np.array(y - self.y0))); f = Geo(); sn_ = tuple(SCHNEE * 0.985)
            for (px_, py_, sx, sy, sz) in ((0.0, 0.0, 0.62, 0.30, 0.17), (0.50, 0.03, 0.42, 0.25, 0.13), (-0.52, -0.02, 0.36, 0.26, 0.15), (0.92, 0.06, 0.30, 0.19, 0.09)): s_ = Geo(); s_.sphere((0, 0, 0), 1.0, sn_, 0.0, 12, 6); I.add(f, s_, I.tr(px_, py_, 0.0) @ I.sc(sx, sy, sz))
            I.limb(f, (1.12, 0.07, 0.05), (1.30, 0.09, 0.07), 0.055, 0.05, (0.13, 0.10, 0.08), 6); I.limb(f, (1.30, 0.09, 0.05), (1.31, 0.09, 0.20), 0.05, 0.04, (0.13, 0.10, 0.08), 6)        # ein Stiefel
            I.limb(f, (-0.30, 0.24, 0.06), (-0.12, 0.52, 0.035), 0.055, 0.045, farbe, 6); f.sphere((-0.10, 0.56, 0.035), 0.038, tuple(np.array(I.SKIN) * 0.80), 0.0, 6, 4)                        # ein Aermel, die Hand
            I.limb(f, (-0.75, -0.50, 0.03), (0.35, -0.42, 0.05), 0.022, 0.018, (0.24, 0.16, 0.10), 5); I.limb(f, (0.30, -0.42, 0.05), (0.62, -0.40, 0.055), 0.011, 0.011, (0.15, 0.15, 0.17), 5)   # das Gewehr, halb im Schnee
            sm_ = Geo(); sm_.sphere((0, 0, 0), 1.0, sn_, 0.0, 8, 5); I.add(f, sm_, I.tr(-0.25, -0.47, 0.02) @ I.sc(0.30, 0.07, 0.035)); I.put(g, f, x, y, zz - 0.02, w_)
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.96, 0.96, 0.98), 0.0, 8, 6); self.m_hauch = R.mesh(d_)
    def traeger(self, t):
        """Essentraeger zur Zeit t (s seit Beginn der Tageinstellung): 1,05 m/s auf dem Laufrost, Schrittfolge aus dem Weg. -> (Netz, Matrix, (x, y))"""
        w = self.tr_s0 + 1.05 * t; v = float(np.interp(w, self.tr_s, self.tr_v)); u = float(np.interp(w, self.tr_s, self.tr_u)); v2 = float(np.interp(w + 0.5, self.tr_s, self.tr_v)); u2 = float(np.interp(w + 0.5, self.tr_s, self.tr_u)); v1 = float(np.interp(w - 0.5, self.tr_s, self.tr_v)); u1 = float(np.interp(w - 0.5, self.tr_s, self.tr_u))
        z = float(np.interp(v, self.tr_v[::10], self.tr_z)) + 0.06; return self.m_traeger[int(w / self.tr_zy * 16) % 16], I.place(self.x0 + u, self.y0 + v, z, math.atan2(v2 - v1, u2 - u1)), (u, v)
    def leben(self, cam, t):
        R = self.R; m, M, _ = self.traeger(t); R.draw(m, M)
        for i in range(self.h_kr.n):
            x, y, w, mk = self.h_kr.stand(i, t + 40.0, lambda i_, tt, o=self.kr_o[i]: o); gr = self.h_kr.gr[i]; st = self.h_kr.steh[0]; dz = 0.0
            if mk is st[-1]:                                                                    # am Fleck: picken – schauen, schnell hinab, zupfen, wieder hoch
                T_ = 1.25 + 0.22 * (i % 3); u = ((t + 1.7 * i) / T_) % 1.0
                k = 0.0 if u < 0.40 else ((u - 0.40) / 0.12 if u < 0.52 else (1.0 - 0.22 * abs(math.sin((u - 0.52) / 0.24 * 2 * math.pi)) if u < 0.76 else 1.0 - (u - 0.76) / 0.20))
                mk = st[int(round(min(1.0, max(0.0, k)) * (len(st) - 1)))]
            p = (t - self.kr_t0[i]) / 2.6
            if 0.0 < p < 1.0:                                                                   # kurz auffliegen und ein Stueck weiter wieder landen (Hin und Zurueck, damit nichts springt)
                s_ = math.sin(math.pi * p); dz = 1.5 * s_ ** 0.8; x -= 1.6 * s_; y += 0.7 * math.sin(2 * math.pi * p); mk = self.m_krflug[int(t * 7.0 * 6) % 6]
            R.draw(mk, I.place(x, y, float(self.F.h(x, y)) + self.rel(np.array(x - self.x0), np.array(y - self.y0)) + dz, w) @ I.sc(gr, gr, gr))
        if cam.dist < 60.0:
            a0 = 1.0 - float(np.clip((cam.dist - 30.0) / 30.0, 0, 1))
            for i, (x, y, z) in enumerate(self.koepfe):                                                         # Atem in der Frostluft: alle paar Sekunden eine kleine Wolke vor dem Mund
                u = ((t + 40.0) / (3.6 + 0.5 * (i % 3)) + i * 0.37) % 1.0
                if u < 0.55: q = u / 0.55; R.draw(self.m_hauch, I.place(x - 0.10 - 0.32 * q, y + 0.05 * math.sin(i) * q, z + 0.10 * q, 0.0, 0.035 + 0.10 * q), alpha=0.22 * a0 * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
            d = self.dampf_o
            for j in range(5):
                u = (t * 0.28 + j / 5.0) % 1.0; R.draw(self.m_hauch, I.place(d[0] + 0.05 * math.sin(t * 0.8 + j * 2.0) * u, d[1] + 0.03 * math.cos(t * 0.6 + j) * u, d[2] + 0.55 * u, 0.0, 0.03 + 0.09 * u), alpha=0.20 * a0 * min(1.0, u * 6) * (1 - u) ** 1.3, lit=0.0, emis=0.9, depth_write=False)

    def _feld(self, r):
        """Kahle Baeume und Stuempfe, zerschossenes Gehoeft zwischen den Linien (Annahme)."""
        g = Geo(); rinde = (0.20, 0.16, 0.13)
        def baum(x, y, z, s, seed):
            q = np.random.default_rng(seed); h_ = q.uniform(3.2, 5.0) * s; I.limb(g, (x, y, z - 0.3), (x + q.uniform(-0.2, 0.2), y + q.uniform(-0.2, 0.2), z + h_), 0.17 * s, 0.10 * s, rinde, 8)
            na = int(q.integers(7, 11)); a0_ = q.uniform(0, 6.283)                                   # Runde 12 (Nutzer 6:44: Baum aus vier Staeben): mehr Hauptaeste, gleichmaessig rundum, gebogen, je 3 Zweige mit Reisig
            for i_ in range(na):
                a = a0_ + 6.283 * i_ / na + q.uniform(-0.35, 0.35); l_ = q.uniform(1.2, 2.5) * s; f_ = q.uniform(0.45, 0.98); z1 = z + h_ * f_; st_ = q.uniform(0.55, 0.95) * (1.15 - 0.4 * f_)   # oben steiler, unten flacher
                m_ = (x + math.cos(a) * l_ * 0.45, y + math.sin(a) * l_ * 0.45, z1 + l_ * 0.45 * st_ + 0.10 * s); e = (x + math.cos(a) * l_ * 0.85, y + math.sin(a) * l_ * 0.85, z1 + l_ * 0.85 * st_ + 0.25 * s)
                I.limb(g, (x, y, z1), m_, 0.075 * s, 0.055 * s, rinde, 6); I.limb(g, m_, e, 0.055 * s, 0.032 * s, rinde, 6)
                for j_ in range(3):
                    p_ = m_ if j_ == 0 else e; a2 = a + q.uniform(-1.0, 1.0); l2 = l_ * q.uniform(0.35, 0.6); e2 = (p_[0] + math.cos(a2) * l2 * 0.7, p_[1] + math.sin(a2) * l2 * 0.7, p_[2] + l2 * 0.75)
                    I.limb(g, p_, e2, 0.034 * s, 0.024 * s, rinde, 5)                                   # Runde 12: keine feineren Reiser (Flimmern in der Ferne)
        n = 0
        while n < 150:
            u, v = (r.uniform(-self.ab - 70, 70), r.uniform(-200, 200)) if n < 30 else ((r.uniform(25, 520), r.uniform(-520, 420)) if n < 80 else (r.uniform(-self.ab - 520, -self.ab - 25), r.uniform(-520, 420)))
            if abs(u - float(self.uc(v))) < 7 or abs(u - float(self.ub(v))) < 7 or any((u - a) ** 2 + (v - c) ** 2 < (w + 2) ** 2 for a, c, w in self.krater): continue
            z = self.z(u, v); n += 1
            if n % 4 == 0: I.limb(g, (self.x0 + u, self.y0 + v, z - 0.2), (self.x0 + u + 0.1, self.y0 + v, z + r.uniform(0.6, 1.5)), 0.17, 0.14, rinde, 8)       # abgeschossener Stumpf
            else: baum(self.x0 + u, self.y0 + v, z, r.uniform(0.8, 1.35), 100 + n)
        zie = (0.40, 0.31, 0.27); sn = tuple(SCHNEE)
        for hof, (du, dv) in enumerate(((-self.ab * 0.52, 62.0), (150.0, -150.0), (210.0, -40.0), (120.0, -330.0), (300.0, -230.0), (260.0, 120.0), (-self.ab - 110.0, -90.0), (-self.ab - 190.0, 40.0), (-self.ab - 260.0, -200.0), (-self.ab - 150.0, -330.0))):
            ax, ay = self.x0 + du, self.y0 + dv; z = float(self.F.h(ax, ay))
            if hof == 0: self.hof = (ax, ay, z + 4.0)
            gk_ = g; g = Geo()                                                                            # Runde 9b: altes Wuerfelgehoeft nur noch fuer die Zufallsfolge bauen (abgenommene Bilder bleiben gleich), gezeichnet wird ruine()
            def wand(x0_, y0_, x1_, y1_, hs):
                n_ = len(hs)
                for i, h_ in enumerate(hs):
                    a = i / n_; b = (i + 1) / n_; p0 = (ax + x0_ + (x1_ - x0_) * a, ay + y0_ + (y1_ - y0_) * a); p1 = (ax + x0_ + (x1_ - x0_) * b, ay + y0_ + (y1_ - y0_) * b); d = 0.22
                    c0 = (min(p0[0], p1[0]) - d, min(p0[1], p1[1]) - d, z - 0.4); c1 = (max(p0[0], p1[0]) + d, max(p0[1], p1[1]) + d, z + h_); g.box(c0, c1, tuple(np.array(zie) * r.uniform(0.9, 1.08))); g.box((c0[0] - 0.03, c0[1] - 0.03, z + h_), (c1[0] + 0.03, c1[1] + 0.03, z + h_ + 0.07), sn)
            wand(-6, -4.5, 6, -4.5, (3.0, 3.2, 2.1, 1.2, 2.6, 3.1, 1.6, 0.8)); wand(-6, -4.5, -6, 4.5, (3.0, 4.4, 5.6, 4.6, 3.2, 1.4)); wand(6, -4.5, 6, 1.5, (0.8, 1.9, 1.1, 0.5)); wand(-6, 4.5, 1.0, 4.5, (1.4, 2.4, 1.0, 0.6))
            for k in range(4): I.limb(g, (ax - 5.6, ay - 3.5 + 2.2 * k, z + 3.0), (ax - 1.2 + r.uniform(-1, 1), ay - 3.5 + 2.2 * k + r.uniform(-0.5, 0.5), z + 0.3), 0.07, 0.07, (0.18, 0.14, 0.11), 6)   # heruntergebrochene Sparren
            g = gk_; ruine(g, ax, ay, z, np.random.default_rng(620 + hof))
        # Tiefe im Bild (Annahme, sinnbildlich): Pappelreihe an einer Strasse hinter der britischen Linie, Hecken zwischen den Feldern, ein zerschossenes Dorf mit Kirchturmstumpf
        for i in range(46):
            v = -330.0 + i * 15.0 + r.uniform(-2, 2); u = -self.ab - 150.0 + 0.18 * v + r.uniform(-1.5, 1.5); x, y = self.x0 + u, self.y0 + v; z = float(self.F.h(x, y)); h_ = r.uniform(9, 14) * (0.45 if i % 7 == 3 else 1.0)
            I.limb(g, (x, y, z - 0.3), (x, y, z + h_), 0.24, 0.06, rinde, 6)
            for k in range(24):                                                                       # Runde 9b: dichte Besenkrone (vorher 9 kurze Aeste – aus der Ferne wie ein Windrad); Aeste steil nach oben, unten kuerzer, oben laenger
                a = r.uniform(0, 6.283); f_ = r.uniform(0.22, 0.97); z1 = z + h_ * f_; l_ = (1.2 + 2.6 * f_) * r.uniform(0.8, 1.15); w_ = 0.35 + 0.9 * (1 - abs(f_ - 0.55) * 1.4)
                I.limb(g, (x, y, z1), (x + math.cos(a) * w_, y + math.sin(a) * w_, z1 + l_), 0.075, 0.022, rinde, 4)
        for (u0, v0, u1, v1) in ((-self.ab * 0.5 - 30, -160, -self.ab * 0.5 + 20, -40), (-self.ab - 60, -120, -self.ab - 20, 90), (-self.ab - 330, 30, -self.ab - 120, 150), (40, 60, 130, 200), (-self.ab * 0.35, 80, -self.ab * 0.7, 190)):
            n_ = int(math.hypot(u1 - u0, v1 - v0) / 1.3); strang = []
            for i in range(n_):
                if r.random() < 0.22:                                                                                                               # Luecken: zerschossen
                    if not HECKE_ALT and strang: hecke(g, strang, sn, richtung=(u1 - u0, v1 - v0))
                    strang = []; continue
                a = i / n_; x, y = self.x0 + u0 + (u1 - u0) * a + r.uniform(-0.3, 0.3), self.y0 + v0 + (v1 - v0) * a + r.uniform(-0.3, 0.3); z = float(self.F.h(x, y)); rr = r.uniform(0.6, 1.0)
                fb = r.uniform(0.85, 1.15)                                                                                                          # (Zufallsfolge wie bisher)
                if HECKE_ALT: g.sphere((x, y, z + rr * 0.6), rr, tuple(np.array((0.20, 0.18, 0.15)) * fb), 0.0, 14, 9); g.sphere((x, y, z + rr * 1.15), rr * 0.72, sn, 0.0, 14, 8)
                else: strang.append((x, y, z, rr))
            if not HECKE_ALT and strang: hecke(g, strang, sn, richtung=(u1 - u0, v1 - v0))
        dx, dy = self.x0 - self.ab - 420.0, self.y0 - 60.0; dz = float(self.F.h(dx, dy))
        for i in range(26):
            hx, hy = dx + r.uniform(-90, 90), dy + r.uniform(-140, 140); hz = float(self.F.h(hx, hy)); w_, d_, h_ = r.uniform(5, 9), r.uniform(6, 11), r.uniform(2.5, 6.0); c_ = tuple(np.array(zie) * r.uniform(0.85, 1.1))
            g.box((hx - w_ / 2, hy - d_ / 2, hz - 0.4), (hx + w_ / 2, hy + d_ / 2, hz + h_ * 0.55), c_); g.box((hx - w_ / 2, hy - d_ / 2, hz + h_ * 0.55), (hx - w_ / 2 + 0.5, hy + d_ * r.uniform(-0.2, 0.5), hz + h_), c_); g.box((hx - w_ / 2 - 0.1, hy - d_ / 2 - 0.1, hz + h_ * 0.55), (hx + w_ / 2 + 0.1, hy + d_ / 2 + 0.1, hz + h_ * 0.55 + 0.12), sn)
        g.box((dx - 4, dy - 4, dz - 0.4), (dx + 4, dy + 4, dz + 17.0), zie); g.box((dx - 4, dy - 4, dz + 17.0), (dx - 0.5, dy + 1.0, dz + 23.0), zie); g.box((dx - 4.1, dy - 4.1, dz + 17.0), (dx + 4.1, dy + 4.1, dz + 17.15), sn); g.box((dx - 4, dy + 4, dz - 0.4), (dx + 22, dy + 14, dz + 6.0), zie); g.box((dx - 4.1, dy + 3.9, dz + 6.0), (dx + 22.1, dy + 14.1, dz + 6.15), sn)
        if drei.LOOK:                                                                                 # Runde 9 (Nutzer: Naturdetails im Schnee): ANNAHME, sinnbildlich fuer flandrisches Ackerland – Ackerfurchen unter dem Schnee,
            q = np.random.default_rng(2612); frei = lambda u, v, rad=1.0: abs(u - float(self.uc(v))) > 9 and abs(u - float(self.ub(v))) > 9 and not any((u - a_) ** 2 + (v - c_) ** 2 < (w_ + rad + 1.5) ** 2 for a_, c_, w_ in self.krater)   # ein zugefrorener Graben mit Schilf und Kopfweiden
            sn1 = tuple(SCHNEE * 1.0); sn2 = tuple(SCHNEE * np.array((0.975, 0.982, 0.995))); Q1 = []; Q2 = []; wk_ = 0.30; cw, sw = math.cos(wk_), math.sin(wk_)
            for i in range(-29, 30):                                                                  # Furchen: flache Schneerippen (1,2 m breit, gut 2 cm hoch – flacher seit Runde 9b, sonst zeichnet die tiefe Sonne harte blaue Streifen wie Fahrbahnen) im Abstand von 2,6 m, in Feldstuecken, schraeg zur Front; die tiefe Sonne zeichnet sie
                for j in range(-44, 45):
                    a0, a1 = j * 4.0, j * 4.0 + 4.0; b0 = i * 2.6 + 0.25 * math.sin(j * 0.31 + i)
                    P = [(-self.ab * 0.5 + b0 * cw - a_ * sw, b0 * sw + a_ * cw) for a_ in (a0, a1)]
                    if not all(-self.ab + 12 < u < -11 and abs(v) < 185 and frei(u, v) and math.sin(u * 0.045 + 1.0) * math.sin(v * 0.038 + 0.4) > -0.25 for u, v in P): continue
                    (u0, v0), (u1, v1) = P; z0, z1 = self.z(u0, v0), self.z(u1, v1); nx, ny = cw * 0.6, sw * 0.6; X0, Y0, X1, Y1 = self.x0 + u0, self.y0 + v0, self.x0 + u1, self.y0 + v1
                    Q1.append([(X0 - nx, Y0 - ny, z0 + 0.012), (X1 - nx, Y1 - ny, z1 + 0.012), (X1, Y1, z1 + 0.034), (X0, Y0, z0 + 0.034)]); Q2.append([(X0, Y0, z0 + 0.034), (X1, Y1, z1 + 0.034), (X1 + nx, Y1 + ny, z1 + 0.012), (X0 + nx, Y0 + ny, z0 + 0.012)])
            if self.furchen: g.quads(Q1, sn1); g.quads(Q2, sn2)                                                     # Zufallsfolge bleibt gleich, nur das Zeichnen entfaellt
            eis = (0.50, 0.58, 0.68); schilf = (0.60, 0.52, 0.33); weide = (0.24, 0.19, 0.15); pv = None; kw = 0
            for k in range(-62, 63):                                                                  # Graben: Eisband (1,8 m), Schilfbueschel an beiden Ufern, alle ~24 m eine Kopfweide mit Schneehaube
                v = k * 2.6; u = -self.ab * 0.36 + 9.0 * math.sin(v * 0.021) + 3.0 * math.sin(v * 0.07 + 1.0); ok_ = frei(u, v, 2.0) and abs(v) < 165; z_ = self.z(u, v) if ok_ else 0.0
                if ok_ and pv is not None:
                    (u_, v_, zz) = pv; g.quads([[(self.x0 + u_ - 0.9, self.y0 + v_, zz + 0.035), (self.x0 + u_ + 0.9, self.y0 + v_, zz + 0.035), (self.x0 + u + 0.9, self.y0 + v, z_ + 0.035), (self.x0 + u - 0.9, self.y0 + v, z_ + 0.035)]], tuple(np.array(eis) * q.uniform(0.94, 1.05)))
                    for sd in (-1, 1):
                        for _ in range(2):
                            xs, ys = self.x0 + u + sd * q.uniform(1.0, 1.7), self.y0 + v - q.uniform(0, 2.6); hh = q.uniform(0.7, 1.25)
                            for b_ in range(3): a_ = q.uniform(0, 6.283); I.limb(g, (xs, ys, z_ - 0.05), (xs + math.cos(a_) * 0.28, ys + math.sin(a_) * 0.28, z_ + hh * q.uniform(0.8, 1.0)), 0.07, 0.025, tuple(np.array(schilf) * q.uniform(0.85, 1.1)), 4)
                    kw += 1
                    if kw % 9 == 4:
                        xs, ys = self.x0 + u - 2.6, self.y0 + v; hs = q.uniform(1.7, 2.2); I.limb(g, (xs, ys, z_ - 0.3), (xs + q.uniform(-0.15, 0.15), ys, z_ + hs), 0.26, 0.30, weide, 8); kopfweide(g, (xs, ys, z_ + hs + 0.14), weide)
                        for b_ in range(11): a_ = b_ * 0.571 + q.uniform(-0.2, 0.2); l_ = q.uniform(1.3, 2.1); I.limb(g, (xs, ys, z_ + hs + 0.1), (xs + math.cos(a_) * l_ * 0.55, ys + math.sin(a_) * l_ * 0.55, z_ + hs + l_), 0.045, 0.02, weide, 4)
                pv = (u, v, z_) if ok_ else None
        self.m_feld2 = self.R.mesh(g)
        import heimat; wk = heimat.wolken(31, n=26, grau=0.15, dicht=1.5); self.m_wolken = self.R.mesh(wk)

    # ------------------------------------------------------------------------------------------- Licht und Bild
    def licht(self):
        """Frostklarer Spaetnachmittag: die Sonne steht tief im Westsuedwesten ueber dem Niemandsland (die Posten schauen ins Licht), warmer Dunst."""
        self.R.env = dict(sunDir=SONNE, sunCol=(1.45, 1.05, 0.70), skyCol=(0.50, 0.57, 0.74), gndCol=(0.42, 0.42, 0.47), fogCol=(0.93, 0.85, 0.79), zenith=(0.44, 0.56, 0.78), stars=0.0); self.R.lights = []
    def schatten(self):
        self.R.sonne([self.m_band, self.m_feld, self.m_ausbau, self.m_leute, self.m_feld2], center=(self.x0 - self.ab / 2, self.y0, self.F.z0), radius=300.0, soft=0.5)
    def bild(self, cam, t=None):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.9 / max(cam.dist * 9.0, 260.0))
        e = np.array(cam.eye, float); D = 0.8 * cam.far; p = e + np.array(SONNE) * D                                           # Sonnenscheibe mit Hof im Dunst (ohne Nebel, ohne Tiefe)
        for rad, al, em in [(900.0 * 0.945 ** k, 0.012 + 0.0012 * k, 1.0 + 0.02 * k) for k in range(44)] + [(70.0, 1.0, 3.4)]:                # weicher Hof aus vielen duennen Schalen
            R.draw(self.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad * D / 6000.0), alpha=al, emis=em, lit=0.0, depth_write=False)
        R.draw(self.m_wolken, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.55, lit=0.0, tint=(1.0, 0.90, 0.80, 0.6), depth_write=False)
        R.draw(self.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum); R.draw(self.m_feld); R.draw(self.m_band); R.draw(self.m_ausbau); R.draw(self.m_leute); R.draw(self.m_feld2)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))                                     # duenner Draht flimmert aus der Ferne: ausblenden
        if a > 0.01: R.line(self.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
        if t is not None: self.leben(cam, t)
