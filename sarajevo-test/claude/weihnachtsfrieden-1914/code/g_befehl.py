"""Block G · Der Befehl (5:05,8–5:46,4). Modell: befehl.py (Lille bei Nacht, ein grosser Platz neben der Boerse – Anschluss an f_fahrt, das dunkel endet).
Machart Runde 3: Vogelperspektive UND echte Nahaufnahmen derselben Welt, zwei lange Kamerafahrten und dazwischen die Karte; keine Lupen.
Zeiten = Sekunden der NEUEN Sprecherdatei (quellen/wortzeiten-178-614s.json + 1,6 s). ta = t + A0.
  Fahrt 1 (305,8–325,6), eine Einstellung:
    305,8–310,5  Aufblende; Blick von oben nach Norden ueber den Platz (Wetterleuchten der Front am Horizont), ruhiger Sinkflug auf Wenzls Kompanie – Nachzuegler laufen ins
                 Glied, Fenster gehen an, Feldwebel mit Laternen gehen die Front ab
    310,5–312,4  nah vor Wenzl (halbnah, frontal): schlaftrunken, er hebt den Kopf, als verlesen wird (311,3); Atemwolken; neben ihm gaehnt einer, einer knoepft den Rock
    312,4–317,4  die Kamera weicht langsam zurueck, bis der Vorleser mit dem Laternentraeger von hinten ins Bild kommt („an order is read out“, „Crown Prince of Bavaria“)
    319,8–325,6  der erste Satz als Schrift im Takt – die Kamera geht mit den Worten am Vorleser vorbei auf die Glieder zu
  Karte (325,0–332,9, weich ein- und ausgeblendet, zoomt nur leicht): der „Ring von Feinden“, wie der Befehl ihn behauptet; bei „strangle“ zieht er sich zu
  Fahrt 2 (332,3–346,4), eine Einstellung aus dem zweiten Glied, ueber Wenzls Schulter (der Zuschauer steht selbst im Glied):
    332,3–339,6  der Vorleser sieht auf – „TAKE REVENGE“ (334,9): die Faust – „AT THEM“ (338,2): der Arm stoesst nach Norden, ueber die Koepfe hinweg
    339,6–346,4  Wenzl sieht sich nach dem Hintermann um: sein Gesicht nah; Zeitung -> Armeebefehl, das Feindbild-Zeichen aus Block E waechst zur Stufe ORDER, das Licht kippt
                 ins Rote; ab 345,9 weiche Blende auf die Karte von h_lage (deren erstes Bild)
ANNAHMEN (Bild): siehe befehl.py (Platz, offenes Viereck, wer verliest, Gesten des Vorlesers, Wenzls Reaktionen, Alltagsleben, mondlose Nacht). Das Tagblatt „Englands Schuld“
ist ein Sinnbild (keine bestimmte Ausgabe). Der Wortlaut des Befehls steht nur in den Worten des Sprechers im Bild (englisch); der deutsche Urtext war ueber die
zugaenglichen Quellen nicht pruefbar und wird deshalb nicht gezeigt. Kronprinz Rupprecht fuehrte die 6. Armee (belegt). Kein Kalendertag im Bild: der Sprecher nennt
nur „the third night“ / „one in the morning“; der genaue Tag (26. oder 27.10.) war nicht pruefbar."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, befehl as BF, blase, ort, platz, h_lage
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
from e_lechfeld import feind

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224); K = KG.Karte1914; DT = 1.6
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def dt(Z): return [[(w, tw + DT) for w, tw in zeile] for zeile in Z]

Z1 = dt([[("“We", 318.7), ("now", 318.9), ("have", 319.2), ("the", 319.4), ("good", 319.5), ("fortune", 319.8)], [("to", 320.35), ("have", 320.45), ("the", 320.6), ("English", 320.9)], [("in", 321.4), ("front", 321.5), ("of", 321.8), ("us", 321.9), ("as", 322.1), ("well.”", 322.2)]])
Z2 = dt([[("“England", 323.5), ("…", 324.3), ("has", 325.2), ("surrounded", 325.4), ("Germany", 326.0)], [("with", 326.5), ("a", 326.65), ("ring", 326.8), ("of", 327.1), ("enemies,", 327.3)],
         [("out", 328.2), ("of", 328.3), ("envy,", 328.4), ("in", 329.2), ("order", 329.3), ("to", 329.6), ("strangle", 329.8), ("it.”", 330.4)]])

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

class Weg(h_lage.Kurve):
    """Kameraweg durch Augpunkt-Schluessel (Zeit, Auge, Azimut, Hoehenwinkel, Bildwinkel): an Haltepunkten steht die Kamera wirklich, dazwischen laeuft sie ohne Ruck durch."""
    def __init__(self, keys): super().__init__([k[0] for k in keys], [[*k[1], k[2], k[3], k[4]] for k in keys])
    def cam(self, t): v = self(t); b = KG.blick(v[:3], v[3], v[4], 10.0, v[5]); return Cam(b[:3], b[3], b[4], b[5], b[6])

class Szene:
    name = "g_befehl"; A0 = 305.8; DUR = 40.6; out = "g_befehl.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.B = B = BF.Befehl(R); self.K = K(); R.sonne(()); self.H = h_lage.Szene(R); self._ende = None; w = B.wenzl
        self.k1 = Weg([(305.8, (0.2, -104.0, 24.0), 0.0, 13.5, 38.0), (310.5, (-2.35, -52.9, 1.52), 7.5, -1.0, 31.0), (312.4, (-2.33, -52.75, 1.52), 7.5, -1.0, 30.0), (317.4, (-1.6, -66.5, 1.75), 8.0, 1.5, 38.0),
                       (319.8, (-1.6, -66.2, 1.75), 8.0, 1.5, 38.0), (325.6, (-1.9, -59.6, 1.66), 1.5, 0.5, 34.0)])
        self.k2 = Weg([(331.8, (-2.75, -48.80, 1.90), 162.0, -1.0, 31.0), (339.6, (-2.75, -48.92, 1.86), 161.5, -0.5, 28.0), (342.2, (-2.95, -49.15, 1.60), 139.0, 2.0, 24.0), (346.4, (-2.95, -49.17, 1.60), 139.5, 2.0, 22.5)])
        S = drei.QS; pw, ph = 300 * S, 410 * S
        self.zeitung = papier(ort.blatt(pw, ph, [("Tagblatt", 0.15, "fraktur", 0.012), ("-", 0, 0, 0.012), ("August 1914", 0.032, False, 0.012), ("-", 0, 0, 0.03), ("Englands Schuld", 0.092, True, 0.03)], spalten=3, seed=4, rahmen=False), dreh=2.0)
        self.befehl = papier(ort.blatt(pw, ph, [("Armeebefehl", 0.105, True, 0.03), ("-", 0, 0, 0.05), ("Soldaten!", 0.06, True, 0.04)], spalten=1, seed=9, rahmen=True), (240, 238, 228), dreh=2.0)

    def ringkarte(self, o, t, ka):
        """Der „Ring von Feinden“ (England, Frankreich, Russland rot um Deutschland) – das Bild, das der Befehl zeichnet. Die Karte zoomt nur leicht (60 -> 56 Grad)."""
        f = {K.D: (GRAU, 0.95)}; f.update({k: (ROT, 0.95) for k in (K.GB, K.F, K.RU)}); im, px = self.K.bild(11.0, 50.2, 60.0 - 4.0 * (t - 325.0) / 8.0, f); KG.karte_legen(o, im, ka)
        platz.marke(o, px(-1.6, 53.0), "ENGLAND", 30, ROT, ka * ramp(t, 325.0, 325.4), sp=4.0); platz.marke(o, px(10.4, 51.2), "GERMANY", 28, HELL, ka * ramp(t, 327.5, 327.9), sp=4.0)
        a = ka * ramp(t, 328.6, 329.1); platz.marke(o, px(2.3, 47.6), "FRANCE", 26, ROT, a, sp=4.0); platz.marke(o, px(33.0, 54.0), "RUSSIA", 28, ROT, a, sp=4.0)
        u = ease(ramp(t, 328.0, 329.5)); eng = 1.0 - 0.12 * ease(ramp(t, 331.2, 332.2))
        if u > 0:                                                                       # der „Ring“: Bogen von Frankreich ueber England bis Russland, nach Sueden offen; bei „strangle“ zieht er sich zu
            c = np.array(px(11.0, 51.3)); p1 = px(42.5, 51.3); rx, ry = (p1[0] - c[0]) * 0.615 * eng, (p1[0] - c[0]) * 0.375 * eng; A = np.radians(np.linspace(228.0, 228.0 + 255.0 * u, 120)); Q = [(c[0] + math.sin(a_) * rx, c[1] - math.cos(a_) * ry) for a_ in A]
            blase.fein(o, 0, 0, 1920, 1080, lambda d, P_: d.line([P_(*q) for q in Q], fill=(*ROT, int(235 * ka)), width=int(9 * P_.k), joint="curve"), ss=2)
        o.plate((-10, 790, 1930, 1090), 0.80 * ka, border=(10, 15, 25), radius=0); zitat(o, t, Z2, 960, 925, 48, TEXT, ka, zeile=1.36)
        o.text((960, 1026), "ARMY ORDER · CROWN PRINCE RUPPRECHT OF BAVARIA · LATE OCTOBER 1914", "Inter-Medium.otf", 19, TEXT_DIM, ka * ramp(t, 325.6, 326.2), "m", 2.5, shadow=False)

    def ende(self):
        """Das erste Bild der Kartenszene h_lage (346,4 s): darauf blendet die Szene weich ueber."""
        if self._ende is None: self._ende = np.asarray(self.H.frame(0.0), np.float32).copy()
        return self._ende

    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0                                                           # Lageplan in der Ecke; weg waehrend der Europakarte und wenn das Blatt rechts oben steht
        a_ = ramp(ta, 306.8, 307.6) * (1 - ramp(ta, 314.0, 314.8)) + ramp(ta, 333.2, 334.0) * (1 - ramp(ta, 338.8, 339.6))
        if drei.LOOK: return lageplan.nah(im, "lille", a_, ta, "ro", unter="LATE OCTOBER 1914")                    # Runde 12 (Nutzer 5:12): statt Belgien/Deutschland die nahe Karte um Lille mit Front, Ypern, Menin, Armentieres
        return lageplan.drauf(im, "lille", a_, ta, "ro", unter="LATE OCTOBER 1914")
    def _frame(self, t):
        t = t + self.A0; R, B = self.R, self.B; ueb = ramp(t, 345.9, 346.38)
        if ueb > 0: self.ende()
        ka = ramp(t, 324.9, 325.6) * (1 - ramp(t, 332.2, 332.9)); teil2 = t >= 328.8; cam = (self.k2 if teil2 else self.k1).cam(t); rot = ease(ramp(t, 344.0, 345.7))
        if ka < 0.999: B.bild(cam, t, rot, 1.0, fog=0.0010, hell=1.0 + 0.9 * float(np.clip((cam.eye[2] - 3.0) / 20.0, 0.0, 1.0)), luecke=teil2)
        else: R.lights = []; R.begin(cam, fog=0.0)
        o = Overlay(cam); wz = B.wenzl
        if not teil2:
            # ---- 305,8–311 der Platz
            KG.tafel(o, "LILLE · LATE OCTOBER 1914", "THE THIRD NIGHT" if t < 308.4 else "THE THIRD NIGHT · 1 A.M.", auf(t, 306.3, 311.0), breite=520)
            KG.schild(o, (BF.MITTE[0] + 30.0, -45.0, 2.0), "16TH BAVARIAN RESERVE INFANTRY", auf(t, 306.7, 309.2), 60, -110, 24, TEXT, sub="ABOUT 3,000 MEN · THREE BATTALIONS")
            KG.schild(o, (wz[0] - 0.02, wz[1] - 0.2, 1.12), "WENZL", auf(t, 310.3, 313.4), -130, -30, 28, AMBER)
            # ---- 311,3–320 der Befehl wird verlesen
            KG.tafel(o, "AN ARMY ORDER", "READ OUT BY LANTERN LIGHT" if t < 315.7 else "FROM CROWN PRINCE RUPPRECHT OF BAVARIA · 6TH ARMY", auf(t, 312.8, 319.9), breite=640)
            KG.schild(o, (wz[0] - 0.02, wz[1] - 0.2, 1.12), "WENZL", auf(t, 317.6, 320.0, 0.5), -90, -120, 24, AMBER)
            # ---- 320,2–324,7 „we now have the good fortune …“
            a = auf(t, 319.9, 325.3, 0.4)
            if a > 0: yb = 838.0 + 69.0 * ease(ramp(t, 321.65, 322.05)) + 63.0 * ease(ramp(t, 322.7, 323.1)); o.plate((110, 722, 1090, yb), 0.82 * a); zitat(o, t, Z1, 600, 852, 52, TEXT, a)      # der Kasten waechst mit den Zeilen
        else:
            # ---- 334,9 „take revenge“ · 338,2 „at them“
            for (txt, t0, t1, gr, y) in (("TAKE REVENGE", 334.9, 337.8, 96, 800), ("AT THEM", 338.2, 340.5, 128, 780)):
                a = ramp(t, t0 - 0.05, t0 + 0.15) * (1 - ramp(t, t1 - 0.4, t1))
                if a > 0: k = 1.0 + 0.08 * (1 - ramp(t, t0, t0 + 0.35)); o.plate((960 - 500, y - 36, 960 + 500, y + gr * 1.35 + 16), 0.66 * a, border=(120, 40, 34)); o.text((960, y), txt, "Inter-Bold.otf", gr * k, RED, a, "m", 6.0)
            # ---- 339,9–346,4 eine Meinung in der Zeitung -> ein Befehl; das Feindbild-Zeichen
            za = auf(t, 340.6, 346.9, 0.6)
            if za > 0:
                b = ramp(t, 343.9, 344.6); x0, y0 = 1380.0, 150.0; blase.einsetzen(o, self.zeitung, x0, y0, za * (1 - b)); blase.einsetzen(o, self.befehl, x0, y0, za * b)
                a = za * auf(t, 341.2, 344.1, 0.3); o.plate((1385, 660, 1775, 730), a); o.text((1580, 673), "AN OPINION", "Inter-Bold.otf", 36, TEXT, a, "m", 5.0, shadow=False)
                a = za * ramp(t, 344.5, 344.9); o.plate((1385, 660, 1775, 730), a, border=ROT); o.text((1580, 673), "AN ORDER", "Inter-Bold.otf", 36, RED, a, "m", 5.0, shadow=False)
            fa = ramp(t, 340.4, 341.0)
            if fa > 0:
                st = 4 if t < 344.6 else 5; feind(o, st, max(0.0, 1 - (t - 344.6) / 0.7) if st == 5 else 0.0, fa); o.text((132, 226), "OPINION" if st == 4 else "ORDER", "Inter-Bold.otf", 20, TEXT_DIM if st == 4 else RED, fa, "m", 3.0)
        if ka > 0: self.ringkarte(o, t, ka)
        im = R.end(o.im if o.used else None, bloom=0.8, thr=0.95, vig=0.45, fade=ramp(t, self.A0, self.A0 + 0.6))
        if ueb > 0: im = np.clip(np.asarray(im, np.float32) * (1.0 - ueb) + self._ende * ueb + 0.5, 0, 255).astype(np.uint8)
        return im

if __name__ == "__main__":
    drei.run(Szene())
