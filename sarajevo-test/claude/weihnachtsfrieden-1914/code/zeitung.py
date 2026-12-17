"""Zeitungsausschnitt „Der Feind“ (Runde 12, Nutzer zu 1:15: „the enemy“ als Zeitungsartikel statt nur Text, die Karte bleibt).
Liegt als flaches Blatt UEBER der Buendniskarte (Overlay, keine 3D-Flaeche -> kein Flimmern), unten mittig, leicht schraeg; darunter die englische Zeile.
Gemeinsam fuer das Ende von a_brief (74,7–76,2) und den Anfang von c_aufbruch (Uebernahme bildgleich, blendet 76,5–77,3 aus).
ANNAHMEN: Blattname „Schwandorfer Tagblatt“ (wie im ganzen Film, fuer 1914 nicht geprueft), Ausgabe Mittwoch 5. August 1914 (der Tag nach dem
britischen Kriegseintritt; 1.8.1914 war ein Samstag), Schlagzeile und Unterzeile sinngemaess – KEIN zitiertes Original. Der Fliesstext ist unleserlich (Balken)."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import drei, blase, gemein as KG

_bild = {}
def _f(groesse, fett=True, kursiv=False):
    from PIL import ImageFont
    n = "LiberationSerif-" + ("BoldItalic" if fett and kursiv else "Bold" if fett else "Italic" if kursiv else "Regular") + ".ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/liberation/" + n, groesse)

def blatt(w=560, h=318):
    """Ausschnitt als RGBA-Bild in Overlay-Aufloesung (logische w x h, mal QS), mit gerissenem Rand und weichem Schatten."""
    QS = drei.QS; key = (w, h, QS)
    if key in _bild: return _bild[key]
    s = 3 * QS; W_, H_ = w * s, h * s; pad = 24 * s
    im = Image.new("RGBA", (W_ + 2 * pad, H_ + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rng = np.random.default_rng(14)
    # Rand: leicht unregelmaessig (ausgeschnitten), Papier vergilbt
    P = []
    for i in range(41): P.append((pad + W_ * i / 40, pad + rng.uniform(-1.6, 1.6) * s))
    for i in range(1, 25): P.append((pad + W_ + rng.uniform(-1.6, 1.6) * s, pad + H_ * i / 24))
    for i in range(39, -1, -1): P.append((pad + W_ * i / 40, pad + H_ + rng.uniform(-2.2, 2.2) * s))
    for i in range(23, 0, -1): P.append((pad + rng.uniform(-1.6, 1.6) * s, pad + H_ * i / 24))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 7 * s, y + 9 * s) for x, y in P], fill=(2, 4, 9, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9 * s)))
    pap = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(pap).polygon(P, fill=(226, 214, 184, 255))
    yy, xx = np.mgrid[0:im.size[1], 0:im.size[0]]; v = np.hypot((xx - im.size[0] / 2) / (W_ / 2), (yy - im.size[1] / 2) / (H_ / 2)); fleck = 1.0 - 0.10 * np.clip(v - 0.55, 0, 1)   # Raender etwas dunkler (alt)
    a = np.asarray(pap, np.float32); a[..., :3] *= fleck[..., None]; pap = Image.fromarray(a.astype(np.uint8)); im.alpha_composite(pap); d = ImageDraw.Draw(im)
    tinte = (34, 28, 24, 255); x0, x1 = pad + 18 * s, pad + W_ - 18 * s; y = pad + 12 * s
    def mitte(txt, f, y, col=tinte):
        b = d.textbbox((0, 0), txt, font=f); d.text(((x0 + x1) / 2 - (b[2] - b[0]) / 2 - b[0], y - b[1]), txt, font=f, fill=col); return y + (b[3] - b[1])
    y = mitte("Schwandorfer Tagblatt", _f(int(30 * s)), y) + 6 * s
    d.line((x0, y, x1, y), fill=tinte, width=int(1.2 * s)); y += 3 * s
    f = _f(int(11 * s), False); d.text((x0, y), "Mittwoch, den 5. August 1914", font=f, fill=tinte); b = d.textbbox((0, 0), "Schwandorf", font=f); d.text((x1 - (b[2] - b[0]), y), "Schwandorf", font=f, fill=tinte); y += 15 * s
    d.line((x0, y, x1, y), fill=tinte, width=int(2.4 * s)); y += 10 * s
    y = mitte("Der Feind.", _f(int(58 * s)), y) + 9 * s
    y = mitte("Rußland · Frankreich · England · Belgien · Serbien", _f(int(15 * s), True, True), y) + 9 * s
    d.line(((x0 + x1) / 2 - 60 * s, y, (x0 + x1) / 2 + 60 * s, y), fill=tinte, width=int(1.0 * s)); y += 9 * s
    sp = 3; sw = (x1 - x0) / sp; lh = 7.6 * s                                                                      # Fliesstext in drei Spalten (unleserlich)
    for c in range(sp):
        yy = y
        while yy < pad + H_ - 12 * s:
            x = x0 + c * sw + 5 * s; e = x0 + (c + 1) * sw - 5 * s
            if c > 0: d.line((x - 5 * s, y, x - 5 * s, pad + H_ - 12 * s), fill=(120, 108, 92, 255), width=max(1, int(0.6 * s)))
            while x < e - 3 * s: l = min(rng.uniform(14, 44) * s, e - x); d.rectangle((x, yy, x + l, yy + 2.6 * s), fill=(112, 101, 86, 255)); x += l + 3.4 * s
            yy += lh
    out = im.resize((im.size[0] // 3, im.size[1] // 3), Image.LANCZOS).rotate(1.6, Image.BICUBIC); _bild[key] = (out, pad / s)
    return _bild[key]

def legen(o, a, schub=0.0):
    """Ausschnitt mit englischer Zeile unten mittig auflegen (a = Deckkraft 0..1; schub = 0..1 gleitet von unten herein)."""
    if a <= 0.004: return
    im, pad = blatt(); e = drei.ease(float(np.clip(schub, 0, 1)))
    w, h = im.size[0] / drei.QS, im.size[1] / drei.QS; x = 960 - w / 2; y = 600 - pad + 26 * (1 - e)
    blase.einsetzen(o, im, x, y, a)
    o.plate((760, 944, 1160, 1022), a, border=KG.ROT_T); o.text((960, 958), "THE ENEMY", "Inter-Bold.otf", 44, KG.ROT_T, a, "m", 6.0, shadow=False)
