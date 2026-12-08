"""Der Start in der Nacht zum 16. September 1979 (21:00-22:18 der Aufnahme), Fassung 3 nach Rueckmeldung 5.
Ablauf (im Takt der Mitschrift): vor dem Haus (Endbild von c15 blendet ueber): der Wagen mit Haenger faehrt los, das Moped
hinterher -> die Fahrt auf der Karte (`umland.Fahrt`: schon unterwegs, gefahrene Linie) -> Nahfahrt durch den Wald -> Ankunft auf
der Lichtung (Wagen in Fahrtrichtung, Mopedfahrer bleibt sichtbar) -> Motor aus, alle acht lauschen -> die Huelle wird ausgelegt
-> der Brenner: die Huelle liegt NEBEN der Platte, fuellt sich am Boden und schwenkt dann ueber die Platte hoch (niemand steht
im Stoff) -> acht Menschen auf der Platte (Huelle beginnt ueber den Koepfen) -> Karte: Grenze 10 km suedlich -> vier Halteseile,
das vierte haelt, der Ballon kippt, Brand, Loch im Stoff, Brenner wieder auf -> gleiche Kamera wie der Anfang von c17.
Einstellungen blenden ineinander ueber. Welt am Startplatz aus dem Cold Open (`co.ground(d)`).
Angenommen (im Bild gekennzeichnet): Fahrweg, Fahrzeuge, Figuren und ihre Aufstellung, Lage der Seile und des Brandflecks,
Art des Aufrichtens der Huelle.
Rueckmeldung 6: Zeitstrahl der Nacht (NIGHT OF 15–16 SEPT 1979; ≈ 0:00 Abfahrt, ≈ 1:00 Ankunft – beide gesprochen –, ≈ 2:00 Abheben nach der
Literatur, "times approximate"), Flugzeit-Uhr ab dem Abheben (laeuft in c17 weiter), FRANK, 15 auf dunkler Platte, breitere Schneise beim Aufrichten."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo, innen as I, orte, umland
from umland import Umland
from c00_cold_open import ColdOpen
import c15_dritter as c15
import zeit as Z

A0, A1 = 1260.6, 1338.5
C_MAP, C_NAH, C_CLEAR, C_LISTEN, C_SPREAD, C_BURN, C_PLATE, C_SOUTH, C_ROPES, C_TILT = 1263.3, 1268.6, 1271.0, 1274.6, 1280.6, 1283.0, 1292.7, 1297.8, 1306.5, 1318.4
XF = 0.6
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
PN = orte.PN
PAL = [tuple(float(v) for v in c) for c in mo.PALETTE]
STAKE = [(-6.0, -9.0), (6.0, -9.0), (6.0, 9.0), (-6.0, 9.0)]              # Pfloecke der Halteseile (angenommen)
CORN = [(-0.7, -0.7), (0.7, -0.7), (0.7, 0.7), (-0.7, 0.7)]
HOLD = 1                                                                  # dieses Seil haelt (angenommen)
LEAN = math.atan2(-STAKE[HOLD][1], -STAKE[HOLD][0])                       # der Ballon kippt vom haltenden Seil weg
CAR = (20.0, -9.0, math.pi)                                               # Standplatz des Wagens auf der Lichtung (angenommen), Fahrtrichtung Westen
MOPED = (31.6, -9.3, math.pi)
EDIR = math.pi                                                            # die Huelle liegt nach Westen ausgelegt (angenommen)
PROF = mo.profile()
RF = lambda z: float(np.interp(z, PROF[:, 1], PROF[:, 0]))               # Radius der Huelle in der Hoehe z
BZ = mo.MOUTH_Z + 2.5; BA = LEAN + math.pi                                # Brandfleck: an der Wand, die sich ueber die Flamme neigt (angenommen)
BURN = (RF(BZ) * math.cos(BA), RF(BZ) * math.sin(BA), BZ)

T_LIFT, T_2000 = 1334.8, 1342.5                                           # Abheben; 2000 m erreicht (c17, "in nine minutes")
MN = Z.dez(1979, 9, 16); HR = 1.0 / (365 * 24)                            # Mitternacht 15./16. September als Dezimaljahr, eine Stunde

def uhr(o, sek, a, col=TEXT, y=300):
    """Flugzeit-Uhr oben rechts (gleiche Stelle und Form wie in c17, dort laeuft sie weiter bis 28:00)."""
    if a <= 0.004: return
    s = "%d:%02d" % (int(sek) // 60, int(sek) % 60); f = font("InterDisplay-Bold.otf", 50); cw = max(f.getlength(c) for c in "0123456789") / QS + 1.0; x = W - 96.0
    o.text((W - 98, y), "FLIGHT TIME", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
    for ch in reversed(s):
        w_ = cw if ch != ":" else cw * 0.5; x -= w_; o.text((x + w_ / 2, y + 28), ch, "InterDisplay-Bold.otf", 50, col, a, "m", 0.0)

def schild(o, cam, p3, s, a, dx, dy, size, fill, sub=None, dot=True):
    """o.tag mit dunkler Platte hinter der Schrift: lesbar im Brennerlicht (Rueckmeldung 6, Punkt 35)."""
    if a <= 0.004: return
    q = cam.px(p3)
    if q is None: return
    f = font("Inter-Bold.otf", size); wd = (sum(f.getlength(ch) for ch in s) + 1.5 * QS * (len(s) - 1)) / QS
    tx, ty = q[0] + dx, q[1] + dy; ox = tx + (22 if dx >= 0 else -22); x0 = ox if dx >= 0 else ox - wd
    o.plate((x0 - 12, ty - 0.35 * size - 10, x0 + wd + 12, ty + 0.35 * size + 10), a * 0.85)
    o.tag(p3, s, a, dx, dy, size, fill, sub=sub, dot=dot)

def nacht(o, ta, t0, t1, marken, jetzt):
    """Zeitstrahl der Nacht (Standard-Zeitstrahl aus zeit.py, Ausschnitt in Stunden): NIGHT OF 15–16 SEPT 1979, Uhrzeiten ungefaehr.
    Abfahrt "around midnight" und Ankunft "by 1:00" sind gesprochen; der Start gegen 2 Uhr stammt aus der Literatur (Angaben schwanken)."""
    von, bis = MN - 1.25 * HR, MN + 2.75 * HR
    xx = Z.zeitstrahl(o, ta, t0, t1, marken, jetzt=jetzt, von=von, bis=bis, texte=[((von + bis) / 2, "NIGHT OF 15–16 SEPT 1979", t0, TEXT)])
    if xx is None: return
    a = pulse(ta, t0, t1, 0.6, 0.6)
    for k in range(-2, 6):                                                          # Striche je halbe Stunde
        x = xx(MN + 0.5 * k * HR); o.line([(x, 930 - (9 if k % 2 == 0 else 5)), (x, 930)], (104, 116, 138), 2.0 if k % 2 == 0 else 1.5, a * (0.8 if k % 2 == 0 else 0.5))
    o.text((1590 + 60, 930 - 82), "times approximate", "Inter-Medium.otf", 16, TEXT_DIM, a * 0.9, "r", 0.5, shadow=False)

def fig(g, key, x, y, ang, z=0.0, **kw):
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); return (x, y, z + float(f.head[2]) + 0.24)

def crew8():
    """Acht Figuren auf der Plattform wie im Cold Open (allgemeine Modelle, Stellung angenommen), Frank getrennt: er kniet an der Ecke
    des haltenden Seils. -> (Geo der sieben, Geo Frank, Kopfpunkt Frank). Alle Koepfe und Haende bleiben unter 2,4 m (Oeffnung: 3,4 m)."""
    z = 0.16; out = lambda x, y: math.atan2(y, x); g, fr = Geo(), Geo()
    def at(g_, f, x, y, ang, dz=0.0, fx=0.0, fy=0.0):
        c, s_ = math.cos(ang), math.sin(ang); I.put(g_, f, x + c * fx - s_ * fy, y + s_ * fx + c * fy, z + dz, ang)
    C = lambda deg, rad=0.66: (rad * math.cos(math.radians(deg - 90)), rad * math.sin(math.radians(deg - 90)))
    x, y = C(135); at(g, I.cast("peter", arms=((0.25, 0.5), (1.9, 0.6)), nod=-0.45), x, y, out(-x, -y))
    x, y = C(-90, 0.56); at(g, I.cast("guenter", arms=((1.0, 0.75), (0.3, 0.5)), turn=0.6), x, y, out(x, y))
    x, y = C(92, 0.58); a = out(x, y); at(g, I.cast("doris", arms=((0.95, 1.45), (0.95, 1.45)), nod=0.35, lean=0.06), x, y, a)
    at(g, I.cast("baby", sit=True, seat=0.0, arms=((1.5, 0.5), (1.5, 0.5)), nod=0.2, lean=0.15, legs_fwd=0.30), x, y, a + math.pi, dz=0.92, fx=-0.30, fy=0.03)
    x, y = C(-45); at(g, I.cast("petra", arms=((0.75, 0.5), (0.3, 0.5)), spread=0.35, nod=0.45, lean=0.12, turn=0.5), x, y, out(x, y))
    x, y = C(-4, 0.60); at(g, I.cast("sohn", arms=((0.2, 0.3), (1.3, 0.6)), nod=0.1), x, y, out(x, y))
    x, y = C(-135, 0.70); at(g, I.cast("andreas", arms=((1.2, 0.6), (1.2, 0.6)), lean=0.1, turn=-0.45, nod=-0.1), x, y, out(x, y))
    x, y = 0.36, -0.40; a = out(CORN[HOLD][0] - x, CORN[HOLD][1] - y)
    f = I.cast("frank", lean=0.22, nod=0.3, reach=(I.lokal((CORN[HOLD][0] - 0.02, CORN[HOLD][1] + 0.10, 0.80), x, y, 0, a), I.lokal((CORN[HOLD][0] - 0.10, CORN[HOLD][1] + 0.02, 0.92), x, y, 0, a)))
    at(fr, f, x, y, a); return g, fr, (x, y, z + float(f.head[2]) + 0.24)

def brandfleck():
    """Das Brandloch als Flaechen auf der Huelle (im Modellraum der Huelle, um BURN): Loch (dunkel, man sieht ins Innere), verkohlter
    Rand mit unregelmaessiger Kante, Russhof, Glutsaum in zwei Haelften (flackern gegeneinander), herabhaengende Fetzen.
    Alle Schichten liegen 6-16 cm vor dem Stoff und je >= 2 cm auseinander (kein Flimmern)."""
    r0 = RF(BZ); R0 = 0.66; n = 48; ph = np.linspace(0, 2 * math.pi, n + 1)
    rad = R0 * (1 + 0.20 * np.sin(3 * ph + 1.0) + 0.11 * np.sin(5 * ph + 2.3) + 0.07 * np.sin(9 * ph + 0.4)); rad[-1] = rad[0]
    def S(k, f, off):                                                              # Punkt auf der Huelle: Winkel k, Anteil f des Lochradius, off vor dem Stoff
        du, dv = rad[k] * f * math.cos(ph[k]), rad[k] * f * math.sin(ph[k]) * (1.0 if math.sin(ph[k]) > 0 else 1.0)
        z = BZ + dv; r = RF(z) + off; a = BA + du / r0; return (r * math.cos(a), r * math.sin(a), z)
    def ring(f0, f1, off0, off1, col, emi=0.0, sel=None):
        g = Geo()
        for k in range(n):
            if sel is not None and not sel(k): continue
            g.quads([[S(k, f0, off0), S(k + 1, f0, off0), S(k + 1, f1, off1), S(k, f1, off1)]], col, emi)
        return g
    loch = Geo(); c = S(0, 0.0, 0.16)
    loch.tris([[c, S(k, 0.80, 0.16), S(k + 1, 0.80, 0.16)] for k in range(n)], (0.030, 0.016, 0.010))
    kohle = ring(0.74, 1.18, 0.13, 0.10, (0.035, 0.026, 0.020))
    russ = ring(1.10, 1.85, 0.08, 0.06, (0.05, 0.04, 0.035))
    glut = [ring(0.76, 0.90, 0.19, 0.19, (1.0, 0.42, 0.10), 2.6, sel=lambda k, j=j: (k // 4) % 2 == j) for j in (0, 1)]
    fetz = Geo(); rng = np.random.default_rng(3)
    for k in range(n):                                                             # Fetzen am unteren Rand
        if math.sin(ph[k]) < -0.35 and k % 3 == 0:
            a_, b_ = S(k, 0.80, 0.22), S(k + 2, 0.80, 0.22); m = S(k + 1, 0.80, 0.22); L = float(rng.uniform(0.25, 0.6)); fetz.tris([[a_, b_, (m[0], m[1], m[2] - L)]], (0.05, 0.035, 0.03))
    return loch, kohle, russ, glut, fetz

class Start:
    name, out, DUR = "c16-start", "probe-start.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.h0 = h0 = co.h0; self.w = w = co.w
        hz = lambda x, y: float(w.height(x, y)[0]) - h0; self.hz = hz
        self.U = U = Umland(R, w, terrain=False)
        self.pn_houses = R.mesh(Welt("poessneck").houses(7.5)); self.hp = float(w.height(PN[0], PN[1])[0])
        # ---------------- vor dem Haus (Kulisse und Endbild aus c15)
        self.set = R.mesh(c15.aussen(True)); g = Geo(); g.box((c15.HX - 0.02, c15.HY - 4.13, 6.5), (c15.HX + 0.88, c15.HY - 4.07, 7.5), (1.0, 0.80, 0.46), 2.2); self.attic_win = R.mesh(g)
        pg, ps, _ = c15.pack_geo(); self.c15m = dict(set=self.set, attic_win=self.attic_win, gesp=R.mesh(c15.gespann_dunkel()), pack=R.mesh(pg), schatten=ps)
        # ---------------- Fahrzeuge: Wagen mit Haenger (Licht getrennt, damit es ausgehen kann), Moped mit Fahrer
        self.car = R.mesh(c15.gespann_dunkel(4)); self.car0 = self.c15m["gesp"]
        g = Geo()
        for sy in (-1, 1): g.sphere((2.06, sy * 0.56, 0.62), 0.09, (1.0, 0.93, 0.70), 5.0, 8, 6); I.rbox(g, (-2.09, sy * 0.60 - 0.09, 0.56), (-2.04, sy * 0.60 + 0.09, 0.68), (1.0, 0.12, 0.08), 0.01, 2.2)
        self.car_l = R.mesh(g); self.beam = R.mesh(I.beams())
        rid = dict(sit=True, seat=0.74, lean=0.2, reach=((0.52, 0.24, 1.02), (0.52, -0.24, 1.02)))
        g = I.motorbike(); I.put(g, I.cast("guenter", **rid), -0.32, 0.0); g.sphere((0.60, 0.0, 0.86), 0.07, (1.0, 0.93, 0.70), 4.0, 8, 6); self.moped = R.mesh(g)
        g = I.motorbike(); I.put(g, I.cast("guenter", **rid), -0.32, 0.0); self.moped_aus = R.mesh(g); self.moped_p = R.mesh(I.motorbike())
        # ---------------- die Fahrt (Regel F): Karte im Zeitraffer, dann Nahsicht im Wald mit echtem Tempo
        self.fahrt = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_MAP - 0.5, t1=C_NAH + 0.5, vor=0.10, bis=0.76, mesh=R.mesh(orte.gespann(people=4)))
        self.nah = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_NAH - 0.5, t1=C_CLEAR + 0.5, vor=0.745, kmh=50, mesh=self.fahrt.mesh)
        print("Fahrweg Poessneck -> Lichtung: %.1f km" % (self.fahrt.len / 1000.0), flush=True)
        # ---------------- Lichtung: Figuren in eingefrorenen Stellungen (allgemeine Modelle, Aufstellung angenommen)
        self.sh = {}
        def group(name):
            g = Geo(); S = []; self.sh[name] = S
            def F(key, x, y, ang, r=0.38, **kw): S.append((x, y, hz(x, y) + h0, r * I.CAST[key]["h"] / 1.75)); return fig(g, key, x, y, ang, z=hz(x, y), **kw)
            return g, F
        g, F = group("lausch")                                                          # 1: Motor aus – alle acht stehen still und lauschen
        F("peter", 16.4, -11.9, -2.2, turn=0.7, arms=((0.08, 0.15), (1.9, 1.3))); F("doris", 18.4, -11.3, -1.9, turn=-0.6, arms=((0.6, 1.4), (0.6, 1.4)))
        F("petra", 20.6, -11.7, -1.6, turn=0.5, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", 20.6 + 0.2 * math.cos(-1.6), -11.7 + 0.2 * math.sin(-1.6), -1.6, z=hz(20.6, -11.7) + 0.98, sit=True, seat=0.0, legs_fwd=0.30)
        F("sohn", 19.6, -12.5, -1.7, turn=-0.4, arms=((1.6, 0.4), (0.08, 0.15))); F("andreas", 22.4, -12.2, -1.4, turn=0.7); F("frank", 24.3, -11.5, -1.1, turn=-0.8)
        F("guenter", 30.4, -10.7, -0.9, turn=0.9)
        self.listen = R.mesh(g)
        ex, ey = math.cos(EDIR), math.sin(EDIR); nx, ny = -ey, ex
        E = lambda al, lat: (al * ex + lat * nx, al * ey + lat * ny)                    # Punkt neben der liegenden Huelle: al = Meter ab Plattenmitte, lat = seitlich
        rim = lambda al: RF(mo.MOUTH_Z + max(al - 2.3, 0.0)) + 1.0                      # so weit seitlich liegt der Stoffrand (+1 m Abstand)
        g, F = group("aus")                                                             # 2: die Huelle auslegen – alle stehen AUSSEN am Rand
        def R_(key, al, side, kneel=False, **kw):
            x, y = E(al, side * rim(al)); return F(key, x, y, math.atan2(-side * ny, -side * nx), kneel=kneel, arms=((0.75, 0.4), (0.75, 0.4)), lean=0.35 if kneel else -0.10, nod=0.2, **kw)
        R_("peter", 13.0, 1); R_("guenter", 13.0, -1); R_("doris", 6.0, 1, True); R_("andreas", 6.5, -1); R_("petra", 20.5, -1, True)
        F("frank", 1.55, -1.25, 2.4, reach=((0.30, 0.10, 1.02), (0.30, -0.10, 0.90))); I.put(g, I.gas_bottle(0.8), 1.55 + 0.42 * math.cos(2.4), -1.25 + 0.42 * math.sin(2.4), hz(1.2, -1.0) + 0.02)
        F("sohn", 9.0, -6.2, 2.6); I.put(g, I.crate(), 10.0, -5.6, hz(10.0, -5.6), 0.4); fig(g, "baby", 10.0, -5.6, 2.7, z=hz(10.0, -5.6) + 0.35, sit=True, seat=0.0, legs_fwd=0.30)
        self.work = R.mesh(g)
        g, F = group("brenn")                                                           # 3: Brenner an – zwei halten die Oeffnung von der Seite auf, einer am Brenner
        for key, side in (("guenter", 1), ("doris", -1)):
            x, y = E(1.7, side * 2.75); a = math.atan2(-side * ny, -side * nx); F(key, x, y, a, nod=-0.25, lean=-0.05, arms=((1.75, 0.35), (1.75, 0.35)))
        x, y = E(-1.55, 0.25); F("peter", x, y, EDIR, nod=-0.3, reach=((0.50, 0.14, 1.55), (0.50, -0.14, 1.40)))
        F("frank", STAKE[1][0] + 0.75, STAKE[1][1] + 0.3, 2.9, kneel=True, arms=((0.9, 0.5), (0.9, 0.5))); F("andreas", STAKE[2][0] + 0.75, STAKE[2][1] - 0.3, -2.9, kneel=True, arms=((0.9, 0.5), (0.9, 0.5)))
        F("petra", 9.6, -5.4, 2.75, nod=-0.3, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", 9.6 + 0.2 * math.cos(2.75), -5.4 + 0.2 * math.sin(2.75), 2.75, z=hz(9.6, -5.4) + 0.98, sit=True, seat=0.0, legs_fwd=0.30); F("sohn", 10.5, -4.4, 2.8, nod=-0.5)
        self.infl = R.mesh(g)
        gr, gf, self.k_frank = crew8(); self.rest = R.mesh(gr); self.frank = R.mesh(gf)
        self.rope = [R.lines([np.array([[c[0], c[1], 0.9], [s[0], s[1], hz(*s) + 0.05]], np.float32)]) for c, s in zip(CORN, STAKE)]
        self.rails = R.lines(mo.rails()); self.hang = R.lines(mo.ropes())
        g = Geo()
        for s in STAKE: z = hz(*s); g.box((s[0] - 0.06, s[1] - 0.06, z - 0.2), (s[0] + 0.06, s[1] + 0.06, z + 0.45), (0.5, 0.42, 0.3))
        self.stakes = R.mesh(g)
        # Naehte der Huelle (jede zweite Bahn), Ring an der Oeffnung: mehr Zeichnung am Ballon in der Nahsicht
        L = []
        for k in range(0, 44, 2): a = 2 * math.pi * k / 44; L.append(np.stack([PROF[:, 0] * math.cos(a) * 1.004, PROF[:, 0] * math.sin(a) * 1.004, PROF[:, 1]], 1).astype(np.float32))
        self.seams = R.lines(L); self.mouth = R.lines([np.array([[mo.MOUTH_R * math.cos(a), mo.MOUTH_R * math.sin(a), mo.MOUTH_Z] for a in np.linspace(0, 2 * math.pi, 49)], np.float32)])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((60, 7), np.float32))
        lo, ko, ru, gl, fe = brandfleck(); self.b_loch, self.b_kohle, self.b_russ, self.b_fetz = R.mesh(lo), R.mesh(ko), R.mesh(ru), R.mesh(fe); self.b_glut = [R.mesh(x) for x in gl]
        self.T = np.eye(4); self.T[2, 3] = h0
        self.g0 = hz(2.3 * ex, 2.3 * ey); self.slope = math.atan2(hz(24.0 * ex, 24.0 * ey) - self.g0, 21.7)      # Boden an der Oeffnung, Gefaelle unter der liegenden Huelle
        self.sh_env = [(al * ex, al * ey, hz(al * ex, al * ey) + h0, min(RF(mo.MOUTH_Z + al - 2.3) * 0.95, 9.0)) for al in (5.0, 9.0, 13.5, 18.5, 23.0)]
        sh = lambda x, y, z, d, az, el: (x, y, z, d, az, el); h = h0
        self.SHOTS = [(A0, self.s_ab), (C_MAP, self.s_karte), (C_NAH, self.s_nah),
                      (C_CLEAR, lambda ta: self.s_licht(ta, "an", [(C_CLEAR, (16, -8, h + 1.4, 44, -66, 12)), (C_LISTEN, (17, -8.5, h + 1.3, 36, -58, 10))])),
                      (C_LISTEN, lambda ta: self.s_licht(ta, "lausch", [(C_LISTEN, (23.0, -11.0, h + 1.1, 22, -70, 8)), (C_SPREAD, (22.5, -11.2, h + 1.2, 17.5, -86, 6))])),
                      (C_SPREAD, lambda ta: self.s_licht(ta, "aus", [(C_SPREAD, (-9, 0, h + 1.0, 54, -66, 26)), (C_BURN, (-9.5, 0, h + 1.0, 50, -60, 24))])),
                      (C_BURN, lambda ta: self.s_licht(ta, "brenn", [(C_BURN, (-1.0, -0.5, h + 1.6, 15, -24, 9)), (1286.2, (-8, 0, h + 5, 52, -10, 8)), (C_PLATE, (-3, 0, h + 13, 86, 14, 4))])),
                      (C_PLATE, lambda ta: self.s_licht(ta, "platte", [(C_PLATE, (0, 0, h + 1.25, 8.2, -60, 8)), (C_SOUTH, (0, 0, h + 1.25, 7.4, -92, 7))])),
                      (C_SOUTH, lambda ta: self.s_licht(ta, "sued", [(C_SOUTH, (0, -3400, h, 7600, -170, 24)), (C_ROPES, (0, -3800, h, 7800, -176, 24))])),
                      (C_ROPES, lambda ta: self.s_licht(ta, "seile", [(C_ROPES, sh(0, 0, h + 1.4, 27, -40, 14)), (1311.8, sh(0.5, -0.5, h + 1.2, 22, -20, 12)), (1315.4, sh(1.6, -2.4, h + 1.0, 10.5, -34, 9)), (C_TILT, sh(1.4, -2.0, h + 1.0, 8.8, -44, 8)),
                                                                (1320.4, sh(0, 0, h + 11, 72, -72, 4)), (1322.6, sh(BURN[0] * 0.5, BURN[1] * 0.5, h + 5.4, 20, -58, -8)), (1327.8, sh(BURN[0] * 0.5, BURN[1] * 0.5, h + 5.6, 17, -42, -6)),
                                                                (1330.6, sh(BURN[0] * 0.5, BURN[1] * 0.5, h + 6.0, 15.5, -28, -4)), (1334.6, sh(0, 0, h + 9, 44, -10, 3)), (A1, sh(0, 0, h + 13, 70, 4, 2))]))]

    def lift(self, ta):
        return 26.0 * ramp(ta, 1334.8, A1 + 2.0) ** 2 + 1.2 * ramp(ta, 1325.2, 1327.0)

    # ------------------------------------------------------------------ Bild: Einstellungen blenden ineinander ueber
    def cam(self, ta):
        return self._cam

    def frame(self, t):
        ta = t + A0; S = self.SHOTS; i = max([k for k in range(len(S)) if ta >= S[k][0]] or [0]); h = XF / 2
        img = S[i][1](ta)
        j = i - 1 if (i > 0 and ta < S[i][0] + h) else i + 1 if (i + 1 < len(S) and ta > S[i + 1][0] - h) else None
        if j is not None:
            c = S[max(i, j)][0]; u = ease((ta - (c - h)) / XF); other = S[j][1](ta); a, b = (other, img) if j < i else (img, other)
            img = (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)
        elif ta < A0 + XF:                                                              # Anfang: das Endbild von c15 blendet in die Abfahrt ueber
            u = ease((ta - A0) / XF); a = c15.pack_bild(self.R, self.c15m, c15.A1); img = (a.astype(np.float32) * (1 - u) + img.astype(np.float32) * u + 0.5).astype(np.uint8)
        return img

    def _start(self, ta, K):
        R = self.R; cam = campath([(t - A0, v) for t, v in K], ta - A0); self._cam = cam; R.hide = 0.0; R.tiles = []; R.shadow(None)
        return R, cam, Overlay(cam), (lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo))

    # ---- vor dem Haus: sie fahren los
    def s_ab(self, ta):
        R, cam, o, P = self._start(ta, [(A0, c15.PACK_K[-1][1]), (C_MAP, (-3.0, -6.0, 1.3, 19.0, -22, 9))])
        c15.haus_licht(R); gx, gy, ga = c15.GESPANN; s = 1.15 * max(0.0, ta - 1261.3) ** 2; s2 = 1.15 * max(0.0, ta - 1261.7) ** 2; x = gx + s; mx = gx - 11.2 + s2
        R.lights = R.lights + [((x + 9.0, gy, 1.5), 20.0, (1.6, 1.44, 1.12)), ((mx + 5.0, gy - 0.5, 1.2), 9.0, (1.0, 0.9, 0.7))]
        R.begin(cam, fog=0.0035); R.draw(self.set); R.draw(self.attic_win, emis=0.35 * (1 - ramp(ta, A0, A0 + 1.2)))
        I.schatten(R, cam, [(x - 2.0, gy, 0.03, 4.6, 1.15, ga), (mx, gy - 0.5, 0.03, 1.1, 0.45, ga)], 0.5, hub=0.07)
        M = I.place(x, gy, 0.03, ga); R.draw(self.car, M); R.draw(self.car_l, M); R.draw(self.beam, M, alpha=0.13, lit=0, depth_write=False)
        R.draw(self.moped, I.place(mx, gy - 0.5, 0.03, ga))
        o.text((96, 92), "AROUND MIDNIGHT", "InterDisplay-Bold.otf", 34, TEXT, P(1261.2, C_MAP + 4.0, 0.5, 0.5), "l", 1.5)
        o.note("House, vehicles and figures are generic models – not the real place or people", 1 - ramp(ta, C_MAP - 0.3, C_MAP + 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    # ---- die Fahrt auf der Karte (Zeitraffer; der Wagen ist schon unterwegs)
    def _welt(self, cam, ta, zs):
        R, co = self.R, self.co; d = cam.dist
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.60, 0.72, 1.0), skyCol=(0.20, 0.25, 0.38), gndCol=(0.05, 0.06, 0.09), stars=1.0)
        R.begin(cam, zs=zs, z0=0.0); co.ground(d)
        if d > 1500: R.draw(co.houses, glow=(0.10, 0.08, 0.05)); R.draw(self.pn_houses, glow=tuple(0.20 * c for c in (1.0, 0.78, 0.46)))
        self.U.draw(cam, ta=ta, tint=0.0)

    def s_karte(self, ta):
        R = self.R; R.hide = 0.0; R.tiles = []; R.lights = []; R.shadow(None); cam = self.fahrt.cam_fern(ta, rand=1.15); self._cam = cam; o = Overlay(cam); P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        zs = 1.0 + 1.0 * ramp(math.log10(cam.dist), 3.4, 4.0); self._welt(cam, ta, zs); self.fahrt.draw(cam, ta)
        a = P(C_MAP - 0.3, C_NAH + 0.3, 0.4, 0.4); self.U.labels(o, cam, a, big=("Pößneck",), zs=zs)
        o.tag((0, 0, (self.h0 + 30) * zs), "THE CLEARING", P(1266.0, C_NAH + 0.3), -120, -60, 24, AMBER)
        o.text((96, 92), "AROUND MIDNIGHT", "InterDisplay-Bold.otf", 34, TEXT, P(1261.2, C_MAP + 4.0, 0.5, 0.5), "l", 1.5)
        o.picture("e-wagen", ta, 1265.4, C_NAH - 0.1, "r", 520, 200)
        o.note("Route: today's road network (© OpenStreetMap contributors) – the roads they actually took are not documented here · villages, forest: today's map, schematic", a)
        return R.end(o.im if o.used else None, bloom=1.0)

    # ---- Nahfahrt: Wagen mit Haenger, das Moped dahinter, auf Nebenstrassen durch den Wald
    def s_nah(self, ta):
        R, U, n = self.R, self.U, self.nah; R.tiles = []; R.shadow(None); R.zs, R.z0 = 1.0, 0.0; cam = n.cam(ta, dist=42, el=14, seite=26); self._cam = cam; o = Overlay(cam)
        R.hide = 12.0; R.lights = [n.licht(ta)]; self._welt(cam, ta, 1.0); n.draw(cam, ta); R.hide = 0.0
        s = n.s(ta) - 17.0; p = n.at(s); ang = n.richtung(s); sv = float(np.interp(s, n.d, n.spur_m)); p = p + np.array([math.sin(ang), -math.cos(ang), 0.0]) * sv
        zb = float(np.asarray(U.hz(np.array([p[0]]), np.array([p[1]]))).ravel()[0]) + 0.97                       # Reifen auf dem Strassenband, leichtes Federn
        I.schatten(R, cam, [(p[0], p[1], zb, 1.3, 0.6, ang)], 0.55, hub=0.03); R.draw(self.moped, I.place(p[0], p[1], zb + 0.02 + 0.008 * math.sin(8.1 * ta), ang))
        o.note("Route: today's road network (© OpenStreetMap contributors) – the roads they actually took are not documented here · vehicles: generic models · trees, posts schematic", pulse(ta, C_NAH - 0.3, C_CLEAR + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0)

    # ------------------------------------------------------------------ die Huelle: liegt, fuellt sich, schwenkt hoch, pendelt aus
    def huelle(self, ta):
        """-> (Matrix der Huelle im Platzraum [ohne Kippen/Heben], stand 0..1). Liegend: neben der Platte flach am Boden."""
        fill = ramp(ta, C_BURN + 0.3, 1286.4); u = (ta - 1285.0) / (1290.6 - 1285.0); rise = ease(u); q = 0.06 + 0.36 * fill + 0.58 * ramp(ta, 1285.4, 1289.8)
        th = (math.pi / 2 - self.slope) * (1 - rise); tu = ta - 1290.0
        if tu > 0: th += math.radians(3.2) * math.sin(2 * math.pi * tu / 3.6) * math.exp(-tu / 3.0) * ramp(tu, 0.0, 0.9)       # pendelt nach
        minz = float(np.min((PROF[:, 1] - mo.MOUTH_Z) * math.cos(th) - q * PROF[:, 0] * abs(math.sin(th))))
        off = 2.3 * abs(math.sin(th)) ** 0.8; pz = max(mo.MOUTH_Z * ramp(rise, 0.2, 0.8), 0.16 + self.g0 * abs(math.sin(th)) - minz)
        M = I.tr(off * math.cos(EDIR), off * math.sin(EDIR), pz) @ I.rz(EDIR) @ I.ry(th) @ np.diag([q, 1.0, 1.0, 1.0]) @ I.rz(-EDIR) @ I.tr(0, 0, -mo.MOUTH_Z)
        self._th = th; return M, rise

    # ------------------------------------------------------------------ die Lichtung
    def s_licht(self, ta, tab, K):
        R, co, h0, hz = self.R, self.co, self.h0, self.hz; R_, cam, o, P = self._start(ta, K)
        lift = self.lift(ta)
        if lift > 0: cam = Cam((cam.target[0], cam.target[1], cam.target[2] + lift), cam.dist, cam.az, cam.el); self._cam = cam; o = Overlay(cam)
        d = cam.dist; G = lambda a, b, k=0.5, col=AM: tuple(c * k * max(pulse(ta, a, b, 0.3, 0.8), 0.0) for c in col)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.34, 0.44, 0.66), skyCol=(0.12, 0.16, 0.26), gndCol=(0.03, 0.04, 0.065), stars=1.0)
        flick = 0.95 + 0.05 * math.sin(ta * 9.0) * math.sin(ta * 3.1)             # ruhiges Flackern (kein Flimmern des ganzen Bildes)
        burner = tab in ("brenn", "platte", "sued", "seile"); fire = (ramp(ta, C_BURN, C_BURN + 0.5) if burner else 0.0) * flick
        if 1328.2 < ta < 1334.8: fire *= 0.35 + 0.65 * max(1 - ramp(ta, 1328.2, 1328.8), ramp(ta, 1334.2, 1334.8))      # Brenner zurueckgenommen, solange geloescht wird
        Menv, stand = self.huelle(ta)
        tilt = math.radians(20.0) * ramp(ta, C_TILT + 0.1, 1320.4) * (1 - ramp(ta, 1324.7, 1326.0))
        burn = ramp(ta, 1320.4, 1322.6) * (1 - ramp(ta, 1328.4, 1330.6)); hole = ramp(ta, 1321.0, 1330.0)
        zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
        R.hide = 14.0 * ramp(d, 12.0, 26.0) if d < 400 else 0.0                      # Schneise durch den Wald
        if tab == "brenn": R.hide = max(R.hide, 27.0 * ramp(d, 26.0, 46.0))             # beim Aufrichten breiter: kein Baum im Vordergrund schneidet die schwenkende Huelle (Rueckmeldung 6, Punkt 25)
        cx, cy, ca = CAR; arrive = ramp(ta, C_CLEAR - 0.9, 1273.2) if tab == "an" else 1.0; lamps = 1 - ramp(ta, 1273.5, 1274.0) if tab == "an" else 0.0
        back = 30.0 * (1 - arrive); px_, py_ = cx - back * math.cos(ca), cy - back * math.sin(ca); mx, my = MOPED[0] - back * math.cos(ca), MOPED[1] - back * math.sin(ca)
        Mc = self.T @ umland.place(px_, py_, hz(px_, py_), ca); Mm = self.T @ umland.place(mx, my, hz(mx, my), ca)
        if tab in ("an", "lausch"): R.lights = [((px_ + 9 * math.cos(ca), py_ + 9 * math.sin(ca), h0 + 1.5), 20.0, tuple(c * 1.6 * lamps for c in (1.0, 0.9, 0.7))), ((21.0, -13.0, h0 + 8.0), 30.0, (1.15, 1.35, 1.9))]
        elif tab == "aus": R.lights = [((-10.0, -6.0, h0 + 14.0), 56.0, (1.5, 1.7, 2.3)), ((12.0, -9.0, h0 + 4.0), 16.0, (0.9, 1.0, 1.3))]
        else:
            pbw = (self.T @ Menv @ np.array([*BURN, 1.0]))[:3]
            R.lights = [((1.5, -1.5, h0 + 2.4 + lift), 14.0, (0.95, 0.72, 0.45)), ((0, 0, h0 + 4.5 + lift), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))),
                        ((0, 0, h0 + 2.6 + lift), 9.0, tuple(c * fire * 1.2 for c in (1.0, 0.7, 0.4))), ((pbw[0] * 1.4, pbw[1] * 1.4, pbw[2] + lift), 30.0, tuple(c * burn * 2.4 * flick for c in (1.0, 0.45, 0.15)))]
        R.begin(cam, zs=zs, z0=0.0); co.ground(d)
        if 1500 < d < 45000: R.draw(co.houses); self.U.draw(cam, ta=ta, tint=0.0, border=0.0)
        if d < 6000: R.draw(co.trees, alpha=1 - ramp(d, 4500.0, 6000.0))
        if tab == "sued":                                                              # ---- Karte: nur eine Grenzlinie, der Weg nach Sueden
            R.hide = 0.0; R.line(co.border, RED, 3.2, ramp(ta, C_SOUTH, 1299.5), 2.4, depth=False)
            R.line(co.way, AMBER, 4.0, P(1299.0, C_ROPES + 0.4), 2.0, to=ramp(ta, 1299.4, 1302.6), dash=260.0, depth=False)
            q = cam.px((0, -4600, (h0 + 80) * zs)); a = P(1300.4, C_ROPES + 0.3)
            if q and a > 0: o.text((q[0] + 26, q[1] - 16), "10 KM" if ta < 1301.8 else "10 KM · ABOUT 20 MIN", "Inter-Bold.otf", 28, AMBER, a, "l", 2.0)
            o.note("Terrain: Mapzen terrain tiles · forest, roads: © OpenStreetMap contributors (today) · border: one line (OSM)", P(C_SOUTH - 0.2, C_ROPES + 0.3, 0.4, 0.4))
        near = d < 400
        # ---- Bodenschatten, Fahrzeuge, Menschen am Boden
        if near:
            S = [(px_ - 2.0 * math.cos(ca), py_ - 2.0 * math.sin(ca), hz(px_, py_) + h0, 4.6, 1.15, ca), (mx, my, hz(mx, my) + h0, 1.1, 0.45, ca)]
            S += self.sh.get(tab, []) if tab != "an" else []
            if tab not in ("an", "lausch") and lift < 0.5: S.append((0.0, 0.0, h0, 1.5))
            I.schatten(R, cam, S, 0.5, hub=0.08)
            if tab in ("aus", "brenn") and self._th > 0.25: I.schatten(R, cam, self.sh_env, 0.30 * ramp(self._th, 0.25, 1.2), hub=0.22)
            R.draw(self.car if tab == "an" else self.car0, Mc)
            if lamps > 0.01: R.draw(self.car_l, Mc, emis=lamps); R.draw(self.beam, Mc, alpha=0.13 * lamps, lit=0, depth_write=False)
            if tab == "an": R.draw(self.moped if lamps > 0.5 else self.moped_aus, Mm)
            else: R.draw(self.moped_p, Mm)
            if tab not in ("an", "lausch"): R.draw(self.stakes, self.T)
            if tab == "lausch": R.draw(self.listen, self.T, glow=G(1277.5, 1279.6, 0.06, (0.8, 0.9, 1.0)))
            elif tab == "aus": R.draw(self.work, self.T)
            elif tab == "brenn": R.draw(self.infl, self.T)
        # ---- Ballon
        Rot = I.rz(LEAN) @ I.ry(tilt) @ I.rz(-LEAN); Tl = self.T.copy(); Tl[2, 3] += lift; M = Tl @ Rot; Me = M @ Menv
        if tab not in ("an", "lausch") and (near or tab == "seile"):
            R.draw(co.platform, M, glow=G(C_PLATE, 1297.4, 0.25))
            if tab in ("platte", "seile"):
                ppl = max(pulse(ta, C_PLATE, 1297.4, 0.3, 0.8) * 0.16, 0.0); R.draw(self.rest, M, glow=tuple(c * ppl for c in AM))
                fr = max(P(1315.7, 1318.4), P(1324.7, 1328.0)); R.draw(self.frank, M, glow=tuple(max(c * ppl, r * 0.45 * fr) for c, r in zip(AM, RD)))
            for e in co.env: R.draw(e, Me, emis=0.22 + (0.63 - 0.22 * (1 - ramp(d, 14.0, 40.0))) * fire * (0.4 + 0.6 * stand), glow=G(1287.2, 1290.8, 0.08))
            hd = R.hide; R.hide = 0.0
            if fire > 0.01:                                                            # Brennerflamme; beim Kippen leckt sie zur ueberhaengenden Wand
                fz = (0.35 + 0.65 * stand) * (0.6 + 0.4 * fire); Sh = np.eye(4); k = 0.42 * tilt / math.radians(20.0); Sh[0, 2], Sh[1, 2] = k * math.cos(BA), k * math.sin(BA)
                Mf = M @ I.tr(0, 0, 2.30) @ Sh @ np.diag([1.0, 1.0, fz, 1.0]) @ I.tr(0, 0, -2.30); R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            if hole > 0.01: self.brand(ta, Me, burn, hole, flick)
            if 1328.1 < ta < 1331.0:                                                  # Feuerloescher (Sinnbild: helle Wolke von der Platte zum Brand)
                q = P(1328.2, 1330.8, 0.3, 0.6); p0 = (M @ np.array([0.5, -0.6, 1.5, 1.0]))[:3]; pb = (Me @ np.array([*BURN, 1.0]))[:3]
                D = []
                for k in range(44):                                                    # Strahl, der sich zum Brand hin auffaechert
                    u = (k / 44.0 + ta * 1.7) % 1.0; w_ = 0.05 + 0.55 * u; D.append([*(p0 + (pb - p0) * u + w_ * np.array([math.sin(k * 2.4 + ta * 3), math.cos(k * 1.7 + ta * 2), 0.7 * math.sin(k * 3.1)])), (0.07 + 0.30 * u) * q, 0.8, 0.85, 0.9])
                R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=0.45, lit=1, alpha=0.30)
            R.hide = hd
            # Linien am Modell (mit Modellmatrix)
            nl = 1 - ramp(d, 55.0, 110.0)
            if nl > 0:
                R.lprog["VP"].write((cam.VP @ Me).T.astype("f4").tobytes())
                R.line(self.seams, (0.10, 0.09, 0.08), 0.05, 0.55 * nl * ramp(stand, 0.3, 0.9), 0.0, meters=True); R.line(self.mouth, (0.85, 0.80, 0.66), 0.07, nl * ramp(stand, 0.2, 0.8), 0.6, meters=True)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes())
            R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.hang, (0.75, 0.72, 0.65), 0.03, ramp(ta, 1290.4, 1292.0), 0.6, meters=True)
            R.lprog["VP"].write((cam.VP @ self.T).T.astype("f4").tobytes())
            hl = P(C_ROPES + 0.2, 1312.0); cut = ramp(ta, 1312.2, 1313.0); snap = ramp(ta, 1324.7, 1324.9); ropes = ramp(ta, 1290.6, 1292.2)
            for i in range(4):
                if i == HOLD:
                    if snap < 1 and ropes > 0:
                        r4 = max(P(1313.4, 1324.8, 0.3, 0.1), 0.0); pc = (Rot @ np.array([CORN[i][0], CORN[i][1], 0.9, 1.0]))[:3]
                        seg = np.array([[pc[0], pc[1], pc[2]], [STAKE[i][0], STAKE[i][1], hz(*STAKE[i]) + 0.05]], np.float32)
                        if not hasattr(self, "_seg") or abs(self._tilt - tilt) > 1e-4: self._seg = R.lines([seg]); self._tilt = tilt
                        R.line(self._seg, tuple(mix(a_, b_, r4) for a_, b_ in zip((0.9, 0.86, 0.7), RD)), 0.05 + 0.03 * r4, ropes, 0.8 + 2.0 * max(hl, r4), meters=True)
                elif cut < 1 and ropes > 0: R.line(self.rope[i], (0.9, 0.86, 0.7), 0.05, ropes * (1.0 - cut), 0.8 + 2.0 * hl, meters=True)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # ---- Schrift: nur Benennungen
        if tab in ("an", "lausch"):                                                    # Ankunft gegen 1 Uhr (gesprochen), auf dem Zeitstrahl der Nacht
            nacht(o, ta, C_CLEAR - 0.2, 1279.4, [(MN, "≈ 0:00 · SET OFF", C_CLEAR - 0.1, TEXT_DIM), (MN + HR, "≈ 1:00 · ARRIVAL", 1270.9, AMBER)], MN + HR)
        if tab == "seile":
            schild(o, cam, (self.T @ np.array([*self.k_frank, 1.0]))[:3], "FRANK, 15", P(1315.7, C_TILT + 0.2), 150, 70, 28, RED)
            if ta > T_LIFT - 0.4:                                                      # Abheben gegen 2 Uhr (Literatur, ungefaehr); die Flugzeit-Uhr laeuft los (weiter in c17)
                nacht(o, ta, T_LIFT - 0.3, A1 + 9, [(MN, "≈ 0:00 · SET OFF", 0.0, TEXT_DIM), (MN + HR, "≈ 1:00 · ARRIVAL", 0.0, TEXT_DIM), (MN + 2 * HR, "≈ 2:00 · LIFT-OFF", T_LIFT + 0.1, AMBER)], MN + 2 * HR)
                uhr(o, float(np.interp(ta, [T_LIFT, T_2000], [0.0, 540.0])), ramp(ta, T_LIFT, T_LIFT + 0.5))
        if tab != "sued":
            note = {"an": "Model · forest: © OpenStreetMap contributors (today) · vehicles, figures and their positions: generic models, assumed", "lausch": "Model · vehicles, figures and their positions: generic models, assumed",
                    "aus": "Model · figures and their positions are assumed · how the envelope was laid out is shown schematically", "brenn": "Model · figures and their positions are assumed · how the envelope filled and rose is shown schematically",
                    "platte": "Model · figures: generic models, positions assumed – not portraits"}.get(tab, "Model · ropes, stakes, position and size of the burn: assumed · figures: generic models")
            t0 = dict(an=C_CLEAR, lausch=C_LISTEN, aus=C_SPREAD, brenn=C_BURN, platte=C_PLATE, seile=C_ROPES)[tab]; t1 = dict(an=C_LISTEN, lausch=C_SPREAD, aus=C_BURN, brenn=C_PLATE, platte=C_SOUTH, seile=A1 + 9)[tab]
            o.note(note, P(t0 - 0.2, t1 + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0)

    def brand(self, ta, Me, burn, hole, flick):
        """Brandstelle: erst Glut und Flammen am Stoff, dann frisst sich das Loch auf; nach dem Loeschen bleibt der verkohlte Rand."""
        R = self.R; c = np.array(BURN); s = 0.30 + 0.70 * hole; Mp = Me @ I.tr(*c) @ np.diag([s, s, s, 1.0]) @ I.tr(*(-c))
        gl = max(burn, 0.30 * (1 - ramp(ta, 1330.6, 1334.5)))                          # Glutsaum: hell beim Brand, glimmt nach
        R.draw(self.b_russ, Mp, alpha=0.55 * min(1.0, hole * 3), lit=1); R.draw(self.b_kohle, Mp); R.draw(self.b_loch, Mp, emis=1.0); R.draw(self.b_fetz, Mp)
        for j, g in enumerate(self.b_glut): R.draw(g, Mp, emis=gl * (0.55 + 0.45 * math.sin(ta * (7.0 + 4.0 * j) + 2.0 * j)) * 1.4, lit=0)
        if burn > 0.01:
            pb = (Me @ np.array([*BURN, 1.0]))[:3]; n = np.array([math.cos(BA), math.sin(BA), 0.0])
            for k, (du, hk, ph) in enumerate(((0.0, 1.0, 0.0), (-0.45, 0.7, 1.9), (0.42, 0.78, 3.1), (0.15, 0.5, 4.4))):     # Flammenzungen, die am Stoff hochlecken
                f = burn * hk * (0.75 + 0.25 * math.sin(ta * 17.0 + ph) * math.sin(ta * 5.3 + 2 * ph)); t_ = np.array([-n[1], n[0], 0.0])
                p = pb + n * 0.30 + t_ * du * s + np.array([0, 0, -0.35 * s]); Mf = I.tr(*p) @ np.diag([1.5 * f, 1.5 * f, 1.25 * f, 1.0]) @ I.tr(0, 0, -2.30)
                R.draw(self.co.flame, Mf, emis=2.6 * burn, lit=0)
            D = []
            for k in range(14):                                                        # Funken
                u = (ta * 0.9 + k * 0.173) % 1.0; a = k * 2.4; D.append([pb[0] + n[0] * (0.4 + 0.5 * u) + 0.5 * math.cos(a) * u, pb[1] + n[1] * (0.4 + 0.5 * u) + 0.5 * math.sin(a) * u, pb[2] + 0.6 + 3.2 * u, 0.045 * (1 - u) * burn + 0.004, 3.0, 1.3, 0.3])
            R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0)

if __name__ == "__main__":
    run(Start())
