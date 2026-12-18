"""Schauplaetze der Bahnfahrt an die Front (21.–23. Oktober 1914), alle SCHEMATISCH (siehe quellen/annahmen-modell.md):
Lechfeld (Strickausgabe), Gueterbahnhof bei Nacht, Rhein bei Ruedesheim mit dem Niederwalddenkmal, Strecke vor Aachen (Gegenzug mit
britischen Gefangenen), Belgien bei Nacht (gesprengte Bruecke, Lokwrack, Graeber), Loewen (ausgebrannte Bibliothek), Lille (Hof der Boerse).
Jeder Platz liegt um den Ursprung – die Plaetze werden nie zusammen gezeichnet. Der Zug faehrt immer nach Westen (-x); gesehen wird meist
von Sueden, also faehrt er im Bild von rechts nach links – wie auf der Karte.
boden/kamm/wolken/schrift/gedreht sind aus heimat.py uebernommen (dort wird gleichzeitig gearbeitet; hier bleibt der Stand fest)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, innen as I, front
from drei import Geo

GRUEN = (0.22, 0.30, 0.20); HANF = (0.82, 0.70, 0.44); HOLZ = (0.36, 0.26, 0.16); RUSS = (0.07, 0.075, 0.08); SCHOTTER = (0.36, 0.33, 0.30)

# ------------------------------------------------------------------------------------------------ Baukasten (aus heimat.py)
def schrift(g, text, hoehe, o, u, v, col, emi=0.0, font="LiberationSerif-Italic.ttf", mitte=True):
    """Schrift als Flaeche: Zeilenlaeufe eines Schriftbilds -> schmale Vierecke. o = Ursprung (Mitte unten), u/v = Einheitsvektoren (u x v zeigt zum Betrachter)."""
    f = drei.font(font, 64 / drei.QS); w = int(f.getlength(text)) + 8; im = Image.new("L", (w, 90), 0); ImageDraw.Draw(im).text((4, 4), text, font=f, fill=255)
    A = np.asarray(im) > 110; k = hoehe / 64.0; o = np.asarray(o, float); u = np.asarray(u, float); v = np.asarray(v, float); Q = []
    if mitte: o = o - u * w * k / 2
    for y in range(0, 90, 2):
        z = A[y] | A[min(89, y + 1)]; d = np.diff(np.concatenate([[0], z.astype(np.int8), [0]])); a = np.where(d == 1)[0]; b = np.where(d == -1)[0]
        for x0, x1 in zip(a, b):
            y0, y1 = (88 - y) * k, (90 - y) * k; Q.append([o + u * x0 * k + v * y0, o + u * x1 * k + v * y0, o + u * x1 * k + v * y1, o + u * x0 * k + v * y1])
    if Q: g.quads(Q, col, emi)
    return w * k

def gedreht(f, ang):
    g = Geo(); I.add(g, f, I.rz(ang)); return g

def boden(g, x0, y0, x1, y1, col, zelle=4.0, z=0.0, streu=0.04, col2=None, col3=None, hoehe=None):
    """Ebene Flaeche mit weich wechselnder Farbe (ortsfestes Rauschen). hoehe(XX, YY) -> z-Feld (sonst eben auf z)."""
    st = min(zelle, max(1.0, (x1 - x0) / 280.0, (y1 - y0) / 280.0)) if zelle <= 5 else zelle / 2.5
    X = np.linspace(x0, x1, max(2, int(round((x1 - x0) / st)) + 1)); Y = np.linspace(y0, y1, max(2, int(round((y1 - y0) / st)) + 1)); XX, YY = np.meshgrid(X, Y); col = np.asarray(col, float)
    a = front._rausch(XX, YY, 38.0, 11); b = front._rausch(XX + 500, YY - 200, 7.0, 12); c = front._rausch(XX - 300, YY + 900, 1.9, 13)
    C = col[None, None, :] * (1.0 + streu * 3.2 * (a - 0.5) + streu * 2.2 * (b - 0.5) + streu * 1.6 * (c - 0.5))[..., None]
    if col2 is not None: m = np.clip((front._rausch(XX + 77, YY + 31, 55.0, 14) - 0.48) * 5.0, 0, 1)[..., None]; C = C * (1 - m) + np.asarray(col2, float) * (0.9 + 0.2 * b)[..., None] * m
    if col3 is not None: m = np.clip((front._rausch(XX - 410, YY + 260, 140.0, 15) - 0.55) * 4.0, 0, 1)[..., None]; C = C * (1 - m) + np.asarray(col3, float) * (0.9 + 0.2 * b)[..., None] * m
    ZZ = np.full_like(XX, z) if hoehe is None else hoehe(XX, YY)
    P = np.stack([XX, YY, ZZ], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))

def kamm(g, c, R_, az0, az1, hoehe, col, n=160, fuss=-8.0, col_oben=None):
    """Kulisse am Horizont: Band im Abstand R_ um c von Azimut az0 bis az1 (Grad), Oberkante hoehe(az); beidseitig. Ohne Licht/Nebel zeichnen."""
    A = np.radians(np.linspace(az0, az1, n)); H_ = np.array([hoehe(math.degrees(a)) for a in A]); col = np.asarray(col, float); co = col if col_oben is None else np.asarray(col_oben, float)
    P0 = np.stack([c[0] + np.sin(A) * R_, c[1] + np.cos(A) * R_, np.full(n, fuss)], 1); P1 = P0.copy(); P1[:, 2] = H_
    T = []; C = []
    for i in range(n - 1):
        for tri in ([P0[i], P0[i + 1], P1[i + 1]], [P0[i], P1[i + 1], P1[i]], [P0[i + 1], P0[i], P1[i + 1]], [P1[i + 1], P0[i], P1[i]]):
            T.append(tri); C.append([co if p[2] > fuss + 1 else col for p in tri])
    g.tris(np.array(T), np.array(C))

def wolken(seed, n=44, grau=0.0, dicht=1.0, farbe=(0.97, 0.97, 0.99)):
    if drei.LOOK: g = Geo(); g.tris([[(0, 0, -9.0), (1e-4, 0, -9.0), (0, 1e-4, -9.0)]], (0, 0, 0)); return g      # Runde 7: die Wolken malt der Himmel selbst (weich); das Netz bleibt als unsichtbarer Platzhalter
    """Wolkenfeld auf einer Einheitskuppel (mit der Kamera mitfuehren, ohne Licht/Nebel/Tiefe zeichnen)."""
    r = np.random.default_rng(seed); g = Geo(); w = np.array(farbe) * (1 - 0.45 * grau)
    for i in range(n):
        az = r.uniform(0, 2 * math.pi); el = math.radians(r.uniform(5, 38)); d = math.cos(el); c = np.array((math.sin(az) * d, math.cos(az) * d, math.sin(el))); t_ = np.array((math.cos(az), -math.sin(az), 0.0)); gr = r.uniform(0.045, 0.11) * dicht
        for k in range(int(r.integers(5, 10))):
            o = c + t_ * r.uniform(-1.6, 1.6) * gr + np.array((0, 0, r.uniform(-0.12, 0.25) * gr)); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, w * r.uniform(0.9, 1.0), 0.0, 10, 6)
            I.add(g, s_, I.tr(*o) @ I.rz(-az) @ I.sc(gr * r.uniform(0.7, 1.3), gr * 0.6, gr * r.uniform(0.28, 0.5)))
    return g

def sold(**kw):
    """front.soldat; die Spielart des Gesichts (art) waehlt front selbst reihum."""
    kw.pop("art", None); return front.soldat(**kw)

def rausch1(a, zelle, seed):
    return float(front._rausch(np.array(float(a)), np.array(0.0), zelle, seed))

# ------------------------------------------------------------------------------------------------ eigene Bauteile
def welt(M, p):
    return tuple((np.asarray(M) @ np.array([p[0], p[1], p[2], 1.0]))[:3])

def seil(g, P, r=0.012, col=HANF, emi=0.0):
    for a, b in zip(P[:-1], P[1:]): I.limb(g, a, b, r, r, col, 6, emi)

def schlinge(g, p, r=0.13, lang=0.26, col=HANF, emi=0.0, dick=0.013):
    """Strick mit fertiger Schlinge, haengt von p senkrecht herab; die Schlinge steht in der x–z-Ebene (von Sueden/Norden gesehen offen)."""
    x, y, z = p; seil(g, [(x, y, z), (x, y, z - lang)], dick, col, emi); I.limb(g, (x, y, z - lang), (x, y, z - lang - 0.11), dick * 2.3, dick * 2.3, col, 8, emi)
    c = (x, y, z - lang - 0.11 - r); A = np.linspace(-math.pi / 2, 1.5 * math.pi, 19); seil(g, [(c[0] + math.cos(a) * r * 0.82, y, c[2] - math.sin(a) * r) for a in A], dick, col, emi)
    return c

def ring(g, c, R_, r, col, emi=0.0):
    g.revolve([(R_ + r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)], 18, col, emi, c)

def tornister(f, s=1.0):
    """Tornister mit Mantelrolle auf den Ruecken einer stehenden Figur (Blick +x)."""
    ge = Geo(); ge.box((-0.30, -0.17, 1.02), (-0.14, 0.17, 1.40), (0.36, 0.28, 0.18)); ge.box((-0.33, -0.20, 1.40), (-0.14, 0.20, 1.49), (0.40, 0.40, 0.36)); I.add(f, ge, np.eye(4)); return f

def gewehr(g, M):
    s_ = Geo(); s_.box((-0.62, -0.025, -0.03), (0.0, 0.025, 0.05), (0.30, 0.19, 0.11)); s_.box((-0.2, -0.02, 0.0), (0.62, 0.02, 0.045), (0.32, 0.21, 0.12)); s_.box((0.05, -0.011, 0.045), (0.64, 0.011, 0.068), (0.10, 0.10, 0.11)); I.add(g, s_, M)

def baum(g, x, y, r, z=0.0, h=None, col=(0.34, 0.33, 0.15), kahl=False):
    h = h or r * 1.3
    if drei.LOOK and not kahl:
        import natur; natur.baum(np.random.default_rng(int(abs(x * 131.0 + y * 71.0) * 10) % 2147483647), h, r * 1.05, (tuple(np.asarray(col, float) * 1.12),), 1 if r > 2.0 else 0, g=g, x=x, y=y, z=z); return
    I.limb(g, (x, y, z), (x, y, z + h), 0.09 * r, 0.06 * r, (0.25, 0.19, 0.13), 8)
    if kahl:
        for k in range(5): a = k * 2.4 + x; I.limb(g, (x, y, z + h * (0.7 + 0.06 * k)), (x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7, z + h + r * (0.5 + 0.2 * k)), 0.03 * r, 0.012 * r, (0.25, 0.19, 0.13), 5)
    else: g.sphere((x, y, z + h + r * 0.6), r, col, 0.0, 10, 7)

def _kugel(g, c, rr, col, saat, stamm=False):
    """Runde 7c: Baumkrone in der Ferne – unter dem neuen Look ein knolliger Ballen mit Farbverlauf (natur.ballen) statt einer glatten Kugel."""
    if not drei.LOOK: g.sphere(c, rr, col, 0.0, 8, 6); return
    import natur; rg = np.random.default_rng(int(abs(saat) * 10) % 2147483647)
    if stamm: I.limb(g, (c[0], c[1], c[2] - rr * 0.9), (c[0], c[1], c[2] - rr * 0.2), 0.10 * rr, 0.07 * rr, natur.RINDE if hasattr(natur, "RINDE") else (0.25, 0.19, 0.13), 6)
    natur.ballen(g, np.asarray(c, float), rr, tuple(np.asarray(col, float) * 1.12), rg, 12, 8, 0.30, 0.92, 1.0)

def pappel(g, x, y, h, col=(0.10, 0.13, 0.09)):
    if drei.LOOK:
        import natur; natur.pappel(np.random.default_rng(int(abs(x * 131.0 + y * 71.0) * 10) % 2147483647), h, tuple(np.asarray(col, float) * np.array((0.92, 1.04, 1.0))), 1, g=g, x=x, y=y); return
    I.limb(g, (x, y, 0), (x, y, h * 0.3), 0.18, 0.14, (0.12, 0.10, 0.08), 6); g.revolve([(0.02, h * 0.2), (h * 0.085, h * 0.42), (h * 0.07, h * 0.75), (0.02, h)], 8, col, 0.0, (x, y, 0))

KAMIN_SAMMEL = None                                                              # Liste: haus() traegt hier die Kaminkoepfe ein (fuer Kaminrauch)
def kaminrauch(R, m, K, t, wind=(1.0, 0.25), hell=0.80, jeder=2):
    """Runde 7c: duenner Rauch aus jedem zweiten Kamin – fuenf Ballen je Kamin steigen, treiben mit dem Wind, wachsen und vergehen. Reine Funktion der Zeit."""
    for i, p in enumerate(K):
        if i % jeder: continue
        for k in range(5):
            u = (t * 0.085 + k / 5.0 + _los(i, 7)) % 1.0; a = 0.30 * (1 - u) ** 1.4 * min(1.0, u * 9.0)
            R.draw(m, I.place(p[0] + wind[0] * 7.0 * u * u + 0.5 * math.sin(t * 0.4 + i + k), p[1] + wind[1] * 7.0 * u * u, p[2] + 0.2 + 6.5 * u ** 0.8, 0.0, 0.30 + 1.5 * u), alpha=a, lit=hell, depth_write=False)

def haus(g, x, y, w, d, h, ang, col, roof, z=0.0, fenster=True, treppe=False, glas=(0.08, 0.09, 0.12), stock=None, hell=0.0, r=None):
    """Giebelhaus: First laengs d, Giebel vorn (lokal -y) und hinten; treppe = Treppengiebel (Flandern). hell > 0: einzelne Fenster erleuchtet."""
    q = Geo(); a, b = w / 2, d / 2; f = h + 0.5 * w; col = np.asarray(col, float); dk = col * 0.86
    q.quads([[(-a, -b, -1.0), (a, -b, -1.0), (a, -b, h), (-a, -b, h)], [(a, b, -1.0), (-a, b, -1.0), (-a, b, h), (a, b, h)]], col); q.quads([[(a, -b, -1.0), (a, b, -1.0), (a, b, h), (a, -b, h)], [(-a, b, -1.0), (-a, -b, -1.0), (-a, -b, h), (-a, b, h)]], dk)
    q.tris([[(-a, -b, h), (a, -b, h), (0, -b, f)], [(a, b, h), (-a, b, h), (0, b, f)]], col); ue = 0.25
    q.quads([[(-a - ue, -b - ue, h - ue * 0.9), (-a - ue, b + ue, h - ue * 0.9), (0, b + ue, f + 0.04), (0, -b - ue, f + 0.04)], [(a + ue, b + ue, h - ue * 0.9), (a + ue, -b - ue, h - ue * 0.9), (0, -b - ue, f + 0.04), (0, b + ue, f + 0.04)]], roof)
    if treppe:
        n = 5
        for sd in (-b - 0.02, b - 0.26):
            for k in range(n):
                u0 = a * (1 - (k + 1) / n); zz = h + (f - h) * (k + 1) / n + 0.5
                q.box((-u0 - a / n, sd, h - 0.2), (-u0, sd + 0.28, zz), col); q.box((u0, sd, h - 0.2), (u0 + a / n, sd + 0.28, zz), col)
            q.box((-a / n * 0.5, sd, h), (a / n * 0.5, sd + 0.28, f + 1.1), col)
    if fenster and drei.LOOK:
        # Runde 7c: Fenster mit hellem Gewaende, Bank und (an manchen Haeusern) Laeden; Tuer mit Rahmen und Stufe; Sockel; Kamin. Annahme: schlichte verputzte Haeuser, Laeden gruen/braun.
        st = stock or max(1, int(h / 2.9)); sg = h / st; n = max(2, int(w / 2.3)); m = max(2, int(d / 2.6)); hsh = abs(math.sin(x * 12.9898 + y * 78.233) * 43758.5453) % 1.0
        rahm = np.clip(col * 1.16 + 0.04, 0, 1); lad = ((0.20, 0.30, 0.20), (0.34, 0.22, 0.14), (0.24, 0.28, 0.34))[int(hsh * 3) % 3] if hsh > 0.45 else None; sock = col * 0.72
        def fen(P, U, z0, z1, c_, e, tuer=False):
            # P = Punkt auf der Wand (Mitte unten), U = Einheitsvektor laengs der Wand, Aussen-Normale = (U[1], -U[0])
            Nn = np.array((U[1], -U[0], 0.0)); U3 = np.array((U[0], U[1], 0.0)); P = np.array((P[0], P[1], 0.0))
            def fl_(ua, ub, za, zb, aus, cc, em=0.0): q.quads([[P + U3 * ua + Nn * aus + (0, 0, za), P + U3 * ub + Nn * aus + (0, 0, za), P + U3 * ub + Nn * aus + (0, 0, zb), P + U3 * ua + Nn * aus + (0, 0, zb)]], cc, em)
            if tuer:
                fl_(-0.66, 0.66, 0.0, 2.32, 0.03, rahm); fl_(-0.5, 0.5, 0.0, 2.1, 0.07, (0.24, 0.16, 0.10)); fl_(-0.5, 0.5, 1.72, 2.1, 0.09, glas)
                a0 = P + U3 * -0.8 + Nn * 0.02; a1 = P + U3 * 0.8 + Nn * 0.55; q.box((min(a0[0], a1[0]), min(a0[1], a1[1]), -0.3), (max(a0[0], a1[0]), max(a0[1], a1[1]), 0.16), (0.62, 0.60, 0.56)); return
            fl_(-0.54, 0.54, z0 - 0.12, z1 + 0.12, 0.03, rahm); fl_(-0.42, 0.42, z0, z1, 0.07, c_, e)
            if not e: fl_(-0.035, 0.035, z0, z1, 0.10, rahm); fl_(-0.42, 0.42, z0 + (z1 - z0) * 0.60, z0 + (z1 - z0) * 0.60 + 0.07, 0.10, rahm)
            a0 = P + U3 * -0.58 + Nn * 0.02 + (0, 0, z0 - 0.20); a1 = P + U3 * 0.58 + Nn * 0.16 + (0, 0, z0 - 0.10); q.box(np.minimum(a0, a1), np.maximum(a0, a1), rahm * 0.95)
            if lad is not None:
                for sd in (-1, 1): fl_(sd * 0.56, sd * 0.96, z0 - 0.04, z1 + 0.04, 0.06, lad)
        for fl in range(st):
            z0 = fl * sg + sg * 0.32; z1 = z0 + sg * 0.48
            for i in range(n):
                u = -a + (i + 0.5) * w / n; e = hell if (hell > 0 and (r.random() < 0.18 if r is not None else False)) else 0.0; c_ = (1.0, 0.78, 0.42) if e else glas
                if fl == 0 and i == n // 2: fen((u, -b), (1.0, 0.0), 0, 0, None, 0, tuer=True)
                else: fen((u, -b), (1.0, 0.0), z0, z1, c_, e)
                fen((u, b), (-1.0, 0.0), z0, z1, glas, 0.0)
            for i in range(m):
                v = -b + (i + 0.5) * d / m; fen((a, v), (0.0, 1.0), z0, z1, glas, 0.0); fen((-a, v), (0.0, -1.0), z0, z1, glas, 0.0)
        for (pa, pb) in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))):                       # Sockel
            U = np.array((pb[0] - pa[0], pb[1] - pa[1], 0.0)); U = U / np.linalg.norm(U); Nn = np.array((U[1], -U[0], 0.0)) * 0.05; A = np.array((pa[0], pa[1], 0.0)) - U * 0.05; B = np.array((pb[0], pb[1], 0.0)) + U * 0.05
            q.quads([[A + Nn + (0, 0, -1.0), B + Nn + (0, 0, -1.0), B + Nn + (0, 0, 0.55), A + Nn + (0, 0, 0.55)]], sock)
        kx_ = (0.22 + 0.2 * hsh) * a * (1 if hsh > 0.5 else -1); kv = (hsh * 7.0 % 1.0 - 0.5) * d * 0.5; zk = h + (f - h) * (1 - abs(kx_) / a)
        if KAMIN_SAMMEL is not None: pk = I.place(x, y, z, math.radians(ang)) @ np.array((kx_, kv, zk + 1.45, 1.0)); KAMIN_SAMMEL.append((float(pk[0]), float(pk[1]), float(pk[2])))
        q.box((kx_ - 0.32, kv - 0.32, zk - 0.6), (kx_ + 0.32, kv + 0.32, zk + 1.25), (0.52, 0.34, 0.27)); q.box((kx_ - 0.38, kv - 0.38, zk + 1.25), (kx_ + 0.38, kv + 0.38, zk + 1.37), (0.30, 0.24, 0.22))
        if w > 6.0 and not treppe:                                                                                                  # Giebelfenster
            fen((0.0, -b), (1.0, 0.0), h + (f - h) * 0.22, h + (f - h) * 0.22 + 0.95, glas, 0.0); fen((0.0, b), (-1.0, 0.0), h + (f - h) * 0.22, h + (f - h) * 0.22 + 0.95, glas, 0.0)
    elif fenster:
        st = stock or max(1, int(h / 2.9)); sg = h / st; n = max(2, int(w / 2.3)); m = max(2, int(d / 2.6)); k = 0
        for fl in range(st):
            z0 = fl * sg + sg * 0.32; z1 = z0 + sg * 0.48
            for i in range(n):
                u = -a + (i + 0.5) * w / n; e = hell if (hell > 0 and (r.random() < 0.18 if r is not None else False)) else 0.0; c_ = (1.0, 0.78, 0.42) if e else glas
                if fl == 0 and i == n // 2: q.quads([[(u - 0.5, -b - 0.03, 0.0), (u + 0.5, -b - 0.03, 0.0), (u + 0.5, -b - 0.03, 2.1), (u - 0.5, -b - 0.03, 2.1)]], (0.20, 0.14, 0.10))
                else: q.quads([[(u - 0.42, -b - 0.03, z0), (u + 0.42, -b - 0.03, z0), (u + 0.42, -b - 0.03, z1), (u - 0.42, -b - 0.03, z1)]], c_, e)
                q.quads([[(u + 0.42, b + 0.03, z0), (u - 0.42, b + 0.03, z0), (u - 0.42, b + 0.03, z1), (u + 0.42, b + 0.03, z1)]], glas)
            for i in range(m):
                v = -b + (i + 0.5) * d / m
                q.quads([[(a + 0.03, v - 0.42, z0), (a + 0.03, v + 0.42, z0), (a + 0.03, v + 0.42, z1), (a + 0.03, v - 0.42, z1)], [(-a - 0.03, v + 0.42, z0), (-a - 0.03, v - 0.42, z0), (-a - 0.03, v - 0.42, z1), (-a - 0.03, v + 0.42, z1)]], glas)
    I.add(g, q, I.place(x, y, z, math.radians(ang)))

def ruine(g, x, y, w, d, h, ang, col, r, z=0.0):
    """Ausgebranntes Haus: Mauern ohne Dach mit ausgebrochener Krone, leere Fensterhoehlen, Schutt, verkohlte Balken."""
    q = Geo(); a, b = w / 2, d / 2; col = np.asarray(col, float); th = 0.4
    def mauer(p0, p1, nx, ny):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = max(3, int(L / 1.3)); hh = h * (0.42 + 0.58 * r.random(n + 1)); hh[0] = hh[-1] = h * r.uniform(0.85, 1.05); hh = np.convolve(np.concatenate([hh[:1], hh, hh[-1:]]), [0.25, 0.5, 0.25], "valid")
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n; c0 = (p0[0] + (p1[0] - p0[0]) * u0, p0[1] + (p1[1] - p0[1]) * u0); c1 = (p0[0] + (p1[0] - p0[0]) * u1, p0[1] + (p1[1] - p0[1]) * u1); hz = 0.5 * (hh[i] + hh[i + 1])
            lo = (min(c0[0], c1[0]) - (th / 2 if nx else 0), min(c0[1], c1[1]) - (th / 2 if ny else 0), -0.5); hi = (max(c0[0], c1[0]) + (th / 2 if nx else 0), max(c0[1], c1[1]) + (th / 2 if ny else 0), hz)
            q.box(lo, hi, col * r.uniform(0.80, 1.0))
            for fl in range(int(h / 3.0)):
                z0 = fl * 3.0 + 1.0; z1 = z0 + 1.5
                if i % 2 == 1 and hz > z1 + 0.3:
                    m = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2); e = th / 2 + 0.02
                    for sg in (1, -1):
                        if nx: q.box((m[0] + sg * e - 0.005, m[1] - 0.42, z0), (m[0] + sg * e + 0.005, m[1] + 0.42, z1), (0.015, 0.015, 0.02)); q.box((m[0] + sg * e - 0.004, m[1] - 0.5, z1), (m[0] + sg * e + 0.004, m[1] + 0.5, z1 + 0.9), (0.05, 0.045, 0.045))
                        else: q.box((m[0] - 0.42, m[1] + sg * e - 0.005, z0), (m[0] + 0.42, m[1] + sg * e + 0.005, z1), (0.015, 0.015, 0.02)); q.box((m[0] - 0.5, m[1] + sg * e - 0.004, z1), (m[0] + 0.5, m[1] + sg * e + 0.004, z1 + 0.9), (0.05, 0.045, 0.045))
    mauer((-a, -b), (a, -b), 0, 1); mauer((-a, b), (a, b), 0, 1); mauer((-a, -b), (-a, b), 1, 0); mauer((a, -b), (a, b), 1, 0)
    for k in range(int(w * d / 9)):
        px, py = r.uniform(-a - 1.5, a + 1.5), r.uniform(-b - 2.0, b + 1.0); s_ = r.uniform(0.3, 0.9); q.sphere((px, py, 0.0), s_, col * r.uniform(0.5, 0.8), 0.0, 6, 4)
    for k in range(3):
        px, py = r.uniform(-a * 0.7, a * 0.7), r.uniform(-b * 0.7, b * 0.7); I.limb(q, (px, py, 0.1), (px + r.uniform(-2, 2), py + r.uniform(-2, 2), r.uniform(1.5, h * 0.7)), 0.11, 0.09, (0.035, 0.03, 0.03), 5)
    I.add(g, q, I.place(x, y, z, math.radians(ang)))

def bogenwand(g, x, y, ang, L, n, z0, zs, zt, pf, col, dicke=0.5, seg=10, z=0.0, fuellung=None):
    """Wand ab (x, y) in Richtung ang (Grad) mit n Rundbogen-Oeffnungen: Pfeiler (Breite pf) von z0 bis zum Kaempfer zs, darueber Bogen und Mauer bis zt.
    fuellung = (Geo, Farbe, emi): fuellt die Oeffnungen (eigenes Netz, z. B. Glut in den Fensterhoehlen)."""
    q = Geo(); a = L / n; r = (a - pf) / 2; h = dicke / 2; col = np.asarray(col, float)
    for i in range(n + 1):
        u0 = max(0.0, i * a - pf / 2); u1 = min(L, i * a + pf / 2); q.box((u0, -h, z0), (u1, h, zt), col)
    for i in range(n):
        c = (i + 0.5) * a; A = np.linspace(0, math.pi, seg + 1)
        for k in range(seg):
            x0, x1 = c + r * math.cos(A[k + 1]), c + r * math.cos(A[k]); za, zb = zs + r * math.sin(A[k + 1]), zs + r * math.sin(A[k])
            q.quads([[(x0, -h, za), (x1, -h, zb), (x1, -h, zt), (x0, -h, zt)], [(x1, h, zb), (x0, h, za), (x0, h, zt), (x1, h, zt)]], col); q.quads([[(x0, -h, za), (x0, h, za), (x1, h, zb), (x1, -h, zb)]], col * 0.7)
        if fuellung is not None:
            fg, fc, fe = fuellung; P = [(c - r, 0.0, z0), (c + r, 0.0, z0)] + [(c + r * math.cos(t_), 0.0, zs + r * math.sin(t_)) for t_ in A]; f_ = Geo(); m = (c, 0.0, (z0 + zs) / 2)
            f_.tris([[m, P[k], P[k + 1]] for k in range(len(P) - 1)] + [[m, P[-1], P[0]]], fc, fe); I.add(fg, f_, I.place(x, y, z, math.radians(ang)))
    I.add(g, q, I.place(x, y, z, math.radians(ang)))

def gleis(g, x0, x1, y=0.0, z=0.0, schwellen=0.9, bett=True, dunkel=1.0):
    """Gleis laengs x: Schotterbett und zwei Schienen. Rueckmeldung „bei 4:31 flimmern die Schienen“: Schienen jetzt 15 cm breit und matt (statt 8 cm, hell);
    Schwellen liegen NICHT mehr im festen Netz (schwellen wird nicht mehr ausgewertet) – Reise.schwellen() zeichnet sie nur nahe der Kamera und blendet sie mit dem Abstand aus."""
    if bett: boden(g, x0, y - 2.6, x1, y + 2.6, tuple(c * dunkel for c in SCHOTTER), 3.0, z + 0.02, 0.06)
    for yy in (-0.72, 0.72): g.box((x0, y + yy - 0.075, z + 0.2), (x1, y + yy + 0.075, z + 0.33), tuple(c * dunkel for c in (0.29, 0.28, 0.29)))

def schwellen_geo(halb=48.0, ab=0.8, dunkel=1.0, rand=0.0, grund=None):
    """rand > 0 (Runde 12, Nutzer 4:09 „Schwellen hoeren hinten einfach auf“): in den aeusseren rand Metern gehen die Schwellen stetig in die Farbe grund
    (Schotter) ueber – das Gleis laeuft weich in die Ferne aus, statt an einer Kante zu enden."""
    g = Geo(); c0 = np.array((0.21, 0.165, 0.12)) * dunkel; c1 = np.array(grund if grund is not None else SCHOTTER) * dunkel
    for xs in np.arange(-halb, halb, ab):
        k = 0.0 if rand <= 0 else min(1.0, max(0.0, (abs(xs + 0.15) - (halb - rand)) / rand)); k = k * k * (3 - 2 * k)
        g.box((xs, -1.3, 0.06), (xs + 0.30, 1.3, 0.19), tuple(c0 * (1 - k) + c1 * k))
    return g

# ------------------------------------------------------------------------------------------------ Zuege
def _lok(raeder=True):
    """Schlepptenderlok (vereinfacht, aus heimat.py): faehrt nach -x, Pufferbohle vorn bei x = 0, Tender bis x = 15.8."""
    if drei.LOOK:
        import bahn; return bahn.lok(raeder)
    g = Geo(); sw = RUSS; rot = (0.42, 0.10, 0.08); y = 0.0; x0 = 0.0
    g.box((x0, y - 1.3, 0.75), (x0 + 9.6, y + 1.3, 1.15), rot); I.limb(g, (x0 + 2.6, y, 2.25), (x0 + 9.2, y, 2.25), 0.95, 0.95, sw, 22); g.box((x0, y - 1.38, 1.15), (x0 + 2.6, y + 1.38, 3.5), sw); g.box((x0 - 0.2, y - 1.45, 3.5), (x0 + 2.8, y + 1.45, 3.62), (0.12, 0.12, 0.13))
    I.limb(g, (x0 + 8.4, y, 3.1), (x0 + 8.4, y, 4.05), 0.24, 0.30, sw, 14); I.limb(g, (x0 + 5.6, y, 3.1), (x0 + 5.6, y, 3.55), 0.36, 0.30, (0.62, 0.50, 0.22), 14)
    for sd in (1, -1): g.box((x0 + 0.5, y + sd * 1.39 - 0.01, 2.3), (x0 + 1.6, y + sd * 1.39 + 0.01, 3.1), (0.10, 0.13, 0.16))
    for xw in (x0 + 3.4, x0 + 5.2, x0 + 7.0):
        for yy in (y - 0.78, y + 0.78): I.limb(g, (xw, yy - 0.07, 0.85), (xw, yy + 0.07, 0.85), 0.75, 0.75, rot, 22)
    for yy in (y - 0.78, y + 0.78): I.limb(g, (x0 + 8.8, yy - 0.06, 0.55), (x0 + 8.8, yy + 0.06, 0.55), 0.45, 0.45, rot, 18); g.box((x0 + 3.2, yy + (0.1 if yy > y else -0.16), 0.8), (x0 + 7.2, yy + (0.16 if yy > y else -0.1), 0.9), (0.6, 0.6, 0.62))
    g.box((x0 - 6.2, y - 1.35, 0.75), (x0 - 0.5, y + 1.35, 2.75), sw); g.box((x0 - 5.8, y - 1.0, 2.75), (x0 - 1.0, y + 1.0, 2.95), (0.05, 0.05, 0.05))
    for xw in (x0 - 5.2, x0 - 3.3, x0 - 1.5):
        for yy in (y - 0.78, y + 0.78): I.limb(g, (xw, yy - 0.06, 0.55), (xw, yy + 0.06, 0.55), 0.50, 0.50, rot, 18)
    return gedreht_m(g, I.tr(9.6, 0, 0) @ I.rz(math.pi))

def gedreht_m(f, M):
    g = Geo(); I.add(g, f, M); return g

LW = 9.2; NA = 5                                                                # Wagenlaenge, Abteile je Wagen
def _wagen(col=GRUEN, na=None, offen=None, innen=None):
    """Zweiachsiger Abteilwagen 3. Klasse, x = 0..LW, Gleismitte y = 0. Je Abteil eine Tuer mit OFFENEM Fenster (beide Seiten) – dort lehnen die Soldaten."""
    na = na or NA; g = Geo(); L = LW; y1 = 1.35; z0, z1 = 1.05, 3.25; zs, zt = 1.95, 2.85; a = L / na; dk = tuple(c * 0.7 for c in col); inn = innen or (0.085, 0.075, 0.065)   # offen = Nummer des Abteils, dessen SUEDWAND fehlt (Schaubild)
    g.box((0.2, -1.05, 0.62), (L - 0.2, 1.05, z0), (0.10, 0.10, 0.11)); g.box((0.06, -y1 + 0.035, z0), (L - 0.06, y1 - 0.035, z0 + 0.07), inn)      # Bodenplatte INNERHALB der Waende (lag deckungsgleich in der Aussenwand: flimmernde helle Linie)
    for (xa, xb) in ((-0.012, 0.05), (L - 0.05, L + 0.012)): g.box((xa, -y1 - 0.012, z0 - 0.012), (xb, y1 + 0.012, z1), col)
    for (xa, xb) in ((0.05, 0.08), (L - 0.08, L - 0.05)): g.box((xa, -y1 + 0.05, z0), (xb, y1 - 0.05, z1), inn)
    for sd in (1, -1):
        def wand(xa, xb, za, zb):
            teile = [(xa, xb)]
            if offen is not None and sd == -1: o0, o1 = offen * a + 0.03, (offen + 1) * a - 0.03; teile = [(ua, ub) for (ua, ub) in ((xa, min(xb, o0)), (max(xa, o1), xb)) if ub - ua > 1e-6]
            for (ua, ub) in teile: g.box((ua, min(sd * y1, sd * (y1 - 0.03)), za), (ub, max(sd * y1, sd * (y1 - 0.03)), zb), col); g.box((ua, min(sd * (y1 - 0.03), sd * (y1 - 0.06)), za), (ub, max(sd * (y1 - 0.03), sd * (y1 - 0.06)), zb), inn)
        wand(0, L, z0, zs); wand(0, L, zt, z1); e = [0.0]
        for i in range(na): xm = (i + 0.5) * a; e += [xm - 0.36, xm + 0.36]
        e.append(L)
        for k in range(0, len(e), 2): wand(e[k], e[k + 1], zs, zt)
        yo = sd * (y1 + 0.04); yi = sd * (y1 - 0.02)                              # Zierleisten/Scheiben: 4 cm vor der Wand, Rueckseite IN der Wand (keine deckungsgleichen Flaechen)
        for i in range(na):
            xm = (i + 0.5) * a
            if offen == i and sd == -1: continue
            for dx in (-0.42, 0.42): g.box((xm + dx - 0.035, min(yo, yi), 1.12), (xm + dx + 0.035, max(yo, yi), 3.0), dk)
            g.box((xm - 0.42, min(yo, yi), zs - 0.07), (xm + 0.42, max(yo, yi), zs), dk)
            for dx in (-0.70, 0.70): g.box((xm + dx - 0.17, min(yo, yi), 2.15), (xm + dx + 0.17, max(yo, yi), 2.8), (0.07, 0.09, 0.12))
        g.box((0.2, min(sd * y1, sd * (y1 + 0.3)), 0.74), (L - 0.2, max(sd * y1, sd * (y1 + 0.3)), 0.86), (0.15, 0.125, 0.10))
    for i in range(1, na): g.box((i * a - 0.03, -y1 + 0.06, z0), (i * a + 0.03, y1 - 0.06, z1), inn)
    g.box((-0.1, -y1 - 0.08, z1), (L + 0.1, y1 + 0.08, z1 + 0.16), (0.16, 0.16, 0.17)); g.box((0.3, -y1 + 0.5, z1 + 0.16), (L - 0.3, y1 - 0.5, z1 + 0.36), (0.19, 0.19, 0.20))
    for xw in (1.9, L - 1.9):
        for yy in (-0.78, 0.78): I.limb(g, (xw, yy - 0.06, 0.60), (xw, yy + 0.06, 0.60), 0.50, 0.50, (0.09, 0.09, 0.10), 18)
    for xb in (-0.28, L + 0.06):
        for yy in (-0.85, 0.85): g.box((xb, yy - 0.12, 0.92), (xb + 0.22, yy + 0.12, 1.16), (0.12, 0.12, 0.13))
    if drei.LOOK:
        import bahn; bahn.wagen_zier(g, L, 'p', na, col=col)
    return g

LG = 8.6
def _bretter(g, xa, xb, ya, yb, za, zb, col):
    """Runde 7c: Wagenwand aus senkrechten Brettern (je ~14 cm, jedes leicht anders getoent, unten etwas dunkler/verwittert) statt einer glatten Flaeche. Keine Fugenlinien (flimmern)."""
    if not drei.LOOK or xb - xa < 0.3: g.box((xa, ya, za), (xb, yb, zb), col); return
    n = max(1, int(round((xb - xa) / 0.14))); X = np.linspace(xa, xb, n + 1); c = np.asarray(col, float)
    for k in range(n):
        h = _los(int(X[k] * 53.0) + int(za * 7.0), 11); g.box((X[k], ya, za), (X[k + 1], yb, zb), tuple(c * (0.90 + 0.17 * h) * np.array((1.0, 1.0 - 0.04 * h, 1.0 - 0.06 * h))))

def _gwagen(col=(0.40, 0.25, 0.17)):
    """Gedeckter Gueterwagen, x = 0..LG, Schiebetueren auf beiden Seiten offen (Oeffnung 2 m in der Mitte)."""
    g = Geo(); L = LG; y1 = 1.35; z0, z1 = 1.05, 3.20; inn = (0.10, 0.08, 0.06); col = np.asarray(col, float); m = L / 2
    g.box((0.2, -1.05, 0.62), (L - 0.2, 1.05, z0), (0.10, 0.10, 0.11)); g.box((0.06, -y1 + 0.035, z0), (L - 0.06, y1 - 0.035, z0 + 0.07), (0.22, 0.17, 0.12))
    for (xa, xb) in ((-0.012, 0.05), (L - 0.05, L + 0.012)): g.box((xa, -y1 - 0.012, z0 - 0.012), (xb, y1 + 0.012, z1), col)
    for (xa, xb) in ((0.05, 0.08), (L - 0.08, L - 0.05)): g.box((xa, -y1 + 0.05, z0), (xb, y1 - 0.05, z1), inn)
    for sd in (1, -1):
        for (xa, xb, za, zb) in ((0.0, m - 1.0, z0, z1), (m + 1.0, L, z0, z1), (m - 1.0, m + 1.0, 3.0, z1)):
            _bretter(g, xa, xb, min(sd * y1, sd * (y1 - 0.03)), max(sd * y1, sd * (y1 - 0.03)), za, zb, col); g.box((xa, min(sd * (y1 - 0.03), sd * (y1 - 0.06)), za), (xb, max(sd * (y1 - 0.03), sd * (y1 - 0.06)), zb), inn)
        for xs in np.arange(0.45, L, 0.55):
            if abs(xs - m) < 1.05: continue
            g.box((xs - 0.06, min(sd * (y1 - 0.02), sd * (y1 + 0.02)), z0), (xs + 0.06, max(sd * (y1 - 0.02), sd * (y1 + 0.02)), z1), col * 0.88)     # Pfosten 12 cm, nur wenig dunkler (duenne dunkle Fugen flimmerten in der Flucht)
        g.box((m - 3.05, min(sd * (y1 + 0.03), sd * (y1 + 0.09)), z0 + 0.05), (m - 1.05, max(sd * (y1 + 0.03), sd * (y1 + 0.09)), 3.0), col * 0.9)     # aufgeschobene Tuer
        g.box((m - 3.2, min(sd * y1, sd * (y1 + 0.11)), 2.97), (m + 1.1, max(sd * y1, sd * (y1 + 0.11)), 3.09), tuple(col * 0.55))
    g.box((-0.1, -y1 - 0.08, z1), (L + 0.1, y1 + 0.08, z1 + 0.12), (0.20, 0.19, 0.18)); g.box((0.0, -y1 + 0.45, z1 + 0.12), (L, y1 - 0.45, z1 + 0.24), (0.22, 0.21, 0.20))
    for xw in (1.8, L - 1.8):
        for yy in (-0.78, 0.78): I.limb(g, (xw, yy - 0.06, 0.60), (xw, yy + 0.06, 0.60), 0.50, 0.50, (0.09, 0.09, 0.10), 18)
    for xb in (-0.28, L + 0.06):
        for yy in (-0.85, 0.85): g.box((xb, yy - 0.12, 0.92), (xb + 0.22, yy + 0.12, 1.16), (0.12, 0.12, 0.13))
    if drei.LOOK:
        import bahn; bahn.wagen_zier(g, L, 'g', col=col)
    return g

def ramp_(x, a, b): return min(1.0, max(0.0, (x - a) / (b - a)))

def _los(i, seed=0):
    return float(np.modf(math.sin(i * 127.1 + seed * 311.7) * 43758.5453)[0] % 1.0)

class Zug:
    """Lok, Tender und n Abteilwagen; faehrt nach -x. Zugmass s: Lokspitze s = 0, Ort x = xf + s. Soldaten in den Tuerfenstern der Suedseite
    (Exemplar-Netze): "wink" = winken mit der Muetze (NW Phasen), "guck" = lehnen hinaus, "gewehr" = Gewehr im Anschlag."""
    S0 = 17.2; TEIL = 10.0
    def __init__(self, R, n=12):
        self.R = R; self.n = n; self.m_lok = R.mesh(_lok()); self.m_wagen = R.mesh(_wagen()); self.NW = 16; nf = n * NA; z = np.zeros((nf, 7), np.float32)
        self.fen = np.array([self.S0 + w * self.TEIL + (j + 0.5) * LW / NA for w in range(n) for j in range(NA)])
        self.m_wink = []
        for k in range(self.NW):
            ph = 2 * math.pi * k / self.NW; f = sold(h=1.70, lean=0.30, art=5, arms=((2.45 + 0.30 * math.sin(ph), 0.35 + 0.30 * math.sin(ph + 1.2)), (0.9, 1.2)), spread=0.10 + 0.08 * math.cos(ph), muetze=False)
            mz = Geo(); mz.revolve([(0.0, -0.02), (0.11, -0.02), (0.12, 0.05), (0.0, 0.07)], 12, front.FELDGRAU, 0.0, tuple(f.hands[0] + np.array((0.0, 0.0, 0.08)))); I.add(f, mz, np.eye(4)); self.m_wink.append(R.mesh(gedreht(f, -math.pi / 2), instances=z))
        self.m_guck = [R.mesh(gedreht(sold(h=1.70, lean=0.30, art=3 + 4 * k, turn=(-0.5, 0.45)[k], arms=((0.75, 1.5), (0.75, 1.5))), -math.pi / 2), instances=z) for k in range(2)]
        f = sold(h=1.70, lean=0.16, art=9, arms=((1.35, 0.5), (1.1, 1.3))); gewehr(f, I.tr(0.50, -0.10, 1.30) @ I.ry(-0.06) @ I.sc(1.55, 1.6, 1.6)); self.m_gewehr = R.mesh(gedreht(f, -math.pi / 2), instances=z)
        self.m_dampf = R.dampf(0.87)
        self.besetzt = np.array([_los(i, 3) < 0.62 for i in range(nf)]); self.grp = np.array([int(_los(i, 5) * 3) for i in range(nf)]); self.gr = np.array([0.95 + 0.09 * _los(i, 7) for i in range(nf)])
    def fenster(self, xf, i, y=0.0, z=0.0):
        """Ort der Fensteroeffnung i (Mitte der Suedwand, Bruestungshoehe)."""
        return (xf + self.fen[i], y - 1.35, z + 1.95)
    def bild(self, xf, y=0.0, z=0.0, t=0.0, v=0.0, wer="guck", dampf=0.5, leer=(), hell=1.0, rate=7.0):
        R = self.R; R.draw(self.m_lok, I.tr(xf, y, z))
        for w in range(self.n): R.draw(self.m_wagen, I.tr(xf + self.S0 + w * self.TEIL, y, z))
        if wer:
            ok = self.besetzt.copy(); ok[list(leer)] = False; n = len(self.fen)
            inst = np.stack([xf + self.fen, np.full(n, y - 1.12), np.full(n, z + 1.0), self.gr, np.full(n, hell), np.full(n, hell), np.full(n, hell)], 1)
            if wer == "wink":
                k = int(round(t * 30 * 0.55))
                for gr_ in range(3):
                    m = ok & (self.grp == gr_)
                    if m.any(): R.draw(R.instances(self.m_wink[(k + gr_ * 5) % self.NW], inst[m]))
            elif wer == "gewehr": R.draw(R.instances(self.m_gewehr, inst[ok]))
            else:
                for gr_ in range(2):
                    m = ok & (self.grp % 2 == gr_)
                    if m.any(): R.draw(R.instances(self.m_guck[gr_], inst[m]))
        if dampf > 0: rauch(R, self.m_dampf, (xf + 1.2, y, z + 4.1), -v, t, dampf, rate=rate)

def rauch(R, m, p, vx, t, staerke=0.5, rate=7.0, dauer=6.0, hell=0.8):
    """Dampf aus dem Schlot: Ballen bleiben in der Luft stehen, wo sie ausgestossen wurden (die Lok faehrt mit vx weiter), steigen und wachsen. Stetig in t."""
    n0 = math.floor(t * rate)
    for k in range(int(dauer * rate) + 1):
        n = n0 - k; alter = t - n / rate; u = alter / dauer
        if not 0 <= u < 1: continue
        a, b, c = _los(n, 1), _los(n, 2), _los(n, 4)
        R.draw(m, I.place(p[0] - vx * alter + (a - 0.5) * 2.4 * u ** 0.5 + 1.2 * u, p[1] + (b - 0.5) * 2.6 * u ** 0.5, p[2] + 0.2 + (6.0 + 5.0 * c) * u ** 0.7, 0.0, 0.40 + (2.2 + 1.4 * b) * u ** 0.6), alpha=staerke * 0.62 * (1 - u) ** 1.6 * min(1.0, alter * 6), lit=hell, depth_write=False)

LP = 1.15                                                                       # Bremserbuehne
def _gwagen_zu(col=(0.40, 0.25, 0.17)):
    """Gedeckter Gueterwagen fuer den Gefangenentransport, x = 0..LG, dahinter (x = LG..LG+LP) die offene Bremserbuehne mit Gelaender und Vordach.
    Schiebetueren ZU und mit Querriegel gesichert; je Seite zwei offene Lueftungsluken mit Eisenstaeben (dahinter stehen die Gefangenen).
    Keine duennen Bretterfugen (flimmerten in der Vorbeifahrt): breite Pfosten, 5 cm vor der Wand, Rueckseite in der Wand."""
    g = Geo(); L = LG; y1 = 1.35; z0, z1 = 1.05, 3.25; inn = (0.06, 0.05, 0.04); col = np.asarray(col, float); m = L / 2; ei = (0.10, 0.10, 0.11); la, lb = 2.24, 2.96
    g.box((0.2, -1.05, 0.62), (L + LP - 0.1, 1.05, z0), ei); g.box((0.06, -y1 + 0.035, z0), (L - 0.06, y1 - 0.035, z0 + 0.07), (0.22, 0.17, 0.12))
    for (xa, xb) in ((-0.012, 0.05), (L - 0.05, L + 0.012)): g.box((xa, -y1 - 0.012, z0 - 0.012), (xb, y1 + 0.012, z1), col * 0.92)
    for (xa, xb) in ((0.05, 0.08), (L - 0.08, L - 0.05)): g.box((xa, -y1 + 0.05, z0), (xb, y1 - 0.05, z1), inn)
    luk = (1.55, L - 1.55)
    for sd in (1, -1):
        def wand(xa, xb, za, zb):
            _bretter(g, xa, xb, min(sd * y1, sd * (y1 - 0.03)), max(sd * y1, sd * (y1 - 0.03)), za, zb, col); g.box((xa, min(sd * (y1 - 0.03), sd * (y1 - 0.06)), za), (xb, max(sd * (y1 - 0.03), sd * (y1 - 0.06)), zb), inn)
        wand(0, L, z0, la); wand(0, L, lb, z1); wand(0, luk[0] - 0.66, la, lb); wand(luk[0] + 0.66, luk[1] - 0.66, la, lb); wand(luk[1] + 0.66, L, la, lb)
        yo = sd * (y1 + 0.05); yi = sd * (y1 - 0.02); ya, yb = min(yo, yi), max(yo, yi)
        for xs in (0.06, 0.72, 2.40, L - 2.40, L - 0.72, L - 0.06): g.box((xs - 0.06, ya, z0), (xs + 0.06, yb, z1), col * 0.74)                 # Pfosten
        for xl in luk:                                                             # Lukenrahmen und drei Eisenstaebe
            for (xa, xb, za, zb) in ((xl - 0.73, xl + 0.73, la - 0.07, la), (xl - 0.73, xl + 0.73, lb, lb + 0.07), (xl - 0.73, xl - 0.66, la, lb), (xl + 0.66, xl + 0.73, la, lb)): g.box((xa, ya, za), (xb, yb, zb), col * 0.6)
            for dx in (-0.33, 0.0, 0.33): g.box((xl + dx - 0.02, sd * y1 - 0.02, la), (xl + dx + 0.02, sd * y1 + 0.02, lb), ei)
        yo2 = sd * (y1 + 0.11); ya2, yb2 = min(yo2, yi), max(yo2, yi); yo3 = sd * (y1 + 0.17); ya3, yb3 = min(yo3, yo2 - sd * 0.02), max(yo3, yo2 - sd * 0.02)
        g.box((m - 1.0, ya2, z0 + 0.05), (m + 1.0, yb2, 2.98), col * 0.88)                                                                          # Schiebetuer, geschlossen
        for xs in (m - 0.94, m, m + 0.94): g.box((xs - 0.06, ya3, z0 + 0.05), (xs + 0.06, yb3, 2.98), col * 0.66)
        g.box((m - 1.25, ya3, 1.86), (m + 1.25, yb3, 1.98), ei); g.box((m + 1.02, ya3 - 0.03, 1.78), (m + 1.24, yb3 + 0.03, 2.06), (0.16, 0.16, 0.17))      # Querriegel mit Schloss
        g.box((m - 1.2, min(sd * y1, sd * (y1 + 0.20)), 2.98), (m + 3.1, max(sd * y1, sd * (y1 + 0.20)), 3.06), ei); g.box((m - 1.2, min(sd * y1, sd * (y1 + 0.16)), z0 - 0.02), (m + 3.1, max(sd * y1, sd * (y1 + 0.16)), z0 + 0.05), ei)
    g.box((-0.1, -y1 - 0.08, z1), (L + LP + 0.05, y1 + 0.08, z1 + 0.12), (0.20, 0.19, 0.18)); g.box((0.0, -y1 + 0.45, z1 + 0.12), (L + LP - 0.1, y1 - 0.45, z1 + 0.24), (0.22, 0.21, 0.20))
    # Bremserbuehne: Boden, Eckpfosten bis unters Dach, Gelaender, Bremskurbel, Tritt
    g.box((L, -1.25, z0 - 0.02), (L + LP, 1.25, z0 + 0.07), (0.22, 0.17, 0.12))
    for yy in (-1.21, 1.21): g.box((L + LP - 0.09, yy - 0.045, z0), (L + LP, yy + 0.045, z1), ei); g.box((L, yy - 0.035, 1.98), (L + LP, yy + 0.035, 2.06), ei); g.box((L, yy - 0.035, 1.52), (L + LP, yy + 0.035, 1.59), ei)
    g.box((L + LP - 0.07, -1.21, 1.98), (L + LP, -0.35, 2.06), ei); g.box((L + LP - 0.07, 0.35, 1.98), (L + LP, 1.21, 2.06), ei)
    I.limb(g, (L + 0.22, 0.55, z0), (L + 0.22, 0.55, 2.15), 0.035, 0.035, ei, 6); I.limb(g, (L + 0.22, 0.37, 2.15), (L + 0.22, 0.73, 2.15), 0.03, 0.03, ei, 6)
    for xw in (1.8, L - 1.6):
        for yy in (-0.78, 0.78): I.limb(g, (xw, yy - 0.06, 0.60), (xw, yy + 0.06, 0.60), 0.50, 0.50, (0.09, 0.09, 0.10), 18)
    for xb in (-0.28, L + LP + 0.02):
        for yy in (-0.85, 0.85): g.box((xb, yy - 0.12, 0.92), (xb + 0.22, yy + 0.12, 1.16), (0.12, 0.12, 0.13))
    if drei.LOOK:
        import bahn; bahn.wagen_zier(g, L, 'g', col=col)
    return g

def landsturm(r, nah=False):
    """Posten: aelterer Landsturmmann (grauer Bart – ANGENOMMEN), Gewehr bei Fuss an der rechten Seite."""
    gr = np.array((0.74, 0.74, 0.72)) * r.uniform(0.85, 1.0); f = sold(h=r.uniform(1.72, 1.80), nah=nah, hair=tuple(gr), coat=tuple(c * 0.88 for c in front.FELDGRAU), turn=r.uniform(-0.5, 0.5), arms=((0.05, 0.15), (0.30, 0.55)))
    hr = f.hr; b = Geo(); b.sphere((hr * 0.52, 0.0, -hr * 0.62), hr * 0.60, tuple(gr), 0.0, 10, 7); b.box((hr * 0.86, -hr * 0.45, -hr * 0.26), (hr * 1.02, hr * 0.45, -hr * 0.10), tuple(gr)); I.add(f, b, f.Hd)
    h_ = f.hands[1]; gewehr(f, I.tr(h_[0] + 0.02, h_[1] - 0.05, 0.85) @ I.ry(-math.pi / 2) @ I.sc(1.3, 1.5, 1.5)); q = Geo(); q.box((-0.012, -0.012, 0.0), (0.012, 0.012, 0.36), (0.75, 0.76, 0.78)); I.add(f, q, I.tr(h_[0] + 0.045, h_[1] - 0.05, 1.68))
    return f

def tommy(r, muetze=True, **kw):
    """Britischer Kriegsgefangener fuer die Naheinstellung an der Luke: Khaki, Schirmmuetze, ruhiges Gesicht (lechfeld.gesicht) statt der alten Puppe."""
    import lechfeld as LF
    haar = tuple(np.array(((0.25, 0.18, 0.12), (0.42, 0.28, 0.14), (0.16, 0.13, 0.11), (0.50, 0.26, 0.12))[int(r.integers(4))])); kh = np.array(front.KHAKI)
    f = I.figur(coat=tuple(kh), legs=tuple(kh * 0.86), shoes=(0.10, 0.08, 0.07), style="kurz", hair=haar, **kw); LF.gesicht(f, art=int(r.integers(1, 40)), bart="schnauz" if r.random() < 0.4 else None, haar=haar); hr = f.hr
    if muetze:
        m = Geo(); m.revolve([(hr * 1.0, hr * 0.34), (hr * 1.03, hr * 0.60), (hr * 1.27, hr * 0.80), (hr * 1.24, hr * 0.92), (0.004, hr * 0.99)], 20, tuple(kh * 0.94)); m.box((hr * 0.70, -hr * 0.62, hr * 0.31), (hr * 1.46, hr * 0.62, hr * 0.37), (0.22, 0.15, 0.09)); I.add(f, m, f.Hd)
    return f

def landsturm_neu(r):
    """Posten des Landsturms (ANGENOMMEN): aelterer Mann mit grauem Schnauzbart, Pickelhaube mit grauem Ueberzug, Gewehr bei Fuss – ausgearbeitete Figur (lechfeld.landser)."""
    import lechfeld as LF
    gr = tuple(np.array((0.70, 0.70, 0.68)) * r.uniform(0.85, 1.0)); f = LF.landser("fuss", False, False, True, muetze=False, art=int(r.integers(1, 40)), bart="schnauz", h=r.uniform(1.72, 1.80), hair=gr, turn=r.uniform(-0.5, 0.5), arms=((0.05, 0.15), (0.30, 0.55)))
    hr = f.hr; m = Geo(); c = (0.47, 0.47, 0.41); m.revolve([(hr * 1.04, hr * 0.30), (hr * 1.06, hr * 0.62), (hr * 0.80, hr * 1.02), (hr * 0.20, hr * 1.20), (hr * 0.07, hr * 1.24), (hr * 0.05, hr * 1.62), (0.002, hr * 1.70)], 18, c)
    m.box((hr * 0.70, -hr * 0.60, hr * 0.27), (hr * 1.42, hr * 0.60, hr * 0.33), c); m.box((-hr * 1.36, -hr * 0.62, hr * 0.22), (-hr * 0.70, hr * 0.62, hr * 0.30), c); I.add(f, m, f.Hd); return f

class Gefangenenzug:
    """Gegenzug Richtung Osten (+x): Lok und gedeckte Gueterwagen, Tueren verriegelt; britische Kriegsgefangene (Khaki) stehen hinter den vergitterten
    Lueftungsluken, auf der Bremserbuehne jedes Wagens ein bewaffneter Landsturmposten. (Wagenart, Luken und Posten: ANGENOMMEN.)"""
    S0 = 17.2; TEIL = LG + LP + 0.75
    def __init__(self, R, n=6):
        self.R = R; self.n = n; self.m_lok = R.mesh(_lok()); self.m_wagen = R.mesh(_gwagen_zu()); r = np.random.default_rng(14); self.m_leute = []
        self.m_dampf = R.dampf(0.87)
        for v in range(3):                                                          # lokal ist der Wagen um 180° gedreht: Welt-Nord = lokal -y, Welt-West = lokal +x
            g = Geo()
            for xl in (1.55, LG - 1.55):                                            # je Luke zwei, drei Koepfe dicht am Gitter (nur Nordseite – die sieht man)
                for dx in ((-0.36, 0.0, 0.36), (-0.2, 0.22), (-0.38, 0.02, 0.4))[int(r.integers(3))]:
                    f = tommy(r, h=r.uniform(1.66, 1.76), turn=r.uniform(-0.7, 0.5), nod=r.uniform(-0.05, 0.1), arms=((0.05, 0.2), (0.05, 0.2)), muetze=r.random() < 0.8)
                    I.put(g, f, xl + dx + r.uniform(-0.03, 0.03), -1.06, 1.12, -math.pi / 2 + r.uniform(-0.25, 0.25))
            I.put(g, landsturm_neu(r), LG + 0.62, -0.55 + 0.5 * (v == 1), 1.12, -math.pi / 2 + (0.5, -0.3, 0.9)[v])
            self.m_leute.append(R.mesh(g))
    def bild(self, xf, y=0.0, z=0.0, t=0.0, v=0.0, dampf=0.45):
        R = self.R; R.draw(self.m_lok, I.place(xf, y, z, math.pi))
        for w in range(self.n):
            M = I.place(xf - self.S0 - w * self.TEIL, y, z, math.pi); R.draw(self.m_wagen, M); R.draw(self.m_leute[w % 3], M)
        if dampf > 0: rauch(R, self.m_dampf, (xf - 1.2, y, z + 4.1), v, t, dampf)
    def luke(self, xf, w, k=0, y=0.0):
        """Weltort der Luke k (0 = vordere) an der Nordseite von Wagen w."""
        return (xf - self.S0 - w * self.TEIL - (1.55, LG - 1.55)[k], y + 1.35, 2.7)
    def posten(self, xf, w, y=0.0):
        return (xf - self.S0 - w * self.TEIL - LG - 0.62, y + 0.6, 3.0)

# ------------------------------------------------------------------------------------------------ die Plaetze
class Reise:
    def __init__(self, R):
        self.R = R; self._zug = None; self._gz = None; self._fertig = set(); self.m_wolken = None
    @property
    def zug(self):
        if self._zug is None: self._zug = Zug(self.R)
        return self._zug
    def bauen(self, ort):
        if ort not in self._fertig: getattr(self, "_" + ort)(); self._fertig.add(ort)
        if self.m_wolken is None: self.m_wolken = self.R.mesh(wolken(3)); self.m_decke = self.R.mesh(wolken(5, 150, 0.5, 1.9))
    def himmel(self, cam, mesh, alpha=0.8):
        e = cam.eye; self.R.draw(mesh, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=alpha, lit=0.0, depth_write=False)

    # ---------------------------------------------------------------------------------------- Lechfeld: die Stricke
    def _lech(self):
        R = self.R; r = np.random.default_rng(1918); g = Geo()
        boden(g, -800, -600, 800, 600, (0.33, 0.36, 0.22), 12.0, 0.0, 0.07, col2=(0.44, 0.40, 0.25), col3=(0.27, 0.31, 0.19)); boden(g, -30, -16, 30, 22, (0.37, 0.34, 0.23), 1.0, 0.03, 0.09, col2=(0.31, 0.27, 0.19))
        for i in range(14): haus(g, -230 + (i % 7) * 46.0, 120 + (i // 7) * 34.0, 9.0, 36.0, 3.2, 90.0, (0.50, 0.42, 0.30), (0.22, 0.22, 0.23), fenster=False)        # Barackenlager
        for i in range(70): x, y = r.uniform(-650, 650), r.choice([-1, 1]) * r.uniform(70, 480); baum(g, x, y, r.uniform(2.2, 3.4), col=np.array((0.34, 0.33, 0.15)) * r.uniform(0.8, 1.15), h=2.6)
        for i in range(1100):
            x, y = r.uniform(-320, 320), r.uniform(-130, 130)
            if abs(x) < 31 and -17 < y < 23: continue
            g.sphere((x, y, 0.05), r.uniform(0.25, 0.6), np.array((0.40, 0.36, 0.20)) * r.uniform(0.7, 1.15), 0.0, 6, 4)
        # Ausgabe: Tisch laengs Nord–Sued, dahinter (Westen) Offizier und Feldwebel, davor (Osten) die Reihe
        tx, ty = -8.6, 8.0; g.box((tx - 0.45, ty - 1.3, 0.0), (tx + 0.45, ty + 1.3, 0.78), (0.44, 0.34, 0.20)); g.box((tx - 0.5, ty - 1.35, 0.78), (tx + 0.5, ty + 1.35, 0.82), (0.36, 0.27, 0.16))
        for k in range(7): ring(g, (tx + 0.02 * math.sin(k), ty - 0.85 + (k % 3) * 0.75, 0.86 + 0.05 * (k // 3)), 0.17, 0.022, HANF)
        g.box((tx - 2.6, ty + 1.9, 0.0), (tx - 1.2, ty + 2.9, 0.55), (0.44, 0.34, 0.20))
        for k in range(5): ring(g, (tx - 1.9 + 0.03 * k, ty + 2.4, 0.60 + 0.05 * k), 0.19, 0.022, HANF)
        of = sold(h=1.82, art=17, coat=tuple(c * 0.9 for c in front.FELDGRAU), arms=((0.1, 0.2), (1.35, 0.25))); sch = Geo(); sch.box((of.hr * 0.75, -of.hr * 0.75, of.hr * 0.36), (of.hr * 1.5, of.hr * 0.75, of.hr * 0.43), (0.06, 0.06, 0.07)); I.add(of, sch, of.Hd)
        I.put(g, of, tx - 1.5, ty - 0.9, 0.0, 0.15); self.l_offizier = (tx - 1.5, ty - 0.9, 1.78)
        fw = sold(h=1.78, art=21, arms=((1.2, 0.5), (1.2, 0.5))); M = I.place(tx - 0.95, ty + 0.35, 0.0, 0.0); I.add(g, fw, M); h_ = welt(M, fw.hands[1]); ring(g, (h_[0] + 0.1, h_[1], h_[2] - 0.02), 0.15, 0.02, HANF)
        for k in range(11):
            wz = k == 3; f = sold(h=1.72 if wz else r.uniform(1.66, 1.82), wenzl=wz, turn=0.55 if wz else r.uniform(-0.3, 0.3), arms=((0.9, 1.0), (0.9, 1.0)) if k == 0 else ((0.05, 0.1), (0.05, 0.1)))
            x = tx + 1.15 + k * 0.92; y = ty + 0.35 + 0.12 * math.sin(k * 1.7); I.put(g, f, x, y, 0.0, math.pi)
            if wz: self.l_wenzl = (x, y, 1.64)
        for (px, py) in ((-12.5, 3.0), (-13.5, 12.0), (12.5, 12.5), (-2.0, 15.5), (14.0, 4.5)):                              # Gewehrpyramiden, Kisten, Karren
            for k in range(3): a_ = k * 2.094 + px; gewehr(g, I.tr(px + 0.30 * math.cos(a_), py + 0.30 * math.sin(a_), 0.55) @ I.rz(a_ + math.pi) @ I.ry(-1.25))
        for (px, py, k_) in ((-11.0, 9.5, 0.9), (-11.3, 10.6, 0.7), (-10.2, 11.2, 0.8), (6.0, 14.0, 0.8)): g.box((px, py, 0.0), (px + k_ * 1.5, py + k_, k_ * 0.6), np.array((0.44, 0.34, 0.20)) * r.uniform(0.85, 1.1))
        kx, ky = -14.5, 6.0; g.box((kx - 1.6, ky - 0.8, 0.75), (kx + 1.6, ky + 0.8, 0.85), HOLZ); g.box((kx - 1.6, ky - 0.8, 0.85), (kx + 1.6, ky - 0.74, 1.35), HOLZ); g.box((kx - 1.6, ky + 0.74, 0.85), (kx + 1.6, ky + 0.8, 1.35), HOLZ); I.limb(g, (kx + 1.6, ky, 0.8), (kx + 4.0, ky, 0.35), 0.04, 0.04, HOLZ, 6)
        for sd in (-1, 1): I.limb(g, (kx, ky + sd * 0.86, 0.62), (kx, ky + sd * 0.94, 0.62), 0.62, 0.62, (0.22, 0.17, 0.12), 16)
        for k in range(9): ring(g, (kx - 1.1 + (k % 5) * 0.55, ky - 0.3 + (k // 5) * 0.6, 0.90), 0.20, 0.024, HANF)
        # Dreiergruppen: drei Mann, EIN Strick mit Schlinge
        self.l_trios = []; S = Geo()
        for j, (cx, cy, dr) in enumerate(((0.0, 0.0, 0.0), (4.4, 3.6, 0.25), (-4.6, 4.2, -0.2), (8.6, 1.6, 0.1), (3.6, 11.8, -0.1), (9.4, 8.2, 0.3))):
            for k in (-1, 0, 1):
                arms = ((0.15, 0.3), (1.30, 0.75)) if k == 0 else ((0.1, 0.2), (0.1, 0.2)); f = sold(h=r.uniform(1.68, 1.80), turn=-0.75 * k, nod=0.12 if k else 0.05, arms=arms)
                x = cx + k * 0.78 * math.cos(dr) + (0.0 if k else 0.0); y = cy + k * 0.78 * math.sin(dr) + (0.22 if k else 0.0); M = I.place(x, y, 0.0, -math.pi / 2 + dr - 0.35 * k); I.add(g, f, M)
                if k == 0:
                    h_ = welt(M, f.hands[1]); c = schlinge(S, (h_[0], h_[1] - 0.03, h_[2] + 0.02), 0.15 if j == 0 else 0.13, 0.20, emi=0.22 if j == 0 else 0.1, dick=0.016 if j == 0 else 0.013)
                    hl = welt(M, f.hands[0]); ring(S, (hl[0], hl[1], hl[2] - 0.05), 0.12, 0.02, HANF, 0.1); self.l_trios.append(((cx, cy, 1.25), c))
        I.add(g, S, np.eye(4)); self.m_lech = R.mesh(g)
        k = Geo(); kamm(k, (0, 0), 950.0, 0, 360, lambda az: 9.0 + 14.0 * rausch1(az * 16.0, 23.0, 41), (0.47, 0.52, 0.50), col_oben=(0.40, 0.46, 0.44), n=300); self.m_lkul = R.mesh(k)
    def lech_licht(self):
        self.R.env = dict(sunDir=(0.3, -0.5, 0.81), sunCol=(0.38, 0.38, 0.40), skyCol=(0.60, 0.64, 0.70), gndCol=(0.30, 0.31, 0.32), fogCol=(0.62, 0.65, 0.69), zenith=(0.50, 0.54, 0.60), stars=0.0); self.R.lights = []
    def lech_bild(self, cam, t=0.0):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0028); self.himmel(cam, self.m_decke, 0.5); R.draw(self.m_lkul, lit=0.0); R.draw(self.m_lech)

    # ---------------------------------------------------------------------------------------- Gueterbahnhof, Nacht zum 21. Oktober
    def _gbf(self):
        R = self.R; r = np.random.default_rng(21); g = Geo()
        boden(g, -400, -300, 400, 300, (0.20, 0.20, 0.19), 12.0, 0.0, 0.08, col2=(0.16, 0.17, 0.15)); gleis(g, -260, 260, 0.0); gleis(g, -260, 260, 6.0); gleis(g, -260, 260, 11.0)
        g.box((-80, -11.0, 0.0), (60, -1.75, 1.0), (0.50, 0.48, 0.44)); g.box((-80, -1.9, 1.0), (60, -1.75, 1.02), (0.70, 0.68, 0.62))                          # Laderampe auf Hoehe des Wagenbodens
        boden(g, -80, -11.0, 60, -1.9, (0.46, 0.44, 0.40), 1.0, 1.01, 0.07)
        sx0, sx1 = 14.0, 48.0; g.box((sx0, -10.6, 1.0), (sx1, -5.2, 5.2), (0.46, 0.33, 0.24)); g.quads([[(sx0 - 0.6, -11.4, 5.0), (sx1 + 0.6, -11.4, 5.0), (sx1 + 0.6, -7.9, 6.6), (sx0 - 0.6, -7.9, 6.6)], [(sx1 + 0.6, -3.2, 5.0), (sx0 - 0.6, -3.2, 5.0), (sx0 - 0.6, -7.9, 6.6), (sx1 + 0.6, -7.9, 6.6)]], (0.16, 0.16, 0.17))
        for xs in np.arange(sx0 + 4, sx1, 8.5): g.box((xs - 1.3, -10.66, 1.0), (xs + 1.3, -10.6, 3.6), (0.26, 0.19, 0.13)); g.box((xs - 1.3, -5.2, 1.0), (xs + 1.3, -5.14, 3.6), (0.26, 0.19, 0.13))
        g.box((sx0 - 0.06, -9.9, 3.6), (sx0, -5.9, 4.5), (0.90, 0.88, 0.80)); schrift(g, "Güterabfertigung", 0.50, (sx0 - 0.09, -7.9, 3.78), (0, 1, 0), (0, 0, 1), (0.08, 0.08, 0.09), font="LiberationSerif-Bold.ttf")
        self.g_lampen = []
        for xs in (-34.0, -6.0, 9.0):
            I.limb(g, (xs, -8.6, 1.0), (xs, -8.6, 5.0), 0.06, 0.045, (0.10, 0.11, 0.11)); g.box((xs - 0.05, -8.6, 4.9), (xs + 0.05, -7.6, 5.0), (0.10, 0.11, 0.11)); g.box((xs - 0.16, -7.8, 4.5), (xs + 0.16, -7.48, 4.9), (1.0, 0.82, 0.50), 2.6); self.g_lampen.append((xs, -7.64, 4.4))
        for (x0_, y_) in ((-70.0, 6.0), (-59.9, 6.0), (-20.0, 11.0), (-9.9, 11.0), (0.2, 11.0), (40.0, 6.0)): I.add(g, _gwagen(), I.tr(x0_, y_, 0.0))            # abgestellte Gueterwagen
        for i in range(14):
            x_, y_ = r.uniform(-60, 10), r.uniform(-10.4, -9.2); k_ = r.uniform(0.5, 0.9)
            if abs(x_ + 2.0) < 6.0: continue
            g.box((x_, y_, 1.0), (x_ + k_ * 1.4, y_ + k_, 1.0 + k_ * 0.8), np.array((0.44, 0.34, 0.20)) * r.uniform(0.8, 1.1))
        for i in range(34):                                                        # Mannschaft auf der Rampe, unterwegs zu den Tueren; Tornister auf dem Ruecken
            x_, y_ = r.uniform(-52, 8), r.uniform(-7.6, -2.6)
            if abs(x_ + 2.0) < 2.2 and y_ < -4.0: continue
            f = tornister(sold(h=r.uniform(1.66, 1.82), step=r.uniform(-0.8, 0.8), lean=0.05, arms=((r.uniform(0.0, 0.5), 0.3), (r.uniform(0.0, 0.5), 0.3)))); I.put(g, f, x_, y_, 1.0, math.pi / 2 + r.uniform(-0.7, 0.7))
        # Wenzl vorn an der Rampe: Manteltaschen voller Aepfel, Zigarettenschachtel in der Brusttasche, Tuete Bonbons in der Hand
        w = tornister(sold(h=1.72, wenzl=True, nah=True, turn=0.25, arms=((1.15, 1.35), (0.95, 1.5)), spread=0.12)); E = Geo(); s = w.s
        for sd in (1, -1):
            E.box((0.10 * s, sd * 0.11 * s - 0.085, 0.80 * s), (0.215 * s, sd * 0.11 * s + 0.085, 0.94 * s), tuple(c * 0.93 for c in front.FELDGRAU))
            for k, (dx, dy, dz) in enumerate(((0.0, -0.045, 0.0), (0.0, 0.04, 0.01), (-0.03, 0.0, 0.035), (0.03, 0.0, 0.03))): E.sphere((0.16 * s + dx, sd * 0.11 * s + dy, 0.955 * s + dz), 0.042, ((0.78, 0.16, 0.10), (0.80, 0.62, 0.16), (0.62, 0.70, 0.20), (0.82, 0.24, 0.12))[(k + (sd > 0)) % 4], 0.0, 10, 7)
        E.box((0.165 * s, 0.05, 1.27 * s), (0.20 * s, 0.13, 1.39 * s), (0.93, 0.92, 0.88)); E.box((0.166 * s, 0.05, 1.33 * s), (0.203 * s, 0.13, 1.36 * s), (0.70, 0.16, 0.12))
        hl, hr_ = np.asarray(w.hands[0]), np.asarray(w.hands[1]); E.sphere(tuple(hl + (0.03, 0.0, 0.06)), 0.05, (0.80, 0.15, 0.10), 0.0, 12, 8); I.limb(E, tuple(hl + (0.03, 0.0, 0.10)), tuple(hl + (0.035, 0.0, 0.135)), 0.006, 0.004, (0.25, 0.18, 0.10), 5)
        E.revolve([(0.035, -0.04), (0.075, 0.10), (0.07, 0.11)], 10, (0.93, 0.92, 0.88), 0.0, tuple(hr_ + (0.03, 0.0, 0.0)))
        for k in range(7): a = k * 0.9; E.sphere(tuple(hr_ + (0.03 + 0.04 * math.cos(a) * (k > 0), 0.04 * math.sin(a) * (k > 0), 0.115 + 0.012 * (k == 0))), 0.022, ((0.85, 0.20, 0.18), (0.95, 0.80, 0.25), (0.35, 0.65, 0.30), (0.95, 0.55, 0.20))[k % 4], 0.25, 8, 6)
        I.add(w, E, np.eye(4)); wx, wy = -2.0, -6.6; I.put(g, w, wx, wy, 1.0, -math.pi / 2 + 0.25); self.g_wenzl = (wx, wy, 1.0 + 1.64); self.g_mitte = (wx, wy, 2.3)
        self.m_gbf = R.mesh(g); k = Geo(); kamm(k, (0, 0), 700.0, 0, 360, lambda az: 8.0 + 16.0 * rausch1(az * 14.0, 19.0, 51) + 9.0 * (rausch1(az * 14.0, 4.0, 52) > 0.62), (0.035, 0.045, 0.07), col_oben=(0.03, 0.04, 0.065), n=300); self.m_gkul = R.mesh(k)
        self.g_xf = -58.0
    def gbf_licht(self):
        self.R.env = dict(sunDir=(0.3, -0.4, 0.86), sunCol=(0.30, 0.38, 0.58), skyCol=(0.16, 0.21, 0.36), gndCol=(0.05, 0.062, 0.10), fogCol=(0.028, 0.040, 0.075), zenith=(0.008, 0.013, 0.030), stars=0.25)
        self.R.lights = [(p, 15.0, (2.6, 1.85, 1.0)) for p in self.g_lampen]
    def gbf_bild(self, cam, t=0.0):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0022); R.draw(self.m_gkul, lit=0.0); R.draw(self.m_gbf); self.zug.bild(self.g_xf, t=t, v=0.0, wer="guck", dampf=0.4)

    # ---------------------------------------------------------------------------------------- Rhein bei Ruedesheim, Niederwalddenkmal
    DENKMAL = (70.0, 352.0); WASSER = -3.2; SCHLEPP_Y = -29.0 if drei.LOOK is False else -74.0          # Runde 7: Schleppzug weiter drauszen im Strom (zog vorher dicht vor der Kamera vorbei: Hast 11)
    @staticmethod
    def rhein_h(x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); s = np.sin(np.clip((y - 46.0) / 330.0, 0, 1) * math.pi / 2) ** 1.1; s2 = np.clip((y - 400.0) / 400.0, 0, 1)
        fl = np.clip(1.25 - np.hypot(x - 70.0, y - 355.0) / 62.0, 0, 1); fl = fl * fl * (3 - 2 * fl)
        h = 124.0 * s * (0.90 + 0.20 * front._rausch(x, y, 260.0, 61)) + 9.0 * s * (front._rausch(x, y, 55.0, 62) - 0.5) + 62.0 * s2 * (0.8 + 0.4 * front._rausch(x, y, 180.0, 65))
        h = h * (1 - fl) + 123.0 * fl; ufer = np.clip((-y - 7.0) / 7.0, 0, 1) * -3.2
        return np.where(y < 46.0, ufer, h)
    def _rhein(self):
        """Rheintal am Morgen (SCHEMATISCH): Strom mit Schleppzug, Uferbahn, Ort mit Kirche, Burgruine am Hang, Weinberge in Terrassen laengs der
        Hoehenlinien (gedeckte Herbstfarben, keine Schachbrettfelder), Wald auf der Hoehe, das Denkmal frei gegen den Himmel, Dunstschichten."""
        R = self.R; r = np.random.default_rng(1883); g = Geo(); H = self.rhein_h; mx, my = self.DENKMAL; zm = float(H(mx, my)); self.r_zm = zm; WZ = self.WASSER
        def hang(x0, x1, y0, y1, st, aus=None):
            X = np.linspace(x0, x1, int(round((x1 - x0) / st)) + 1); Y = np.linspace(y0, y1, int(round((y1 - y0) / st)) + 1); XX, YY = np.meshgrid(X, Y); ZZ = H(XX, YY)
            F = np.array(((0.50, 0.44, 0.23), (0.42, 0.43, 0.22), (0.52, 0.38, 0.20), (0.47, 0.47, 0.25), (0.40, 0.37, 0.22)))            # gedeckt: Ocker, Oliv, Rostbraun, Gelbgruen, Braun
            n1 = np.clip(front._rausch(XX, YY, 130.0, 67) * 1.3 - 0.15, 0, 0.999) * 4.0; i0 = n1.astype(int); fr = (n1 - i0)[..., None]; C = F[i0] * (1 - fr) + F[np.minimum(i0 + 1, 4)] * fr
            pz = np.floor((XX + 0.55 * ZZ) / 64.0 + 0.5 * front._rausch(XX, YY, 210.0, 68)); hs = np.modf(np.abs(np.sin(pz * 127.1) * 43758.5453))[0]; C = C * (0.93 + 0.14 * hs[..., None])    # Parzellen: nur leichte Helligkeitsstufen
            C = C * (1.0 + 0.10 * np.sin(ZZ * (2 * math.pi / 4.6)))[..., None] * (0.94 + 0.12 * front._rausch(XX, YY, 9.0, 64)[..., None])                                       # Rebzeilen laengs der Hoehenlinien (breit, weich)
            tw = np.modf(ZZ / 13.0 + 0.25 * front._rausch(XX, YY, 220.0, 69))[0]; mauer = np.clip(1.0 - np.abs(tw - 0.07) / 0.07, 0, 1)[..., None] * ((ZZ > 4.0) & (ZZ < 99.0))[..., None]
            C = C * (1 - mauer) + np.array((0.40, 0.37, 0.32)) * mauer                                                                                                        # Terrassenmauern
            wd = np.clip((ZZ[..., None] - 98.0) / 8.0, 0, 1); wn = front._rausch(XX, YY, 16.0, 66)[..., None]; C = C * (1 - wd) + (np.array((0.20, 0.24, 0.11)) * (1 - wn) + np.array((0.36, 0.28, 0.12)) * wn) * wd
            lw = np.clip(1.15 - np.hypot(XX - mx, YY - my) / 62.0, 0, 1)[..., None]; C = C * (1 - lw) + np.array((0.36, 0.40, 0.22)) * lw                                         # Lichtung am Denkmal
            fs = np.clip(1.0 - (ZZ[..., None] - 1.0) / 5.0, 0, 1); C = C * (1 - fs) + np.array((0.38, 0.40, 0.24)) * fs
            P = np.stack([XX, YY, ZZ], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
            if aus is not None: m_ = Q[:, :, 0].mean(1); n_ = Q[:, :, 1].mean(1); k_ = ~((m_ > aus[0]) & (m_ < aus[1]) & (n_ > aus[2]) & (n_ < aus[3])); Q, CQ = Q[k_], CQ[k_]
            g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        hang(-420, 480, 46, 430, 2.5); hang(-1500, 1500, 46, 1000, 12.5, aus=(-420, 480, 46, 430))
        boden(g, -1500, -14, 1500, 46, (0.38, 0.40, 0.24), 2.0, 0.0, 0.07, col2=(0.44, 0.40, 0.29), hoehe=lambda x, y: H(x, y))                                   # Uferstreifen
        # Strom: am Nordufer dunkel (Spiegelung des Ufers), zur Mitte hell wie der Himmel; Wellenzuege als weiche, in x gestreckte Flecken
        Yk = np.array([-700, -520, -400, -300, -220, -160, -120, -90, -70, -56, -46, -38, -32, -27, -23, -20, -17, -14.0]); X = np.linspace(-1500, 1500, 501); XX, YY = np.meshgrid(X, Yk)
        u = np.clip((-14.0 - YY) / 26.0, 0, 1); u = (u * u * (3 - 2 * u))[..., None]; C = np.array((0.27, 0.31, 0.27)) * (1 - u) + np.array((0.60, 0.63, 0.64)) * u
        C = C * (0.93 + 0.14 * front._rausch(XX * 0.12, YY, 2.6, 75)[..., None]) * (0.96 + 0.08 * front._rausch(XX * 0.3, YY, 9.0, 76)[..., None])
        P = np.stack([XX, YY, np.full_like(XX, WZ)], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gw_ = Geo() if drei.LOOK else g; gw_.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]])); self.m_wasser = R.mesh(gw_) if drei.LOOK else None
        gz = Geo()                                                                 # Glanz auf dem Wasser: linsenfoermige helle Streifen, mit dem Abstand von der Kamerabahn (y = -50) breiter – nie duenner als ~2 Pixel
        for i in range(170):
            x, y = r.uniform(-40, 380), r.uniform(-47.5, -17.5); d = y + 50.0; w = 0.22 + 0.034 * d; l = r.uniform(5, 20) * (0.6 + d / 30.0); zz = WZ + 0.03
            gz.tris([[(x - l / 2, y, zz), (x - l / 4, y - w / 2, zz), (x - l / 4, y + w / 2, zz)], [(x + l / 2, y, zz), (x + l / 4, y + w / 2, zz), (x + l / 4, y - w / 2, zz)]], (1.0, 0.93, 0.80), 0.0)
            gz.quads([[(x - l / 4, y - w / 2, zz), (x + l / 4, y - w / 2, zz), (x + l / 4, y + w / 2, zz), (x - l / 4, y + w / 2, zz)]], (1.0, 0.93, 0.80), 0.0)
        self.m_glanz = R.mesh(gz)
        gleis(g, -900, 900, 0.0, 0.0, 0.0); boden(g, -900, 6.0, 900, 10.0, (0.58, 0.54, 0.46), 2.0, 0.03, 0.05)                                                 # Bahn (ohne Schwellen: flimmern im flachen Blick) und Uferstrasse
        g.box((-900, -7.4, -0.6), (900, -6.6, 0.45), (0.50, 0.47, 0.42))                                                                                        # Ufermauer
        for xs in np.arange(110.0, 345.0, 55.0): I.limb(g, (xs, 4.0, 0.0), (xs, 4.0, 7.5), 0.14, 0.10, (0.30, 0.22, 0.14), 6); g.box((xs - 0.9, 3.92, 6.7), (xs + 0.9, 4.08, 6.9), (0.30, 0.22, 0.14))
        farben = ((0.80, 0.75, 0.64), (0.74, 0.68, 0.56), (0.84, 0.80, 0.70), (0.68, 0.60, 0.48)); dach = ((0.27, 0.27, 0.31), (0.24, 0.25, 0.29), (0.40, 0.23, 0.18))
        global KAMIN_SAMMEL; KAMIN_SAMMEL = []
        for i in range(70):                                                        # Ort am Ufer (Sinnbild fuer Ruedesheim): dicht um die Kirche, nach Osten locker
            x = -180 + i * 7.4 + r.uniform(-1.5, 1.5); dicht = x < 175; y = r.choice([18.0, 30.0, 42.0] if x < 100 else [30.0, 42.0]) + r.uniform(-2, 2)
            if (not dicht and r.random() < 0.6) or abs(x - 120.0) < 12 and y > 24: continue
            haus(g, x, y, r.uniform(6.5, 8.5), r.uniform(8, 11), r.uniform(5.5, 8.0), r.choice([0.0, 90.0]), np.array(farben[int(r.integers(4))]) * r.uniform(0.9, 1.05), dach[int(r.integers(3))], z=float(H(x, y)))
        self.r_kamine = KAMIN_SAMMEL; KAMIN_SAMMEL = None
        kx, ky = 120.0, 34.0; g.box((kx - 3.5, ky - 3.5, 0), (kx + 3.5, ky + 3.5, 24), (0.76, 0.70, 0.58)); g.revolve([(5.2, 0.0), (0.05, 14.0)], 4, (0.25, 0.26, 0.30), 0.0, (kx, ky, 24.0)); haus(g, kx + 14.5, ky, 11, 22, 10, 90.0, (0.76, 0.70, 0.58), (0.25, 0.26, 0.30), fenster=False)
        if drei.LOOK:                                                              # Runde 7c: Kirche mit hohen Fenstern, Turmuhr, Schallluken, Kreuz (Sinnbild einer Dorfkirche, kein bestimmtes Vorbild)
            ws = (0.84, 0.78, 0.66); gl = (0.09, 0.10, 0.14)
            for i in range(5):
                xw = kx + 5.6 + i * 4.2
                for (yy, sd) in ((ky - 5.5, -1), (ky + 5.5, 1)):
                    P = lambda dx, dz, aus: (xw + dx * (-sd), yy + sd * aus, dz)
                    g.quads([[P(-0.85, 2.6, 0.03), P(0.85, 2.6, 0.03), P(0.85, 8.3, 0.03), P(-0.85, 8.3, 0.03)]], ws); g.quads([[P(-0.60, 2.9, 0.07), P(0.60, 2.9, 0.07), P(0.60, 7.6, 0.07), P(-0.60, 7.6, 0.07)]], gl)
                    g.tris([[P(-0.60, 7.6, 0.07), P(0.60, 7.6, 0.07), P(0.0, 8.15, 0.07)]], (0.30, 0.36, 0.44), 0.08)
            for (ax, ay, nx, ny) in ((kx, ky - 3.5, 0, -1), (kx - 3.5, ky, -1, 0), (kx + 3.5, ky, 1, 0)):
                ux, uy = -ny, nx
                def Q(du, z0_, z1_, aus, c, e=0.0, ax=ax, ay=ay, nx=nx, ny=ny, ux=ux, uy=uy): g.quads([[(ax + ux * -du + nx * aus, ay + uy * -du + ny * aus, z0_), (ax + ux * du + nx * aus, ay + uy * du + ny * aus, z0_), (ax + ux * du + nx * aus, ay + uy * du + ny * aus, z1_), (ax + ux * -du + nx * aus, ay + uy * -du + ny * aus, z1_)]], c, e)
                Q(1.35, 15.2, 17.9, 0.04, (0.90, 0.88, 0.80)); Q(0.10, 16.5, 17.6, 0.08, (0.10, 0.10, 0.10)); Q(0.55, 16.45, 16.62, 0.08, (0.10, 0.10, 0.10))          # Zifferblatt mit Zeigern (zehn nach zwoelf waere Zufall: steht auf drei Uhr – Zeiger schlicht)
                for du in (-0.9, 0.9): g.quads([[(ax + ux * (du - 0.5) + nx * 0.04, ay + uy * (du - 0.5) + ny * 0.04, 19.4), (ax + ux * (du + 0.5) + nx * 0.04, ay + uy * (du + 0.5) + ny * 0.04, 19.4), (ax + ux * (du + 0.5) + nx * 0.04, ay + uy * (du + 0.5) + ny * 0.04, 22.4), (ax + ux * (du - 0.5) + nx * 0.04, ay + uy * (du - 0.5) + ny * 0.04, 22.4)]], (0.20, 0.17, 0.14))
                Q(3.56, 23.4, 24.0, 0.06, (0.62, 0.57, 0.48)); Q(3.56, 13.6, 14.0, 0.06, (0.62, 0.57, 0.48))
            g.box((kx - 0.09, ky - 0.09, 37.6), (kx + 0.09, ky + 0.09, 40.4), (0.62, 0.52, 0.24)); g.box((kx - 0.75, ky - 0.09, 39.2), (kx + 0.75, ky + 0.09, 39.4), (0.62, 0.52, 0.24)); g.sphere((kx, ky, 37.9), 0.34, (0.62, 0.52, 0.24), 0.0, 10, 6)
        # Burgruine auf einem Hangsporn (Sinnbild): Bergfried mit ausgebrochener Krone, Rundturm, Mauerreste
        bx, by = 95.0, 150.0; bz = float(H(bx, by)); bs = (0.47, 0.42, 0.35); g.box((bx - 14, by - 9, bz - 9), (bx + 15, by + 9, bz + 1.0), tuple(c * 0.9 for c in bs)); g.box((bx - 4.5, by - 4.5, bz), (bx + 4.5, by + 4.5, bz + 21), bs)
        for (ux, uy, hh) in ((-4.5, -4.5, 3.5), (1.5, -4.5, 2.0), (-4.5, 1.5, 1.2)): g.box((bx + ux, by + uy, bz + 21), (bx + ux + 3.0, by + uy + 3.0, bz + 21 + hh), bs)
        I.limb(g, (bx + 12, by - 5, bz - 2), (bx + 12, by - 5, bz + 12), 3.4, 3.2, tuple(c * 0.94 for c in bs), 12); g.box((bx - 13, by - 8.6, bz), (bx + 12, by - 7.6, bz + 6.5), bs); g.box((bx - 13, by - 8.6, bz + 6.5), (bx - 6, by - 7.6, bz + 9.5), bs); g.box((bx - 13.5, by - 8, bz), (bx - 12.5, by + 8, bz + 4.5), tuple(c * 0.9 for c in bs))
        for i in range(2100):                                                      # Wald auf der Hoehe (um das Denkmal frei)
            x, y = r.uniform(-1450, 1450), r.uniform(250, 980); z = float(H(x, y))
            if z < 101 or math.hypot(x - mx, y - my) < 84: continue
            rr = r.uniform(5.5, 9.0); cc_ = np.array(((0.21, 0.26, 0.11), (0.36, 0.30, 0.12), (0.42, 0.27, 0.10), (0.25, 0.29, 0.12))[int(r.integers(4))]) * r.uniform(0.8, 1.12); _kugel(g, (x, y, z + rr * 0.8), rr, cc_, x * 3.1 + y)
        for i in range(260):                                                       # Obstbaeume und Buesche an Wegen und Mauern
            x, y = r.uniform(-400, 460), r.uniform(48, 290)
            if math.hypot(x - bx, y - by) < 20: continue
            rr = r.uniform(2.0, 3.8); cc_ = np.array(((0.25, 0.29, 0.13), (0.42, 0.34, 0.14), (0.33, 0.34, 0.15))[int(r.integers(3))]) * r.uniform(0.8, 1.12); _kugel(g, (x, y, float(H(x, y)) + rr * 0.7), rr, cc_, x * 3.1 + y, stamm=True)
        for i in range(26):
            x = r.uniform(-300, 420); pappel(g, x, 12.5 + r.uniform(-0.8, 0.8), r.uniform(11, 16), col=np.array((0.36, 0.34, 0.14)) * r.uniform(0.85, 1.1))
        # Niederwalddenkmal (Sinnbild, ueberhoeht): gestufter Sockel, Germania mit erhobener Krone und Schwert, Blick nach Sueden – dunkel, als Umriss gegen den Himmel
        st = (0.40, 0.37, 0.32); br = (0.15, 0.17, 0.14); q = Geo(); z = -2.0; k_ = 1.3
        q.box((-24, -12, z), (24, 14, z + 7), st); q.box((-15, -9, z + 7), (15, 10, z + 19), tuple(c * 0.96 for c in st)); q.box((-16, -10, z + 19), (16, 11, z + 20.5), st)
        q.box((-7.5, -6, z + 20.5), (7.5, 7, z + 39), st); q.box((-8.5, -7, z + 39), (8.5, 8, z + 40.6), st); q.box((-11, -9.3, z + 9), (11, -8.9, z + 17), (0.20, 0.22, 0.18))
        for sd in (-1, 1): q.revolve([(2.4, 0.0), (1.5, 5.0), (0.9, 8.5)], 10, br, 0.0, (sd * 19.5, -9.5, z + 7)); q.sphere((sd * 19.5, -9.5, z + 16.4), 1.2, br, 0.0, 8, 6)
        zf = z + 40.6; q.revolve([(4.6, 0.0), (3.6, 6.0), (2.5, 10.5), (2.9, 13.0), (2.2, 15.2)], 14, br, 0.0, (0, 0, zf)); q.sphere((0, 0, zf + 17.0), 1.7, br, 0.0, 12, 8)
        I.limb(q, (2.3, 0, zf + 14.2), (5.0, -0.5, zf + 20.5), 0.75, 0.55, br, 8); ring(q, (5.2, -0.5, zf + 21.6), 1.1, 0.34, (0.40, 0.36, 0.20))
        I.limb(q, (-2.3, 0, zf + 14.2), (-4.2, -0.8, zf + 8.5), 0.75, 0.55, br, 8); I.limb(q, (-4.3, -1.0, zf + 11.5), (-4.7, -1.2, zf + 0.5), 0.34, 0.20, br, 6)
        I.add(g, q, I.place(mx, my, zm, 0.0, k_)); self.r_denkmal = (mx, my, zm + (zf + 9.0) * k_); self.m_rhein = R.mesh(g)
        # Fernkulissen im Dunst: zwei Ringe, der fernere blasser
        k = Geo(); kamm(k, (0, 0), 3600.0, 0, 360, lambda az: 230.0 + 210.0 * rausch1(az * 50.0, 420.0, 71) + 60.0 * rausch1(az * 50.0, 90.0, 72), (0.80, 0.74, 0.66), col_oben=(0.70, 0.70, 0.70), n=300); self.m_rkul = R.mesh(k)
        k = Geo(); kamm(k, (0, 0), 2100.0, 0, 360, lambda az: 120.0 + 150.0 * rausch1(az * 30.0, 260.0, 73) + 40.0 * rausch1(az * 30.0, 60.0, 74), (0.70, 0.66, 0.56), col_oben=(0.50, 0.52, 0.48), n=300); self.m_rkul2 = R.mesh(k)
        # Morgendunst: senkrechte Schleier quer zum Blick, viele duenne Lagen (unten dicht, nach oben auslaufend) – (Netz, Staerke)
        self.m_dunst = []
        def schleier(y, za, hoehen, al):
            for hh in hoehen: q = Geo(); q.quads([[(-1500, y, za), (1500, y, za), (1500, y, za + hh), (-1500, y, za + hh)]], (1.0, 0.92, 0.80), 0.0); self.m_dunst.append((R.mesh(q), al))
        (schleier(-15.5, WZ, [0.35 * 1.12 ** k for k in range(24)], 0.021) if drei.LOOK else schleier(-15.5, WZ, [0.5 * 1.32 ** k for k in range(7)], 0.07)); schleier(50.0, -1.0, [5.0 * 1.2 ** k for k in range(13)], 0.045); schleier(215.0, 60.0, [22.0 + 3.2 * k for k in range(11)], 0.035); schleier(440.0, 100.0, [30.0 + 5.0 * k for k in range(10)], 0.04)
        self.m_rwolk = R.mesh(wolken(7, 26, 0.0, 1.3, (1.0, 0.90, 0.78)))
        # Schleppzug stromab (nach -x): Dampfschlepper, Trosse, langer Lastkahn; Ursprung = Bug des Schleppers auf der Wasserlinie
        s = Geo(); sw = (0.09, 0.09, 0.10); s.box((1.6, -2.0, -0.4), (14.0, 2.0, 1.0), sw); s.tris([[(1.6, -2.0, 1.0), (1.6, 2.0, 1.0), (-0.8, 0, 1.15)], [(1.6, -2.0, -0.4), (-0.8, 0, 1.15), (1.6, -2.0, 1.0)], [(1.6, 2.0, 1.0), (-0.8, 0, 1.15), (1.6, 2.0, -0.4)]], sw)
        s.box((1.6, -2.04, 0.0), (14.0, 2.04, 0.22), (0.46, 0.14, 0.10)); s.box((1.4, -2.1, 1.0), (14.1, 2.1, 1.14), (0.30, 0.24, 0.17)); s.box((5.6, -1.15, 1.0), (11.4, 1.15, 2.2), (0.56, 0.50, 0.40)); s.box((5.8, -1.0, 2.2), (7.6, 1.0, 3.6), (0.62, 0.56, 0.44)); s.box((5.6, -1.15, 3.6), (7.8, 1.15, 3.72), (0.24, 0.20, 0.17)); s.box((5.75, -0.8, 2.75), (5.80, 0.8, 3.35), (0.10, 0.12, 0.16)); I.limb(s, (9.4, 0, 2.2), (9.4, 0, 5.4), 0.48, 0.44, sw, 12); I.limb(s, (9.4, 0, 4.5), (9.4, 0, 4.9), 0.50, 0.50, (0.56, 0.16, 0.12), 12)
        seil(s, [(14.0, 0, 1.0), (19.0, 0, 0.45), (25.0, 0, 0.45), (30.0, 0, 0.85)], 0.06, (0.30, 0.26, 0.20))
        s.box((30.0, -3.3, -0.4), (74.0, 3.3, 0.85), (0.15, 0.12, 0.10)); s.box((30.0, -3.34, 0.0), (74.0, 3.34, 0.2), (0.30, 0.13, 0.10)); s.box((33.0, -2.5, 0.85), (66.0, 2.5, 1.2), (0.36, 0.32, 0.25)); s.box((68.0, -1.9, 0.85), (72.5, 1.9, 2.5), (0.52, 0.42, 0.30)); s.box((67.8, -2.05, 2.5), (72.7, 2.05, 2.62), (0.24, 0.20, 0.17))
        I.limb(s, (31.5, 0, 0.85), (31.5, 0, 5.5), 0.10, 0.07, (0.30, 0.24, 0.17), 6)
        self.m_schlepp = R.mesh(s)
        # Abteil von innen (dunkel): Nordwand mit offenem Fenster, Gepaecknetz, Bank; der Mann vom Fenster nur als Umriss von hinten
        a = Geo(); dk = (0.030, 0.026, 0.024); hz = (0.075, 0.052, 0.034)
        for (x0, x1, z0, z1) in ((-3.2, 3.2, 0.9, 1.95), (-3.2, 3.2, 3.05, 3.4), (-3.2, -0.55, 1.95, 3.05), (0.55, 3.2, 1.95, 3.05)): a.box((x0, 1.32, z0), (x1, 1.40, z1), dk)
        for (x0, x1, z0, z1) in ((-0.62, 0.62, 1.90, 1.96), (-0.62, 0.62, 3.04, 3.10), (-0.62, -0.55, 1.9, 3.1), (0.55, 0.62, 1.9, 3.1)): a.box((x0, 1.28, z0), (x1, 1.33, z1), hz)
        a.box((-3.2, -1.4, 0.9), (3.2, 1.4, 1.05), dk); a.box((-3.2, -1.4, 3.3), (3.2, 1.4, 3.4), dk)
        for sd in (-1, 1): a.box((sd * 0.95 - 0.03, -1.4, 1.05), (sd * 0.95 + 0.03, 1.32, 3.3), dk); a.box((sd * 0.95 - sd * 0.42 - 0.21, -1.4, 1.05), (sd * 0.95 - sd * 0.42 + 0.21, 1.0, 1.50), hz); a.box((sd * 0.92 - sd * 0.25 - 0.22, -1.4, 2.72), (sd * 0.92 - sd * 0.25 + 0.22, 1.2, 2.75), hz); a.box((sd * 0.70 - 0.16, 0.1, 2.75), (sd * 0.70 + 0.16, 0.7, 3.02), (0.05, 0.04, 0.03))
        f = sold(h=1.74, arms=((0.15, 0.3), (1.75, 0.55)), lean=0.06, art=2); d = gedreht(f, math.pi / 2).data().copy(); d[:, 6:9] *= 0.13; d[:, 9] = 0.0; b = Geo(); I.add(b, d, I.tr(-0.45, 0.86, 1.05)); I.add(a, b, np.eye(4))
        f = sold(h=1.72, wenzl=True, lean=0.30, turn=0.3, arms=((2.5, 0.5), (0.75, 1.5)), spread=0.15); self.m_rwenzl = R.mesh(gedreht(f, -math.pi / 2)); self.r_fen = 1 * NA + 3
        self.m_abteil = R.mesh(a); self.r_mann = (-0.45, 0.86, 1.05 + 1.60)
    def rhein_licht(self):
        """Morgen: tiefe warme Sonne aus Ostsuedost (lange Schatten nach Westen), heller dunstiger Horizont."""
        import gemein; gemein.licht(self.R, sonne=(108.0, 13.0)); e = self.R.env; e["sunCol"] = (1.30, 0.92, 0.60); e["skyCol"] = (0.46, 0.50, 0.62); e["gndCol"] = (0.30, 0.27, 0.24); e["fogCol"] = (0.93, 0.84, 0.72); e["zenith"] = (0.34, 0.50, 0.74); self.R.lights = []
    def rhein_schatten(self):
        self.R.sonne([self.m_rhein], center=(140, 160, 40), radius=470.0, soft=0.5)
    @staticmethod
    def schlepp_x(t): return 219.0 - 2.0 * (t - 215.0)
    def rhein_bild(self, cam, t, xf, v=6.0, wer="wink", abteil=None):
        """abteil = x-Ort des Abteils (Kamera drinnen): dann wird der Zug nicht gezeichnet, nur die dunkle Kulisse des Abteils."""
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0006); self.himmel(cam, self.m_rwolk, 0.5); R.draw(self.m_rkul, lit=0.0, alpha=0.55); R.draw(self.m_rkul2, lit=0.0, alpha=0.75); R.draw(self.m_rhein)
        (R.draw(self.m_wasser, wasser=t) if self.m_wasser is not None else R.draw(self.m_glanz, lit=0.0, alpha=0.42, depth_write=False)); xs = self.schlepp_x(t); R.draw(self.m_schlepp, I.tr(xs, self.SCHLEPP_Y, self.WASSER))
        for m, al in reversed(self.m_dunst): R.draw(m, lit=0.0, alpha=al, depth_write=False)
        rauch(R, self.zug.m_dampf, (xs + 9.4, self.SCHLEPP_Y, self.WASSER + 5.4), -2.0, t, 0.45, rate=4.0, dauer=7.0, hell=0.45)
        if abteil is None:
            Z = self.zug; Z.bild(xf, t=t, v=v, wer=wer, dampf=0.5, leer=(self.r_fen,)); p = Z.fenster(xf, self.r_fen); R.draw(self.m_rwenzl, I.tr(p[0], -1.12, 1.0)); self.r_wenzl = (p[0], -1.6, 2.6)
        else: R.draw(self.m_abteil, I.tr(abteil, 0.0, 0.0))

    def rhein_welt(self, cam, t, dampf, fog=0.0006):
        """Rheintal ohne Zug (der kommt aus transport.py); dampf = Netz fuer den Rauch des Schleppers."""
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); self.himmel(cam, self.m_rwolk, 0.5); R.draw(self.m_rkul, lit=0.0, alpha=0.55); R.draw(self.m_rkul2, lit=0.0, alpha=0.75); R.draw(self.m_rhein)
        (R.draw(self.m_wasser, wasser=t) if self.m_wasser is not None else R.draw(self.m_glanz, lit=0.0, alpha=0.42, depth_write=False)); xs = self.schlepp_x(t); R.draw(self.m_schlepp, I.tr(xs, self.SCHLEPP_Y, self.WASSER))
        for m, al in reversed(self.m_dunst): R.draw(m, lit=0.0, alpha=al * (1 - ramp_(cam.eye[2], 60.0, 260.0)), depth_write=False)
        rauch(R, dampf, (xs + 9.4, self.SCHLEPP_Y, self.WASSER + 5.4), -2.0, t, 0.45, rate=4.0, dauer=7.0, hell=0.45)
        if drei.LOOK and cam.eye[2] < 200.0: kaminrauch(R, dampf, self.r_kamine, t, hell=0.78)                                  # Morgen: in den Haeusern wird gefeuert
    def aachen_welt(self, cam, t, xg, vg=0.8, fog=0.0011):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); self.himmel(cam, self.m_decke, 0.45); R.draw(self.m_akul, lit=0.0); R.draw(self.m_aachen); self._gz.bild(xg, self.YG, t=t, v=vg)
    def belg_welt(self, cam, fog=0.0026):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); R.draw(self.m_bkul, lit=0.0); R.draw(self.m_belg)
    def loewen_welt(self, cam, glut=0.0, fog=0.0030):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); R.draw(self.m_wkul, lit=0.0); R.draw(self.m_loewen)
        if glut > 0.003: R.draw(self.m_glut, alpha=min(0.98, glut), lit=0.0, depth_write=False)
    def schwellen(self, cam, ys=(0.0,), z=0.0, dunkel=1.0):
        """Schwellen nur nahe der Kamera (Abstand Auge–Gleis < ~55 m), mit dem Abstand weich ausgeblendet: aus der Hoehe liegt nur das ruhige Schotterband."""
        R = self.R; e = cam.eye
        if not hasattr(self, "m_schw"): self.m_schw = {}
        if dunkel not in self.m_schw: lang = getattr(self, "schw_lang", None); self.m_schw[dunkel] = R.mesh(schwellen_geo(dunkel=dunkel) if lang is None else schwellen_geo(lang[0], dunkel=dunkel, rand=lang[1], grund=lang[2]))
        if not hasattr(self, "m_schband"): self.m_schband = {}
        if dunkel not in self.m_schband:                                               # Schienen (15 cm) fallen aus der Hoehe unter Bildpunktgroesse und flimmern: ab ~45 m deckt sie ein Band in Schotter-Mischfarbe
            dg = Geo(); dg.box((-700.0, -1.05, 0.30), (700.0, 1.05, 0.345), tuple(c * dunkel * 0.95 for c in SCHOTTER)); self.m_schband[dunkel] = R.mesh(dg)
        for y in ys:
            d = math.hypot(e[1] - y, e[2] - z); a = 1.0 - ramp_(d, 24.0, 55.0); ad = ramp_(d, 40.0, 75.0)
            if ad > 0.004: R.draw(self.m_schband[dunkel], I.tr(round(float(cam.target[0]) / 50.0) * 50.0, y, z), alpha=min(0.999, ad))
            if a > 0.004: R.draw(self.m_schw[dunkel], I.tr(round(float(cam.target[0]) / 0.8) * 0.8, y, z), alpha=min(0.999, a))

    # ---------------------------------------------------------------------------------------- vor Aachen: der Gegenzug
    YG = -5.6                                                                   # Nachbargleis (Gleisabstand 5,6 m: knapp 3 m zwischen den Wagenwaenden)
    def _aachen(self):
        R = self.R; r = np.random.default_rng(52); g = Geo()
        # Runde 5 (Rueckmeldung „Landschaft“): statt einer gleichmaessig gruenen Flaeche eine Flur aus Streifenaeckern, Wiesen und Rainen (lechfeld.flurfarbe, stetig, keine
        # harten Kanten), dazu Hecken an Feldgrenzen und ein Feldweg neben der Bahn. ANGENOMMEN: Aufteilung der Flur (ortsueblich fuer das Aachener Vorland, keine Flurkarte).
        import lechfeld as LF_; Xa, Ya = np.meshgrid(np.arange(-900.0, 900.1, 5.0), np.arange(-700.0, 700.1, 5.0)); dreh = (lambda X_, Y_: (0.883 * X_ - 0.469 * Y_ + 4000.0, 0.469 * X_ + 0.883 * Y_ + 2500.0)) if drei.LOOK else (lambda X_, Y_: (X_ + 4000.0, Y_ + 2500.0))   # Runde 7d: Flur 28 Grad gegen die Bahn gedreht (ein Acker laengs der Gleise las sich als breite Piste)
        Ca = LF_.flurfarbe(*dreh(Xa, Ya), False) * np.array((0.96, 1.0, 0.92))
        wg = np.clip(1.0 - np.abs(Ya + 19.0) / 2.2, 0, 1)[..., None]; Ca = Ca * (1 - 0.85 * wg) + np.array((0.52, 0.46, 0.36)) * 0.85 * wg                                         # Feldweg laengs der Bahn
        Pa = np.stack([Xa, Ya, np.zeros_like(Xa)], -1); Qa = np.stack([Pa[:-1, :-1], Pa[:-1, 1:], Pa[1:, 1:], Pa[1:, :-1]], 2).reshape(-1, 4, 3); CQa = np.stack([Ca[:-1, :-1], Ca[:-1, 1:], Ca[1:, 1:], Ca[1:, :-1]], 2).reshape(-1, 4, 3)
        g.tris(np.concatenate([Qa[:, [0, 1, 2]], Qa[:, [0, 2, 3]]]), np.concatenate([CQa[:, [0, 1, 2]], CQa[:, [0, 2, 3]]])); boden(g, -900, -10.5, 900, 4.5, SCHOTTER, 3.0, 0.03, 0.06)
        if drei.LOOK:                                                                                                                # Runde 7d: an der Bahn dieselbe Flur fein gerastert (1,25 m) – im 5-m-Raster verliefen Gewanne und Raine zu Flecken
            Xf, Yf = np.meshgrid(np.arange(-620.0, 620.1, 1.25), np.arange(-170.0, 170.1, 1.25)); Cf = LF_.flurfarbe(*dreh(Xf, Yf), True) * np.array((0.96, 1.0, 0.92))
            xr_, yr_ = dreh(Xf, Yf); ack = np.clip((Cf[..., 0] - Cf[..., 1] + 0.03) * 14.0, 0, 1); kf_ = front._rausch(Xf + 91.0, Yf - 37.0, 1.6, 31); kg_ = front._rausch(Xf - 55.0, Yf + 12.0, 4.5, 32)
            Cf = Cf * (1.0 + 0.15 * ack * np.sin(yr_ * (2 * math.pi / 5.0)) + 0.11 * (kf_ - 0.5) + 0.08 * (kg_ - 0.5))[..., None]             # Ackerbeete auf Acker/Stoppel, feine Koernung ueberall
            wg = np.clip(1.0 - np.abs(Yf + 19.0) / 2.2, 0, 1)[..., None]; Cf = Cf * (1 - 0.85 * wg) + np.array((0.52, 0.46, 0.36)) * 0.85 * wg
            Pf = np.stack([Xf, Yf, np.full_like(Xf, 0.04)], -1); Qf = np.stack([Pf[:-1, :-1], Pf[:-1, 1:], Pf[1:, 1:], Pf[1:, :-1]], 2).reshape(-1, 4, 3); CQf = np.stack([Cf[:-1, :-1], Cf[:-1, 1:], Cf[1:, 1:], Cf[1:, :-1]], 2).reshape(-1, 4, 3)
            nb_ = ~((Qf[:, 0, 1] > -11.0) & (Qf[:, 2, 1] < 5.0)); Qf, CQf = Qf[nb_], CQf[nb_]                                          # unter dem Schotterband nichts doppelt
            g.tris(np.concatenate([Qf[:, [0, 1, 2]], Qf[:, [0, 2, 3]]]), np.concatenate([CQf[:, [0, 1, 2]], CQf[:, [0, 2, 3]]]))
        rh = np.random.default_rng(77)
        for i in range(34):                                                                                                          # Hecken: Reihen dichter Buesche quer und laengs
            hx, hy = rh.uniform(-860, 860), rh.choice([-1, 1]) * rh.uniform(30, 420); ln = rh.uniform(40, 130); wk = rh.choice([0.0, math.pi / 2]) + rh.uniform(-0.08, 0.08); n_ = int(ln / 1.7)
            for j in range(n_):
                u = j / max(1, n_ - 1) - 0.5; px_, py_ = hx + math.cos(wk) * ln * u, hy + math.sin(wk) * ln * u
                if abs(py_) < 24: continue
                hh = rh.uniform(1.0, 1.7); kf = rh.uniform(0.8, 1.2)
                if drei.LOOK: import natur; nr = np.random.default_rng(i * 1000 + j); I.add(g, natur.busch(nr, 1.0, natur.HERBST[2:3] + natur.GRUEN[:3], abs(py_) < 120), I.tr(px_, py_, 0.0) @ I.rz(nr.uniform(0, 6.28)) @ I.sc(1.25, 1.25, hh * 0.95)); continue
                kg = Geo(); kg.sphere((0, 0, 0), 1.0, np.array((0.20, 0.30, 0.13)) * kf, 0.0, 6, 4); I.add(g, kg, I.tr(px_, py_, hh * 0.45) @ I.sc(1.1, 1.1, hh * 0.6))
        gleis(g, -900, 900, 0.0, 0.0, 0.0, bett=False); gleis(g, -900, 900, self.YG, 0.0, 0.0, bett=False)   # ohne Schwellen: sie flimmerten im flachen Blick
        for xs in np.arange(-880, 900, 60.0): I.limb(g, (xs, 6.0, 0.0), (xs, 6.0, 7.5), 0.12, 0.08, (0.30, 0.22, 0.14), 6); g.box((xs - 0.8, 5.95, 6.8), (xs + 0.8, 6.05, 6.92), (0.30, 0.22, 0.14))
        for i in range(160):
            x, y = r.uniform(-880, 880), r.choice([-1, 1]) * r.uniform(22, 500); baum(g, x, y, r.uniform(2.4, 4.2), col=np.array(((0.40, 0.36, 0.14), (0.30, 0.34, 0.14), (0.50, 0.34, 0.12))[int(r.integers(3))]) * r.uniform(0.8, 1.15))
        for i in range(26):
            x, y = r.uniform(-860, 860), r.choice([-1, 1]) * r.uniform(40, 420); haus(g, x, y, r.uniform(7, 10), r.uniform(9, 14), r.uniform(4.5, 6.5), r.uniform(0, 180), np.array((0.62, 0.40, 0.30)) * r.uniform(0.85, 1.1), (0.30, 0.20, 0.17))
        for i in range(500): x, y = r.uniform(-880, 880), r.choice([r.uniform(-60, -12), r.uniform(8, 60)]); g.sphere((x, y, 0.05), r.uniform(0.3, 0.8), np.array((0.34, 0.38, 0.18)) * r.uniform(0.7, 1.15), 0.0, 6, 4)
        self.m_aachen = R.mesh(g); k = Geo(); kamm(k, (0, 0), 1500.0, 0, 360, lambda az: 26.0 + 50.0 * rausch1(az * 20.0, 150.0, 81) + 20.0 * rausch1(az * 20.0, 35.0, 82), (0.46, 0.52, 0.46), col_oben=(0.36, 0.44, 0.36), n=300); self.m_akul = R.mesh(k)
        self._gz = Gefangenenzug(R, 7)
        f = sold(h=1.72, wenzl=True, nah=True, lean=0.32, turn=-0.42, arms=((0.75, 1.5), (0.75, 1.5))); self.m_awenzl = R.mesh(gedreht(f, -math.pi / 2)); self.a_fen = 2 * NA + 2
    def aachen_licht(self):
        self.R.env = dict(sunDir=(-0.45, -0.55, 0.70), sunCol=(0.56, 0.54, 0.50), skyCol=(0.64, 0.68, 0.74), gndCol=(0.36, 0.36, 0.35), fogCol=(0.66, 0.69, 0.72), zenith=(0.44, 0.52, 0.64), stars=0.0); self.R.lights = []
    def aachen_bild(self, cam, t, xf, xg, v=1.1, vg=0.8):
        """xf = Spitze unseres Zugs (Nordgleis, y = 0, nach Westen), xg = Spitze des Gefangenenzugs (Suedgleis, y = -5, nach Osten)."""
        R = self.R; Z = self.zug; R.shadow(None); R.begin(cam, fog=0.0011); self.himmel(cam, self.m_decke, 0.45); R.draw(self.m_akul, lit=0.0); R.draw(self.m_aachen)
        Z.bild(xf, t=t, v=v, wer="guck", dampf=0.5, leer=(self.a_fen, self.a_fen - 1)); p = Z.fenster(xf, self.a_fen); R.draw(self.m_awenzl, I.tr(p[0], 0.0 - 1.12, 1.0)); self.a_wenzl = (p[0], -1.62, 2.58)
        self._gz.bild(xg, self.YG, t=t, v=vg)

    # ---------------------------------------------------------------------------------------- Belgien bei Nacht: Bruecke, Lokwrack, Graeber
    DAMM = 2.6
    def _belg(self):
        R = self.R; r = np.random.default_rng(1914); g = Geo(); D = self.DAMM; erd = (0.20, 0.19, 0.14)
        def gel(x, y):
            dm = np.clip(1.0 - (np.abs(y) - 3.2) / 5.5, 0, 1) * D; kan = np.clip(1.0 - (np.abs(x) - 5.0) / 4.0, 0, 1); return np.where(np.abs(y) < 9.5, dm * (1 - kan) + (-1.6) * kan, -1.6 * kan)
        boden(g, -420, -9.5, 420, 9.5, erd, 1.0, 0.0, 0.08, hoehe=gel); boden(g, -420, -300, 420, -9.5, (0.17, 0.20, 0.13), 3.0, 0.0, 0.09, col2=(0.20, 0.18, 0.12), hoehe=gel); boden(g, -420, 9.5, 420, 300, (0.17, 0.20, 0.13), 6.0, 0.0, 0.09, col2=(0.20, 0.18, 0.12), hoehe=gel)
        boden(g, -8.5, -300, 8.5, 300, (0.055, 0.075, 0.115) if drei.LOOK else (0.16, 0.22, 0.30), 2.0, -1.2, 0.05)                                                                                    # Kanal
        for (x0, x1) in ((-420, -9.0), (9.0, 420)): gleis(g, x0, x1, 0.0, D + 0.03, 0.0, bett=True, dunkel=0.75)   # Bett 5 cm UEBER der Dammkrone (lag deckungsgleich darin: das Flimmern der „Schienen“ aus der Hoehe)
        g.box((-9.6, -2.0, D - 1.3), (9.6, 2.0, D + 0.05), (0.14, 0.14, 0.15)); gleis(g, -9.2, 9.2, 0.0, D + 0.03, 0.0, bett=False, dunkel=0.75)
        for sd in (-1, 1): g.box((-9.6, sd * 2.0 - 0.12, D), (9.6, sd * 2.0 + 0.12, D + 1.3), (0.16, 0.16, 0.17)); g.box((sd * 9.3 - 1.2, -3.2, -1.6), (sd * 9.3 + 1.2, 3.2, D - 1.3), (0.40, 0.38, 0.34))
        # Strassenbruecke suedlich der Bahn – gesprengt: beide Haelften der Fahrbahn haengen in den Kanal, Widerlager aufgerissen
        yb = -24.0; sc_ = (0.19, 0.18, 0.165) if drei.LOOK else (0.33, 0.30, 0.25); boden(g, -420, yb - 2.6, -11.5, yb + 2.6, sc_, 2.0, 0.05, 0.07); boden(g, 11.5, yb - 2.6, 420, yb + 2.6, sc_, 2.0, 0.05, 0.07)
        for sd in (-1, 1):
            g.box((sd * 10.5 - 1.6, yb - 3.2, -1.6), (sd * 10.5 + 1.6, yb + 3.2, 0.9), (0.46, 0.43, 0.38)); q = Geo(); q.box((0.0, -2.5, -0.35), (9.2, 2.5, 0.0), (0.30, 0.28, 0.26))
            for yy in (-2.5, 2.38): q.box((0.0, yy, 0.0), (9.2, yy + 0.12, 1.25), (0.20, 0.20, 0.21))
            for xs in np.arange(0.0, 9.3, 1.15):
                for yy in (-2.5, 2.38): q.box((xs, yy, 0.0), (xs + 0.1, yy + 0.12, 1.25), (0.20, 0.20, 0.21))
            M = I.tr(sd * 9.2, yb, 0.75) @ (I.ry(0.36) if sd < 0 else I.rz(math.pi) @ I.ry(0.30)) @ I.rx(0.06 * sd); I.add(g, q, M)
            for k in range(9): g.sphere((sd * r.uniform(8.6, 12.8), yb + r.uniform(-4.2, 4.2), r.uniform(-0.2, 0.9)), r.uniform(0.35, 0.9), np.array((0.42, 0.40, 0.36)) * r.uniform(0.6, 1.0), 0.0, 6, 4)
        self.b_bruecke = (0.0, yb, 0.6)
        # Lokwrack am Fuss des Damms, auf der Seite; ausgebrannter Wagenrahmen
        lk = _lok().data().copy(); lk[:, 6:9] = lk[:, 6:9] * 0.55 + np.array((0.10, 0.07, 0.05)) * 0.45; lx = -30.0; I.add(g, lk, I.tr(lx - 8.0, -13.6, 1.15) @ I.rz(0.16) @ I.rx(1.32)); self.b_lok = (lx, -13.0, 1.4)
        q = Geo(); q.box((0, -1.2, 0.5), (8.6, 1.2, 0.85), (0.11, 0.09, 0.08))
        for xs in (0.1, 2.9, 5.7, 8.4): q.box((xs, -1.25, 0.85), (xs + 0.12, -1.13, r.uniform(1.6, 2.8)), (0.08, 0.07, 0.06)); q.box((xs, 1.13, 0.85), (xs + 0.12, 1.25, r.uniform(1.2, 2.6)), (0.08, 0.07, 0.06))
        I.add(g, q, I.tr(lx - 26.5, -15.2, 0.05) @ I.rz(-0.22) @ I.rx(0.25))
        # frische Graeber am Damm: Erdhuegel, schlichte Holzkreuze, unregelmaessig gesetzt
        gx = -60.0; self.b_graeber = (gx, -11.0, 0.8); kz = (0.66, 0.58, 0.42)
        for k in range(11):
            x = gx - 11.0 + k * 2.2 + r.uniform(-0.45, 0.45); y = -11.6 + r.uniform(-0.9, 0.9) - (2.3 if k % 4 == 3 else 0.0); z = float(gel(np.array(x), np.array(y))); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, np.array((0.30, 0.24, 0.16)) * r.uniform(0.9, 1.1), 0.0, 10, 6)
            I.add(g, s_, I.tr(x, y, z) @ I.rz(r.uniform(-0.15, 0.15)) @ I.sc(0.55, 1.05, 0.30)); a = r.uniform(-0.09, 0.09); xk, yk = x, y + 1.0
            I.add(g, Geo().box((-0.045, -0.03, 0.0), (0.045, 0.03, 1.25), kz, 0.12).box((-0.34, -0.03, 0.82), (0.34, 0.03, 0.92), kz, 0.12), I.tr(xk, yk, float(gel(np.array(xk), np.array(yk))) - 0.05) @ I.ry(a))
        for i in range(46):
            x = -400 + i * 17.7 + r.uniform(-4, 4)
            if abs(x) > 16: pappel(g, x, 15.0 + r.uniform(-0.8, 0.8), r.uniform(13, 19))
        for i in range(60): x, y = r.uniform(-400, 400), r.choice([r.uniform(-280, -45), r.uniform(25, 280)]); baum(g, x, y, r.uniform(3, 5), col=(0.08, 0.10, 0.07))
        for i in range(9):
            x, y = r.uniform(-380, 380), r.choice([r.uniform(-200, -60), r.uniform(40, 220)])
            if i % 2: ruine(g, x, y, 9.0, 12.0, 5.5, r.uniform(0, 180), (0.36, 0.26, 0.22), r)
            else: haus(g, x, y, 9.0, 12.0, 5.5, r.uniform(0, 180), (0.36, 0.26, 0.22), (0.12, 0.10, 0.10))
        self.m_belg = R.mesh(g); k = Geo(); kamm(k, (0, 0), 900.0, 0, 360, lambda az: 7.0 + 15.0 * rausch1(az * 14.0, 24.0, 91), (0.030, 0.040, 0.065), col_oben=(0.026, 0.036, 0.060), n=300); self.m_bkul = R.mesh(k)
        f = sold(h=1.72, wenzl=True, lean=0.16, arms=((1.35, 0.5), (1.1, 1.3))); gewehr(f, I.tr(0.50, -0.10, 1.30) @ I.ry(-0.06) @ I.sc(1.55, 1.6, 1.6)); self.m_bwenzl = R.mesh(gedreht(f, -math.pi / 2)); self.b_fen = 1 * NA + 2
    def nacht_licht(self, hell=1.0):
        self.R.env = dict(sunDir=(0.35, -0.5, 0.80), sunCol=tuple(c * hell for c in (0.42, 0.54, 0.82)), skyCol=tuple(c * hell for c in (0.20, 0.27, 0.46)), gndCol=tuple(c * hell for c in (0.064, 0.080, 0.128)),
                          fogCol=(0.026, 0.038, 0.070), zenith=(0.008, 0.013, 0.032), stars=0.35); self.R.lights = []
    def belg_bild(self, cam, t, xf, v=9.0):
        R = self.R; Z = self.zug; R.shadow(None); R.begin(cam, fog=0.0026); R.draw(self.m_bkul, lit=0.0); R.draw(self.m_belg)
        Z.bild(xf, z=self.DAMM, t=t, v=v, wer="gewehr", dampf=0.16, leer=(self.b_fen,), rate=16.0); p = Z.fenster(xf, self.b_fen, z=self.DAMM); R.draw(self.m_bwenzl, I.tr(p[0], -1.12, self.DAMM + 1.0)); self.b_wenzl = (p[0], -1.55, self.DAMM + 2.62)

    # ---------------------------------------------------------------------------------------- Loewen gegen Mitternacht
    def _loewen(self):
        R = self.R; r = np.random.default_rng(825); g = Geo(); zg = (0.40, 0.31, 0.27); st = (0.50, 0.47, 0.42)
        boden(g, -420, -300, 420, 300, (0.20, 0.20, 0.19), 6.0, 0.0, 0.08, col2=(0.16, 0.17, 0.15)); gleis(g, -420, 420, 0.0, 0.0, 0.9, dunkel=0.8); gleis(g, -420, 420, -5.0, 0.0, 0.9, dunkel=0.8); boden(g, -420, 8.0, 420, 15.0, (0.30, 0.29, 0.27), 1.5, 0.03, 0.08)
        # Bibliothek (Sinnbild, in Wirklichkeit in der Innenstadt): lange Halle ohne Dach, hohe leere Bogenfenster, Treppengiebel, Schutt und verkohlte Balken
        L, d, y0 = 46.0, 13.0, 27.0; x0 = -L / 2; gl = Geo(); self.w_bib = (0.0, y0, 7.5)
        bogenwand(g, x0, y0, 0.0, L, 8, 0.0, 8.2, 13.2, 1.5, st, 0.8, fuellung=(gl, (1.0, 0.40, 0.08) if drei.LOOK else (0.85, 0.10, 0.05), 0.55)); g.box((x0, y0 - 0.5, 0.0), (x0 + L, y0 + 0.5, 2.2), st); bogenwand(g, x0, y0 + d, 0.0, L, 8, 0.0, 8.2, 12.0, 1.5, np.array(st) * 0.8, 0.8); g.box((x0, y0 + d - 0.5, 0.0), (x0 + L, y0 + d + 0.5, 2.2), np.array(st) * 0.8)
        for k in range(9): x = x0 + k * L / 8; g.box((x - 0.5, y0 - 0.95, 0.0), (x + 0.5, y0 - 0.4, 13.2 + (1.6 if k in (0, 8) else 0.0)), tuple(c * 1.05 for c in st))
        if drei.LOOK:                                                               # Runde 8: Russfahnen ueber den Fensterhoehlen (Brand vom August), nach oben schmaler und heller
            for k in range(8):
                xm = x0 + (k + 0.5) * L / 8 + r.uniform(-0.25, 0.25); ru = np.array((0.045, 0.043, 0.045))
                if True:                                                            # Runde 9: 26 feine Stufen statt 6 (die Fahne sah getreppt aus); die Zufallsfolge fuer alles Spaetere bleibt gleich
                    jz = [r.uniform(-0.2, 0.2) for _ in range(12)]; ZT = (7.9, 8.8, 9.7, 10.6, 11.5, 12.3, 13.0, 13.2); WT = (1.7, 1.65, 1.5, 1.3, 1.0, 0.7, 0.35, 0.2); MT = (0.52, 0.45, 0.35, 0.25, 0.17, 0.10, 0.04, 0.0)
                    JL = [0.0] + [0.5 * jz[2 * q + 1] for q in range(6)] + [0.0]; JR = [0.0] + [0.5 * jz[2 * q] for q in range(6)] + [0.0]; n_ = 26; yq = y0 - 0.44
                    for q in range(n_):
                        za, zb = 7.9 + (13.2 - 7.9) * q / n_, 7.9 + (13.2 - 7.9) * (q + 1) / n_; f_ = lambda T_, z_: float(np.interp(z_, ZT, T_)); mi = f_(MT, 0.5 * (za + zb)); c_ = ru * mi + np.array(st) * (1 - mi)
                        g.quads([[(xm - f_(WT, za) + f_(JL, za), yq, za), (xm + f_(WT, za) + f_(JR, za), yq, za), (xm + f_(WT, zb) + f_(JR, zb), yq, zb), (xm - f_(WT, zb) + f_(JL, zb), yq, zb)]], tuple(c_))
        zk = 13.2
        for k in range(46):                                                         # ausgebrochene Mauerkrone
            x = x0 + k * 1.0; hh = r.uniform(0.0, 1.5); g.box((x, y0 - 0.4, zk), (x + 1.0, y0 + 0.4, zk + hh), st)
        for xe in (x0, x0 + L):
            for k in range(6): w = d / 2 * (1 - k / 6); g.box((xe - 0.4, y0 + d / 2 - w, 0.0 if k == 0 else 11.0 + k * 1.4), (xe + 0.4, y0 + d / 2 + w, 12.4 + k * 1.4 - (r.uniform(0, 1.2) if k > 3 else 0)), tuple(c * 0.9 for c in st))
        for k in range(26):
            x, y = x0 + r.uniform(1, L - 1), y0 + r.uniform(1, d - 1); I.limb(g, (x, y, 0.3), (x + r.uniform(-4, 4), y + r.uniform(-3, 3), r.uniform(1.0, 7.0)), 0.16, 0.12, (0.03, 0.028, 0.028), 5)
        for k in range(120): x, y = x0 + r.uniform(-3, L + 3), y0 + r.uniform(-5.5, d + 2); g.sphere((x, y, 0.0), r.uniform(0.4, 1.3) * (1.6 if y > y0 else 1.0), np.array(st) * r.uniform(0.45, 0.85), 0.0, 6, 4)
        self.m_glut = R.mesh(gl)
        for i in range(46):                                                         # ausgebrannte Haeuserzeilen beiderseits und dahinter
            x = -400 + i * 17.6 + r.uniform(-2, 2); y = r.choice([24.0, 30.0]) + r.uniform(-2, 2)
            if abs(x) < L / 2 + 9: continue
            ruine(g, x, y, r.uniform(8, 12), r.uniform(9, 12), r.uniform(7, 12), r.choice([0.0, 90.0]) + r.uniform(-4, 4), np.array(zg) * r.uniform(0.75, 1.1), r)
        for i in range(70):
            x, y = r.uniform(-400, 400), r.uniform(50, 230)
            if r.random() < 0.6: ruine(g, x, y, r.uniform(8, 12), r.uniform(9, 13), r.uniform(7, 11), r.choice([0.0, 90.0]), np.array(zg) * r.uniform(0.7, 1.05), r)
            else: haus(g, x, y, r.uniform(8, 12), r.uniform(9, 13), r.uniform(7, 11), r.choice([0.0, 90.0]), np.array(zg) * r.uniform(0.7, 1.05), (0.10, 0.09, 0.10), treppe=r.random() < 0.5)
        for i in range(16): x = -390 + i * 52 + r.uniform(-8, 8); baum(g, x, 17.5 + r.uniform(-1, 1), r.uniform(2.5, 3.5), kahl=True, h=5.0)
        for i in range(24): x, y = r.uniform(-400, 400), r.uniform(-200, -30); haus(g, x, y, 9, 12, 6, r.uniform(0, 180), (0.30, 0.24, 0.22), (0.10, 0.09, 0.10))
        self.m_loewen = R.mesh(g); k = Geo(); c_ = (0.030, 0.038, 0.062)
        kamm(k, (0, 0), 800.0, -90, 90, lambda az: 10.0 + 12.0 * (rausch1(az * 30.0, 7.0, 95) > 0.5) * rausch1(az * 30.0, 3.0, 96) + 6.0 * rausch1(az * 30.0, 30.0, 97), c_, n=400)
        for (az, b_, h_) in ((-14.0, 13.0, 52.0), (9.0, 7.0, 66.0), (11.2, 7.0, 66.0), (27.0, 9.0, 40.0)):                                                      # Tuerme der Stadt als Schattenriss (Sinnbild)
            x_, y_ = math.sin(math.radians(az)) * 760, math.cos(math.radians(az)) * 760; k.box((x_ - b_ / 2, y_ - b_ / 2, 0), (x_ + b_ / 2, y_ + b_ / 2, h_), c_); k.revolve([(b_ * 0.6, 0.0), (0.05, b_ * 2.2)], 4, c_, 0.0, (x_, y_, h_))
        self.m_wkul = R.mesh(k)
        f = sold(h=1.72, lean=0.30, art=7, turn=0.4, arms=((0.75, 1.5), (0.75, 1.5))); T = Geo(); T.box((-0.30, -0.17, 1.02), (-0.14, 0.17, 1.40), (0.36, 0.28, 0.18)); T.box((-0.33, -0.20, 1.40), (-0.14, 0.20, 1.49), (0.40, 0.40, 0.36))
        ring(T, (-0.34, 0.0, 1.20), 0.13, 0.022, HANF, 0.5); I.add(f, I.add(Geo(), T, I.ry(0.30)), np.eye(4)); rg = Geo(); ring(rg, (0, 0, 0), 0.15, 0.024, HANF, 0.6); I.add(f, rg, I.tr(0.275, 0.30, 0.80) @ I.ry(math.pi / 2)); seil(f, [(0.275, 0.30, 0.95), (0.10, 0.30, 0.99)], 0.02, HANF, 0.6); self.m_wstrick = R.mesh(gedreht(f, -math.pi / 2)); self.w_fen = 2 * NA + 1
        f = sold(h=1.72, wenzl=True, lean=0.30, turn=0.35, arms=((0.75, 1.5), (0.75, 1.5))); self.m_wwenzl = R.mesh(gedreht(f, -math.pi / 2)); self.w_wfen = 2 * NA + 3
    def loewen_bild(self, cam, t, xf, v=5.0, glut=0.0):
        R = self.R; Z = self.zug; R.shadow(None); R.begin(cam, fog=0.0030); R.draw(self.m_wkul, lit=0.0); R.draw(self.m_loewen)
        if glut > 0.003: R.draw(self.m_glut, alpha=min(0.98, glut), lit=0.0, depth_write=False)
        Z.bild(xf, t=t, v=v, wer="guck", dampf=0.22, leer=(self.w_fen, self.w_wfen)); p = Z.fenster(xf, self.w_fen); R.draw(self.m_wstrick, I.tr(p[0], -1.12, 1.0)); self.w_strick = (p[0] - 0.30, -1.40, 1.80)
        p = Z.fenster(xf, self.w_wfen); R.draw(self.m_wwenzl, I.tr(p[0], -1.12, 1.0)); self.w_wenzl = (p[0], -1.6, 2.6)

    # ---------------------------------------------------------------------------------------- Lille: Hof der Boerse
    def _lille(self):
        R = self.R; r = np.random.default_rng(1023); g = Geo(); zg = (0.40, 0.25, 0.21); st = (0.60, 0.55, 0.44); a = 12.0; tf = 6.5; zw = 11.0
        boden(g, -a - 2.6, -a - 2.6, a + 2.6, a + 2.6, (0.36, 0.36, 0.38), 0.45, 0.0, 0.16, col2=(0.30, 0.30, 0.33)); boden(g, -420, -420, 420, 420, (0.14, 0.14, 0.15), 14.0, -0.05, 0.08)
        for k, ang in enumerate((0.0, 90.0, 180.0, 270.0)):                         # vier Fluegel: unten Arkaden, darueber zwei Geschosse, steiles Dach mit Gauben
            q = Geo(); bogenwand(q, -a, a, 0.0, 2 * a, 8, 0.0, 2.9, 4.6, 0.62, st, 0.6); q.box((-a - tf, a + 2.6, 0.0), (a + tf, a + 2.75, 4.6), tuple(c * 0.45 for c in zg)); q.box((-a - 0.3, a + 0.32, 4.2), (a + 0.3, a + 2.7, 4.58), (0.30, 0.25, 0.20))
            q.box((-a - tf, a - 0.25, 4.6), (a + tf, a + tf, zw), zg); q.box((-a, a - 0.42, 4.6), (a, a - 0.25, 5.0), st); q.box((-a, a - 0.42, zw - 0.5), (a, a - 0.2, zw), st)
            for i in range(8):
                u = -a + (i + 0.5) * 3.0
                for fl in range(2): z0 = 5.5 + fl * 2.75; q.box((u - 0.62, a - 0.30, z0 - 0.12), (u + 0.62, a - 0.24, z0 + 1.82), st); q.box((u - 0.5, a - 0.33, z0), (u + 0.5, a - 0.29, z0 + 1.7), (0.05, 0.06, 0.09))
                q.box((u - 1.5 - 0.14, a - 0.40, 4.6), (u - 1.5 + 0.14, a - 0.25, zw), st)
                q.box((u - 0.55, a + 0.5, zw + 0.6), (u + 0.55, a + 2.0, zw + 2.1), zg); q.box((u - 0.4, a + 0.47, zw + 0.9), (u + 0.4, a + 0.5, zw + 1.9), (0.05, 0.06, 0.09))
            dk = (0.16, 0.17, 0.21); q.quads([[(-a - tf, a - 0.5, zw), (a + tf, a - 0.5, zw), (a + tf - 3.4, a + tf / 2, zw + 5.2), (-a - tf + 3.4, a + tf / 2, zw + 5.2)], [(a + tf, a + tf + 0.3, zw), (-a - tf, a + tf + 0.3, zw), (-a - tf + 3.4, a + tf / 2, zw + 5.2), (a + tf - 3.4, a + tf / 2, zw + 5.2)]], dk)
            I.add(g, q, I.rz(math.radians(ang)))
        g.box((-1.25, -1.25, 0.0), (1.25, 1.25, 0.28), st); g.box((-0.95, -0.95, 0.28), (0.95, 0.95, 0.52), tuple(c * 0.94 for c in st)); g.box((-0.62, -0.62, 0.52), (0.62, 0.62, 2.42), st); g.box((-0.74, -0.74, 2.42), (0.74, 0.74, 2.6), tuple(c * 1.05 for c in st)); f = sold(muetze=False, h=1.9, coat=(0.30, 0.33, 0.28), legs=(0.30, 0.33, 0.28), skin=(0.30, 0.33, 0.28), hair=(0.30, 0.33, 0.28), arms=((0.2, 0.4), (1.0, 1.4))); I.put(g, f, 0, 0, 2.6, -math.pi / 2)   # Standbild in der Hofmitte
        # Schlafende auf dem Pflaster: liegende Figuren (Ruecken- und Seitenlage, Arme am Koerper bzw. vor der Brust, Beine in Seitenlage angezogen),
        # Kopf auf dem Tornister, Mantel oder Decke ueber sich; lokal: Kopf bei -x, Fuesse bei 0
        import lechfeld as LF
        def LS(**kw): return LF.landser(None, False, kw.pop("wenzl", False), True, art=int(r.integers(1, 60)), bart="schnauz" if r.random() < 0.3 else None, **kw)   # ausgearbeitete Figur mit Gesicht (haelt der Naheinstellung stand)
        def schlaefer(lage, wenzl=False, decke=True):
            h = 1.72 if wenzl else r.uniform(1.66, 1.82); s_ = h / 1.75; kw = dict(h=h, wenzl=wenzl, muetze=r.random() < 0.6 and not wenzl, turn=r.uniform(-0.25, 0.25), nod=0.12); q = Geo()
            if lage == 0:                                                           # Rueckenlage, Arme am Koerper
                f = LS(arms=((0.04, 0.12), (0.04, 0.12)), spread=0.03, **kw); M = I.tr(0, 0, 0.15) @ I.ry(-math.pi / 2 - 0.06); dm, ds = (-0.66, 0.0, 0.19), (0.70, 0.29, 0.14)
            elif lage == 1:                                                         # Rueckenlage, Haende auf dem Bauch
                f = LS(reach=((0.20 * s_, 0.05, 1.09 * s_), (0.20 * s_, -0.05, 1.03 * s_)), **kw); M = I.tr(0, 0, 0.15) @ I.ry(-math.pi / 2 - 0.06); dm, ds = (-0.50, 0.0, 0.18), (0.54, 0.28, 0.13)
            else:                                                                   # Seitenlage (2 = Gesicht nach -y, 3 = nach +y), Knie angezogen, Arme vor der Brust
                sg = 1.0 if lage == 2 else -1.0; f = LS(sit=True, seat=0.90 * s_, beine=((0.26, -0.33), (0.06, -0.72)), arms=((0.50, 1.35), (0.30, 1.0)) if sg > 0 else ((0.30, 1.0), (0.50, 1.35)), **kw)
                M = I.tr(0.0, 0.0, 0.24) @ I.rx(sg * math.pi / 2) @ I.ry(-math.pi / 2 - 0.04); dm, ds = (-0.62, -sg * 0.10, 0.23), (0.58, 0.33, 0.17)
            I.add(q, f, I.tr(-0.17 * s_, 0, 0) @ M); x0 = -1.84 * s_
            q.box((x0 - 0.10, -0.20, 0.0), (x0 + 0.26, 0.20, 0.11), (0.36, 0.28, 0.18)); I.limb(q, (x0 - 0.13, -0.21, 0.07), (x0 - 0.13, 0.21, 0.07), 0.07, 0.07, (0.40, 0.40, 0.36), 8)                     # Tornister mit Mantelrolle als Kissen
            if decke: d_ = Geo(); d_.sphere((0, 0, 0), 1.0, np.array(((0.31, 0.34, 0.31), (0.40, 0.38, 0.33), (0.27, 0.30, 0.28))[int(r.integers(3))]) * r.uniform(0.9, 1.08), 0.0, 14, 7); I.add(q, d_, I.tr(dm[0] * s_ - 0.17, dm[1], dm[2]) @ I.rz(r.uniform(-0.12, 0.12)) @ I.sc(*ds))
            return q
        V = [schlaefer(l, decke=d) for (l, d) in ((0, True), (0, False), (1, False), (1, True), (2, True), (2, False), (3, True), (3, False), (0, True), (2, True))]
        self.m_schlaf = [R.mesh(v) for v in V]; self.i_schlaf = []                 # je Variante EIN Netz, je Schlaefer eine Matrix (statt 70 Figuren in einem Netz)
        for sp, xs in enumerate((-8.6, -5.9, -3.2, 3.2, 5.9, 8.6)):                 # je zwei Reihen Fuss an Fuss; Abstaende und Richtungen unregelmaessig
            for ze in range(12):
                y = -8.5 + ze * 1.48 + r.uniform(-0.18, 0.18)
                if (sp, ze) == (3, 4) or r.random() < 0.06: continue
                um = sp % 2 == 1; self.i_schlaf.append((int(r.integers(len(V))), I.place(xs + (-1.05 if um else 0.75) + r.uniform(-0.2, 0.2), y, 0.0, (math.pi if um else 0.0) + r.uniform(-0.13, 0.13))))
        import volk as VK                                                           # Wenzl ist WACH: er sitzt zwischen den Schlafenden, Arme um die Knie, Gesicht nach Norden zum Flackern (ANNAHME; belegt ist nur die Nacht auf dem Pflaster)
        wq = VK.wenzl_soldat(sit=True, seat=0.13, beine=((0.26, 0.26), (0.48, -0.02)), lean=0.30, nod=-0.16, reach=((0.32, 0.10, 0.44), (0.32, -0.10, 0.44)))
        wx, wy = 3.2 + 0.75 - 0.9, -8.5 + 4 * 1.48; I.add(g, wq, I.place(wx, wy, 0.0, math.pi / 2)); self.i_wenzl = (wx, wy, 0.55)
        for (px, py) in ((0.0, -6.5), (0.3, 6.0), (-0.4, -2.6), (0.2, 3.0)):
            for k in range(3): a_ = k * 2.094 + px; gewehr(g, I.tr(px + 0.30 * math.cos(a_), py + 0.30 * math.sin(a_), 0.55) @ I.rz(a_ + math.pi) @ I.ry(-1.25))
        # Posten mit Laterne unter der Arkade (einzige warme Lichtquelle), zweite Laterne am Nordfluegel
        f = LF.landser("schulter", False, False, True, art=14, bart="schnauz", h=1.78, arms=((0.1, 0.2), (0.55, 1.0))); M = I.place(-10.2, -11.2, 0.0, 0.6); I.add(g, f, M); h_ = welt(M, f.hands[1]); la = Geo(); la.box((-0.07, -0.07, -0.26), (0.07, 0.07, -0.06), (1.0, 0.78, 0.40), 2.6); la.box((-0.09, -0.09, -0.06), (0.09, 0.09, -0.02), (0.1, 0.1, 0.1)); I.add(g, la, I.tr(*h_))
        I.add(g, la, I.tr(9.0, 12.9, 3.2)); self.i_lampen = [((h_[0], h_[1], h_[2] - 0.1), 13.0, (1.5, 1.05, 0.56)), ((9.0, 12.6, 3.0), 12.0, (0.95, 0.66, 0.35))]
        # Stadt ringsum: Daecher, Gassen; im Westen der grosse Platz
        for i in range(-9, 10):
            for j in range(-9, 10):
                x, y = i * 27.0 + r.uniform(-3, 3), j * 30.0 + r.uniform(-3, 3)
                if (abs(x) < 34 and abs(y) < 34) or (-110 < x < -30 and abs(y) < 45): continue
                haus(g, x, y, r.uniform(9, 14), r.uniform(18, 26), r.uniform(8, 13), r.choice([0.0, 90.0]), np.array(((0.44, 0.26, 0.22), (0.50, 0.44, 0.36), (0.40, 0.30, 0.26))[int(r.integers(3))]) * r.uniform(0.8, 1.1), (0.14, 0.14, 0.17), treppe=r.random() < 0.3, hell=1.2, r=r)
        g.box((28.0, 30.0, 0.0), (36.0, 38.0, 31.0), (0.36, 0.26, 0.22)); g.box((28.6, 30.6, 31.0), (35.4, 37.4, 33.4), (0.33, 0.24, 0.21))            # Belfried der neuen Handelskammer: 1910–1921 gebaut, 1914 im Rohbau (Hoehe ANGENOMMEN), eingeruestet
        for gx_ in (27.2, 32.0, 36.8):
            for gy_ in (29.2, 34.0, 38.8):
                if (gx_, gy_) != (32.0, 34.0): I.limb(g, (gx_, gy_, 0.0), (gx_, gy_, 36.5), 0.09, 0.09, (0.20, 0.17, 0.13), 4)
        for gz_ in (8.0, 15.0, 22.0, 29.0, 34.6): g.box((27.0, 29.0, gz_), (37.0, 29.5, gz_ + 0.12), (0.24, 0.20, 0.15)); g.box((27.0, 38.5, gz_), (37.0, 39.0, gz_ + 0.12), (0.24, 0.20, 0.15)); g.box((27.0, 29.0, gz_), (27.5, 39.0, gz_ + 0.12), (0.24, 0.20, 0.15)); g.box((36.5, 29.0, gz_), (37.0, 39.0, gz_ + 0.12), (0.24, 0.20, 0.15))
        self.m_lille = R.mesh(g); k = Geo(); kamm(k, (0, 0), 1400.0, 0, 360, lambda az: 9.0 + 12.0 * rausch1(az * 30.0, 13.0, 101), (0.028, 0.036, 0.060), n=300); self.m_ikul = R.mesh(k)
        # Ferne Front im Norden (Rueckmeldung: „riesige orangene Bloecke“ -> klein, weit weg, unregelmaessig): elf kleine weiche Lichtflecke dicht ueber dem Horizont,
        # jeder nur 2–5 Grad breit und gut 1 Grad hoch (geschichtete Baender, unten heller), jeder flackert fuer sich (donner()); dazu ein kaum sichtbarer Dauerschein.
        self.m_schein = []; self.i_schein = []
        for j in range(11):
            az0 = -31.0 + 62.0 * _los(j, 41) ; br = 0.9 + 1.5 * _los(j, 42); ho = 26.0 + 30.0 * _los(j, 43); L_ = []; self.i_schein.append(az0)
            for k in range(14):
                u = k / 13.0; hh = 0.6 * ho * (0.15 + 0.85 * u ** 1.5); c_ = tuple(a_ + (b_ - a_) * u for a_, b_ in zip((1.0, 0.90, 0.72), (0.72, 0.40, 0.26))); bk = 1.7 * br * (0.45 + 0.9 * u)
                q = Geo(); kamm(q, (0, 0), 1500.0, az0 - bk * 2.4, az0 + bk * 2.4, lambda az, hh=hh, bk=bk, az0=az0: 12.0 + hh * math.exp(-((az - az0) / bk) ** 2), c_, n=28, fuss=4.0, col_oben=c_); L_.append(R.mesh(q))
            self.m_schein.append(L_)
        self.m_glimm = []                                                                # Dauerschein: sechs uebereinander liegende, nach oben auslaufende Schleier (keine Kante)
        for hg in (22.0, 34.0, 48.0, 64.0, 84.0, 108.0): q = Geo(); kamm(q, (0, 0), 1500.0, -46.0, 46.0, lambda az, hg=hg: 12.0 + hg * math.exp(-(az / 25.0) ** 2), (0.50, 0.25, 0.16), n=80, fuss=4.0, col_oben=(0.50, 0.25, 0.16)); self.m_glimm.append(R.mesh(q))
    def lille_licht(self):
        self.nacht_licht(1.12); self.R.env["stars"] = 0.10; self.R.lights = list(self.i_lampen)
        for k in ("sunCol", "skyCol", "gndCol"):                                    # Hofpflaster war zu kraeftig blau: Nachtfarben zur Haelfte entsaettigen
            c = self.R.env[k]; m = (c[0] + c[1] + c[2]) / 3.0; self.R.env[k] = tuple(m + (v - m) * 0.28 for v in c)
    @staticmethod
    def donner(t):
        """Staerke der beiden Feuerherde 0..1: ruhiges Grundglimmen und weiche Schuebe (Breite ~0,35 s) – stetig, kein Flackern einzelner Bilder."""
        out = []
        for j, T in enumerate(((0.9, 2.3, 2.75, 4.6, 6.1, 6.5, 8.4, 9.7, 11.0), (0.2, 1.6, 3.5, 3.9, 5.4, 7.3, 9.0, 9.35, 10.6))):
            u = t % 12.0; s = 0.22 + 0.06 * math.sin(t * 0.9 + j * 2.0)
            for k, tk in enumerate(T):
                for d in (-12.0, 0.0, 12.0): s += (0.55 + 0.35 * _los(k, j + 20)) * math.exp(-((u - tk - d) / (0.30 + 0.12 * _los(k, j + 30))) ** 2)
            out.append(min(1.0, s))
        return out
    @staticmethod
    def flackern(t, n=11):
        """Helligkeit der n fernen Lichtflecke 0..1: lautloses, unregelmaessiges Flackern – je Fleck eigene, zufaellig verteilte kurze Schuebe (0,10–0,24 s breit, oft doppelt),
        dazwischen fast dunkel. Stetig in t (reine Funktion der Zeit), kein Umschalten einzelner Bilder."""
        out = []
        for j in range(n):
            s = 0.03; sl = 0.8 + 0.5 * _los(j, 51); k0 = int(math.floor(t / sl))
            for k in (k0 - 1, k0, k0 + 1):
                if _los(k * 13 + j, 52) > 0.42: continue
                tk = (k + _los(k * 7 + j, 53)) * sl; w = 0.10 + 0.14 * _los(k * 5 + j, 54); a = 0.35 + 0.65 * _los(k * 3 + j, 55); s += a * math.exp(-((t - tk) / w) ** 2)
                if _los(k * 11 + j, 56) < 0.4: s += 0.7 * a * math.exp(-((t - tk - 0.33) / (w * 0.8)) ** 2)
            out.append(min(1.0, s))
        return out
    def lille_bild(self, cam, t, schein=1.0):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0070)
        if schein > 0.003:
            for m in self.m_glimm: R.draw(m, lit=0.0, alpha=0.016 * schein, depth_write=False)
            for j_, (L_, s) in enumerate(zip(self.m_schein, self.flackern(t * 0.42) if drei.LOOK else self.flackern(t))):     # Runde 12 (Nutzer 5:04): dezenter – langsamer, nur jeder zweite Fleck, schwaecher
                if drei.LOOK: s = 0.0 if j_ % 2 else 0.6 * s
                if s > 0.02:
                    for m in L_: R.draw(m, lit=0.0, alpha=0.05 * s * schein, depth_write=False)
                    for m in L_[6::2]: R.draw(m, I.sc(1.0, 1.0, 3.2), lit=0.0, alpha=0.012 * s * schein, depth_write=False)        # matter Widerschein an der Unterseite der Wolkendecke
        R.draw(self.m_ikul, lit=0.0); R.stein = -1.0; R.draw(self.m_lille); R.stein = 0.0      # Qualitaet: Hofboden als Kopfsteinpflaster (nur QUAL=1 sichtbar)
        for k, M in getattr(self, "i_schlaf", ()): R.draw(self.m_schlaf[k], M)
        if cam.dist < 60.0 and hasattr(self, "i_schlaf"):                             # Atemwolken in der Kaelte: kleine Ballen ueber den Gesichtern, steigen und vergehen (stetig in t)
            if not hasattr(self, "m_atem"):                                           # weicher Hauch statt Kugel: der Kamera zugewandte Scheibe, zum Rand auslaufend (Stapel duenner Scheiben)
                d = Geo(); a_ = np.linspace(0, 2 * math.pi, 21)
                for j, rr in enumerate(np.linspace(1.0, 0.08, 14) ** 1.3): d.tris([[(0, 0, j * 0.001), (rr * math.cos(a_[i]), rr * math.sin(a_[i]), j * 0.001), (rr * math.cos(a_[i + 1]), rr * math.sin(a_[i + 1]), j * 0.001)] for i in range(20)], (0.80, 0.84, 0.92), 0.0)
                self.m_atem = R.mesh(d)
            B = np.eye(4); B[:3, 0] = cam.V[0, :3]; B[:3, 1] = cam.V[1, :3]; B[:3, 2] = cam.V[2, :3]
            for i, (k, M) in enumerate(self.i_schlaf):
                u = (t / (3.6 + 1.2 * _los(i, 9)) + _los(i, 8)) % 1.0
                if u < 0.55:
                    v = u / 0.55; p = M @ np.array((-1.66, 0.0, 0.30, 1.0)); r_ = 0.05 + 0.16 * v ** 0.6
                    R.draw(self.m_atem, I.tr(p[0] + 0.08 * v, p[1], p[2] + 0.05 + 0.22 * v) @ B @ I.sc(r_, r_ * 0.8, r_), alpha=0.075 * math.sin(math.pi * v ** 0.7) * (1 - ramp_(cam.dist, 30.0, 60.0)), lit=0.6, depth_write=False)
