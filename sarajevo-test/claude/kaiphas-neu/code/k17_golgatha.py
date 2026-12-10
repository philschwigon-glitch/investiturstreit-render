"""k17 – Golgatha (21:15,6–22:25,2). Drehbuch Nr. 43–45: neun Uhr, die Tafel in drei Sprachen, zwei andere, Spott der Vorbeigehenden,
die Frauen aus Galilaea sehen von fern zu (Maria aus Magdala; Karte), Mittag: Finsternis, drei Uhr: der Ruf, der Tod.
WUERDE: die Kreuzigung nur aus der Distanz (Hauptkamera 90–520 m), die Kreuze als dunkle Umrisse; kein Annageln (die Umrisse blenden weich
ein), keine Nahaufnahme des Gekreuzigten, kein Blut. Die Lupen zeigen nur Umstehende und schauen VON den Kreuzen WEG.
Annahmen (im Bild dezent gekennzeichnet, wo sie auffallen):
 - Ort = stadt.GOLGATHA (Felssporn im alten Steinbruch vor der Zweiten Mauer, Lage nach der Grabeskirche); drei Kreuze nebeneinander auf dem
   Sporn, Blick zur Strasse/zum Tor (Hinrichtungen an belebten Wegen: Quintilian, Decl. 274) – Stellung und Form der Kreuze frei.
 - Die Aufschrift: Wortlaut nach Mk 15,26 ("Der Koenig der Juden"), drei Sprachen nach Joh 19,20; hebraeische/aramaeische, lateinische und
   griechische Zeile sind REKONSTRUKTION (Tafel sagt es). Die hebraeische Zeile braucht eine Schrift mit hebraeischen Zeichen (DejaVu Sans);
   fehlt sie auf dem Renderrechner, steht dort nur die Sprachangabe.
 - Stundenangaben nach Markus (15,25.33.34): dritte, sechste, neunte Stunde = etwa 9, 12, 15 Uhr; der Sonnenlauf im Bild ist gerafft.
 - "Finsternis ueber dem Land": nur als Bericht der Evangelien gezeigt (Licht geht weich zurueck, duesteres Grau), keine Deutung.
 - Standort der Frauen "von fern" (Mk 15,40): rund 110 m nordwestlich des Felsens, frei gewaehlt; Zahl der Frauen (fuenf) frei.
 - Seine Mutter beim Kreuz: nur Joh 19,25 – als eine Gestalt am Fuss des Felsens, so beschriftet.
 - Spoetter: Mk 15,29–31; Zahl und Stellung der Vorbeigehenden frei.
python3 code/k17_golgatha.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
import k_gemein as KG, innen
from PIL import Image, ImageDraw, ImageFont

A0, A1 = 1275.6, 1345.2     # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "Nine o'clock" 1275,9 … "Then he dies" 1343,2–1344,6
GX, GY = stadt.GOLGATHA
FELS_A = 0.35               # Drehung des Felssporns (wie stadt.golgatha)
ROT_K = (0.78, 0.17, 0.13)
# (Zeit, Azimut, Hoehe) der Sonne: 9 Uhr – Mittag – 15 Uhr (gerafft)
SONNE = [(1275.6, 112.0, 38.0), (1327.0, 172.0, 60.0), (1328.6, 180.0, 61.0), (1331.4, 186.0, 61.0), (1334.2, 243.0, 41.0), (1345.2, 246.0, 39.0)]
HEBR = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def K_16_17(G): return (GX, GY, float(G.h(GX, GY)) + 3.0, 120.0, 215.0, 30.0, 36.0)      # Schlusskamera von k16 (vereinbart)
def K_17_18(G): return (GX, GY, float(G.h(GX, GY)) + 3.0, 520.0, 96.0, 26.0, 36.0)       # Schluss: von Westen ueber Golgatha und die Stadt zum Tempel


def _kreuze():
    """(Pfosten, Balken + Umrisse) im Rahmen des Felssporns: drei Kreuze nebeneinander (x' = Laengsachse des Sporns), Blick nach -y'.
    Gestalten nur als dunkle Umrisse (ein Ton, keine Einzelheiten)."""
    holz = (0.30, 0.22, 0.15); dunkel = (0.26, 0.20, 0.16); gp = Geo(); gb = Geo()
    for i, x in enumerate((-2.15, 0.0, 2.15)):
        mitte = i == 1; ho = 3.02 if mitte else 2.52; zb = 2.42
        gp.box((x - 0.085, -0.085, -0.3), (x + 0.085, 0.085, ho), holz)
        gb.box((x - 0.86, -0.075, zb - 0.075), (x + 0.86, 0.075, zb + 0.075), holz)
        if mitte: gb.box((x - 0.27, -0.115, 2.70), (x + 0.27, -0.085, 2.92), (0.80, 0.74, 0.60))                    # die Tafel ueber dem Kopf (hell, ohne Schrift)
        f = -0.20                                                                                                   # Gestalt vor dem Pfosten (Blick nach -y')
        innen.capsule(gb, (x, f, 1.22), (x, f + 0.02, 1.92), 0.150, 0.165, dunkel, 12)
        gb.sphere((x + (0.03 if i != 2 else -0.03), f - 0.06, 2.13), 0.115, dunkel, 0.0, 12, 8)
        for s in (1, -1):
            innen.capsule(gb, (x + s * 0.17, f + 0.03, 1.93), (x + s * 0.78, -0.10, 2.34), 0.050, 0.042, dunkel, 8)
            innen.capsule(gb, (x + s * 0.07, f, 1.24), (x + s * 0.05, f - 0.03, 0.50), 0.078, 0.055, dunkel, 8)
    return gp, gb


class Szene:
    name = "k17"; DUR = A1 - A0; out = "k17_golgatha.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        zf = float(G.h(GX, GY)); self.zt = zt = max(761.0 - stadt.Z0, zf + 4.8); self.zf = zf                     # Kuppe des Sporns (wie stadt.golgatha)
        self.T = T = stadt.Rahmen((GX, GY), FELS_A)
        gp, gb = _kreuze(); self.m_pf = R.mesh(gp); self.m_kr = R.mesh(gb); self.M_kr = innen.place(GX, GY, zt, FELS_A)
        self.kopf = (GX, GY, zt + 3.6)                                                                             # stilles blaues Licht ueber dem mittleren Kreuz
        # die Strasse vom Gennath-Tor am Steinbruch vorbei (stadt.WEGE[4]): Vorbeigehende als Klotzfiguren
        P = np.array(stadt.WEGE[4][:5], float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); self.sp = P; self.su = u
        r = np.random.default_rng(1717); n = 54; self.g_s0 = r.uniform(0, u[-1], n); self.g_v = r.uniform(0.9, 1.4, n) * np.where(r.random(n) < 0.6, 1, -1); self.g_lat = r.normal(0, 1.3, n)
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.g_c = pal[r.integers(0, 6, n)]
        self.p_g = KG.Punkte(Wt, n + 40, figur=True)
        # die stehen bleiben (Mk 15,29): Gruppe am Strassenrand, dem Felsen zugewandt – Ort fuer Hauptbild UND Lupe
        s0 = float(np.interp(GY - 22.0, P[:, 1], u)); q0 = self.weg_xy(s0); d = np.array([GX - q0[0], GY - q0[1]]); d /= np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
        self.sp_ziel = []; self.sp_blick = math.atan2(d[1], d[0])
        for k, (a, b) in enumerate(((2.6, 0.0), (2.2, 1.25), (2.9, -1.2), (1.6, 2.5), (1.9, -2.5), (0.9, 0.7), (0.7, -1.0))):
            x, y = q0 + d * a + nrm * b; self.sp_ziel.append((x, y, self.wh(x, y)))
        self.sp_ziel = np.array(self.sp_ziel); self.sp_von = np.array([self.weg_xy(s0 - 26.0 - 2.5 * k) if k % 2 == 0 else self.weg_xy(s0 + 24.0 + 2.5 * k) for k in range(7)])
        self.sp_c = pal[[1, 3, 5, 0, 2, 4, 1]]; self.sp_m = (*q0 + d * 2.2, float(G.h(*(q0 + d * 2.2))))
        self.m_sp = [R.mesh(KG.pilger_figur(1, arms=((0.05, 0.1), (1.25, 0.25)), turn=0.0, nod=-0.12)),                # zeigt hinueber
                     R.mesh(KG.pilger_figur(3, turn=-0.25, nod=-0.10)), R.mesh(KG.pilger_figur(5, h=1.74, arms=((0.9, 1.5), (0.1, 0.1)), nod=-0.15)),     # Hand am Mund (ruft)
                     R.mesh(KG.pilger_figur(0, h=1.62, turn=0.35, nod=-0.05)), R.mesh(KG.pilger_figur(2, arms=((0.2, 0.3), (1.0, 1.9)), turn=-0.1, nod=-0.2)),  # schuettelt die Faust
                     R.mesh(KG.pilger_figur(4, h=1.70, turn=0.5)), R.mesh(KG.pilger_figur(1, h=1.66, turn=-0.5, nod=0.05))]
        # Soldaten (rot) am Fuss des Felsens
        self.sold = np.array([(*T.P(x, y), 0.0) for x, y in ((-7.0, -13.2), (0.5, -14.0), (7.5, -13.0), (18.5, -2.5), (-18.5, -1.5), (2.0, 13.5))]); self.sold[:, 2] = G.h(self.sold[:, 0], self.sold[:, 1])
        self.p_s = KG.Punkte(Wt, len(self.sold), figur=True)
        # die Frauen "von fern": rund 110 m nordwestlich; in der Lupe von vorn (Kamera schaut vom Felsen weg)
        self.fr0 = f0 = np.array([GX - 66.0, GY + 86.0]); df = np.array([GX - f0[0], GY - f0[1]]); df /= np.linalg.norm(df); nf = np.array([-df[1], df[0]]); self.fr_blick = math.atan2(df[1], df[0])
        self.fr = np.array([(*(f0 + df * a + nf * b), 0.0) for a, b in ((1.1, 0.0), (0.2, 0.95), (0.1, -1.0), (-0.8, 0.2), (-0.6, 1.9))]); self.fr[:, 2] = G.h(self.fr[:, 0], self.fr[:, 1])
        self.fr_c = np.array([(0.70, 0.42, 0.34), (0.62, 0.56, 0.50), (0.50, 0.50, 0.60), (0.74, 0.66, 0.52), (0.56, 0.46, 0.40)])
        self.m_fr = [R.mesh(KG.gewandfigur(1.60, (0.70, 0.42, 0.34), kopf=(0.84, 0.70, 0.58), kopfart="tuch", bart=None, mantel=(0.56, 0.32, 0.27), arms=((0.75, 1.9), (0.75, 1.9)), nod=-0.08)),   # Maria aus Magdala: Haende vor der Brust
                     R.mesh(KG.pilger_figur(2, h=1.66, frau=True, turn=-0.2, nod=0.05)), R.mesh(KG.pilger_figur(3, h=1.68, frau=True, turn=0.25, nod=0.25, arms=((0.6, 2.2), (0.1, 0.1)))),
                     R.mesh(KG.pilger_figur(0, h=1.70, frau=True, nod=0.10)), R.mesh(KG.pilger_figur(5, h=1.64, frau=True, turn=-0.45, nod=0.15))]
        self.p_f = KG.Punkte(Wt, 8, figur=True); self.p_bl = KG.Punkte(Wt, 12)
        self.fr_m = (f0[0], f0[1], float(G.h(*f0)))
        mx, my = T.P(-3.6, -15.6); self.mutter = (mx, my, float(G.h(mx, my)))                                         # Joh 19,25: seine Mutter beim Kreuz
        self.tit = self._titulus(); self._karte = None

    def wh(self, x, y):
        return float(np.atleast_1d(stadt.weg_h(self.G, np.atleast_1d(float(x)), np.atleast_1d(float(y))))[0])

    def weg_xy(self, s):
        return np.array([np.interp(s, self.su, self.sp[:, 0]), np.interp(s, self.su, self.sp[:, 1])])

    def _titulus(self):
        """Die Tafel in drei Sprachen als Bild (Holztafel, eingeritzte Schrift). Rekonstruktion."""
        QS = drei.QS; w, h = 820 * QS, 330 * QS; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 10 * QS, fill=(214, 198, 160, 255), outline=(120, 96, 62, 255), width=3 * QS)
        r = np.random.default_rng(5)
        for _ in range(26): y = int(r.uniform(8, 322) * QS); d.line([(10 * QS, y), (w - 10 * QS, y + int(r.normal(0, 3) * QS))], fill=(196, 178, 138, 255), width=QS)
        tinte = (58, 34, 26, 255); klein = (112, 88, 60, 255)
        try: fh = ImageFont.truetype(HEBR, 54 * QS); heb = "מלך היהודים"[::-1]                                       # von rechts nach links: Zeichenfolge gedreht setzen
        except Exception: fh = None
        fl = drei.font("Inter-Bold.otf", 50); fg = drei.font("Inter-Bold.otf", 44); fk = drei.font("Inter-Medium.otf", 17)
        for i, (lab, txt, f) in enumerate((("HEBREW / ARAMAIC", heb if fh else None, fh), ("LATIN", "REX IVDAEORVM", fl), ("GREEK", "Ο ΒΑΣΙΛΕΥΣ ΤΩΝ ΙΟΥΔΑΙΩΝ", fg))):
            y = (34 + 98 * i) * QS; d.text((30 * QS, y - 12 * QS), lab, font=fk, fill=klein)
            if txt: tw = d.textlength(txt, font=f); d.text(((w - tw) / 2, y + 10 * QS), txt, font=f, fill=tinte)
        return im

    def kamera(self, ta):
        G = self.G; z = self.zf
        return KG.fahrt([(1275.6, K_16_17(G)), (1281.0, (GX, GY, z + 4, 98, 219, 24, 36)), (1288.2, (GX + 2, GY, z + 5, 84, 212, 19, 36)),
                         (1294.2, (GX + 12, GY - 12, z + 4, 118, 176, 22, 36)), (1297.6, (GX + 20, GY - 18, z + 3, 140, 152, 24, 36)), (1301.6, (GX + 20, GY - 18, z + 3, 146, 150, 24, 36)),
                         (1306.4, (GX - 16, GY + 22, z + 2, 176, 148, 25, 36)), (1312.8, (GX - 20, GY + 26, z + 2, 190, 147, 26, 36)), (1323.4, (GX - 18, GY + 22, z + 2, 184, 146, 26, 36)),
                         (1327.4, (GX - 6, GY + 6, z + 3, 150, 140, 26, 36)), (1335.0, (GX, GY, z + 3, 150, 122, 27, 36)), (1345.2, K_17_18(G))], ta)

    def sonne(self, ta):
        T_ = [k[0] for k in SONNE]; return float(np.interp(ta, T_, [k[1] for k in SONNE])), float(np.interp(ta, T_, [k[2] for k in SONNE]))

    def spoetter(self, ta):
        """Orte der sieben, die stehen bleiben: sie kommen auf der Strasse, treten 1294,0–1296,2 an den Rand und bleiben."""
        P = []
        for k in range(7):
            an = 1295.2 + 0.18 * k; t_ = an - ta; z = self.sp_ziel[k]
            if t_ <= 0: P.append(z); continue
            v = self.sp_von[k]; s_ = min(1.0, t_ / 19.0); e = ease(1 - s_); q = v + (z[:2] - v) * e; P.append((q[0], q[1], self.wh(q[0], q[1])))
        return np.array(P)

    def karte(self, ta, o, ka):
        if self._karte is None: self._karte = self.W.karte.bild(35.33, 32.32, 3.6)
        im, px = self._karte; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        m = px(35.516, 32.825); j = px(35.235, 31.778); a = ka
        o.text(px(35.60, 32.80)[0] + 0 * 1, "", size=1, alpha=0) if False else None
        o.dot(j, 7, AMBER, a); o.text((j[0] + 18, j[1] - 14), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5)
        o.text((px(35.68, 32.74)[0], px(35.68, 32.74)[1] - 10), "SEA OF GALILEE", "Inter-Medium.otf", 20, TEXT_DIM, a, "l", 1.5)
        am = a * ramp(ta, 1313.7, 1314.2); o.dot(m, 9, KG.BLAU_T, am); o.dot(m, 17, KG.BLAU_T, 0.0 if am <= 0 else 0.001, outline=KG.BLAU_T) if False else None
        o.text((m[0] - 20, m[1] - 20), "MAGDALA", "Inter-Bold.otf", 34, KG.BLAU_T, am, "r", 1.5); o.text((m[0] - 20, m[1] + 22), "fishing town on the lake", "Inter-Medium.otf", 20, TEXT, am * ramp(ta, 1314.9, 1315.3), "r", 0.8)
        L = np.array([px(*q) for q in ((35.516, 32.825), (35.49, 32.775), (35.50, 32.70), (35.545, 32.62), (35.565, 32.50), (35.56, 32.20), (35.53, 31.95), (35.46, 31.86), (35.235, 31.778))])
        KG.strich(o, KG.glatt(L, 3), ease(ramp(ta, 1314.4, 1316.2)), KG.BLAU_T, 3.0, a * 0.9, luecke=7.0)
        o.text((96, 1040), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 15, TEXT_DIM, a * 0.8, "l", 1.5)

    def frame(self, t):
        R = self.R; Wt = self.W; G = self.G; ta = A0 + t; cam = self.kamera(ta); son = self.sonne(ta)
        dunkel = ease(ramp(ta, 1329.9, 1333.4)); dk = 1.0 - 0.60 * dunkel                                           # Mittag: "darkness falls over the land" – duesteres Grau, kein Schwarz
        Sp = self.spoetter(ta)
        # ---- Lupen (schauen von den Kreuzen weg): die Spoetter am Strassenrand 1295,6–1301,6 · die Frauen 1306,6–1323,2
        aL1 = pulse(ta, 1295.6, 1301.7, 0.7, 0.6); aL2 = pulse(ta, 1306.6, 1323.3, 0.8, 0.7); L = None
        if aL1 > 0:
            az = 90.0 - math.degrees(self.sp_blick) + 90.0                                                           # von der Seite (Sonnenseite): man sieht, wohin sie zeigen – der Felsen bleibt ausserhalb
            lc = KG.lupencam(self.sp_m, az + 4.0 - 8.0 * ramp(ta, 1295.6, 1301.7), 7.0, 10.5, 1.15, 28.0)
            def ex(hell):
                hell(1.7)
                for k in range(7): R.draw(self.m_sp[k], M=innen.place(Sp[k][0], Sp[k][1], Sp[k][2], self.sp_blick + (0.12 * math.sin(k * 2.1))))
            L = Wt.lupenbild(lc, t, extra=ex, sonne=son, wege=False, kaiphas=False)
        elif aL2 > 0:
            az = 90.0 - math.degrees(self.fr_blick) + 180.0; nah = ease(ramp(ta, 1311.3, 1313.0))                     # 1311,5 "first among them": naeher an Maria aus Magdala
            p = self.fr_m if nah <= 0 else tuple(np.array(self.fr_m) + (np.array(self.fr[0]) - np.array(self.fr_m)) * 0.8 * nah)
            lc = KG.lupencam(p, az - 16.0 + 8.0 * ramp(ta, 1306.6, 1323.3), 6.0, 8.6 - 3.0 * nah, 1.15 + 0.2 * nah, 26.0)
            def ex(hell):
                hell(1.5)
                for k in range(5): R.draw(self.m_fr[k], M=innen.place(self.fr[k][0], self.fr[k][1], self.fr[k][2], self.fr_blick + (0.0, 0.12, -0.15, 0.05, 0.3)[k]))
            L = Wt.lupenbild(lc, t, extra=ex, sonne=son, wege=False, kaiphas=False)
        # ---- Hauptbild
        orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):                                                                           # Finsternis: kuehles, duesteres Blaugrau (nur Farbe; die Staerke macht dk)
            orig(R_, nacht_, sonne)
            if dunkel > 0:
                e = dict(R_.env); d_ = dunkel
                e["sunCol"] = tuple(c * f for c, f in zip(e["sunCol"], (1 - 0.42 * d_, 1 - 0.30 * d_, 1 - 0.10 * d_))); e["skyCol"] = tuple(c * f for c, f in zip(e["skyCol"], (1 - 0.10 * d_, 1.0, 1 + 0.22 * d_)))
                e["fogCol"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["fogCol"], (0.36, 0.40, 0.50))); e["zenith"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["zenith"], (0.16, 0.20, 0.30))); R_.env = e
        KG.licht_misch = misch
        try: hell = Wt.bild(cam, t, dk=dk, vk=dk, sonne=son, himmel_=True, kaiphas=False, fog=0.00016 + 0.00010 * dunkel)
        finally: KG.licht_misch = orig
        dcam = float(np.linalg.norm(np.asarray(cam.eye) - np.array(self.kopf))); kon = dunkel * (0.5 + 0.5 * ramp(dcam, 150.0, 450.0))   # im Dunkeln und aus der Ferne: fahle Kontur, damit die Umrisse lesbar bleiben
        gl = (0.62 * kon, 0.68 * kon, 0.84 * kon)
        hell(dk * 0.92); R.draw(self.m_pf, M=self.M_kr, glow=gl)
        ak = ease(ramp(ta, 1277.3, 1279.5))                                                                          # "They nail him to the cross": die Umrisse blenden ein, nichts wird gezeigt
        if ak > 0: R.draw(self.m_kr, M=self.M_kr, alpha=ak, glow=gl)
        # Vorbeigehende auf der Strasse (laufen durch), die sieben Spoetter, Soldaten
        s = (self.g_s0 + self.g_v * t) % self.su[-1]; x = np.interp(s, self.su, self.sp[:, 0]); y = np.interp(s, self.su, self.sp[:, 1])
        i = np.clip(np.searchsorted(self.su, s), 1, len(self.su) - 1); dx = self.sp[i, 0] - self.sp[i - 1, 0]; dy = self.sp[i, 1] - self.sp[i - 1, 1]; dn = np.hypot(dx, dy)
        x = x - dy / dn * self.g_lat; y = y + dx / dn * self.g_lat; gr = 1.1 * np.clip(s / 8.0, 0, 1) * np.clip((self.su[-1] - s) / 8.0, 0, 1)
        hell(dk); self.p_g.draw(np.stack([x, y, stadt.weg_h(G, x, y)], 1), gr, self.g_c); self.p_g.draw(Sp, 1.1, self.sp_c)
        self.p_s.draw(self.sold, 1.12, ROT_K, emis=1.0 + 0.5 * pulse(ta, 1277.0, 1281.0, 0.6, 1.5))
        # die Frauen (Klotzfiguren am selben Ort wie in der Lupe), blau = die zu ihm gehoeren
        af = ramp(ta, 1305.6, 1306.6); self.p_f.draw(self.fr, 1.08, self.fr_c)
        if af > 0:
            hell(1.0); Q = self.fr.copy(); Q[:, 2] += 2.3; self.p_bl.draw(Q, 0.34 * af * (1.0 + 0.15 * np.sin(ta * 2.0 + np.arange(5))), KG.BLAU, emis=0.9 * (1 - 0.3 * dunkel)); hell(dk)
        am = ramp(ta, 1323.6, 1324.6)                                                                                # Joh 19,25: seine Mutter steht beim Kreuz
        if am > 0:
            self.p_f.draw(np.array([self.mutter, (self.mutter[0] - 0.9, self.mutter[1] + 0.3, self.mutter[2])]), np.array([1.05, 1.1]) * am, np.array([(0.52, 0.52, 0.64), (0.62, 0.56, 0.48)]))
            hell(1.0); self.p_bl.draw(np.array([[self.mutter[0], self.mutter[1], self.mutter[2] + 2.3]]), 0.34 * am, KG.BLAU, emis=0.9 * (1 - 0.3 * dunkel)); hell(dk)
        # das stille blaue Licht ueber dem mittleren Kreuz: brennt ruhig; "Then he dies" 1343,2–1344,6: es verlischt
        lb = ak * (1.0 - ease(ramp(ta, 1343.9, 1345.0)))
        if lb > 0:
            d = float(np.linalg.norm(np.asarray(cam.eye) - np.array(self.kopf))); hell(1.0)
            self.p_bl.draw(np.array([self.kopf]), 0.55 * lb * max(1.0, d / 130.0) ** 0.9, KG.BLAU, emis=0.55 + 0.35 * dunkel); hell(dk)
        Wt.schluss(cam, t, 0.42 * dk)

        o = Overlay(cam); zt = self.zt
        ka = pulse(ta, 1313.3, 1316.9, 0.45, 0.45)
        # ---- die Tafel in drei Sprachen 1279,5–1287,6 (Bild, nicht am Kreuz gezeigt)
        at = pulse(ta, 1280.3, 1287.7, 0.5, 0.5)
        if at > 0:
            import blase
            x0, y0 = 1010.0, 440.0 - 10.0 * ease(ramp(ta, 1280.3, 1281.2)); blase.einsetzen(o, self.tit, x0, y0, at)
            o.text((x0 + 4, y0 - 34), "THE SIGN ABOVE HIS HEAD", "Inter-Bold.otf", 22, AMBER, at, "l", 1.5)
            a2 = at * ramp(ta, 1285.6, 1286.0); o.plate((x0, y0 + 342, x0 + 820, y0 + 412), 0.88 * a2); o.text((x0 + 410, y0 + 356), "“THE KING OF THE JEWS”", "Inter-Bold.otf", 34, TEXT, a2, "m", 1.5, shadow=False)
            o.text((x0 + 4, y0 + 424), "WORDING: MARK 15:26  ·  THREE LANGUAGES: JOHN 19:20  ·  LETTERING RECONSTRUCTED", "Inter-Medium.otf", 14, TEXT_DIM, at * 0.95, "l", 1.2)
            q = cam.px((GX, GY, zt + 2.8))
            if q is not None: o.line([(q[0], q[1]), (x0, y0 + 165)], AMBER, 1.6, 0.7 * at); o.dot((q[0], q[1]), 4.5, AMBER, at)
        # ---- "two others" 1288,0 · "the word people used back then for rebels" 1291–1294
        a = pulse(ta, 1288.1, 1294.6, 0.35, 0.5)
        for sx, lab in ((-2.15, True), (2.15, False)):
            p = (*self.T.P(sx, 0.0), zt + 2.7)
            if lab: KG.schild(o, p, "TWO OTHERS", a, dx=-120, dy=-110, size=28, fill=TEXT, )
            else: KG.schild(o, p, "", 0.0)
            q = cam.px(p)
            if q is not None and a > 0: o.dot((q[0], q[1]), 5.0, TEXT, a)
        a = pulse(ta, 1291.0, 1294.7, 0.3, 0.4); KG.tafel(o, "LĒSTAI", "bandits – the word then used for rebels", a, farbe=TEXT); KG.quelle(o, "MARK 15:27", a)
        # ---- die Vorbeigehenden 1295,2–1301,5
        if L is not None and aL1 > 0:
            KG.lupe(o, L, (1480, 650), 250, cam.px(self.sp_m[:2] + (self.sp_m[2] + 1.2,)), col=TEXT, titel="PASSERS-BY", unter="on the road by the quarry", seite="l", ein=aL1)
        a = pulse(ta, 1298.4, 1301.7, 0.3, 0.5); KG.tafel(o, "“HE SAVED OTHERS –", "HE CANNOT SAVE HIMSELF.”", a, farbe=TEXT, unterfarbe=TEXT, gross=30); KG.quelle(o, "MARK 15:29–31", a)
        # ---- "Of the men from the olive grove almost none are here" 1302,0–1305,2: elf leere Ringe
        a = pulse(ta, 1302.0, 1305.5, 0.3, 0.4)
        if a > 0:
            o.plate((70, 938, 560, 1024), 0.85 * a); o.text((96, 950), "THE ELEVEN", "Inter-Bold.otf", 26, KG.BLAU_T, a, "l", 1.5, shadow=False)
            o.text((300, 955), "almost none here", "Inter-Medium.otf", 20, TEXT, a * ramp(ta, 1303.6, 1304.0), "l", 0.8, shadow=False)
            for k in range(11): o.dot((104 + k * 40, 1000), 9.0, (10, 15, 25), a * ramp(ta, 1302.1 + 0.05 * k, 1302.4 + 0.05 * k), outline=KG.BLAU_T)
        # ---- die Frauen aus Galilaea 1305,7 · Maria aus Magdala 1311,5 · Karte 1313,3–1316,9 · nicht seine Mutter 1317,2 · eigenes Geld 1321,2
        fp = (self.fr_m[0], self.fr_m[1], self.fr_m[2] + 2.6)
        KG.schild(o, fp, "THE WOMEN FROM GALILEE", pulse(ta, 1305.8, 1311.2, 0.4, 0.4) * (1 - ka), dx=-90, dy=-120, size=28, fill=KG.BLAU_T, sub="standing a long way off  ·  Mark 15:40")
        if L is not None and aL2 > 0 and ka < 0.999:
            mag = ta >= 1311.5
            KG.lupe(o, L, (1470, 640), 260, cam.px(fp), alpha=1.0 - ka, col=KG.BLAU_T, titel="MARY OF MAGDALA" if mag else "THE WOMEN", unter=("not his mother" if ta >= 1317.2 else "first among them") if mag else "site assumed", seite="l", ein=aL2)
        a = pulse(ta, 1319.0, 1323.3, 0.35, 0.4); KG.tafel(o, "WITH HIM FROM THE BEGINNING", "supported him with their own money" if ta >= 1321.1 else None, a, farbe=KG.BLAU_T); KG.quelle(o, "LUKE 8:2–3", a * ramp(ta, 1321.1, 1321.5))
        if ka > 0: self.karte(ta, o, ka)
        # ---- seine Mutter beim Kreuz (nur Johannes) 1323,7–1327,3
        KG.schild(o, (self.mutter[0], self.mutter[1], self.mutter[2] + 2.3), "HIS MOTHER", pulse(ta, 1324.4, 1327.4, 0.35, 0.4), dx=-110, dy=90, size=28, fill=KG.BLAU_T, sub="by the cross  ·  John 19:25")
        # ---- Mittag: Finsternis 1330,2 · drei Uhr 1332,8
        a = pulse(ta, 1330.2, 1334.0, 0.5, 0.5); KG.tafel(o, "DARKNESS OVER THE LAND", "as the gospels report", a); KG.quelle(o, "MARK 15:33", a)
        # ---- der Ruf 1334,2–1342,4: aramaeisch (Umschrift nach Mk 15,34), dann die Uebersetzung aufs Wort
        a = pulse(ta, 1336.5, 1342.9, 0.5, 0.6)
        if a > 0:
            o.text((960, 838), "ARAMAIC", "Inter-Medium.otf", 16, TEXT_DIM, a, "m", 2.5); o.text((960, 866), "“Eloi, Eloi, lema sabachthani?”", "Inter-Medium.otf", 34, KG.BLAU_T, a, "m", 0.5)
            a2 = a * ramp(ta, 1338.1, 1338.6); a3 = a * ramp(ta, 1340.3, 1340.8)
            o.text((960, 922), "My God, my God,", "Inter-Bold.otf", 36, TEXT, a2, "r", 0.5); o.text((972, 922), "why have you forsaken me?", "Inter-Bold.otf", 36, TEXT, a3, "l", 0.5)
            o.text((960, 978), "MARK 15:34", "Inter-Medium.otf", 15, TEXT_DIM, a * 0.9, "m", 1.5)
        # ---- die Stunden: 9 Uhr (dritte) – Mittag (sechste) – 15 Uhr (neunte); nach Markus
        self.stunden(o, ta, 1.0 - ka)
        KG.uhr(o, 5, 1.0, zusatz="9 AM" if ta < 1327.6 else "NOON" if ta < 1332.7 else "3 PM")
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35 + 0.15 * dunkel)                         # keine Blenden: k16 endet hier, k18 beginnt mit der Schlusstotale

    def stunden(self, o, ta, alpha):
        """Leiste rechts unten: THIRD HOUR 9 AM – SIXTH HOUR NOON – NINTH HOUR 3 PM, Marke wandert."""
        if alpha <= 0.004: return
        x0, x1, y = 1392, 1790, 968; o.plate((x0 - 62, y - 44, x1 + 62, y + 56), 0.85 * alpha); o.line([(x0, y), (x1, y)], TEXT_DIM, 1.4, 0.7 * alpha)
        u = float(np.interp(ta, [A0, 1327.2, 1327.9, 1332.5, 1333.2, A1], [0.0, 0.42, 0.5, 0.5, 1.0, 1.0])); akt = 0 if ta < 1327.6 else 1 if ta < 1332.7 else 2
        for k, (lab, sub) in enumerate((("9 AM", "THIRD HOUR"), ("NOON", "SIXTH HOUR"), ("3 PM", "NINTH HOUR"))):
            x = x0 + (x1 - x0) * k / 2.0; on = k == akt; o.line([(x, y - 7), (x, y + 7)], AMBER if on else TEXT_DIM, 2.0, alpha)
            o.text((x, y - 38), lab, "Inter-Bold.otf", 21, AMBER if on else TEXT_DIM, alpha, "m", 1.2, shadow=False); o.text((x, y + 18), sub, "Inter-Medium.otf", 13, TEXT if on else TEXT_DIM, alpha * (1.0 if on else 0.8), "m", 1.2, shadow=False)
        o.dot((x0 + (x1 - x0) * u, y), 6.5, AMBER, alpha)


if __name__ == "__main__": run(Szene())
