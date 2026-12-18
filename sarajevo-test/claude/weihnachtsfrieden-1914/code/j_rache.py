"""Block J · Rache (neu 7:48,2–8:39,0; alle Zeiten = alte Sprecherzeiten + 1,6 s) – Runde 3: Mischung aus Vogelperspektive und echten Nahaufnahmen derselben Welt,
drei lange Einstellungen, zwei weiche Ueberblendungen. Modell: rache.py (Geluveld nach dem Kampf). Zeiten = Sekunden der NEUEN Aufnahme (quellen/wortzeiten-178-614s.json + 1,58), ta = t + A0.
  1  468,2–492,4  EINE Fahrt: Aufblende ueber dem zerschossenen Dorf, hinunter zur Bahre des Obersten List (Maenner ohne Muetze, 471,4 „Colonel List“) – Kran hinauf, dahinter steht
                  das Regiment auf dem Acker: 3 000 -> 725 (476,4–477,9), die Kamera sinkt, auf jedem vierten Platz waechst ein Kreuz (481,2–482,8; Tafel mit Datum) – bis auf Augenhoehe
                  zu Wenzl im ersten Glied (ab 484,8 nah): der Platz neben ihm ist leer (Rucksack, Muetze, Gewehr, Kreuz); er sieht hin, senkt den Kopf; Atemwolken.
                  Feindbild-Zeichen (Stufe 5, „NO ORDER NEEDED“). Lupe nur fuer die Erinnerung (Abteil: der Kamerad neben ihm verblasst, 490,5).
  2  492,4–500,9  Augenhoehe hinter der deutschen Linie, Blick nach Westen ueber frische Graeber und die Schuetzen an der Brustwehr auf die englische Linie „right across the way“;
                  die Kamera hebt sich langsam; 498,2 leuchten sieben Kreuze: die aus dem Nebel. Am Horizont flackert lautlos die ferne Front.
  3  500,9–519,0  das Spiegelbild von drueben (Blick nach Osten): ein Brite am Kreuz, die Muetze in den Haenden, „R.I.P.“ – dann hebt sich die Kamera hinter der englischen Linie:
                  ein Schuss von drueben, hier waechst ein Kreuz; ein Schuss von hier, drueben waechst eins; immer schneller; der rote Kreis schliesst sich (511–515,4).
                  515,6 Zeitstrahl „30 DAYS TO CHRISTMAS EVE“, Abblende (k_linie blendet im Regen auf).
ANNAHMEN siehe rache.py. „Die aus dem Nebel“ = die am 29.10. von eigenen Nachbartruppen Erschossenen (Sprecher im Block davor); dass ihre Graeber hinter dieser Linie liegen, ist Sinnbild.
Die beiden Linien bei Geluveld (flacher Graben, niedrige Sandsack-Brustwehr, zwei Pfahlreihen Draht, 60 m Abstand) sind ein Sinnbild fuer die Front im November 1914 – das Regiment selbst lag da
schon bei Wytschaete/Messines (naechste Szene). Das ferne Flackern am Horizont ist Stimmung (Artillerie bei Ypern), kein belegtes Ereignis dieses Augenblicks.
RUNDE 12: kleine Karte (lagekarte) Gheluvelt am 31.10. (Oberst List faellt dort am 31.10., belegt); britische Linie danach nur sinngemaess westlich des Dorfs."""
import math, datetime
import numpy as np
from PIL import Image
import drei, gemein as KG, rache as RA, blase, messines as MS
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
from e_lechfeld import feind
import os
_DI = {}
def dunkel_i(shape):
    """Letztes Bild von i_gheluvelt (dunkler Ton mit Randabdunklung; data/i_gheluvelt_ende.png, 48x27) in Bildgroesse. Aendert sich das Ende von i_gheluvelt, die Datei neu erzeugen."""
    if shape not in _DI: _DI[shape] = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "i_gheluvelt_ende.png")).convert("RGB").resize((shape[1], shape[0]), Image.BICUBIC), np.float32)
    return _DI[shape]

ROT, GRAU, KHAKI, HELL = KG.ROT_T, KG.FELDGRAU_T, KG.KHAKI_T, (206, 212, 224)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def c4(col, a): return (*col, int(round(255 * min(1.0, max(0.0, a)))))
def quad(a): h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
def sm(t, a, b): return ease(ramp(t, a, b))
SCHNITT = ((492.4, 0.55), (500.9, 0.55))
Y0 = 101.0                                                                              # Hoehe (y) der Naheinstellungen an den beiden Linien

class Szene:
    name = "j_rache"; A0 = 468.2; DUR = 50.8; out = "j_rache.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = RA.Rache(R); fx, fy = RA.FELD; w = W.wenzl; lx, ly = RA.LIST; B = MS.blick
        self.k_f = [(468.2, (lx + 14.0, ly + 6.0, 0.0, 84.0, 76.0, 27.0, 36.0)), (470.0, (lx + 6.0, ly + 2.0, 0.3, 44.0, 90.0, 20.0, 36.0)), (472.0, (lx + 0.6, ly + 0.4, 0.6, 16.0, 106.0, 14.0, 36.0)), (473.5, (lx + 1.0, ly + 0.3, 0.6, 16.0, 109.0, 14.0, 36.0)), (476.5, (fx, fy + 8.0, 0.0, 132.0, 132.0, 33.0, 36.0)),
                    (479.2, (fx, fy + 12.0, 0.0, 112.0, 138.0, 30.0, 36.0)), (482.4, (w[0] - 0.3, w[1] - 1.0, 1.0, 15.0, 160.0, 13.0, 35.0)), (485.2, (w[0] - 0.22, w[1], 1.47, 2.5, 170.0, 3.0, 30.0)), (488.6, (w[0] - 0.42, w[1], 1.45, 2.3, 174.0, 3.0, 30.0)), (490.0, (w[0] - 0.46, w[1], 1.42, 2.35, 175.0, 4.0, 30.0)), (493.0, (w[0] - 0.56, w[1], 1.16, 2.6, 177.0, 11.0, 30.0))]
        gx, gy = W.d_grab; self.k_d = [(491.8, B((gx + 5.9, gy - 1.3, 1.62), 276.0, 1.5, 6.0, 40.0)), (495.5, B((gx + 5.2, gy - 1.3, 1.85), 275.0, 2.5, 6.0, 40.0)), (498.5, B((gx + 4.4, gy - 1.3, 2.7), 272.0, 6.5, 7.0, 40.0)), (501.5, B((gx + 3.7, gy - 1.3, 3.4), 270.0, 9.0, 8.0, 40.0))]
        bx, by = W.brit_grab; self.k_b = [(500.3, B((bx - 3.35, by - 0.62, 1.60), 63.0, 8.0, 2.8, 38.0)), (505.6, B((bx - 3.55, by - 0.80, 1.66), 67.0, 9.0, 3.0, 38.0)), (508.6, B((bx - 24.0, by - 5.0, 13.0), 84.0, 17.0, 44.0, 36.0)), (514.6, B((bx - 37.0, by - 6.0, 22.0), 87.0, 22.0, 70.0, 36.0)), (519.2, B((bx - 40.0, by - 6.0, 24.0), 87.5, 23.0, 76.0, 36.0))]
    def ende(self): return quad(self.R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0))

    def s_feld(self, t, sch=None):
        R, W = self.R, self.W; lupe = None; l_a = auf(t, 487.4, 492.3, 0.5); nah = t > 481.0
        if l_a > 0.004:
            fo = ease(ramp(t, 490.5, 491.6)); W.abteil_bild(t, fo, kam=fo < 0.999); im = self.ende(); W.zurueck()
            if 0.001 < fo < 0.999: W.abteil_bild(t, fo, kam=False); im2 = self.ende(); W.zurueck(); im = Image.blend(im, im2, fo)
            lupe = (im, (W.wenzl[0], W.wenzl[1], 1.25), "ON THE TRAIN" if t < 490.5 else "THE SEAT NEXT TO HIM", "OCTOBER · ON THE WAY TO THE FRONT", l_a, None)
        cam = MS.fahrt(self.k_f, t); W.schatten((92.0, -70.0, 0.0), 330.0) if (t < 481.4 if sch is None else sch == 0) else W.schatten((W.wenzl[0], W.wenzl[1], 0.0), 90.0)
        W.bild(cam, t, fog=(lambda k: min(0.0011, 0.14 / max(cam.dist, 1.0)) * k + 0.004 * (1 - k))(ease(ramp(cam.dist, 12.0, 60.0))), wenzl=ramp(t, 478.4, 479.0) * (1 - ramp(t, 480.6, 481.0)), nah=nah, feuer=260.0 if t < 475.0 else None); o = Overlay(cam)
        KG.tafel(o, "GHELUVELT", "31 OCTOBER 1914" if t < 469.8 else "31 OCTOBER 1914 · TAKEN", auf(t, 468.7, 473.6))
        KG.schild(o, (RA.LIST[0], RA.LIST[1], 0.5), "† COLONEL LIST", auf(t, 471.3, 474.2), 150, -170, 28, HELL, sub="COMMANDER OF THE REGIMENT · KILLED 31 OCTOBER")
        if 474.6 < t < 484.0:
            n = int((W.weg_t > t).sum()); KG.tafel(o, f"{n:,}", "MEN" if t < 476.35 else "STILL STANDING · AFTER FOUR DAYS", auf(t, 474.9, 479.7, 0.3), breite=470 if t >= 476.35 else 300, gross=46)
            KG.tafel(o, "1 IN 4", "DEAD BY THE END OF NOVEMBER 1914", auf(t, 480.2, 483.7, 0.3), gross=46, breite=520)
        KG.schild(o, (W.wenzl[0], W.wenzl[1], 1.15), "WENZL", auf(t, 478.5, 480.8, 0.3), 110, -90, 28, AMBER); KG.schild(o, (W.wenzl[0] + 0.10, W.wenzl[1] + 0.12, 1.26), "WENZL", auf(t, 485.0, 487.3, 0.4), -330, -30, 32, AMBER, sub="18 · 2ND COMPANY")
        if lupe is not None: an = cam.px(lupe[1]); KG.lupe(o, lupe[0], (1560, 330), 215, anker=(an[0], an[1]), titel=lupe[2], unter=lupe[3], seite="l", ein=lupe[4], col=lupe[5])
        return R.end(o.im if o.used else None, bloom=0.35, thr=1.0, vig=0.36, fade=1.0)

    def s_deutsch(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k_d, t); nb = auf(t, 498.2, 501.6, 0.5); W.schatten((RA.SEITEN[0], Y0, 0.0), 120.0); W.bild(cam, t, fog=0.0030, nebel=nb, feuer=270.0, dunkel=0.25); o = Overlay(cam)
        KG.schild(o, (RA.XB - 1.0, Y0 - 4.0, 0.7), "THE ENGLISH LINE", auf(t, 495.6, 498.2, 0.4), 150, -150, 26, ROT, sub="RIGHT ACROSS THE WAY"); g = W.S["d"]["G"][W.nebel_i[0]]
        KG.schild(o, (g[0] + 0.95, g[1], 1.0), "THE ONES FROM THE FOG", nb, 170, -200, 24, AMBER, sub="SHOT BY THEIR OWN SIDE · 29 OCTOBER")
        return R.end(o.im if o.used else None, bloom=0.4, thr=0.95, vig=0.40, fade=1.0)

    def s_brit(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k_b, t); W.schatten((RA.SEITEN[0], Y0, 0.0), 120.0); W.bild(cam, t, fog=0.0030 if cam.dist < 20 else 0.0018, feuer=90.0, dunkel=0.25 + 0.10 * sm(t, 511.0, 516.0)); o = Overlay(cam)
        L = np.array(cam.px((RA.XD, Y0 + 4.0, 0.7))[:2]); Rr = np.array(cam.px((RA.XB, Y0 + 4.0, 0.7))[:2])
        KG.tafel(o, "THE ENGLISH SIDE", "NO DIFFERENT OVER THERE", auf(t, 501.4, 505.6, 0.4))
        # ---- der Kreislauf: Schussbahn (kurz), drueben waechst ein Kreuz
        for (t0, wer, i_s, i_g, i_o) in W.schuss:
            u = (t - t0) / 0.22; S = W.S[wer]; O_ = W.S["b" if wer == "d" else "d"]
            if 0.0 <= u < 1.0:
                p = cam.px((S["P"][i_s][0] - S["sg"] * 1.3, S["P"][i_s][1], 0.70)); q = cam.px((O_["P"][i_o][0], O_["P"][i_o][1], 0.75)); v0, v1 = max(0.0, u - 0.10), min(1.0, u + 0.04)
                A_ = (p[0] + (q[0] - p[0]) * v0, p[1] + (q[1] - p[1]) * v0); B_ = (p[0] + (q[0] - p[0]) * v1, p[1] + (q[1] - p[1]) * v1); o.line([A_, B_], (255, 200, 120), 9.0, 0.30); o.line([A_, B_], (255, 240, 200), 4.0, 0.95)
            a = auf(t, t0 + 0.3, t0 + 2.2, 0.3)
            if a > 0: g_ = O_["G"][i_g]; q = cam.px((g_[0] + O_["sg"] * 0.95, g_[1], 1.0)); rr = 13.0 + 400.0 / max(q[2], 8.0); blase.fein(o, q[0] - rr - 10, q[1] - rr - 10, q[0] + rr + 10, q[1] + rr + 10, lambda d, P: d.ellipse((*P(q[0] - rr, q[1] - rr), *P(q[0] + rr, q[1] + rr)), outline=c4(ROT, a), width=int(3 * P.k)))
        KG.schild(o, (RA.XD, Y0 - 9.0, 0.8), "FOR THEIR DEAD", auf(t, 506.6, 510.6, 0.4), -150, -120, 24, ROT, dot=False); KG.schild(o, (RA.XB, Y0 - 9.0, 0.8), "FOR THEIRS", auf(t, 508.8, 510.6, 0.4), -190, 30, 24, ROT, dot=False)
        ua, ub = sm(t, 510.9, 512.2), sm(t, 512.3, 513.6); a = ramp(t, 510.8, 511.2) * (1 - ramp(t, 515.3, 515.8))
        if a > 0 and ua > 0:                                                             # zwei Pfeile schliessen sich zum Kreis; ein Licht laeuft um, immer schneller
            c = (L + Rr) / 2; ax = (Rr - L) * 0.46; la_ = float(np.linalg.norm(ax)); nn = np.array((-ax[1], ax[0])) / la_ * la_ * 0.62; lauf = ramp(t, 513.6, 514.1); tt = max(0.0, t - 513.6); ph = 0.5 + 0.45 * tt + 0.20 * tt * tt
            def E(w): return tuple(c - math.cos(w) * ax - math.sin(w) * nn)                                     # w = 0: Deutsche (hinten), pi: Briten (vorn)
            def ring(d, P):
                for (w0, w1, u_) in ((0.10, math.pi - 0.16, ua), (math.pi + 0.10, 2 * math.pi - 0.16, ub)):
                    if u_ <= 0: continue
                    we = w0 + (w1 - w0) * u_; Wl = np.linspace(w0, we, 60); d.line([P(*E(w)) for w in Wl], fill=c4(ROT, 0.9 * a), width=int(6 * P.k), joint="curve")
                    if u_ < 0.06: continue
                    p = np.array(E(we)); v = np.array(E(we + 0.01)) - p; v /= np.linalg.norm(v); n2 = np.array((-v[1], v[0])); d.polygon([P(*(p + v * 26)), P(*(p - v * 4 + n2 * 16)), P(*(p - v * 4 - n2 * 16))], fill=c4(ROT, a))
                if lauf > 0:
                    for j in range(16):
                        w = 2 * math.pi * (ph - j * 0.010); q = P(*E(w)); rr = (10.0 - j * 0.45) * P.k; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=(255, 214, 200, int(255 * a * lauf * (1 - j / 16.0))))
            ex = la_ + float(np.linalg.norm(nn)) + 60; blase.fein(o, c[0] - ex, c[1] - ex, c[0] + ex, c[1] + ex, ring, ss=2)
            o.text((c[0], c[1] - 18), "THE NEXT REASON", "Inter-Bold.otf", 30, ROT, a * auf(t, 512.6, 515.6), "m", 4.0)
        # ---- 515,6–519,0 Zeitstrahl: 30 Tage bis Heiligabend
        za = ramp(t, 515.4, 516.1)
        if za > 0:
            o.plate((-10, -10, 1930, 1090), 0.80 * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 515.6, 516.7)); n = (datetime.date(1914, 11, 24) - datetime.date(1914, 8, 1)).days; d0 = datetime.date(1914, 8, 1); xm = x0 + (x1 - x0) * (n / 145.0) * u
            o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(xm, y), (x1, y)], AMBER, 6.0, za)
            for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
                xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
            o.dot((x0, y), 7, HELL, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 22, HELL, za * 0.8, "m", 2.0)
            o.dot((x1, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, AMBER, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
            o.dot((xm, y), 10, AMBER, za, outline=(255, 255, 255)); o.text((xm, y + 62), "24 NOVEMBER", "Inter-Bold.otf", 26, AMBER, za * ramp(t, 516.4, 516.9), "m", 2.0)
            o.text((960, 330), f"{int(round(145 - n * u))}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 500), "DAYS TO CHRISTMAS EVE", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)
        return R.end(o.im if o.used else None, bloom=0.4, thr=0.95, vig=0.40, fade=1.0)

    def feld(self, t):
        """s_feld; der Wechsel von der weiten auf die nahe Schattenkarte (481,0–481,8) wird als Bildblende gerechnet (kein Lichtsprung)."""
        if not 481.0 < t < 481.8: return self.s_feld(t)
        w = ease((t - 481.0) / 0.8); A = self.s_feld(t, 0).astype(np.float32); B = self.s_feld(t, 1).astype(np.float32); return (A * (1 - w) + B * w + 0.5).astype(np.uint8)
    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0                                                           # Lageplan in der Ecke
        if drei.LOOK:                                                                                                    # Runde 12 (Nutzer: kleine Karte enger, von wo nach wo): Gheluvelt genommen, die britische Linie zurueckgedrueckt
            a = ramp(ta, 469.4, 470.2) * (1 - ramp(ta, 477.0, 477.8))
            if a <= 0.004: return im
            import lagekarte as LK, i_gheluvelt as IG; plan = LK.Plan((2.965, 50.836), 13.0); vor = [(p[0] - 0.012, p[1]) for p in IG.BRIT_L]   # ANNAHME: Linie nach dem 31.10. nur sinngemaess westlich des Dorfs
            E = [("strasse", IG.MENIN_ROAD, "MENIN ROAD"), ("ort", IG.YP, "YPRES", True, "o"), ("ort", IG.MN, "MENIN", False, "u"),
                 ("linie", vor, (196, 176, 128), 1.5, "BRITISH LINE", (-4, 12)), ("pfeil", [(3.03, 50.828), (2.998, 50.834)], AMBER, ramp(ta, 469.8, 471.8), 2.6, None),
                 ("ort", IG.GV, "GHELUVELT", True, "u"), ("punkt", IG.GV, AMBER, "TAKEN", "r")]
            return LK.drauf(im, a, ta, plan, E, "ru", "GHELUVELT", "31 OCTOBER 1914")
        return lageplan.drauf(im, "gheluvelt", ramp(ta, 469.4, 470.2) * (1 - ramp(ta, 477.0, 477.8)), ta, "ru", unter="NOVEMBER 1914")   # rechts unten: rechts oben steht die Lupe
    def _frame(self, t):
        t = t + self.A0; S = (self.feld, self.s_deutsch, self.s_brit); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d: w = ease((t - (m - d)) / (2 * d)); a = (S[k](t).astype(np.float32) * (1 - w) + S[k + 1](t).astype(np.float32) * w + 0.5).astype(np.uint8); break
        if a is None: a = S[sum(t >= m for m, _ in SCHNITT)](t)
        al = ramp(t, 483.9, 484.5) * (1 - ramp(t, 515.3, 515.8)); f = ramp(t, self.A0, self.A0 + 0.7) * (1 - ramp(t, self.A0 + self.DUR - 0.4, self.A0 + self.DUR))      # das Feindbild-Zeichen und die Blenden liegen ueber allem
        if al > 0.004 or f < 0.999:
            o = Overlay(None); feind(o, 5, max(0.0, 1 - (t - 484.3) / 0.7) if t >= 484.3 else 0.0, al); o.text((132, 226), "NO ORDER NEEDED", "Inter-Bold.otf", 20, RED, al * auf(t, 484.5, 491.8), "m", 3.0); im = Image.fromarray(a).convert("RGBA")
            if o.used: im.alpha_composite(o.im.resize(im.size, Image.LANCZOS) if o.im.size != im.size else o.im)
            fa = ramp(t, self.A0, self.A0 + 0.7); a = np.asarray(im.convert("RGB")).astype(np.float32) * f + dunkel_i(a.shape[:2]) * (1.0 - fa)      # Aufblende aus dem dunklen Ton, in dem i_gheluvelt endet (kein Helligkeitssprung bei 468,2); am Schluss weiter nach Schwarz
            a = (a + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
