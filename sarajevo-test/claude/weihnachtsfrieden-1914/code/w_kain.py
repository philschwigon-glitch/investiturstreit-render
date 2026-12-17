"""w · Es geht auch umgekehrt (Sprecherdatei v3, 30:37,7–31:54,8; A0 = 1837,7, DUR = 77,1): Das Gute geschieht nicht, weil man sich ploetzlich gut fuehlt,
sondern wenn man waehlt – auch gegen das Gefuehl. Zehmisch, der Fremde mit der Zigarrenkiste, der 18-Jaehrige aus Schwandorf: keiner wartete. Mut, Kraft,
der Wendepunkt. Was danach kam, steht in den Briefen (Miles, Bairnsfather); die Kette: ein Pfiff -> zwei Maenner im Draht -> Hunderte auf einem Feld.
(Dateiname/Klasse „w_kain“ bleiben wegen des Renderaufrufs; Kain und Abel gehoeren nicht mehr zum Text. Plan: quellen/plan-schluss-v3.md.)

ZEITEN (Filmsekunden, quellen/wortzeiten-v3-schluss.txt; Satzenden aus silencedetect −32 dB / 0,18 s):
 1838,15 but it works the other way, too (–1839,87) · 1840,33 good doesn't happen because you suddenly feel good (–1843,61) · 1844,13 it happens the moment you
 use your choice, and decide to do the good thing, even while everything inside you is still against it (–1852,19) · 1852,91 Zehmisch didn't wait until he liked
 the enemy (–1855,40) · 1855,96 the stranger with the box of cigars didn't wait until he wasn't afraid anymore (–1860,23) · 1860,59 and an eighteen year old from
 Schwandorf didn't wait until the hatred was gone (–1864,86) · 1865,49 every one of them could have done otherwise (–1867,81) · 1868,38 they chose the good anyway ·
 1870,45 against their own feelings (–1872,12) · 1872,65 that's not recklessness · 1874,33 it takes courage · 1875,77 and real strength (–1876,92) · 1877,56 and
 that's where the real turning point lies (–1879,83) · 1880,45 only through the good deed can the evil inside you begin to give way (–1884,60) · 1885,22 what
 happened next is in the letters they wrote afterward (–1887,88) · 1888,47 Miles can't bring himself to shoot them anymore (–1890,89) · 1891,43 Bairnsfather finds
 not an atom of hate that day, on either side (–1895,40) · 1896,00 the good deed makes room for a better feeling (–1898,67) · 1899,08 and that feeling makes the
 next good deed possible (–1901,72) · 1902,30 one whistle on two fingers leads to two men in the wire (–1905,82) · 1906,28 two men lead to hundreds in a field
 (–1908,58) · 1909,10 that's how good takes root (–1910,80) · 1911,22 not through big words, but one decision at a time (–1914,59; Grenze 1914,8).

BLOECKE (weiche Ueberblendungen; Rueckblicke ueber rueck.py ohne deren Schrift; lebend nur q_messines und r_hand, je EIN Block; alle Standbilder einer fremden
Szene werden beim einmaligen Laden gemerkt):
 0 1837,7–1840,0  Fortsetzung des Schlussbilds von v_augenblicke (Karte, Schema THE DEED -> THE FEELING); 1838,2 wird das Schema Bernstein, „THE OTHER WAY, TOO“.
 1 1840,0–1852,6  die Haende am Tisch (w_welt.Haende, dieselben wie in v): der rote Faden liegt in den mittleren Haenden; „YOUR CHOICE“ – er wird Bernstein
                  und warm, waehrend der Bildrand rot bleibt („EVERYTHING INSIDE YOU · STILL AGAINST IT“).
 2 1852,6–1855,7  Standbild m_heiligabend 896,0 (Zehmisch schreibt seinen Befehl), langsam naeher.
 3 1855,7–1860,4  q_messines lebend 1224,8 -> 1229,5: der Mann mit der Zigarrenkiste geht, waehrend drueben noch geschossen wird.
 4 1860,4–1865,2  r_hand lebend 1346,6 -> 1350,4 (Tempo 0,8): ein Englaender gibt Wenzl die Hand.
 5 1865,2–1877,2  die drei Augenblicke als gerahmte Bilder; Worte im Takt; die Rahmen werden Bernstein (THEY CHOSE THE GOOD ANYWAY).
 6 1877,2–1885,0  dunkler Grund: das Feindbild-Zeichen (rot) – Bernstein-Licht waechst von unten, das Zeichen verblasst („BEGINS TO GIVE WAY“).
 7 1885,0–1891,2  Standbild s_ruhe 1521,5 (Miles' Stellung, der Blick zur deutschen Brustwehr), Satz in den Worten des Sprechers.
 8 1891,2–1896,0  Standbild u_schicksale 1662,0 (Bairnsfather zeichnet), „NOT AN ATOM OF HATE · ON EITHER SIDE“ im Takt.
 9 1896,0–1914,8  Schema GOOD DEED -> BETTER FEELING -> NEXT GOOD DEED; dann die Kette aus drei Bildern, die waechst: Pfiff (m 899,5) -> zwei im Draht
                  (n_begegnung 947,0) -> Hunderte auf einem Feld (p_weihnachtstag 1190,0); Bernstein-Glieder; 1913,9–1914,8 Blende auf die Westfront-Karte
                  (x_schluss beginnt damit).

ANNAHMEN: Rueckblicke sind unveraenderte Bilder der frueheren Szenen (ohne deren Schrift). „Hunderte auf einem Feld“ zeigt das Fussballbild aus p_weihnachtstag
(25./26. 12.; wie viele Maenner dort genau standen, sagt der Sprecher nicht – „hundreds“ steht nur als sein Wort). Miles: der Satz steht in den Worten des Sprechers
(OHNE Anfuehrungszeichen – Zusammenfassung, kein Briefzitat); Bairnsfather: „not an atom of hate … on either side“ wie in u_schicksale. Haende/Faden und das
Schema sind Bildsprache fuer den Sprechertext; die Haende gehoeren niemand Bestimmtem."""
import math
import numpy as np
import drei, gemein as KG, w_welt as WW, rueck as RK
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM
from r_hand import worte, zbox, schild
from e_lechfeld import feind
from v_augenblicke import schema, HASS

ROT, HELL = KG.ROT_T, (206, 212, 224)
WARM = (255, 214, 150)
auf = RK.auf
STILL = {"m_heiligabend": (896.0, 899.5), "q_messines": (1226.0,), "r_hand": (1349.5,), "s_ruhe": (1521.5,), "u_schicksale": (1662.0,),
         "n_begegnung": (947.0,), "p_weihnachtstag": (1190.0,)}
LEBEND = ("q_messines", "r_hand")
DREI = ((("m_heiligabend", 896.0), "KURT ZEHMISCH", "24 DEC 1914"), (("q_messines", 1226.0), "A BOX OF CIGARS", "25 DEC 1914"), (("r_hand", 1349.5), "18 · FROM SCHWANDORF", "26 DEC 1914"))
KETTE = ((("m_heiligabend", 899.5), "ONE WHISTLE", 1902.4, 360), (("n_begegnung", 947.0), "TWO MEN IN THE WIRE", 1904.1, 470), (("p_weihnachtstag", 1190.0), "HUNDREDS IN A FIELD", 1906.4, 600))


class Szene:
    name = "w_kain"; A0 = 1837.7; DUR = 77.1; out = "w_kain.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.H = WW.Haende(R); self.RK = RK.Rueck(R, STILL, LEBEND)
        self.folge = RK.Folge([(1837.7, self.s_schema, None), (1840.0, self.s_haende, None), (1852.6, self.s_zehmisch, "m_heiligabend"), (1855.7, self.s_zigarren, "q_messines"),
                               (1860.4, self.s_hand, "r_hand"), (1865.2, self.s_drei, None), (1877.2, self.s_wende, None), (1885.0, self.s_miles, "s_ruhe"),
                               (1891.2, self.s_bairns, "u_schicksale"), (1896.0, self.s_kette, None)],
                              (0.45, 0.45, 0.4, 0.4, 0.45, 0.5, 0.5, 0.45, 0.5))
        self.z_b = [worte("“NOT AN ATOM OF HATE", 1892.6, 1893.9), worte("ON EITHER SIDE”", 1894.2, 1895.3)]
        self.z_m = [worte("MILES CAN'T BRING HIMSELF", 1888.5, 1889.6), worte("TO SHOOT THEM ANYMORE", 1889.7, 1890.8)]

    def ao(self, cam):
        if drei.LOOK: R = self.R; R.ao_rad = float(np.clip(0.22 * cam.dist, 0.05, 0.9)); nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_

    # ------------------------------------------------------------------------------------------------ 0 · das Schema kehrt sich um
    def s_schema(self, ta):
        b = WW.karte_rgb(self.R).astype(np.float32) * (0.50 - 0.10 * ramp(ta, 1838.2, 1840.2)); o = Overlay(None); um = ramp(ta, 1838.2, 1839.3)
        schema(o, ta, um, 1.0)
        e = auf(ta, 1838.3, 1840.6, 0.35)
        if e > 0: o.text((960, 540), "THE OTHER WAY, TOO", "Inter-Bold.otf", 40, AMBER, e, "m", 4.0)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 1 · die Haende: waehlen, gegen das Gefuehl
    def s_haende(self, ta):
        R, H = self.R, self.H; m = H.mitte; u = ease(ramp(ta, 1839.6, 1853.0)); cam = Cam((m[0] + 0.02, m[1] + 0.12, m[2] - 0.02), 1.95 - 0.30 * u, 2.0 - 5.0 * u, 32.0 + 2.0 * u, 38.0)
        self.ao(cam); kf = ramp(ta, 1845.6, 1849.4); glut = ramp(ta, 1846.0, 1850.0)
        H.bild(cam, ta, [(1.0, kf)], glut=0.9 * glut); o = Overlay(cam)
        hm = H.mitte
        schild(o, cam, hm + (0.0, 0.0, 0.05), "SUDDENLY FEEL GOOD?", auf(ta, 1840.5, 1843.9, 0.35), -60, -160, 26, (130, 136, 148))
        schild(o, cam, hm, "YOUR CHOICE", auf(ta, 1844.3, 1852.8, 0.4), 60, 170, 30, AMBER, sub="THE GOOD THING" if ta > 1846.6 else None)
        b = R.end(o.im if o.used else None, bloom=0.55, thr=0.9, vig=0.42, fade=1.0).astype(np.float32)
        rot = ramp(ta, 1848.6, 1849.8); b = RK.rand_rot(b, rot, staerke=0.42); o2 = Overlay(None)
        RK.leiste(o2, (960, 70), "EVERYTHING INSIDE YOU", auf(ta, 1848.9, 1852.8, 0.4), 30, HASS, sub="STILL AGAINST IT")
        return RK.deck(b, o2)

    # ------------------------------------------------------------------------------------------------ 2–4 · drei, die nicht warteten
    def s_zehmisch(self, ta):
        b = RK.kb(self.RK.still("m_heiligabend", 896.0), 1.08 + 0.07 * ease(ramp(ta, 1852.2, 1856.1)), 0.5, 0.5); o = Overlay(None)
        KG.tafel(o, "KURT ZEHMISCH", "24 DECEMBER 1914", auf(ta, 1853.0, 1855.9, 0.35))
        RK.leiste(o, (960, 80), "DIDN'T WAIT UNTIL HE LIKED THE ENEMY", auf(ta, 1853.4, 1855.9, 0.35), 28, AMBER); return RK.deck(b, o)
    def s_zigarren(self, ta):
        b = self.RK.live("q_messines", 1224.8 + (ta - 1855.7)); o = Overlay(None)
        KG.tafel(o, "A BOX OF CIGARS", "25 DECEMBER 1914 · MESSINES", auf(ta, 1856.1, 1860.6, 0.35))
        RK.leiste(o, (960, 80), "DIDN'T WAIT UNTIL HE WASN'T AFRAID", auf(ta, 1857.4, 1860.6, 0.35), 28, AMBER); return RK.deck(b, o)
    def s_hand(self, ta):
        b = self.RK.live("r_hand", 1346.6 + 0.8 * (ta - 1860.4)); o = Overlay(None)
        KG.tafel(o, "JOSEF WENZL · 18", "FROM SCHWANDORF · 26 DECEMBER 1914", auf(ta, 1860.7, 1865.4, 0.35))
        RK.leiste(o, (960, 80), "DIDN'T WAIT UNTIL THE HATRED WAS GONE", auf(ta, 1862.4, 1865.4, 0.35), 28, AMBER); return RK.deck(b, o)
    def s_drei(self, ta):
        b = RK.grund().copy(); o = Overlay(None); warm = ramp(ta, 1868.4, 1869.6)
        for k, (key, s_, d_) in enumerate(DREI):
            a = ramp(ta, 1865.0 + 0.25 * k, 1865.6 + 0.25 * k); x0 = 150 + 560 * k; y0 = 330.0
            b = RK.karte(b, self.RK.still(*key), (x0, y0, x0 + 500, y0 + 281), a, glut=warm)
            o.text((x0 + 250, y0 + 300), s_, "Inter-Bold.otf", 24, AMBER if warm > 0.5 else TEXT, a, "m", 2.0); o.text((x0 + 250, y0 + 336), d_, "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 2.0)
        e = auf(ta, 1865.5, 1868.3, 0.35)
        if e > 0: o.text((960, 190), "EVERY ONE OF THEM COULD HAVE DONE OTHERWISE", "Inter-Bold.otf", 32, (150, 156, 168), e, "m", 2.0)
        e = auf(ta, 1868.4, 1872.5, 0.35)
        if e > 0:
            o.text((960, 170), "THEY CHOSE THE GOOD ANYWAY", "Inter-Bold.otf", 44, AMBER, e, "m", 3.0)
            o.text((960, 236), "AGAINST THEIR OWN FEELINGS", "Inter-Medium.otf", 24, HASS, e * ramp(ta, 1870.45, 1870.9), "m", 3.0)
        e1 = auf(ta, 1872.7, 1877.5, 0.35); e2 = auf(ta, 1874.35, 1877.5, 0.35); e3 = auf(ta, 1875.8, 1877.5, 0.35)
        if e1 > 0: o.text((960, 760), "NOT RECKLESSNESS", "Inter-Bold.otf", 30, (150, 156, 168), e1 * (1 - 0.5 * ramp(ta, 1874.3, 1874.8)), "m", 3.0)
        if e2 > 0: o.text((760, 830), "COURAGE", "Inter-Bold.otf", 48, AMBER, e2, "m", 5.0)
        if e3 > 0: o.text((1180, 830), "REAL STRENGTH", "Inter-Bold.otf", 48, AMBER, e3, "m", 4.0)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 6 · der Wendepunkt
    def s_wende(self, ta):
        b = RK.grund().copy(); o = Overlay(None); w = ease(ramp(ta, 1880.6, 1884.6)); g = ramp(ta, 1880.4, 1883.8)
        for k in range(10): o.dot((960, 470), 40 + 30 * k * g, AMBER, 0.05 * g)
        feind(o, 4, 0.35 + 0.35 * math.sin(ta * 2.0) * (1 - w), ramp(ta, 1876.9, 1877.6) * (1 - 0.85 * w), ort=(960.0, 450.0), gr=2.4 * (1 - 0.25 * w))
        e = auf(ta, 1877.6, 1880.6, 0.35)
        if e > 0: RK.leiste(o, (960, 760), "THE REAL TURNING POINT", e, 36, TEXT)
        e = auf(ta, 1880.5, 1885.4, 0.35)
        if e > 0:
            o.text((960, 760), "ONLY THROUGH THE GOOD DEED", "Inter-Bold.otf", 40, AMBER, e, "m", 3.0)
            o.text((960, 830), "THE EVIL INSIDE YOU BEGINS TO GIVE WAY", "Inter-Medium.otf", 26, WARM, e * ramp(ta, 1882.0, 1882.6), "m", 2.5)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 7/8 · was danach in den Briefen steht
    def s_miles(self, ta):
        b = RK.kb(self.RK.still("s_ruhe", 1521.5), 1.04 + 0.06 * ease(ramp(ta, 1884.6, 1891.6)), 0.5, 0.5); o = Overlay(None)
        RK.leiste(o, (960, 70), "WHAT HAPPENED NEXT", auf(ta, 1885.3, 1888.4, 0.35), 32, AMBER, sub="IS IN THE LETTERS THEY WROTE AFTERWARD")
        zbox(o, ta, self.z_m, 900.0, 40, auf(ta, 1888.3, 1891.6, 0.35), col=AMBER, kopf="CAPT. ROBERT MILES · HIS LETTER", fnt="Inter-SemiBold.otf")
        return RK.deck(b, o)
    def s_bairns(self, ta):
        b = RK.kb(self.RK.still("u_schicksale", 1662.0), 1.03 + 0.05 * ease(ramp(ta, 1890.8, 1896.4)), 0.5, 0.5); o = Overlay(None)
        zbox(o, ta, self.z_b, 900.0, 46, auf(ta, 1891.4, 1896.4, 0.35), col=AMBER, kopf="BRUCE BAIRNSFATHER · THAT DAY")
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 9 · die Kette
    def s_kette(self, ta):
        b = RK.grund().copy(); o = Overlay(None)
        # das Schema: gute Tat -> besseres Gefuehl -> naechste gute Tat (tritt ab 1901,9 nach oben zurueck)
        hoch = ease(ramp(ta, 1901.6, 1902.6)); y = 520.0 - 360.0 * hoch; k = 1.0 - 0.45 * hoch
        for i, (s_, t0, col) in enumerate((("THE GOOD DEED", 1896.0, AMBER), ("A BETTER FEELING", 1897.2, WARM), ("THE NEXT GOOD DEED", 1899.1, AMBER))):
            e = ramp(ta, t0, t0 + 0.45) * k * (1 - ramp(ta, 1912.8, 1913.8))
            if e <= 0: continue
            x = 420 + 540 * i; o.plate((x - 210, y, x + 210, y + 66), 0.88 * e, border=(150, 120, 70)); o.text((x, y + 17), s_, "Inter-Bold.otf", 28, col, e, "m", 2.5)
            if i > 0: o.line([(x - 330, y + 33), (x - 222, y + 33)], AMBER, 3.0, e); o.line([(x - 236, y + 22), (x - 222, y + 33), (x - 236, y + 44)], AMBER, 3.0, e)
        # die Kette aus drei Bildern: jedes groesser als das vorige
        if ta >= 1902.2:
            x = 120.0; yb = 820.0; xs = []
            for i, (key, s_, t0, bw) in enumerate(KETTE):
                a = ramp(ta, t0, t0 + 0.5); s = 1.0 + 0.04 * ease(ramp(ta, t0, 1914.8)); w_ = bw * s; h_ = w_ * 9 / 16
                if a > 0:
                    b = RK.karte(b, self.RK.still(*key), (x, yb - h_, x + w_, yb), a, glut=0.6 + 0.4 * ramp(ta, 1909.1, 1910.0))
                    o.text((x + w_ / 2, yb + 18), s_, "Inter-Bold.otf", 24 if i < 2 else 28, AMBER, a, "m", 2.0)
                    if i > 0:
                        xa = xs[-1] + 14; xb = x - 14; ym = yb - 0.5 * h_ + 20; u = ease(ramp(ta, t0 - 0.4, t0 + 0.2))
                        o.line([(xa, ym), (xa + (xb - xa) * u, ym)], AMBER, 4.0, a); o.line([(xb - 14, ym - 11), (xb, ym), (xb - 14, ym + 11)], AMBER, 4.0, a * ramp(u, 0.9, 1.0))
                xs.append(x + w_); x = x + w_ + 110
        e = auf(ta, 1909.2, 1914.9, 0.4)
        if e > 0: o.text((960, 900), "THAT'S HOW GOOD TAKES ROOT", "Inter-Bold.otf", 34, AMBER, e, "m", 3.0)
        e = auf(ta, 1911.3, 1914.9, 0.4)
        if e > 0: o.text((960, 960), "ONE DECISION AT A TIME", "Inter-Medium.otf", 28, WARM, e, "m", 4.0)
        r = RK.deck(b, o); w = ease(ramp(ta, 1913.9, 1914.8))
        return RK.mische(r, WW.karte_rgb(self.R), w) if w > 0 else r

    def frame(self, t):
        return self.folge(t + self.A0)

if __name__ == "__main__":
    drei.run(Szene())
