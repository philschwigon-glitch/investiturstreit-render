"""Hohe Aufloesung ohne Aenderung der Szenen: dieselben Zeichenbefehle, aber jedes Bild hat intern Q-mal so viele Pixel.

Die Szenen rechnen weiter in 1920x1080 ("logische" Pixel). Diese Schicht ersetzt Image, ImageDraw, ImageFilter und
ImageChops durch Huellen, die alle Groessen, Koordinaten, Strichbreiten, Schriftgroessen und Unschaerfen mit Q
multiplizieren. So wird nativ in 3840x2160 gezeichnet (Q = 2), nichts wird hochskaliert. Geladene Bilddateien behalten
ihre eigene Aufloesung (q = 1) und werden erst beim resize auf die Zielgroesse mal Q gebracht.
Eingeschaltet in sarajevo.py ueber die Umgebungsvariable SCALE (1 = aus, dann wird Pillow direkt benutzt).
"""
import numpy as np
from PIL import Image as _I, ImageChops as _C, ImageDraw as _D, ImageFilter as _Fl, ImageFont as _F

Q = 2
_big = {}


def _u(x):
    return x.p if isinstance(x, LImg) else x


def _sc(v, s):
    if isinstance(v, np.ndarray):
        v = v.tolist()
    if isinstance(v, (list, tuple)):
        return type(v)(_sc(a, s) for a in v)
    return v * s


def _ri(v, s):
    return tuple(int(round(a * s)) for a in v)


def _d(n, q):
    return n // q if n % q == 0 else n / q


def _fnt(f, s):
    if f is None or s == 1:
        return f
    key = (f.path, f.size, s)
    if key not in _big:
        _big[key] = _F.truetype(f.path, int(round(f.size * s)))
    return _big[key]


class LImg:
    """Bild mit logischer Groesse; p ist das echte Pillow-Bild, q der Faktor zwischen beiden."""
    __slots__ = ("p", "q")

    def __init__(self, p, q):
        self.p, self.q = p, q

    size = property(lambda s: (_d(s.p.width, s.q), _d(s.p.height, s.q)))
    width = property(lambda s: _d(s.p.width, s.q))
    height = property(lambda s: _d(s.p.height, s.q))
    mode = property(lambda s: s.p.mode)

    def __array__(self, dtype=None, copy=None):
        return np.asarray(self.p, dtype=dtype)

    def _w(self, p):
        return LImg(p, self.q)

    def convert(self, *a, **k):
        return self._w(self.p.convert(*a, **k))

    def copy(self):
        return self._w(self.p.copy())

    def point(self, *a, **k):
        return self._w(self.p.point(*a, **k))

    def getchannel(self, c):
        return self._w(self.p.getchannel(c))

    def reduce(self, k):
        return self._w(self.p.reduce(k))

    def filter(self, f):
        return self._w(self.p.filter(f.real(self.q) if isinstance(f, _LF) else f))

    def resize(self, size, resample=None, box=None, **k):
        ps = (max(1, int(round(size[0] * Q))), max(1, int(round(size[1] * Q))))
        if box is not None:
            box = tuple(b * self.q for b in box)
        return LImg(self.p.resize(ps, resample, box=box, **k), Q)

    def crop(self, box):
        return self._w(self.p.crop(_ri(box, self.q)))

    def rotate(self, angle, resample=0, expand=0, center=None, translate=None, fillcolor=None):
        return self._w(self.p.rotate(angle, resample=resample, expand=expand, center=None if center is None else _sc(tuple(center), self.q),
                                     translate=None if translate is None else _sc(tuple(translate), self.q), fillcolor=fillcolor))

    def _same(self, im):
        if isinstance(im, LImg) and im.q != self.q:
            raise ValueError("gross: Bilder mit verschiedenem Faktor (%d, %d): erst resize" % (im.q, self.q))
        return _u(im)

    def paste(self, im, box=None, mask=None):
        self.p.paste(self._same(im), None if box is None else _ri(box, self.q), None if mask is None else self._same(mask))

    def alpha_composite(self, im, dest=(0, 0), source=(0, 0)):
        self.p.alpha_composite(self._same(im), _ri(dest, self.q), _ri(source, self.q))

    def putalpha(self, a):
        self.p.putalpha(self._same(a))

    def save(self, *a, **k):
        return self.p.save(*a, **k)

    def tobytes(self, *a, **k):
        return self.p.tobytes(*a, **k)


class _LF:
    def __init__(self, kind, v):
        self.kind, self.v = kind, v

    def real(self, q):
        if self.kind == "blur":
            return _Fl.GaussianBlur(self.v * q)
        return _Fl.MaxFilter((self.v - 1) * q + 1)


class ImageFilter:
    GaussianBlur = staticmethod(lambda r: _LF("blur", r))
    MaxFilter = staticmethod(lambda n: _LF("max", n))


class ImageChops:
    @staticmethod
    def multiply(a, b):
        return LImg(_C.multiply(a._same(b) and a.p, b.p), a.q)


class Image:
    LANCZOS, BICUBIC, BILINEAR, NEAREST = _I.LANCZOS, _I.BICUBIC, _I.BILINEAR, _I.NEAREST
    Image = LImg

    @staticmethod
    def new(mode, size, color=0):
        return LImg(_I.new(mode, (int(round(size[0] * Q)), int(round(size[1] * Q))), color), Q)

    @staticmethod
    def open(path):
        return LImg(_I.open(path), 1)

    @staticmethod
    def fromarray(arr, mode=None, logical=False):
        """logical=True: das Feld hat die logische Groesse (weicher Verlauf) und wird auf die echte gebracht."""
        im = _I.fromarray(arr, mode) if mode else _I.fromarray(arr)
        if logical:
            return LImg(im.resize((im.width * Q, im.height * Q), _I.BICUBIC), Q)
        return LImg(im, Q)

    @staticmethod
    def blend(a, b, k):
        return LImg(_I.blend(a._same(b) and a.p, b.p, k), a.q)

    @staticmethod
    def composite(a, b, m):
        return LImg(_I.composite(a.p, a._same(b), a._same(m)), a.q)

    @staticmethod
    def alpha_composite(a, b):
        return LImg(_I.alpha_composite(a.p, a._same(b)), a.q)


class _Draw:
    def __init__(self, im):
        self.d, self.s = _D.Draw(im.p), im.q

    def _shape(self, fn, xy, fill, outline, width, **k):
        if outline is not None:
            k["outline"], k["width"] = outline, int(round((1 if width is None else width) * self.s))
        getattr(self.d, fn)(_sc(xy, self.s), fill=fill, **k)

    def line(self, xy, fill=None, width=None, joint=None):
        self.d.line(_sc(xy, self.s), fill=fill, width=int(round((1 if not width else width) * self.s)), joint=joint)

    def ellipse(self, xy, fill=None, outline=None, width=None):
        self._shape("ellipse", xy, fill, outline, width)

    def polygon(self, xy, fill=None, outline=None, width=None):
        self._shape("polygon", xy, fill, outline, width)

    def rectangle(self, xy, fill=None, outline=None, width=None):
        self._shape("rectangle", xy, fill, outline, width)

    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None, width=None):
        self._shape("rounded_rectangle", xy, fill, outline, width, radius=radius * self.s)

    def text(self, xy, text, font=None, **k):
        self.d.text(_sc(tuple(xy), self.s), text, font=_fnt(font, self.s), **k)

    def textlength(self, text, font=None, **k):
        return self.d.textlength(text, font=_fnt(font, self.s), **k) / self.s

    def textbbox(self, xy, text, font=None, **k):
        return tuple(v / self.s for v in self.d.textbbox(_sc(tuple(xy), self.s), text, font=_fnt(font, self.s), **k))


class ImageDraw:
    Draw = staticmethod(_Draw)
