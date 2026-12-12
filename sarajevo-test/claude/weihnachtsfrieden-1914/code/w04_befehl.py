"""w04 · Der Befehl (5:04,2–5:44,8): Lille, dritte Nacht, 1 Uhr – das Regiment steht auf einem Platz, ein Befehl wird verlesen – er kommt vom
Befehlshaber ihrer Armee, dem Kronprinzen von Bayern – der Wortlaut (nur in den Worten des Sprechers, im Takt) – „take revenge“ – „at them“ –
bis zu dieser Nacht war der Hass eine Meinung in der Zeitung, jetzt ist er ein Befehl.
Zeiten = Sekunden der Aufnahme nach quellen/wortzeiten-178-614s.json. ta = t + A0."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, platz, ort, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224)
K = KG.Karte1914
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))

Z1 = [[("“we", 318.7), ("now", 318.9), ("have", 319.2), ("the", 319.4), ("good", 319.5), ("fortune", 319.8)],
      [("to", 320.35), ("have", 320.45), ("the", 320.6), ("English", 320.9)], [("in", 321.4), ("front", 321.5), ("of", 321.8), ("us", 321.9), ("as", 322.1), ("well”", 322.2)]]
Z2 = [[("“England", 323.5), ("…", 324.3), ("has", 325.2), ("surrounded", 325.4), ("Germany", 326.0)], [("with", 326.5), ("a", 326.65), ("ring", 326.8), ("of", 327.1), ("enemies,", 327.3)],
      [("out", 328.2), ("of", 328.3), ("envy,", 328.4), ("in", 329.2), ("order", 329.3), ("to", 329.6), ("strangle", 329.8), ("it”", 330.4)]]

def papier(im, farbe=(236, 228, 202), tinte=(24, 22, 22), dreh=0.0):
    """Graustufen-Druckbild -> Papier als RGBA-Kachel (Overlay-Aufloesung), leicht gedreht, mit weichem Schatten."""
    A = np.asarray(im, np.float32)[..., None] / 255.0; C = (np.array(tinte) * (1 - A) + np.array(farbe) * A).astype(np.uint8); p = Image.fromarray(C, "RGB").convert("RGBA")
    pad = 40 * drei.QS; big = Image.new("RGBA", (p.size[0] + 2 * pad, p.size[1] + 2 * pad), (0, 0, 0, 0)); ImageDraw.Draw(big).rectangle((pad + 8 * drei.QS, pad + 12 * drei.QS, pad + p.size[0] + 8 * drei.QS, pad + p.size[1] + 12 * drei.QS), fill=(2, 4, 9, 150)); big.paste(p, (pad, pad))
    return big.rotate(dreh, Image.BICUBIC) if dreh else big

class Szene:
    name = "w04_befehl"; A0 = 304.2; DUR = 40.6; out = "w04_befehl.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.P = P = platz.Platz(R); self.K = K(); self._k = None; R.sonne(()); ox, oy = platz.LILLE; W = P.wenzl; O = P.offizier; B = P.blatt
        self.k1 = [(304.2, (ox - 4.0, oy - 4.0, 0.0, 150.0, 16.0, 42.0, 38.0)), (307.2, (ox - 13.0, oy - 15.0, 0.5, 50.0, 26.0, 25.0, 38.0)), (309.4, (W[0], W[1], 1.45, 7.0, 42.0, 9.0, 38.0)), (311.2, (W[0], W[1], 1.48, 4.4, 50.0, 5.0, 38.0)),
                   (315.0, (B[0], B[1], B[2] + 0.25, 6.4, 108.0, 5.0, 38.0)), (323.6, (B[0], B[1], B[2] + 0.28, 4.6, 118.0, 4.0, 38.0))]
        self.k2 = [(330.6, (W[0] + 2.2, W[1], 1.48, 10.0, 71.0, 5.0, 38.0)), (344.9, (W[0] + 0.6, W[1], 1.52, 5.2, 62.0, 4.0, 38.0))]
        S = drei.QS; w, h = 470 * S, 640 * S
        self.zeitung = papier(ort.blatt(w, h, [("Tagblatt", 0.15, "fraktur", 0.012), ("-", 0, 0, 0.012), ("August 1914", 0.032, False, 0.012), ("-", 0, 0, 0.03), ("Englands Schuld", 0.092, True, 0.03)], spalten=3, seed=4, rahmen=False), dreh=2.0)
        self.befehl = papier(ort.blatt(w, h, [("Armeebefehl", 0.105, True, 0.03), ("-", 0, 0, 0.05), ("Soldaten!", 0.06, True, 0.04)], spalten=1, seed=9, rahmen=True), (240, 238, 228), dreh=2.0)
        d = ImageDraw.Draw(self.befehl)

    def ringkarte(self):
        if self._k is None:
            f = {K.D: (GRAU, 0.95)}; f.update({k: (ROT, 0.95) for k in (K.GB, K.F, K.RU)}); self._k = self.K.bild(11.0, 52.6, 60.0, f)
        return self._k

    def frame(self, t):
        ta = t + self.A0; R, P = self.R, self.P; t = ta
        P.licht(t); cam = KG.fahrt(self.k1, t) if t < 327.0 else KG.fahrt(self.k2, t); P.bild(cam, t); o = Overlay(cam)
        # ---- 304,2–311,6 der Platz, Wenzl
        KG.tafel(o, "LILLE", "THE THIRD NIGHT" if t < 306.85 else "THE THIRD NIGHT · 1 A.M.", auf(t, 304.7, 308.9))
        KG.schild(o, P.wenzl, "WENZL", auf(t, 309.2, 311.9), 100, -80, 28, AMBER)
        # ---- 312–318 der Befehl: vom Kronprinzen von Bayern
        KG.tafel(o, "AN ORDER", None, auf(t, 310.0, 311.9, 0.3)) if False else None
        KG.schild(o, P.blatt, "CROWN PRINCE OF BAVARIA", auf(t, 314.3, 318.3), -90, -110, 28, TEXT, sub="ARMY COMMANDER")
        # ---- 318,7–322,6 „we now have the good fortune …“
        dk = max(auf(t, 318.2, 323.4, 0.4) * 0.62, auf(t, 330.6, 345.0, 0.5) * (0.50 + 0.28 * ramp(t, 337.6, 338.4)))
        if dk > 0: o.plate((-10, -10, 1930, 1090), dk, border=(10, 15, 25), radius=0)
        platz.zitat(o, t, Z1, 520, 66, TEXT, auf(t, 318.3, 323.3, 0.3))
        # ---- 323,2–331 „England … has surrounded Germany with a ring of enemies“ (Karte: der Ring)
        ka = ramp(t, 322.9, 323.5) * (1 - ramp(t, 330.7, 331.4))
        if ka > 0:
            im, px = self.ringkarte(); im = im.convert("RGBA"); im.putalpha(int(round(255 * ka))); o.im.alpha_composite(im); o.used = True
            platz.marke(o, px(-1.6, 53.0), "ENGLAND", 30, ROT, ka * ramp(t, 323.4, 323.8), sp=4.0); platz.marke(o, px(10.4, 51.2), "GERMANY", 28, HELL, ka * ramp(t, 325.9, 326.3), sp=4.0)
            a = ka * ramp(t, 327.0, 327.5); platz.marke(o, px(2.5, 46.8), "FRANCE", 26, ROT, a, sp=4.0); platz.marke(o, px(33.0, 54.0), "RUSSIA", 28, ROT, a, sp=4.0)
            u = ease(ramp(t, 326.4, 327.9)); eng = 1.0 - 0.10 * ramp(t, 329.6, 330.6)
            if u > 0:                                                                       # der „Ring“: Bogen von Frankreich ueber England bis Russland, nach Sueden offen
                c = np.array(px(11.0, 51.3)); rx, ry = 610.0 * eng, 372.0 * eng; A = np.radians(np.linspace(228.0, 228.0 + 255.0 * u, 120)); Q = [(c[0] + math.sin(a_) * rx, c[1] - math.cos(a_) * ry) for a_ in A]
                blase.fein(o, 0, 0, 1920, 1080, lambda d, P_: d.line([P_(*q) for q in Q], fill=(*ROT, int(235 * ka)), width=int(9 * P_.k), joint="curve"), ss=2)
            o.plate((-10, 800, 1930, 1090), 0.78 * ka, border=(10, 15, 25), radius=0); platz.zitat(o, t, Z2, 945, 44, TEXT, ka, zeile=1.42)
        # ---- 333,3 „take revenge“ · 336,6 „at them“
        platz.zitat(o, t, [[("“take", 333.3), ("revenge”", 333.6)]], 520, 104, TEXT, auf(t, 333.0, 335.5, 0.3))
        platz.zitat(o, t, [[("“at", 336.6), ("them”", 336.9)]], 500, 168, ROT, auf(t, 336.3, 338.0, 0.3), d=0.12)
        # ---- 338,1–344,8 Meinung in der Zeitung -> Befehl
        za = auf(t, 338.2, 345.2, 0.5)
        if za > 0:
            b = ramp(t, 342.3, 343.0); x0, y0 = 960 - self.zeitung.size[0] / (2 * drei.QS), 400 - self.zeitung.size[1] / (2 * drei.QS)
            blase.einsetzen(o, self.zeitung, x0, y0, za * (1 - b)); blase.einsetzen(o, self.befehl, x0, y0, za * b)
            a = za * auf(t, 340.0, 342.5, 0.3); o.plate((700, 860, 1220, 946), a); o.text((960, 878), "AN OPINION", "Inter-Bold.otf", 44, TEXT, a, "m", 6.0, shadow=False)
            a = za * ramp(t, 343.1, 343.5); o.plate((720, 860, 1200, 946), a, border=ROT); o.text((960, 878), "AN ORDER", "Inter-Bold.otf", 44, ROT, a, "m", 6.0, shadow=False)
        return R.end(o.im if o.used else None, bloom=0.7, thr=0.9, vig=0.45, fade=KG.blende(t, self.A0, self.A0 + self.DUR, 0.3))

if __name__ == "__main__":
    drei.run(Szene())
