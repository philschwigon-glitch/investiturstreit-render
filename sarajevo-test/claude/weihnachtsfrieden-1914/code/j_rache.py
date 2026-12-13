"""Block J · Rache (7:46,6–8:37,4) in der Machart Vogelperspektive + Lupen. Modell: rache.py (Geluveld nach dem Kampf; eigenes Modell dieser Szene).
Zeiten = Sekunden der Aufnahme (quellen/wortzeiten-178-614s.json). ta = t + A0.
  466,6–471,6  das zerschossene Dorf von oben: Rauch, Krankentraeger, Ersatz auf der Strasse, das Graeberfeld waechst. Lupe: der zugedeckte Oberst List, Maenner ohne Muetze.
  471,6–482,0  Flug zum Acker: das Regiment angetreten – 3 000 -> 725, die Fehlenden verschwinden; dann wachsen auf jedem vierten Platz Kreuze („one in four“).
  482,0–490,3  naeher an Wenzl, der Platz neben ihm ist leer. Das Feindbild-Zeichen (Stufe ORDER aus Block G) braucht keinen Befehl mehr. Lupe (Erinnerung): das Abteil – der Kamerad neben Wenzl verblasst.
  490,3–513,6  die beiden Linien gegenueber (Blick nach Sueden: Deutsche links, Briten rechts), Graeber hueben und drueben. Roter Pfeil „der Schuldige: gegenueber“; die aus dem Nebel;
               Lupe: der Brite am Grab; dann der Kreislauf: jeder Schuss laesst drueben ein Kreuz wachsen, der rote Kreis dreht sich schneller.
  513,6–517,4  Zeitstrahl: 30 Tage bis Heiligabend; Abblende (w08 beginnt mit Regen ueber dem Feld).
ANNAHMEN siehe rache.py. „Die aus dem Nebel“ = die am 29.10. von eigenen Nachbartruppen Erschossenen (Sprecher im Block davor)."""
import math, datetime
import numpy as np
from PIL import Image
import drei, gemein as KG, rache as RA, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
from e_lechfeld import feind

ROT, GRAU, KHAKI, HELL = KG.ROT_T, KG.FELDGRAU_T, KG.KHAKI_T, (206, 212, 224)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def c4(col, a): return (*col, int(round(255 * min(1.0, max(0.0, a)))))
def quad(a): h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
SCHNITT = (490.3, 0.4)

class Szene:
    name = "j_rache"; A0 = 466.6; DUR = 50.8; out = "j_rache.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = RA.Rache(R); fx, fy = RA.FELD; w = W.wenzl; sx, sy = RA.SEITEN
        self.k_f = [(466.6, (5.0, -8.0, 0.0, 235.0, -20.0, 42.0, 36.0)), (469.6, (30.0, -22.0, 0.0, 172.0, -12.0, 38.0, 36.0)), (471.4, (48.0, -38.0, 0.0, 165.0, -7.0, 39.0, 36.0)), (473.8, (fx, fy + 4.0, 0.0, 172.0, 6.0, 46.0, 36.0)), (477.0, (fx, fy - 2.0, 0.0, 128.0, 10.0, 42.0, 36.0)),
                    (481.2, (w[0] + 6.0, w[1] + 12.0, 0.0, 90.0, 14.0, 38.0, 36.0)), (485.2, (w[0] + 5.0, w[1] + 8.0, 0.0, 66.0, 18.0, 34.0, 36.0)), (490.8, (w[0] + 4.0, w[1] + 5.0, 0.0, 48.0, 22.0, 31.0, 36.0))]
        self.k_s = [(489.8, (sx + 22.0, 97.0, 0.0, 50.0, 214.0, 23.0, 48.0)), (498.6, (sx + 20.0, 97.0, 0.0, 45.0, 220.0, 20.0, 48.0)), (500.6, (sx + 12.0, 98.0, 0.0, 44.0, 234.0, 20.0, 48.0)), (513.6, (sx + 12.0, 97.0, 0.0, 45.0, 232.0, 20.0, 48.0)), (517.6, (sx + 12.0, 96.0, 0.0, 52.0, 231.0, 22.0, 48.0))]
        # tief und schraeg von hinter der deutschen Linie (Blick nach Suedwesten): vorn die deutschen Kreuze und die Brustwehr mit den Schuetzen, drueben rechts die britische Linie mit ihren Kreuzen
        lx, ly = RA.LIST; self.c_list = KG.lupencam((lx + 0.2, ly + 0.5, 0.0), 12.0, 11.0, 8.2, 0.85, 28.0); b = W.brit_grab; self.c_brit = KG.lupencam((b[0] + 0.55, b[1] + 1.0, 0.0), 28.0, 8.0, 4.7, 0.98, 28.0)
    def ende(self): return quad(self.R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0))

    def s_feld(self, t):
        R, W = self.R, self.W; lupe = None; l_l = auf(t, 468.7, 471.7, 0.5); l_a = auf(t, 485.3, 490.5, 0.5)
        if l_l > 0.004: W.schatten((30.0, -20.0, 0.0), 300.0); W.bild(self.c_list, t, fog=0.0004); lupe = (self.ende(), (RA.LIST[0], RA.LIST[1], 0.6), "† COLONEL LIST", "COMMANDER OF THE REGIMENT · 31 OCTOBER", l_l, HELL)
        elif l_a > 0.004:
            fo = ease(ramp(t, 488.9, 490.0)); W.abteil_bild(t, fo, kam=fo < 0.999); im = self.ende(); W.zurueck()
            if 0.001 < fo < 0.999: W.abteil_bild(t, fo, kam=False); im2 = self.ende(); W.zurueck(); im = Image.blend(im, im2, fo)
            lupe = (im, (W.wenzl[0], W.wenzl[1], 1.4), "ON THE TRAIN" if t < 488.9 else "THE SEAT NEXT TO HIM", "OCTOBER · ON THE WAY TO THE FRONT", l_a, None)
        cam = KG.fahrt(self.k_f, t); W.schatten((30.0, -20.0, 0.0) if t < 472.5 else (RA.FELD[0], RA.FELD[1], 0.0), 300.0); W.bild(cam, t, fog=0.0010, wenzl=ramp(t, 476.6, 477.2)); o = Overlay(cam)
        KG.tafel(o, "GHELUVELT", "31 OCTOBER 1914" if t < 468.2 else "31 OCTOBER 1914 · TAKEN", auf(t, 466.9, 471.4))
        KG.schild(o, W.kirche, "CHURCH", auf(t, 467.0, 469.0), 80, -60, 22, TEXT_DIM); KG.schild(o, (RA.GRAB[0], RA.GRAB[1], 1.0), "FRESH GRAVES", auf(t, 469.4, 471.6), 90, 70, 22, TEXT_DIM)
        if 472.2 < t < 482.2:
            n = int((W.weg_t > t).sum()); KG.tafel(o, f"{n:,}", "MEN" if t < 474.95 else "STILL STANDING · AFTER FOUR DAYS", auf(t, 473.3, 478.4, 0.3), breite=470 if t >= 474.95 else 300, gross=46)
            KG.tafel(o, "1 IN 4", "DEAD BY THE END OF NOVEMBER", auf(t, 479.4, 482.1, 0.3), gross=46)
        KG.schild(o, (W.wenzl[0], W.wenzl[1], 1.7), "WENZL", auf(t, 476.8, 479.2, 0.3) + auf(t, 482.3, 485.2, 0.3), 110, -90, 28, AMBER)
        if lupe is not None: an = cam.px(lupe[1]); KG.lupe(o, lupe[0], (1480, 370), 250, anker=(an[0], an[1]), titel=lupe[2], unter=lupe[3], seite="l", ein=lupe[4], col=lupe[5])
        return R.end(o.im if o.used else None, bloom=0.35, thr=1.0, vig=0.36, fade=1.0)

    def s_seiten(self, t):
        R, W = self.R, self.W; lupe = None; l_b = auf(t, 499.2, 503.8, 0.5); W.schatten((RA.SEITEN[0], 90.0, 0.0), 230.0); nb = auf(t, 496.4, 498.8, 0.4)
        if l_b > 0.004: W.bild(self.c_brit, t, fog=0.0004); lupe = self.ende()
        cam = KG.fahrt(self.k_s, t); W.bild(cam, t, fog=0.0010, nebel=nb); o = Overlay(cam); L = cam.px((RA.XD, 100.0, 1.0)); Rr = cam.px((RA.XB, 100.0, 1.0)); GL = cam.px((RA.XD + 12.0, 100.0, 1.0))
        KG.schild(o, (RA.XD, 96.0, 1.6), "GERMAN LINE", auf(t, 490.8, 494.0), 140, -150, 24, GRAU); KG.schild(o, (RA.XB, 92.0, 1.6), "BRITISH LINE", auf(t, 490.8, 494.0), -130, -130, 24, KHAKI)
        a = auf(t, 493.9, 496.6, 0.3)                                                    # der Schuldige: gegenueber
        if a > 0:
            u = ease(ramp(t, 494.0, 495.0)); p0 = np.array((GL[0], GL[1] - 40.0)); p1 = np.array((Rr[0], Rr[1] - 40.0)); v = p1 - p0; ln = float(np.linalg.norm(v)); v = v / ln; nn = np.array((-v[1], v[0])); pe = p0 + v * (ln - 40.0) * u
            blase.fein(o, min(p0[0], p1[0]) - 40, min(p0[1], p1[1]) - 40, max(p0[0], p1[0]) + 40, max(p0[1], p1[1]) + 40, lambda d, P: (d.line([P(*p0), P(*pe)], fill=c4(ROT, a), width=int(7 * P.k)), d.polygon([P(*(pe + v * 28)), P(*(pe - v * 4 + nn * 17)), P(*(pe - v * 4 - nn * 17))], fill=c4(ROT, a))))
        KG.schild(o, (RA.XD + 12.0, 100.0, 1.0), "THE ONES FROM THE FOG", nb, 190, -190, 24, AMBER, sub="SHOT BY THEIR OWN SIDE · 29 OCTOBER")
        if lupe is not None: an = cam.px((W.brit[0], W.brit[1], 1.2)); KG.lupe(o, lupe, (600, 320), 225, anker=(an[0], an[1]), titel="THE ENGLISH SIDE", unter="EVERYONE HAS A NAME, TOO", seite="r", ein=l_b, col=KHAKI)
        # ---- der Kreislauf
        for (t0, wer, i_s, i_g, i_o) in W.schuss:                                        # Schussbahn (kurz), drueben waechst ein Kreuz
            u = (t - t0) / 0.22
            if 0.0 <= u < 1.0:
                S = W.S[wer]; O_ = W.S["b" if wer == "d" else "d"]; p = cam.px((S["P"][i_s][0] - S["sg"] * 1.3, S["P"][i_s][1], 1.15)); q = cam.px((O_["P"][i_o][0], O_["P"][i_o][1], 1.3)); v0, v1 = max(0.0, u - 0.10), min(1.0, u + 0.04)
                A_ = (p[0] + (q[0] - p[0]) * v0, p[1] + (q[1] - p[1]) * v0); B_ = (p[0] + (q[0] - p[0]) * v1, p[1] + (q[1] - p[1]) * v1); o.line([A_, B_], (255, 200, 120), 9.0, 0.30); o.line([A_, B_], (255, 240, 200), 4.0, 0.95)
            a = auf(t, t0 + 0.3, t0 + 2.0, 0.3)
            if a > 0: O_ = W.S["b" if wer == "d" else "d"]; g_ = O_["G"][i_g]; q = cam.px((g_[0], g_[1] + 0.95, 1.3)); blase.fein(o, q[0] - 30, q[1] - 30, q[0] + 30, q[1] + 30, lambda d, P: d.ellipse((*P(q[0] - 20, q[1] - 20), *P(q[0] + 20, q[1] + 20)), outline=c4(ROT, a), width=int(3 * P.k)))
        ua, ub = ease(ramp(t, 505.2, 506.6)), ease(ramp(t, 507.2, 508.6)); a = ramp(t, 505.1, 505.4) * (1 - ramp(t, 513.5, 514.0))
        if a > 0 and ua > 0:                                                             # zwei Pfeile schliessen sich zum Kreis; ein Licht laeuft um, immer schneller
            cx, cy = (L[0] + Rr[0]) / 2, (L[1] + Rr[1]) / 2 - 10; ax_, ay_ = (Rr[0] - L[0]) * 0.47, (Rr[1] - L[1]) * 0.47; rx = abs(ax_); ry = rx * 0.30; lauf = ramp(t, 508.6, 509.2); tt = max(0.0, t - 508.6); ph = 0.5 + 0.30 * tt + 0.085 * tt * tt
            def E(w): return (cx - math.cos(w) * ax_, cy - math.cos(w) * ay_ - math.sin(w) * ry)                # w = 0: links (Deutsche), pi: rechts (Briten), oben herum hin, unten herum zurueck
            def ring(d, P):
                for (w0, w1, u_) in ((0.10, math.pi - 0.16, ua), (math.pi + 0.10, 2 * math.pi - 0.16, ub)):
                    if u_ <= 0: continue
                    we = w0 + (w1 - w0) * u_; Wl = np.linspace(w0, we, 60); d.line([P(*E(w)) for w in Wl], fill=c4(ROT, 0.95 * a), width=int(7 * P.k), joint="curve")
                    if u_ < 0.06: continue
                    p = np.array(E(we)); v = np.array(E(we + 0.01)) - p; v /= np.linalg.norm(v); nn = np.array((-v[1], v[0])); d.polygon([P(*(p + v * 26)), P(*(p - v * 4 + nn * 16)), P(*(p - v * 4 - nn * 16))], fill=c4(ROT, a))
                if lauf > 0:
                    for j in range(16):
                        w = 2 * math.pi * (ph - j * 0.010); q = P(*E(w)); rr = (10.0 - j * 0.45) * P.k; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=(255, 214, 200, int(255 * a * lauf * (1 - j / 16.0))))
            blase.fein(o, cx - rx - 60, cy - ry - abs(ay_) - 60, cx + rx + 60, cy + ry + abs(ay_) + 60, ring, ss=2)
            o.text((cx, cy - ry - 70), "FOR THEIR DEAD", "Inter-Bold.otf", 26, ROT, a * auf(t, 505.5, 509.2), "m", 3.0); o.text((cx, cy + ry + 34), "FOR THEIRS", "Inter-Bold.otf", 26, ROT, a * auf(t, 507.6, 509.2), "m", 3.0)
            o.text((cx, cy - 20), "THE NEXT REASON", "Inter-Bold.otf", 30, ROT, a * auf(t, 510.4, 513.6), "m", 4.0)
        # ---- 513,7–517,4 Zeitstrahl: 30 Tage bis Heiligabend
        za = ramp(t, 513.6, 514.2)
        if za > 0:
            o.plate((-10, -10, 1930, 1090), 0.80 * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 513.9, 514.9)); n = (datetime.date(1914, 11, 24) - datetime.date(1914, 8, 1)).days; d0 = datetime.date(1914, 8, 1); xm = x0 + (x1 - x0) * (n / 145.0) * u
            o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(xm, y), (x1, y)], AMBER, 6.0, za)
            for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
                xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
            o.dot((x0, y), 7, HELL, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 22, HELL, za * 0.8, "m", 2.0)
            o.dot((x1, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, AMBER, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
            o.dot((xm, y), 10, AMBER, za, outline=(255, 255, 255)); o.text((xm, y + 62), "24 NOVEMBER", "Inter-Bold.otf", 26, AMBER, za * ramp(t, 514.7, 515.1), "m", 2.0)
            o.text((960, 330), f"{int(round(145 - n * u))}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 500), "DAYS TO CHRISTMAS EVE", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)
        return R.end(o.im if o.used else None, bloom=0.35, thr=1.0, vig=0.36, fade=1.0)

    def frame(self, t):
        t = t + self.A0; m, d = SCHNITT
        if abs(t - m) < d: w = ease((t - (m - d)) / (2 * d)); a = (self.s_feld(t).astype(np.float32) * (1 - w) + self.s_seiten(t).astype(np.float32) * w + 0.5).astype(np.uint8)
        else: a = self.s_feld(t) if t < m else self.s_seiten(t)
        al = ramp(t, 482.0, 482.5) * (1 - ramp(t, 513.5, 514.0)); f = ramp(t, self.A0, self.A0 + 0.35) * (1 - ramp(t, self.A0 + self.DUR - 0.35, self.A0 + self.DUR))      # das Feindbild-Zeichen und die Blenden liegen ueber allem
        if al > 0.004 or f < 0.999:
            o = Overlay(None); feind(o, 5, max(0.0, 1 - (t - 482.4) / 0.7) if t >= 482.4 else 0.0, al); o.text((132, 226), "NO ORDER NEEDED", "Inter-Bold.otf", 20, RED, al * auf(t, 482.6, 490.0), "m", 3.0); im = Image.fromarray(a).convert("RGBA")
            if o.used: im.alpha_composite(o.im.resize(im.size, Image.LANCZOS) if o.im.size != im.size else o.im)
            a = (np.asarray(im.convert("RGB")).astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
