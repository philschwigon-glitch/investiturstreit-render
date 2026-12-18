"""Kleine HERANGEZOOMTE Lagekarte in der Bildecke (Runde 12, Rueckmeldung A4: „herangezoomt, zeigt den gerade gemeinten Weg – von wo nach wo –, wer wo liegt;
keine unerklaerten Linien/Orte“). Gleiche Machart wie lageplan.nah/abschnitt (dunkler Grund, heller Rahmen, Leiste unten mit Ort · Datum), aber jedes Bild
mit eigenem Ausschnitt und nur den Ebenen, die der Satz gerade braucht. JEDE Linie traegt eine Beschriftung.

Koordinaten: Plan.geo(lon, lat, Breite in km) fuer echte Karten, Plan.m((x, y), Breite in m) fuer Modellkoordinaten (x = Ost, y = Nord, Meter).
Ebenen (Tupel, erstes Element = Art):
  ("feld", Punkte, rgba)                         Flaeche (Dorf, Wald, Tabakfeld)
  ("strasse", Punkte, Name|None)                 graue Strasse, Name klein entlang
  ("fluss", Punkte, Name|None)
  ("linie", Punkte, rgb, Breite, Name, (dx, dy)) Frontlinie o. ae., Name an ihrem Ende (+Versatz)
  ("ort", p, Name, gross, Seite)                 Ort mit Punkt (Seite "r" | "l" | "o" | "u")
  ("trupp", p, Name, rgb, Unterzeile|None, Seite, Zahl Balken)   Truppe als kleine Balkenreihe
  ("pfeil", Punkte, rgb, u, Breite, Name|None)   Bewegung, waechst mit u (0..1)
  ("weg", Punkte, u, rgb)                        Wenzls Weg: gegangen voll, Rest gestrichelt, Punkt laeuft mit
  ("punkt", p, rgb, Name|None)                   pulsierender Punkt (Wenzl)
  ("schuss", a, b, rgb)                          Feuer von a nach b (laufende Striche)
  ("kreuze", p, n, Radius)                       Gefallene als kleine Kreuze
  ("text", p, s, rgb, Groesse, anker)
  ("mass", Meter, Text)                          Massstab unten rechts
  ("punkte", [(x, y), ...], rgb, Radius px, Deckkraft 0..1)   viele kleine Punkte (je Mann einer, Runde 15)
Wird auf das FERTIGE Bild gelegt; Groesse 440 x 290 bei 1920 x 1080. legende = [(rgb, Text, "punkt" | "ring")]: kleine Leiste oben in der Karte (Farbe -> Gruppe).
RUNDE 15 (Nutzer, Teil 2 1:11/1:43, „gilt fuer ueberall“): eine Linie, deren Name „BRITISH“ enthaelt, wird IMMER rot gezeichnet (Rot = Front, wie sonst im Film);
liegt in derselben Karte schon eine rote deutsche Linie, ist die britische rot GESTRICHELT. Jede Linie laeuft bis in den Kartenrand (die Aufrufer geben den Verlauf
moeglichst weit vor; was dann noch fehlt, wird geradlinig in Richtung des letzten Stuecks verlaengert – Sinnbild). Der Name steht am letzten sichtbaren Stueck."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei

BW, BH = 440, 290
GRUND = (62, 68, 64, 242); RAND = (150, 152, 140, 255); AMBER = (232, 176, 72); ROTL = (226, 74, 60); KHAKI = (214, 190, 130); GRAU = (176, 184, 172); HELL = (222, 222, 212)
STR = (120, 124, 116); WASSER = (92, 128, 170)

class Plan:
    """Ausschnitt -> Kartenpunkte. geo: lon/lat, Breite in km; m: Modellmeter. Die Hoehe ergibt sich aus dem Seitenverhaeltnis der Karte."""
    def __init__(self, mitte, breite, geo=True, w=BW, h=BH - 34):
        self.mitte = mitte; self.breite = float(breite); self.geo = geo; self.w = w; self.h = h
    @staticmethod
    def geo_(lon, lat, km): return Plan((lon, lat), km, True)
    @staticmethod
    def m(xy, meter): return Plan(xy, meter, False)
    def km(self, p):
        if not self.geo: return (p[0] - self.mitte[0]) / 1000.0, (p[1] - self.mitte[1]) / 1000.0
        c = math.cos(math.radians(self.mitte[1])); return (p[0] - self.mitte[0]) * 111.32 * c, (p[1] - self.mitte[1]) * 110.9
    def __call__(self, p, s=1.0):
        x, y = self.km(p); b = self.breite / (1.0 if self.geo else 1000.0); return ((self.w / 2 + x / b * self.w) * s, (self.h / 2 - y / b * self.w) * s)

def _font(px): return drei.font("Inter-Bold.otf", px / drei.QS)
def _gestr(dr, P, col, br, lang, luecke):
    for a, b in zip(P[:-1], P[1:]):
        L = math.dist(a, b); n = max(1, int(L / (lang + luecke)))
        for j in range(n):
            u0 = j * (lang + luecke) / L; u1 = min(1.0, u0 + lang / L)
            if u0 >= 1.0: break
            dr.line([(a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0), (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1)], fill=col, width=br)
def _teil(P, u):
    """Linienzug bis zum Anteil u der Laenge; -> (Teilzug, Endpunkt, Richtung)."""
    s = np.concatenate([[0.0], np.cumsum([math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)])]); L = s[-1] * min(1.0, max(0.0, u)); V = [P[0]]
    for i in range(len(P) - 1):
        if s[i + 1] <= L: V.append(P[i + 1]); continue
        f = (L - s[i]) / max(s[i + 1] - s[i], 1e-6); V.append((P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f)); break
    j = min(len(V) - 1, len(P) - 1); a = np.array(V[-2] if len(V) > 1 else P[0]); b = np.array(V[-1]); d = b - a
    if np.linalg.norm(d) < 1e-6 and len(P) > 1: d = np.array(P[1]) - np.array(P[0])
    return V, V[-1], d / max(np.linalg.norm(d), 1e-6)
def _spitze(dr, p, d, sz, col):
    n = np.array((-d[1], d[0])); p = np.array(p); dr.polygon([tuple(p + d * sz), tuple(p - d * sz * 0.7 + n * sz * 0.75), tuple(p - d * sz * 0.7 - n * sz * 0.75)], fill=col)
def _text(dr, xy, s, col, px, anchor="lm", halo=True):
    f = _font(px)
    if halo: dr.text(xy, s, font=f, fill=(30, 34, 32, 200), anchor=anchor, stroke_width=max(1, int(px * 0.16)), stroke_fill=(30, 34, 32, 210))
    dr.text(xy, s, font=f, fill=col, anchor=anchor)

def _brit(e): return e[0] == "linie" and len(e) > 4 and bool(e[4]) and "BRITISH" in str(e[4]).upper()
def _zum_rand(Q, L):
    """Linienzug an beiden Enden um L (Kartenpixel) geradlinig verlaengern: die Linie endet nie im Kartenfeld, sondern laeuft in den Rand."""
    if len(Q) < 2: return list(Q)
    a, b = np.array(Q[0], float), np.array(Q[1], float); c, d = np.array(Q[-2], float), np.array(Q[-1], float)
    v0 = a - b; v0 /= max(np.linalg.norm(v0), 1e-6); v1 = d - c; v1 /= max(np.linalg.norm(v1), 1e-6); return [tuple(a + v0 * L)] + list(Q) + [tuple(d + v1 * L)]
def _dicht(Q, st=4.0):
    R = []
    for a, b in zip(Q[:-1], Q[1:]):
        n = max(1, int(math.dist(a, b) / st)); R += [(a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n) for j in range(n)]
    return R + list(Q[-1:])
def _letzter_sichtbarer(Q, box):
    """Letzter Punkt des Linienzugs (vom Ende her gesucht) innerhalb box = (x0, y0, x1, y1); None, wenn er die Box nie beruehrt."""
    x0, y0, x1, y1 = box
    for a, b in zip(Q[::-1][:-1], Q[::-1][1:]):
        n = max(2, int(math.dist(a, b) / 2.0))
        for j in range(n + 1):
            u = j / n; x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            if x0 <= x <= x1 and y0 <= y <= y1: return (x, y)
    return None

def bild(plan, ebenen, t, k, titel="", unter=None, w=BW, h=BH, legende=None):
    """Karte als RGBA-Bild (k = Bildbreite/1920); legende = [(rgb, Text, "punkt" | "ring")] als Leiste oben in der Karte."""
    q = 2; s = k * q; W_, H_ = int(w * s), int(h * s); g = Image.new("RGBA", (W_, H_), GRUND); dr = ImageDraw.Draw(g, "RGBA"); P = lambda p: plan(p, s)
    hat_brit = any(_brit(e) for e in ebenen); rot_dt = any(e[0] == "linie" and not _brit(e) and e[2][0] > 180 and e[2][1] < 130 for e in ebenen)      # rote deutsche Linie/Front in derselben Karte?
    for e in ebenen:
        art = e[0]
        if art == "feld": dr.polygon([P(p) for p in e[1]], fill=tuple(e[2]))
        elif art in ("strasse", "fluss"):
            Q = [P(p) for p in e[1]]; col = STR if art == "strasse" else WASSER; dr.line(Q, fill=col + (255,), width=max(1, int((1.6 if art == "strasse" else 2.4) * s)), joint="curve")
            if len(e) > 2 and e[2]:
                i = len(Q) // 2; a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i)]; ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
                if ang > 90: ang -= 180
                if ang < -90: ang += 180
                f = _font(9.5 * s); lay = Image.new("RGBA", (int(220 * s), int(30 * s)), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((lay.size[0] / 2, lay.size[1] / 2), e[2], font=f, fill=(col if art == "fluss" else (170, 174, 164)) + (235,), anchor="mm")
                lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); off = 8 * s
                g.alpha_composite(lay, (int(m[0] - lay.size[0] / 2 + off * math.sin(math.radians(ang))), int(m[1] - lay.size[1] / 2 - off * math.cos(math.radians(ang)))))
        elif art == "linie":
            Q = [P(p) for p in e[1]]; nm = e[4] if len(e) > 4 else None; brit = _brit(e); col = ROTL if brit else tuple(e[2]); br = e[3]; Qx = _zum_rand(Q, W_ + H_)
            if brit and rot_dt: _gestr(dr, Qx, col + (255,), max(1, int(br * 1.5 * s)), 5.0 * s, 4.5 * s)               # neben einer roten deutschen Linie: rot gestrichelt, ohne Schein (bleibt von ihr zu unterscheiden)
            else: dr.line(Qx, fill=col + (70,), width=max(2, int(br * 2.6 * s)), joint="curve"); dr.line(Qx, fill=col + (255,), width=max(1, int(br * s)), joint="curve")
            if nm:
                d = e[5] if len(e) > 5 else (6, 0); an = "lm" if d[0] >= 0 else "rm"; f = _font(10.5 * s); tw = dr.textlength(nm, font=f); x0_, y0_, x1_, y1_ = 12 * s, 14 * s, W_ - 12 * s, H_ - 34 * s - 14 * s
                innen = x0_ <= Q[-1][0] <= x1_ and y0_ <= Q[-1][1] <= y1_; e_ = Q[-1]; rand = (brit or hat_brit) and not innen    # an den Rand geholt nur, wo es um die britische Linie geht (sonst genau wie bisher)
                if rand: e_ = _letzter_sichtbarer(Qx, (x0_, y0_, x1_, y1_)) or Q[-1]
                if rand and e_ is not Q[-1]:                                                                                  # Name am Rand: auf die Seite, auf der keine andere Linie verlaeuft
                    nb = [p for o in ebenen if o[0] == "linie" and o is not e for p in _dicht(_zum_rand([P(p) for p in o[1]], W_ + H_)) if abs(p[1] - e_[1]) < 30 * s and abs(p[0] - e_[0]) < 60 * s]
                    if nb: dx = min(nb, key=lambda p: abs(p[0] - e_[0]))[0] - e_[0]; an = "rm" if dx > 0 else "lm"; d = (abs(d[0]) * (-1 if dx > 0 else 1), d[1])
                x, y = e_[0] + d[0] * s, e_[1] + d[1] * s
                if brit or hat_brit: x = min(max(x, 4 * s + (tw if an == "rm" else 0)), W_ - 4 * s - (tw if an == "lm" else 0)); y = min(max(y, 10 * s), H_ - 34 * s - 9 * s)
                _text(dr, (x, y), nm, col + (255,), 10.5 * s, an)
        elif art == "punkte":
            col = tuple(e[2]); r = e[3] * s; al = int(255 * (e[4] if len(e) > 4 else 1.0))
            for p in e[1]: x, y = P(p); dr.ellipse((x - r, y - r, x + r, y + r), fill=col + (al,))
        elif art == "ort":
            p = P(e[1]); gr = len(e) > 3 and e[3]; r = (3.6 if gr else 2.8) * s; dr.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=(206, 206, 196, 255), outline=(20, 22, 26, 255))
            sd = e[4] if len(e) > 4 else "r"; o = 7 * s; xy, an = {"r": ((p[0] + o, p[1]), "lm"), "l": ((p[0] - o, p[1]), "rm"), "o": ((p[0], p[1] - o), "mb"), "u": ((p[0], p[1] + o), "mt")}[sd]
            _text(dr, xy, e[2], HELL + (240,), (12.5 if gr else 10.5) * s, an)
        elif art == "trupp":
            p = P(e[1]); col = tuple(e[3]); n = e[6] if len(e) > 6 else 3; bw = 5.0 * s; gap = 2.2 * s; x0 = p[0] - (n * bw + (n - 1) * gap) / 2
            for j in range(n): dr.rectangle((x0 + j * (bw + gap), p[1] - 3.2 * s, x0 + j * (bw + gap) + bw, p[1] + 3.2 * s), fill=col + (255,), outline=(20, 22, 26, 255))
            sd = e[5] if len(e) > 5 else "o"; o = 9 * s; xy, an = {"r": ((p[0] + (n * 7.2 / 2 + 5) * s, p[1]), "lm"), "l": ((p[0] - (n * 7.2 / 2 + 5) * s, p[1]), "rm"), "o": ((p[0], p[1] - o), "mb"), "u": ((p[0], p[1] + o), "mt")}[sd]
            _text(dr, xy, e[2], col + (255,), 11 * s, an)
            if len(e) > 4 and e[4]: _text(dr, (xy[0], xy[1] + (12 * s if an[1] != "b" else -13 * s) * (1 if an[1] != "b" else 1)) if an[1] == "m" else ((xy[0], xy[1] + 12 * s) if an[1] == "t" else (xy[0], xy[1] - 12 * s)), e[4], HELL + (220,), 8.8 * s, an)
        elif art == "pfeil":
            Q = [P(p) for p in e[1]]; col = tuple(e[2]); u = e[3]; br = e[4] if len(e) > 4 else 2.6
            if u <= 0.01: continue
            V, end, d = _teil(Q, u); dr.line(V, fill=col + (255,), width=max(2, int(br * s)), joint="curve"); _spitze(dr, end, d, 6.5 * s, col + (255,))
            if len(e) > 5 and e[5] and u > 0.5: _text(dr, (Q[0][0], Q[0][1] + 11 * s), e[5], col + (int(255 * min(1.0, (u - 0.5) * 3)),), 9.5 * s, "mt")
        elif art == "weg":
            Q = [P(p) for p in e[1]]; u = e[2]; col = tuple(e[3]) if len(e) > 3 else AMBER; _gestr(dr, Q, col + (150,), max(1, int(1.6 * s)), 4.5 * s, 3.5 * s)
            V, end, d = _teil(Q, u)
            if len(V) > 1: dr.line(V, fill=col + (255,), width=max(2, int(2.8 * s)), joint="curve")
            _spitze(dr, Q[-1], _teil(Q, 1.0)[2], 6.0 * s, col + (190,))
            r = (5.0 + 1.1 * math.sin(t * 2.4)) * s; x, y = end; dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), outline=col + (150,), width=max(1, int(1.4 * s))); dr.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,), outline=(20, 22, 26, 255))
        elif art == "punkt":
            x, y = P(e[1]); col = tuple(e[2]) if len(e) > 2 else AMBER; r = (5.0 + 1.1 * math.sin(t * 2.4)) * s; dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), outline=col + (150,), width=max(1, int(1.4 * s))); dr.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,), outline=(20, 22, 26, 255))
            if len(e) > 3 and e[3]: l_ = len(e) > 4 and e[4] == "l"; _text(dr, (x + (-11 if l_ else 11) * s, y - 1 * s), e[3], col + (255,), 11 * s, "rm" if l_ else "lm")
        elif art == "schuss":
            a, b = np.array(P(e[1])), np.array(P(e[2])); col = tuple(e[3]); L = float(np.linalg.norm(b - a)); d = (b - a) / max(L, 1e-6)
            for j in range(4):
                u = ((t * 1.6 + j / 4.0) % 1.0); p0 = a + d * L * u; p1 = a + d * L * min(1.0, u + 0.12); dr.line([tuple(p0), tuple(p1)], fill=col + (int(230 * (1 - u * 0.5)),), width=max(1, int(1.8 * s)))
        elif art == "kreuze":
            c = P(e[1]); n = e[2]; rr = e[3] * s; rg = np.random.default_rng(7)
            for j in range(n):
                x, y = c[0] + rg.uniform(-rr, rr), c[1] + rg.uniform(-rr * 0.6, rr * 0.6); z = 3.0 * s; dr.line([(x, y - z), (x, y + z)], fill=(236, 236, 228, 220), width=max(1, int(1.2 * s))); dr.line([(x - z * 0.6, y - z * 0.35), (x + z * 0.6, y - z * 0.35)], fill=(236, 236, 228, 220), width=max(1, int(1.2 * s)))
        elif art == "text": p = P(e[1]); _text(dr, p, e[2], tuple(e[3]) + (255,), e[4] * s, e[5] if len(e) > 5 else "mm")
        elif art == "mass":
            m = e[1]; b = plan.breite * (1000.0 if plan.geo else 1.0); L = m / b * plan.w * s; x1 = W_ - 14 * s; x0 = x1 - L; y = (h - 34 - 12) * s
            dr.line([(x0, y), (x1, y)], fill=HELL + (220,), width=max(1, int(1.6 * s)))
            for x in (x0, x1): dr.line([(x, y - 4 * s), (x, y + 4 * s)], fill=HELL + (220,), width=max(1, int(1.6 * s)))
            _text(dr, ((x0 + x1) / 2, y - 7 * s), e[2], HELL + (230,), 9 * s, "mb")
    dr.rectangle((0, H_ - 34 * s, W_, H_), fill=(20, 22, 26, 240)); f2 = _font(13 * s); dr.text((12 * s, H_ - 17 * s), titel, font=f2, fill=AMBER + (255,), anchor="lm")
    if unter: dr.text((12 * s + dr.textlength(titel + "   ", font=f2), H_ - 17 * s), "·   " + unter, font=f2, fill=(210, 210, 200, 255), anchor="lm")
    dr.rectangle((0, 0, W_ - 1, H_ - 1), outline=RAND, width=max(1, int(1.2 * s)))
    if legende:                                                                                                       # Leiste OBEN IN der Karte (Groesse bleibt; unten laege sie im Bild): Farbpunkt -> Gruppe
        hl = 22 * s; dr.rectangle((1.2 * s, 1.2 * s, W_ - 1.2 * s, hl), fill=(20, 22, 26, 215)); dr.line([(1.2 * s, hl), (W_ - 1.2 * s, hl)], fill=RAND[:3] + (120,), width=max(1, int(0.8 * s)))
        f = _font(9.4 * s); x = 10 * s; y = hl / 2 + 0.6 * s
        for col, txt, art_ in legende:
            col = tuple(col); r = 3.2 * s
            if art_ == "ring": dr.ellipse((x + r - r * 1.7, y - r * 1.7, x + r + r * 1.7, y + r * 1.7), outline=col + (170,), width=max(1, int(1.2 * s))); dr.ellipse((x, y - r, x + 2 * r, y + r), fill=col + (255,), outline=(20, 22, 26, 255)); x += 1.4 * s
            else: dr.ellipse((x, y - r, x + 2 * r, y + r), fill=col + (255,))
            x += 2 * r + 4.5 * s; dr.text((x, y), txt, font=f, fill=col + (255,), anchor="lm"); x += dr.textlength(txt, font=f) + 11 * s
    return g.resize((int(w * k), int(h * k)), Image.LANCZOS)

def drauf(im, a, t, plan, ebenen, ecke="ro", titel="", unter=None, w=BW, h=BH, legende=None):
    """Karte auf das fertige Bild im (H, W, 3) legen; a = Deckkraft."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = bild(plan, ebenen, t, k, titel, unter, w, h, legende)
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1.0, a))))
    m = int(36 * k); x0 = W - g.size[0] - m if ecke[0] == "r" else m; y0 = m if ecke[1] == "o" else H - g.size[1] - m
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (x0, y0)); return np.asarray(b.convert("RGB"))

def mische(im, A, B, w):
    """Zwei Karten (je (a, Argumente-dict)) weich ineinander: w = 0 -> A, 1 -> B (Wechsel des Ausschnitts ohne Sprung)."""
    if w <= 0.0: return drauf(im, *A)
    if w >= 1.0: return drauf(im, *B)
    x = drauf(im, *A).astype(np.float32); y = drauf(im, *B).astype(np.float32); return (x * (1 - w) + y * w + 0.5).astype(np.uint8)
