"""v · Augenblicke (29:18,2–30:33,3 der Aufnahme v2; A0 = 1758,2, DUR = 75,1): „So erzaehlt man es meist“ – aber in Briefen und Tagebuechern stehen die Augenblicke
ziemlich genau. Rueckblick aus Bildern frueherer Szenen (fremd.py, ohne deren Schrift) unter einer ruhigen Zeitleiste in Bernstein (19.–28. Dezember 1914);
jeder Augenblick bekommt seinen Strich. „Wann der Erste aufhoerte zu hassen“ = leere Marke mit Fragezeichen. Zuletzt: andere Regimenter, dieselbe Uniform.

ZEITEN (Filmsekunden, Sprecher v2; quellen/wortzeiten-1500-1989s.txt, nachgemessen mit silencedetect −32 dB / 0,12 s):
 1759,18 this story usually gets told like this · 1762,24 for one day people forgot their hatred · 1765,59 and maybe for some of them that's how it was ·
 1768,97 but when you read their letters and diaries · 1771,37 you notice something · 1773,11 we can say pretty precisely when the first man whistled ·
 1777,07 when two men stood up in the wire · 1779,43 when one of them set off with a box of cigars · 1781,95 while the British were still shooting ·
 1784,14 when an Englishman shook the hand of an 18-year-old · 1787,15 from Schwandorf · 1789,26 Zehmisch gave his order · 1790,68 five days after an attack on his
 own men · 1793,99 Wenzl writes (1795,01) “hated” (1795,88) two days after that handshake · 1798,18 and when the men climbed out of the trenches · 1800,05 on Christmas
 morning · 1801,37 the first thing they did was bury their dead · 1804,75 so the pain was still there · 1807,16 what we don't know · 1808,36 is when the first of them
 stopped hating · 1811,26 and maybe he didn't have to wait for that at all · 1815,53 there's one more thing you notice · 1817,69 the Englishmen in front of Messines
 belonged to different regiments from the ones who'd been lying in that tobacco field at Geluveld (–1824,2) · 1824,78 whether any of the men who shook Wenzl's hand
 had ever fired on a Bavarian · 1829,23 nobody knows (1831,0) they wore the same uniform (–1832,7; Pause bis 1833,9, Grenze 1833,3).

BLOECKE (jede fremde Szene genau EIN zusammenhaengender Block; fremd max_n = 1; fremde Bilder OHNE ihre Schrift – R.end ohne Overlay, Eckkarten
 lageplan.nah/abschnitt/drauf und helmbild.drauf fuer die Dauer des Aufrufs abgeschaltet, p_weihnachtstag.schrift aus –, eigene Marken darueber):
 0  1758,2–1772,6  der Brief (Fortsetzung von u_schicksale, dieselbe Kamera u_schicksale.brief_cam): „HOW IT IS USUALLY TOLD“ + Satz im Takt; ab 1769 blendet
                   die Zeitleiste ein („LETTERS · DIARIES“).
 1  m_heiligabend  1772,6–1776,6  der Pfiff (m 899,2 -> 901,7, Tempo 0,62). Hier wird auch das Standbild m 869,5 (Zehmisch schreibt den Befehl) gemerkt.
 2  n_begegnung    1776,6–1779,4  zwei stehen im Draht auf (n 944,9 -> 947,3, Tempo 0,85).
 3  q_messines     1779,4–1784,15 der Mann mit der Zigarrenkiste, waehrend die Briten noch schiessen (q 1224,6 -> 1229,35).
 4  r_hand         1784,15–1789,0 der Handschlag (r 1348,0 -> 1350,7, Tempo 0,55). Gemerkt: r 1358,0 (die Englaender bei Wenzl) fuer Block 9.
 5  Standbild m    1789,0–1793,8  Zehmisch schreibt den Befehl (m 869,5), langsame Fahrt; 19. 12. rot, Klammer „5 DAYS“.
 6  eigener Unterstand 1793,8–1797,95 Wenzl schreibt (front.py wie in r_hand), das Wort „HATED“; Klammer 26. -> 28. „2 DAYS“.
 7  p_weihnachtstag 1797,95–1806,85 sie steigen heraus und tragen die Toten (p 1111,6 -> 1114,6), Graeber (p 1119,8 -> 1124,4).
 8  eigener Brief, dunkel 1806,85–1815,3 die Zeitleiste steigt in die Bildmitte, alle Striche; leere Marke „?“ (1808,4); „maybe he didn't have to wait“: die
                   Striche der Taten leuchten, die leere Marke tritt zurueck.
 9  Standbild r 1358 1815,3–1821,1 „THE ENGLISHMEN IN FRONT OF MESSINES“ – dann i_gheluvelt 1821,1–1829,1 das Tabakfeld (i 433,6 -> 438,4, Tempo 0,6; gemerkt
                   i 435,5) – zuletzt zwei Karten nebeneinander: GHELUVELT · OCT 1914 / MESSINES · DEC 1914, „NOBODY KNOWS“, „THE SAME UNIFORM“; Abblende 1832,6–1833,3.
 Ueberblendungen je 0,56 s (weich); zwischen zwei VERSCHIEDENEN fremden Szenen steht das abgehende Bild waehrend der Blende still. Fremde Bewegung ueberall gleich schnell oder langsamer als im Original.

ANNAHMEN: Tageszeiten der Augenblicke auf der Zeitleiste nach den frueheren Szenen: Befehl, Pfiff und Aufstehen am Abend/in der Nacht des 24. 12. (m_heiligabend,
n_begegnung; Reihenfolge Befehl -> Pfiff -> Aufstehen wie dort), Begraebnis am Morgen des 25. 12. (p_weihnachtstag), Zigarrenkiste gegen 14 Uhr am 25. 12. (q_messines),
Handschlag am Morgen des 26. 12. (r_hand), Brief „hated“ am 28. 12. (a_brief/r_hand), Angriff am 19. 12. Die Stunden sind grob (Stellung des Strichs innerhalb
des Tags); beschriftet wird nur Tag und Tageszeit. „Die Englaender vor Messines“ zeigt das Bild aus r_hand (26. 12.), das Tabakfeld das Bild aus i_gheluvelt
(29. 10.); welche Regimenter es waren, wird nicht genannt (der Sprecher sagt nur „different regiments“). Alle Schriften sind Worte des Sprechers oder Daten.
Hinweis Speicher: Standbilder (m 869,5 · r 1358 · i 435,5) werden gemerkt, solange die Szene geladen ist; faengt ein Teil-Render spaeter an, baut der Block die
fremde Szene dafuer einmal selbst (nur Rechenzeit)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, fremd
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM, RED
from r_hand import worte, auf
from g_befehl import zitat
from u_schicksale import brief_cam

ROT, GRAU, HELL, KHAKI_T = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
W, H = drei.W, drei.H
# Bloecke: (Ende, Art, Daten) – Art "brief" | "fremd" (Modul, t0_fremd, ta0, Tempo) | "still" (Modul, t_fremd) | "hass" | "frage" | "karten"
GRENZEN = (1772.6, 1776.6, 1779.4, 1784.15, 1789.0, 1793.8, 1797.95, 1801.2, 1806.85, 1815.3, 1821.1, 1829.1)
BLEND = 0.28                                                                                    # halbe Dauer jeder Ueberblendung (0,56 s)
STILL_M, STILL_R, STILL_I = ("m_heiligabend", 869.5), ("r_hand", 1358.0), ("i_gheluvelt", 435.5)
#  Zeitleiste: Tage 19.–28. Dezember; Ereignisse (Tag + Stunde, Erscheinen, Farbe, Titel, Zeile 2)
TAG0, TAG1 = 19.0, 29.0
EREIG = [("angriff", 19.0 + 6 / 24, 1790.75, ROT, "AN ATTACK ON HIS OWN MEN", "19 DEC"),
         ("befehl", 24.0 + 18 / 24, 1789.3, AMBER, "ZEHMISCH GIVES HIS ORDER", "24 DEC"),
         ("pfiff", 24.0 + 20 / 24, 1773.2, AMBER, "THE FIRST MAN WHISTLES", "24 DEC · EVENING"),
         ("auf", 24.0 + 22 / 24, 1777.15, AMBER, "TWO MEN STAND UP IN THE WIRE", "24 DEC · NIGHT"),
         ("grab", 25.0 + 9 / 24, 1801.4, HELL, "THEY BURY THEIR DEAD", "25 DEC · CHRISTMAS MORNING"),
         ("zig", 25.0 + 14 / 24, 1779.5, AMBER, "A BOX OF CIGARS", "25 DEC · AROUND 2 PM"),
         ("hand", 26.0 + 9 / 24, 1784.2, AMBER, "A HANDSHAKE", "26 DEC · MORNING"),
         ("hass", 28.0 + 20 / 24, 1795.0, (255, 120, 104), "“HATED”", "28 DEC · HIS LETTER")]
TATEN = ("pfiff", "auf", "zig", "hand")
# wie lange die grosse Beschriftung steht: 4,2 s, oder bis eine nahe Marke (< 2,5 Tage daneben) dazukommt
BIS = {k: min([t0 + 4.2] + [t1 - 0.05 for (_, d1, t1, *_r) in EREIG if t0 < t1 < t0 + 4.2 and abs(d1 - d0) < 2.5]) for (k, d0, t0, *_q) in EREIG}
FREMD = {1: "m_heiligabend", 2: "n_begegnung", 3: "q_messines", 4: "r_hand", 7: "p_weihnachtstag", 8: "p_weihnachtstag", 11: "i_gheluvelt"}   # Bloecke mit lebender fremder Szene


def kb(rgb, ta, t0, t1, z0, z1, cx=0.5, cy=0.5):
    """Langsame Fahrt in ein Standbild (Zoom z0 -> z1 um den Bildanteil cx, cy)."""
    u = ease(ramp(ta, t0, t1)); z = z0 + (z1 - z0) * u; im = Image.fromarray(rgb); w, h = im.size; cw, ch = w / z, h / z
    x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch)
    return np.asarray(im.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)))
def deck(rgb, o):
    """Overlay auf ein fertiges RGB-Bild legen."""
    if not o.used: return rgb
    im = Image.fromarray(rgb).convert("RGBA"); im.alpha_composite(o.im); return np.asarray(im.convert("RGB"))
def dunkel(rgb, k): return (rgb.astype(np.float32) * k).astype(np.uint8)


class Szene:
    name = "v_augenblicke"; A0 = 1758.2; DUR = 75.1; out = "v_augenblicke.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.FR = fremd.Fremd(max_n=1); self.still = {}
        e = drei.Geo(); e.box((0, 0, -9.0), (0.01, 0.01, -8.99), (0, 0, 0)); self.leer = (R.mesh(e), np.eye(4))
        self.z0 = [worte("FOR ONE DAY,", 1762.24, 1763.1), worte("PEOPLE FORGOT THEIR HATRED.", 1763.2, 1765.0)]
        W_ = F.W; b = F.blatt_o
        self.k_hass = [(1793.4, (b[0] - 0.14, b[1] + 0.02, b[2] + 0.14, 2.2, -50.0, 12.0, 38.0)), (1798.4, (b[0] - 0.09, b[1] + 0.02, b[2] + 0.09, 1.75, -55.0, 16.0, 38.0))]

    # ------------------------------------------------------------------------------------------------ fremde Bilder
    def fremd(self, modul, t_film):
        """Bild einer frueheren Szene OHNE deren Schrift (R.end bekommt kein Overlay). Merkt im selben Zug die Standbilder dieses Moduls."""
        import lageplan, helmbild
        z = self.FR.szene(modul); R = z.R; orig = R.end
        def roh(*a, **kw):
            kw.pop("overlay", None); return orig(*((None,) + tuple(a[1:])), **kw)
        def gleich(im, *a, **kw): return im
        alt = (lageplan.nah, lageplan.abschnitt, lageplan.drauf, helmbild.drauf)                                   # Eckkarten und Tafeln, die die Szenen NACH R.end aufs Bild legen
        R.end = roh; lageplan.nah = lageplan.abschnitt = lageplan.drauf = helmbild.drauf = gleich
        if modul == "p_weihnachtstag": z.schrift = lambda *a, **kw: None                          # p legt seine Schrift selbst auf (nicht ueber R.end)
        z.R.ctx.__enter__()                                                                                # GL-Kontext der fremden Szene aktuell machen (ihre Netze entstehen auch je Bild neu)
        try:
            for (m, ts) in (STILL_M, STILL_R, STILL_I):
                if m == modul and (m, ts) not in self.still: self.still[(m, ts)] = np.asarray(z.frame(ts - z.A0)).copy()
            return np.asarray(z.frame(float(t_film) - z.A0))
        finally:
            del R.end; lageplan.nah, lageplan.abschnitt, lageplan.drauf, helmbild.drauf = alt
            if modul == "p_weihnachtstag": del z.schrift
            self.R.ctx.__enter__()                                                                       # eigener GL-Kontext wieder aktuell (sonst zeichnet der Brief danach schwarz)
    def stand(self, key):
        if key not in self.still: self.fremd(key[0], key[1])
        return self.still[key]

    # ------------------------------------------------------------------------------------------------ eigene Bilder
    def brief(self, ta, ruhig=None, kerze=0.62):
        R, F = self.R, self.F; cam = brief_cam(F, ta if ruhig is None else ruhig); self.ao(cam); F.nachtlicht(0.9); R.sonne(())
        F.bild(cam, ta, innen=1.0, fern=0.0, linie=0.0, schrift=1.0, fig=self.leer, kerze=kerze); return R.end(None, bloom=0.8, thr=0.8, vig=0.55, fade=1.0)
    def hass(self, ta):
        R, F = self.R, self.F; cam = KG.fahrt(self.k_hass, ta); self.ao(cam); F.nachtlicht(1.2); R.sonne(()); p = 0.80 + 0.004 * (ta - 1793.4)
        F.bild(cam, ta, innen=1.0, fern=0.0, linie=0.0, schrift=p, fig=F.schreiber(0.40, p), kerze=1.0); return R.end(None, bloom=0.8, thr=0.8, vig=0.5, fade=1.0)
    def ao(self, cam):
        if drei.LOOK: R = self.R; R.ao_rad = float(np.clip(0.22 * cam.dist, 0.05, 0.9)); nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_
    def karten(self, ta):
        """Zwei Bilder nebeneinander: Gheluvelt (Oktober) / Messines (Dezember) – dieselbe Uniform."""
        im = Image.new("RGB", (W * drei.QS, H * drei.QS), (9, 13, 22)); Q = drei.QS; d = ImageDraw.Draw(im)
        for k, key in enumerate((STILL_I, STILL_R)):
            a = ramp(ta, 1829.1 + 0.25 * k, 1829.7 + 0.25 * k); bw, bh = 800, 450; x0 = 130 + 860 * k; y0 = 250 - 12 * (1 - a)
            if a <= 0: continue
            src = Image.fromarray(self.stand(key)).resize((bw * Q, bh * Q), Image.LANCZOS); src = Image.blend(Image.new("RGB", src.size, (9, 13, 22)), src, a)
            d.rectangle(((x0 - 6) * Q, (y0 - 6) * Q, (x0 + bw + 6) * Q, (y0 + bh + 6) * Q), fill=tuple(int(c * a) for c in (120, 140, 175))); im.paste(src, (x0 * Q, int(y0 * Q)))
        return np.asarray(im)

    # ------------------------------------------------------------------------------------------------ Grundbild je Block
    def block(self, k, ta):
        if k == 0: return self.brief(ta)
        if k == 1: return self.fremd("m_heiligabend", 899.2 + 0.62 * (ta - 1772.3))
        if k == 2: return self.fremd("n_begegnung", 944.9 + 0.85 * (ta - 1776.3))
        if k == 3: return self.fremd("q_messines", 1224.6 + 1.0 * (ta - 1779.1))
        if k == 4: return self.fremd("r_hand", 1348.0 + 0.55 * (ta - 1783.9))
        if k == 5: return kb(self.stand(STILL_M), ta, 1788.7, 1794.1, 1.0, 1.16, 0.72, 0.45)
        if k == 6: return self.hass(ta)
        if k == 7: return self.fremd("p_weihnachtstag", 1111.6 + 0.9 * (ta - 1797.65))
        if k == 8: return self.fremd("p_weihnachtstag", 1119.8 + 0.75 * (ta - 1800.9))
        if k == 9: return dunkel(self.brief(ta, ruhig=1772.6, kerze=0.45), 0.45)
        if k == 10: return kb(self.stand(STILL_R), ta, 1815.0, 1821.4, 1.0, 1.12, 0.45, 0.55)
        if k == 11: return self.fremd("i_gheluvelt", 433.6 + 0.6 * (ta - 1820.8))
        return self.karten(ta)
    def grund(self, ta):
        for i, g in enumerate(GRENZEN):
            if abs(ta - g) < BLEND:
                w = ease((ta - (g - BLEND)) / (2 * BLEND))
                if FREMD.get(i) and FREMD.get(i + 1) and FREMD[i] != FREMD[i + 1]:
                    # zwei verschiedene fremde Szenen: die abgehende bleibt fuer die 0,56 s stehen (sonst baute max_n = 1 je Bild beide Szenen neu)
                    if ("frz", i) not in self.still: self.still[("frz", i)] = np.asarray(self.block(i, g - BLEND)).copy()
                    A = self.still[("frz", i)].astype(np.float32)
                else: A = self.block(i, ta).astype(np.float32)
                B = self.block(i + 1, ta).astype(np.float32); return (A * (1 - w) + B * w + 0.5).astype(np.uint8)
        return self.block(sum(1 for g in GRENZEN if ta >= g), ta)

    # ------------------------------------------------------------------------------------------------ Zeitleiste
    def zeitleiste(self, o, ta):
        a = ramp(ta, 1769.3, 1770.6) * (1 - ramp(ta, 1814.7, 1815.5))
        if a <= 0.004: return
        hoch = ease(ramp(ta, 1806.9, 1808.2)) * (1 - ease(ramp(ta, 1814.2, 1815.3)))                    # Block 8: die Leiste steigt in die Bildmitte
        y = 968.0 - 420.0 * hoch; x0, x1 = 250.0, 1670.0; X = lambda tag: x0 + (x1 - x0) * (tag - TAG0) / (TAG1 - TAG0)
        lay = o._layer(); d = ImageDraw.Draw(lay); Q = drei.QS                                           # weicher dunkler Grund unter der Leiste
        for j in range(24): yy = y - 120 + 10 * j; d.rectangle((0, yy * Q, W * Q, (yy + 10) * Q), fill=(6, 9, 16, int(a * 150 * math.sin(math.pi * (j + 0.5) / 24) ** 1.2)))
        o.im.alpha_composite(lay); o.used = True
        o.line([(x0, y), (x1, y)], AMBER, 2.2, 0.75 * a)
        for tag in range(19, 29):
            x = X(tag); o.line([(x, y - 7), (x, y + 7)], AMBER, 1.6, 0.6 * a); o.text((x + (X(tag + 1) - x) / 2, y + 14), str(tag), "Inter-Medium.otf", 17, TEXT_DIM, 0.9 * a, "m", 1.0)
        o.text((x0 - 20, y - 10), "DEC 1914", "Inter-Bold.otf", 17, AMBER, 0.85 * a, "r", 2.0)
        fr = ramp(ta, 1808.4, 1809.0); warm = ramp(ta, 1811.3, 1812.4)
        for (key, tag, t0, col, titel, zeile) in EREIG:
            e = ramp(ta, t0, t0 + 0.45)
            if e <= 0: continue
            x = X(tag); neu = auf(ta, t0, BIS[key], 0.4) * (1 - hoch); puls = 0.5 + 0.5 * math.sin(ta * 2.0 + tag) if (key in TATEN and warm > 0) else 0.0
            o.line([(x, y - 30 - 26 * neu), (x, y)], col, 2.4, a * e); o.dot((x, y - 30 - 26 * neu), 6.0 + 2.0 * neu, col, a * e, outline=(16, 18, 24))
            if puls > 0 or (key in TATEN and warm > 0): o.dot((x, y - 30), 14 + 4 * puls, col, a * 0.25 * warm)
            if neu > 0.004:
                f = drei.font("Inter-Bold.otf", 30); w = max(f.getlength(titel), drei.font("Inter-Medium.otf", 20).getlength(zeile)) / Q + 40; bx = min(max(x - w / 2, 40), W - 40 - w)
                o.plate((bx, y - 168, bx + w, y - 70), 0.86 * a * neu); o.text((bx + w / 2, y - 158), titel, "Inter-Bold.otf", 30, col, a * neu, "m", 1.0); o.text((bx + w / 2, y - 108), zeile, "Inter-Medium.otf", 20, TEXT, a * neu, "m", 1.5)
                o.line([(x, y - 70), (x, y - 56)], col, 1.6, a * neu)
            if hoch > 0.02:                                                                              # in der Mitte: alle Marken klein beschriftet (versetzt, damit nichts uebereinander liegt)
                lift = {"angriff": -1, "befehl": 3, "pfiff": 2, "auf": 1, "grab": -1, "zig": 0, "hand": 1, "hass": -1}[key]; yy = y - 52 - 28 * lift if lift >= 0 else y + 52   # Taten oben gestaffelt, das Uebrige unter der Leiste
                o.line([(x, y - 30) if lift >= 0 else (x, y + 6), (x, yy + 12) if lift >= 0 else (x, yy - 4)], col, 1.2, 0.5 * a * hoch * e); o.text((x + 8, yy - 6), titel.replace("ZEHMISCH GIVES HIS ORDER", "THE ORDER").replace("THE FIRST MAN WHISTLES", "A WHISTLE").replace("TWO MEN STAND UP IN THE WIRE", "TWO MEN STAND UP").replace("AN ATTACK ON HIS OWN MEN", "THE ATTACK"),
                                                                              "Inter-Bold.otf", 16, col, a * hoch * e * (0.55 + 0.45 * (key in TATEN and warm > 0) + 0.45 * (warm <= 0)), "l", 1.0)
        # Klammern: 5 Tage (19. -> 24.), 2 Tage (26. -> 28.)
        for (ta0, ta1, t_a, t_b, s_) in ((1790.7, 1797.6, 19.0 + 6 / 24, 24.0 + 18 / 24, "5 DAYS"), (1795.9, 1801.0, 26.0 + 9 / 24, 28.0 + 20 / 24, "2 DAYS")):
            e = auf(ta, ta0, ta1, 0.4) * a * (1 - hoch)
            if e > 0:
                xa, xb = X(t_a), X(t_b); u = ease(ramp(ta, ta0, ta0 + 0.9)); xm = xa + (xb - xa) * u; yb = y + 44
                o.line([(xa, yb - 8), (xa, yb), (xm, yb)], TEXT, 2.0, e); o.line([(xb, yb - 8), (xb, yb)], TEXT, 2.0, e * ramp(u, 0.95, 1.0)); o.text(((xa + xb) / 2, yb + 6), s_, "Inter-Bold.otf", 18, TEXT, e * ramp(u, 0.6, 1.0), "m", 2.0)
        # die leere Marke: wann der Erste aufhoerte zu hassen
        if fr > 0:
            zur = 1.0 - 0.55 * warm; xq = X(25.5); yq = y - 245
            for k in range(10): o.line([(xq, yq + 30 + 18 * k), (xq, yq + 38 + 18 * k)], TEXT, 1.6, 0.55 * a * fr * zur)
            lay = o._layer(); d = ImageDraw.Draw(lay); r = 28 * Q; c = (xq * Q, yq * Q); d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), outline=(236, 240, 248, int(255 * a * fr * zur)), width=max(1, int(2.5 * Q)))
            o.im.alpha_composite(lay); o.text((xq, yq - 22), "?", "Inter-Bold.otf", 40, TEXT, a * fr * zur, "m", 0.0)
            o.text((xq, yq - 78), "WHEN THE FIRST OF THEM STOPPED HATING", "Inter-Bold.otf", 22, TEXT, a * fr * zur * (1 - ramp(ta, 1813.8, 1814.6)), "m", 2.0)

    # ------------------------------------------------------------------------------------------------ Schrift je Block
    def schrift(self, o, ta):
        a = auf(ta, 1759.3, 1768.9, 0.5)
        if a > 0:
            o.plate((520, 730, 1400, 950), 0.80 * a); o.text((960, 754), "THIS STORY USUALLY GETS TOLD LIKE THIS", "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 2.5)
            zitat(o, ta, self.z0, 960.0, 868.0, 46, HELL, a, "Inter-SemiBold.otf")
        a = auf(ta, 1769.0, 1772.9, 0.45)
        if a > 0:
            for k, s_ in enumerate(("LETTERS", "DIARIES")): o.text((960 + (k * 2 - 1) * 430, 560), s_, "Inter-Bold.otf", 34, AMBER, a * ramp(ta, 1769.0 + 0.6 * k, 1769.5 + 0.6 * k), "m", 6.0)
        if 1781.9 < ta < 1784.2: e = auf(ta, 1782.0, 1784.1, 0.35); o.plate((1290, 90, 1830, 160), 0.85 * e); o.text((1560, 106), "THE BRITISH ARE STILL SHOOTING", "Inter-Bold.otf", 24, KHAKI_T, e, "m", 1.5)
        if 1786.9 < ta < 1789.1: e = auf(ta, 1787.1, 1789.0, 0.35); o.plate((1340, 90, 1830, 160), 0.85 * e); o.text((1585, 106), "18 · FROM SCHWANDORF", "Inter-Bold.otf", 26, AMBER, e, "m", 2.0)
        if 1794.6 < ta < 1798.1:
            e = auf(ta, 1794.9, 1797.9, 0.35); o.plate((300, 170, 820, 310), 0.80 * e, border=(150, 60, 52)); zitat(o, ta, [[("“HATED”", 1795.05)]], 560.0, 240.0, 78, (255, 120, 104), e, "Inter-Bold.otf")
        if 1804.6 < ta < 1807.0: e = auf(ta, 1804.8, 1806.9, 0.4); o.plate((640, 110, 1280, 190), 0.82 * e); o.text((960, 128), "THE PAIN WAS STILL THERE", "Inter-Bold.otf", 30, HELL, e, "m", 2.5)
        # Block 9: andere Regimenter, dasselbe Tabakfeld, dieselbe Uniform
        e = auf(ta, 1817.7, 1821.2, 0.4)
        if e > 0: KG.tafel(o, "MESSINES · 26 DECEMBER 1914", "THE ENGLISHMEN IN FRONT OF MESSINES", e, farbe=KHAKI_T)
        e = auf(ta, 1821.2, 1829.1, 0.4)
        if e > 0: KG.tafel(o, "GHELUVELT · OCTOBER 1914", "THE TOBACCO FIELD · DIFFERENT REGIMENTS", e, farbe=KHAKI_T)
        e = auf(ta, 1824.9, 1829.1, 0.4)
        if e > 0: o.plate((1150, 80, 1840, 200), 0.84 * e); o.text((1495, 98), "EVER FIRED ON A BAVARIAN?", "Inter-Bold.otf", 30, TEXT, e, "m", 1.5); o.text((1495, 148), "ANY OF THE MEN WHO SHOOK WENZL'S HAND", "Inter-Medium.otf", 19, TEXT_DIM, e, "m", 1.0)
        e = ramp(ta, 1829.2, 1829.8)
        if e > 0:
            for k, (s_, sub) in enumerate((("GHELUVELT", "OCTOBER 1914 · TOBACCO FIELD"), ("MESSINES", "DECEMBER 1914 · NO MAN'S LAND"))):
                x = 130 + 860 * k + 400; ek = e * ramp(ta, 1829.2 + 0.25 * k, 1829.8 + 0.25 * k); o.text((x, 172), s_, "Inter-Bold.otf", 34, KHAKI_T, ek, "m", 4.0); o.text((x, 718), sub, "Inter-Medium.otf", 20, TEXT_DIM, ek, "m", 2.0)
            o.text((960, 800), "NOBODY KNOWS", "Inter-Bold.otf", 30, TEXT, e, "m", 4.0)
            e2 = ramp(ta, 1830.9, 1831.5); o.plate((560, 860, 1360, 960), 0.85 * e2, border=(150, 130, 90)); o.text((960, 880), "THEY WORE THE SAME UNIFORM", "Inter-Bold.otf", 40, KHAKI_T, e2, "m", 3.0)
            for k in range(2): x = 130 + 860 * k + 400; o.line([(x, 740 + 20), (960 + (k * 2 - 1) * 120, 860)], KHAKI_T, 2.0, 0.6 * e2)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        ta = t + self.A0; rgb = self.grund(ta); o = Overlay(Cam((0, 0, 0), 10.0, 0.0, 30.0)); self.zeitleiste(o, ta); self.schrift(o, ta); rgb = deck(rgb, o)
        f = 1.0 - ramp(ta, 1832.6, 1833.3)
        return rgb if f >= 0.999 else (rgb.astype(np.float32) * f).astype(np.uint8)

if __name__ == "__main__":
    drei.run(Szene())
