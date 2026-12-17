"""rueck · Bausteine fuer den Schluss v3 (v_augenblicke, w_kain, x_schluss): Rueckblicke aus frueheren Szenen OHNE deren Schrift, Standbilder,
langsame Fahrten in Standbilder, gerahmte Bildkarten, die Folge der Einstellungen mit weichen Ueberblendungen.

Rueckblicke (fremd.py, GL-Kontext-Regel): Jede fremde Szene wird hoechstens EINMAL je Prozess geladen. Beim Laden werden ALLE Standbilder gemerkt, die die
eigene Szene von ihr braucht (STILL); wird sie nicht auch lebend gebraucht, wird sie danach sofort freigegeben (lokal 15 GB). Lebende Rueckblicke einer Szene
liegen in EINEM zusammenhaengenden Block. Faengt ein Teil-Render mitten in der Szene an, baut er die fremde Szene dafuer einmal selbst (nur Rechenzeit).
Zwischen zwei Einstellungen mit verschiedenen fremden Szenen steht das abgehende Bild waehrend der Blende still (sonst baute max_n = 1 je Bild beide neu)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, fremd
from drei import Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM

W, H = drei.W, drei.H
GRUND = (9, 13, 22)


class Rueck:
    def __init__(self, R, still, lebend=()):
        """R: eigener Renderer; still: {modul: (filmsekunden, …)}; lebend: Module, die auch lebend gebraucht werden (bleiben geladen)."""
        self.R = R; self.FR = fremd.Fremd(max_n=1); self.STILL = {m: tuple(v) for m, v in still.items()}; self.lebend = set(lebend); self.st = {}

    def _bild(self, z, modul, t_film):
        """Ein Bild der geladenen fremden Szene ohne ihre Schrift (R.end ohne Overlay; Eckkarten/Tafeln, die nach R.end aufgelegt werden, abgeschaltet)."""
        import lageplan, helmbild
        R = z.R; orig = R.end
        def roh(*a, **kw):
            kw.pop("overlay", None); return orig(*((None,) + tuple(a[1:])), **kw)
        def gleich(im, *a, **kw): return im
        alt = (lageplan.nah, lageplan.abschnitt, lageplan.drauf, helmbild.drauf)
        R.end = roh; lageplan.nah = lageplan.abschnitt = lageplan.drauf = helmbild.drauf = gleich
        lk = None
        try:
            import lagekarte; lk = lagekarte.drauf if hasattr(lagekarte, "drauf") else None
            if lk is not None: lagekarte.drauf = gleich
        except Exception: lk = None
        if modul == "p_weihnachtstag": z.schrift = lambda *a, **kw: None                                           # p legt seine Schrift selbst auf
        # Schrift, Tafeln und Lupen, die eine Szene selbst aufs Bild legt (z. B. q_messines ueber _post): Text, Tafelgrund, Lupe, Schild, Tafel abschalten
        import gemein as KG
        alt2 = (Overlay.text, Overlay.plate, KG.lupe, KG.tafel, KG.schild)
        Overlay.text = lambda self, *a, **kw: (0, 0, 0, 0); Overlay.plate = lambda self, *a, **kw: None
        KG.lupe = KG.tafel = KG.schild = lambda *a, **kw: None
        z.R.ctx.__enter__()
        try: return np.array(z.frame(float(t_film) - z.A0))
        finally:
            Overlay.text, Overlay.plate, KG.lupe, KG.tafel, KG.schild = alt2
            del R.end; lageplan.nah, lageplan.abschnitt, lageplan.drauf, helmbild.drauf = alt
            if lk is not None:
                import lagekarte; lagekarte.drauf = lk
            if modul == "p_weihnachtstag" and "schrift" in z.__dict__: del z.schrift

    def _laden(self, modul):
        z = self.FR.szene(modul)
        try:
            for ts in self.STILL.get(modul, ()):
                if (modul, ts) not in self.st: self.st[(modul, ts)] = self._bild(z, modul, ts)
        finally: self.R.ctx.__enter__()
        return z

    def still(self, modul, t_film):
        key = (modul, t_film)
        if key not in self.st:
            if t_film not in self.STILL.get(modul, ()): self.STILL[modul] = self.STILL.get(modul, ()) + (t_film,)
            self._laden(modul)
            if modul not in self.lebend: self.FR.frei(modul); self.R.ctx.__enter__()
        return self.st[key]

    def live(self, modul, t_film):
        z = self._laden(modul)
        try: return self._bild(z, modul, t_film)
        finally: self.R.ctx.__enter__()                                                                        # eigener GL-Kontext wieder aktuell

    def frei(self, modul): self.FR.frei(modul); self.R.ctx.__enter__()


def datei(name):
    """Kleines festes Rueckblick-Bild aus data/ (fuer Karten, deren Szene zu teuer zu laden ist; z. B. rueck_stricke.jpg = e_lechfeld 188,5 s,
    Ausschnitt, ohne Schrift, erzeugt 17.12. mit wf/sc/erkunde.py). Aendert sich die Szene dort, das Bild neu erzeugen."""
    import os
    if name not in _CACHE:
        _CACHE[name] = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", name)).convert("RGB"))
    return _CACHE[name]


# ---------------------------------------------------------------------------------------------------- Bildbausteine (2D)
def kb(rgb, z, cx=0.5, cy=0.5, k=1.0):
    """Ausschnitt um (cx, cy) (Anteile), Vergroesserung z >= 1, weich skaliert; k = Helligkeit. -> float-Feld."""
    h, w = rgb.shape[:2]; cw, ch = w / z, h / z; x0 = float(np.clip(cx * w - cw / 2, 0, w - cw)); y0 = float(np.clip(cy * h - ch / 2, 0, h - ch))
    b = np.asarray(Image.fromarray(np.asarray(rgb, np.uint8)).resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))).astype(np.float32)
    return b * k if k != 1.0 else b

def deck(b, o):
    """float/uint8-Feld + Overlay -> uint8."""
    b = np.asarray(b, np.float32)
    if o is None or not o.used: return np.clip(b + 0.5, 0, 255).astype(np.uint8)
    ov = np.asarray(o.im).astype(np.float32); al = ov[..., 3:4] / 255.0
    return np.clip(b * (1 - al) + ov[..., :3] * al + 0.5, 0, 255).astype(np.uint8)

def mische(A, B, w):
    if w <= 0.0: return np.asarray(A)
    if w >= 1.0: return np.asarray(B)
    return (np.asarray(A, np.float32) * (1 - w) + np.asarray(B, np.float32) * w + 0.5).astype(np.uint8)

def grund(k=1.0, c=GRUND):
    """Dunkler Grund mit weicher Randabdunklung (float)."""
    Q = drei.QS; key = ("g", Q, c)
    if key not in _CACHE:
        yy, xx = np.mgrid[0:H * Q, 0:W * Q]; d = np.hypot((xx / (W * Q) - 0.5) * 1.6, (yy / (H * Q) - 0.5) * 1.6)
        m = np.clip(1.15 - 0.55 * d, 0.35, 1.15)[..., None]; _CACHE[key] = np.array(c, np.float32) * m
    return _CACHE[key] * k
_CACHE = {}

def rand_rot(b, a, farbe=(120.0, 18.0, 14.0), staerke=0.38):
    """Der Bildrand faerbt sich weich rot (innen sieht es noch anders aus / Hass)."""
    if a <= 0.004: return b
    Q = drei.QS; key = ("r", Q)
    if key not in _CACHE:
        h, w = H * Q, W * Q; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)); _CACHE[key] = (np.clip((d - 0.72) / 0.60, 0, 1) ** 1.6)[..., None]
    m = _CACHE[key] * staerke * a; return np.asarray(b, np.float32) * (1 - m) + np.array(farbe, np.float32) * m

def karte(dst, rgb, box, a, rahmen=(120, 140, 175), glut=0.0, glut_col=AMBER, grau=0.0):
    """Gerahmtes Standbild in ein float-Feld setzen: box = (x0, y0, x1, y1) in logischen Bildpunkten; a = Deckkraft; glut = warmer Schein um den Rahmen;
    grau 0..1 = entsaettigt und dunkler (zurueckgetreten)."""
    if a <= 0.004: return dst
    Q = drei.QS; x0, y0, x1, y1 = [int(round(v * Q)) for v in box]; bw, bh = x1 - x0, y1 - y0
    src = np.asarray(Image.fromarray(np.asarray(rgb, np.uint8)).resize((bw, bh), Image.LANCZOS)).astype(np.float32)
    if grau > 0: g = src.mean(axis=2, keepdims=True); src = (src * (1 - grau) + g * grau) * (1 - 0.45 * grau)
    r = max(2, int(5 * Q))
    if glut > 0.004:
        for k in range(6, 0, -1):
            rr = r + int(k * 7 * Q); ya, yb, xa, xb = max(0, y0 - rr), min(dst.shape[0], y1 + rr), max(0, x0 - rr), min(dst.shape[1], x1 + rr)
            dst[ya:yb, xa:xb] = dst[ya:yb, xa:xb] * (1 - 0.06 * glut * a) + np.array(glut_col, np.float32) * 0.06 * glut * a
    ya, yb, xa, xb = max(0, y0 - r), y1 + r, max(0, x0 - r), x1 + r
    col = np.array(rahmen, np.float32) * (1 - glut) + np.array(glut_col, np.float32) * glut
    dst[ya:yb, xa:xb] = dst[ya:yb, xa:xb] * (1 - a) + col * a
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - a) + src * a
    return dst


class Folge:
    """Einstellungen mit weichen Ueberblendungen. S = [(Beginn, Bildfunktion(ta) -> RGB, fremd_modul_oder_None)], B = halbe Blenddauer je Grenze (Liste).
    Steht an einer Grenze auf BEIDEN Seiten ein fremdes Modul und sind es verschiedene, haelt das abgehende Bild waehrend der Blende an (einmal gerechnet)."""
    def __init__(self, S, B):
        self.S = S; self.B = B; self.frz = {}
    def __call__(self, ta):
        S, B = self.S, self.B
        for i in range(1, len(S)):
            g, d = S[i][0], B[i - 1]
            if abs(ta - g) < d:
                w = ease((ta - (g - d)) / (2 * d)); ma, mb = S[i - 1][2], S[i][2]
                if ma and mb and ma != mb:
                    if i not in self.frz: self.frz = {i: np.array(S[i - 1][1](g - d))}
                    A = self.frz[i]
                else: A = S[i - 1][1](ta)
                return mische(A, S[i][1](ta), w)
        k = max(i for i in range(len(S)) if i == 0 or ta >= S[i][0]); return S[k][1](ta)


def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))

def wort(o, ta, s_, t0, t1, xy, size, col, fnt="Inter-Bold.otf", d=0.35, sp=3.0, align="m"):
    """Ein Wort / eine kurze Zeile, die zu ihrer Sekunde einblendet und wieder geht."""
    a = auf(ta, t0, t1, d)
    if a > 0.004: o.text(xy, s_, fnt, size, col, a, align, sp)
    return a

def leiste(o, xy, s_, a, size=30, col=TEXT, sub=None, w=None):
    """Kleine dunkle Tafel mit einer Zeile (und Unterzeile), mittig um xy (oben)."""
    if a <= 0.004: return
    f = drei.font("Inter-Bold.otf", size); bw = (w or (f.getlength(s_) / drei.QS + 3.0 * len(s_))) + 60
    if sub: bw = max(bw, drei.font("Inter-Medium.otf", size * 0.62).getlength(sub) / drei.QS + 2.0 * len(sub) + 60)
    bh = size * 1.5 + (size * 0.95 if sub else 0) + 10; x, y = xy
    o.plate((x - bw / 2, y, x + bw / 2, y + bh), 0.84 * a); o.text((x, y + 10), s_, "Inter-Bold.otf", size, col, a, "m", 3.0)
    if sub: o.text((x, y + 12 + size * 1.25), sub, "Inter-Medium.otf", size * 0.62, TEXT_DIM, a, "m", 2.0)
