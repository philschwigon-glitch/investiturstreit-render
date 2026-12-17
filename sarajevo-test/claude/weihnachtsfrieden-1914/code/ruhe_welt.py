"""ruhe_welt · gemeinsame Welt fuer s_ruhe und t_befehle (beide nutzen DASSELBE Grabenmodell graben.Graben wie p_weihnachtstag/q_messines;
der Auftakt von t_befehle steht hier, damit s_ruhe am Ende bildgleich darauf ueberblenden kann).

Welt = q_messines.Szene ohne deren Bau (nur Front + Graben): Figurenspeicher (fig/deutscher/brite/g_d/g_b/g_steh/g_wink), Rauch, Berichtsblatt
und Lichtstimmungen werden von dort uebernommen; welt()/schatten() sind hier neu – OHNE graben.m_leute (Wenzl, die deutschen Posten und die
verschneiten Gefallenen gehoeren zu Messines am 26.12. und duerfen weder bei Miles noch in Frelinghien noch in St. Yvon im Bild sein).

ANNAHMEN (in den Kopf der Szenen uebernommen): Grabenabstand im Modell 190 m (an keinem der gezeigten Orte belegt); Gelaende, Ruine und Draht
sind das Messines-Modell und stehen sinnbildlich fuer jeden der Abschnitte; Kleidung vereinfacht (keine Maentel)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, front, graben, innen as I, messines as MS, gemein as KG, lageplan, blase
import q_messines as QM
from drei import Geo, Cam, Overlay, ramp, ease, pulse, AMBER, TEXT, TEXT_DIM, RED

GRAU, KHAKI, ROT, HELL = KG.FELDGRAU_T, KG.KHAKI_T, KG.ROT_T, (206, 212, 224)
NACHT, TAG, MORGEN, ABEND, VORMITTAG, DAEMMER = QM.NACHT, QM.TAG, QM.MORGEN, QM.ABEND, QM.VORMITTAG, QM.DAEMMER
_l = QM._licht
GRAUTAG = _l(QM._dir(205.0, 12.0), (0.86, 0.84, 0.84), (0.48, 0.52, 0.60), (0.36, 0.37, 0.41), (0.66, 0.68, 0.73), (0.42, 0.48, 0.60), wolke=(0.80, 0.80, 0.84, 0.8), wa=0.75)
REGEN = _l(QM._dir(225.0, 9.0), (0.46, 0.46, 0.50), (0.40, 0.43, 0.50), (0.27, 0.28, 0.31), (0.42, 0.44, 0.50), (0.24, 0.28, 0.36), wolke=(0.52, 0.54, 0.60, 0.95), wa=0.85)
NACHT_R = _l((-0.50, -0.42, 0.76), (0.38, 0.42, 0.55), (0.20, 0.24, 0.34), (0.11, 0.12, 0.17), (0.07, 0.09, 0.16), (0.012, 0.024, 0.065), stars=1.0, wolke=(0.30, 0.36, 0.55, 0.8), wa=0.2)   # Frostnacht, dunkler als QM.NACHT (der weisse Schnee des Grabenmodells)
mix = QM._mix
def kf(eye, target, fov=36.0, nah=8.0):
    """Schluesselbild aus Augpunkt und Ziel (fuer KG.fahrt). Das Ziel wird auf nah Meter vor das Auge gezogen (Richtung bleibt):
    drei.Cam setzt die Nahebene auf 2 % des Abstands – bei einem fernen Ziel verschwaenden Figuren dicht vor dem Auge."""
    e, t = np.asarray(eye, float), np.asarray(target, float); d = t - e; L = float(np.linalg.norm(d))
    if nah and L > nah: d = d * (nah / L); t = e + d; L = nah
    return (t[0], t[1], t[2], L, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / L)), fov)
NP = QM.NP; SCHRITT = QM.SCHRITT
SCHNEE = graben.SCHNEE
OFF_KH = (0.47, 0.41, 0.28)                                                      # Offiziersrock (etwas heller/brauner als die Mannschaft)


# ----------------------------------------------------------------------------------------------------------- Bildzeichen
def _s_warn(d, P, linie, s):
    """Warnung: Gewehr und ein grosses Ausrufezeichen."""
    linie([(-1.0, 0.40), (0.0, -0.02)], blase.TINTE, max(3, int(s * 0.20))); linie([(0.0, -0.02), (0.55, -0.24)], blase.TINTE, max(2, int(s * 0.10)))
    d.polygon([P(0.62, -0.95), P(0.92, -0.95), P(0.84, 0.30), P(0.70, 0.30)], fill=blase.ROT); q = P(0.77, 0.70); r = 0.13 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.ROT)
def _s_frohe(d, P, linie, s):
    """Ruf hinueber: Tannenbaum und Stern."""
    for a, b, w in ((-0.82, -0.30, 0.34), (-0.50, 0.10, 0.50), (-0.14, 0.52, 0.66)): d.polygon([P(0.0, a), P(w, b), P(-w, b)], fill=blase.GRUEN)
    d.rectangle([*P(-0.09, 0.52), *P(0.09, 0.80)], fill=(110, 80, 50)); x, y = P(0.0, -0.86); r = 0.12 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=blase.BERN)
blase.EXTRA.update(r_warn=_s_warn, r_frohe=_s_frohe)


def worte(s, t0, t1):
    W_ = s.split(); n = sum(len(w) + 1 for w in W_); c = 0; out = []
    for w in W_: out.append((w, t0 + (t1 - t0) * c / n)); c += len(w) + 1
    return out


def kapitaen(**kw):
    """Britischer Offizier: Rock etwas heller, Koppel mit Schulterriemen (Sam Browne), Schirmmuetze; sonst wie front.soldat (Gesicht wie alle: keines)."""
    kw.setdefault("h", 1.78); kw.setdefault("coat", OFF_KH); kw.setdefault("legs", tuple(c * 0.86 for c in OFF_KH)); g = front.soldat(deutsch=False, nah=True, **kw); s = g.s; d = Geo(); br = (0.30, 0.19, 0.11)
    d.revolve([(0.198 * s, 0.045 * s), (0.204 * s, 0.050 * s), (0.204 * s, 0.085 * s), (0.198 * s, 0.090 * s)], 20, br)
    I.limb(d, (0.150 * s, -0.115 * s, 0.560 * s), (0.185 * s, 0.150 * s, 0.075 * s), 0.011 * s, 0.011 * s, br, 6); I.limb(d, (-0.150 * s, -0.115 * s, 0.560 * s), (-0.175 * s, 0.150 * s, 0.075 * s), 0.011 * s, 0.011 * s, br, 6)
    I.add(g, d, g.T @ I.sc(0.84, 1, 1)); return g


def _pc(src, dst):
    """Koeffizienten fuer Image.transform(PERSPECTIVE): Ausgabe-Ecken dst -> Eingabe-Ecken src."""
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
def tuch_text(o, cam, ecken, zeilen, col=(30, 28, 26), alpha=1.0, fnt="Inter-Bold.otf"):
    """Schrift auf einem Tuch (ecken = 4 Weltpunkte: oben links, oben rechts, unten rechts, unten links, von vorn gesehen) – perspektivisch aufs Bild gelegt."""
    if alpha <= 0.004: return
    Q = [cam.px(p) for p in ecken]
    if any(q is None for q in Q): return
    QS = drei.QS; xs = [q[0] for q in Q]; ys = [q[1] for q in Q]; bw = max(xs) - min(xs); bh = max(ys) - min(ys)
    if bw < 8 or bh < 3: return
    tw, th = 1200, int(1200 * 0.42); im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = len(zeilen); sz = th / n * 0.62
    for i, s in enumerate(zeilen):
        f = drei.font(fnt, sz / QS); w = f.getlength(s); sc = min(1.0, tw * 0.88 / max(w, 1)); f = drei.font(fnt, sz * sc / QS); w = f.getlength(s); bb = f.getbbox(s)
        d.text(((tw - w) / 2, th * (i + 0.5) / n - (bb[1] + bb[3]) / 2), s, font=f, fill=(*col, 255))
    dst = [(q[0] * QS, q[1] * QS) for q in Q]; src = [(0, 0), (tw, 0), (tw, th), (0, th)]
    try: c = _pc(src, dst)
    except np.linalg.LinAlgError: return
    lay = im.transform(o.im.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    if alpha < 1.0: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    o.im.alpha_composite(lay); o.used = True


def ecke_karte(im, a, t, punkte, unter=None, ecke="ro", name=None, weg=None, u=1.0):
    """Kleine Flandern-Karte in der Bildecke (Grund wie lageplan.nah, aber ohne Wenzls Weg): punkte = [(lon, lat, farbe, aktiv)], weg = [(lon, lat), …] bis Anteil u."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = lageplan._ngrund(k).copy(); dr = ImageDraw.Draw(g); xy = lambda p: lageplan._nxy(p[0], p[1], k)
    if weg:
        Q = [xy(p) for p in weg]; s = np.concatenate([[0], np.cumsum([math.dist(Q[i], Q[i + 1]) for i in range(len(Q) - 1)])]); L = s[-1] * min(1.0, max(0.0, u)); V = [Q[0]]
        for i in range(len(Q) - 1):
            if s[i + 1] <= L: V.append(Q[i + 1])
            else: f_ = (L - s[i]) / max(s[i + 1] - s[i], 1e-6); V.append((Q[i][0] + (Q[i + 1][0] - Q[i][0]) * f_, Q[i][1] + (Q[i + 1][1] - Q[i][1]) * f_)); break
        if len(V) > 1: dr.line(V, fill=(232, 176, 72, 220), width=max(2, int(2.4 * k)), joint="curve")
    for (lo, la, col, aktiv) in punkte:
        x, y = xy((lo, la)); r = ((5.5 + 1.2 * math.sin(t * 2.4)) if aktiv else 3.6) * k
        if aktiv: dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), outline=tuple(col) + (150,), width=max(1, int(1.4 * k)))
        dr.ellipse((x - r, y - r, x + r, y + r), fill=tuple(col) + (255,), outline=(20, 22, 26, 255))
    f2 = drei.font("Inter-Bold.otf", 13 * k / drei.QS)
    if name:
        dr.rectangle((0, g.size[1] - 34 * k, g.size[0], g.size[1]), fill=(20, 22, 26, 240)); dr.text((12 * k, g.size[1] - 17 * k), name, font=f2, fill=(232, 176, 72, 255), anchor="lm")
        if unter: dr.text((12 * k + dr.textlength(name + "   ", font=f2), g.size[1] - 17 * k), "·   " + unter, font=f2, fill=(210, 210, 200, 255), anchor="lm")
    dr.rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
    m = int(36 * k); x0 = W - g.size[0] - m if ecke[0] == "r" else m; y0 = m if ecke[1] == "o" else H - g.size[1] - m
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (x0, y0)); return np.asarray(b.convert("RGB"))


def regen(o, t, a, n=520, seed=7):
    """Regen als feine, schraege Striche ueber dem Bild (Overlay); ruhig, nicht flimmernd: jeder Strich faellt stetig."""
    if a <= 0.004: return
    r = np.random.default_rng(seed); X = r.uniform(-200, 2120, n); Y0 = r.uniform(0, 1300, n); V = r.uniform(900, 1300, n); L = r.uniform(16, 34, n); A = r.uniform(0.10, 0.28, n)
    lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS
    for x, y0, v, l_, al in zip(X, Y0, V, L, A):
        y = (y0 + v * t) % 1300 - 110; xx = x - 0.18 * (y + 110)
        d.line([(xx * QS, y * QS), ((xx - 0.18 * l_) * QS, (y + l_) * QS)], fill=(200, 208, 222, int(255 * al * a)), width=max(1, int(1.3 * QS)))
    o.im.alpha_composite(lay); o.used = True


class Welt(QM.Szene):
    """Front + Graben (ein Bau fuer eine Szene). Koordinaten wie q_messines: u = Meter nach Osten, v = nach Norden um (x0, y0)."""
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.G = G = graben.Graben(R, F, furchen=False)
        self._g = {}; self._skey = None; self._sdir = None; self._dyn = {}; self.x0, self.y0, self.ab = G.x0, G.y0, G.ab
        self._ao0 = {k: getattr(R, k) for k in ('ao_rad', 'ao_weich', 'ao_k') if hasattr(R, k)}; self.kv = np.array([k[1] - G.y0 for k in G.koepfe])
        self._kleinzeug(); f = Geo(); f.sphere((0, 0, 0), 1.0, (1.0, 0.80, 0.42), 1.0, 8, 6); self.m_flamme = R.mesh(f); self.m_hauch = G.m_hauch; self._zc = {}
        self.m_auftakt = None

    # ------------------------------------------------------------------------------------------- Ort
    def z(self, u, v):
        k = (round(float(u), 2), round(float(v), 2)); h = self._zc.get(k)
        if h is None: h = self._zc[k] = float(self.G.z(u, v))
        return h
    def P(self, u, v, dz=0.0): return (self.x0 + u, self.y0 + v, self.z(u, v) + dz)
    def stufe_b(self, v):
        """Britischer Schuetzenauftritt (wie graben._leute): (u, z) der Fuesse."""
        u = self.ub(v) + 0.45; return u, self.z(u, v) + 0.75
    def stufe_d(self, v):
        u = self.uc(v) - 0.56; return u, self.z(u, v)
    def brust_d(self, v):
        """Auf der deutschen Brustwehr stehend (Krone westlich des Grabens)."""
        u = self.uc(v) - 2.15; return u, self.z(u, v) + 0.02
    def brust_b(self, v):
        u = self.ub(v) + 2.2; return u, self.z(u, v) + 0.02

    def mesh_dyn(self, name, geo):
        R = self.R; alt = self._dyn.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self._dyn[name] = m; return m

    # ------------------------------------------------------------------------------------------- Zeichnen (ohne graben.m_leute)
    def schatten(self, stat, dyn, c=None, rad=300.0, soft=0.5):
        R, G = self.R, self.G; key = (tuple(id(m[0]) for m in stat), None if c is None else tuple(round(x, 1) for x in c), rad); sd = tuple(round(float(x), 5) for x in R.env["sunDir"])
        if dyn or key != self._skey or sd != self._sdir:
            R.sonne([G.m_band, G.m_feld, G.m_ausbau, G.m_feld2] + list(stat), center=c if c is not None else (G.x0 - G.ab / 2, G.y0, self.F.z0), radius=rad, soft=soft); self._skey = None if dyn else key; self._sdir = sd
        if dyn:
            fb = R._sunfbo[1]; fb.use(); sp = R.sprog
            for m, M in dyn:
                k = id(m[0])
                if k not in R._vbo: continue
                if k not in R._svao: R._svao[k] = R.ctx.vertex_array(sp, [(R._vbo[k], "3f 28x", "p")])
                sp["M"].write(np.asarray(M, float).T.astype("f4").tobytes()); R._svao[k].render()
            sp["M"].write(np.eye(4).T.astype("f4").tobytes())

    def welt(self, cam, L, tl=0.0, dyn=(), stat=(), leben=False, fog=1.0, sc=None, alpha=None):
        """alpha = {id(netz[0]): Deckkraft} fuer Netze, die ein-/ausgeblendet werden (Zeitraffer s_ruhe 1512–1515); fehlt ein Netz, gilt 1."""
        R, G = self.R, self.G; R.env = {k: L[k] for k in ("sunDir", "sunCol", "skyCol", "gndCol", "fogCol", "zenith", "stars")}; R.lights = []
        sc = sc or {}; self.schatten(stat, dyn, sc.get("c"), sc.get("rad", 300.0), sc.get("soft", 0.5)); R.shadow(None); R.begin(cam, fog=fog * 0.9 / max(cam.dist * 9.0, 260.0))
        e = np.array(cam.eye, float); D = 0.8 * cam.far
        if L["scheibe"] > 0.01:
            p = e + np.array(L["sunDir"]) * D; s = L["scheibe"]
            for rad, al, em in [(900.0 * 0.945 ** k, 0.012 + 0.0012 * k, 1.0 + 0.02 * k) for k in range(44)] + [(70.0, 1.0, 3.4)]:
                R.draw(G.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad * D / 6000.0), alpha=al * s, emis=em, lit=0.0, depth_write=False)
        R.draw(G.m_wolken, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=L["wa"], lit=0.0, tint=L["wolke"], depth_write=False)
        R.draw(G.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum); R.draw(G.m_feld); R.draw(G.m_band); R.draw(G.m_ausbau); R.draw(G.m_feld2)
        da = (lambda m: alpha.get(id(m[0]), 1.0)) if alpha else (lambda m: 1.0)
        for m in stat:
            a_ = da(m)
            if a_ > 0.01: R.draw(m, alpha=min(1.0, a_))
        for m, M in dyn:
            a_ = da(m)
            if a_ > 0.01: R.draw(m, M, alpha=min(1.0, a_))
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
        if a > 0.01: R.line(G.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)

    def ao(self, cam):
        if drei.LOOK: R = self.R; R.ao_rad = float(np.clip(0.22 * cam.dist, 0.05, 0.9)); nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_

    def hauch(self, p, ang, ta, i=0, a=0.20):
        """Atemwolke vor dem Mund (p = Kopfmitte, ang = Blickrichtung)."""
        u = ((ta + 1.3 * i) % 3.6) / 3.6
        if u < 0.5: q = u / 0.5; self.R.draw(self.m_hauch, I.place(p[0] + (0.14 + 0.30 * q) * math.cos(ang), p[1] + (0.14 + 0.30 * q) * math.sin(ang), p[2] - 0.05 + 0.10 * q, 0.0, 0.035 + 0.10 * q), alpha=a * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)

    def blitz(self, p, t, t0, gross=1.0):
        """Muendungsfeuer (kurz, weich) und ein Woelkchen Pulverdampf."""
        d = t - t0
        if 0.0 <= d < 0.12: self.R.schein(p, 0.9 * gross, (1.0, 0.82, 0.50), 0.9 * (1 - d / 0.12)); self.R.draw(self.m_flamme, I.place(p[0], p[1], p[2], 0.0, 0.06 * gross), emis=2.2 * (1 - d / 0.12), lit=0.0)
        self.rauch(p, d / 2.4, 0.9 * gross, 0.45)

    def lupe_bild(self, cam, L, tl=0.0, dyn=(), stat=(), sc=None, schrift=None, extra=None):
        """Quadratisches Lupenbild; schrift(o, cam) darf Tuchschrift aufs Bild legen, extra() zeichnet weitere Dinge in die Welt (Muendungsfeuer)."""
        self.ao(cam); self.welt(cam, L, tl, dyn, stat, sc=sc)
        if extra: extra()
        o = Overlay(cam)
        if schrift: schrift(o, cam)
        li = Image.fromarray(self.R.end(o.im if o.used else None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0)); w, h = li.size; return li.crop(((w - h) // 2, 0, (w + h) // 2, h))

    # ------------------------------------------------------------------------------------------- Auftakt t_befehle (Messines, 27.12., Abend) – auch das Ende von s_ruhe blendet hierauf
    MV = 10.0                                                                     # Mitte des Bildes (v)
    def _auftakt_bau(self):
        """Gruppen zwischen den Linien (wenige, gemischt; „it lasts longer“), Schuetzen auf beiden Auftritten; ein Netz."""
        if self.m_auftakt is not None: return
        r = np.random.default_rng(2712); g = Geo(); ab = self.ab; self.gruppen = []
        for (cu, cv, nd, nb) in ((-0.42, 34.0, 2, 2), (-0.55, 6.0, 2, 3), (-0.47, -22.0, 3, 1), (-0.36, 58.0, 2, 1), (-0.60, -48.0, 1, 2), (-0.50, 80.0, 2, 2)):
            u0 = cu * ab; n = nd + nb; self.gruppen.append((u0, cv))
            for k in range(n):
                w = 2 * math.pi * (k + r.uniform(-0.2, 0.2)) / n; u = u0 + 0.75 * math.cos(w); v = cv + 0.75 * math.sin(w)
                f = self.deutscher(k % 5, turn=r.uniform(-0.3, 0.3), arms=((0.12, 0.3), (0.12, 0.25))) if k < nd else self.brite(k % 3, turn=r.uniform(-0.3, 0.3), arms=((0.12, 0.3), (0.12, 0.25)))
                I.add(g, f, I.place(*self.P(u, v), w + math.pi + r.uniform(-0.3, 0.3)))
        for v in np.arange(-60.0, 100.0, 9.0):                                    # Posten auf beiden Auftritten (deutsch: Blick nach Westen, britisch: nach Osten)
            vv = v + r.uniform(-2.0, 2.0); u, z = self.stufe_d(vv)
            I.add(g, self.deutscher(int(abs(vv)) % 5, reach=((0.50, 0.17, 1.26), (0.50, -0.17, 1.26)), turn=r.uniform(-0.2, 0.2)), I.place(self.x0 + u, self.y0 + vv, z, math.pi))
        for v in np.arange(-56.0, 100.0, 11.0):
            vv = v + r.uniform(-2.0, 2.0); u, z = self.stufe_b(vv); I.add(g, self.brite(int(abs(vv)) % 3, turn=r.uniform(-0.3, 0.3)), I.place(self.x0 + u, self.y0 + vv, z, 0.0))
        self.m_auftakt = self.R.mesh(g)

    def kolonne(self, ta, dyn):
        """Abloesung der Briten gegenueber (27.12.): die alte Kompanie zieht hinter dem Graben nach Sueden/Westen ab, die neue kommt von dort.
        Zwei Reihen auf dem Pfad 9 m hinter dem britischen Graben. -> Liste der Koepfe der Neuen."""
        out = []
        for k in range(12):                                                       # die Alten: gehen nach Sueden weg (v faellt)
            s = 1.05 * (ta - 1576.6) - 2.1 * k; v = 64.0 - s
            if s < -0.5: continue
            u = self.ub(v) - 9.0 - 0.6 * math.sin(v / 9.0); ph = s / SCHRITT + 0.29 * k; dyn.append((self.g_b(k % 3, ph), I.place(*self.P(u, v), -math.pi / 2)))
        for k in range(12):                                                       # die Neuen: kommen von Sueden (v steigt), etwas weiter westlich
            s = 1.05 * (ta - 1574.0) - 2.1 * k; v = -62.0 + s
            if s < -0.5: continue
            u = self.ub(v) - 12.0 - 0.6 * math.sin(v / 11.0); ph = s / SCHRITT + 0.41 * k; dyn.append((self.g_b(3 + k % 3, ph), I.place(*self.P(u, v), math.pi / 2))); out.append((u, v))
        return out

    def auftakt_cam(self, ta):
        ab = self.ab; mv = self.MV
        return KG.fahrt([(1573.6, (self.x0 - ab * 0.55, self.y0 + mv - 6.0, self.F.z0, 168.0, 346.0, 24.0, 38.0)), (1580.0, (self.x0 - ab * 0.56, self.y0 + mv - 2.0, self.F.z0, 156.0, 349.0, 23.0, 38.0)),
                         (1587.5, (self.x0 - ab * 0.57, self.y0 + mv + 2.0, self.F.z0, 146.0, 352.0, 22.5, 38.0))], ta)

    def auftakt(self, ta, schrift=True):
        """t_befehle 1574,4–1587: vor Messines dauert es laenger – Gruppen zwischen den Linien, Abloesung der Briten, dann kommt der Regen."""
        self._auftakt_bau(); cam = self.auftakt_cam(ta); w_r = ramp(ta, 1582.3, 1585.0); L = mix(mix(GRAUTAG, ABEND, 0.55), REGEN, w_r)
        dyn = []; neu = self.kolonne(ta, dyn); self.ao(cam); self.welt(cam, L, ta, dyn, (self.m_auftakt,), fog=1.0 + 1.6 * w_r); o = Overlay(cam)
        regen(o, ta, 0.85 * ramp(ta, 1582.6, 1584.2))
        if not schrift: return self.R.end(o.im if o.used else None, bloom=0.40, thr=1.0, vig=0.34, fade=1.0), cam
        KG.tafel(o, "IN FRONT OF MESSINES", "27 DECEMBER 1914", pulse(ta, 1576.9, 1582.3, 0.4, 0.4))
        g0 = self.gruppen[1]; KG.schild(o, self.P(g0[0], g0[1], 1.9), "STILL BETWEEN THE LINES", pulse(ta, 1577.3, 1579.6, 0.35, 0.4), 110, -110, 26, AMBER)
        if neu:
            uv = neu[min(2, len(neu) - 1)]; KG.schild(o, self.P(uv[0], uv[1], 1.9), "THE NEW BATTALION", pulse(ta, 1578.0, 1582.3, 0.35, 0.4), -120, -120, 26, KHAKI, sub="RELIEF · 27 DEC")
        ua, va = self.ub(40.0) - 9.0, 40.0
        a_alt = pulse(ta, 1577.4, 1580.1, 0.35, 0.4)
        if a_alt > 0 and 1576.6 < ta: v_ = 64.0 - 1.05 * (ta - 1576.6); KG.schild(o, self.P(self.ub(v_) - 9.0, v_, 1.9), "RELIEVED", a_alt, -110, 90, 24, TEXT)
        g1 = self.gruppen[0]; KG.schild(o, self.P(g1[0], g1[1], 1.9), "THE NEW ONES CARRY ON", pulse(ta, 1580.3, 1582.4, 0.35, 0.4), 100, -100, 26, AMBER)
        KG.tafel(o, "THE RAIN RETURNS", "THAW AFTER THE FROST", pulse(ta, 1582.7, 1586.4, 0.4, 0.4), farbe=HELL)
        im = self.R.end(o.im if o.used else None, bloom=0.40, thr=1.0, vig=0.34, fade=1.0)
        # Runde 13: keine Eckkarte mehr – t_befehle kommt jetzt ueber die grosse Ortskarte (St. Yvon -> Messines) hier herein
        return im, cam
