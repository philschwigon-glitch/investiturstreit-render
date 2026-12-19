"""Block I: Gheluvelt, 28./29. Oktober 1914 (372,4–468,2 s der Aufnahme; neue Sprecherdatei = alte Zeiten + 1,6 s). Zeiten = Sekunden der Aufnahme, ta = t + A0.
Machart: EINE Welt (gheluvelt.py), die Kamera meist auf Wenzls Augenhoehe (ausgearbeitete Figuren: i_nah.py), dazwischen einmal hinauf ueber die Nebeldecke.
Lange ruhige Einstellungen, weich ueberblendet nur bei Zeit- oder Ortswechsel (BLENDEN):
  A  372,4–380,9  28.10., Tag: aus der ruhenden Schlusskarte von h_lage weich eingeblendet (372,4–373,7); Kran hinab zu Wenzls Gruppe, Schwenk mit dem Flugzeug; sie schiessen (376,1), der Unteroffizier winkt ab (378,6)
  B  380,9–387,0  Abend am Feuer: Wenzl dreht das leere Kochgeschirr um; hinten faehrt die Feldkueche mit ihrer Laterne den falschen Weg davon; das Licht geht in die Nacht ueber
  C1 387,0–392,0  Nachtmarsch, Kamera geht hinter Wenzl mit; brennende Doerfer und fernes Flackern am Horizont
  C2 392,0–397,5  an den frischen Graebern: tiefe Kamera hinter den Helmen, die Kolonne zieht vorbei, Wenzl schaut herueber
  D  397,5–431,8  29.10. gegen 6 Uhr, Nebel: Fahrt die Gasse entlang zu Wenzl und dem Kompaniefuehrer (405,7 der Satz) – hinauf durch die Nebeldecke (409,7–415,4), der Satz als rote
                  Linie (413,3–420) – hinab zum Postkartenschreiber (418,7–424,9) – 427,7 sie stehen auf und laufen in den Nebel; vorn beginnt es zu flackern
  F  431,8–440,4  britische Linie im Tabakfeld von hinten: die Muehle als Schemen mit flackernden Luken, Schwenk die Schuetzen entlang in den Nebel, aus dem die Bayern kommen
  G1 440,4–450,9  hinter den Linien mit Pickelhauben: mitgehen, Halt (446,3), langsam zwischen ihnen vor; Lupen: runde graue Muetze / Pickelhaube
  G2 450,9–456,3  Gegenschuss bei den Bayern: Wenzl im Anschlag, hinter ihm im Dunst die Pickelhauben; 453,4 Feuer von hinten
  H  456,3–468,2  Abend: Wenzl sitzt barhaeuptig, die Muetze in den Haenden; 349; das Feindzeichen wandert auf die Muetze; Abblende ins Dunkle
ANNAHMEN siehe Kopf von gheluvelt.py und i_nah.py. Die Postkarte zeigt den Satz englisch (wie alle Tafeln); der Wortlaut des Geruechts ist aus einem Brief ueberliefert.
RUNDE 12 (Rueckmeldung Teil 2): kleine Lagekarten aus lagekarte.py statt lageplan.nah – 374–410 geographisch (Rastplatz -> Nachtmarsch -> hinter dem Huegel,
Pfeil nach Gheluvelt), 432–463 Gefechtsplan im Modell (Briten im Tabakfeld, MG an der Muehle, das Regiment, Wenzl, ab 440 Wuerttemberger/Sachsen von hinten, ab 453
roter Beschuss von hinten, abends Kreuze und 349). ANNAHMEN: Lage der britischen Linie und Rastplatz nur sinngemaess; Truppenzeichen schematisch.
Tafel „ABOUT 3,000 MEN“ (anteil): die Gesamtstaerke am 29.10. ist NICHT belegt (recherche-regiment-okt1914.md: UNKLAR) – es ist die Zahl des Sprechers (474,8).
Gefallene/Stuerze ueberall aus tote.py (schlaff, nie im Anschlag); 40 Bayern laufen naeher an das Tabakfeld heran und fallen dort (1:06 „Briten treffen“).
Strasse bei den Graebern (391–394): Wegkapellchen, Granattrichter, Telegrafenmasten, Karren im Graben, liegen gelassene Tornister – Sinnbild, Orte gesetzt.
RUNDE 15: Gefechtsplan (432–463) mit je einem Punkt pro Mann des Modells (Bernstein Bayern, Rot Briten, Feldgrau-Blau Wuerttemberger/Sachsen, grau Gefallene), Legende oben in der
Karte statt Beschriftungen; britische Linie in den Karten rot und bis in den Kartenrand verlaengert (ANNAHME zum Verlauf bei BRIT_L).
RUNDE 16 (Leiter, Durchsicht R15): (a) Gefechtsplan 432–463: Truppen als Kompanieblöcke aus Punkten mit Luecken statt Baendern (_gv_bloecke); Briten rot, Deutsche feldgrau
(Bayern hell, Wuerttemberger/Sachsen blaugrau), Wenzl Bernsteinring, Legende wie bisher. DARSTELLUNG/ANNAHME: ein Punkt = Stellvertreter fuer 3–8 Maenner des Modells,
Blockteilung sinnbildlich (keine belegte Kompaniegliederung), Staerken/Verluste unveraendert die des Modells. (b) 409–420 (Blick ueber die Nebeldecke): Strohmieten, Ruebenmieten,
ein stehen gelassener Bauernkarren, alte Trichter zwischen Huegel und Mulde; drei brennende Hoefe in der Mulde (Rauch durch die Nebeldecke, warmer Schein darunter)
(gheluvelt._r16, ANNAHMEN dort; Kraehen ausprobiert und verworfen: wirkten als Puenktchen-Unruhe). Marschkolonne/Fuhrwerk auf der Strasse NICHT: westlich des Huegels lag vor dem Angriff Niemandsland. (c) Nebel 397–440
(tiefe=): weiche dunklere Baenke nah, hellere fern, warmer Schein der brennenden Hoefe als breiter Hof, ab 427,7 Muendungsfeuer vorn nur als weicher Schein.
RUNDE 17 (Nutzer T2 1:00): Leuchtspuren im Tabakfeld-Bild (431,8–440,4) enden jetzt bei den Angreifern auf Koerperhoehe oder knapp davor im Boden
(gheluvelt._leuchtspur); MG nur noch aus der unteren Muehlenluke. Schusszeitpunkte unveraendert."""
import math
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
import drei, gemein as KG, gheluvelt as GH, i_nah
from drei import Cam, Overlay, ramp, AMBER, TEXT, RED
from gheluvelt import sm, hz, T_AUF, T_HINTEN, T_HALT, T_FEUER
from e_lechfeld import feind

def auf(t, a, b, d=0.4): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
BLENDEN = [(380.5, 381.3), (386.6, 387.4), (391.6, 392.4), (397.1, 397.9), (431.4, 432.2), (440.0, 440.8), (450.5, 451.3), (455.9, 456.7)]
def teile(t):
    for i, (a, b) in enumerate(BLENDEN):
        if t <= a: return [(i, 1.0)]
        if t < b: w = sm(a, b, t); return [(i, 1.0 - w), (i + 1, w)]
    return [(len(BLENDEN), 1.0)]
FG_T = KG.FELDGRAU_T; KH_T = KG.KHAKI_T; PAPIER = (226, 216, 186); TINTE = (52, 44, 40); DUNKEL = (10, 15, 25)

class Pfad:
    """Kameraweg aus Augpunkt-Schluesselbildern (t, x, y, Hoehe ueber Grund, Azimut, Neigung, Oeffnung): monoton interpoliert (PCHIP) – kein Ueberschwingen, weiches An- und Auslaufen."""
    def __init__(self, keys): K = np.array(keys, float); self.t0, self.t1 = K[0, 0], K[-1, 0]; self.p = PchipInterpolator(K[:, 0], K[:, 1:])
    def __call__(self, ta, dx=0.0): x, y, h, az, el, fov = self.p(min(max(ta, self.t0), self.t1)); x += dx; return (x, y, hz(x, y) + h, az, el, fov, h)
def kam(v, d=12.0): k = KG.blick(v[:3], v[3], v[4], d, v[5]); return Cam(k[:3], k[3], k[4], k[5], k[6])

def karte(o, a, strich=0.0):
    """Feldpostkarte mit dem Geruecht; strich 0..1 = rot durchgestrichen („are not out of ammunition“)."""
    if a <= 0.004: return
    x0, y0 = 1250, 690; o.plate((x0, y0, x0 + 560, y0 + 300), a, fill=PAPIER, border=(150, 138, 108), radius=4); o.text((x0 + 26, y0 + 18), "FELDPOSTKARTE", "Inter-Medium.otf", 19, (120, 104, 84), a, "l", 3.0, shadow=False)
    o.line([(x0 + 26, y0 + 54), (x0 + 534, y0 + 54)], (150, 138, 108), 1.5, a); o.plate((x0 + 470, y0 + 12, x0 + 534, y0 + 46), a * 0.8, fill=(206, 196, 166), border=(150, 138, 108), radius=2)
    o.text((x0 + 34, y0 + 92), "“The English are", "Inter-Medium.otf", 40, TINTE, a, "l", 0.0, shadow=False); o.text((x0 + 34, y0 + 150), "out of ammunition.”", "Inter-Medium.otf", 40, TINTE, a, "l", 0.0, shadow=False)
    o.text((x0 + 34, y0 + 238), "A RUMOUR, WRITTEN HOME BEFORE THE ATTACK", "Inter-Medium.otf", 17, (120, 104, 84), a, "l", 1.0, shadow=False)
    if strich > 0.004:
        for (yy, x1) in ((y0 + 118, x0 + 360), (y0 + 176, x0 + 430)): o.line([(x0 + 28, yy), (x0 + 28 + (x1 - x0 - 28) * min(1.0, strich), yy)], RED, 5.0, a)

def anteil(o, t, a):
    """Ueber der Tafel „349“: 30 Kaestchen zu je 100 Mann (etwa 3 000 – die Zahl des Sprechers, 474,8 s), 3,49 davon fuellen sich rot. Gesamtstaerke am 29.10. selbst
    NICHT belegt (quellen/recherche-regiment-okt1914.md: „3.000 Mann – UNKLAR“); darum „ABOUT“ und die Zahl des Sprechers."""
    if a <= 0.004: return
    x0, y0, n, b_, g_ = 70.0, 742.0, 30, 17.0, 4.0; w = n * (b_ + g_) + 44; o.plate((x0, y0, x0 + w, y0 + 112), 0.85 * a); u = 3.49 * sm(457.6, 459.4, t)
    o.text((x0 + 22, y0 + 14), "THE REGIMENT · ABOUT 3,000 MEN", "Inter-Bold.otf", 18, TEXT, a, "l", 1.2, shadow=False)
    for j in range(n):
        x = x0 + 22 + j * (b_ + g_); y = y0 + 48; o.plate((x, y, x + b_, y + 26), a, fill=(70, 80, 92), border=(110, 120, 132), radius=2)
        f = min(1.0, max(0.0, u - j))
        if f > 0.03: o.plate((x, y, x + max(1.0, b_ * f), y + 26), a, fill=RED, border=RED, radius=0)
    o.text((x0 + 22, y0 + 86), "1 SQUARE = 100 MEN · MORE THAN 1 IN 9 DEAD IN ONE DAY", "Inter-Medium.otf", 15, (210, 210, 200), a * ramp(t, 459.0, 459.5), "l", 1.0, shadow=False)

class Szene:
    name = "i_gheluvelt"; A0 = 372.4; DUR = 95.8; out = "i_gheluvelt.mp4"
    def __init__(self):
        self.R = drei.Renderer(); G = self.G = GH.Gheluvelt(self.R); N = self.N = i_nah.Nah(G); cx, cy, _ = G.MO["lager"]; bx, by, _ = G.MO["tabak"]; sy = GH.sy; self.kopfb = None; self._karte = None
        self.P = dict(
            A=Pfad([(372.4, cx + 5.0, cy - 15.0, 6.0, 318.0, 5.0, 44.0), (375.6, cx + 3.0, cy - 7.4, 1.8, 325.0, -7.0, 44.0), (377.4, cx + 2.8, cy - 6.9, 1.7, 340.0, -10.0, 44.0), (379.2, cx + 2.7, cy - 6.7, 1.7, 360.0, -12.0, 44.0), (381.3, cx + 2.7, cy - 6.6, 1.7, 368.0, -6.0, 44.0)]),
            B=Pfad([(380.5, cx + 2.3, cy + 2.1, 1.15, 195.0, 5.0, 40.0), (387.4, cx + 1.95, cy + 1.5, 1.0, 197.0, 5.0, 40.0)]),
            C2=Pfad([(391.6, 584.4, sy(584.4) + 11.8, 1.2, 193.0, 1.0, 32.0), (397.9, 583.2, sy(583.2) + 11.8, 1.2, 197.0, 1.0, 32.0)]),
            D=Pfad([(397.1, 389.3, 9.0, 0.85, 181.0, 3.0, 44.0), (403.0, 389.6, 1.0, 0.75, 182.0, 3.0, 44.0), (405.6, 390.3, -5.7, 0.55, 177.0, 1.0, 44.0), (409.7, 390.3, -6.5, 0.55, 178.5, 1.0, 44.0),
                    (415.4, 372.0, -6.0, 34.0, 270.0, 17.0, 44.0), (418.7, 368.0, -6.0, 35.5, 270.0, 16.0, 44.0), (424.9, 393.0, -4.0, 0.80, 179.0, 6.0, 44.0), (427.3, 393.0, -4.5, 0.80, 180.5, 6.0, 44.0),
                    (430.0, 394.6, -4.7, 1.55, 262.0, 2.0, 44.0), (432.2, 393.2, -5.1, 1.6, 266.0, 1.0, 44.0)]),
            F=Pfad([(431.4, bx - 4.2, by + 8.4, 1.15, 172.0, 2.0, 44.0), (434.2, bx - 4.3, by + 7.3, 1.15, 170.0, 2.0, 44.0), (439.2, bx - 4.6, by + 6.2, 1.15, 127.0, 1.0, 44.0), (440.8, bx - 4.6, by + 6.1, 1.15, 125.0, 1.0, 44.0)]),
            G1=Pfad([(440.0, 386.6, -6.1, 1.6, 270.0, 2.0, 44.0), (446.8, 386.6, -6.1, 1.6, 270.0, 2.0, 44.0), (451.3, 380.2, -5.6, 1.62, 266.0, 2.0, 44.0)]),
            G2=Pfad([(450.5, 356.1, -7.8, 0.60, 95.0, -3.0, 44.0), (456.7, 357.2, -8.25, 0.60, 97.5, -3.0, 44.0)]),
            H=Pfad([(455.9, 355.3, 16.2, 1.0, 236.0, 5.0, 40.0), (468.2, 353.85, 15.2, 0.80, 237.5, 5.0, 40.0)]))
    # ------------------------------------------------------------------------------------------------ Hilfen
    def fertig(self, o, bloom=0.5, vig=0.35): return self.R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=1.0)
    def kopfbilder(self):
        """Zwei Kopfbilder fuer die Lupen (einmal gerendert): runde graue Muetze des R.I.R. 16 – Pickelhaube mit Ueberzug."""
        if self.kopfb is None:
            R, G = self.R, self.G; self.kopfb = []
            for kopf, art in (("muetze", 72), ("pickel", 81)):
                f = GH.nah(kopf, art, bart="schnauz" if kopf == "pickel" else None, rucksack=False); m = R.mesh(f); G.licht("weiss", 1.0); c = Cam((2000.0, 2000.0, 501.60), 1.55, 55.0, 4.0, 30.0); R.lights = []; R.begin(c, fog=0.0)
                R.draw(m, GH.I.place(2000.0, 2000.0, 500.0, math.radians(90.0 - 55.0 + 180.0 + 28.0))); a = R.end(None, bloom=0.2, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; self.kopfb.append(Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h]))
        return self.kopfb
    # ------------------------------------------------------------------------------------------------ Einstellungen
    def s_A(self, t):
        G, N = self.G, self.N; cx, cy, _ = G.MO["lager"]; cam = kam(self.P["A"](t)); G.licht("tag"); G.schatten((cx, cy, hz(cx, cy)), 80.0, koerper=[(cx, cy, 1.7), (cx + 1.5, cy + 1.0, 1.7), (cx - 1.0, cy + 1.7, 1.7), (cx + 0.9, cy - 1.5, 1.7), (cx - 1.9, cy - 0.6, 1.7)])
        G.bild(cam, t, "tag", nah=N.tag, aus=[G.MO["lager"]]); o = Overlay(cam); fx, fy, fz, _, _ = G.flug(t)
        KG.tafel(o, "28 OCTOBER 1914", "THE DAY BEFORE THE FIGHT", auf(t, 373.1, 377.8)); KG.schild(o, tuple(N_wz(cx, cy)), "WENZL", auf(t, 374.6, 377.0, 0.3), dx=-150, dy=-40, size=24, fill=AMBER)
        KG.schild(o, (fx, fy, fz), "IRON CROSS", auf(t, 378.7, 380.9, 0.3), dx=-90, dy=70, size=26, sub="A GERMAN AIRCRAFT", fill=FG_T)
        return self.fertig(o, 0.45)
    def s_B(self, t):
        G, N = self.G, self.N; cam = kam(self.P["B"](t)); w = sm(384.2, 387.4, t); G.licht("abend", zu="nacht", w=w); G.schatten(None); kx, ky, kz = G.kueche(t)[:3]
        G.bild(cam, t, "abend", nah=N.abend, aus=[G.MO["lager"]], glut=1.0 - 0.55 * w, front=0.5 * w, fog=0.0012); o = Overlay(cam)
        KG.schild(o, (kx, ky, kz + 2.6), "FIELD KITCHEN", auf(t, 381.3, 384.4, 0.3), dx=80, dy=-110, size=26, sub="ON THE WRONG ROAD"); return self.fertig(o, 0.7)
    def s_C1(self, t):
        G, N = self.G, self.N; x, y, z, w = G.kol_ort(t, 31, 5.4, ds=3.5); az = 90.0 - math.degrees(w) - 11.0; cam = kam((x, y, z + 5.6, az, 15.0, 44.0), 16.0); G.licht("nacht"); G.schatten(None)   # Runde 10 (Nutzer, Block 2 0:17: Marsch von hinten „passt gar nicht“): hoeher und weiter zurueck – die Kolonne als Ganzes, die Strasse voraus. Runde 12: licht/schatten standen im Kommentar (Einzelbilder brachen ab)
        G.bild(cam, t, "nacht", nah=N.marsch, front=1.0); o = Overlay(cam); KG.tafel(o, "NIGHT MARCH", "FOUR HOURS IN THE DARK", auf(t, 387.6, 391.4)); b = GH.BRAND[0]
        for b_ in GH.BRAND:                                                                       # Runde 12: den Brand nehmen, der sichtbar links der kleinen Karte liegt
            q_ = cam.px((b_[0], b_[1], hz(*b_) + 60.0))
            if q_ is not None and 260 < q_[0] < 640 and 0 < q_[1] < 500: b = b_; break
        KG.schild(o, (b[0], b[1], hz(*b) + 60.0), "BURNING VILLAGES", auf(t, 390.0, 391.9, 0.3), dx=40, dy=110, size=24, fill=RED); return self.fertig(o, 0.8)
    def s_C2(self, t):
        G, N = self.G, self.N; cam = kam(self.P["C2"](t)); G.licht("nacht"); G.schatten(None); G.bild(cam, t, "nacht", nah=N.marsch, front=0.6); o = Overlay(cam); KG.schild(o, tuple(N.wz), "WENZL", auf(t, 393.0, 395.6, 0.3), dx=-90, dy=-150, size=22, fill=AMBER); return self.fertig(o, 0.8)
    def s_D(self, t):
        G, N = self.G, self.N; v = self.P["D"](t); cam = kam(v); h = v[6]; k = sm(3.0, 17.0, h); fd = math.exp(math.log(0.058) + (math.log(0.0011) - math.log(0.058)) * sm(2.5, 13.0, h))
        if k > 0.0: G.licht("frueh", zu="nebel", w=0.8 * k, hell=1.0 - 0.12 * k)
        else: G.licht("frueh", zu="weiss", w=0.62 * sm(425.2, 431.5, t))
        G.schatten(None); auf_ = t > T_AUF; G.bild(cam, t, "nebel", nah=N.nebel, fog=fd, dunst=1.0 - k, meer=k, weg=float(np.interp(t, [413.3, 414.3, 416.6, 418.8], [0.0, 0.16, 0.58, 1.0])) if 413.3 < t < 420.6 else None, wega=1.0 - sm(419.4, 420.5, t), front=0.0, tiefe=1.0 - k)   # Runde 16: tiefe (Staffelung, warmer Schein, Muendungsfeuer)
        o = Overlay(cam); KG.tafel(o, "29 OCTOBER 1914", "AROUND 6 A.M. · FOG · YOU CAN'T SEE 40 METRES", auf(t, 397.9, 403.0))
        KG.schild(o, tuple(N.wz), "WENZL", auf(t, 404.0, 406.4, 0.3), dx=120, dy=-120, size=22, fill=AMBER)
        for (p, s, a, b, col) in (((332.0, -8.0), "THE HILL", 413.5, 420.0, TEXT), ((150.0, 2.0), "THE HOLLOW", 414.4, 420.0, TEXT), ((-130.0, -4.0), "THE NEXT SLOPE", 416.7, 420.0, TEXT)):
            KG.schild(o, (p[0], p[1], hz(*p) + 3.0), s, auf(t, a, b, 0.35) * k, dx=90, dy=-60, size=24, fill=col, sub="HEDGES AND FARMYARDS" if s == "THE HOLLOW" else None)
        KG.schild(o, G.dorf, "GHELUVELT", auf(t, 417.7, 420.0, 0.35) * k, dx=-150, dy=-80, size=26, sub="“ONCE YOU'RE IN, SHOUT HURRAH!”" if t > 418.8 else None, subfill=RED)
        karte(o, auf(t, 423.4, 431.3), sm(428.5, 429.6, t)); return self.fertig(o, 0.5)
    def s_F(self, t):
        G, N = self.G, self.N; cam = kam(self.P["F"](t)); G.licht("frueh", zu="weiss", w=0.80); G.schatten(None); bx, by, _ = G.MO["tabak"]
        G.bild(cam, t, "brit", nah=N.brit, aus=[(bx, by, 7.4)], fog=0.0105, dunst=0.7, tiefe=0.6); o = Overlay(cam)
        KG.schild(o, G.nabe, "GELUVELD WINDMILL", auf(t, 432.2, 435.4, 0.3), dx=-170, dy=-70, size=24, fill=RED, sub="MACHINE GUNS"); p = G.briten[30]
        KG.schild(o, (p[0], p[1], hz(*p) + 0.5), "BRITISH REGULARS", auf(t, 434.8, 438.2, 0.3), dx=110, dy=-150, size=24, fill=KH_T, sub="IN A TOBACCO FIELD"); return self.fertig(o, 0.55)
    def s_G1(self, t):
        G, N = self.G, self.N; B = self.kopfbilder(); cam = kam(self.P["G1"](t, i_nah.rest(t + 0.1))); G.licht("frueh", zu="weiss", w=0.80); G.schatten(None); cxr, cyr = N.RUNDE
        G.bild(cam, t, "hinten", nah=lambda ta, c: (N.pickel(ta, c), N.runde(ta, c)), aus=[(cxr, cyr, 4.6)], fog=0.030, dunst=0.8); o = Overlay(cam); p = N.pk_ort(t, 1)
        KG.schild(o, (p[0], p[1], p[2] + 1.35), "WÜRTTEMBERGERS AND SAXONS", auf(t, 443.3, 446.6, 0.3), dx=-260, dy=-170, size=24, fill=FG_T, sub="COMING UP FROM BEHIND")
        KG.lupe(o, B[0], (1560, 300), 150, titel="ROUND GREY CAP", unter="THE 16TH BAVARIAN RESERVE", seite="l", ein=auf(t, 447.9, 450.7, 0.5)); KG.lupe(o, B[1], (1560, 300), 150, titel="SPIKED HELMET", unter="EVERY OTHER GERMAN", seite="l", ein=auf(t, 450.6, 451.4, 0.4))
        return self.fertig(o, 0.5)
    def s_G2(self, t):
        G, N = self.G, self.N; B = self.kopfbilder(); cam = kam(self.P["G2"](t)); G.licht("frueh", zu="weiss", w=0.80); G.schatten(None); cxr, cyr = N.RUNDE
        G.bild(cam, t, "hinten", nah=lambda ta, c: (N.pickel(ta, c), N.runde(ta, c)), aus=[(cxr, cyr, 4.6)], fog=0.030, dunst=0.8); o = Overlay(cam)
        KG.lupe(o, B[1], (1560, 300), 150, titel="SPIKED HELMET", unter="EVERY OTHER GERMAN", seite="l", ein=auf(t, 450.4, 453.2, 0.5)); return self.fertig(o, 0.55)
    def s_H(self, t):
        G, N = self.G, self.N; cam = kam(self.P["H"](t)); G.licht("danach", hell=0.92); G.schatten(None); x, y, wk = N.WENZL_AB; lx, ly = x + 0.75 * math.cos(wk + 1.3), y + 0.75 * math.sin(wk + 1.3)
        G.bild(cam, t, "danach", nah=N.danach, aus=[(x, y, 3.2)], front=0.9, fog=0.0045, dunst=0.35, lichter=[((lx, ly, hz(lx, ly) + 0.45), 5.0, (0.85 + 0.03 * math.sin(t * 3.1), 0.58, 0.28))]); o = Overlay(cam)
        KG.tafel(o, "349", "DEAD BY EVENING · 16TH BAVARIAN RESERVE INFANTRY REGIMENT", auf(t, 456.6, 461.0), gross=64)
        anteil(o, t, auf(t, 457.0, 461.0))                                                                        # Runde 12 (Nutzer 1:25): Gesamtzahl und Anteil der 349
        a = auf(t, 461.0, 468.3, 0.5); u = sm(464.3, 466.6, t); m = cam.px(tuple(N.muetze)); z = (132.0, 128.0) if m is None else (132.0 + (m[0] - 132.0) * u, 128.0 + (m[1] - 128.0) * u)
        feind(o, 4, 0.25 * math.exp(-max(0.0, t - 461.0) * 3.0), a, ort=z, gr=1.0 - 0.25 * u)
        if t > 467.0: o.plate((-4, -4, 1924, 1084), sm(467.1, 468.15, t), fill=DUNKEL, border=DUNKEL, radius=0)
        return self.fertig(o, 0.7)
    def anfang(self):
        """Schlussbild der Kartenszene davor (h_lage.Szene.schlusskarte); ist sie nicht ladbar, der dunkle Kartenton."""
        if self._karte is None:
            try:
                import h_lage; self._karte = np.asarray(h_lage.Szene(self.R).schlusskarte(), np.float32)
            except Exception: self._karte = np.zeros((2, 2, 3), np.float32)
        return self._karte
    def bild(self, t, k): return (self.s_A, self.s_B, self.s_C1, self.s_C2, self.s_D, self.s_F, self.s_G1, self.s_G2, self.s_H)[k](t)
    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0                                                           # Lageplan in der Ecke (Rueckmeldung: der Ort muss dem Zuschauer jederzeit klar sein)
        # Runde 9 (Nutzer): NICHT die Deutschlandkarte, sondern die Nahkarte Ypern–Lille (lageplan.nah), 374–410 s durchgehend, danach nur zeitweise (nie ueber den Lupen 447.9–453.2)
        a = auf(ta, 374.2, 410.0, 0.8) + auf(ta, 432.6, 438.8, 0.7) + auf(ta, 442.0, 447.3, 0.7) + auf(ta, 457.2, 461.0, 0.7)
        import helmbild; im = helmbild.drauf(im, auf(ta, 447.0, 453.6, 0.6), ueber="EARLIER · MUNICH, 8 OCTOBER")              # Rueckblende (Nutzer, 7:32): die Tafel aus Muenchen (c_aufbruch, 141–147 s) noch einmal, waehrend der Sprecher Muetzen und Helme nennt
        return lagekarten(im, ta, self.G)                                                                                     # Runde 12: herangezoomte Lagekarten statt lageplan.nah (siehe lagekarten)
    def _frame(self, t):
        t = t + self.A0; T = teile(t)
        if t < 373.7:                                                                                                  # Anfang: die ruhende Schlusskarte von h_lage (Ypern–Gheluvelt–Menin) blendet weich in den Rastplatz
            K = self.anfang(); a = self.bild(t, 0); w = sm(372.4, 373.7, t); K = K if K.shape == a.shape else np.zeros(a.shape, np.float32) + np.array(DUNKEL, np.float32); return np.clip(K * (1 - w) + a.astype(np.float32) * w + 0.5, 0, 255).astype(np.uint8)
        if len(T) == 1: return self.bild(t, T[0][0])
        return np.clip(sum(self.bild(t, k).astype(np.float32) * w for k, w in T) + 0.5, 0, 255).astype(np.uint8)        # weiche Ueberblendung

def N_wz(cx, cy): return (cx, cy, hz(cx, cy) + 1.25)

# ------------------------------------------------------------------------------------------------ Runde 12: herangezoomte Lagekarten (lagekarte.py)
# Nutzer (Teil 2, 0:28/1:13/1:25): nicht „von Lille“, sondern wohin es geht (kurz vor Ypern); bei Geluveld: wo die Briten, wo Wenzls Leute, wo Wuerttemberger und Sachsen
# von hinten kommen. ANNAHMEN: Rastplatz des 28.10. und Bereitstellung hinter dem Huegel nur der Richtung nach (oestlich von Geluveld an der Strasse nach Menin);
# britische Linie am 29.10. knapp oestlich des Dorfes (grob); Gefechtsplan = Modell gheluvelt.py (Huegel, Mulde, Tabakfeld, Muehle; nicht vermessen).
YP, GV, MN = (2.885, 50.851), (2.994, 50.834), (3.121, 50.796); HOOGE = (2.944, 50.846)
MENIN_ROAD = [YP, (2.915, 50.849), HOOGE, (2.968, 50.840), GV, (3.03, 50.826), (3.075, 50.812), MN]
BRIT_L = [(2.992, 50.872), (3.004, 50.852), (3.003, 50.834), (2.996, 50.815), (2.985, 50.800)]
# Runde 15 (Nutzer: die britische Linie nicht im Kartenfeld enden lassen, sondern bis in den Rand): Verlauf nach Norden und Sueden verlaengert. ANNAHME (grob, Stand Ende
# Oktober 1914, nur der Richtung nach): nach Norden von Zonnebeke ueber Poelkapelle/oestlich Langemark (dort ab ~24.10. Franzosen – es ist die alliierte Linie, hier
# unter einem Namen), nach Sueden von Zandvoorde ueber Hollebeke nach Westen auf Wytschaete und Messines zu (britische Kavallerie). Was dann noch fehlt, verlaengert
# lagekarte.py geradlinig bis in den Rand.
BRIT_L = [(2.890, 50.935), (2.925, 50.925), (2.955, 50.912), (2.975, 50.888)] + BRIT_L + [(2.974, 50.793), (2.952, 50.789), (2.928, 50.783), (2.910, 50.772), (2.899, 50.755), (2.900, 50.730)]
RAST, HINTER = (3.062, 50.818), (3.012, 50.831)
def _gv_geo(ta):
    import lagekarte as LK
    z = sm(398.0, 403.5, ta); plan = LK.Plan(((3.000 + (2.955 - 3.000) * z), 50.833 + 0.007 * z), 19.0 - 6.5 * z)
    E = [("strasse", MENIN_ROAD, "MENIN ROAD"), ("feld", [(2.872, 50.858), (2.898, 50.858), (2.900, 50.845), (2.874, 50.843)], (120, 112, 104, 150)),
         ("ort", YP, "YPRES", True, "o"), ("ort", GV, "GHELUVELT", True, "o"), ("ort", MN, "MENIN", False, "u"),
         ("linie", BRIT_L, KH_T, 1.5, "BRITISH LINE", (-4, 12))]
    if ta < 397.5: E += [("weg", [RAST, (3.04, 50.824), HINTER], sm(387.0, 396.8, ta)), ("text", (RAST[0], RAST[1] - 0.006), "REST · 28 OCT" if ta < 387.0 else "NIGHT MARCH", AMBER, 10.0, "mt")]
    else:
        E.append(("punkt", HINTER, AMBER, "16TH BAVARIAN RES.", "r"))
        E.append(("pfeil", [HINTER, (2.996, 50.8335)], AMBER, sm(406.0, 409.5, ta), 2.6, None))   # Runde 15: Bernstein (Wenzls Regiment) – Rot ist jetzt die britische Linie
        E.append(("text", ((YP[0] + GV[0]) / 2, 50.852), "8 KM TO YPRES", (210, 210, 200), 10.0, "mb"))
    return plan, E
# Runde 15 (Nutzer, Teil 2 1:11 = 443,4: „zu viel los“): jeder Mann ein kleiner Punkt, je Gruppe eine Farbe (Bernstein = Wenzls Regiment, Rot = Briten, helles
# Feldgrau-Blau = Wuerttemberger und Sachsen), Gefallene als kleine graue Punkte; kein HILL/WINDMILL/HOLLOW/TOBACCO FIELD/Truppennamen mehr in der Karte, sondern eine
# Legende unter der Karte. Die Punkte sind die Maenner des Modells (gheluvelt.py, dieselben Formeln wie Gheluvelt._gefecht) – reine Funktion der Zeit.
P_BRIT = (226, 74, 60)                                                                                              # Runde 16: P_BAY/P_WS/P_TOT neu (feldgrau) bei _gv_bloecke
def _gv_maenner(G, ta):
    """-> (Bayern lebend, gefallen, Briten, Wuerttemberger/Sachsen) als (n, 2)-Felder in Modellmetern."""
    lb, tb = [], []
    A = G.hinten; t2 = A.tup + 0.7; tm = (A.x0 - A.xh) / A.v; x = A.x0 - np.clip(np.minimum(ta, A.tf) - t2, 0, tm) * A.v; d = ta >= A.tf; P = np.stack([x, A.y], 1); lb.append(P[~d]); tb.append(P[d])
    F = G.vorn; te = np.minimum(F.tf, F.tl); x = F.x0 - F.v * np.maximum(0.0, np.minimum(ta, te) - T_AUF - 0.8 * F.h); d = ta >= F.tf; P = np.stack([x, F.y], 1); lb.append(P[~d]); tb.append(P[d])
    E = G.raus_nebel; da = ta >= E.t0; x = E.x0 - E.v * np.clip(np.minimum(ta, E.tf) - E.t0, 0.0, None); d = ta >= E.tf; P = np.stack([x, E.y], 1); lb.append(P[da & ~d]); tb.append(P[da & d])
    ws = np.zeros((0, 2))
    if ta > T_HINTEN - 3.0: Q = G.pickel; tm = (Q.x0 - Q.xh) / Q.v; ws = np.stack([Q.x0 - np.clip(ta - T_HINTEN, -3.0, tm) * Q.v, Q.y], 1)
    br = np.concatenate([G.briten, np.array([(p[0] + 2.0 * j, p[1] + 2.0 * (j % 2)) for p in G.luken[:1] for j in range(-2, 3)]).reshape(-1, 2)])   # die MG-Bedienung an der Muehle
    return np.concatenate(lb), np.concatenate(tb), br, ws
# Runde 16 (Leiter, Durchsicht R15 ~443 s: „die Formationen sehen aus wie Baender/Streifen, nicht wie Truppen“): die Karte zeigt jede Gruppe als KOMPANIEBLOECKE aus
# einzelnen Punkten mit Luecken dazwischen. Briten rot (Regel: britische Linie rot), Deutsche feldgrau (Bayern helles Feldgrau, Wuerttemberger/Sachsen blaugrau),
# Wenzl bleibt der Bernsteinring, Gefallene kleine dunkle Punkte. ANNAHMEN/DARSTELLUNG (keine neuen Zahlen): (1) ein Punkt steht fuer mehrere Maenner des Modells
# (jeder k-te Mann einer Reihe, k = 3..8 je nach Gruppe, damit die Punkte bei 0,42 px/m getrennt bleiben); lebt/faellt der Stellvertreter, so der Punkt – der Anteil der
# Gefallenen bleibt der des Modells. (2) Die Blockteilung (4–5 Bloecke je Linie, Luecken = 30 % der Blockbreite, nur quer zur Angriffsrichtung) ist Kartendarstellung
# („Kompanien“ sinnbildlich), keine belegte Gliederung; Staerken und Verluste bleiben die des Modells (Kopf von gheluvelt.py: dort als Sinnbild vermerkt).
# (3) Einreihige Linien (Wellen vorn, Briten) werden als Doppelreihe versetzt gezeichnet (+-2,5 m), damit ein Block entsteht.
P_BAY = (206, 212, 180); P_WS = (138, 172, 206); P_TOT = (112, 114, 106); P_RAND = (22, 24, 26)
def _bl(y, y0, y1, nb, f=0.70):
    """Quer zur Angriffsrichtung in nb Bloecke teilen: jeder Block wird um seine Mitte auf f gestaucht (Luecke dazwischen). Reine Darstellung."""
    b = (y1 - y0) / nb; k = np.clip(np.floor((np.asarray(y, float) - y0) / b), 0, nb - 1); c = y0 + (k + 0.5) * b; return c + (np.asarray(y, float) - c) * f
def _gv_bloecke(G, ta):
    """-> dict Gruppe -> (lebend (n, 2), gefallen (m, 2)) als Kartenpunkte in Modellmetern (nach Blockdarstellung). Gleiche Bewegungsformeln wie _gv_maenner/Gheluvelt._gefecht."""
    R = {}
    A = G.hinten; n = len(A.x0); i = np.arange(n); row, c = i // 110, i % 110; rep = (c % 8) == np.where(row % 2 == 0, 1, 5)                # 6 Glieder: jeder 8. Mann, Glieder versetzt
    t2 = A.tup + 0.7; tm = (A.x0 - A.xh) / A.v; x = A.x0 - np.clip(np.minimum(ta, A.tf) - t2, 0, tm) * A.v; y = _bl(A.y, -67.0, 67.0, 4); d = ta >= A.tf
    R["bay"] = [[np.stack([x, y], 1)[rep & ~d]], [np.stack([x, y], 1)[rep & d]]]
    F = G.vorn; n = len(F.x0); i = np.arange(n); c = i % 125; rep = (c % 4) == 1; te = np.minimum(F.tf, F.tl)
    x = F.x0 - F.v * np.maximum(0.0, np.minimum(ta, te) - T_AUF - 0.8 * F.h) + np.where((c // 4) % 2 == 0, -2.5, 2.5); y = _bl(F.y, -94.0, 95.0, 5); d = ta >= F.tf
    R["bay"][0].append(np.stack([x, y], 1)[rep & ~d]); R["bay"][1].append(np.stack([x, y], 1)[rep & d])
    E = G.raus_nebel; n = len(E.x0); rep = (np.arange(n) % 4) == 0; da = ta >= E.t0; x = E.x0 - E.v * np.clip(np.minimum(ta, E.tf) - E.t0, 0.0, None); d = ta >= E.tf
    R["bay"][0].append(np.stack([x, E.y], 1)[rep & da & ~d]); R["bay"][1].append(np.stack([x, E.y], 1)[rep & da & d])
    R["bay"] = [np.concatenate(L) for L in R["bay"]]
    R["ws"] = [np.zeros((0, 2)), np.zeros((0, 2))]
    if ta > T_HINTEN - 3.0:
        Q = G.pickel; n = len(Q.x0); c = np.arange(n) % 95; ln = np.arange(n) // 95; rep = (c % 5) == np.where(ln == 0, 1, 3); tm = (Q.x0 - Q.xh) / Q.v
        x = Q.x0 - np.clip(ta - T_HINTEN, -3.0, tm) * Q.v; R["ws"] = [np.stack([x, _bl(Q.y, -71.0, 73.0, 4)], 1)[rep], np.zeros((0, 2))]
    Bp = np.asarray(G.briten); n = len(Bp); i = np.arange(n); vorn_ = Bp[:, 0] > -186.0; rep = np.where(vorn_, i % 3 == 0, i % 3 == 1)        # Briten: vordere Linie am Feldrand, zweite Linie dahinter
    x = Bp[:, 0] + np.where((i // 3) % 2 == 0, -2.5, 2.5); y = _bl(Bp[:, 1], 22.0, 138.0, 4, 0.74); br = np.stack([x, y], 1)[rep]
    mg = np.array([(p[0] + 2.0 * j, p[1] + 2.0 * (j % 2)) for p in G.luken[:1] for j in (-2, 0, 2)]).reshape(-1, 2)                                # MG-Bedienung an der Muehle
    R["brit"] = [np.concatenate([br, mg]), np.zeros((0, 2))]
    return R
def _punkte(E, P, col, r):
    """Punkte mit dunklem Rand (bleiben auch dicht nebeneinander einzeln lesbar)."""
    if len(P): L = [tuple(p) for p in P]; E += [("punkte", L, P_RAND, r + 0.5, 0.92), ("punkte", L, col, r, 1.0)]
def _gv_plan(ta, G=None):
    """Gefechtsplan im Modell (x Ost, y Nord, m)."""
    import lagekarte as LK
    plan = LK.Plan.m((45.0, 20.0), 1050.0); S = [tuple(p) for p in GH.STRASSE if -900 < p[0] < 900]; B = [tuple(p) for p in GH.BACH if -400 < p[1] < 420]; t0, t1, t2, t3 = GH.TABAK
    E = [("feld", [(-470.0, -90.0), (-300.0, -70.0), (-280.0, 120.0), (-330.0, 270.0), (-470.0, 280.0)], (128, 116, 104, 170)), ("feld", [(t0, t1), (t2, t1), (t2, t3), (t0, t3)], (120, 130, 70, 200)),
         ("strasse", S, None), ("fluss", B, None), ("ort", tuple(GH.KIRCHE), "GHELUVELT", True, "u")]
    wx = float(np.interp(ta, [427.7, 433.5], [392.0, 352.0]))
    if ta < 456.8:
        if G is not None:
            K = _gv_bloecke(G, ta)                                                                                       # Runde 16: Kompanieblöcke aus Punkten (siehe _gv_bloecke)
            for gr_ in ("bay", "ws"):
                if len(K[gr_][1]): E.append(("punkte", [tuple(p) for p in K[gr_][1]], P_TOT, 0.85, 0.95))
            _punkte(E, K["brit"][0], P_BRIT, 1.3); _punkte(E, K["bay"][0], P_BAY, 1.35); _punkte(E, K["ws"][0], P_WS, 1.35)
        if 431.5 < ta < 441.5: E += [("schuss", (-174.0, 95.0), (180.0, 0.0), P_BRIT), ("schuss", tuple(GH.MUEHLE), (200.0, -15.0), P_BRIT)]
        if ta > 453.2: E.append(("schuss", (384.0, -20.0), (wx + 4.0, -14.0), P_WS))
        E += [("punkte", [(wx, -9.0)], (26, 30, 30), 9.0, 0.85), ("punkt", (wx, -9.0), AMBER, None)]                     # Wenzl: dunkler Hof, damit der Punkt im Bernstein seines Regiments zu sehen ist
        leg = [(P_BAY, "16TH BAVARIANS", "punkt"), (P_BRIT, "BRITISH", "punkt")] + ([(P_WS, "WÜRTTEMBERGERS + SAXONS", "punkt")] if ta > 440.0 else []) + [(AMBER, "WENZL", "ring")]
    else:
        if G is not None: _punkte(E, _gv_bloecke(G, ta)["brit"][0], P_BRIT, 1.2)
        E += [("kreuze", (150.0, 0.0), 26, 70.0), ("kreuze", (330.0, 0.0), 14, 45.0), ("kreuze", (-80.0, 40.0), 10, 40.0), ("text", (150.0, -150.0), "349 DEAD", (236, 236, 228), 12.0), ("punkt", (352.0, 14.0), AMBER, None)]
        leg = [(P_BRIT, "BRITISH", "punkt"), (AMBER, "WENZL", "ring")]
    E.append(("mass", 200.0, "200 M")); return plan, E, leg
def lagekarten(im, ta, G=None):
    import lagekarte as LK
    a = auf(ta, 374.2, 410.0, 0.8)
    if a > 0.004: plan, E = _gv_geo(ta); im = LK.drauf(im, min(1.0, a), ta, plan, E, "ro", "GHELUVELT", "28 OCTOBER 1914" if ta < 397.5 else "29 OCTOBER 1914 · BEFORE DAWN")
    a = auf(ta, 432.6, 438.8, 0.7) + auf(ta, 442.0, 447.3, 0.7) + auf(ta, 453.7, 456.4, 0.5) + auf(ta, 457.2, 462.6, 0.7)
    if a > 0.004: plan, E, leg = _gv_plan(ta, G); im = LK.drauf(im, min(1.0, a), ta, plan, E, "ro", "GHELUVELT", "29 OCTOBER 1914" + (" · EVENING" if ta > 456.8 else ""), legende=leg)
    return im

if __name__ == "__main__":
    drei.run(Szene())
