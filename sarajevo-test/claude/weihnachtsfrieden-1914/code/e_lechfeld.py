"""Block E: Lechfeld (152,0–201,6 s der Aufnahme), neue Machart: Vogelperspektive als Haupteinstellung, Nahes in Lupen.
Zeiten = Sekunden der Aufnahme, am Ton gemessen (quellen/wortzeiten-70-185s.json, wortzeiten-178-614s.json). ta = t + A0.
Einstellungen (weich ueberblendet, keine Schwarzblenden):
  152,0–165,4  Anflug auf das Lager im Regen, Kolonne zieht durch das Franzosenlager (belegt, 12.10.), dann Nacht mit Laternen
  165,4–171,0  Gewehrausgabe an der Lagerstrasse, Lupe: Wenzl bekommt sein Gewehr 98 (Ort und Ablauf ANGENOMMEN)
  171,0–176,8  Unterricht vor der Tafel, Schiessbahn klein im Hintergrund
  176,8–181,6  Feldgottesdienst im offenen Viereck, Lupe: der evangelische Divisionspfarrer
  181,6–188,6  Stricke: EINE Kompanie, jeder dritte Mann leuchtet, Lupe: die Schlinge
  188,6–201,6  das Geruecht, gezeichnet ueber dem Viereck (fuer das Lechfeld NICHT belegt – deshalb als Zeichnung): Haus, Fenster, Schuesse; dann die Reihe „jeder“.
Das rote Zeichen (Feindbild) waechst je Stufe: 2 „enemy“ 172,3 · 3 „holy war“ 180,3 · 4 „anybody“ 200,3."""
import math
import numpy as np
from PIL import Image
import drei, gemein as KG, lechfeld as LF
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED

def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def lerp(a, b, u): return tuple(np.asarray(a, float) * (1 - u) + np.asarray(b, float) * u)
KREIDE = (232, 232, 222); FG_T = KG.FELDGRAU_T
SCHNITT = ((165.4, 0.35), (171.0, 0.35), (176.8, 0.35), (181.6, 0.35), (188.6, 0.4))                # Mitte, halbe Dauer der Ueberblendung

def ring(o, xy, r, col, breite, alpha, n=28):
    if alpha > 0.004: o.line([(xy[0] + r * math.cos(k * 2 * math.pi / n), xy[1] + r * math.sin(k * 2 * math.pi / n)) for k in range(n + 1)], col, breite, alpha)

def feind(o, stufe, puls, alpha=1.0):
    """Das Feindbild-Zeichen oben links: gesichtslose Bueste im Ring, je Stufe kraeftiger (Ring dicker, Fuellung dichter, Marken)."""
    if alpha <= 0.004 or stufe <= 0: return
    cx, cy = 132.0, 128.0; s = 1.0 + 0.28 * puls; r = 46.0 * s; a = alpha * (0.55 + 0.11 * stufe)
    o.dot((cx, cy), r + 10, (10, 15, 25), 0.55 * alpha); n = 48; P = [(cx + r * math.cos(k * 2 * math.pi / n), cy + r * math.sin(k * 2 * math.pi / n)) for k in range(n + 1)]; o.line(P, RED, 2.0 + 1.6 * stufe, a)
    o.dot((cx, cy - 12 * s), 12.5 * s, RED, a * (0.35 + 0.16 * stufe)); B = [(cx - 25 * s, cy + 27 * s), (cx - 21 * s, cy + 9 * s), (cx - 9 * s, cy + 3 * s), (cx + 9 * s, cy + 3 * s), (cx + 21 * s, cy + 9 * s), (cx + 25 * s, cy + 27 * s)]
    for k in range(6): o.line([B[0], B[1], B[2], B[3], B[4], B[5]], RED, 3.0 + 9.0 * (k / 5.0) * (0.3 + 0.17 * stufe), a * 0.5)
    for k in range(4): o.dot((cx - 27 + k * 18, cy + r + 20), 5.0, RED if k < stufe else (70, 80, 100), alpha * (0.95 if k < stufe else 0.6))

def mensch(o, x, y, h, art, col, alpha=1.0, uni=0.0, breite=3.2, kipp=0.0):
    """Strichfigur fuer die gezeichnete Ebene: art = "mann" | "frau" | "kind" | "alt" | "maedchen"; uni 0..1 blendet Muetze und Gewehr (Uniform) ein; kipp = Sturzwinkel."""
    if alpha <= 0.004: return
    c, s_ = math.cos(kipp), math.sin(kipp)
    def P(u, v): return (x + (u * c + v * s_) * h, y + (u * s_ - v * c) * h)                                     # u nach rechts, v nach oben (Anteile der Koerperhoehe), Fusspunkt (x, y)
    rock = art in ("frau", "maedchen"); ring(o, P(0, 0.90), 0.085 * h, col, breite, alpha)
    o.line([P(-0.13, 0.78), P(0.13, 0.78), P(0.15, 0.42) if not rock else P(0.24, 0.20), P(-0.15, 0.42) if not rock else P(-0.24, 0.20), P(-0.13, 0.78)], col, breite, alpha)
    if rock: o.line([P(-0.07, 0.20), P(-0.07, 0.0)], col, breite, alpha); o.line([P(0.07, 0.20), P(0.07, 0.0)], col, breite, alpha)
    else: o.line([P(-0.10, 0.42), P(-0.11, 0.0)], col, breite, alpha); o.line([P(0.10, 0.42), P(0.11, 0.0)], col, breite, alpha)
    o.line([P(-0.13, 0.76), P(-0.22, 0.46)], col, breite, alpha); o.line([P(0.13, 0.76), P(0.22, 0.46)], col, breite, alpha)
    if art == "alt": o.line([P(0.22, 0.46), P(0.27, 0.0)], col, breite * 0.8, alpha); o.line([P(-0.12, 1.0), P(0.12, 1.0)], col, breite, alpha)                 # Stock, Hutkrempe
    if art == "mann" and uni < 0.5: o.line([P(-0.14, 0.99), P(0.14, 0.99)], col, breite, alpha * (1 - 2 * uni)); o.line([P(-0.08, 0.99), P(-0.07, 1.07), P(0.07, 1.07), P(0.08, 0.99)], col, breite, alpha * (1 - 2 * uni))   # Hut
    if art in ("frau", "maedchen"): ring(o, P(0.0, 1.0), 0.04 * h, col, breite * 0.8, alpha, 14)                                          # Dutt
    if uni > 0.004:
        o.line([P(-0.09, 0.985), P(-0.085, 1.06), P(0.085, 1.06), P(0.09, 0.985), P(-0.09, 0.985)], col, breite, alpha * uni); o.line([P(0.20, 0.30), P(0.30, 1.12)], col, breite, alpha * uni)        # Muetze, Gewehr

KM = 22.0                                                                                             # Bildpunkte je Kilometer der Nachtmarsch-Karte
ORTE = (("LAGER LECHFELD", 0.0, 0.0, 1), ("AUGSBURG", 3.3, 20.6, 0), ("KÖNIGSBRUNN", 2.6, 9.5, 0), ("SCHWABMÜNCHEN", -7.1, -0.6, 0), ("KLOSTERLECHFELD", -1.9, -3.1, 0), ("KAUFERING", 1.1, -10.6, 0), ("LANDSBERG", 1.1, -15.0, 0))
LECH = ((2.0, -19.0), (1.9, -15.0), (2.4, -10.5), (3.6, -5.0), (4.6, 0.0), (5.0, 6.0), (5.4, 13.0), (5.2, 20.0), (4.6, 24.0))
RUNDE = ((0.0, 0.0), (-1.9, -3.1), (1.1, -10.6), (1.1, -15.0), (-7.1, -0.6), (0.0, 0.0))                 # 39,8 km – ein MASSSTAB, kein belegter Weg

def nachtkarte(o, t, a):
    """„up to forty kilometers“: die Kamera steigt, die Gegend wird zur Karte, eine 40-km-Runde zeichnet sich (Weg nicht belegt – als Massstab beschriftet)."""
    if a <= 0.004: return
    o.plate((-10, -10, 1930, 1090), 0.86 * a, border=(10, 15, 25), radius=0); P = lambda x, y: (960 + x * KM, 560 - y * KM)
    o.line([P(*q) for q in LECH], (96, 132, 176), 7.0, 0.8 * a); o.text(P(6.0, 14.0), "LECH", "Inter-Bold.otf", 20, (96, 132, 176), 0.9 * a)
    for nm, x, y, haupt in ORTE:
        o.dot(P(x, y), 9 if haupt else 6, AMBER if haupt else TEXT_DIM, a); li = x < -3; gr = 24 if haupt else 19; o.text((P(x, y)[0] + (-16 if li else 16), P(x, y)[1] - gr * 0.62), nm, "Inter-Bold.otf", gr, AMBER if haupt else TEXT_DIM, a, anchor="r" if li else "l")
    u = ease(ramp(t, 163.7, 165.0)); KG.strich(o, [P(*q) for q in RUNDE], u, AMBER, 5.0, a)
    o.text((1380, 400), "%d KM" % round(40 * u), "Inter-Bold.otf", 96, TEXT, a); o.text((1386, 512), "ONE NIGHT MARCH", "Inter-Bold.otf", 26, AMBER, a); o.text((1386, 550), "ROUTE NOT RECORDED · SHOWN FOR SCALE", "Inter-Bold.otf", 17, TEXT_DIM, a)

class Szene:
    name = "e_lechfeld"; A0 = 152.0; DUR = 49.6; out = "e_lechfeld.mp4"
    def __init__(self):
        self.R = drei.Renderer(); self.W = W = LF.Lechfeld(self.R); self.gx, self.gy = LF.AUSG; r = np.random.default_rng(3)
        self.regen = np.stack([r.uniform(-100, 2020, 420), r.uniform(0, 1300, 420), r.uniform(0.5, 1.0, 420), r.uniform(26, 60, 420)], 1)
    # ------------------------------------------------------------------------------------------------ Hilfen
    def lbild(self, p, az, el, dist, hoch, tw, sti="tag", messe=False, na=0.0, fov=24):
        R, W = self.R, self.W; lc = KG.lupencam(p, az, el, dist, hoch, fov); W.licht(na, sti); W.schatten(messe, center=(p[0], p[1], 0), radius=60.0); W.bild(lc, tw, messe=messe, nacht=na, rauch=False, fog=0.0002)
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
    def regnen(self, o, t, a):
        if a <= 0.004: return
        P = self.regen; y = (P[:, 1] + t * 1800.0 * P[:, 2]) % 1300.0 - 110.0
        for x, yy, k, L in zip(P[:, 0], y, P[:, 2], P[:, 3]): o.line([(x, yy), (x - 0.16 * L, yy + L)], (205, 212, 225), 1.3, 0.16 * k * a)
    def welt(self, cam, tw, sti, sc, o_fn, lu=None, messe=False, na=0.0, dritte=0.0, bloom=0.4, dunkel=0.0, schuss=True):
        """Ein fertiges Bild: erst die Lupe (eigene Kamera), dann das Hauptbild, dann die gezeichnete Ebene. lu = (Ort, az, el, dist, hoch, Mitte, r, Titel, Unter, Seite, ein)."""
        R, W = self.R, self.W; lb = None
        if lu is not None and lu[10] > 0.004: lb = self.lbild(lu[0], lu[1], lu[2], lu[3], lu[4], tw, sti, messe, na)
        W.licht(na, sti); W.schatten(messe, center=sc[0], radius=sc[1]); W.bild(cam, tw, messe=messe, nacht=na, dritte=dritte, schuss=schuss); o = Overlay(cam)
        if dunkel > 0.004: o.plate((-10, -10, 1930, 1090), dunkel, border=(10, 15, 25), radius=0)
        if lb is not None: p = lu[0]; an = cam.px((p[0], p[1], p[2] + 1.2)); KG.lupe(o, lb, lu[5], lu[6], anker=(an[0], an[1]), titel=lu[7], unter=lu[8], seite=lu[9], ein=lu[10])
        o_fn(o, cam); return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=0.3, fade=1.0)
    # ------------------------------------------------------------------------------------------------ Einstellungen
    def s_marsch(self, t):
        W = self.W; MS = LF.MSTR; u = ease(ramp(t, 152.0, 158.2)); v = ramp(t, 158.2, 165.8); h = ease(ramp(t, 162.4, 165.2))                    # h: die Kamera steigt in die Nacht (Karte)
        tg = lerp((40, 60, 10), (MS, -440 + 14 * v, 0), u); cam = Cam(tg, 520 + (120 - 520) * u - 6 * v + 900 * h, 172 + (196 - 172) * u + 3 * v, 16 + (27 - 16) * u + 50 * h, 40 + (36 - 40) * u)
        na = 0.85 * ease(ramp(t, 161.5, 163.3)); tw = 84.0 + (t - 152.0); rg = 1.0 - 0.55 * na
        lu = (W.franz_p, 285, 9, 9.5, 1.2, (1560, 300), 170, "PRISONERS OF WAR", "FRENCH · LECHFELD CAMP", "l", auf(t, 157.4, 161.4, 0.6))
        def ov(o, cam):
            self.regnen(o, t, rg); KG.tafel(o, "LECHFELD", "TRAINING GROUND · OCTOBER 1914", auf(t, 152.5, 156.0))
            a = auf(t, 158.6, 161.5)
            if a > 0: m = 390 + (1020 - 390) * ease(ramp(t, 158.9, 160.5)); KG.tafel(o, "%02d:%02d" % (int(m) // 60, int(m) % 60 // 5 * 5), "ON THE MARCH SINCE 06:30", a, breite=360)
            nachtkarte(o, t, ramp(t, 163.3, 164.0))
        return self.welt(cam, tw, "regen", (tg, max(300.0, cam.dist * 1.5)), ov, lu, na=na)
    def s_ausgabe(self, t):
        gx, gy = self.gx, self.gy; u = ramp(t, 165.0, 171.4); cam = Cam((gx + 20, gy, 0), 58 - 5 * u, 300 - 5 * u, 30, 32); tw = 1.0 + (t - 165.4)
        lu = ((gx + 7.5, gy, 0), 340, 9, 5.2, 1.12, (1520, 330), 200, "WENZL", "GEWEHR 98", "l", auf(t, 166.1, 170.7, 0.6))
        def ov(o, cam): KG.tafel(o, "3 DAYS", "BEFORE THEY LEAVE", auf(t, 168.4, 170.8))
        return self.welt(cam, tw, "tag", ((gx + 15, gy, 0), 250), ov, lu)
    def s_unterricht(self, t):
        W = self.W; ux, uy = LF.UNT; u = ramp(t, 170.6, 177.2); cam = Cam((ux + 1.0, uy - 2.0, 0.5), 46 - 4 * u, 148 + 6 * u, 21, 34); tw = 20.0 + (t - 171.0)
        lu = ((ux + 9.0, uy, 1.0), 84, 4, 15.0, 1.7, (1530, 320), 185, None, None, "l", auf(t, 171.8, 176.4, 0.6))
        def ov(o, cam):
            p = cam.px((LF.FEUER[0] + 40, LF.FEUER[1] + 28, 2.0)); a = auf(t, 174.6, 176.6)
            if a > 0: o.tag((LF.FEUER[0] + 40, LF.FEUER[1] + 28, 2.0), "RIFLE RANGE", a, dx=-150, dy=-70, size=22, fill=TEXT_DIM)
        return self.welt(cam, tw, "tag", ((ux, uy, 0), 420), ov, lu)
    def s_messe(self, t):
        W = self.W; u = ramp(t, 176.4, 182.0); cam = Cam((32, 44, 4), 168 - 10 * u, 176 + 4 * u, 19, 36)
        lu = (W.pfarrer, 187, 4, 5.4, 1.35, (1560, 330), 215, "DIVISIONAL CHAPLAIN", "FIELD SERVICE · PROTESTANT", "l", auf(t, 177.5, 181.3, 0.6))
        return self.welt(cam, 12.0 + (t - 176.8), "abend", ((30, 30, 0), 330), lambda o, cam: None, lu, messe=True)
    def s_stricke(self, t):
        W = self.W; u = ramp(t, 181.2, 189.0); cam = Cam((18, 84, 0), 66 - 6 * u, 334 + 6 * u, 30, 34)
        lu = (W.strick, 14, 7, 4.6, 1.1, (1540, 320), 215, "ROPES", "RECORDED FOR ONE COMPANY", "l", auf(t, 182.6, 188.3, 0.6))
        def ov(o, cam): KG.quelle(o, "DIARY OF AN OFFICER OF THE REGIMENT, OCTOBER 1914", auf(t, 183.0, 188.3))
        return self.welt(cam, 20.0 + (t - 181.6), "abend", ((30, 60, 0), 200), ov, lu, messe=True, dritte=ease(ramp(t, 186.5, 187.7)))
    def s_geruecht(self, t):
        u = ramp(t, 188.2, 201.6); cam = Cam((32, 60, 0), 210 + 50 * u, 184 - 6 * u, 31 + 4 * u, 36)
        def ov(o, cam):
            haus = auf(t, 188.9, 196.4, 0.5); ST = lambda P, a0, a1, col=KREIDE, b=3.4, al=1.0: KG.strich(o, P, ramp(t, a0, a1), col, b, haus * al)
            x0, x1, y0, y1 = 610.0, 1310.0, 330.0, 790.0
            ST([(x0, y1), (x0, y0), (x1, y0), (x1, y1), (x0, y1)], 189.0, 189.8); ST([(x0 - 40, y0), ((x0 + x1) / 2, y0 - 190), (x1 + 40, y0)], 189.5, 190.1); ST([(910, y1), (910, y1 - 150), (1010, y1 - 150), (1010, y1)], 189.9, 190.3)
            F = [(700 + i * 210, 395 + j * 175) for j in range(2) for i in range(3)]
            for k, (fx, fy) in enumerate(F): ST([(fx, fy), (fx + 110, fy), (fx + 110, fy + 125), (fx, fy + 125), (fx, fy)], 189.8 + 0.06 * k, 190.3 + 0.06 * k, b=2.8)
            for k in (0, 2, 4):                                                                                             # „civilians shoot … from the windows“
                fx, fy = F[k]; a = haus * ramp(t, 190.3 + 0.12 * k, 190.8 + 0.12 * k); ring(o, (fx + 55, fy + 52), 20, KREIDE, 3.0, a); o.line([(fx + 22, fy + 123), (fx + 30, fy + 84), (fx + 80, fy + 84), (fx + 88, fy + 123)], KREIDE, 3.0, a)
                g_ = haus * ramp(t, 190.9 + 0.1 * k, 191.2 + 0.1 * k); o.line([(fx + 60, fy + 100), (fx - 20, fy + 150)], KREIDE, 3.6, g_)
                bl = g_ * max(0.0, math.sin((t - 191.1) * 9.0 + k * 2.1)) ** 6 * ramp(t, 191.1, 191.3) * (1 - ramp(t, 193.4, 193.8))
                for w_ in range(6): an = w_ * math.pi / 3 + 0.3; o.line([(fx - 26 + 8 * math.cos(an), fy + 154 + 8 * math.sin(an)), (fx - 26 + 26 * math.cos(an), fy + 154 + 26 * math.sin(an))], AMBER, 3.0, bl)
            for k in range(3):                                                                                              # „German soldiers“: einer faellt
                a = haus * ramp(t, 191.6 + 0.15 * k, 192.1 + 0.15 * k); kp = 1.4 * ease(ramp(t, 192.6, 193.3)) if k == 0 else 0.0; mensch(o, 250 + k * 120, 800 + (14 if k == 0 else 0) * ease(ramp(t, 192.6, 193.3)), 150, "mann", FG_T, a, uni=1.0, kipp=-kp)
            sa = haus * ramp(t, 193.7, 194.1)                                                                                 # „that's what the ropes are for“
            if sa > 0:
                KG.strich(o, [(1500, 250), (1500, 470)], ramp(t, 193.7, 194.3), AMBER, 4.0, sa); n = 28; cx, cy = 1500.0, 540.0
                KG.strich(o, [(cx + 48 * math.sin(k * 2 * math.pi / n), cy - 70 * math.cos(k * 2 * math.pi / n)) for k in range(n + 1)], ramp(t, 194.1, 194.9), AMBER, 4.0, sa)
                for k in range(4): o.line([(1488, 452 + k * 9), (1512, 448 + k * 9)], AMBER, 3.0, sa * ramp(t, 194.2, 194.5))
            KG.tafel(o, "THE RUMOUR", "WHAT THE RECRUITS ARE TOLD", auf(t, 189.2, 195.6))
            # „doesn't even wear a uniform … he could be anybody“
            rei = auf(t, 196.0, 201.6, 0.4); uni = 1 - ease(ramp(t, 197.1, 198.5)); AR = ("mann", "frau", "kind", "alt", "mann", "maedchen", "frau")
            for k, art in enumerate(AR):
                h = {"kind": 150, "maedchen": 175}.get(art, 235); x = 420 + k * 180; rot = ease(ramp(t, 199.7 + 0.09 * k, 200.2 + 0.09 * k)); col = tuple(int(a_ * (1 - rot) + b_ * rot) for a_, b_ in zip(KREIDE, RED))
                al = rei * ramp(t, 196.1 + 0.05 * k, 196.6 + 0.05 * k); mensch(o, x, 720, 235, "mann", FG_T, al * uni, uni=1.0, breite=3.6); mensch(o, x, 720, h, art, col, al * (1 - uni), uni=0.0, breite=3.6)
        return self.welt(cam, 30.0 + (t - 188.6), "abend", ((30, 30, 0), 420), ov, None, messe=True, dunkel=0.62 * ramp(t, 188.5, 189.3), bloom=0.3, dritte=1.0 - ramp(t, 188.6, 189.6))
    # ------------------------------------------------------------------------------------------------ Bild
    def shot(self, t):
        for k, (m, _) in enumerate(SCHNITT):
            if t < m: return k
        return len(SCHNITT)
    def frame(self, t):
        t = t + self.A0; S = (self.s_marsch, self.s_ausgabe, self.s_unterricht, self.s_messe, self.s_stricke, self.s_geruecht); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d:
                w = ease((t - (m - d)) / (2 * d)); A = S[k](t).astype(np.float32); B = S[k + 1](t).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[self.shot(t)](t)
        # das Feindbild-Zeichen und die Auf-/Abblende liegen ueber allem (auch ueber den Ueberblendungen)
        st = 2 if t < 180.3 else 3 if t < 200.3 else 4; t0 = {2: 172.3, 3: 180.3, 4: 200.3}[st]; al = ramp(t, 172.0, 172.5); f = KG.blende(t, self.A0, self.A0 + self.DUR, 0.3)
        if al > 0.004 or f < 0.999:
            o = Overlay(None); feind(o, st, max(0.0, 1 - (t - t0) / 0.6) if t >= t0 else 0.0, al); im = Image.fromarray(a).convert("RGBA")
            if o.used: im.alpha_composite(o.im.resize(im.size, Image.LANCZOS) if o.im.size != im.size else o.im)
            a = (np.asarray(im.convert("RGB")).astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
