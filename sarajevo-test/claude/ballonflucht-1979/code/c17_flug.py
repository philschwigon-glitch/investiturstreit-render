"""Der Flug in der Nacht zum 16. September 1979 (22:18-23:57 der Aufnahme), Fassung 3 (Rueckmeldung 5): schliesst an c16 an
(der Ballon hebt von der Lichtung ab), die acht auf der Plattform aus der Naehe (Haende an den Seilen), Karte ohne Staedtelichter
mit EINER Grenzlinie, der Nachtwaechter in Lobenstein geht und bleibt stehen, Suchscheinwerfer voraus, das Loch, das Streichholz,
das Gas ist leer, Sturz; die Huelle faellt als Tuch ueber die Baumkronen (f_gemein.Tuch), die Plattform setzt schraeg auf.
Nahaufnahmen mit gleitendem Ursprung (F.begin, kein Zittern weit weg vom Kartenursprung), Schnitte als Ueberblendung (F.blende).
Angenommen und im Bild gekennzeichnet: Flugweg = gerade Linie Startplatz-Landeplatz, Hoehenverlauf zwischen den genannten
Werten, Standorte/Reichweite der Scheinwerfer, Haltung der Menschen, Strassenbild in Lobenstein, Wald und Verlauf der Stromleitung.
Rueckmeldung 6: Pausen "sturz" und "stille" (schnitt.py) – der Sturz wird in drei Einstellungen ausgespielt (Seite, von der Plattform nach
unten, vom Boden), Brenner stottert (angenommen), Hoehenanzeige faellt bis 0, Flugzeit-Uhr 0:00–28:00 (gerafft: 9:00 bei 2000 m, dann
gleichmaessig), Schilder auf dunkler Platte. Die Szene rechnet in durchlaufender Zeit tc; die Einstellung mit der Stromleitung ist unveraendert."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I
import f_gemein as F
import zeit as Z
import schnitt as SN
from f_gemein import AM, RD, LOB

A0, A1 = 1338.5, 1437.5
C_NEAR, C_MAP, C_WATCH, C_LIGHT, C_OVER, C_SIDE, C_UNDER = 1342.6, 1349.6, 1365.4, 1372.4, 1379.1, 1388.5, 1397.2
C_HOLE, C_MATCH, C_FALL, C_DOWN, C_JULY, C_CRASH, C_LINE = 1400.7, 1405.5, 1413.1, 1417.5, 1422.0, 1430.3, 1434.5
CUTS = ((C_NEAR, 0.25), (C_MAP, 0.4), (C_WATCH, 0.4), (C_LIGHT, 0.4), (C_OVER, 0.25), (C_SIDE, 0.25), (C_UNDER, 0.25), (C_HOLE, 0.3), (C_MATCH, 0.2), (C_FALL, 0.3), (C_DOWN, 0.2), (C_JULY, 0.2), (C_CRASH, 0.3), (C_LINE, 0.35))
T_TD = 1432.6                                                           # die Plattform setzt auf ("... they crash | into the trees")
# ---- Schnittplan (Rueckmeldung 6): Pause "sturz" (der Sturz wird ausgespielt) und "stille" (nach dem Aufprall).
# tc = durchlaufende Zeit (A0 + Szenenzeit, Pausen eingerechnet); vor der ersten Pause ist tc = ta. X(ta) rechnet Aufnahmezeit in tc um.
P_FALL, D_FALL = SN.pause("sturz"); P_STILL, D_STILL = SN.pause("stille")
X = lambda ta: A0 + SN.szenenzeit(A0, ta)
# Rueckmeldung 7 (Block 2): die lange Stille ist EIN ruhiges Bild (7,4 s, keine Schnitte): die acht aus der Naehe – der Brenner ist tot,
# die Huelle faellt von unten her ein, Peter laesst das Ventil los und legt den Arm um seine Familie, die Eltern ziehen die Kinder an sich,
# Guenter sieht hinab; die Kamera hebt und senkt den Blick langsam, bis unter ihnen der dunkle Wald naeher kommt. Erst dann der Boden (S3).
S1, S3 = P_FALL, P_FALL + 7.4                                                  # Stille aus der Naehe (tc); Sturz vom Boden gesehen
S2 = S3                                                                        # (frueher: zweite Einstellung von der Plattform nach unten – entfallen)
TD_C, LINE_C, END_C = X(T_TD), X(C_LINE), X(A1)
CUTS_C = tuple((X(c), h) for c, h in CUTS if c != C_CRASH) + ((S1, 0.45), (S3, 0.4))
T_LIFT, T_2000 = 1334.8, 1342.5                                         # Abheben (c16), 2000 m erreicht ("in nine minutes")

def flugzeit(tc):
    """Flugzeit in Sekunden (gerafft): 0:00 beim Abheben, 9:00 bei 2000 m (erzaehlt), danach gleichmaessig bis 28:00 beim Aufprall."""
    return float(np.interp(tc, [T_LIFT, T_2000, TD_C], [0.0, 540.0, 1680.0]))

def uhr(o, sek, a, col=TEXT, y=300):
    """Flugzeit-Uhr oben rechts unter der Hoehenanzeige; Ziffern in festen Zellen (kein Zittern beim Laufen)."""
    if a <= 0.004: return
    s = "%d:%02d" % (int(sek) // 60, int(sek) % 60); f = font("InterDisplay-Bold.otf", 50); cw = max(f.getlength(c) for c in "0123456789") / QS + 1.0; x = W - 96.0
    o.text((W - 98, y), "FLIGHT TIME", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
    for ch in reversed(s):
        w_ = cw if ch != ":" else cw * 0.5; x -= w_; o.text((x + w_ / 2, y + 28), ch, "InterDisplay-Bold.otf", 50, col, a, "m", 0.0)

def schild(o, cam, p3, s, a, dx, dy, size, fill, sub=None, dot=True):
    """o.tag mit dunkler Platte hinter der Schrift: lesbar vor Lichtkegeln und hellem Stoff (Rueckmeldung 6, Punkte 26 und 35)."""
    if a <= 0.004: return
    q = cam.px(p3)
    if q is None: return
    f = font("Inter-Bold.otf", size); wd = (sum(f.getlength(ch) for ch in s) + 1.5 * QS * (len(s) - 1)) / QS
    if sub: f2 = font("Inter-Medium.otf", size * 0.66); wd = max(wd, (sum(f2.getlength(ch) for ch in sub) + 0.5 * QS * (len(sub) - 1)) / QS)
    tx, ty = q[0] + dx, q[1] + dy; ox = tx + (22 if dx >= 0 else -22); x0 = ox if dx >= 0 else ox - wd
    o.plate((x0 - 12, ty - 0.35 * size - 10, x0 + wd + 12, ty + (1.19 if sub else 0.35) * size + 10), a * 0.85)
    o.tag(p3, s, a, dx, dy, size, fill, sub=sub, dot=dot)

def schlaff(P0, k, t):
    """Die erkaltende Huelle faellt von unten her ein (k = 0..1): der untere Teil (13 m ueber der Oeffnung) zieht sich zusammen und legt
    sich in drei grosse und sieben kleine Falten, die langsam wandern; der Scheitel bleibt prall. An der Oeffnung nur gleichmaessig enger
    (dort haengen die Seile). Schematisch, angenommen. P0 = Raster der stehenden Huelle (f_gemein.Tuch.P0)."""
    P = P0.copy(); z = P0[..., 2]; f = np.clip(1 - (z - mo.MOUTH_Z) / 11.0, 0, 1); a = np.arctan2(P0[..., 1], P0[..., 0]); g = np.sin(math.pi * f) ** 0.8
    vier = (0.5 + 0.5 * np.cos(4 * a)) * f ** 2 * (1.0 + 0.10 * np.sin(1.7 * t + 2.0 * a))      # zwischen den vier Seilen haengt der Rand der Oeffnung nach innen
    r = 1 - k * (0.10 * f + 0.26 * vier + (0.30 * (0.5 + 0.5 * np.sin(3 * a + 0.9 * t + 0.35 * z)) + 0.10 * (0.5 + 0.5 * np.sin(7 * a - 1.3 * t + 0.8 * z))) * g)
    P[..., 0] *= r; P[..., 1] *= r; P[..., 2] -= k * 0.35 * vier * f; return P

def seile(k):
    """Die vier Eckseile zur (um 10 % * k engeren) Oeffnung."""
    L = mo.ropes()
    for l in L: l[1, :2] *= 1 - 0.10 * k
    return L

def gruppe_sturz(d=1.0, w=0.0, ph=0.0, **kw):
    """Wie f_gemein.gruppe_plattform(duck=d), aber beweglich (je Bild neu): w = Staerke der Bewegung, ph = Phase; halt/blick siehe
    modelle.gruppe(). Haltung angenommen."""
    return F.gruppe_plattform(d, w=w, ph=ph, **kw)
def STILL_K(B, t0, t1):
    """Kamera der Stille: beginnt weit genug, dass man ueber den acht den toten Brenner und die einfallende Oeffnung der Huelle sieht,
    kommt langsam naeher und hebt sich, bis der Blick ueber die Plattform hinab auf den Wald faellt (Schwenk < 3 Grad/s)."""
    a0 = -25.0
    return [(t0, B(2.2, 7.2, a0, -2, 42)), (t1, B(1.2, 4.5, a0 + 18, 24, 42))]
KM_BORDER = 8.9
WX, WY = 2850.0, 260.0                                                  # Lobenstein-Bild: Ballon vom Waechter aus (m), 2000 m hoch

class Flug:
    name, out, DUR = "c17-flug", "probe-flug.mp4", SN.dauer(A0, A1)

    def __init__(self):
        self.co, self.um = co, um = F.welt(); self.R = R = co.R; self.h0 = co.h0; w = co.w; rng = np.random.default_rng(81)
        self.zl = zl = F.Ziel(R, w, co); self.Z = zl.Z; self.zh = zl.zh
        self.L = float(np.hypot(*self.Z)); self.dirv = self.Z / self.L; self.azf = math.degrees(math.atan2(self.dirv[0], self.dirv[1]))
        self.s_lob = float(np.dot(LOB[:2], self.dirv)) / 1000.0; print("Start -> Landeplatz %.1f km, Lobenstein bei km %.1f, %d Baeume" % (self.L / 1000, self.s_lob, zl.n_trees), flush=True)
        s = np.linspace(0, self.L, 200); xs, ys = self.dirv[0] * s, self.dirv[1] * s; self.L_track = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((90, 7), np.float32))
        self.lobh = float(w.height(LOB[0], LOB[1])[0])
        ad, ki = F.gruppe_plattform(); self.adults, self.kids = R.mesh(ad), R.mesh(ki); ad, ki = F.gruppe_plattform(duck=1.0); self.adults_d, self.kids_d = R.mesh(ad), R.mesh(ki)
        self.laub = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((200, 7), np.float32)); self.lb = np.random.default_rng(3).uniform(0, 1, (150, 6))
        self.rails, self.ropes = R.lines(mo.rails()), R.lines(mo.ropes())
        # Scheinwerfer entlang der Grenze (Standorte angenommen)
        B = w.border(); i0 = int(np.argmin(np.hypot(B[:, 0] - self.dirv[0] * 8900, B[:, 1] - self.dirv[1] * 8900))); self.bx = B[i0]
        self.lamps = [B[i0 + k * 30 + 11] for k in range(-9, 10) if 0 <= i0 + k * 30 + 11 < len(B)]
        self.cone = [R.mesh(g) for g in F.kegel()]; self.gn = F.Grenznah(R, um, self.bx)
        self.l300 = R.lines(np.array([[self.Z[0] + x, self.Z[1], self.zh + 24.0] for x in np.linspace(0, 300, 40)], np.float32))
        self.vap = rng.uniform(0, 1, (80, 3))
        rw = np.random.default_rng(5); L_ = []                                   # Fahrtwind im Sturz: kurze senkrechte Striche um den Ballon (Sinnbild), in z periodisch (40 m)
        while len(L_) < 240:
            x, y = rw.uniform(-42, 42, 2)
            if math.hypot(x, y) > 12.0: z = rw.uniform(0, 40); L_.append(np.array([[x, y, z], [x, y, z + rw.uniform(0.9, 2.4)]], np.float32))
        self.wind = R.lines(L_)
        # Lobenstein: Strassenbild (allgemeine Haeuser, kein bestimmter Ort in der Stadt)
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.10, 0.13, 0.13)); g.quads([[(-400, -3.4, 0.03), (400, -3.4, 0.03), (400, 3.4, 0.03), (-400, 3.4, 0.03)]], (0.21, 0.22, 0.24))
        for sy in (-1, 1): g.quads([[(-400, sy * 3.4, 0.05), (400, sy * 3.4, 0.05), (400, sy * 5.2, 0.05), (-400, sy * 5.2, 0.05)][::sy]], (0.30, 0.30, 0.31))
        cols = [(0.56, 0.52, 0.44), (0.50, 0.50, 0.47), (0.60, 0.50, 0.40), (0.47, 0.50, 0.50), (0.60, 0.57, 0.46)]; self.wl = []
        for k in range(-9, 16):
            for sy in (-1, 1):
                x = k * 13.5 + rng.uniform(-1, 1) + (4 if sy < 0 else 0); wd = rng.uniform(8.5, 11.5); h = rng.uniform(5.0, 7.6)
                lit = ((int(rng.integers(3)), 1),) if rng.uniform() < 0.3 else ()
                I.put(g, I.house(wd, 8.0, h, tuple(np.array(cols[rng.integers(5)]) * rng.uniform(0.85, 1.05)), lit=lit), x, sy * 10.4, 0, 0 if sy > 0 else math.pi)
        for x in (-22.0, 14.0, 50.0, 86.0, 122.0):
            I.limb(g, (x, 4.2, 0), (x, 4.2, 5.2), 0.07, 0.05, (0.3, 0.31, 0.33), 6); I.limb(g, (x, 4.2, 5.2), (x, 3.0, 5.4), 0.04, 0.04, (0.3, 0.31, 0.33), 6); g.sphere((x, 3.0, 5.3), 0.14, (1.0, 0.85, 0.55), 1.6, 8, 6); self.wl.append((x, 3.0, 5.0))
        self.town = R.mesh(g); wa = math.atan2(WY, WX)
        self.wa = wa; self.watch_head = (11.0, 1.4, 2.0)

    def waechter(self, ta):
        """Der Nachtwaechter geht die Strasse entlang, wird langsamer, bleibt stehen und zeigt nach oben (Laterne in der Linken)."""
        t = ta - C_WATCH; v = 1.15; ts = 1.7; weg = v * min(t, ts) + (v * 0.5 * (1 - math.exp(-(t - ts) / 0.25)) * 0.5 if t > ts else 0.0)
        end = v * ts + v * 0.25; u = ease(ramp(t, ts - 0.2, ts + 0.9)); ph = 2 * math.pi * weg / I.zyklus(None, "walk", 1.78); sw = 0.32 * (1 - u)
        f = I.figur(1.78, coat=(0.22, 0.24, 0.30), legs=(0.14, 0.15, 0.18), hair=(0.30, 0.30, 0.32), walk=weg / I.zyklus(None, "walk", 1.78),
                    arms=((0.12 - sw * math.sin(ph), 0.3), (mix(0.12 + sw * math.sin(ph), 2.25, u), mix(0.3, 0.12, u))), nod=-0.55 * u)
        hd = f.hands[0]; f.box((hd[0] - 0.07, hd[1] - 0.07, hd[2] - 0.30), (hd[0] + 0.07, hd[1] + 0.07, hd[2] - 0.06), (1.0, 0.8, 0.45), 3.0)
        g = Geo(); ang = self.wa + 0.12; r = end - weg; x, y = 11.0 - r * math.cos(ang), 1.4 - r * math.sin(ang); I.put(g, f, x, y, 0.05, ang)
        return g, (x, y, 2.0)

    # ---------------------------------------------------------------------------------------- Flugbahn
    # alle Bewegungen in durchlaufender Zeit tc (vor der Pause "sturz" ist tc = ta)
    def km(self, ta):
        sl = self.s_lob; L = self.L / 1000
        return float(np.interp(ta, [A0, C_MAP, 1357.6, 1360.8, 1365.4, C_LIGHT, 1393.0, 1397.3, C_HOLE, C_FALL, S1, S1 + 0.01, S3, TD_C], [0.0, 0.5, 0.9, 2.9, sl - 0.2, sl + 0.3, 8.3, 9.4, 10.2, 12.6, L - 0.21, L - 0.21, L - 0.075, L]))

    def alt(self, ta):
        return float(np.interp(ta, [A0, 1342.5, C_FALL, S1, S3, TD_C - 0.8, TD_C], [2000.0, 2000.0, 2000.0, 430.0, 120.0, 14.0, 0.0])) if ta >= C_NEAR else 12.2 + 5.9 * (ta - A0) + (1987.8 - 5.9 * 4.0) * ((ta - A0) / 4.0) ** 3

    def pos(self, ta):
        s = self.km(ta) * 1000.0; x, y = self.dirv * s; g = float(self.co.w.height(x, y)[0]) if s < self.L - 40 else float(self.zl.h(x - self.Z[0], y - self.Z[1])[0])
        return np.array([x, y, g + self.alt(ta)]), g

    def cam(self, ta):
        b, g = self.pos(ta); az = self.azf; Z = self.Z; zh = self.zh; B = lambda dz, *v: (b[0], b[1], b[2] + dz, *v)
        if ta < C_NEAR: K = [(A0, B(13, 70, 4, 2)), (C_NEAR, B(12, 115, 30, -7))]
        elif ta < C_MAP: K = [(C_NEAR, B(1.25, 8.6, -52, 9)), (C_MAP, B(1.25, 7.0, -108, 8))]
        elif ta < C_WATCH:
            m = self.dirv * 7000.0; K = [(C_MAP, (m[0], m[1], self.h0, 27000, az + 6, 42)), (1361.6, (m[0], m[1], self.h0, 24000, az, 40)), (C_WATCH, (LOB[0], LOB[1], self.lobh, 8500, az - 6, 38))]
        elif ta < C_LIGHT:
            a = math.degrees(math.atan2(WX, WY)); K = [(C_WATCH, (19.0, 1.8, 5.2, 17.0, a - 6, -13, 54)), (C_LIGHT, (19.0, 1.8, 5.8, 15.0, a + 3, -15, 54))]
        elif ta < C_OVER: K = [(C_LIGHT, B(10, 300, az + 10, 9)), (C_OVER, B(10, 250, az + 2, 11))]
        elif ta < C_SIDE: K = [(C_OVER, B(0.4, 9.0, az - 22, 15, 50)), (C_SIDE, B(0.4, 7.8, az + 10, 17, 50))]
        elif ta < C_UNDER:
            m = (b[:2] + self.bx[:2]) / 2; K = [(C_SIDE, (m[0], m[1], g + 1150, 5600, az + 84, 4)), (C_UNDER, (self.bx[0], self.bx[1], g + 1100, 5000, az + 70, 6))]
        elif ta < C_HOLE: K = [(C_UNDER, B(0, 3400, az + 190, -31, 46)), (C_HOLE, B(0, 3300, az + 198, -32, 46))]
        elif ta < C_MATCH: K = [(C_HOLE, B(9, 40, -70, -6)), (C_MATCH, B(6.5, 27, -46, -5))]
        elif ta < C_FALL: K = [(C_MATCH, B(1.7, 6.6, 152, 4)), (C_FALL, B(1.7, 5.8, 118, 7))]
        elif ta < C_DOWN: K = [(C_FALL, B(8, 170, az + 200, -24)), (C_DOWN, B(8, 70, az + 186, -30))]
        elif ta < C_JULY: K = [(C_DOWN, B(1.0, 9.5, az + 150, 30, 46)), (C_JULY, B(1.0, 8.5, az + 172, 36, 46))]
        elif ta < S1: K = [(C_JULY, B(1.45, 5.6, 40, 5)), (S1, B(1.45, 5.0, 96, 8))]
        elif ta < S3: K = STILL_K(B, S1, S3)                                                                # die Stille: EIN ruhiges Bild aus der Naehe (siehe oben)
        elif ta < LINE_C:                                                                                   # Sturz 3: vom Boden – der Ballon faellt in die Baeume
            sh = 0.30 * math.exp(-max(ta - TD_C, 0) / 0.35) * math.sin((ta - TD_C) * 38.0) if ta > TD_C else 0.0
            K = [(S3, (Z[0], Z[1] - 1, zh + 66, 175, 19, 5)), (TD_C + 0.4, (Z[0] + 1, Z[1] - 2, zh + 13 + sh, 72, 23, 12)), (LINE_C, (Z[0] + 2, Z[1] - 2, zh + 9 + sh, 62, 26, 14))]
        else: K = [(LINE_C, (Z[0] + 120, Z[1], zh + 16, 470, 6, 17)), (END_C, (Z[0] + 125, Z[1], zh + 16, 410, 14, 14))]
        c = campath([(t - A0, v) for t, v in K], ta - A0)
        if c.dist < 600 and not (C_WATCH <= ta < C_LIGHT):                           # Nahaufnahmen in der Hoehe: das Land tief unten bleibt sichtbar
            c.near = max(c.near, 0.4); c.far = 70000.0; c.P = perspective(c.fov, W / H, c.near, c.far); c.VP = c.P @ c.V
        return c

    def haltung(self, tc, ta):
        """Haltung der acht je Zeit (modelle.gruppe): dezent, langsam, nie im Gleichtakt. Angenommen."""
        hoch = max(pulse(ta, 1405.6, 1406.5, 0.35, 0.4), pulse(ta, 1407.8, 1408.6, 0.35, 0.4)) if ta < C_FALL else 0.0
        if tc < S1:
            d = 0.15 * ramp(ta, 1409.7, 1412.5) + 0.35 * ramp(tc, C_FALL, C_FALL + 3.0); blick = pulse(tc, C_DOWN + 0.4, C_JULY - 0.3, 0.9, 0.6) if tc >= C_DOWN - 1 else 0.0; halt = 1.0
        elif tc < S3:
            ps = tc - S1; halt = 1 - ease(ramp(ps, 1.3, 2.9)); d = 0.5 + 0.5 * ease(ramp(ps, 1.8, 5.2)); blick = ease(ramp(ps, 3.0, 4.4)) * (1 - 0.75 * ease(ramp(ps, 5.8, 7.2)))
        else: halt, blick = 0.0, 0.0; d = 1.0 + 0.4 * ramp(tc, TD_C - 1.6, TD_C - 0.2) - 0.75 * ramp(tc, TD_C + 1.3, TD_C + 3.4)
        w = 0.5 if tc < TD_C else 0.5 + 0.9 * math.exp(-(tc - TD_C) / 0.5)             # nach dem Aufprall ein kurzer Ruck
        return dict(d=d, w=w, ph=tc * 1.1, halt=halt, blick=blick, hoch=hoch)

    # ---------------------------------------------------------------------------------------- Bild
    XF = 0.9                                                                 # Ueberblendung aus dem letzten Bild von c16 (andere Welt/Baeume -> sonst Sprung am Schnitt)
    def frame(self, t):
        img = F.blende(self.bild, t + A0, CUTS_C)
        if t < self.XF:
            if getattr(self, "_vor", None) is None:
                import subprocess, tempfile, c16_start
                from PIL import Image
                f = os.path.join(tempfile.mkdtemp(), "c16-ende.png")
                subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "c16_start.py"), "still", f, "%.4f" % (c16_start.A1 - c16_start.A0 - 1 / 30.0)], check=True, stdout=subprocess.DEVNULL)
                self._vor = np.asarray(Image.open(f).convert("RGB"), np.float32)
            u = ease(t / self.XF); img = (self._vor * (1 - u) + np.asarray(img, np.float32) * u + 0.5).astype(np.uint8)
        return img

    def bild(self, tc):
        ta, ps, pn = SN.zeit(A0, tc - A0, A1)                                    # ta = Aufnahmezeit (steht in den Pausen), tc laeuft durch
        R, co, um, zl = self.R, self.co, self.um, self.zl; t = ta - A0; cam = self.cam(tc); d = cam.dist; o = Overlay(cam)
        b, gnd = self.pos(tc); alt = self.alt(tc); Z_ = self.Z; zh = self.zh
        still_a = 1 - ramp(tc, S1 - 0.9, S1 - 0.2) * (1 - ramp(tc, S3 - 0.1, S3 + 0.6))       # in der Stille keine Anzeigen (das Bild soll allein stehen)
        clock = lambda: uhr(o, flugzeit(tc), still_a, AMBER if tc >= TD_C else TEXT) if tc < LINE_C else None
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        def zahl(s, sub, a, col=AMBER, note=None):
            o.text((W - 96, 150), s, "InterDisplay-Bold.otf", 76, col, a, "r", 1.0); o.text((W - 98, 104), sub, "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
            if note: o.text((W - 98, 246), note, "Inter-SemiBold.otf", 19, col, a, "r", 2.5)
        meter = lambda a, col=AMBER, note=None: zahl("%s M" % format(int(round(alt / 10.0) * 10), ","), "ALTITUDE", a, col, note)
        fade = 1 - ramp(ta, A1 - 0.05, A1 + 1)
        flick = 0.86 + 0.14 * math.sin(tc * 23.0) * math.sin(tc * 7.3)
        on = 1.0
        if ta >= 1402.8: on = 0.0
        if 1406.3 <= ta < 1407.5 or 1408.4 <= ta < 1409.7: on = 0.62
        fire = on * flick; hole = 0.45 + 0.55 * ramp(ta, C_HOLE, 1402.8)
        R.env.update(F.MOON); R.tiles = []; R.off = None

        if C_WATCH <= ta < C_LIGHT:                                                   # ---- Lobenstein: der Nachtwaechter geht, bleibt stehen, schaut hoch
            R.hide = 0.0; R.lights = [(p, 15.0, (1.0, 0.8, 0.5)) for p in self.wl[:3]] + [((10.0, 0.6, 2.6), 6.0, (0.6, 0.5, 0.36))]
            R.begin(cam, fog=0.004); g, kopf = self.waechter(ta)
            R.draw(self.town); I.schatten(R, cam, [(kopf[0], kopf[1], 0.05, 0.42)], 0.4); R.draw(F.frisch(R, "wae", g), glow=tuple(c * 0.25 * P(1367.4, 1370.2, 0.4, 0.8) for c in AM))
            pb_ = np.array([11.0 + WX, 1.4 + WY, 2000.0]); S = 2.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = pb_
            for e in co.env: R.draw(e, M, emis=2.2 * flick, lit=0)
            R.draw(co.flame, M, emis=4.0 * flick, lit=0)
            o.tag(kopf, "NIGHT WATCHMAN", P(1367.6, C_LIGHT + 1), 110, -30, 24, TEXT, sub="Lobenstein")
            o.note("Lobenstein: generic houses and figure – not the real street or person · balloon drawn at twice its size", P(C_WATCH + 0.5, C_LIGHT + 1, 0.4, 0.4)); clock()
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        is_map = C_MAP <= ta < C_WATCH
        zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
        dark = ramp(ta, 1409.7, 1412.5)
        R.hide = 0.0                                                                  # kein Schrumpfen von Baeumen: die Sichtachse ist eine feste Schneise (f_gemein.SCHNEISEN)
        if not is_map: R.env.update(sunCol=(0.50, 0.57, 0.78), skyCol=(0.22, 0.26, 0.37), gndCol=(0.07, 0.08, 0.11))
        R.lights = [((b[0], b[1], b[2] + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))), ((b[0], b[1], b[2] + 2.5), 9.0, tuple(c * (fire * 1.0 + 0.16 * dark) for c in (1.0, 0.7, 0.4))),
                    ((b[0] - 3, b[1] - 4, b[2] + 4.0), 14.0, tuple(c * 0.75 * dark for c in (0.55, 0.65, 0.95)))]
        if tc >= S3:
            R.env.update(sunCol=(0.56, 0.64, 0.86), skyCol=(0.25, 0.29, 0.41), gndCol=(0.08, 0.09, 0.12)); W3 = lambda x, y, z: (Z_[0] + x, Z_[1] + y, zh + z)
            R.lights = [(W3(5, -8, 6.0), 30.0, (0.50, 0.56, 0.76)), (W3(7, 0, 3.5), 12.0, (0.30, 0.34, 0.46)), (W3(30, -14, 5.0), 22.0, (0.42, 0.47, 0.64)), (W3(-9, 3, 9.0), 30.0, (0.36, 0.40, 0.52))]
        F.begin(R, cam, zs=zs, z0=0.0, fog=None if is_map else 0.9 / max(d * 14, 9000.0) if tc < S3 else 0.9 / 2600.0)
        if ta < C_FALL:
            de = max(d, 4500.0 * ramp(alt, 150.0, 700.0) + alt * 2.2); co.ground(de)   # am Anfang die Lichtung wie in c16; der Wald blendet mit der Hoehe aus
            if de < 6000: R.draw(co.trees, alpha=1 - ramp(de, 4500.0, 6000.0))
            if d < 45000: R.draw(co.houses)
        else:
            zl.ground()
        hd = R.hide; R.hide = 0.0
        um.draw(cam if is_map else F.fern(13000.0), ta=ta, tint=0.0, outline=0.0, roads=0.8 if is_map else 0.4 - 0.3 * ramp(tc, S1 - 0.5, S1 + 0.5) * (1 - ramp(tc, LINE_C - 0.4, LINE_C + 0.4)), border=0.0, lights=0.0)

        if is_map:                                                                    # ---- Karte: der Punkt kriecht auf die rote Linie zu
            u = self.km(ta) * 1000 / self.L
            R.line(next(g_ for lim, g_ in um._glod if math.log10(d) < lim), RED, 3.0, 1.0, 2.0, depth="vorn", vor=0.5)                       # EINE Grenzlinie
            R.line(self.L_track, AMBER, 2.8, 0.9, 1.5, to=u, depth=False); R.line(self.L_track, (0.8, 0.8, 0.85), 1.6, 0.4, 0.8, frm=u, to=KM_BORDER * 1000 / self.L, dash=260.0, depth=False)
            S = d / 620.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = (b[0], b[1], gnd * zs + 2000.0 - mo.MOUTH_Z * S)
            for e in co.env: R.draw(e, M, emis=1.3, zs=1.0)
            R.draw(R.instances(self.mark, np.array([[b[0], b[1], gnd * zs + 40, d / 150.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.4, lit=0, zs=1.0)
            lob = P(1362.0, C_WATCH + 1)
            if lob > 0: R.draw(R.instances(self.mark, np.array([[LOB[0], LOB[1], (self.lobh + 30) * zs, d / 130.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.2, lit=0, alpha=0.8 * lob, zs=1.0)
            um.labels(o, cam, 0.9 * lob, only=("Lobenstein",), big=("Lobenstein",), zs=zs)
            if ta < 1354.8: zahl("30 KM/H", "WIND FROM THE NORTH", P(1351.8, 1354.6, 0.3, 0.3))
            togo = max(KM_BORDER - self.km(ta), 0.0); zahl("%.1f KM" % togo, "TO THE BORDER", P(1354.8, C_WATCH + 1))
            o.tag((self.bx[0], self.bx[1], (self.bx[2] + 40) * zs), "THE BORDER", P(C_MAP + 0.6, 1362.0), 170, -50, 28, RED)
            o.tag((0, 0, (self.h0 + 30) * zs), "THE CLEARING", P(C_MAP + 0.6, 1359.0), 130, 60, 22)
            o.note("Terrain: Mapzen terrain tiles · roads: today's map · track = straight line between launch and landing site (real track not documented) · balloon not to scale", P(C_MAP + 0.6, C_WATCH + 1, 0.4, 0.4)); clock()
            R.hide = hd
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_LIGHT <= ta < C_HOLE: self.gn.draw(1.0, 3.0, 2.0)                        # EINE Grenzlinie, in der Ferne verblassend
        # ---- Ballon in wahrer Groesse, Menschen auf der Plattform
        M = np.eye(4); M[:3, 3] = b; lw = lambda Mx: R.lprog["VP"].write((cam.VP @ Mx).T.astype("f4").tobytes())
        fall = ramp(tc, C_FALL, C_FALL + 3.0)                                         # im Sturz pendelt die Plattform unter der Huelle (Drehpunkt 15 m ueber der Platte)
        if fall > 0 and tc < S3: M = M @ I.tr(0, 0, 15.0) @ I.rx(math.radians(2.6) * fall * math.sin((tc - C_FALL) * 1.3 + 1.0)) @ I.ry(math.radians(3.4) * fall * math.sin((tc - C_FALL) * 1.9)) @ I.tr(0, 0, -15.0)
        if tc >= S3:                                                             # ---- Sturz in die Baeume: Huelle als Tuch, Plattform setzt schraeg auf
            rel = np.array([-self.dirv[0] * (self.L - self.km(tc) * 1000.0), -self.dirv[1] * (self.L - self.km(tc) * 1000.0), alt]); k = ease(ramp(tc, TD_C, TD_C + 0.45)); hop = 0.22 * math.sin(math.pi * ramp(tc, TD_C + 0.05, TD_C + 0.5)) * (1 - k * 0.5)
            lean = 0.30 * ramp(tc, S3, TD_C + 0.4); tu = zl.tuch; P0 = schlaff(tu.P0, 1.0, S3 + 0.25 * (tc - S3)); P0 = P0 + np.array([F.TUCH_D[0], F.TUCH_D[1], -0.10]) * (lean * np.maximum(P0[..., 2:3] - mo.MOUTH_Z, 0.0)) + rel
            uc = ramp(tc, TD_C - 0.4, TD_C + 2.4); Pt = tu.form(uc, P0); m = tu.netz(Pt)
            R.draw(m, zl.M, emis=0.20)
            Mp = zl.M @ I.tr(rel[0] + 0.3 * k, rel[1] + 0.2 * k, rel[2] - 0.04 * k + hop) @ I.ry(0.16 * k - 0.10 * math.sin(math.pi * ramp(tc, TD_C, TD_C + 0.5)))
            R.draw(co.platform, Mp); a1 = 1 - ramp(tc, TD_C - 0.2, TD_C + 0.4)
            if a1 > 0: lw(Mp); R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.ropes, (0.75, 0.72, 0.65), 0.03, a1, 0.6, meters=True)
            else: lw(Mp); R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True)
            if a1 < 1: lw(zl.M); R.line(tu.seile, (0.75, 0.72, 0.65), 0.03, 1 - a1, 0.6, meters=True)
            lw(np.eye(4))
            ad_, ki_ = gruppe_sturz(**self.haltung(tc, ta)); R.draw(F.frisch(R, "st_ad", ad_), Mp); R.draw(F.frisch(R, "st_ki", ki_), Mp); R.hide = hd
            if tc > TD_C - 0.4:                                                       # Laub und Zweige stieben auf, wo das Tuch in die Kronen faellt; Staub an der Plattform (Sinnbild)
                D = []
                for v in self.lb:
                    al = 3.0 + 19.0 * v[0]; t0 = TD_C - 0.2 + 0.085 * al * (0.6 + 0.4 * v[5]); tt = tc - t0
                    if not 0 < tt < 2.2: continue
                    ac = (v[1] - 0.5) * 9.0; i_ = min(int(v[0] * (len(tu.P1) - 1)), len(tu.P1) - 1); z0 = float(tu.P1[i_, 0, 2]) + 0.4
                    x = 0.3 + al * F.TUCH_D[0] - ac * F.TUCH_D[1] + (v[2] - 0.5) * 3.0 * tt; y = 0.2 + al * F.TUCH_D[1] + ac * F.TUCH_D[0] + (v[3] - 0.5) * 3.0 * tt
                    z = z0 + (2.5 + 4.0 * v[4]) * tt - 4.9 * tt * tt
                    if z > 0: D.append([Z_[0] + x, Z_[1] + y, zh + z, 0.10 + 0.08 * v[5], 0.10 + 0.10 * v[4], 0.24 + 0.12 * v[3], 0.12])
                for q in range(10):
                    tt = tc - TD_C - 0.02 * q
                    if 0 < tt < 1.6: an = q * 0.63; r = 0.9 + 2.2 * tt ** 0.6; D.append([Z_[0] + 0.3 + r * math.cos(an), Z_[1] + 0.2 + r * math.sin(an), zh + 0.25 + 0.5 * tt, (0.35 + 0.5 * tt) * (1 - tt / 1.6) ** 0.5, 0.30, 0.31, 0.30])
                if D: R.draw(R.instances(self.laub, np.array(D[:200], np.float32)), emis=0.55, lit=0)
            if ta >= C_LINE:
                zl.leitung(P(C_LINE, A1 + 1, 0.4, 0.3)); R.line(self.l300, AMBER, 2.6, P(1434.9, A1 + 1), 1.8, to=ramp(ta, 1434.9, 1436.0), dash=12.0, depth=False)
        else:
            ks = 0.40 * ramp(tc, C_FALL, C_FALL + 5.0) + 0.60 * ease(ramp(tc, S1 - 3.0, S3 - 1.0))     # die Huelle faellt von unten her ein (schlaff)
            R.draw(co.platform, M)
            if ks > 0:
                R.draw(F.frisch(R, "huelle", zl.tuch.geo(schlaff(zl.tuch.P0, ks, tc))), M, emis=(0.10 + 0.75 * fire + 0.22 * dark) * (1 - 0.72 * ramp(tc, S1 - 1.0, S1 + 1.5)))
                kq = round(ks, 2)
                if getattr(self, "_rk", None) != kq:
                    alt_ = getattr(self, "_rl", None); self._rl = R.lines(seile(kq)); self._rk = kq
                    if alt_ is not None:
                        try: alt_[0].release()
                        except Exception: pass
                rp = self._rl
            else:
                rp = self.ropes
                for e in co.env: R.draw(e, M, emis=0.10 + 0.75 * fire + 0.22 * dark)
            lw(M); R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(rp, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True); lw(np.eye(4))
            kg = max(P(1345.6, C_MAP + 1, 0.3, 0.6), 0.0) * 0.5; du = ta >= C_MATCH; inf = {}
            if du:                                                                    # ab dem Streichholz: Haltung je Bild (dezent; siehe haltung())
                ad_, ki_ = gruppe_sturz(info=inf, **self.haltung(tc, ta))
                R.draw(F.frisch(R, "st_ad", ad_), M); R.draw(F.frisch(R, "st_ki", ki_), M)
            else: R.draw(self.adults, M, glow=tuple(c * 0.4 * P(C_OVER + 0.2, 1382.0, 0.4, 1.0) for c in AM)); R.draw(self.kids, M, glow=tuple(c * kg for c in AM))
            if fire > 0.01:
                fz = 0.6 + 0.4 * fire; Mf = M.copy(); Mf[2, 2] = fz; Mf[2, 3] = b[2] + 2.30 * (1 - fz); R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            pb = b + np.array([2.0, -2.65, mo.MOUTH_Z + 3.0]); D = [[pb[0], pb[1], pb[2], 1.15 * hole, 0.02, 0.02, 0.03]]
            if 1402.6 < ta < C_FALL:                                                  # ausstroemende Luft (Sinnbild)
                for v in self.vap:
                    u = (v[0] + ta * 0.9) % 1.0; D.append([pb[0] + 0.6 * u * 4 + 0.4 * (v[1] - 0.5), pb[1] - 0.8 * u * 4 + 0.4 * (v[2] - 0.5), pb[2] + 1.5 * u, 0.07 * math.sin(math.pi * u), 0.7, 0.78, 0.9])
            if (1405.7 <= ta < 1406.4 or 1407.9 <= ta < 1408.5):                     # Streichholz am Brenner
                hp = (M @ np.append(inf.get("peter_hand", (-0.17, -0.17, 2.1)), 1.0))[:3]; D.append([hp[0] + 0.03, hp[1] + 0.03, hp[2] + 0.09, 0.040, 3.0, 2.2, 1.0])
            R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0)
        if C_LIGHT <= ta < C_HOLE:                                                    # ---- Suchscheinwerfer (Standorte angenommen)
            sw = ramp(ta, 1375.1, 1376.3)
            for i, Lp in enumerate(self.lamps):
                a = i * 1.3 + ta * (0.35 + 0.05 * (i % 5)); tl = 0.5 + 0.35 * math.sin(a * 0.8 + i)
                dv = np.array([math.sin(tl) * math.cos(a), math.sin(tl) * math.sin(a), math.cos(tl)]); ln = 1500.0
                Mb = np.eye(4); ex = np.cross(dv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dv, ex)
                Mb[:3, 0], Mb[:3, 1], Mb[:3, 2], Mb[:3, 3] = ex, ey, dv, (Lp[0], Lp[1], Lp[2])
                for k, cm in enumerate(self.cone): R.draw(cm, Mb, alpha=sw * (0.34, 0.20, 0.09)[k], lit=0, emis=1.0)
            if sw > 0: R.draw(R.instances(self.mark, np.array([[Lp[0], Lp[1], Lp[2] + 10, 26.0, 1.0, 0.95, 0.8] for Lp in self.lamps], np.float32)), emis=2.0 * sw, lit=0)
        R.hide = hd

        # ---- Schrift: nur Benennungen (Hoehe, Temperatur, Grenze, Bauteil, Datum, Zahl)
        if ta < C_MAP:
            meter(P(A0 + 0.3, C_MAP + 1)); o.text((W - 98, 246), "−8 °C", "InterDisplay-Bold.otf", 44, (150, 195, 255), P(1346.6, C_MAP + 1), "r", 1.0)
            o.note("Figures: generic models, positions assumed – not portraits · climb shown compressed (2,000 m took about nine minutes)", P(C_NEAR + 0.3, C_MAP + 1, 0.4, 0.4))
        elif ta < C_HOLE:
            if ta < C_OVER: schild(o, cam, (self.bx[0], self.bx[1], self.bx[2] + 30), "THE BORDER", P(C_LIGHT + 0.5, C_OVER + 1), 150, 80, 28, RED, sub="searchlights" if ta > 1375.1 else None)
            if C_SIDE <= ta < C_UNDER: schild(o, cam, tuple(b + np.array([0, 0, 30.0])), "THE BALLOON", P(C_SIDE + 0.3, C_UNDER + 1), -170, 50, 24, AMBER, dot=False); schild(o, cam, (self.bx[0], self.bx[1], self.bx[2] + 30), "THE BORDER", P(C_SIDE + 0.3, C_UNDER + 1), 90, 90, 24, RED)
            meter(P(C_LIGHT + 0.6, C_HOLE + 1))
            o.note("Position, number and reach of the searchlights are assumed · figures: generic models", P(C_LIGHT + 0.6, C_HOLE + 1, 0.4, 0.4))
        elif ta < C_FALL:
            if ta < C_MATCH: schild(o, cam, tuple(b + np.array([2.0, -2.65, mo.MOUTH_Z + 3.0])), "THE BURN HOLE", P(C_HOLE + 0.3, C_MATCH + 1), 190, 40, 28, RED)
            meter(P(C_HOLE + 0.5, C_FALL + 1))
            o.note("Position and size of the hole are assumed · figures: generic models", P(C_HOLE + 0.5, C_FALL + 1, 0.4, 0.4))
        elif tc < S3:
            meter(P(C_FALL + 0.3, C_CRASH + 1) * (1 - ramp(tc, S1 - 0.9, S1 - 0.2)), RED)
            # Block 5: hier steht KEINE Zeittafel mehr – sie verdeckte Plattform und Beine der acht, gerade waehrend sie sinken ("in July" sagt der Sprecher selbst). Wieder einschalten: Z.faden(o, ta, C_JULY + 0.6, 1427.2, [Z.S("flug2", 1423.4, titel="BALLOON 2: 180 M SHORT"), Z.S("flucht", 1424.4)], fenster="sommer", a=1 - ramp(tc, S1 - 0.7, S1 - 0.1))
            o.note("Altitude between the stated values is assumed · flight time shown compressed · figures: generic models" if tc < S1 else "What happened on the platform during the fall is not documented – postures, the sagging envelope and the rate of descent are assumed · figures: generic models", P(C_FALL + 0.5, C_CRASH + 1, 0.4, 0.4))
        else:
            if tc >= LINE_C: zahl("28 MINUTES", "IN THE AIR", P(C_CRASH + 0.2, A1 + 1), AMBER)
            q = cam.px((self.Z[0] + 150, self.Z[1], self.zh + 28)); a = P(1435.2, A1 + 1)
            if q and ta >= C_LINE: o.text((q[0], q[1] - 50), "300 M", "InterDisplay-Bold.otf", 40, AMBER, a, "m", 1.0)
            if ta >= C_LINE:
                o.tag((self.Z[0] + 300, self.Z[1], self.zh + 34), "HIGH-VOLTAGE POWER LINE", P(1434.9, A1 + 1), -60, -130, 24, TEXT)
                o.tag((self.Z[0] - 8, self.Z[1], self.zh + 16), "THE BALLOON", P(1434.9, A1 + 1), 50, -110, 24, AMBER)
            o.note("Forest, clearing, the fall of the envelope and the course of the power line are schematic · figures: generic models", P(C_CRASH + 0.5, A1 + 1, 0.4, 0.3))
        clock()
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Flug())
