"""w05 · Lage (5:44,8–6:10,8): niemand sagt ihnen, wohin es geht – der Plan, Frankreich in sechs Wochen zu schlagen, ist gescheitert – eine Linie von den
Alpen bis zur Nordsee – an der Kueste haben die Belgier ihr Land ueberflutet – fuer den Durchbruch zum Meer bleibt ein Punkt: Ypern – davor, an einer
Wegkreuzung, Gheluvelt. EINE durchgehende Kartenfahrt (platz.ZoomKarte, je Bild neu gezeichnet); am Ende steht die Karte nah auf Gheluvelt.
Zeiten = Sekunden der Aufnahme nach quellen/wortzeiten-178-614s.json. ta = t + A0."""
import math
import numpy as np
import drei, gemein as KG, platz, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224); BLAU = (96, 150, 220); STRASSE = (150, 160, 178)
K = KG.Karte1914
LILLE = (3.06, 50.63); YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); PARIS = (2.35, 48.86)
# Westfront Ende 1914, grob – derselbe Verlauf wie WESTFRONT in w01_brief.py (dort nachzulesen), hier von Sueden nach Norden gezeichnet
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
# ANGENOMMEN / grob: Vormarsch des rechten Fluegels (Sinnbild fuer den Plan), ueberflutetes Gebiet an der Yser (Nieuwpoort–Diksmuide), Fluesse, Strassen, Orte
PLAN = [(6.08, 50.78), (5.30, 50.72), (4.40, 50.76), (3.85, 50.42), (3.45, 49.92), (3.25, 49.42), (3.12, 49.05)]
FLUT = [(2.722, 51.150), (2.775, 51.146), (2.835, 51.100), (2.880, 51.050), (2.885, 51.020), (2.850, 51.012), (2.815, 51.050), (2.770, 51.095), (2.725, 51.125)]
YSER = [(2.745, 51.155), (2.760, 51.120), (2.800, 51.085), (2.845, 51.045), (2.862, 51.030), (2.820, 50.985), (2.760, 50.950), (2.690, 50.925), (2.620, 50.910), (2.560, 50.880)]
LYS = [(2.62, 50.64), (2.75, 50.665), (2.88, 50.69), (2.95, 50.735), (3.00, 50.765), (3.06, 50.775), (3.12, 50.790), (3.20, 50.810), (3.265, 50.828), (3.40, 50.87), (3.55, 50.95)]
ORTE = {"YPRES": YPERN, "LILLE": LILLE, "MENIN": (3.121, 50.796), "ROUBAIX": (3.18, 50.69), "ARMENTIÈRES": (2.88, 50.688), "COURTRAI": (3.265, 50.828), "DUNKIRK": (2.377, 51.034), "NIEUPORT": (2.75, 51.13), "DIXMUDE": (2.865, 51.033),
        "OSTEND": (2.92, 51.225), "ROULERS": (3.125, 50.945), "COMINES": (3.008, 50.765), "ZONNEBEKE": (2.987, 50.873), "ZANDVOORDE": (2.98, 50.812), "BECELAERE": (3.025, 50.853), "MESSINES": (2.897, 50.765), "GHELUVELT": GHEL}
STRASSEN = [["YPRES", "GHELUVELT", "MENIN", "COURTRAI"], ["ZANDVOORDE", "GHELUVELT", "BECELAERE"], ["YPRES", "ZONNEBEKE", "ROULERS"], ["YPRES", "MESSINES", "ARMENTIÈRES", "LILLE"], ["LILLE", "ROUBAIX", "COURTRAI"],
            ["LILLE", "COMINES", "ZANDVOORDE"], ["YPRES", "DIXMUDE", "NIEUPORT", "OSTEND"], ["DUNKIRK", "NIEUPORT"]]
WEG = [LILLE, (3.045, 50.70), (3.008, 50.765), (2.985, 50.805), GHEL]                       # Wenzls Weg Lille -> Gheluvelt (ueber Comines; ANGENOMMEN)
KEYS = [(344.8, 3.25, 50.45, 4.4), (346.9, 3.35, 50.36, 5.0), (349.4, 4.55, 49.22, 15.0), (354.7, 4.50, 49.27, 14.0), (356.8, 2.93, 50.93, 2.35), (364.0, 2.93, 50.90, 2.05), (366.5, 3.00, 50.765, 1.02), (368.3, 3.00, 50.772, 0.92),
        (370.5, 2.994, 50.829, 0.34), (370.9, 2.994, 50.829, 0.335)]

def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def teil(Q, u):
    """Linienzug (Pixel) bis zum Anteil u der Laenge; Rueckgabe (Punkte, Endpunkt, Richtung am Ende)."""
    Q = np.asarray(Q, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); e = s[-1] * float(np.clip(u, 0, 1))
    p = np.array((np.interp(e, s, Q[:, 0]), np.interp(e, s, Q[:, 1]))); e0 = max(0.0, e - 0.03 * s[-1] - 1.0); p0 = np.array((np.interp(e0, s, Q[:, 0]), np.interp(e0, s, Q[:, 1]))); v = p - p0; n = np.linalg.norm(v)
    return [tuple(q) for q in Q[s < e]] + [tuple(p)], p, (v / n if n > 1e-6 else np.array((1.0, 0.0)))
def c4(col, a): return (*col, int(round(255 * min(1.0, max(0.0, a)))))
def spitze(d, p, v, gr, col):
    n = np.array((-v[1], v[0])); d.polygon([tuple(p + v * gr), tuple(p - v * gr * 0.6 + n * gr * 0.8), tuple(p - v * gr * 0.6 - n * gr * 0.8)], fill=col)
def punkt(d, p, r, col, rand=None, w=2):
    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col, outline=rand, width=w)

class Szene:
    name = "w05_ypern"; A0 = 344.8; DUR = 26.0; out = "w05_ypern.mp4"
    def __init__(self):
        self.R = drei.Renderer(); self.Z = platz.ZoomKarte(); self.front = KG.glatt(WESTFRONT[::-1], 2); self.plan = KG.glatt(PLAN, 3); self.weg = KG.glatt(WEG, 3)
        self.yser = KG.glatt(YSER, 2); self.lys = KG.glatt(LYS, 2); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.weg, axis=0), axis=1))]); self.weg_s = s / s[-1]

    def frame(self, t):
        ta = t + self.A0; R = self.R; t = ta; lon0, lat0, b = platz.zoomweg(KEYS, t)
        nah = 1 - ramp(b, 2.6, 5.0); nah2 = 1 - ramp(b, 1.1, 1.9)                      # Einzelheiten erst in der Naehe
        u_plan = ease(ramp(t, 347.3, 349.2)); a_plan = 1 - ramp(t, 350.9, 351.9); u_front = float(np.clip((t - 351.4) / 3.1, 0.0, 1.0)); u_front = u_front + 0.12 * math.sin(2 * math.pi * u_front) / (2 * math.pi); a_flut = ramp(t, 357.0, 358.0)
        u_meer = ease(ramp(t, 359.5, 361.1)); a_meer = 1 - ramp(t, 365.6, 366.8); u_weg = ease(ramp(t, 366.5, 369.3)); wl = float(np.interp(u_weg, self.weg_s, self.weg[:, 0])), float(np.interp(u_weg, self.weg_s, self.weg[:, 1]))
        ring = auf(t, 362.9, 365.4, 0.3)
        def extra(d, P, k):
            if nah > 0:                                                                       # Fluesse, Strassen, Orte
                for L in (self.yser, self.lys): d.line([tuple(q) for q in P(L)], fill=c4((58, 84, 122), nah), width=int(round(2.2 * k)), joint="curve")
                for S in STRASSEN: d.line([tuple(q) for q in P([ORTE[n] for n in S])], fill=c4(STRASSE, 0.20 * nah + 0.40 * nah2), width=max(1, int(round((1.4 + 1.2 * nah2) * k))), joint="curve")
                for n, q in ORTE.items():
                    if n in ("YPRES", "LILLE", "GHELUVELT"): continue
                    kl = n in ("ZONNEBEKE", "ZANDVOORDE", "BECELAERE", "COMINES", "MESSINES"); punkt(d, P(q)[0], (3.0 if kl else 4.0) * k, c4((120, 132, 154), nah * (nah2 if kl else 1.0)))
            if a_flut > 0:
                Q = [tuple(q) for q in P(KG.glatt(FLUT + FLUT[:1], 2))]; d.polygon(Q, fill=c4(BLAU, 0.62 * a_flut)); d.line(Q + [Q[0]], fill=c4((150, 196, 255), a_flut), width=int(round(1.6 * k)))
            if u_plan > 0 and a_plan > 0:
                Q, p, v = teil(P(self.plan), u_plan); d.line(Q, fill=c4(GRAU, 0.9 * a_plan), width=int(round(7 * k)), joint="curve"); spitze(d, p, v, 15 * k, c4(GRAU, a_plan))
            if u_front > 0:
                Q, p, v = teil(P(self.front), u_front); d.line(Q, fill=c4(ROT, 1.0), width=int(round(4.0 * k)), joint="curve")
                if u_front < 1: punkt(d, p, 6 * k, c4(ROT, 1.0))
            if u_meer > 0 and a_meer > 0:
                Q, p, v = teil(P(KG.glatt([(3.22, 50.80), (3.02, 50.845), YPERN, (2.66, 50.94), (2.42, 51.04)], 3)), u_meer); s_ = 0.0; Qa = np.array(Q)
                for i in range(0, len(Qa) - 1, 2): d.line([tuple(Qa[i]), tuple(Qa[i + 1])], fill=c4(GRAU, 0.95 * a_meer), width=int(round(5 * k)))
                spitze(d, p, v, 13 * k, c4(GRAU, a_meer))
            for n, q, r_ in (("YPRES", YPERN, 6.5), ("GHELUVELT", GHEL, 5.5)):
                a = nah if n == "YPRES" else nah2
                if a > 0: punkt(d, P(q)[0], r_ * k, c4(HELL, a), c4((10, 15, 25), a), int(2 * k))
            if ring > 0:
                p = P(YPERN)[0]; rr = (17 + 5 * math.sin((t - 362.9) * 2.2)) * k; d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=c4(AMBER, ring), width=int(round(3 * k)))
            if nah2 > 0 and t > 367.0:                                                        # Wegkreuz in Gheluvelt hervorgehoben
                a = ramp(t, 367.2, 367.9) * nah2
                for S in (["YPRES", "GHELUVELT", "MENIN"], ["ZANDVOORDE", "GHELUVELT", "BECELAERE"]): d.line([tuple(q) for q in P([ORTE[n] for n in S])], fill=c4(HELL, 0.75 * a), width=int(round(3.4 * k)), joint="curve")
                punkt(d, P(GHEL)[0], 6.0 * k, c4(HELL, 1.0), c4((10, 15, 25), 1.0), int(2 * k))
            if u_weg > 0:
                Q, p, v = teil(P(self.weg), u_weg); d.line(Q, fill=c4(AMBER, 1.0), width=int(round(4.5 * k)), joint="curve")
            punkt(d, P(LILLE)[0], 5.0 * k, c4(AMBER, 0.75)); punkt(d, P(wl)[0], 8.5 * k, c4(AMBER, 1.0), c4((255, 255, 255), 1.0), int(2 * k))
        im, px = self.Z.bild(lon0, lat0, b, {K.D: (GRAU, 0.85)}, fluesse=("Rhein", "Seine", "Maas", "Schelde"), extra=extra)
        cam = Cam((0, 0, 0), 10.0, 0.0, 30.0); R.begin(cam); o = Overlay(platz.KartenCam(px)); o.im.paste(im.convert("RGBA")); o.used = True
        weit = ramp(b, 5.5, 9.0)
        for (q, s, col, gr) in (((9.6, 50.9), "GERMANY", GRAU, 28), ((2.2, 47.4), "FRANCE", HELL, 28), ((4.75, 50.62), "BELGIUM", HELL, 18), ((-1.4, 52.3), "BRITAIN", HELL, 22)):
            platz.marke(o, px(*q), s, gr, col, 0.85 * weit, sp=4.0)
        mid = nah * (1 - ramp(b, 0.75, 1.0))                                              # Ortsnamen in der mittleren Naehe
        for n in ("DUNKIRK", "NIEUPORT", "DIXMUDE", "ROULERS", "COURTRAI", "MENIN", "ROUBAIX", "ARMENTIÈRES", "OSTEND"):
            q = px(*ORTE[n]); platz.marke(o, (q[0] + 10, q[1] - 1), n, 15, (150, 164, 188), 0.9 * nah * (1 - 0.0 * mid), "l", "Inter-Medium.otf", 1.5)
        for n in ("ZONNEBEKE", "ZANDVOORDE", "BECELAERE", "COMINES", "MESSINES"):
            q = px(*ORTE[n]); platz.marke(o, (q[0] + 10, q[1] - 1), n, 15, (150, 164, 188), 0.9 * nah2 * ramp(b, 0.9, 0.6), "l", "Inter-Medium.otf", 1.5)
        a = weit * auf(t, 347.6, 351.6); q = px(*PARIS); o.dot(q, 5, HELL, a); platz.marke(o, (q[0] - 10, q[1] + 20), "PARIS", 18, HELL, a, "r")
        # ---- 344,8–347,2 Lille: Wenzl
        KG.schild(o, (*LILLE, 0), "WENZL", auf(t, 344.9, 347.6), 80, -70, 28, AMBER, sub="LILLE")
        q = px(*LILLE); platz.marke(o, (q[0] - 12, q[1] + 16), "LILLE", 17, AMBER, ramp(t, 347.5, 348.0) * (1 - weit) * (1 - u_weg * (1 - nah2) if False else 1.0), "r")
        # ---- 347,3–351 der Plan: sechs Wochen – gescheitert
        a = auf(t, 348.9, 351.6, 0.3)
        if a > 0:
            q = px(1.55, 49.95); platz.marke(o, q, "6 WEEKS", 40, TEXT, a, "m", platte=True); z = ramp(t, 349.85, 350.25)
            if z > 0: blase.fein(o, q[0] - 130, q[1] - 12, q[0] + 130, q[1] + 12, lambda d, P: d.line([P(q[0] - 118, q[1] + 6), P(q[0] - 118 + 236 * z, q[1] - 6)], fill=(*ROT, int(255 * a)), width=int(6 * P.k)))
        # ---- 351–354,6 eine Linie von den Alpen bis zur Nordsee
        a = weit * ramp(t, 353.4, 353.9); platz.marke(o, px(9.4, 47.0), "ALPS", 24, TEXT, a, sp=5.0); a = weit * ramp(t, 354.0, 354.5); platz.marke(o, px(3.0, 51.95), "NORTH SEA", 24, TEXT, a, sp=5.0)
        a = nah * (1 - nah2) * ramp(t, 356.2, 356.9); platz.marke(o, px(2.45, 51.22), "NORTH SEA", 18, (150, 164, 188), a, sp=5.0)
        # ---- 357 ueberflutet · 363–368 Ypern · 369,5 Gheluvelt
        KG.schild(o, (2.80, 51.085, 0), "FLOODED", auf(t, 357.3, 360.6), 110, 60, 28, (150, 196, 255), sub="BY THE BELGIANS")
        KG.schild(o, (*YPERN, 0), "YPRES", auf(t, 364.9, 368.6), -70, -70, 30, TEXT)
        q = px(*YPERN); platz.marke(o, (q[0] - 12, q[1] - 16), "YPRES", 18, HELL, ramp(t, 368.5, 369.0), "r")
        KG.schild(o, (*GHEL, 0), "GHELUVELT", ramp(t, 369.4, 369.8), 80, -80, 30, TEXT, sub="A VILLAGE AT A CROSSROADS" if False else None)
        q = px(*wl); platz.marke(o, (q[0] + 16, q[1] + 22), "WENZL", 18, AMBER, ramp(t, 347.5, 348.0) * nah * (1 - weit), "l")
        return R.end(o.im, bloom=0.0, thr=1.0, vig=0.3, fade=KG.blende(t, self.A0, self.A0 + self.DUR, 0.3))

if __name__ == "__main__":
    drei.run(Szene())
