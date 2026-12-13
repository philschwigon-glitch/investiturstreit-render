"""Block I: Gheluvelt, 28./29. Oktober 1914 (370,8–466,6 s der Aufnahme). Machart: Vogelperspektive auf EIN Landschaftsmodell (gheluvelt.py), Nahes in Lupen.
Zeiten = Sekunden der Aufnahme (quellen/transkript.srt, wortzeiten-178-614s.json). ta = t + A0. Einstellungen (weich ueberblendet):
  370,8–379,1  Vortag: Anflug von hoch ueber Geluveld auf den Rastplatz; das Flugzeug (372,4), Schuesse (374,5), Lupe: die Schuetzen; Lupe: Eisernes Kreuz (377,0)
  379,1–384,6  Abend: die Feldkueche auf dem falschen Weg (Lupe), kleine Feuer, Lupe: das leere Kochgeschirr
  384,6–394,6  Nachtmarsch auf der Allee nach Westen, brennende Doerfer am Horizont (388,4), Lupe: Graeber mit Helmen (390,5)
  394,6–419,7  Morgen im Nebel hinter dem Huegel (396,0), Lupe: Wenzl und der Kompaniefuehrer (401,7–409); der Satz als rote Linie ueber das Modell (409,2–417,2), „Hurrah“
  419,7–427,4  das Geruecht: Lupe Postkartenschreiber, Karte mit dem Satz (423,5); sie stehen auf (426,1)
  427,4–438,6  der Angriff von vorn: Wellen in der Mulde, Feuer aus Muehle und Tabakfeld (rot), Lupen: Maschinengewehr in der Muehle (430,4), Briten im Tabakfeld (433,0)
  438,6–454,3  von hinten: Linien mit Pickelhauben (441,7); Doppellupe runde graue Muetze (446,3) gegen Pickelhaube (449,3); Schuesse in den Ruecken (451,8)
  454,3–466,6  Abend: 349, das stille Feld, Sanitaeter mit Laternen, Lupe: einer kniet bei einem Gefallenen
ANNAHMEN siehe Kopf von gheluvelt.py. Die Postkarte zeigt den Satz englisch (wie alle Tafeln); der Wortlaut des Geruechts ist aus einem Brief ueberliefert."""
import math
import numpy as np
from PIL import Image
import drei, gemein as KG, gheluvelt as GH
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED

def auf(t, a, b, d=0.4): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
SCHNITT = ((379.1, 0.4), (384.6, 0.45), (394.6, 0.5), (419.7, 0.4), (427.4, 0.35), (438.6, 0.35), (454.3, 0.6))                # Mitte, halbe Dauer der Ueberblendung
FG_T = KG.FELDGRAU_T; KH_T = KG.KHAKI_T; PAPIER = (226, 216, 186); TINTE = (52, 44, 40)

def karte(o, a, strich=0.0):
    """Feldpostkarte mit dem Geruecht; strich 0..1 = rot durchgestrichen (428,3: „are not out of ammunition“)."""
    if a <= 0.004: return
    x0, y0 = 1190, 640; o.plate((x0, y0, x0 + 560, y0 + 300), a, fill=PAPIER, border=(150, 138, 108), radius=4); o.text((x0 + 26, y0 + 18), "FELDPOSTKARTE", "Inter-Medium.otf", 19, (120, 104, 84), a, "l", 3.0, shadow=False)
    o.line([(x0 + 26, y0 + 54), (x0 + 534, y0 + 54)], (150, 138, 108), 1.5, a); o.plate((x0 + 470, y0 + 12, x0 + 534, y0 + 46), a * 0.8, fill=(206, 196, 166), border=(150, 138, 108), radius=2)
    o.text((x0 + 34, y0 + 92), "“The English are", "Inter-Medium.otf", 40, TINTE, a, "l", 0.0, shadow=False); o.text((x0 + 34, y0 + 150), "out of ammunition.”", "Inter-Medium.otf", 40, TINTE, a, "l", 0.0, shadow=False)
    o.text((x0 + 34, y0 + 238), "A RUMOUR, WRITTEN HOME BEFORE THE ATTACK", "Inter-Medium.otf", 17, (120, 104, 84), a, "l", 1.0, shadow=False)
    if strich > 0.004:
        for (yy, x1) in ((y0 + 118, x0 + 360), (y0 + 176, x0 + 430)): o.line([(x0 + 28, yy), (x0 + 28 + (x1 - x0 - 28) * min(1.0, strich * 1.0), yy)], RED, 5.0, a)

class Szene:
    name = "i_gheluvelt"; A0 = 370.8; DUR = 95.8; out = "i_gheluvelt.mp4"
    def __init__(self):
        self.R = drei.Renderer(); self.G = GH.Gheluvelt(self.R)
    # ------------------------------------------------------------------------------------------------ Hilfen
    def lbild(self, lc, ta, art, **kw):
        R, G = self.R, self.G; G.licht("nebel" if art == "angriff" else art, kw.pop("hell", 1.0))
        if art == "tag": G.schatten(tuple(lc.target), 70.0)
        G.bild(lc, ta, art, **kw); a = R.end(None, bloom=0.4, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
    def welt(self, cam, ta, art, o_fn, lupen=(), hell=1.0, bloom=0.45, **kw):
        """Ein fertiges Bild: erst die Lupen (eigene Kameras), dann das Hauptbild, dann die gezeichnete Ebene.
        lupen = [(Kamera, kw fuer G.bild, Anker (Weltpunkt), Mitte, r, Titel, Unter, Seite, ein, Farbe)]."""
        R, G = self.R, self.G; LB = [(self.lbild(l[0], ta, art, **dict(dict(hell=hell), **l[1])), l) for l in lupen if l[8] > 0.004]
        G.licht("nebel" if art == "angriff" else art, hell)
        if art == "tag": G.schatten(tuple(cam.target), max(260.0, cam.dist * 1.4))
        G.bild(cam, ta, art, **kw); o = Overlay(cam)
        for (b, l) in LB:
            an = cam.px(l[2]); KG.lupe(o, b, l[3], l[4], anker=None if an is None else (an[0], an[1]), titel=l[5], unter=l[6], seite=l[7], ein=l[8], col=l[9])
        o_fn(o, cam); return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=0.3, fade=1.0)
    # ------------------------------------------------------------------------------------------------ Einstellungen
    def s_tag(self, t):
        G = self.G; sx, sy_, _ = G.MO["schuss"]; cam = KG.fahrt([(370.8, (240.0, 60.0, 0.0, 1650.0, 0.0, 58.0, 38.0)), (374.3, (sx + 14.0, sy_ + 14.0, 3.0, 300.0, -22.0, 41.0, 36.0)), (379.8, (sx + 8.0, sy_ + 10.0, 3.0, 250.0, -30.0, 39.0, 36.0))], t)
        fx, fy, fz, fw = G.flug(t); lp = []
        lp.append((KG.lupencam((sx, sy_, GH.hz(sx, sy_)), 118.0, 9.0, 7.8, 1.30, 30.0), dict(moment="schuss", aus=G.MO["schuss"], fog=0.0002), (sx, sy_, GH.hz(sx, sy_) + 1.2), (1500, 690), 226, "16TH BAVARIAN RESERVE INFANTRY", "RIFLES AT THE SKY", "l", auf(t, 373.5, 378.9, 0.6), None))
        lp.append((Cam((fx, fy, fz + 0.6), 25.0, math.degrees(math.atan2(-0.80, -0.60)) + 70.0, -62.0, 32.0), dict(fog=0.0), (fx, fy, fz), (390, 830), 170, "IRON CROSS", "“IT'S A GERMAN ONE”", "r", auf(t, 376.5, 379.3, 0.5), FG_T))
        def ov(o, cam):
            KG.schild(o, G.dorf, "GHELUVELT", auf(t, 370.9, 373.0, 0.3), dx=70, dy=-70, sub="ON THE MENIN ROAD · EAST OF YPRES"); KG.tafel(o, "28 OCTOBER 1914", "THE DAY BEFORE THE FIGHT", auf(t, 371.6, 376.0))
        return self.welt(cam, t, "tag", ov, lp, fog=0.00034 * min(1.0, 420.0 / cam.dist))
    def s_abend(self, t):
        G = self.G; u = ramp(t, 378.6, 385.1); kx, ky, kz, kw_, ks = G.kueche(t); hx, hy, _ = G.MO["hunger"]; cam = Cam((912.0, -64.0, 2.0), 292.0 - 14.0 * u, -34.0 + 5.0 * u, 39.0, 36.0)
        lp = [(KG.lupencam((kx + 1.2 * math.cos(kw_), ky + 1.2 * math.sin(kw_), kz), 90.0 - math.degrees(kw_) + 128.0, 7.0, 11.5, 1.45, 30.0), dict(moment="kueche", fog=0.0003), (kx, ky, kz + 1.5), (1490, 400), 228, "FIELD KITCHEN", "ON THE WRONG ROAD", "l", auf(t, 379.4, 382.6, 0.6), None),
              (KG.lupencam((hx, hy, GH.hz(hx, hy)), 205.0, 14.0, 5.0, 0.55, 30.0), dict(moment="hunger", aus=G.MO["hunger"], fog=0.0003, lichtk=0.35), (hx, hy, GH.hz(hx, hy) + 0.6), (410, 330), 196, "NO SUPPER", "EMPTY MESS TINS", "r", auf(t, 381.6, 384.9, 0.6), None)]
        return self.welt(cam, t, "abend", lambda o, cam: None, lp, bloom=0.6)
    def s_nacht(self, t):
        G = self.G; cam = KG.fahrt([(384.0, (578.0, -62.0, 3.0, 205.0, 283.0, 21.0, 36.0)), (389.4, (562.0, -62.0, 12.0, 215.0, 279.5, 13.0, 36.0)), (395.2, (548.0, -62.0, 3.0, 160.0, 281.0, 23.0, 36.0))], t); gp = G.MO["graeber"]; gz = GH.hz(gp[0], gp[1])
        lp = [(KG.lupencam((gp[0], gp[1], gz), -14.0, 14.0, 6.6, 0.55, 30.0), dict(fog=0.0004, lichtk=0.4), (gp[0], gp[1], gz + 1.0), (1490, 370), 232, "FRESH GRAVES", "A HELMET ON EACH", "l", auf(t, 390.4, 394.5, 0.6), None)]
        def ov(o, cam):
            KG.tafel(o, "NIGHT MARCH", "FOUR HOURS IN THE DARK", auf(t, 385.2, 388.3)); b = GH.BRAND[0]; KG.schild(o, (b[0], b[1], GH.hz(*b) + 40.0), "BURNING VILLAGES", auf(t, 388.5, 390.6), dx=90, dy=-46, size=26, fill=RED)
        return self.welt(cam, t, "nacht", ov, lp, bloom=0.8)
    K_NEBEL = [(394.0, (379.0, -6.0, 9.0, 62.0, 290.0, 27.0, 36.0)), (401.5, (376.0, -8.0, 9.0, 50.0, 286.0, 27.0, 36.0)), (407.6, (374.0, -8.0, 9.0, 46.0, 283.0, 28.0, 36.0)), (411.2, (250.0, 0.0, 5.0, 420.0, 280.0, 38.0, 36.0)),
               (415.0, (20.0, 0.0, 0.0, 520.0, 276.0, 42.0, 36.0)), (417.6, (-150.0, 10.0, 5.0, 500.0, 274.0, 40.0, 36.0)), (420.2, (-172.0, 10.0, 5.0, 488.0, 274.0, 40.0, 36.0))]
    def s_nebel(self, t):
        G = self.G; cam = KG.fahrt(self.K_NEBEL, t); hell = 0.78 + 0.22 * ramp(t, 394.6, 404.0); kl = ease(ramp(t, 408.2, 410.4)); neb = 1.0 - 0.93 * kl; fk = 0.75 - 0.69 * kl; hell = hell + (1.0 - hell) * kl; weg = float(np.interp(t, [409.8, 411.9, 414.6, 417.0], [0.0, 0.10, 0.46, 1.0])); w = G.wenzl
        lp = [(KG.lupencam((372.3, -8.05, w[2]), 40.0, 12.0, 7.3, 0.66, 30.0), dict(moment="befehl", nebel=0.3, fog=0.012, hell=1.25), (w[0], w[1], w[2] + 0.5), (1490, 350), 238, "JOSEF WENZL", "HIS COMPANY · THE ORDER", "l", auf(t, 401.8, 408.6, 0.6), None)]
        def ov(o, cam):
            KG.tafel(o, "29 OCTOBER 1914", "AROUND 6 A.M.", auf(t, 394.9, 397.5)); KG.tafel(o, "FOG", "VISIBILITY UNDER 40 M", auf(t, 397.8, 401.5))
            KG.schild(o, GH.p3(330.0, -4.0, 3.0), "THE HILL", auf(t, 409.6, 413.2), dx=70, dy=-70, size=26); KG.schild(o, GH.p3(70.0, 2.0, 3.0), "THE HOLLOW", auf(t, 412.2, 415.8), dx=80, dy=-60, size=26, sub="HEDGES · FARMYARDS")
            KG.schild(o, GH.p3(-150.0, 4.0, 3.0), "THE SLOPE", auf(t, 414.9, 417.6), dx=80, dy=-50, size=26); KG.schild(o, G.dorf, "GHELUVELT", auf(t, 416.4, 419.6), dx=-70, dy=-80, size=28, fill=RED)
            KG.tafel(o, "“HURRAH!”", "THE ORDER · ONE SENTENCE", auf(t, 417.3, 419.6), farbe=RED)
        return self.welt(cam, t, "nebel", ov, lp, hell=hell, nebel=neb, fog=fk / cam.dist, moment="befehl", weg=weg if weg > 0 else None)
    def s_geruecht(self, t):
        G = self.G; u = ramp(t, 419.3, 427.8); v = ease(ramp(t, 425.8, 427.8)); cam = Cam((378.0 - 26.0 * v, 16.0, 9.0), 48.0 - 3.0 * u + 24.0 * v, 292.0 - 4.0 * u, 28.0, 36.0); s = G.schreiber
        lp = [(KG.lupencam((s[0] - 0.1, s[1] - 0.4, s[2]), 150.0, 12.0, 4.4, 0.50, 30.0), dict(moment="karte", aus=G.MO["karte"], nebel=0.3, fog=0.012, hell=1.25), (s[0], s[1], s[2] + 0.5), (430, 350), 214, "A FIELD POSTCARD", "BEHIND THE HILL · WAITING", "r", auf(t, 421.5, 425.8, 0.6), None)]
        return self.welt(cam, t, "nebel", lambda o, cam: karte(o, ramp(t, 423.4, 424.0)), lp, hell=1.0, nebel=1.0, fog=0.75 / cam.dist, moment="karte", aus=G.MO["karte"])
    def s_angriff(self, t):
        G = self.G; cam = KG.fahrt([(426.8, (214.0, 6.0, 5.0, 74.0, 247.0, 25.0, 36.0)), (439.2, (180.0, 0.0, 3.0, 66.0, 252.0, 24.0, 36.0))], t); lk = np.mean(G.luken, 0); tb = G.MO["tabak"]; tz = GH.hz(tb[0], tb[1])
        lp = [(Cam((G.muehle[0], G.muehle[1], G.muehle[2] - 0.5), 30.0, 296.0, 2.0, 30.0), dict(moment="muehle", nebel=1.0, fog=0.012, hell=1.1), tuple(lk), (400, 400), 262, "GELUVELD WINDMILL", "MACHINE GUNS", "r", auf(t, 430.4, 433.5, 0.6), RED),
              (KG.lupencam((tb[0] + 0.3, tb[1], tz), 236.0, 11.0, 5.4, 0.40, 30.0), dict(moment="tabak", aus=tb, nebel=0.0, fog=0.004, hell=1.3), (tb[0], tb[1], tz + 0.4), (1500, 420), 226, "TOBACCO FIELD", "BRITISH REGULARS", "l", auf(t, 433.1, 438.5, 0.6), KH_T)]
        def ov(o, cam): karte(o, 1.0 - ramp(t, 430.0, 430.5), ramp(t, 428.3, 428.9))
        return self.welt(cam, t, "angriff", ov, lp, hell=1.0, nebel=1.0, fog=0.0030)
    def s_hinten(self, t):
        G = self.G; cam = KG.fahrt([(438.0, (420.0, 18.0, 6.0, 60.0, 282.0, 22.0, 36.0)), (446.0, (398.0, 18.0, 7.0, 58.0, 284.0, 22.0, 36.0)), (451.5, (388.0, 18.0, 8.0, 58.0, 286.0, 22.0, 36.0)), (455.0, (386.0, 18.0, 8.0, 58.0, 287.0, 22.0, 36.0))], t); m = G.MO["muetzen"]; p = G.MO["pickel"]; mz = GH.hz(m[0], m[1])
        px_ = p[0] + max(0.0, 451.35 - t) * 3.4; pz = GH.hz(px_, p[1]); aus = (m, (px_, p[1], p[2])); xl = min(446.0, 444.0 - 3.4 * (t - 438.6))
        lp = [(KG.lupencam((m[0] - 0.2, m[1], mz), 246.0, 24.0, 4.8, 1.15, 33.0), dict(moment=("muetzen", "pickel"), aus=aus, nebel=0.4, fog=0.035, hell=1.15), (m[0], m[1], mz + 1.0), (400, 340), 236, "ROUND GREY CAPS", "WHAT THEY SEE IN THE FOG", "r", auf(t, 446.2, 454.2, 0.6), None),
              (KG.lupencam((px_, p[1], pz), 68.0, 7.0, 5.8, 1.30, 30.0), dict(moment=("muetzen", "pickel"), aus=aus, nebel=0.4, fog=0.012, hell=1.2), (px_, p[1], pz + 1.2), (1500, 680), 236, "SPIKED HELMETS", "OTHER GERMAN TROOPS", "l", auf(t, 449.2, 454.2, 0.6), FG_T)]
        def ov(o, cam):
            KG.schild(o, GH.p3(xl, 40.0, 2.0), "WÜRTTEMBERGERS · SAXONS", auf(t, 441.6, 446.0), dx=-330, dy=-70, size=26, fill=FG_T, sub="COMING UP FROM BEHIND"); KG.tafel(o, "FRIENDLY FIRE", "29 OCTOBER 1914 · GHELUVELT", auf(t, 452.0, 454.6), farbe=RED)
        return self.welt(cam, t, "angriff", ov, lp, hell=1.0, nebel=1.0, fog=0.32 / cam.dist, moment=("muetzen", "pickel"), aus=aus)
    def s_danach(self, t):
        G = self.G; cam = KG.fahrt([(453.4, (334.0, 6.0, 9.0, 72.0, 284.0, 28.0, 36.0)), (467.0, (337.0, 6.0, 9.0, 54.0, 289.0, 26.0, 36.0))], t); s = G.MO["sani"]; sz = GH.hz(s[0], s[1])
        lp = [(KG.lupencam((s[0] + 0.1, s[1] + 0.2, sz), 14.0, 14.0, 5.0, 0.50, 30.0), dict(moment="sani", aus=s, nebel=0.0, fog=0.004, lichtk=0.45), (s[0], s[1], sz + 0.5), (1490, 380), 232, "STRETCHER-BEARERS", "THE EVENING AFTER", "l", auf(t, 459.6, 466.0, 0.6), None)]
        def ov(o, cam):
            a = auf(t, 454.9, 459.4, 0.5); o.text((960, 150), "349", "Inter-Bold.otf", 170, TEXT, a, "m", 4.0); o.text((960, 345), "DEAD BY EVENING · 16TH BAVARIAN RESERVE INFANTRY REGIMENT", "Inter-Medium.otf", 24, TEXT_DIM, a, "m", 2.0)
        return self.welt(cam, t, "danach", ov, lp, nebel=0.5, fog=0.10 / cam.dist, bloom=0.6, moment="sani", aus=s)
    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        t = t + self.A0; S = (self.s_tag, self.s_abend, self.s_nacht, self.s_nebel, self.s_geruecht, self.s_angriff, self.s_hinten, self.s_danach); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d:
                w = ease((t - (m - d)) / (2 * d)); A = S[k](t).astype(np.float32); B = S[k + 1](t).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[sum(t >= m for m, _ in SCHNITT)](t)
        f = (0.80 + 0.20 * ramp(t, self.A0, self.A0 + 0.2)) * (1.0 - ramp(t, self.A0 + self.DUR - 0.3, self.A0 + self.DUR))
        if f < 0.999: a = (a.astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
