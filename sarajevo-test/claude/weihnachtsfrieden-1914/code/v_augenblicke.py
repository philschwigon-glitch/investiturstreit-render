"""v · Der Hass war noch da (Sprecherdatei v3, 29:18,2–30:37,7; A0 = 1758,2, DUR = 79,5): „So erzaehlt man es meist – einen Tag vergassen sie den Hass“;
die Briefe sagen etwas anderes: Zehmischs Befehl fuenf Tage nach dem Angriff, am Weihnachtsmorgen zuerst die Toten, Stunden vorher „Wahnsinn“, die Maenner
am Christbaum „die verhasstesten Feinde“. Woher der Hass kam (Zeitungen, Stricke, Befehl um 1 Uhr nachts); Hass kann etwas verlangen, aber nicht fuer
dich tun; jeder hat eine Wahl; Schuss um Schuss setzt er sich fest; die Generaele befahlen nie ein Gefuehl, nur das Schiessen – die Tat zieht das Gefuehl nach.
(Dateiname/Klasse bleiben wegen des Renderaufrufs; Inhalt neu fuer den Text v3. Plan: quellen/plan-schluss-v3.md.)

ZEITEN (Filmsekunden, quellen/wortzeiten-v3-schluss.txt; Pausenenden in Klammern, silencedetect −32 dB / 0,18 s):
 1759,21 this story usually gets told like this · 1762,35 for one day, people forgot their hatred (–1764,98) · 1765,88 that's not what any of their letters say
 (–1767,96) · 1767,99 Zehmisch gave his order five days after his own men had been attacked (–1772,68) · 1773,32 on Christmas morning, the first thing the men did
 was bury their dead (–1777,18) · 1777,80 and just a few hours earlier, Wenzl would have called the whole thing madness (–1782,03) · 1782,69 the men he ended up
 standing with around that Christmas tree, he himself calls the most hated enemies (–1788,57) · 1789,24 so the hatred was still there when they climbed out
 (–1791,89) · 1792,58 how had it gotten so big in the first place (–1794,89) · 1795,57 it wasn't just the newspapers, the ropes, and an order read out at one in
 the morning (–1800,28) · 1800,83 hatred, evil, can demand something from you (–1803,97) · 1804,47 but it can't do it for you (–1805,97) · 1806,59 in the end,
 every single person always has a choice (–1809,97) · 1810,51 do you give in to that feeling, or do you decide against it (–1813,54) · 1814,11 if you let the
 bad feeling turn into a deed, you give it room (–1817,77) · 1818,15 shot after shot, day after day, until it takes hold (–1822,11) · 1822,56 in the trench ·
 1823,74 and inside you (–1824,75) · 1825,50 the generals understood exactly how this works (–1828,34) · 1828,80 their orders never told the men what to feel
 (–1831,20) · 1831,68 they ordered them to start shooting again (–1833,89) · 1834,40 because the deed pulls the feeling along behind it (–1837,22; Grenze 1837,7).

BLOECKE (weiche Ueberblendungen; Rueckblicke ueber rueck.py OHNE deren Schrift, jede fremde Szene einmal geladen; lebend: p, r, j – je EIN Block):
 0 1758,2–1768,3  der Brief im leeren Unterstand (Fortsetzung von u_schicksale, dieselbe Kamera brief_cam); Zitat „FOR ONE DAY …“ im Takt, tritt grau zurueck;
                  „THEIR LETTERS“ mit den vier Schreibern.
 1 1768,3–1773,0  Standbild m_heiligabend 896,0 (Zehmisch schreibt den Befehl), langsam naeher; kleine Zeitleiste 19 DEC (rot) -> 24 DEC (Bernstein), „5 DAYS“.
 2 1773,0–1777,5  p_weihnachtstag lebend 1119,6 -> 1123,5 (Tempo 0,85): Graeberreihen, beide Seiten begraben ihre Toten; Tafel 25 DECEMBER 1914 · CHRISTMAS MORNING.
 3 1777,5–1782,3  Standbild q_messines 1268,0 (26. 12., 3 Uhr nachts: die Abloesung geht in die Stellung, Wenzl hoert davon), langsam naeher; Wort „MADNESS“ rot, „A FEW HOURS EARLIER“.
 4 1782,3–1792,4  r_hand lebend 1368,4 -> 1376,5 (Tempo 0,8): der Kreis um den Christbaum; Zitat „THE MOST HATED ENEMIES“ im Takt; ab 1789,2 roter Rand
                  und das Feindbild-Zeichen „STILL THERE“.
 5 1792,4–1800,5  dunkler Grund: das Feindbild-Zeichen waechst Stufe um Stufe („HOW HAD IT GOTTEN SO BIG?“); drei gerahmte Standbilder auf ihr Wort:
                  der Zeitungsausschnitt „Der Feind“ (zeitung.blatt, derselbe wie in a_brief – ohne a_brief zu laden), Stricke (e_lechfeld 188,5 – als festes Bild data/rueck_stricke.jpg,
                  weil e_lechfeld zum Laden ~200 s und ~11 GB braucht),
                  Befehl um 1 Uhr nachts (g_befehl 309,0).
 6 1800,5–1814,4  RUNDE 17 (Vorgabe quellen/runde16-finale.md, Abschnitt 1; statt Haende am Tisch + GIVE IN/DECIDE-Tafeln): finale.Bucht – ein Soldat
                  eng an der Brustwehr, kalter grauer Frostmorgen, ruhige nahe Kamera; „do you give in“: er duckt sich und legt an (1809,9–1811,8);
                  „or do you decide against it“: er setzt ab und legt das Gewehr auf die Saecke (1812,1–1813,95), die Haende bleiben darauf. Keine Schrift.
 8 1814,4–1825,2  j_rache lebend (508,0 + 0,64 · (t − 1813,8)): das Feld voller Holzkreuze, unveraendert, aber OHNE Worte, roten Rand und Feindbild-Zeichen.
 9 1825,2–1837,7  RUNDE 17 (Abschnitt 2; statt Karte/Papiere/Schema): dieselbe Bucht, vier Mann an der Brustwehr, der Unteroffizier gibt den Befehl
                  (Arm 1831,4–1833,6), sie legen an (1831,9–1833,5) und schiessen (1833,1 · 1833,8 · 1834,6 · 1835,3 · 1836,4); w_kain setzt bei 1837,7 bildgleich fort.

ANNAHMEN: Alle Rueckblicke sind unveraenderte Bilder der frueheren Szenen (ohne deren Schrift). Daten: Angriff 19. 12., Befehl Zehmischs 24. 12. (m_heiligabend),
Begraebnis am Morgen des 25. 12. (p_weihnachtstag), „ein paar Stunden vorher“ = Nacht zum 26. 12. (q_messines 1279: „a few hours earlier he'd still have called
it madness“), Christbaum 26. 12. (r_hand). Die drei Papiere geben nur Worte des Sprechers aus t_befehle wieder (28. 12. Befehl an R.I.R. 16, 29. 12. Erlass der
Heeresleitung, Weihnachten 1915 Artilleriefeuer) – keine Faksimiles. Die Haende gehoeren niemand Bestimmtem; der rote Faden ist ein Bildzeichen fuer den Hass.
Runde 17: Soldat, Unteroffizier, Befehlsgeste und Schussfolge in 6/9 sind gestellt (namenlose Maenner, Stellung vor Messines; siehe finale.py). Die vier Schreiber unter „THEIR LETTERS“ sind die Briefe/Tagebuecher, aus denen
der Film zitiert (Wenzl, Zehmisch, Miles, Bairnsfather)."""
import math
import numpy as np
from PIL import Image
import drei, gemein as KG, front, w_welt as WW, rueck as RK, zeitung as ZT, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM
from r_hand import worte, zbox, schild
from g_befehl import zitat
from e_lechfeld import feind
from u_schicksale import brief_cam

ROT, HELL, KHAKI_T = KG.ROT_T, (206, 212, 224), KG.KHAKI_T
HASS = (255, 120, 104)
W, H = drei.W, drei.H
auf = RK.auf
STILL = {"m_heiligabend": (896.0,), "q_messines": (1268.0, 1300.0), "g_befehl": (309.0,)}
LEBEND = ("p_weihnachtstag", "r_hand", "j_rache")
J0, JT = 508.0, 0.64                                                                                    # j_rache: Schuesse und Kreuze (ohne den Briten am Kreuz)
KARTEN3 = ((None, "THE NEWSPAPERS", 1796.55), ("rueck_stricke.jpg", "THE ROPES", 1797.35), (("g_befehl", 309.0), "AN ORDER · ONE IN THE MORNING", 1798.2))


def schema(o, ta, um=0.0, a=1.0):
    """THE DEED zieht THE FEELING hinter sich her (ab 1834,4); um 0..1 = Farbe rot -> Bernstein („it works the other way, too“)."""
    if a <= 0.004: return
    u = ramp(ta, 1834.4, 1841.0); xd = 760.0 + 330.0 * u; lag = ramp(ta, 1835.3, 1841.8); xf = 440.0 + 330.0 * lag; y = 640.0
    col = tuple(int(ROT[k] * (1 - um) + AMBER[k] * um) for k in range(3)); col2 = tuple(int(HASS[k] * (1 - um) + (255, 214, 150)[k] * um) for k in range(3))
    zug = 1.0; sag = 22.0 * (1.0 - ramp(xd - xf, 300.0, 340.0))
    P = [(xf + 120 + (xd - 120 - xf - 120) * s, y + 30 + sag * math.sin(math.pi * s)) for s in np.linspace(0, 1, 14)]
    o.line(P, col, 3.0, 0.8 * a * zug)
    o.plate((xd - 120, y, xd + 120, y + 62), 0.9 * a, border=col); o.text((xd, y + 15), "THE DEED", "Inter-Bold.otf", 28, col, a, "m", 3.0)
    o.plate((xf - 120, y, xf + 120, y + 62), 0.75 * a, border=tuple(int(c * 0.7) for c in col2)); o.text((xf, y + 15), "THE FEELING", "Inter-Bold.otf", 26, col2, 0.85 * a, "m", 2.5)
    o.line([(xd + 130, y + 31), (xd + 160, y + 31)], col, 3.0, 0.6 * a); o.line([(xd + 150, y + 22), (xd + 162, y + 31), (xd + 150, y + 40)], col, 3.0, 0.6 * a)


class Szene:
    name = "v_augenblicke"; A0 = 1758.2; DUR = 79.5; out = "v_augenblicke.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self._W = None
        self.RK = RK.Rueck(R, STILL, LEBEND)
        e = drei.Geo(); e.box((0, 0, -9.0), (0.01, 0.01, -8.99), (0, 0, 0)); self.leer = (R.mesh(e), np.eye(4))
        self.z0 = [worte("“FOR ONE DAY,", 1762.35, 1763.1), worte("PEOPLE FORGOT THEIR HATRED.”", 1763.45, 1764.9)]
        self.z1 = [worte("“THE MOST HATED", 1786.35, 1787.4), worte("ENEMIES”", 1787.6, 1788.4)]
        # Runde 17 (Vorgabe quellen/runde16-finale.md): 6 Haende/7 GIVE IN–DECIDE -> s_mann (finale.Bucht, ein Soldat an der Brustwehr);
        # 8 j_rache ohne Schrift/roten Rand/Feindbild-Zeichen ab 1814,4; 9 Karte/Papiere/Schema -> s_reihe (dieselbe Bucht, Schussbefehl; laeuft in w_kain weiter)
        self.folge = RK.Folge([(1758.2, self.s_brief, None), (1768.3, self.s_befehl, "m_heiligabend"), (1773.0, self.s_tote, "p_weihnachtstag"),
                               (1777.5, self.s_wahnsinn, "q_messines"), (1782.3, self.s_baum, "r_hand"), (1792.4, self.s_woher, None), (1800.5, self.s_mann, None),
                               (1814.4, self.s_schuss, "j_rache"), (1825.2, self.s_reihe, None)],
                              (0.5, 0.45, 0.45, 0.45, 0.5, 0.5, 0.4, 0.5))

    @property
    def W(self):
        """Die Schlusswelt (finale.Welt) – erst bauen, wenn sie gebraucht wird (~25 s, ~3,4 GB)."""
        if self._W is None: import finale; self._W = finale.Welt(self.R, self.F)
        self.R.ctx.__enter__(); return self._W

    def ao(self, cam):
        if drei.LOOK: R = self.R; R.ao_rad = float(np.clip(0.22 * cam.dist, 0.05, 0.9)); nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_

    # ------------------------------------------------------------------------------------------------ 0 · der Brief
    def s_brief(self, ta):
        R, F = self.R, self.F; cam = brief_cam(F, ta); self.ao(cam); F.nachtlicht(0.9); R.sonne(())
        F.bild(cam, ta, innen=1.0, fern=0.0, linie=0.0, schrift=1.0, fig=self.leer, kerze=0.62); b = R.end(None, bloom=0.8, thr=0.8, vig=0.55, fade=1.0)
        o = Overlay(None); a = auf(ta, 1759.0, 1768.6, 0.5); grau = ramp(ta, 1765.9, 1766.8)
        if a > 0:
            # Runde 14: Kasten oben ueber dem Brief (frueher y 300–500 genau ueber den deutschen Briefzeilen; der Brief liegt hier etwa bei y 245–810)
            o.plate((480, 28, 1440, 228), 0.80 * a); o.text((960, 50), "THIS STORY USUALLY GETS TOLD LIKE THIS", "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 2.5)
            col = tuple(int(HELL[k] * (1 - grau) + (120, 126, 138)[k] * grau) for k in range(3)); zitat(o, ta, self.z0, 960.0, 158.0, 46, col, a * (1 - 0.35 * grau), "Inter-SemiBold.otf")
        e = auf(ta, 1766.0, 1768.6, 0.45)
        if e > 0:
            o.plate((610, 852, 1310, 992), 0.84 * e, border=(150, 120, 70)); o.text((960, 868), "THAT'S NOT WHAT THEIR LETTERS SAY", "Inter-Bold.otf", 28, AMBER, e, "m", 2.0)   # Runde 14: unter den Brief
            o.text((960, 932), "WENZL · ZEHMISCH · MILES · BAIRNSFATHER", "Inter-Medium.otf", 19, TEXT_DIM, e * ramp(ta, 1766.6, 1767.2), "m", 2.5)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 1–4 · was in den Briefen steht
    def leiste5(self, o, ta):
        """Kleine Zeitleiste 19.–24. 12.: der Angriff (rot), Zehmischs Befehl (Bernstein), Klammer 5 DAYS."""
        a = auf(ta, 1768.5, 1773.2, 0.4)
        if a <= 0: return
        x0, x1, y = 1180.0, 1760.0, 930.0; X = lambda d: x0 + (x1 - x0) * (d - 19.0) / 5.5
        o.plate((x0 - 70, y - 120, x1 + 60, y + 70), 0.84 * a); o.line([(x0, y), (x1, y)], (120, 132, 150), 3.0, a)
        for d in range(19, 25): o.line([(X(d), y - 7), (X(d), y + 7)], (150, 160, 176), 2.0, a); o.text((X(d), y + 14), str(d), "Inter-Medium.otf", 17, TEXT_DIM, a, "m", 1.0)
        o.text((x0 - 24, y - 10), "DEC", "Inter-Bold.otf", 17, TEXT_DIM, a, "r", 1.0)
        e1 = ramp(ta, 1770.4, 1770.9) * a; o.dot((X(19.0), y), 9, ROT, e1, outline=(16, 18, 24)); o.text((X(19.0) - 10, y - 100), "HIS MEN ATTACKED", "Inter-Bold.otf", 20, ROT, e1, "l", 1.5)
        e2 = ramp(ta, 1768.9, 1769.4) * a; o.dot((X(24.0), y), 9, AMBER, e2, outline=(16, 18, 24)); o.text((X(24.0), y - 100), "HIS ORDER", "Inter-Bold.otf", 22, AMBER, e2, "r", 1.5)
        u = ramp(ta, 1769.9, 1770.9); xm = X(19.0) + (X(24.0) - X(19.0)) * u; yb = y - 26
        if u > 0: o.line([(X(19.0), yb + 8), (X(19.0), yb), (xm, yb)], TEXT, 2.0, a); o.text(((X(19.0) + X(24.0)) / 2, yb - 30), "5 DAYS", "Inter-Bold.otf", 22, TEXT, a * ramp(u, 0.6, 1.0), "m", 2.0)
        if u >= 1: o.line([(X(24.0), yb + 8), (X(24.0), yb)], TEXT, 2.0, a)
    def s_befehl(self, ta):
        b = RK.kb(self.RK.still("m_heiligabend", 896.0), 1.04 + 0.08 * ramp(ta, 1767.8, 1773.5), 0.5, 0.5); o = Overlay(None); self.leiste5(o, ta)
        KG.tafel(o, "KURT ZEHMISCH", "24 DECEMBER 1914 · HIS ORDER", auf(ta, 1768.6, 1773.2, 0.4)); return RK.deck(b, o)
    def s_tote(self, ta):
        b = self.RK.live("p_weihnachtstag", 1119.6 + 0.85 * (ta - 1772.6)); o = Overlay(None)
        e = auf(ta, 1773.2, 1777.8, 0.4)
        if e > 0: o.plate((560, 60, 1360, 210), 0.84 * e); o.text((960, 78), "25 DECEMBER 1914", "Inter-Bold.otf", 52, AMBER, e, "m", 3.0); o.text((960, 156), "CHRISTMAS MORNING", "Inter-Medium.otf", 24, TEXT, e, "m", 3.0)
        RK.leiste(o, (960, 880), "THEY BURY THEIR DEAD", auf(ta, 1774.9, 1777.8, 0.4), 30, HELL); return RK.deck(b, o)
    def s_wahnsinn(self, ta):
        b = RK.kb(self.RK.still("q_messines", 1268.0), 1.03 + 0.07 * ramp(ta, 1777.0, 1782.8), 0.5, 0.5); o = Overlay(None)
        KG.tafel(o, "26 DECEMBER 1914 · NIGHT", "A FEW HOURS EARLIER", auf(ta, 1777.8, 1782.6, 0.4))
        e = auf(ta, 1780.6, 1782.7, 0.35)
        if e > 0: o.plate((700, 150, 1220, 270), 0.84 * e, border=(150, 60, 52)); o.text((960, 168), "“MADNESS”", "Inter-Bold.otf", 64, HASS, e, "m", 4.0)
        return RK.deck(b, o)
    def s_baum(self, ta):
        b = self.RK.live("r_hand", 1368.4 + 0.8 * (ta - 1782.3)).astype(np.float32); rot = ramp(ta, 1789.2, 1790.6); b = RK.rand_rot(b, rot, staerke=0.45)
        o = Overlay(None); KG.tafel(o, "26 DECEMBER 1914", "AROUND THE CHRISTMAS TREE", auf(ta, 1782.6, 1786.3, 0.4))
        zbox(o, ta, self.z1, 880.0, 54, auf(ta, 1786.0, 1792.7, 0.4), col=HASS, kopf="JOSEF WENZL · HIS LETTER, 28 DEC. 1914")
        e = auf(ta, 1789.3, 1792.9, 0.45)
        if e > 0: feind(o, 4, 0.5 + 0.5 * math.sin(ta * 2.2), e, ort=(170.0, 160.0), gr=1.3); o.text((170, 290), "STILL THERE", "Inter-Bold.otf", 30, HASS, e * ramp(ta, 1789.6, 1790.2), "m", 4.0)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 5 · woher der Hass kam
    def s_woher(self, ta):
        b = RK.grund().copy(); o = Overlay(None)
        st = 1 + int(min(3, max(0, (ta - 1792.6) / 0.7))); g = 1.4 + 0.5 * ramp(ta, 1792.6, 1795.3); y = 330.0 - 120.0 * ramp(ta, 1795.0, 1796.3)
        feind(o, st, 0.5 + 0.5 * math.sin(ta * 2.0), ramp(ta, 1792.2, 1792.9), ort=(960.0, y), gr=g * (1 - 0.35 * ramp(ta, 1795.0, 1796.3)))
        e = auf(ta, 1792.6, 1796.0, 0.35)
        if e > 0: o.text((960, 560), "HOW HAD IT GOTTEN SO BIG?", "Inter-Bold.otf", 40, TEXT, e, "m", 3.0)
        if ta >= 1796.2:                                                                                 # erst ab hier fremde Standbilder (keine fremde Szene waehrend der Blende 1792,4)
            for k, (key, s_, t0) in enumerate(KARTEN3):
                a = ramp(ta, t0, t0 + 0.4)
                if a <= 0: continue
                x0 = 150 + 560 * k; y0 = 400 + 14 * (1 - a)
                if key is None:                                                                           # die Zeitung: derselbe Ausschnitt „Der Feind“ wie in a_brief (zeitung.py)
                    im, pad = ZT.blatt(); sk = 500.0 / (im.size[0] / drei.QS - 2 * pad); im2 = im.resize((int(im.size[0] * sk), int(im.size[1] * sk)), Image.LANCZOS)
                    blase.einsetzen(o, im2, x0 - pad * sk, y0 - pad * sk, a)
                else: b = RK.karte(b, RK.datei(key) if isinstance(key, str) else self.RK.still(*key), (x0, y0, x0 + 500, y0 + 281), a, rahmen=(150, 70, 60))
                o.text((x0 + 250, y0 + 304), s_, "Inter-Bold.otf", 24, ROT, a, "m", 2.0)
        return RK.deck(b, o)

    # ------------------------------------------------------------------------------------------------ 6/7 · Runde 17: ein Soldat an der Brustwehr, die Wahl ueber die Haltung
    def s_mann(self, ta):
        """1800,5–1814,4 (finale, Abschnitt 1): Hass kann verlangen, nicht tun; die Wahl: anlegen (1809,9–1811,8) oder absetzen und das Gewehr auf die Saecke legen (1812,1–1813,95)."""
        W = self.W; W.bucht.bild1(ta); b = self.R.end(None, bloom=0.42, thr=1.0, vig=0.36, fade=1.0); return np.asarray(b)

    def s_schuss(self, ta):
        """Das Feld voller Holzkreuze (j_rache, unveraendert) – Runde 17: ohne Worte, ohne roten Rand, ohne das Feindbild-Zeichen von j_rache (Vorgabe: keine Textboxen)."""
        import importlib; jr = importlib.import_module("j_rache"); alt = jr.feind; jr.feind = lambda *a, **k: None
        try: b = self.RK.live("j_rache", J0 + JT * (ta - 1813.8))
        finally: jr.feind = alt
        return np.asarray(b)

    # ------------------------------------------------------------------------------------------------ 9 · Runde 17: die Generaele – der Schussbefehl in der Bucht
    def s_reihe(self, ta):
        """1825,2–1837,7 (finale, Abschnitt 2, erster Teil): vier Mann an der Brustwehr, der Unteroffizier gibt den Befehl, sie schiessen. w_kain setzt bei 1837,7 bildgleich fort."""
        W = self.W; W.bucht.bild2(ta); return np.asarray(self.R.end(None, bloom=0.42, thr=1.0, vig=0.36, fade=1.0))

    def frame(self, t):
        return self.folge(t + self.A0)

if __name__ == "__main__":
    drei.run(Szene())
