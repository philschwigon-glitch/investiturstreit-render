"""Block G · Der Befehl (5:04,2–5:44,8) in der Machart Vogelperspektive + Lupen. Modell: befehl.py (Lille bei Nacht, der grosse Platz neben der Boerse – Anschluss an f_fahrt).
Zeiten = Sekunden der Aufnahme (quellen/wortzeiten-178-614s.json). ta = t + A0.
  304,2–309,8  Anflug von der Boerse auf den Platz: das Regiment im offenen Viereck, Nachzuegler laufen ins Glied, Fenster gehen an. Kleine Lupe: Wenzls Glied – einer gaehnt, einer knoepft den Rock.
  309,8–323,2  grosse Lupe: der Offizier verliest das Blatt im Laternenschein; „Crown Prince of Bavaria“; der erste Satz als Schrift im Takt.
  323,2–331,0  Karte: der „Ring von Feinden“ (England, Frankreich, Russland rot um Deutschland), zweiter Satz im Takt.
  331,0–338,2  naeher am Platz: „TAKE REVENGE“ (Faust), „AT THEM“ (der Arm weist nach Norden – die Kamera hebt den Blick zum Feuerschein der Front).
  338,2–344,8  Zeitung -> Armeebefehl, das Feindbild-Zeichen aus Block E waechst zur Stufe ORDER, eine rote Welle laeuft vom Leser durch die Glieder; Abblende zur Karte von w05.
ANNAHMEN (Bild): siehe befehl.py (Platz, offenes Viereck, wer verliest, Alltagsleben). Der Wortlaut steht nur in den Worten des Sprechers im Bild.
Kronprinz Rupprecht fuehrte die 6. Armee (belegt); der Sprecher nennt nur „Crown Prince of Bavaria“."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, befehl as BF, blase, ort, platz
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
from e_lechfeld import feind

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224); K = KG.Karte1914
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def quad(a): h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])

Z1 = [[("“We", 318.7), ("now", 318.9), ("have", 319.2), ("the", 319.4), ("good", 319.5), ("fortune", 319.8)], [("to", 320.35), ("have", 320.45), ("the", 320.6), ("English", 320.9)], [("in", 321.4), ("front", 321.5), ("of", 321.8), ("us", 321.9), ("as", 322.1), ("well.”", 322.2)]]
Z2 = [[("“England", 323.5), ("…", 324.3), ("has", 325.2), ("surrounded", 325.4), ("Germany", 326.0)], [("with", 326.5), ("a", 326.65), ("ring", 326.8), ("of", 327.1), ("enemies,", 327.3)],
      [("out", 328.2), ("of", 328.3), ("envy,", 328.4), ("in", 329.2), ("order", 329.3), ("to", 329.6), ("strangle", 329.8), ("it.”", 330.4)]]

def zitat(o, t, zeilen, cx, y, size=58, col=TEXT, alpha=1.0, fnt="Inter-SemiBoldItalic.otf", zeile=1.32, d=0.16):
    """Zitat im Takt des Sprechers, mittig um (cx, y): jedes Wort blendet zu seiner Sekunde ein."""
    if alpha <= 0.004: return
    QS = drei.QS; f = drei.font(fnt, size); lw = f.getlength(" ") / QS; y0 = y - len(zeilen) * size * zeile / 2
    for i, Z in enumerate(zeilen):
        ws = [f.getlength(w) / QS for w, _ in Z]; x = cx - (sum(ws) + lw * (len(Z) - 1)) / 2
        for (w, tw), b in zip(Z, ws): o.text((x, y0 + i * size * zeile), w, fnt, size, col, alpha * ramp(t, tw - d, tw + d), "l", 0.0); x += b + lw

def papier(im, farbe=(236, 228, 202), tinte=(24, 22, 22), dreh=0.0):
    A = np.asarray(im, np.float32)[..., None] / 255.0; C = (np.array(tinte) * (1 - A) + np.array(farbe) * A).astype(np.uint8); p = Image.fromarray(C, "RGB").convert("RGBA")
    pad = 40 * drei.QS; big = Image.new("RGBA", (p.size[0] + 2 * pad, p.size[1] + 2 * pad), (0, 0, 0, 0)); ImageDraw.Draw(big).rectangle((pad + 8 * drei.QS, pad + 12 * drei.QS, pad + p.size[0] + 8 * drei.QS, pad + p.size[1] + 12 * drei.QS), fill=(2, 4, 9, 150)); big.paste(p, (pad, pad))
    return big.rotate(dreh, Image.BICUBIC) if dreh else big

class Szene:
    name = "g_befehl"; A0 = 304.2; DUR = 40.6; out = "g_befehl.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.B = B = BF.Befehl(R); self.K = K(); self._k = None; R.sonne(()); mx, my = BF.MITTE; lx, ly = BF.LESER
        self.k1 = [(304.2, (4.0, -44.0, 0.0, 300.0, 6.0, 52.0, 38.0)), (308.6, (mx + 30.0, -74.0, 0.0, 176.0, 10.0, 42.0, 36.0)), (318.0, (mx + 32.0, -76.0, 0.0, 160.0, 17.0, 38.0, 36.0)), (324.0, (mx + 32.0, -76.0, 0.0, 154.0, 21.0, 37.0, 36.0))]
        self.k2 = [(330.4, (mx + 16.0, -74.0, 0.0, 100.0, -14.0, 33.0, 36.0)), (336.3, (mx + 14.0, -70.0, 0.0, 92.0, -9.0, 30.0, 36.0)), (338.7, (mx + 6.0, -34.0, 6.0, 122.0, -5.0, 13.5, 36.0)), (341.4, (mx + 4.0, -36.0, 5.0, 126.0, -3.0, 14.5, 36.0)), (345.0, (mx, -58.0, 0.0, 134.0, 1.0, 23.0, 36.0))]
        w = B.wenzl; self.c_wach = KG.lupencam((w[0] + 0.25, w[1], 0.0), -24.0, 6.0, 4.3, 1.34, 26.0); self.p_wach = (w[0], w[1], 1.3)
        self.p_leser = (lx, ly, 1.3)
        S = drei.QS; pw, ph = 330 * S, 450 * S
        self.zeitung = papier(ort.blatt(pw, ph, [("Tagblatt", 0.15, "fraktur", 0.012), ("-", 0, 0, 0.012), ("August 1914", 0.032, False, 0.012), ("-", 0, 0, 0.03), ("Englands Schuld", 0.092, True, 0.03)], spalten=3, seed=4, rahmen=False), dreh=2.0)
        self.befehl = papier(ort.blatt(pw, ph, [("Armeebefehl", 0.105, True, 0.03), ("-", 0, 0, 0.05), ("Soldaten!", 0.06, True, 0.04)], spalten=1, seed=9, rahmen=True), (240, 238, 228), dreh=2.0)
    def c_leser(self, t):
        lx, ly = BF.LESER; u = ramp(t, 309.8, 344.8); return KG.lupencam((lx - 0.15, ly + 0.25, 0.0), 232.0 + 10.0 * u, 5.0, 5.2 - 0.4 * u, 1.32, 26.0)
    def ringkarte(self):
        if self._k is None:
            f = {K.D: (GRAU, 0.95)}; f.update({k: (ROT, 0.95) for k in (K.GB, K.F, K.RU)}); self._k = self.K.bild(11.0, 50.2, 60.0, f)
        return self._k

    def frame(self, t):
        t = t + self.A0; R, B = self.R, self.B; rot = ease(ramp(t, 342.5, 344.3)); lupe = None
        l_w = auf(t, 305.3, 309.7, 0.5); l_l = max(auf(t, 310.0, 323.2, 0.5), auf(t, 331.0, 338.3, 0.5)); ka = ramp(t, 322.9, 323.5) * (1 - ramp(t, 330.5, 331.2))
        def ende(): return quad(R.end(None, bloom=0.55, thr=1.0, vig=0.0, fade=1.0))
        if l_w > 0.004: B.bild(self.c_wach, t, rot, 0.0, nah=self.p_wach, fog=0.0006); lupe = (ende(), self.p_wach, "1 A.M.", "WOKEN FROM SLEEP", l_w, None)
        elif l_l > 0.004:
            B.bild(self.c_leser(t), t, rot, 0.0, nah=self.p_leser, fog=0.0006)
            lupe = (ende(), self.p_leser, "ARMY ORDER", "READ OUT BY LANTERN LIGHT" if t < 312.3 else "CROWN PRINCE RUPPRECHT OF BAVARIA · 6TH ARMY" if t < 325 else "THE LAST WORDS", l_l, None)
        cam = KG.fahrt(self.k1, t) if t < 327.0 else KG.fahrt(self.k2, t); B.bild(cam, t, rot, 1.0); o = Overlay(cam)
        # ---- 304,2–309,8 der Platz
        KG.tafel(o, "LILLE", "THE THIRD NIGHT" if t < 306.85 else "THE THIRD NIGHT · 1 A.M.", auf(t, 304.7, 309.6))
        KG.schild(o, (0.0, 0.0, 16.0), "OLD STOCK EXCHANGE", auf(t, 304.6, 307.4), 90, -50, 24, TEXT_DIM)
        KG.schild(o, (BF.MITTE[0] + 30.0, -45.0, 2.0), "16TH BAVARIAN RESERVE INFANTRY", auf(t, 308.3, 311.6), 80, -90, 24, TEXT, sub="ABOUT 3,000 MEN")
        # ---- 318,7–322,6 „we now have the good fortune …“
        a = auf(t, 318.2, 323.3, 0.4)
        if a > 0: yb = 858.0 + 69.0 * ease(ramp(t, 320.05, 320.45)) + 63.0 * ease(ramp(t, 321.1, 321.5)); o.plate((150, 742, 1150, yb), 0.80 * a); zitat(o, t, Z1, 650, 872, 52, TEXT, a)      # der Kasten waechst mit den Zeilen
        if lupe is not None: an = cam.px(lupe[1]); KG.lupe(o, lupe[0], (1490, 370), 250, anker=(an[0], an[1]), titel=lupe[2], unter=lupe[3], seite="l", ein=lupe[4], col=lupe[5])
        # ---- 323,2–331 der Ring von Feinden (Karte)
        if ka > 0:
            im, px = self.ringkarte(); im = im.convert("RGBA"); im.putalpha(int(round(255 * ka))); o.im.alpha_composite(im); o.used = True
            platz.marke(o, px(-1.6, 53.0), "ENGLAND", 30, ROT, ka * ramp(t, 323.4, 323.8), sp=4.0); platz.marke(o, px(10.4, 51.2), "GERMANY", 28, HELL, ka * ramp(t, 325.9, 326.3), sp=4.0)
            a = ka * ramp(t, 327.0, 327.5); platz.marke(o, px(2.3, 47.6), "FRANCE", 26, ROT, a, sp=4.0); platz.marke(o, px(33.0, 54.0), "RUSSIA", 28, ROT, a, sp=4.0)
            u = ease(ramp(t, 326.4, 327.9)); eng = 1.0 - 0.12 * ease(ramp(t, 329.6, 330.6))
            if u > 0:                                                                       # der „Ring“: Bogen von Frankreich ueber England bis Russland, nach Sueden offen; bei „strangle“ zieht er sich zu
                c = np.array(px(11.0, 51.3)); rx, ry = 610.0 * eng, 372.0 * eng; A = np.radians(np.linspace(228.0, 228.0 + 255.0 * u, 120)); Q = [(c[0] + math.sin(a_) * rx, c[1] - math.cos(a_) * ry) for a_ in A]
                blase.fein(o, 0, 0, 1920, 1080, lambda d, P_: d.line([P_(*q) for q in Q], fill=(*ROT, int(235 * ka)), width=int(9 * P_.k), joint="curve"), ss=2)
            o.plate((-10, 800, 1930, 1090), 0.78 * ka, border=(10, 15, 25), radius=0); zitat(o, t, Z2, 960, 945, 48, TEXT, ka, zeile=1.36)
        # ---- 333,3 „take revenge“ · 336,6 „at them“
        for (txt, t0, t1, gr, y) in (("TAKE REVENGE", 333.3, 336.0, 104, 850), ("AT THEM", 336.6, 338.5, 140, 830)):
            a = ramp(t, t0 - 0.05, t0 + 0.15) * (1 - ramp(t, t1 - 0.3, t1))
            if a > 0: k = 1.0 + 0.10 * (1 - ramp(t, t0, t0 + 0.35)); o.plate((120, y - 40, 1160, y + gr * 1.35 + 20), 0.62 * a, border=(120, 40, 34)); o.text((640, y), txt, "Inter-Bold.otf", gr * k, RED, a, "m", 6.0)
        KG.schild(o, (-60.0, 1380.0, 60.0), "THE FRONT", auf(t, 338.0, 342.0), 120, 70, 28, RED, sub="THE GLOW OF THE GUNS")
        # ---- 338,1–344,8 eine Meinung in der Zeitung -> ein Befehl; das Feindbild-Zeichen
        za = auf(t, 339.2, 345.2, 0.5)
        if za > 0:
            b = ramp(t, 342.4, 343.1); x0, y0 = 300.0, 250.0; blase.einsetzen(o, self.zeitung, x0, y0, za * (1 - b)); blase.einsetzen(o, self.befehl, x0, y0, za * b)
            a = za * auf(t, 340.0, 342.6, 0.3); o.plate((335, 800, 745, 872), a); o.text((540, 814), "AN OPINION", "Inter-Bold.otf", 38, TEXT, a, "m", 5.0, shadow=False)
            a = za * ramp(t, 343.1, 343.5); o.plate((335, 800, 745, 872), a, border=ROT); o.text((540, 814), "AN ORDER", "Inter-Bold.otf", 38, RED, a, "m", 5.0, shadow=False)
        fa = ramp(t, 339.0, 339.6)
        if fa > 0:
            st = 4 if t < 343.2 else 5; feind(o, st, max(0.0, 1 - (t - 343.2) / 0.7) if st == 5 else 0.0, fa); o.text((132, 226), "OPINION" if st == 4 else "ORDER", "Inter-Bold.otf", 20, TEXT_DIM if st == 4 else RED, fa, "m", 3.0)
        return R.end(o.im if o.used else None, bloom=0.8, thr=0.95, vig=0.45, fade=ramp(t, self.A0, self.A0 + 0.4) * (1 - ramp(t, self.A0 + self.DUR - 0.35, self.A0 + self.DUR)))

if __name__ == "__main__":
    drei.run(Szene())
