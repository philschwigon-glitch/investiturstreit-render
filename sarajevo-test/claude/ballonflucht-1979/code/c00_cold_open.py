"""Cold Open (0:00-1:08). Zeiten: Wortanfaenge der Aufnahme (faster-whisper small.en, Wortzeiten; Abgleich mit quellen/transkript.srt).
Fassung 3: Figuren mit Haltung (innen.cast), Umland (Staedte, Strassen, durchgehende Grenze), jede Einblendung auf dem Wort."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, ZIEL
import welt
import modelle as mo
import innen as I
from umland import Umland

def crew():
    """Acht Figuren auf der Plattform (allgemeine Modelle, Stellung angenommen) -> vier Netze: Vaeter, Muetter, drei Kinder, Juengster."""
    z = 0.16; out = lambda x, y: math.atan2(y, x)
    def at(g, f, x, y, ang, dz=0.0, fx=0.0, fy=0.0):
        c, s_ = math.cos(ang), math.sin(ang); I.put(g, f, x + c * fx - s_ * fy, y + s_ * fx + c * fy, z + dz, ang)
    fa, mu, ki, ba = Geo(), Geo(), Geo(), Geo()
    r = 0.66; C = lambda deg, rad=r: (rad * math.cos(math.radians(deg - 90)), rad * math.sin(math.radians(deg - 90)))   # -90: Mutter mit Kind zur Kamera (11-14 s)
    # Vater 1 (hintere Ecke): zur Mitte gewandt, eine Hand am Brenner, Blick nach oben in die Huelle
    x, y = C(135); at(fa, I.cast("peter", arms=((0.25, 0.5), (2.05, 0.55)), nod=-0.45), x, y, out(-x, -y))
    # Vater 2 (Seite): nach aussen, eine Hand an der Leine, schaut zum Waldrand
    x, y = C(-90, 0.56); at(fa, I.cast("guenter", arms=((1.0, 0.75), (0.3, 0.5)), turn=0.6), x, y, out(x, y))
    # Mutter 1 traegt den Zweijaehrigen, Kopf zu ihm geneigt
    x, y = C(45, 0.60); a = out(x, y); at(mu, I.cast("doris", arms=((0.95, 1.45), (0.95, 1.45)), nod=0.35, lean=0.06), x, y, a)
    at(ba, I.cast("baby", sit=True, seat=0.0, arms=((1.5, 0.5), (1.5, 0.5)), nod=0.2, lean=0.15), x, y, a + math.pi, dz=0.92, fx=-0.30, fy=0.03)
    # Mutter 2: Arm um den Fuenfjaehrigen, zu ihm hinuntergebeugt
    x, y = C(-45); at(mu, I.cast("petra", arms=((0.75, 0.5), (0.3, 0.5)), spread=0.35, nod=0.45, lean=0.12, turn=0.5), x, y, out(x, y))
    x, y = C(-4, 0.60); at(ki, I.cast("sohn", arms=((0.2, 0.3), (1.3, 0.6)), nod=0.1), x, y, out(x, y))
    # die beiden Grossen: Haende an der Waescheleine
    x, y = C(90, 0.58); at(ki, I.cast("frank", arms=((1.0, 0.75), (1.0, 0.75)), lean=0.08, turn=-0.4), x, y, out(x, y))
    x, y = C(-135, 0.70); at(ki, I.cast("andreas", arms=((1.2, 0.6), (1.2, 0.6)), lean=0.1, turn=-0.45, nod=-0.1), x, y, out(x, y))
    return fa, mu, ki, ba

class ColdOpen:
    name, out, DUR = "c00-cold-open", "probe-cold-open.mp4", 68.2

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt(); self.h0 = h0 = w.h0
        self.t_near = R.mesh(w.terrain(-900, 900, -900, 900, 10.0, canopy=15.0, tree_r=740.0, skirt=4.0))
        self.t_mid = R.mesh(w.terrain(-3000, 3000, -3000, 3000, 30.0, hole=(-880, 880, -880, 880), canopy=15.0, skirt=6.0))
        self.t_far = R.mesh(w.terrain(-36000, 36000, -34000, 30000, 150.0, hole=(-2960, 2960, -2960, 2960), forest=False))
        self.t_fill = R.mesh(w.terrain(-3000, 3000, -3000, 3000, 60.0, forest=False))   # ohne Wald: Fernsicht (kein Wald-Viereck)
        self.t_wide = R.mesh(w.terrain(-230000, 230000, -230000, 230000, 1000.0, hole=(-35500, 35500, -33500, 29500)))
        tg, inst = w.trees(760.0); self.tree_inst = inst; self.trees = R.mesh(tg, inst); print("Baeume", len(inst), flush=True)
        # Feste Sichtschneisen statt R.hide (Rueckmeldung 7): alle Baeume, die in einer Einstellung dieser Szene zwischen Kamera und
        # Ballon stuenden, fehlen von Anfang an – danach bleibt jeder Baum an seinem Ort. Andere Szenen (c16, c19) rufen lichten() mit
        # ihren eigenen Kameras auf.
        self.lichten(welt.sichtachsen(self.cam, 0.0, self.DUR, 0.1, bis=1500.0))
        big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        self.houses = R.mesh(w.houses())
        self.border = R.lines(w.border())
        C = w.countries(0.0); self.c_east, self.c_west, self.c_rest, self.c_berlin = R.mesh(C["ost"]), R.mesh(C["west"]), R.mesh(C["rest"]), R.mesh(C["berlin"])
        self.inner = R.lines(w.inner_border(0.0))
        envs, self.envcol = mo.envelope(); self.env = [R.mesh(e) for e in envs]
        self.platform = R.mesh(mo.platform()); self.people = [R.mesh(g) for g in crew()]; self.flame = R.mesh(mo.flame())
        up = lambda L: [l + np.array([0, 0, h0], np.float32) for l in L]
        self.rails, self.ropes = R.lines(up(mo.rails())), R.lines(up(mo.ropes()))
        L, wins, box, self.BH = mo.building(); self.b_lines, self.b_wins, self.b_box = R.lines(L), R.lines(wins), R.mesh(box)
        self.way = R.lines(w.drape([list(p) for p in zip(*__import__('welt').inv(np.zeros(60), np.linspace(-300, -13500, 60)))], 60.0))
        self.M0 = np.eye(4); self.M0[2, 3] = h0                       # Modelle auf Gelaendehoehe am Startplatz
        self.MB = np.eye(4); self.MB[:3, 3] = (17.0, -6.0, h0)        # Vergleichshaus neben dem Ballon
        self.pc = mo.panel_centers()
        # Grenze ohne Ende: wo die genaue Linie (OSM, Thueringen/Bayern) aufhoert, setzt die grobe (Natural Earth) fort – nie beide uebereinander
        from scipy.spatial import cKDTree
        B = np.asarray(w.border()); tree = cKDTree(B[:, :2]); rest = []
        for L in w.inner_border(0.0):
            L = np.asarray(L, np.float64); far_ = tree.query(L[:, :2])[0] > 2500.0; i = 0
            while i < len(L):
                if not far_[i]: i += 1; continue
                j = i
                while j < len(L) and far_[j]: j += 1
                seg = L[max(i - 1, 0):min(j + 1, len(L))].copy(); seg[:, 2] = w.height(seg[:, 0], seg[:, 1]) + 30.0
                if len(seg) > 1: rest.append(seg.astype(np.float32))
                i = j
        self.border_rest = R.lines(rest)
        P = B; self.bpic = tuple(float(v) for v in P[np.argmin(np.abs(P[:, 0] - 3600.0) + 1e3 * (np.abs(P[:, 1] + 9000) > 4000))])
        self.um = Umland(R, w, terrain=False)                      # Staedte, Strassen, durchgehende Grenze (Gelaende ist schon da)

    # Zeitplan (Sekunden der Aufnahme)
    # Wortanfaenge: eight 5.14 | fathers 8.26 (two 7.94) | mothers 9.36 (two 9.22) | four 10.38 | youngest 11.86 | steel 15.08 | clothesline 16.30 |
    # above 18.26 | eight-story 20.58 | made 22.56 | in secret 23.98 | at night 24.90 | umbrella 26.16 | tent 27.38 | bedsheets 28.26 | south 30.28 |
    # border 31.60 | fences 32.62 | mines 33.62 | soldiers 34.68 | cross. 37.36 | crossing 38.80 | German 44.82 | also 48.54 | Germany 49.06 |
    # light 55.84 | Why 57.92 | children's 59.48 | Germany 60.92 | Germany 62.00 | one 65.94 | two 67.32
    T = dict(people=5.05, fathers=7.9, mothers=9.15, children=10.3, youngest=11.65, plate=15.0, line=16.2, above=18.2, tall=20.45,
             made=22.4, secret=23.9, night=24.85, umbrella=26.1, tent=27.2, sheets=28.0, south=29.5, border=31.5, fences=32.55, mines=33.55, soldiers=34.5,
             gone=38.3, cross=38.7, strange=43.0, german=44.7, other=45.9, also=48.5, sees=50.2, over=52.5, light=55.75, why=57.9, cut=60.45,
             g1=60.85, g2=61.95, back=63.2, one=65.85, two=67.25)

    def lichten(self, cams, radius=14.0, kopf=3.0, ueber=0.0):
        """Baeume, die einer der Kameras (Liste von Cam, z. B. welt.sichtachsen(camfn, t0, t1)) die Sicht auf ihr Ziel naehmen,
        dauerhaft entfernen (statt R.hide). Einmal im __init__ der Szene aufrufen; danach R.hide = 0 lassen."""
        keep = welt.freihalten(self.tree_inst, cams, radius, kopf, ueber); n = int((~keep).sum())
        if n: self.tree_inst = self.tree_inst[keep]; self.trees = self.R.instances(self.trees, self.tree_inst)
        print("Sichtschneisen: %d Baeume entfernt, %d bleiben" % (n, len(self.tree_inst)), flush=True); return n

    def ground(self, d, a=1.0):
        """Gelaende zeichnen; der Wald (nur am Startplatz erfasst) blendet in der Fernsicht aus."""
        R = self.R; fa = ramp(d, 4500.0, 8500.0)
        R.draw(self.t_wide, alpha=a); R.draw(self.t_far, alpha=a)
        if fa > 0:
            M = np.eye(4); M[2, 3] = -4.0; R.draw(self.t_fill, M, alpha=a)
        if fa < 1:
            R.draw(self.t_mid, alpha=a * (1 - fa)); R.draw(self.t_near, alpha=a * (1 - fa))

    def cam(self, t):
        h = self.h0
        # Rueckmeldung 6 (3): der Ballon ist vom ersten Bild an zu sehen (frueher: Anflug aus 2,4 km, 6 s fast schwarz)
        K = [(0.0, (0, 0, h + 12, 330, 24, 17)), (5.2, (0, 0, h + 9, 130, -8, 12)),
             (7.6, (0, 0, h + 1.3, 6.6, -30, 7)), (14.0, (0, 0, h + 1.2, 6.2, -85, 10)),
             (18.0, (0, 0, h + 0.9, 5.6, -120, 14)), (19.2, (0, 0, h + 0.9, 5.6, -124, 12)),
             (21.3, (5, -2, h + 13.5, 84, -155, 3)), (22.6, (5, -2, h + 13.5, 82, -162, 3)), (29.2, (2, 0, h + 16.5, 60, -235, -3)),
             (32.8, (0, -700, h + 20, 1700, -180, 12)), (38.3, (0, -3600, h, 7000, -172, 21)),
             (44.6, (0, -40000, 0, 560000, 0, 80)), (49.9, (-40000, 60000, 0, 1000000, 0, 86)),
             (50.2, (-40000, 60000, 0, 1000000, 0, 86)), (50.2, (0, 0, h + 9, 50, 320, 5)),
             (57.3, (0, 0, h + 12.0, 62, 296, 2)), (59.6, (0, 0, h + 1.15, 5.9, 280, 8)), (60.45, (0, 0, h + 1.15, 5.6, 273, 8)),
             (60.45, (0, -6500, h, 24000, 360, 52)), (63.4, (0, -7000, h, 26000, 360, 56)),
             (66.6, (-40000, 60000, 0, 1000000, 360, 87)), (68.2, (-40000, 60000, 0, 1000000, 360, 87))]
        return campath(K, t)

    def frame(self, t):
        R, T, h0, M0 = self.R, self.T, self.h0, self.M0
        cam = self.cam(t); d = cam.dist
        fire = ramp(t, T["light"], T["light"] + 0.5) * (0.86 + 0.14 * math.sin(t * 23.0) * math.sin(t * 7.3))
        fire *= 1.0 - 0.72 * ramp(t, 57.6, 59.5) * (t < T["cut"])   # Nahaufnahme der Kinder: Blende zu (sonst ueberstrahlt)
        far = ramp(math.log10(d), 4.85, 5.45)                    # 0 = Gelaende, 1 = Europakarte
        zs = (1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)) * (1.0 - 0.999 * far); self.zs = zs   # Relief in der Fernsicht ueberhoeht
        # Grenze: erscheint auf "border"; am Schluss ("go back to the moment one country became two") erst weg, auf "two" wieder da
        split = 1.0 if t < T["back"] else ramp(t, T["two"], T["two"] + 0.5)
        bord = ramp(t, T["border"] - 0.1, T["border"] + 0.5) if t < T["back"] else (1 - ramp(t, 64.0, 65.0)) + split
        R.hide = 0.0                                             # kein Schrumpfen von Baeumen mehr: feste Sichtschneisen (lichten() im __init__)
        # Lichter: schwache Lampe an der Plattform (angenommen), Brenner
        R.lights = [((1.5, -1.5, h0 + 2.4), 14.0, (0.95, 0.72, 0.45)), ((0, 0, h0 + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))),
                    ((0, 0, h0 + 2.6), 9.0, tuple(c * fire * 2.0 for c in (1.0, 0.7, 0.4)))]
        # Rueckmeldung 6 (32): schwaches Mondlicht und Dunst ueber den Wipfeln in den Totalen am Ballon (nicht in der Nahaufnahme, nicht auf den Karten)
        moon = ramp(d, 10.0, 55.0) * (1 - ramp(d, 9000.0, 30000.0)) * (1 - 0.45 * ramp(d, 300.0, 1500.0)); self.moon = moon
        R.env.update(sunCol=tuple(c * (1 + 1.5 * moon) for c in (0.34, 0.44, 0.66)), skyCol=tuple(c * (1 + 0.7 * moon) for c in (0.12, 0.16, 0.26)),
                     fogCol=tuple(mix(a, b, moon) for a, b in zip(NIGHT, (0.060, 0.090, 0.150))))
        R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far, fog=mix(0.9 / max(d * 14, 600.0), 0.9 / max(d * 7.5, 600.0), moon))
        # Europakarte (flach, unbeleuchtet)
        if far < 1.0:
            a = 1.0 - far
            self.ground(d, a)
            if d < 30000:
                R.draw(self.houses, alpha=a)
                R.line(self.roads_big, (0.50, 0.47, 0.40), 5.0, 0.55 * a, 0.5, meters=True)
                R.line(self.roads_small, (0.40, 0.38, 0.33), 2.4, 0.4 * a, 0.5, meters=True)
            if d < 6000: R.draw(self.trees, alpha=1 - ramp(d, 4500.0, 6000.0))
        # Europakarte (flach, unbeleuchtet) blendet ueber das Gelaende
        if far > 0.0:
            R.ctx.disable(moderngl.DEPTH_TEST)
            ge = pulse(t, T["german"], T["german"] + 2.6, 0.3, 0.9) + ramp(t, T["two"], T["two"] + 0.5) * 0.4; gw = pulse(t, T["also"], T["also"] + 1.7, 0.3, 0.9) + ramp(t, T["two"], T["two"] + 0.5) * 0.4
            one = (0.27, 0.33, 0.42)                                 # "one country": beide Teile in einer Farbe, bis "became two"
            U = lambda c: tuple(mix(one[i], c[i], split) for i in range(3))
            for m, c in ((self.c_rest, (0.085, 0.115, 0.17)), (self.c_west, U(tuple(x * (1 + 0.45 * gw) for x in (0.16, 0.34, 0.50)))), (self.c_east, U(tuple(x * (1 + 0.3 * ge) for x in (0.62, 0.26, 0.20)))), (self.c_berlin, U((0.30, 0.30, 0.36)))):
                R.draw(m, lit=0, tint=(*c, 1), zs=1, alpha=min(far, 0.9999) if far < 1 else 1.0)
            R.ctx.enable(moderngl.DEPTH_TEST)
        # Umland: Staedte als Lichter, Strassen, Grenze durchgehend (nicht in den Naheinstellungen am Ballon)
        if d > 600 and t > 29.0:                                     # nicht im Anflug am Anfang (Strassen am Horizont)
            self.um.draw(cam, 1.0, ta=t, tint=0.0, roads=0.8, lights=1.0 - far, border=0.0, outline=0.0)
            pu = 0.85 + 0.15 * math.sin(t * 3.0)
            if far < 1 and bord > 0:
                R.line(self.border, RED, 3.2, bord * (1 - far), 2.3 * pu, depth=False); R.line(self.border_rest, RED, 3.2, bord * (1 - far), 2.3 * pu, depth=False)
            if far > 0 and bord > 0: R.line(self.inner, RED, 3.4, bord * far, 2.2, depth=False)
        # Ballon und Plattform
        if d < 30000:
            G = lambda a, b, k=1.0: tuple(c * k * pulse(t, a, b, 0.25, 0.7) for c in (1.0, 0.62, 0.18))
            e_end = T["plate"] - 0.2
            R.draw(self.platform, M0, glow=G(T["plate"], T["line"] - 0.1, 0.45))
            R.draw(self.people[0], M0, glow=G(T["fathers"], T["mothers"] + 0.1, 0.55))
            R.draw(self.people[1], M0, glow=G(T["mothers"], T["children"] + 0.1, 0.55))
            kids = max(pulse(t, T["children"], T["youngest"] + 0.1, 0.25, 0.7), 0.8 * pulse(t, 59.3, T["cut"] + 0.2, 0.3, 0.1))   # auch auf "their children's lives"
            R.draw(self.people[2], M0, glow=tuple(c * 0.55 * kids for c in (1.0, 0.62, 0.18)))
            R.draw(self.people[3], M0, glow=tuple(c * 0.55 * max(kids, pulse(t, T["youngest"], e_end, 0.25, 0.7)) for c in (1.0, 0.62, 0.18)))
            rl = pulse(t, T["line"], T["above"], 0.25, 0.7)
            R.line(self.rails, (0.85 + 0.15 * rl, 0.85 - 0.2 * rl, 0.80 - 0.55 * rl), 0.02 + 0.006 * rl, 1.0, 0.7 + 0.9 * rl, meters=True)
            R.line(self.ropes, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True)
            for k, key in enumerate(("umbrella", "tent", "sheets")):
                gl = pulse(t, T[key], {"umbrella": T["tent"] + 0.5, "tent": T[key] + 2.2, "sheets": T["south"] + 0.3}[key], 0.25, 0.9)
                R.draw(self.env[k], M0, emis=0.10 + 0.10 * moon + 1.5 * fire + 1.1 * gl, tint=(0, 0, 0, 0.55 * max(0.0, pulse(t, T["umbrella"], T["south"] + 0.3, 0.3, 0.6) - gl) * (1 - fire)))
            if fire > 0.01:
                Mf = M0.copy(); Mf[2, 2] = 0.6 + 0.4 * fire + 0.08 * math.sin(t * 31)
                Mf[2, 3] = h0 + 2.30 * (1 - Mf[2, 2])
                R.draw(self.flame, Mf, emis=3.0 * fire, lit=0)
        # Vergleichshaus (Drahtmodell)
        gb = pulse(t, T["tall"], T["made"] + 0.2, 0.3, 0.5)            # Rueckmeldung 6 (3): kuerzer, weg vor "they made it themselves"
        if gb > 0:
            up = ease(ramp(t, T["tall"], T["tall"] + 0.7))
            Mb = self.MB.copy(); Mb[2, 2] = max(up, 0.001)
            R.draw(self.b_box, Mb, alpha=0.10 * gb, lit=0)
            R.lprog["VP"].write((cam.VP @ Mb).T.astype("f4").tobytes())
            R.line(self.b_lines, (0.55, 0.72, 1.0), 2.4, 1.0 * gb, 1.8)
            R.line(self.b_wins, (0.55, 0.72, 1.0), 1.4, 0.7 * gb, 1.2)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # Grenze
        # der Weg ueber die Grenze: auf "crossing" und noch einmal auf "from Germany to Germany"
        wy = pulse(t, T["cross"], 42.6, 0.3, 0.8) * (1 - far)
        if wy > 0: R.line(self.way, AMBER, 4.0, wy, 2.0, to=ramp(t, T["cross"], T["cross"] + 2.2), dash=260.0, depth=False)
        wy = pulse(t, T["cut"], 64.6, 0.3, 0.8)
        if wy > 0: R.line(self.way, AMBER, 4.0, wy, 2.0, to=ramp(t, T["g1"] - 0.1, T["g2"] + 0.3), dash=260.0, depth=False)

        # ---- Schrift
        o = Overlay(cam); P = lambda p: (p[0], p[1], p[2] + h0)
        # acht Menschen
        e_end = T["plate"] - 0.3
        # Plattform
        self.tag2(o, P((0.7, -0.7, 0.13)), "STEEL PLATE", pulse(t, T["plate"], T["above"] - 0.2), 170, 70, 36, sub="1.4 × 1.4 m")
        self.tag2(o, P((-0.7, 0.2, 1.08)), "CLOTHESLINE", pulse(t, T["line"], T["above"] - 0.2), -180, -80, 36)
        # Hoehe
        a = pulse(t, T["tall"] + 0.1, T["made"] + 0.2, 0.3, 0.5)
        if a > 0:
            top, bot = cam.px(P((-15.0, 0, mo.MOUTH_Z + mo.ENV_H))), cam.px(P((-15.0, 0, 0)))
            if top and bot:
                o.line([(top[0], top[1]), (bot[0], bot[1])], TEXT, 2.0, a); o.line([(top[0] - 10, top[1]), (top[0] + 10, top[1])], TEXT, 2.0, a); o.line([(bot[0] - 10, bot[1]), (bot[0] + 10, bot[1])], TEXT, 2.0, a)
                o.text((top[0] - 24, (top[1] + bot[1]) / 2 - 30), "25 M", "InterDisplay-Bold.otf", 46, TEXT, a, "r", 1.0)
            q = cam.px((self.MB[0, 3] + 14, self.MB[1, 3], h0 + self.BH))
            if q: o.text((q[0] - 60, q[1] - 44), "8 STOREYS", "Inter-Bold.otf", 26, (150, 190, 255), a, "l", 2.0)
        # Stoffe
        # Grenze
        a = pulse(t, T["border"], 40.8)
        bp = (143, -8926, 617.0 * self.zs)
        o.tag(bp, "THE BORDER", a, 150, -90, 34, RED, sub="about 10 km south")
        q = cam.px(bp)
        q = cam.px((0, 0, (h0 + 30) * self.zs))                      # nicht in die Fusszeile laufen
        if q: o.tag((0, 0, (h0 + 30) * self.zs), "THE CLEARING", pulse(t, T["south"] + 0.6, 40.8) * (1 - ramp(q[1], H - 170, H - 120)), -150, -70, 24)
        # Bild klein an der Grenzlinie (Fuehrungslinie zum Grenzpunkt), weg vor "and crossing"
        self.pic_at(o, "grenzposten", t, T["soldiers"], T["gone"], (self.bpic[0], self.bpic[1], self.bpic[2] * self.zs), 400, None, 0.0)
        # Deutschland / Deutschland
        if far > 0.5:
            a1 = pulse(t, T["german"], 50.0) if t < 55 else 0.0
            a2 = pulse(t, T["also"] + 0.45, 50.0) if t < 55 else 0.0
            q = cam.px((75000, 170000, 0)); q2 = cam.px((-185000, 75000, 0))
            if q: o.text((q[0], q[1]), "GERMANY", "Inter-Bold.otf", 30, TEXT, a1, "m", 5.0)
            if q2: o.text((q2[0], q2[1]), "GERMANY", "Inter-Bold.otf", 30, TEXT, a2, "m", 5.0)
            la = far * (pulse(t, T["german"] - 0.4, 50.0) if t < 55 else ramp(t, 66.0, 66.6))
            x, y = self.um.towns["Berlin"][:2]; q = cam.px((x, y, 0.0))   # Fernkarte: nur GERMANY (zweimal) und Berlin, keine Lichter
            if q: o.text((q[0], q[1] - 34), "BERLIN", "Inter-Bold.otf", 20, TEXT, la * 0.9, "m", 2.5)
            o.note("East / West Germany from today's state borders (Natural Earth) · Berlin shown separately", far * pulse(t, 44.0, 68.2, 0.6, 0.1))
        if T["cut"] <= t < 64.8: self.um.labels(o, cam, pulse(t, T["cut"], 64.2, 0.3, 0.5) * 0.85, size=20, nah=True)
        a = pulse(t, T["g1"], 64.0, 0.3, 0.6)
        q = cam.px((7500, -2500, 560 * self.zs)); q2 = cam.px((7500, -12500, 560 * self.zs))
        if q and q2 and far < 0.5:
            hot = lambda t0: tuple(int(mix(TEXT[i], AMBER[i], pulse(t, t0, t0 + 1.0, 0.2, 0.8))) for i in range(3))
            o.text((q[0], q[1]), "GERMANY", "Inter-Bold.otf", 40, hot(T["g1"]), a, "l", 5.0)
            o.text((q2[0], q2[1]), "GERMANY", "Inter-Bold.otf", 40, hot(T["g2"]), pulse(t, T["g2"], 64.0, 0.3, 0.6), "l", 5.0)
            q = cam.px((0, 0, (h0 + 30) * self.zs))
            if q: o.dot((q[0], q[1]), 5.0, AMBER, pulse(t, T["cut"], 64.0, 0.3, 0.6))
        if far < 0.5 and t > 5:
            o.note("Model · terrain: Mapzen terrain tiles · forest, roads: © OpenStreetMap contributors (today) · figures and colours assumed", pulse(t, 5.5, 44.0) if t < 50 else pulse(t, 50.4, 64.6))
        fade = 0.25 + 0.75 * ramp(t, 0.0, 0.5)                       # nie ganz schwarz: der Ballon steht schon im ersten Bild
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    def tag2(self, o, p3, s, alpha, dx, dy, size, sub=None):
        """Bauteilname auf unruhigem Grund: kraeftige Schrift auf dunkler Platte, dickere Fuehrungslinie (Rueckmeldung 6, Punkt 35)."""
        q = o.cam.px(p3)
        if alpha <= 0.004 or q is None: return
        x, y = q[0], q[1]; tx, ty = x + dx, y + dy; sg = 1 if dx >= 0 else -1; ox = tx + sg * 30
        f = font("InterDisplay-Bold.otf", size); wd = (sum(f.getlength(ch) for ch in s) + 2.0 * QS * (len(s) - 1)) / QS
        if sub: wd = max(wd, font("Inter-SemiBold.otf", size * 0.66).getlength(sub) / QS + 0.6 * (len(sub) - 1))
        x0, x1 = (ox, ox + wd) if sg > 0 else (ox - wd, ox); y0 = ty - size * 0.62; y1 = y0 + size * (2.02 if sub else 1.22)
        o.line([(x, y), (tx, ty), (tx + sg * 14, ty)], (4, 7, 14), 5.0, alpha * 0.55); o.line([(x, y), (tx, ty), (tx + sg * 14, ty)], TEXT, 2.6, alpha)
        o.dot((x, y), 6.5, TEXT, alpha, outline=(4, 7, 14))
        o.plate((x0 - 16, y0 - 6, x1 + 16, y1 + 8), alpha * 0.92, (6, 10, 18), (120, 140, 175), 8)
        o.text((ox, y0), s, "InterDisplay-Bold.otf", size, TEXT, alpha, "l" if sg > 0 else "r", 2.0)
        if sub: o.text((ox, y0 + size * 1.18), sub, "Inter-SemiBold.otf", size * 0.66, (200, 210, 228), alpha, "l" if sg > 0 else "r", 0.6)

    def pic_at(self, o, name, t, t0, t1, p3, width, caption, tc):
        """Kleines Bild knapp unter einem Weltpunkt (hier: an der Grenzlinie), mit feiner Fuehrungslinie; verdeckt wenig."""
        a = pulse(t, t0, t1, 0.35, 0.35); q = o.cam.px(p3)
        if a <= 0 or q is None: return
        if name not in Overlay._pics: Overlay._pics[name] = Image.open(os.path.join(ROOT, "bilder", name + ".png")).convert("RGB")
        im = Overlay._pics[name]; w = width; h = int(round(w * im.size[1] / im.size[0]))
        x0 = min(max(q[0] - w * 0.5, 60), W - 60 - w); y0 = min(q[1] + 46 + (1 - a) ** 2 * 24, H - h - 90)
        o.line([(q[0], q[1]), (q[0], y0 - 6)], TEXT, 1.6, a * 0.85); o.dot((q[0], q[1]), 4.5, TEXT, a)
        z = 1.0 - 0.05 * min(1.0, max(0.0, (t - t0) / max(t1 - t0, 0.1))); cw, ch = im.size[0] * z, im.size[1] * z; cx, cy = (im.size[0] - cw) / 2, (im.size[1] - ch) / 2
        sm = im.resize((w * QS, h * QS), Image.LANCZOS, box=(cx, cy, cx + cw, cy + ch)).convert("RGBA")
        mask = Image.new("L", sm.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, sm.size[0] - 1, sm.size[1] - 1), 6 * QS, fill=int(255 * a)); sm.putalpha(mask)
        lay = o._layer(); dr = ImageDraw.Draw(lay); m = 4 * QS; X0, Y0 = int(x0 * QS), int(y0 * QS)
        dr.rounded_rectangle((X0 - m, Y0 - m, X0 + sm.size[0] + m, Y0 + sm.size[1] + m), 9 * QS, fill=(8, 12, 22, int(245 * a)), outline=(120, 140, 175, int(255 * a)), width=max(1, QS * 2))
        lay.alpha_composite(sm, (X0, Y0)); o.im.alpha_composite(lay); o.used = True
        if caption: o.text((x0, y0 + h + 14), caption, "Inter-Bold.otf", 18, TEXT, min(a, ramp(t, tc, tc + 0.3)), "l", 2.0)

if __name__ == "__main__":
    run(ColdOpen())
