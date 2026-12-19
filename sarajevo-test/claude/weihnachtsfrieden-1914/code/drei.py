"""3D-Baustein fuer "Ballonflucht 1979": echtes OpenGL (Mesa llvmpipe, ohne Grafikkarte) ueber moderngl.

Einheiten: Meter. x Ost, y Nord, z oben. Ursprung: Startplatz vom September (siehe prep.py).
Ein Bild entsteht in drei Schritten: Szene in einen Gleitkomma-Puffer (4x MSAA), Leuchten (Bloom) und
Tonwert im Grafikspeicher, darueber eine Pillow-Ebene fuer Schrift (Inter), die an 3D-Punkten haengen kann.
"""
import math, os, subprocess, sys, time
import numpy as np
import moderngl
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
SSAA = int(os.environ.get("SSAA", "1"))           # Qualitaet: intern SSAA-fach groesser rechnen, bei der Ausgabe weich verkleinern (Kantenglaettung gegen Flimmern)
QS = int(os.environ.get("SCALE", "1")) * SSAA     # interne Groesse: 2 = 3840x2160
QUAL = float(os.environ.get("QUAL", "0"))         # Qualitaet Stufe 1: Oberflaechen (siehe FS, qual)
OS = QS // SSAA                                   # Ausgabegroesse (1 = 1920x1080, 2 = 3840x2160)
INTER = "/usr/share/fonts/opentype/inter/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NIGHT = (0.030, 0.045, 0.085)                     # Himmel/Nebel, nahe am Sarajevo-Hintergrund #0A0F19
AMBER = (255, 184, 70)
TEXT = (236, 240, 248)
TEXT_DIM = (150, 164, 188)
RED = (255, 84, 70)

_fonts = {}
def font(name, size):
    key = (name, int(round(size * QS)))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(INTER + name, key[1])
    return _fonts[key]

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * u * (u * (6 * u - 15) + 10)

def ramp(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)

def pulse(t, a, b, fi=0.4, fo=0.4):
    """0 -> 1 ab a, 1 -> 0 bis b."""
    return min(ramp(t, a, a + fi), 1 - ramp(t, b - fo, b))

def mix(a, b, u):
    return a + (b - a) * u

# ---------------------------------------------------------------------------------------------------------
# Matrizen
def perspective(fovy, aspect, near, far):
    f = 1 / math.tan(math.radians(fovy) / 2)
    M = np.zeros((4, 4))
    M[0, 0] = f / aspect; M[1, 1] = f
    M[2, 2] = (far + near) / (near - far); M[2, 3] = 2 * far * near / (near - far); M[3, 2] = -1
    return M

def lookat(eye, target, up=(0, 0, 1)):
    eye, target = np.asarray(eye, float), np.asarray(target, float)
    f = target - eye; f /= np.linalg.norm(f)
    s = np.cross(f, up)
    if np.linalg.norm(s) < 1e-6: s = np.array([1.0, 0, 0])
    s /= np.linalg.norm(s); u = np.cross(s, f)
    M = np.eye(4); M[0, :3] = s; M[1, :3] = u; M[2, :3] = -f
    M[:3, 3] = -M[:3, :3] @ eye
    return M

class Cam:
    """Kamera: Ziel, Abstand, Azimut (0 = Blick nach Norden, 90 = nach Osten), Hoehenwinkel, Bildwinkel."""
    def __init__(self, target, dist, az, el, fov=38.0):
        self.target = np.asarray(target, float); self.dist, self.az, self.el, self.fov = dist, az, el, fov
        a, e = math.radians(az), math.radians(el)
        d = np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)])   # Blickrichtung
        self.eye = self.target - d * dist
        self.near = max(0.15, dist * 0.02); self.far = max(dist * 60, 4000.0)
        self.V = lookat(self.eye, self.target, (0, 0, 1) if el < 89.5 else (math.sin(a), math.cos(a), 0))
        self.P = perspective(fov, W / H, self.near, self.far)
        self.VP = self.P @ self.V

    def px(self, p):
        """Weltpunkt -> Bildpunkt in logischen Pixeln (1920x1080) und Tiefe (>0 = vor der Kamera)."""
        q = self.VP @ np.array([p[0], p[1], p[2], 1.0])
        if q[3] <= 1e-6: return None
        return ((q[0] / q[3] + 1) / 2 * W, (1 - q[1] / q[3]) / 2 * H, q[3])

def campath(keys, t):
    """keys: [(zeit, (tx, ty, tz, abstand, az, el[, fov]))]; weiche Fahrt zwischen den Schluesselbildern,
    Abstand logarithmisch. Zwei Schluessel zur selben Zeit = harter Schnitt."""
    if t <= keys[0][0]: v = keys[0][1]
    elif t >= keys[-1][0]: v = keys[-1][1]
    else:
        for (t0, a), (t1, b) in zip(keys, keys[1:]):
            if t0 <= t < t1:
                u = ease((t - t0) / (t1 - t0))
                a = list(a) + [38.0] * (7 - len(a)); b = list(b) + [38.0] * (7 - len(b))
                v = [mix(x, y, u) for x, y in zip(a, b)]
                v[3] = math.exp(mix(math.log(a[3]), math.log(b[3]), u))
                break
    v = list(v) + [38.0] * (7 - len(v))
    return Cam(v[:3], v[3], v[4], v[5], v[6])

# ---------------------------------------------------------------------------------------------------------
# Netze: Felder (n,3) Ort, (n,3) Normale, (n,3) Farbe 0..1, (n,) Eigenleuchten
BOX_PRUEF = None                                                                                             # Liste, wenn die Kaestenpruefung laeuft
DRUCK, _DRUCK_KEY, DLAGE = [], {}, int(os.environ.get("DLAGE", "1024"))
def druckbild(rgb):
    """Runde 12: Bild (H x W x 3, 0..1 wie Eckfarben, oder uint8) als Lage der Drucktextur anmelden -> Lagennummer. Gleiche Bilder teilen eine Lage."""
    import hashlib
    from PIL import Image as _Im
    a = np.asarray(rgb); a = (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8) if a.dtype != np.uint8 else a
    k = hashlib.md5(a.tobytes()).hexdigest() + str(a.shape)
    if k not in _DRUCK_KEY:
        im = _Im.fromarray(a[..., :3]).convert("RGBA").resize((DLAGE, DLAGE), _Im.LANCZOS); _DRUCK_KEY[k] = len(DRUCK); DRUCK.append(im.tobytes())
    return _DRUCK_KEY[k]

class Geo:
    def __init__(self):
        self.p, self.n, self.c, self.e = [], [], [], []

    def decal(self, O, U, V, lage, emi=0.0, N=None, beide=True, rueck=None):
        """Rechteck mit Drucktextur: Ecke O = Bild oben links, U = ganze Breite, V = ganze Hoehe nach unten. beide: auch von hinten sichtbar
        (rueck = Farbe der Rueckseite; None = gespiegeltes Bild)."""
        O, U, V = (np.asarray(x, np.float32) for x in (O, U, V)); n = np.cross(V, U) if N is None else np.asarray(N, np.float32); n = n / max(1e-9, float(np.linalg.norm(n)))
        if float(np.dot(np.cross(V, U), n)) < 0: n = -n
        P = [O, O + V, O + U + V, O + U]; C = [(0, 0, lage), (0, 1, lage), (1, 1, lage), (1, 0, lage)]; e = -1.0 - float(emi)
        tri = lambda ix, nn, cc, ee: (self.p.append(np.array([P[i] for i in ix], np.float32)), self.n.append(np.array([nn] * 3, np.float32)), self.c.append(np.array([cc[i] for i in ix], np.float32)), self.e.append(np.full(3, ee, np.float32)))
        for ix in ((0, 1, 2), (0, 2, 3)): tri(ix, n, C, e)
        if beide:
            CR = C if rueck is None else [tuple(rueck)] * 4; er = e if rueck is None else float(emi)
            for ix in ((0, 2, 1), (0, 3, 2)): tri(ix, -n, CR, er)
        return self

    def tris(self, P, col, emi=0.0, N=None):
        """P: (k,3,3) Dreiecke. col: (3,) oder (k,3) oder (k,3,3)."""
        P = np.asarray(P, np.float32).reshape(-1, 3, 3)
        if N is None:
            nn = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
            nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
            N = np.repeat(nn[:, None], 3, 1)
        col = np.asarray(col, np.float32)
        if col.ndim == 1: col = np.broadcast_to(col, P.shape)
        elif col.ndim == 2: col = np.repeat(col[:, None], 3, 1)
        emi = np.asarray(emi, np.float32)
        if emi.ndim == 0: emi = np.broadcast_to(emi, P.shape[:2])
        elif emi.ndim == 1: emi = np.repeat(emi[:, None], 3, 1)
        self.p.append(P.reshape(-1, 3)); self.n.append(np.asarray(N, np.float32).reshape(-1, 3))
        self.c.append(col.reshape(-1, 3)); self.e.append(emi.reshape(-1))
        return self

    def quads(self, Q, col, emi=0.0):
        Q = np.asarray(Q, np.float32).reshape(-1, 4, 3)
        T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0)
        c = np.asarray(col, np.float32)
        if LOOK and c.ndim == 1 and np.ndim(emi) == 0 and emi == 0.0 and c[0] < 0.13 and c[2] > c[0] + 0.02 and c[2] < 0.20 and c[1] < 0.15 and len(Q):
            # Runde 7b: dunkles Fensterglas (in allen Hausbausteinen ein fast schwarzes Rechteck) spiegelt den Himmel – unten dunkel, oben hell. Nur senkrechte, fenstergrosse Flaechen.
            nn = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0]); nl = np.linalg.norm(nn, axis=1); zh = Q[:, :, 2].max(1) - Q[:, :, 2].min(1); ok = (np.abs(nn[:, 2]) < 0.05 * np.maximum(nl, 1e-9)) & (zh > 0.3) & (zh < 3.6)
            if ok.all():
                u = (Q[:, :, 2] - Q[:, :, 2].min(1)[:, None]) / np.maximum(zh[:, None], 1e-6); g0 = c * 0.9 + np.array((0.02, 0.03, 0.05), np.float32); g1 = c * 0.6 + np.array((0.28, 0.36, 0.46), np.float32)
                CV = g0[None, None] * (1 - u[..., None]) + g1[None, None] * u[..., None]; return self.tris(T, np.concatenate([CV[:, [0, 1, 2]], CV[:, [0, 2, 3]]], 0), 0.10)
        if c.ndim == 2: c = np.concatenate([c, c], 0)
        e = np.asarray(emi, np.float32)
        if e.ndim == 1: e = np.concatenate([e, e], 0)
        return self.tris(T, c, e)

    def box(self, c0, c1, col, emi=0.0):
        x0, y0, z0 = c0; x1, y1, z1 = c1
        if BOX_PRUEF is not None:                                                                                  # werkzeug/pruef/flaechen.py: Kaesten ohne Dicke oder mit der Deckflaeche in der Bodenebene flimmern
            import traceback; d = (x1 - x0, y1 - y0, z1 - z0); fr = traceback.extract_stack(limit=2)[0]; wo = f"{os.path.basename(fr.filename)}:{fr.lineno}"
            if min(d) < 0.012: BOX_PRUEF.append(("duenn/verkehrt", wo, tuple(round(float(q), 3) for q in d)))
            elif abs(z1) < 0.03 and d[0] * d[1] > 0.2: BOX_PRUEF.append(("Deckflaeche bei z=0", wo, tuple(round(float(q), 3) for q in d)))
        v = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
        f = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        return self.quads(v[f], col, emi)

    def revolve(self, prof, seg, col, emi=0.0, center=(0, 0, 0), smooth=True, cap=False):
        """Rotationskoerper: prof = [(radius, z), ...] von unten nach oben."""
        prof = np.asarray(prof, float); a = np.linspace(0, 2 * math.pi, seg + 1)
        ca, sa = np.cos(a), np.sin(a)
        P = np.stack([prof[:, None, 0] * ca[None], prof[:, None, 0] * sa[None], np.repeat(prof[:, None, 1], seg + 1, 1)], -1) + np.asarray(center)
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
        col = np.asarray(col, np.float32)
        if col.ndim == 3: col = col.reshape(-1, 3)                 # (ringe-1, seg, 3)
        emi_a = np.asarray(emi, np.float32)
        if emi_a.ndim == 2: emi_a = emi_a.reshape(-1)
        if smooth:
            dr = np.gradient(prof[:, 0]); dz = np.gradient(prof[:, 1])
            nr, nz = dz, -dr; ln = np.maximum(np.hypot(nr, nz), 1e-9); nr, nz = nr / ln, nz / ln
            N = np.stack([nr[:, None] * ca[None], nr[:, None] * sa[None], np.repeat(nz[:, None], seg + 1, 1)], -1)
            NQ = np.stack([N[:-1, :-1], N[:-1, 1:], N[1:, 1:], N[1:, :-1]], 2).reshape(-1, 4, 3)
            T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0); NT = np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]], 0)
            c = np.concatenate([col, col], 0) if col.ndim == 2 else col
            e = np.concatenate([emi_a, emi_a], 0) if emi_a.ndim == 1 else emi_a
            self.tris(T, c, e, NT)
        else:
            self.quads(Q, col, emi_a)
        if cap:
            r, z = prof[-1]; cx, cy, cz = center
            top = np.array([[[cx, cy, cz + z], [cx + r * ca[i], cy + r * sa[i], cz + z], [cx + r * ca[i + 1], cy + r * sa[i + 1], cz + z]] for i in range(seg)])
            self.tris(top, col if np.asarray(col).ndim == 1 else np.asarray(col).reshape(-1, 3)[-1], 0.0)
        return self

    def sphere(self, c, r, col, emi=0.0, seg=12, rings=8):
        th = np.linspace(-math.pi / 2, math.pi / 2, rings + 1)
        return self.revolve([(max(1e-4, r * math.cos(x)), r * math.sin(x)) for x in th], seg, col, emi, c)

    def data(self):
        if not self.p: return np.zeros((0, 10), np.float32)
        return np.concatenate([np.concatenate(self.p), np.concatenate(self.n), np.concatenate(self.c), np.concatenate(self.e)[:, None]], 1).astype(np.float32)

# ---------------------------------------------------------------------------------------------------------
VS = """#version 330
uniform mat4 VP; uniform mat4 M; uniform float zs; uniform float z0;
in vec3 p; in vec3 n; in vec3 c; in float e;
in vec4 inst;          // je Exemplar: Ort xyz, Groesse (0 = kein Exemplar)
in vec3 tint;
uniform bool instanced; uniform vec3 hideA; uniform vec3 hideB; uniform float hideR;
out vec3 vp; out vec3 vn; out vec3 vc; out float ve; out vec3 vl;
void main(){
  vec3 q = p; vec3 col = c; vl = p;
  if (instanced) {
    float k = 1.0;
    if (hideR > 0.0) {                                   // Exemplare nahe der Sichtlinie Kamera -> Ziel schrumpfen
      vec2 ab = hideB.xy - hideA.xy; vec2 ap = inst.xy - hideA.xy;
      float u = clamp(dot(ap, ab) / max(dot(ab, ab), 1e-6), 0.0, 1.0);
      float dl = length(ap - ab * u);
      k = smoothstep(hideR * 0.55, hideR, dl);
      k = max(k, smoothstep(0.80, 1.0, u) * 0.0);
    }
    q = p * inst.w * k + inst.xyz; col = c * tint;
  }
  vec4 w = M * vec4(q, 1.0);
  w.z = z0 + (w.z - z0) * zs;
  vp = w.xyz; vn = mat3(M) * n; vc = col; ve = e;
  gl_Position = VP * w;
}"""
FS = """#version 330
uniform vec3 eye; uniform vec3 sunDir; uniform vec3 sunCol; uniform vec3 skyCol; uniform vec3 gndCol;
uniform vec3 fogCol; uniform float fogD; uniform float alpha; uniform float emis; uniform float lit;
uniform vec4 pl[4]; uniform vec3 plc[4];       // Punktlichter: Ort + Reichweite, Farbe
uniform vec3 addc;                             // Aufleuchten (wird addiert, mit Randbetonung)
uniform vec4 flat_tint;                        // rgb + Anteil: Flaeche auf eine Farbe ziehen (Hervorhebung)
uniform sampler2DArray dtex;
uniform float stein;                           // > 0: Quaderfugen auf Waenden, Plattenfugen auf Boeden (nur Bauten)
uniform float inn;                             // 0 = wie bisher (Aussenszenen); > 0 = Innenlicht: Schatten von Licht 0, weicher Abfall, Randlicht
uniform mat4 shVP; uniform sampler2DShadow shTex; uniform float shOn; uniform float shSoft;
uniform float shAus; uniform float shAmb;      // Runde 16: > 0 = Schattenkarte des Lichts 0 auch draussen (inn = 0), Staerke; shAmb = Anteil, um den der Schatten auch Himmels-/Mondlicht nimmt (Verdeckung nahe der Figur); 0 = wie bisher
uniform float korn; uniform vec2 urs; uniform float glut; uniform float weich; uniform float look; uniform float wass; uniform float wzeit; uniform vec3 wzen;   // Runde 7: Bodenkorn (nur grosse Netze), Weltursprung fuer das Korn, Sonnenschein im Dunst
uniform mat4 sunVP; uniform sampler2DShadow sunTex; uniform float sunSh; uniform float sunSoft; uniform float sunNb;   // Sonnenschatten (Aussenszenen)
uniform float qual; uniform float qamp;                            // Qualitaet Stufe 1 (QUAL=1): Schneeverwehungen, Stofffalten, kuehle Schneeschatten
uniform float ssd;                             // 1 = Schattenproben je 2x2-Block versetzt (nur bei SSAA > 1)
uniform mat4 nahVP; uniform sampler2DShadow nahTex; uniform float nahOn; uniform float nahSoft; uniform float nahNb;   // Runde 10: feine Sonnenschattenkarte um den Blickpunkt, je Bild neu (alle Figuren, auch Mengen)
const vec2 PD[12] = vec2[12](vec2(-0.326,-0.406), vec2(-0.840,-0.074), vec2(-0.696,0.457), vec2(-0.203,0.621), vec2(0.962,-0.195), vec2(0.473,-0.480),
                             vec2(0.519,0.767), vec2(0.185,-0.893), vec2(0.507,0.064), vec2(0.896,0.412), vec2(-0.322,-0.933), vec2(-0.792,-0.598));
in vec3 vp; in vec3 vn; in vec3 vc; in float ve; in vec3 vl;
out vec4 f;
// Fuge (7. Runde): dunkle Linie bei fract(x) = 0, Rampe der Breite w – ueber die Breite fw eines Bildpunkts GEMITTELT (Flaechenintegral). Vorher wurde die
// Linie je Bildpunkt nur abgetastet: war sie schmaler als ein Bildpunkt, blitzte sie bei Kamerafahrt (Flimmern auf Waenden).
float fugeI(float x, float w){ float f = fract(x); return floor(x) * w * 0.5 + (f < w ? f - f * f / (2.0 * w) : w * 0.5); }
float fuge(float x, float w, float fw){ float a = x - 0.5 * fw; float b0 = floor(a); return clamp((fugeI(a + fw - b0, w) - fugeI(a - b0, w)) / fw, 0.0, 1.0); }
// Ton je Stein (Zufallswert je Zelle), an den Zellgrenzen ueber die Breite eines Bildpunkts in den Nachbarn ueberblendet (sonst harte, bei Fahrt kriechende Stufen)
float tonH(float c, float r){ return fract(sin(dot(vec2(c, r), vec2(12.9898, 78.233))) * 43758.5453); }
float tonX(float x, float fx, float r){ float c = floor(x), f = fract(x); float t = tonH(c, r); t = mix(t, tonH(c - 1.0, r), clamp(0.5 - f / fx, 0.0, 0.5)); return mix(t, tonH(c + 1.0, r), clamp(0.5 - (1.0 - f) / fx, 0.0, 0.5)); }
float kh(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float kn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(kh(i), kh(i + vec2(1, 0)), f.x), mix(kh(i + vec2(0, 1)), kh(i + vec2(1, 1)), f.x), f.y) - 0.5; }
void main(){
  vec3 N = normalize(vn); if (!gl_FrontFacing) N = -N;
  float ss = 1.0;
  // Qualitaet (SSAA): je 2x2-Block der internen Bildpunkte liegt das 4x4-Probenraster um eine halbe Stufe versetzt -> nach dem Verkleinern
  // wirkt es wie 8x8 Proben. Vorher zeigten weiche Schattenkanten auf Uniformen 4 harte Stufen (Treppenbloecke), die bei Bewegung krochen.
  vec2 vs4 = ssd > 0.5 ? (mod(floor(gl_FragCoord.xy), 2.0) - 0.5) * 0.5 : vec2(0.0);
  if (sunSh > 0.0) {                                       // gerichteter Schatten der Sonne: 12 weiche Proben
    vec4 s = sunVP * vec4(vp + N * sunNb, 1.0); vec3 u = s.xyz * 0.5 + 0.5;
    if (u.x > 0.002 && u.x < 0.998 && u.y > 0.002 && u.y < 0.998 && u.z < 1.0) {
      float acc = 0.0;
      float sb = 0.00025 + 0.0014 * (1.0 - clamp(dot(N, sunDir), 0.0, 1.0));      // flach beschienene Flaechen: mehr Abstand, sonst Fleckenmuster
      // 4x4 Proben im gleichmaessigen Raster (jede Probe ist schon eine weiche 2x2-Abfrage): glatter Halbschatten. Die frueheren 12 verstreuten
      // Proben liessen bei schmalen Schattenwerfern (Pfosten, Saeulen, Mauerkanten) ein fleckiges Muster stehen, das bei Fahrt wanderte.
      for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) acc += texture(sunTex, vec3(u.xy + (vec2(float(i), float(j)) - 1.5 + vs4) * (sunSoft * 0.56), u.z - sb));
      ss = mix(1.0, acc / 16.0, sunSh);
    }
    if (nahOn > 0.0) {                                     // Runde 10: in der Naehe des Blickpunkts die feine Karte (Rand weich in die grobe ueberblenden)
      vec4 s2 = nahVP * vec4(vp + N * nahNb * (qual > 0.5 ? 1.0 + 2.5 * (1.0 - clamp(dot(N, sunDir), 0.0, 1.0)) : 1.0), 1.0); vec3 u2 = s2.xyz * 0.5 + 0.5;   // Qualitaet: groesserer Normalenversatz bei flachem Licht (Akne-Streifen)
      float wr = smoothstep(0.0, 0.12, min(min(u2.x, 1.0 - u2.x), min(u2.y, 1.0 - u2.y))) * (qual > 0.5 ? smoothstep(0.05, 0.30, dot(N, sunDir)) : 1.0);   // Qualitaet: bei streifendem Licht (N.L klein) Eigenschatten-Akne der feinen Karte (Streifen auf Roecken) -> dort die grobe Karte
      if (wr > 0.0 && u2.z < 1.0) {
        float sb2 = 0.0004 + 0.0022 * (1.0 - clamp(dot(N, sunDir), 0.0, 1.0)); float a2 = 0.0;
        for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) a2 += texture(nahTex, vec3(u2.xy + (vec2(float(i), float(j)) - 1.5 + vs4) * (nahSoft * 0.56), u2.z - sb2));
        ss = mix(ss, mix(1.0, a2 / 16.0, sunSh), wr * nahOn);
      }
    }
  }
  // Qualitaet (QUAL=1): feines Relief als Hoehe hb (Meter) -> Lichtnormale Nb (Schnee-Verwehungen, Stofffalten, Mauerfugen, Nadeln/Laub).
  // Alles band-begrenzt (blendet aus, bevor es kleiner als ein Bildpunkt wird) und ortsfest bzw. im eigenen Raum des Netzes: flimmert nicht.
  float hb = 0.0, q_sn = 0.0, q_br = 0.0, q_lf = 0.0, q_cl = 0.0, q_ton = 0.0;
  if (qual > 0.5 && lit > 0.5 && ve < 0.5 && ve > -0.5) {
    float mx = max(vc.r, max(vc.g, vc.b)), mn = min(vc.r, min(vc.g, vc.b)), sat = (mx - mn) / max(mx, 1e-3);
    vec2 w = vp.xy + urs; float fw = max(max(fwidth(vp.x), fwidth(vp.y)), 1e-4); float f3 = max(length(fwidth(vl)), 1e-4);
    float curv = length(fwidth(N)) / max(length(fwidth(vp)), 1e-4);                     // Kruemmung: ebene Flaechen (Mauern) ~0
    q_sn = smoothstep(0.66, 0.82, mn) * (1.0 - smoothstep(0.05, 0.13, mx - mn)) * smoothstep(0.30, 0.65, N.z);
    if (q_sn > 0.0) {
      vec2 dr = vec2(w.x * 0.8 + w.y * 0.6, w.y * 0.8 - w.x * 0.6);
      hb += q_sn * (0.030 * kn(dr / vec2(2.6, 0.8) + 11.0) * clamp(1.0 - 3.0 * fw / 0.8, 0.0, 1.0) + 0.070 * kn(w / 3.5 + 31.0) * clamp(1.0 - 3.0 * fw / 3.5, 0.0, 1.0)
                  + 0.004 * kn(w / 0.22 + 5.0) * clamp(1.0 - 3.0 * fw / 0.22, 0.0, 1.0));
    }
    q_br = step(vc.g * 1.28, vc.r) * step(vc.b * 1.40, vc.r) * smoothstep(0.25, 0.35, sat) * (1.0 - smoothstep(0.75, 0.85, sat)) * smoothstep(0.18, 0.26, mx)
         * (1.0 - smoothstep(0.55, 0.70, abs(N.z))) * (1.0 - smoothstep(0.3, 1.0, curv)) * (1.0 - q_sn) * (korn > 0.0 ? 1.0 : 0.0);   // nur grosse feste Netze (Bauten), nie Bewegtes
    if (q_br > 0.0) {                                       // Ziegel 25 x 7,5 cm im Verband, Fugen vertieft, Ton je Stein
      float h = vp.z / 0.075; float row = floor(h); float al0 = dot(vp.xy, vec2(-N.y, N.x)) / 0.25; float al = al0 + mod(row, 2.0) * 0.5;
      float fh = max(fwidth(h), 1e-4), fa = max(fwidth(al0), 1e-4); float fd = clamp(1.0 - max(fh, fa) * 2.5, 0.0, 1.0);
      float fu = fuge(h, 0.14, fh) + fuge(al, 0.05, fa) - fuge(h, 0.14, fh) * fuge(al, 0.05, fa);
      hb -= q_br * fd * 0.008 * fu; q_ton = q_br * fd * ((tonX(al, fa, row) - 0.5) * 0.22 - 0.10 * fu);
    }
    q_lf = max(smoothstep(0.30, 0.45, sat) * step(vc.r * 1.18, vc.g) * step(vc.b * 1.18, vc.g),                       // gruen: Nadeln, Laub
               smoothstep(0.60, 0.68, sat) * smoothstep(0.48, 0.56, mx) * step(vc.r, vc.g * 1.9) * step(vc.b * 1.5, vc.g)) * (korn == 0.0 ? 1.0 : 0.0);   // Herbstlaub gelb bis orange
    if (q_lf > 0.0) {                                       // Nadeln/Laub: Buendel und feine Struktur (eigener Raum des Netzes)
      float a1 = kn(vec2(atan(vl.y, vl.x) * 9.0, vl.z / 0.05)) * clamp(1.0 - 3.0 * f3 / 0.05, 0.0, 1.0), a2 = kn(vl.xy / 0.16 + vl.z * vec2(3.1, 5.7)) * clamp(1.0 - 3.0 * f3 / 0.16, 0.0, 1.0);
      float a3 = kn(vl.xy / 0.07 + vl.z * vec2(7.3, 2.9) + 17.0) * clamp(1.0 - 3.0 * f3 / 0.07, 0.0, 1.0);          // einzelne Blattbuendel
      hb += q_lf * (0.010 * a1 + 0.030 * a2 + 0.012 * a3); q_ton += q_lf * (0.16 * a1 + 0.22 * a2 + 0.20 * a3);
    }
    q_cl = (korn == 0.0 ? 1.0 : 0.0) * (1.0 - smoothstep(0.62, 0.70, mx)) * (1.0 - q_sn) * (1.0 - q_lf) * (1.0 - q_br);
    if (q_cl > 0.0) {                                       // Stofffalten laengs (gestreckt in der Hoehe)
      float fa_ = kn(vec2(dot(vl.xy, vec2(0.8, 0.6)) / 0.05, vl.z / 0.30) + 3.0) * clamp(1.0 - 3.0 * f3 / 0.05, 0.0, 1.0);
      float fb_ = kn(vec2(dot(vl.xy, vec2(-0.6, 0.8)) / 0.10, vl.z / 0.50) + 9.0) * clamp(1.0 - 3.0 * f3 / 0.10, 0.0, 1.0);
      hb += q_cl * (0.008 * fa_ + 0.012 * fb_); q_ton += q_cl * (0.16 * fa_ + 0.12 * fb_);
    }
  }
  if (qual > 0.5 && stein < 0.0 && N.z > 0.5 && lit > 0.5 && vp.z < 0.25) {   // stein < 0: Kopfsteinpflaster (Steine 0,24 x 0,16 m, Reihen versetzt), gewoelbte Steine, dunkle Fugen, Ton je Stein; blendet vor Bildpunktgroesse aus
    vec2 q = (vp.xy + urs) / vec2(0.24, 0.16); float row = floor(q.y); q.x += mod(row, 2.0) * 0.5 + 0.17 * tonH(row, 7.0);
    vec2 fq = max(fwidth((vp.xy + urs) / vec2(0.24, 0.16)), vec2(1e-4)); float fqm = max(fq.x, fq.y) * (ssd > 0.5 ? 2.0 : 1.0);   // Runde 17 (Nutzer 4:57, Lille: Boden flimmert bei der Fahrt nach unten): in AUSGABE-Bildpunkten messen
    float fd = 1.0 - smoothstep(0.05, 0.22, fqm);           // Woelbung und Ton je Stein erst aus, wenn ein Stein unter ~5 Bildpunkte faellt (vorher 2,5 -> Stufen krochen)
    float fj = 1.0 - smoothstep(0.035, 0.10, fqm);          // Fugen (~11 % eines Steins) blenden aus, BEVOR sie duenner als ~1,5 Bildpunkte werden (vorher erst mit dem Stein -> Moiree)
    vec2 f = fract(q) - 0.5; float d = max(abs(f.x) * 1.0, abs(f.y) * 1.0);
    float dom = clamp(1.0 - dot(f * vec2(1.6, 1.9), f * vec2(1.6, 1.9)), 0.0, 1.0);
    float fwd = 0.5 * fqm / (ssd > 0.5 ? 2.0 : 1.0);
    float ju = smoothstep(0.40 - fwd, 0.49 + fwd, d);         // Fugenkante ueber die Breite eines Bildpunkts geglaettet
    hb += -stein * (fd * 0.014 * dom - fj * 0.006 * ju);
    q_ton += -stein * (fd * (tonH(floor(q.x), row) - 0.5) * 0.30 - 0.38 * mix(0.20, ju, fj));   // ausgeblendete Fugen durch ihren mittleren Ton ersetzt (Helligkeit springt nicht)
  }
  hb *= qamp; q_ton *= qamp;
  vec3 Nb = N;
  { vec3 dpx = dFdx(vp), dpy = dFdy(vp); float hx = dFdx(hb), hy = dFdy(hb);             // Relief nach Mikkelsen (Bildschirmableitungen), ausserhalb jeder Verzweigung
    vec3 r1 = cross(dpy, N), r2 = cross(N, dpx); float det = dot(dpx, r1);
    if (qual > 0.5 && abs(det) > 1e-12) Nb = normalize(abs(det) * N - sign(det) * (hx * r1 + hy * r2)); }
  if (dot(Nb, N) < 0.2) Nb = N;
  vec3 L = mix(gndCol, skyCol, Nb.z * 0.5 + 0.5) + sunCol * max(dot(Nb, sunDir), 0.0) * ss;
  if (glut >= 0.0 && inn == 0.0 && look > 0.0) { float rr = 1.0 - max(dot(N, normalize(eye - vp)), 0.0); L += skyCol * 0.38 * rr * rr * rr * (0.35 + 0.65 * (N.z * 0.5 + 0.5)); }   // Runde 7: Himmelslicht am Rand – Koerper wirken runder
  float sh0 = 1.0; float rimI = 0.0;
  if (inn > 0.0) {
    L *= mix(1.0, 0.80 + 0.20 * N.z, inn);
    rimI = 1.0 - abs(dot(N, normalize(eye - vp))); rimI = rimI * rimI * rimI;
  }
  if ((inn > 0.0 || shAus > 0.0) && shOn > 0.0) {
    {                                      // Schattenkarte des Lichts 0: 12 weiche Proben, Tiefe folgt der Empfaengerflaeche
      vec3 ld0 = normalize(pl[0].xyz - vp);
      float gz = qual > 0.5 ? 1.0 - clamp(dot(N, ld0), 0.0, 1.0) : 0.0;          // Qualitaet: streifend beschienene Flaechen mehr Abstand (sonst Punktmuster, das bei Bewegung flimmert)
      vec4 s = shVP * vec4(vp + N * (0.022 + 0.035 * gz) + ld0 * (0.012 + 0.010 * gz), 1.0);
      vec3 u = s.xyz / max(s.w, 1e-4) * 0.5 + 0.5; vec3 ux = dFdx(u), uy = dFdy(u);
      if (s.w > 0.05 && u.x > 0.002 && u.x < 0.998 && u.y > 0.002 && u.y < 0.998 && u.z < 1.0) {
        float det = ux.x * uy.y - ux.y * uy.x; vec2 dz = vec2(0.0);
        if (abs(det) > 1e-12) dz = vec2(uy.y * ux.z - ux.y * uy.z, ux.x * uy.z - uy.x * ux.z) / det;
        float rad = shSoft / s.w; float acc = 0.0;
        for (int k = 0; k < 12; k++) { vec2 o = PD[k] * rad; acc += texture(shTex, vec3(u.xy + o, u.z + clamp(dot(o, dz), -0.02, 0.02))); }
        sh0 = mix(1.0, acc / 12.0, shOn);
        if (inn == 0.0) sh0 = mix(1.0, sh0, smoothstep(0.0, 0.06, min(min(u.x, 1.0 - u.x), min(u.y, 1.0 - u.y))));   // Runde 16 (draussen): zum Rand der Karte weich auslaufen
      }
    }
  }
  if (inn == 0.0 && shAus > 0.0 && shAmb > 0.0 && korn > 0.0) L *= mix(1.0, sh0, shAmb);   // nur grosse feste Netze (Boden, Grabenwand), nicht die Figuren selbst
  for (int i = 0; i < 4; i++) {
    vec3 d = pl[i].xyz - vp; float r = length(d);
    float a = clamp(1.0 - r / pl[i].w, 0.0, 1.0); float nl = dot(N, d / max(r, 1e-4));
    float k = a * a * (0.35 + 0.65 * max(nl, 0.0));
    if (inn > 0.0) {                                       // Innenlicht: weicherer Abfall, umgreifendes Licht, Schatten, Randaufhellung
      float sh = (i == 0) ? sh0 : 1.0; float wrap = clamp((nl + 0.25) / 1.25, 0.0, 1.0);
      float kn = a * (0.28 + 0.72 * a) * (0.10 + (0.20 + 0.10 * rimI) * (0.4 + 0.6 * sh) + 0.74 * wrap * sh);
      k = mix(k, kn, inn);
    } else if (i == 0 && shAus > 0.0) k *= mix(1.0, sh0, shAus);   // Runde 16: Lampenschatten draussen (z. B. Laterne in der Grabenbucht)
    L += plc[i] * k;
  }
  vec3 base = mix(vc, flat_tint.rgb, flat_tint.a); float vem = ve;
  vec2 dgx = dFdx(vc.xy), dgy = dFdy(vc.xy);                // Runde 12: Druckbilder als Textur (Farbe = u, v, Lage; Emission < -0,5 markiert). Vorher Schrift als Rechtecke je Bildzeile -> Flimmern
  if (ve < -0.5) { base = mix(textureGrad(dtex, vec3(vc.xy, vc.z), dgx, dgy).rgb, flat_tint.rgb, flat_tint.a); vem = -ve - 1.0; }
  float stn = max(stein, 0.0) * (1.0 - clamp((max(base.r, max(base.g, base.b)) - min(base.r, min(base.g, base.b)) - 0.22) * 5.0, 0.0, 1.0));   // Gold, Tore, Wasser: keine Fugen
  if (stn > 0.0) {
    if (abs(N.z) < 0.5) {                                  // Wand: Quaderlagen 1,1 m hoch, Steine um 2,6 m lang, versetzt
      float h = vp.z / 1.1; float row = floor(h); float al0 = dot(vp.xy, vec2(-N.y, N.x)) / 2.6; float al = al0 + mod(row, 2.0) * 0.5;
      float fh = max(fwidth(h), 1e-4), fa = max(fwidth(al0), 1e-4);   // Ableitung OHNE den Lagenversatz: sonst sprang sie an jeder Lagerfuge, und dort fielen einzelne Bildpunkte aus dem Muster
      float fd = clamp(1.0 - max(fh, fa) * 3.0, 0.0, 1.0);
      float fu = (1.0 - fuge(h, 0.07, fh)) * (1.0 - fuge(al, 0.035, fa));
      float fr = fract(h); float hs = tonX(al, fa, row);
      hs = mix(hs, tonX(al0 + mod(row - 1.0, 2.0) * 0.5, fa, row - 1.0), clamp(0.5 - fr / fh, 0.0, 0.5)); hs = mix(hs, tonX(al0 + mod(row + 1.0, 2.0) * 0.5, fa, row + 1.0), clamp(0.5 - (1.0 - fr) / fh, 0.0, 0.5));
      base *= mix(1.0, (0.80 + 0.20 * fu) * (0.93 + 0.13 * hs), stn * fd);
    } else if (N.z > 0.5) {                                // Boden: Platten 1,6 m
      vec2 q = vp.xy / 1.6; vec2 fq = max(fwidth(q), vec2(1e-4)); float fd = clamp(1.0 - max(fq.x, fq.y) * 3.0, 0.0, 1.0);
      float fu = (1.0 - fuge(q.x, 0.05, fq.x)) * (1.0 - fuge(q.y, 0.05, fq.y));
      float cy = floor(q.y), fy = fract(q.y); float hs = tonX(q.x, fq.x, cy);
      hs = mix(hs, tonX(q.x, fq.x, cy - 1.0), clamp(0.5 - fy / fq.y, 0.0, 0.5)); hs = mix(hs, tonX(q.x, fq.x, cy + 1.0), clamp(0.5 - (1.0 - fy) / fq.y, 0.0, 0.5));
      base *= mix(1.0, (0.86 + 0.14 * fu) * (0.95 + 0.09 * hs), stn * fd);
    }
  }
  if (korn > 0.0 && lit > 0.5 && N.z > 0.55) {              // Runde 7: grosse Bodenflaechen sind nie einfarbig – weiche Flecken in vier Groessen, ortsfest; jede Groesse blendet aus, bevor sie kleiner als ein Bildpunkt wird (kein Flimmern)
    vec2 w = vp.xy + urs; float fw = max(max(fwidth(vp.x), fwidth(vp.y)), 1e-4); float kz = korn * smoothstep(0.55, 0.85, N.z) * mix(0.50, 1.0, smoothstep(0.05, 0.36, abs(dot(N, normalize(eye - vp)))));   // Runde 7c: im flachen Blick zog die Verkuerzung die Flecken zu Streifen (sah nach Wischer aus) – dort schwaecher
    float g1 = kn(w / 0.8 + 3.1) * clamp(1.0 - 3.0 * fw / 0.8, 0.0, 1.0), g2 = kn(w / 4.5 + 17.0) * clamp(1.0 - 3.0 * fw / 4.5, 0.0, 1.0);
    float g3 = kn(w / 23.0 + 41.0) * clamp(1.0 - 3.0 * fw / 23.0, 0.0, 1.0), g4 = kn(w / 120.0 + 7.0) * clamp(1.0 - 3.0 * fw / 120.0, 0.0, 1.0);
    float g0 = kn(w / 0.11 + 9.3) * clamp(1.0 - 3.0 * fw / 0.11, 0.0, 1.0);                                  // feines Korn (Kies, Gras) nur ganz nah
    base *= 1.0 + kz * (0.10 * g0 + 0.11 * g1 + 0.16 * g2 + 0.18 * g3 + 0.16 * g4);
    base *= mix(vec3(1.0), vec3(1.07, 1.0, 0.88), kz * clamp(0.5 + 1.6 * (g3 + g4), 0.0, 1.0) * 0.6);    // waermere und kuehlere Stellen
    float pfl = clamp((base.g - 1.12 * base.b) * 6.0, 0.0, 1.0) * clamp((base.g - 0.80 * base.r) * 6.0 + 0.5, 0.0, 1.0);      // Bewuchs (gruen bis gelb): kraeftiger gefleckt, mit dunkleren Bueschelstellen und hellen Halmflecken
    if (pfl > 0.0) {
      float b1 = kn(w / 0.45 + 51.0) * clamp(1.0 - 3.0 * fw / 0.45, 0.0, 1.0), b2 = kn(w / 1.9 + 23.0) * clamp(1.0 - 3.0 * fw / 1.9, 0.0, 1.0), b3 = kn(w / 9.0 + 77.0) * clamp(1.0 - 3.0 * fw / 9.0, 0.0, 1.0);
      base *= 1.0 + kz * pfl * (0.20 * b1 + 0.22 * b2 + 0.20 * b3 + 0.14 * g4);
      base = mix(base, base * vec3(1.16, 1.08, 0.70), kz * pfl * smoothstep(0.10, 0.34, b2 + 0.6 * b3) * 0.55);            // sonnige, gelbliche Stellen
      base = mix(base, base * vec3(0.72, 0.86, 0.80), kz * pfl * smoothstep(0.08, 0.30, -(b3 + 0.5 * g3)) * 0.55);          // satte, dunklere Stellen
    }
  }
  if (look > 0.0 && lit > 0.5 && ve < 0.5 && ve > -0.5) {                 // Runde 7b: Oberflaechen sind nie glatt einfarbig
    if (korn > 0.0 && N.z <= 0.55) {                         // Waende grosser, fester Netze: Putz wolkig (ortsfest)
      vec3 w3 = vp + vec3(urs, 0.0); float f3 = max(length(fwidth(vp)), 1e-4);
      float p1 = kn(w3.xy / 0.5 + w3.z * vec2(0.9, 1.7)) * clamp(1.0 - 3.0 * f3 / 0.5, 0.0, 1.0), p2 = kn(vec2(dot(w3.xy, vec2(0.7, 0.7)), w3.z) / 2.6 + 5.0) * clamp(1.0 - 3.0 * f3 / 2.6, 0.0, 1.0), p3 = kn(vec2(dot(w3.xy, vec2(0.7, -0.7)), w3.z) / 9.0 + 2.0);
      base *= 1.0 + korn * (0.05 * p1 + 0.08 * p2 + 0.07 * p3);
    }
    if (korn > 0.0 && N.z > 0.25 && N.z < 0.93) {            // Dachflaechen (nicht Bewuchs): Ziegelreihen als weiche Baender laengs der Traufe, blenden aus, bevor sie kleiner als ein Bildpunkt werden
      float pf = clamp((base.g - 1.12 * base.b) * 6.0, 0.0, 1.0) * clamp((base.g - 0.80 * base.r) * 6.0 + 0.5, 0.0, 1.0);
      float rh = vp.z / 0.30; float fr = max(fwidth(rh), 1e-4); float rb = fract(rh); float rr = smoothstep(0.0, 0.35, rb) * (1.0 - smoothstep(0.80, 1.0, rb));
      base *= 1.0 - korn * (1.0 - pf) * 0.16 * (1.0 - rr) * clamp(1.0 - 2.5 * fr, 0.0, 1.0) * smoothstep(0.25, 0.40, N.z) * (1.0 - smoothstep(0.80, 0.93, N.z));
    }
    if (korn == 0.0) {                                       // bewegte und kleine Dinge (Figuren, Wagen, Geraet): feines Gewebe/Maserung im EIGENEN Raum des Netzes – wandert nicht mit
      float f3 = max(length(fwidth(vl)), 1e-4);
      float q1 = kn(vl.xy / 0.035 + vl.z * vec2(19.0, 31.0)) * clamp(1.0 - 3.0 * f3 / 0.035, 0.0, 1.0), q2 = kn(vec2(vl.x + vl.y * 0.6, vl.z) / 0.22 + 7.0) * clamp(1.0 - 3.0 * f3 / 0.22, 0.0, 1.0);
      base *= 1.0 + 0.07 * q1 + 0.07 * q2;
    }
  }
  vec3 spec = vec3(0.0);
  if (qual > 0.5 && lit > 0.5 && ve < 0.5 && ve > -0.5 && inn == 0.0) {
    vec3 V = normalize(eye - vp), Hh = normalize(V + sunDir);
    float mx2 = max(vc.r, max(vc.g, vc.b)), mn2 = min(vc.r, min(vc.g, vc.b)), sat2 = (mx2 - mn2) / max(mx2, 1e-3);
    float leder = step(vc.g * 1.25, vc.r) * smoothstep(0.30, 0.45, sat2) * (1.0 - smoothstep(0.45, 0.60, mx2)) * (1.0 - q_br);     // dunkles Braun: Leder, Holz, Stiefel
    float metall = smoothstep(0.70, 0.85, mx2) * smoothstep(0.45, 0.6, sat2) * step(vc.b * 1.6, vc.g);                                    // Messing (Knoepfe, Koppelschloss)
    float sp = (0.20 * leder * pow(max(dot(Nb, Hh), 0.0), 24.0) + 0.55 * metall * pow(max(dot(Nb, Hh), 0.0), 60.0) + 0.05 * q_cl * pow(max(dot(Nb, Hh), 0.0), 6.0)) * ss * max(dot(Nb, sunDir), 0.0);
    spec = sunCol * sp * qamp;
    L += sunCol * 0.18 * max(sunDir.z, 0.0) * clamp(-Nb.z * 0.8 + 0.2, 0.0, 1.0) * mix(gndCol, vec3(0.55, 0.48, 0.38), 0.7);       // Licht vom besonnten Boden zurueck (Hutkrempe, Kinn, Aermel unten)
  }
  if (qual > 0.5) {
    base *= 1.0 + q_ton;
    L = mix(L, L * vec3(0.86, 0.95, 1.16), q_sn * (1.0 - ss) * 0.8);       // Schnee im Schatten blaeulich (Himmelslicht)
  }
  vec3 col = base * mix(vec3(1.0), L, lit) + base * vem * emis + spec;
  float dist = length(vp - eye);
  if (wass > 0.0) {                                         // Runde 7c: Wasser – bewegte Wellen (zwei Lagen), Himmel spiegelt sich (flach gesehen staerker), Sonnenglanz als weiche Bahn. Die Eckenfarbe traegt die Uferspiegelung.
    vec2 w = vp.xy + urs; vec3 V = normalize(eye - vp); float fw = max(max(fwidth(vp.x), fwidth(vp.y)), 1e-4);
    float a1 = clamp(1.0 - 2.5 * fw / 1.0, 0.0, 1.0), a2 = clamp(1.0 - 2.5 * fw / 0.30, 0.0, 1.0), a0 = clamp(1.0 - 2.5 * fw / 5.0, 0.0, 1.0);
    vec2 q0 = vec2(w.x / 16.0, w.y / 5.0) + vec2(wzeit * 0.035, 0.0), q1 = vec2(w.x / 3.4, w.y / 1.0) + vec2(wzeit * 0.16, wzeit * 0.03), q2 = vec2(w.x / 0.9, w.y / 0.30) - vec2(wzeit * 0.33, 0.0);
    float e = 0.30;
    vec2 sl = a0 * 0.55 * vec2(kn(q0 + vec2(e, 0)) - kn(q0 - vec2(e, 0)), kn(q0 + vec2(0, e)) - kn(q0 - vec2(0, e)))
            + a1 * 0.50 * vec2(kn(q1 + vec2(e, 0)) - kn(q1 - vec2(e, 0)), kn(q1 + vec2(0, e)) - kn(q1 - vec2(0, e)))
            + a2 * 0.30 * vec2(kn(q2 + vec2(e, 0)) - kn(q2 - vec2(e, 0)), kn(q2 + vec2(0, e)) - kn(q2 - vec2(0, e)));
    vec3 Nw = normalize(vec3(-sl * wass, 1.0)); float nv = max(dot(Nw, V), 0.0);
    float fr = 0.05 + 0.95 * pow(1.0 - nv, 4.0); vec3 Rr = reflect(-V, Nw); Rr.z = abs(Rr.z);
    vec3 sky = mix(fogCol, wzen, pow(clamp(Rr.z, 0.0, 1.0), 0.55));
    float sd = max(dot(Rr, sunDir), 0.0); vec3 gl = sunCol * (0.55 * pow(sd, 70.0) + 0.16 * pow(sd, 9.0)) * clamp(glut + 0.25, 0.0, 1.0);
    vec3 tief = vc * (0.62 + 0.38 * (mix(gndCol, skyCol, 0.8) + sunCol * 0.25));
    col = mix(tief, sky * (0.55 + 0.75 * vc), clamp(fr, 0.0, 0.85)) + gl;
  }
  float rim = 1.0 - abs(dot(N, normalize(eye - vp)));
  col += addc * (0.55 + 0.9 * rim * rim);
  float fg = 1.0 - exp(-dist * fogD);
  vec3 fc = fogCol + glut * sunCol * 0.22 * pow(max(dot(normalize(vp - eye), sunDir), 0.0), 6.0);      // Dunst leuchtet zur Sonne hin
  col = mix(col, fc, fg * lit);
  if (qual > 0.5) col = mix(col, fc * vec3(0.94, 0.98, 1.05), (1.0 - exp(-dist * fogD * 0.7)) * 0.35 * lit);   // Luftperspektive: Ferne leicht kuehler und heller (mehr Tiefe)
  float al = alpha; if (weich > 0.0) al *= pow(clamp(abs(dot(N, normalize(eye - vp))), 0.0, 1.0), 1.7);      // Rauch/Dampf: Ballen laufen zum Rand weich aus (keine Kugelkante)
  if (qual > 1.5) col = vec3(q_sn + q_br, q_cl, q_lf + q_br) * 0.8 + 0.2 * vec3(lit > 0.5 ? 1.0 : 0.0, korn > 0.0 ? 1.0 : 0.0, (ve < 0.5 && ve > -0.5) ? 1.0 : 0.0);   // QUAL=2: Pruefansicht der Erkennung
  f = vec4(col, al);
}"""
# Linien als Bildschirm-Rechtecke: je Abschnitt ein Exemplar (a, b), Breite in Pixeln oder Metern
VORN = 0.012
LVS = """#version 330
uniform mat4 VP; uniform vec2 res; uniform float width; uniform bool meters; uniform float fscale; uniform float zs; uniform float z0; uniform float lift; uniform float zvor;
in vec2 q; in vec3 a; in vec3 b; in float s0; in float s1;
out float vs; noperspective out float vpx; noperspective out float vhw;
void main(){
  vec3 A = a, B = b; A.z = z0 + (A.z - z0) * zs + lift; B.z = z0 + (B.z - z0) * zs + lift;
  vec4 pa = VP * vec4(A, 1.0), pb = VP * vec4(B, 1.0);
  // an der Nahebene kappen
  float nearw = 0.001;
  if (pa.w < nearw && pb.w < nearw) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  if (pa.w < nearw) pa = mix(pb, pa, (pb.w - nearw) / (pb.w - pa.w));
  if (pb.w < nearw) pb = mix(pa, pb, (pa.w - nearw) / (pa.w - pb.w));
  vec2 sa = pa.xy / pa.w * res * 0.5, sb = pb.xy / pb.w * res * 0.5;
  vec2 d = sb - sa; float l = max(length(d), 1e-5); d /= l; vec2 nrm = vec2(-d.y, d.x);
  vec4 pc = mix(pa, pb, q.x);
  float wpx = width;
  if (meters) wpx = max(width * fscale * res.y * 0.5 / max(pc.w, 1e-4), 1.1);
  // Die Flaeche ist bei duennen Linien etwas breiter als die Linie, damit die Kante als gerade Rampe von einem Pixel hineinpasst (siehe LFS).
  float hw = wpx * 0.5, gw = max(hw, 0.775 * hw + 0.5);
  vec2 off = (nrm * q.y * gw + d * (q.x * 2.0 - 1.0) * wpx * 0.5) / (res * 0.5);
  gl_Position = vec4(pc.xy + off * pc.w, pc.z - zvor, pc.w);   // zvor: Linie in der Tiefe ein Stueck zur Kamera geholt (siehe line(depth="vorn"))
  vs = mix(s0, s1, q.x); vpx = q.y * gw; vhw = hw;
}"""
LFS = """#version 330
uniform vec3 col; uniform float alpha; uniform float emis; uniform float s_to; uniform float dash; uniform float s_from;
in float vs; noperspective in float vpx; noperspective in float vhw;
out vec4 f;
void main(){
  if (vs > s_to || vs < s_from) discard;
  if (dash > 0.0 && mod(vs, dash * 2.0) > dash) discard;
  // Kante als gerade Rampe von mindestens einem Pixel Breite um dieselbe Stelle wie frueher (77,5 % der halben Breite):
  // so bleibt die Lichtmenge gleich, wenn die Linie langsam durchs Pixelraster wandert (vorher flackerte sie; Rueckmeldung 7, Block 4).
  // vpx = Abstand von der Linienmitte in Pixeln, vhw = halbe Linienbreite. Rampenbreite mindestens ein Pixel: dann ist die Summe ueber
  // die Pixel unabhaengig davon, wo die Linie im Raster liegt.
  float r = max(0.5, 0.225 * vhw);
  float edge = clamp((0.775 * vhw + r - abs(vpx)) / (2.0 * r), 0.0, 1.0);
  f = vec4(col * emis, alpha * edge);
}"""
SH_VS = "#version 330\nuniform mat4 VP; uniform mat4 M; in vec3 p; void main(){ gl_Position = VP * (M * vec4(p, 1.0)); }"
SH_FS = "#version 330\nvoid main(){}"
SHI_VS = "#version 330\nuniform mat4 VP; uniform mat4 M; in vec3 p; in vec4 inst; void main(){ gl_Position = VP * (M * vec4(p * inst.w + inst.xyz, 1.0)); }"
NAH = os.environ.get("NAH", "1") != "0"                                     # Runde 10: feine Schattenkarte um den Blickpunkt (NAH=0 = aus, wie vorher)
SKY_VS = "#version 330\nin vec2 q; out vec2 uv; void main(){ uv = q; gl_Position = vec4(q, 0.9999, 1.0); }"
SKY_FS = """#version 330
uniform mat4 iVP; uniform vec3 eye; uniform vec3 fogCol; uniform vec3 zenith; uniform float stars; uniform float amount;
uniform vec3 sunDir; uniform vec3 sunCol; uniform float glut; uniform float wolk; uniform float wgrau; uniform vec2 wind;
in vec2 uv; out vec4 f;
float hash(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float kh(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float kn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(kh(i), kh(i + vec2(1, 0)), f.x), mix(kh(i + vec2(0, 1)), kh(i + vec2(1, 1)), f.x), f.y); }
float fbm(vec2 p){ float a = 0.5, s = 0.0; for (int i = 0; i < 5; i++) { s += a * kn(p); p = p * 2.03 + vec2(13.7, 7.1); a *= 0.5; } return s; }
void main(){
  vec4 w = iVP * vec4(uv, 1.0, 1.0); vec3 d = normalize(w.xyz / w.w - eye);
  float h = clamp(d.z, 0.0, 1.0);
  vec3 col = mix(fogCol, zenith, pow(h, 0.6));
  vec3 g = floor(d * 260.0); float s = hash(g);
  vec3 c = (g + 0.5) / 260.0; float tw = smoothstep(0.004, 0.0, length(d - normalize(c)) - 0.0005);
  col += vec3(0.75, 0.82, 1.0) * step(0.9975, s) * tw * stars * smoothstep(0.03, 0.25, d.z) * (0.4 + 0.6 * hash(g + 3.0));
  float sd = max(dot(d, sunDir), 0.0); vec3 sc = sunCol / max(max(sunCol.r, sunCol.g), max(sunCol.b, 1e-3));
  if (glut > 0.0) {                                          // Runde 7: Sonne am Himmel – weiter Hof, enger Hof, Scheibe; der Horizont leuchtet zur Sonne hin
    col += glut * sc * (0.16 * pow(sd, 5.0) + 0.30 * pow(sd, 40.0) + 0.55 * pow(sd, 600.0) + 1.6 * smoothstep(0.99990, 0.99996, sd));
    col += glut * sc * 0.10 * exp(-h * 9.0) * (0.3 + 0.7 * pow(sd, 2.0));
  }
  if (wolk > 0.0 && d.z > 0.004) {                           // Runde 7: weiche Wolken (statt kantiger Kugelhaufen): Rauschen auf einer Ebene ueber der Kamera
    vec2 q = d.xy / (d.z + 0.16) * 0.9 + wind; float n = fbm(q), n2 = fbm(q + sunDir.xy * 0.10 + 0.03);
    float dk = smoothstep(0.62 - 0.30 * wolk, 0.80 - 0.26 * wolk, n) * smoothstep(0.004, 0.10, d.z);
    float li = clamp(0.55 + (n - n2) * 5.0, 0.0, 1.0);
    vec3 hell = mix(vec3(1.0), sc, 0.25) * (1.02 - 0.42 * wgrau), dunkel = mix(zenith, fogCol, 0.5) * (0.80 - 0.25 * wgrau) + 0.08;
    vec3 wc = mix(dunkel, hell, li) + glut * sc * 0.35 * pow(sd, 12.0);
    col = mix(col, mix(wc, fogCol, exp(-h * 7.0) * 0.8), dk * 0.92);
  }
  f = vec4(col * amount, 1.0);
}"""
POST_VS = "#version 330\nin vec2 q; out vec2 uv; void main(){ uv = q * 0.5 + 0.5; gl_Position = vec4(q, 0.0, 1.0); }"
BRIGHT_FS = """#version 330
uniform sampler2D tex; uniform float thr; in vec2 uv; out vec4 f;
// Vier Abgriffe decken den ganzen 4x4-Block des Zielpixels ab (vorher nur 2x2 in der Mitte: eine duenne helle Linie,
// die langsam durchs Bild wandert, fiel abwechselnd hinein und heraus – ihr Lichtsaum blinkte; Rueckmeldung 7, Block 4).
// Die Schwelle richtet sich nach dem hellsten Nachbarn: der halbhelle Rand einer leuchtenden Linie zaehlt mit, sonst
// haengt der Saum davon ab, ob die Linie gerade auf oder zwischen zwei Pixelzeilen liegt.
vec2 px;
float lum(vec2 p){ vec3 c = texture(tex, p).rgb; return max(c.r, max(c.g, c.b)); }
vec3 hell(vec2 p){ vec3 c = texture(tex, p).rgb; float l = max(c.r, max(c.g, c.b));
  l = max(l, max(max(lum(p + px * vec2(1.5, 0)), lum(p - px * vec2(1.5, 0))), max(lum(p + px * vec2(0, 1.5)), lum(p - px * vec2(0, 1.5)))));
  return c * smoothstep(thr, thr * 2.0, l); }
void main(){ px = 1.0 / vec2(textureSize(tex, 0));
  f = vec4((hell(uv + px * vec2(-1, -1)) + hell(uv + px * vec2(1, -1)) + hell(uv + px * vec2(-1, 1)) + hell(uv + px * vec2(1, 1))) * 0.25, 1.0); }"""
BLUR_FS = """#version 330
uniform sampler2D tex; uniform vec2 dir; in vec2 uv; out vec4 f;
void main(){
  vec3 c = texture(tex, uv).rgb * 0.227027;
  c += (texture(tex, uv + dir * 1.3846).rgb + texture(tex, uv - dir * 1.3846).rgb) * 0.316216;
  c += (texture(tex, uv + dir * 3.2308).rgb + texture(tex, uv - dir * 3.2308).rgb) * 0.070270;
  f = vec4(c, 1.0);
}"""
AO_FS = """#version 330
#define AO_ROT 0.0
#define AO_BIAS 0.25
// Umgebungsverdeckung aus der Tiefe (Runde 5: Ecken, Fugen und der Boden unter Koerpern werden dunkler -> Figuren und Haeuser wirken nicht mehr flach)
uniform sampler2D dep; uniform vec2 nf; uniform vec2 pk; uniform vec2 px; uniform float rad;
in vec2 uv; out vec4 f;
float lz(vec2 u){ float d = texture(dep, u).r * 2.0 - 1.0; return 2.0 * nf.x * nf.y / (nf.y + nf.x - d * (nf.y - nf.x)); }
vec3 vp(vec2 u){ float z = lz(u); return vec3((u * 2.0 - 1.0) / pk * z, -z); }
void main(){
  float d0 = texture(dep, uv).r; if (d0 > 0.99999) { f = vec4(1.0); return; }
  vec3 P = vp(uv);
  vec3 dx1 = vp(uv + vec2(px.x, 0)) - P, dx2 = P - vp(uv - vec2(px.x, 0)); vec3 dx = abs(dx1.z) < abs(dx2.z) ? dx1 : dx2;
  vec3 dy1 = vp(uv + vec2(0, px.y)) - P, dy2 = P - vp(uv - vec2(0, px.y)); vec3 dy = abs(dy1.z) < abs(dy2.z) ? dy1 : dy2;
  vec3 n = normalize(cross(dx, dy));
  float r = rad * min(1.0, 0.35 + (-P.z) * 0.06);                       // nah klein (Falten, Haende), in der Ferne bis 'rad' Meter
  float rp = r * pk.y * 0.5 / (-P.z);                                    // Radius in Bildhoehen
  float gw = smoothstep(4.0 * px.y, 14.0 * px.y, rp);                  // in der Ferne weich auslaufen (harte Grenze wanderte als dunkler Kasten durchs Bild)
  if (gw <= 0.0) { f = vec4(1.0); return; }
  rp = min(rp, 0.06);
  float w = AO_ROT > 0.5 ? fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715)))) * 6.2831853 : 0.0;   // Runde 12: festes Muster (das am Bildschirm klebende Rauschen flimmerte auf bewegten Figuren)
  float occ = 0.0; const int N = 20;
  for (int i = 0; i < N; i++) {
    float a = w + float(i) * 2.399963; float q = sqrt((float(i) + 0.5) / float(N));
    vec2 o = vec2(cos(a), sin(a)) * q * rp; o.x *= px.x / px.y;
    vec3 v = vp(uv + o) - P; float l = length(v);
    occ += max(0.0, dot(n, v) / (l + 1e-4) - AO_BIAS) * (1.0 - smoothstep(r * 0.7, r * 1.6, l));
  }
  f = vec4(vec3(mix(1.0, clamp(1.0 - 3.4 * occ / float(N), 0.12, 1.0), gw)), 1.0);
}"""
LOOK = os.environ.get("LOOK_ALT") is None                                     # Runde 7: Bodenkorn, Sonne/Wolken im Himmel, Farbstimmung (LOOK_ALT=1 = wie vorher)
AO = float(os.environ.get("AO", "1.0"))
AO_SSAA_SKAL = float(os.environ.get("AO_SSAA_SKAL", str(SSAA)))                       # Runde 17: AO-Glaettung in Ausgabe-Bildpunkten (siehe end)
AO_WEICH = int(os.environ.get("AO_WEICH", "1"))                                # Runde 12 (Nutzer: Uniformen flimmern): AO-Abtastrauschen ueberall einmal staerker glaetten (vorher 0)                                      # Staerke 0..1 (0 = aus)
DOF_FS = """#version 330
// Qualitaet: Tiefenunschaerfe wie bei einer Kamera. Schaerfe auf dem Blickziel (Abstand f), Unschaerfekreis c = A * |z - f| / z (Bildpunkte).
uniform sampler2D tex; uniform sampler2D dep; uniform vec2 nf; uniform vec2 px; uniform float fok; uniform float ap; uniform float cmax;
in vec2 uv; out vec4 f;
float lz(vec2 u){ float d = texture(dep, u).r * 2.0 - 1.0; return 2.0 * nf.x * nf.y / (nf.y + nf.x - d * (nf.y - nf.x)); }
float coc(vec2 u){ float z = lz(u); return min(cmax, ap * abs(z - fok) / max(z, 1e-3)); }
void main(){
  float c0 = coc(uv); vec3 acc = texture(tex, uv).rgb; float wsum = 1.0;
  if (c0 < 0.5) { f = vec4(acc, 1.0); return; }
  for (int i = 0; i < 48; i++) {
    float a = float(i) * 2.399963; float r = sqrt((float(i) + 0.5) / 48.0) * c0;
    vec2 o = vec2(cos(a), sin(a)) * r * px; float cs = coc(uv + o);
    float w = smoothstep(r - 1.0, r + 0.5, max(cs, 0.0));             // nur Proben, deren eigener Kreis bis hierher reicht (scharfes bleibt scharf)
    acc += texture(tex, uv + o).rgb * w; wsum += w;
  }
  f = vec4(acc / wsum, 1.0);
}"""
DOF = float(os.environ.get("DOF", "1"))           # Staerke der Tiefenunschaerfe (nur mit QUAL=1)
FINAL_FS = """#version 330
uniform sampler2D tex; uniform sampler2D b1; uniform sampler2D b2; uniform sampler2D over; uniform sampler2D aot; uniform float aos;
uniform float bloom; uniform float vig; uniform float fade; uniform bool flip; uniform float grade;
in vec2 uv; out vec4 f;
void main(){
  float ao = mix(1.0, texture(aot, uv).r, aos);
  vec3 c = texture(tex, uv).rgb * mix(vec3(ao), vec3(1.0), vec3(0.10, 0.06, 0.0) * (1.0 - ao)) + (texture(b1, uv).rgb * 0.6 + texture(b2, uv).rgb * 0.9) * bloom;
  if (grade > 0.0) c = clamp(c, vec3(0.0), vec3(40.0));     // Runde 7e: ueberlaufende Werte (Kerzenflamme, Sonnenscheibe) wurden in der Farbstufe blau/schwarz statt weiss
  c = c / (1.0 + 0.35 * max(c - 0.6, 0.0));                 // sanfte Schulter
  if (grade > 0.0) { float l = dot(c, vec3(0.2126, 0.7152, 0.0722)); vec3 cc = clamp(c, 0.0, 1.0); vec3 k = mix(cc * cc * (3.0 - 2.0 * cc), c, step(vec3(1.0), c)); c = mix(c, k, 0.22 * grade); c = mix(vec3(l), c, 1.0 + 0.10 * grade); c *= mix(vec3(1.0), mix(vec3(0.97, 1.0, 1.05), vec3(1.04, 1.0, 0.95), smoothstep(0.15, 0.75, l)), grade); }   // Runde 7: etwas Kontrast und Farbe, Schatten kuehl, Lichter warm
  vec2 d = uv - 0.5; c *= 1.0 - vig * dot(d, d) * 1.6;
  c *= fade;
  vec4 o = texture(over, vec2(uv.x, 1.0 - uv.y));           // Schriftebene, vormultipliziert
  c = c * (1.0 - o.a) + o.rgb * fade;
  f = vec4(pow(clamp(c, 0.0, 1.0), vec3(1.0 / 1.0)), 1.0);
}"""

def _einrasten(c, d, texel):
    """Mitte einer Schattenkarte so verschieben, dass das Raster der Karte in der Welt fest liegt (quer zur Lichtrichtung auf ganze Bildpunkte)."""
    up = np.array((0.0, 0.0, 1.0)) if abs(d[2]) < 0.98 else np.array((0.0, 1.0, 0.0))
    x = np.cross(up, d); x /= np.linalg.norm(x); y = np.cross(d, x)
    a, b = float(c @ x), float(c @ y)
    return c + x * (math.floor(a / texel + 0.5) * texel - a) + y * (math.floor(b / texel + 0.5) * texel - b)

class Renderer:
    def __init__(self):
        self.ctx = ctx = moderngl.create_standalone_context(backend="egl")
        self.w, self.h = W * QS, H * QS
        self.prog = ctx.program(vertex_shader=VS, fragment_shader=FS)
        self.lprog = ctx.program(vertex_shader=LVS, fragment_shader=LFS)
        self.sky = ctx.program(vertex_shader=SKY_VS, fragment_shader=SKY_FS)
        quad = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, -1, 1, 1, -1, 1], "f4").tobytes())
        self.skyvao = ctx.vertex_array(self.sky, [(quad, "2f", "q")]); self._quad = quad
        self.ms = ctx.framebuffer(ctx.renderbuffer((self.w, self.h), 4, samples=4, dtype="f2"), ctx.depth_renderbuffer((self.w, self.h), samples=4))
        self.hdr_t = ctx.texture((self.w, self.h), 4, dtype="f2"); self.dep_t = ctx.depth_texture((self.w, self.h)); self.dep_t.compare_func = ""; self.dep_t.filter = (moderngl.NEAREST, moderngl.NEAREST); self.dep_t.repeat_x = self.dep_t.repeat_y = False; self.hdr = ctx.framebuffer(self.hdr_t, self.dep_t)
        self.ao_t = [ctx.texture((self.w, self.h), 4, dtype="f1") for _ in range(2)]; self.ao_f = [ctx.framebuffer(t) for t in self.ao_t]
        for t in self.ao_t: t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
        self.hdr_t.filter = (moderngl.LINEAR, moderngl.LINEAR)
        def target(div):
            t = ctx.texture((self.w // div, self.h // div), 4, dtype="f2"); t.filter = (moderngl.LINEAR, moderngl.LINEAR)
            t.repeat_x = t.repeat_y = False
            return t, ctx.framebuffer(t)
        self.b = [target(4), target(4), target(16), target(16)]
        mk = lambda fs: ctx.program(vertex_shader=POST_VS, fragment_shader=fs)
        self.p_bright, self.p_blur, self.p_final = mk(BRIGHT_FS), mk(BLUR_FS), mk(FINAL_FS); self.p_ao = mk(AO_FS)
        self.v_bright = ctx.vertex_array(self.p_bright, [(quad, "2f", "q")])
        self.v_blur = ctx.vertex_array(self.p_blur, [(quad, "2f", "q")])
        self.v_final = ctx.vertex_array(self.p_final, [(quad, "2f", "q")])
        self.out_t = ctx.texture((self.w, self.h), 4); self.out = ctx.framebuffer(self.out_t)
        self.over = ctx.texture((self.w, self.h), 4); self.over.filter = (moderngl.LINEAR, moderngl.LINEAR)
        self.lquad = ctx.buffer(np.array([0, -1, 1, -1, 0, 1, 1, -1, 1, 1, 0, 1], "f4").tobytes())
        self.env = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.34, 0.44, 0.66), skyCol=(0.12, 0.16, 0.26), gndCol=(0.03, 0.04, 0.065),
                        fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
        self.lights = []; self.hide = 0.0; self._ib = {}; self.auto_ursprung = True; self._korn = set(); self.korn = 1.0; self._weich = set()
        self._vbo = {}; self._svao = {}; self._sh = None; self._shfbo = None        # Schattenkarte (nur Innenlicht, siehe shadow())
        self._ivbo = {}; self._isvao = {}; self._rec = None; self._nahfbo = None; self.nah = NAH        # Runde 10: feine Sonnenschattenkarte (siehe _nah_karte)
        self.prog["nahTex"].value = 7; self.prog["nahOn"].value = 0.0; self.prog["ssd"].value = 1.0 if SSAA > 1 else 0.0; self.prog["qual"].value = QUAL; self.prog["qamp"].value = float(os.environ.get("QAMP", "1"))
        self.prog["shTex"].value = 5; self.prog["inn"].value = 0.0; self.prog["shOn"].value = 0.0
        self.prog["sunTex"].value = 6; self.prog["sunSh"].value = 0.0; self._sun = None; self._sunfbo = None

    def sonne(self, meshes=(), center=(0, 0, 0), radius=1500.0, size=8192, soft=1.2, staerke=1.0):
        """Schattenkarte der Sonne (R.env["sunDir"]) fuer Aussenszenen: einmal aufrufen, solange Sonne und Netze gleich bleiben.
        meshes = statische Netze (keine Exemplar-Netze), center/radius = Gebiet in Metern, soft = Unschaerfe in Metern.
        meshes leer = Schatten aus."""
        if not meshes: self._sun = None; return
        ctx = self.ctx
        if self._sunfbo is None or self._sunfbo[2] != size:
            if not hasattr(self, "sprog"): self.sprog = ctx.program(vertex_shader=SH_VS, fragment_shader=SH_FS)
            t = ctx.depth_texture((size, size)); t.compare_func = "<="; t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
            self._sunfbo = (t, ctx.framebuffer(depth_attachment=t), size)
        t, fb, _ = self._sunfbo; c = np.asarray(center, float); d = np.asarray(self.env["sunDir"], float); d = d / np.linalg.norm(d)
        c = _einrasten(c, d, 2.0 * radius / size)                                     # Runde 10: Mitte auf das Raster der Karte (sonst kriechen Schattenkanten bei jeder Fahrt)
        V = lookat(c + d * radius * 4, c); P = np.eye(4); n_, f_ = radius * 2, radius * 6
        P[0, 0] = P[1, 1] = 1 / radius; P[2, 2] = -2 / (f_ - n_); P[2, 3] = -(f_ + n_) / (f_ - n_); VP = P @ V
        fb.use(); fb.clear(depth=1.0); ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND); ctx.disable(moderngl.CULL_FACE)
        self.sprog["VP"].write(VP.T.astype("f4").tobytes()); self.sprog["M"].write(np.eye(4).T.astype("f4").tobytes())
        for mesh in meshes:
            key = id(mesh[0])
            if key not in self._vbo: continue
            if key not in self._svao: self._svao[key] = ctx.vertex_array(self.sprog, [(self._vbo[key], "3f 28x", "p")])
            self._svao[key].render()
        self._sun = (VP, soft / (2 * radius), max(0.35, 2.2 * 2 * radius / size), staerke)
        self._sunarg = (list(meshes), tuple(center), radius, size, soft, staerke, d.copy())     # begin() rechnet die Karte nach, wenn die Sonne weiterwandert

    def dampf(self, hell=0.90):
        """Netz fuer Rauch- und Dampfballen: glatte Kugel, die beim Zeichnen zum Rand hin durchsichtig wird (Runde 7)."""
        g = Geo(); g.sphere((0, 0, 0), 1.0, (hell, hell, hell * 1.02), 0.0, 22, 14); m = self.mesh(g)
        if LOOK: self._weich.add(id(m[0]))
        return m

    def schein(self, p, r, col=(1.0, 0.80, 0.50), a=0.30):
        """Runde 7c: weicher Lichthof um eine Lampe/Flamme (Kugel, zum Rand durchsichtig, unbeleuchtet). Nach den festen Dingen zeichnen."""
        if not LOOK or a <= 0.003: return
        m = getattr(self, "_m_schein", None)
        if m is None: m = self._m_schein = self.dampf(1.0)
        M = np.eye(4); M[0, 0] = M[1, 1] = M[2, 2] = r; M[:3, 3] = p
        self.draw(m, M, alpha=a, lit=0.0, tint=(col[0], col[1], col[2], 1.0), depth_write=False); self.draw(m, M @ np.diag((0.42, 0.42, 0.42, 1.0)), alpha=min(1.0, a * 1.6), lit=0.0, tint=(min(1.0, col[0] * 1.1), min(1.0, col[1] * 1.15), min(1.0, col[2] * 1.4), 1.0), depth_write=False)

    def _vergiss(self, k):
        """Runde 14: Python vergibt die Objektnummer eines freigegebenen Netzes neu. Alte Merkmale unter derselben Nummer (Bodenkorn, weich, Schattennetz)
        landeten sonst zufaellig auf je Bild neu gebauten Figuren -> Muster und Schatten auf Figuren flimmerten (e_lechfeld 166/186 s)."""
        self._korn.discard(k); self._weich.discard(k)
        sv = self._svao.pop(k, None)
        if sv is not None:
            try: sv.release()
            except Exception: pass
    def mesh(self, geo, instances=None):
        d = geo.data() if isinstance(geo, Geo) else np.asarray(geo, np.float32)
        vbo = self.ctx.buffer(d.tobytes())
        spec = [(vbo, "3f 3f 3f 1f", "p", "n", "c", "e")]
        n = 0
        if instances is not None:
            inst = np.asarray(instances, np.float32); n = len(inst)
            ib = self.ctx.buffer(inst.tobytes()); spec.append((ib, "4f 3f/i", "inst", "tint"))
            vao = self.ctx.vertex_array(self.prog, spec); self._vergiss(id(vao)); self._ib[id(vao)] = (ib, n); self._ivbo[id(vao)] = vbo
            return (vao, n)
        vao = self.ctx.vertex_array(self.prog, spec); self._vergiss(id(vao)); self._vbo[id(vao)] = vbo
        if LOOK and len(d):                                                  # Runde 7: grosse Netze (Gelaende, Plaetze, Daecher ganzer Orte) bekommen Bodenkorn; Figuren und Geraet nicht (das Korn ist ortsfest und wuerde ueber Bewegtes wandern)
            q = np.asarray(d, np.float32).reshape(-1, 10)[:, :2]; a = q.max(0) - q.min(0)
            if max(a) > 60.0: self._korn.add(id(vao))
        return (vao, n)

    def shadow(self, pos=None, meshes=(), dir=(0, 0, -1), fov=150.0, soft=0.05, far=30.0, size=2048):
        """Schattenkarte fuer das Punktlicht R.lights[0] (Innenszenen). VOR begin(cam, innen=True) aufrufen, je Bild oder einmal,
        solange sich Licht und Netze nicht aendern. pos = Ort des Lichts (None = Schatten aus), meshes = Liste von Netzen oder
        (Netz, M) – nur diese werfen Schatten (keine Exemplar-Netze). dir = Hauptrichtung (Vorgabe: nach unten, Deckenlampe),
        fov = Oeffnung in Grad (was ausserhalb liegt, bleibt ohne Schatten), soft = Weichheit (Unschaerferadius in m in 1 m Abstand).
        Ohne innen=True in begin() hat die Karte keine Wirkung; Aussenszenen bleiben unveraendert."""
        if pos is None: self._sh = None; return
        ctx = self.ctx
        if self._shfbo is None or self._shfbo[2] != size:
            if not hasattr(self, "sprog"): self.sprog = ctx.program(vertex_shader=SH_VS, fragment_shader=SH_FS)
            t = ctx.depth_texture((size, size)); t.compare_func = "<="; t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
            self._shfbo = (t, ctx.framebuffer(depth_attachment=t), size)
        t, fb, _ = self._shfbo; pos = np.asarray(pos, float); d = np.asarray(dir, float); d = d / np.linalg.norm(d)
        V = lookat(pos, pos + d, (0, 1, 0) if abs(d[1]) < 0.9 else (0, 0, 1)); P = perspective(fov, 1.0, 0.08, far); VP = P @ V
        fb.use(); fb.clear(depth=1.0); ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND); ctx.disable(moderngl.CULL_FACE)
        self.sprog["VP"].write(VP.T.astype("f4").tobytes())
        for m in meshes:
            mesh, M = m if (isinstance(m, tuple) and len(m) == 2 and isinstance(m[1], np.ndarray)) else (m, None)
            key = id(mesh[0])
            if key not in self._vbo: continue
            if key not in self._svao: self._svao[key] = ctx.vertex_array(self.sprog, [(self._vbo[key], "3f 28x", "p")])
            self.sprog["M"].write((np.eye(4) if M is None else M).T.astype("f4").tobytes()); self._svao[key].render()
        self._sh = (VP, soft / (2.0 * math.tan(math.radians(fov) / 2)))

    def instances(self, mesh, inst):
        """Exemplare eines Netzes neu setzen (hoechstens so viele wie beim Anlegen)."""
        ib, cap = self._ib[id(mesh[0])]; inst = np.asarray(inst, np.float32)[:cap]
        if self._rec is not None: self._rec.append(("i", ib, inst.tobytes() if len(inst) else None)); return (mesh[0], len(inst))
        if len(inst): ib.write(inst.tobytes())
        return (mesh[0], len(inst))

    def lines(self, P, closed=False):
        """Linienzug oder Liste von Linienzuegen -> Linienobjekt (Abschnitte mit Bogenlaenge)."""
        segs = []
        for L in (P if isinstance(P, list) and len(P) and np.ndim(P[0]) == 2 else [P]):
            L = np.asarray(L, np.float32)
            if closed: L = np.concatenate([L, L[:1]])
            if len(L) < 2: continue
            s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))])
            segs.append(np.concatenate([L[:-1], L[1:], s[:-1, None], s[1:, None]], 1))
        d = np.concatenate(segs).astype(np.float32)
        vao = self.ctx.vertex_array(self.lprog, [(self.lquad, "2f", "q"), (self.ctx.buffer(d.tobytes()), "3f 3f 1f 1f/i", "a", "b", "s0", "s1")])
        return (vao, len(d), float(d[:, 7].max()))

    # -----------------------------------------------------------------------------------------------------
    def begin(self, cam, zs=1.0, z0=0.0, fog=None, sky=1.0, innen=False):
        if self.nah and self._sun is not None and not float(innen) and zs == 1.0:
            # Runde 10: erst alles aufzeichnen; end() rechnet daraus die feine Schattenkarte um den Blickpunkt und zeichnet dann wirklich
            self._rec = []; self._recarg = (cam, zs, z0, fog, sky, innen, dict(self.env), list(self.lights)); self.cam, self.zs, self.z0 = cam, zs, z0; return
        self._rec = None; self._begin(cam, zs, z0, fog, sky, innen)

    def _begin(self, cam, zs=1.0, z0=0.0, fog=None, sky=1.0, innen=False):
        """innen: False/0 = Licht wie bisher. True oder 0..1 = Innenlicht (weicher Abfall, Randlicht, Schatten des Lichts
        R.lights[0], wenn vorher shadow() aufgerufen wurde); Zwischenwerte blenden ueber."""
        ctx = self.ctx; self.cam, self.zs, self.z0 = cam, zs, z0
        n_ = max(1, len(DRUCK))                                                # Runde 12: Drucktextur (alle angemeldeten Druckbilder als Lagen, mit Mipmaps)
        if getattr(self, "_dn", -1) != n_:
            if getattr(self, "_dtex", None) is not None: self._dtex.release()
            data = b"".join(DRUCK) if DRUCK else bytes(DLAGE * DLAGE * 4)
            t = ctx.texture_array((DLAGE, DLAGE, n_), 4, data); t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
            try: t.anisotropy = 8.0
            except Exception: pass
            self._dtex, self._dn = t, n_
        self._dtex.use(8); self.prog["dtex"].value = 8
        # Gleitender Ursprung (automatisch): Nahsichten weit weg vom Kartenursprung (z. B. Poessneck, 24 km) zittern sonst, weil sich in
        # float32 grosse Zahlen aufheben (Fenster/Wand, Haarkappe/Kopf kaempfen von Bild zu Bild). Kamera und Netze werden in float64
        # um das gerundete Kameraziel verschoben; Linien und der Schnitt um die Sichtlinie (hide) rechnen weiter mit Weltorten.
        self._auto = None; VPm = cam.VP; eye = np.asarray(cam.eye, float); Tp = np.eye(4); tg = np.asarray(cam.target, float)
        if self.auto_ursprung and cam.dist < 3000.0 and (math.hypot(tg[0], tg[1]) > 1500.0 or (zs == 1.0 and abs(tg[2]) > 500.0)):
            off = np.round(np.array([tg[0], tg[1], tg[2] if zs == 1.0 else 0.0])); Tp[:3, 3] = off
            self._auto = np.eye(4); self._auto[:3, 3] = -off; VPm = cam.VP @ Tp; eye = eye - off
        inn = float(innen); self.prog["inn"].value = inn; sa = float(getattr(self, "sh_aus", 0.0)) if inn == 0 else 0.0; self.prog["shAus"].value = sa; self.prog["shAmb"].value = float(getattr(self, "sh_amb", 0.0)) if sa > 0 else 0.0   # Runde 16: sh_aus > 0 = Schatten des Lichts 0 ohne Innenlicht
        if (inn > 0 or sa > 0) and self._sh is not None:
            self.prog["shVP"].write((self._sh[0] @ Tp).T.astype("f4").tobytes()); self.prog["shSoft"].value = self._sh[1]; self.prog["shOn"].value = 1.0; self._shfbo[0].use(5)
        else: self.prog["shOn"].value = 0.0
        if self._sun is not None and inn == 0:
            # Die Schattenkarte folgt der Sonne in JEDEM Bild: frueher blieb sie stehen, bis die Szene sie (erst nach 1,5 Grad) neu rechnen liess -
            # das Licht wanderte stetig, die Schatten sprangen alle paar Sekunden ein Stueck weiter.
            sa = getattr(self, "_sunarg", None); sdn = np.asarray(self.env["sunDir"], float); sdn = sdn / max(np.linalg.norm(sdn), 1e-9)
            if sa is not None and float(sdn @ sa[6]) < 0.9999985 and sdn[2] > -0.2: self.sonne(*sa[:6])          # > 0,1 Grad: bei 30 m hohem Schattenwerfer 5 cm, nicht sichtbar
            self.prog["sunVP"].write((self._sun[0] @ Tp).T.astype("f4").tobytes()); self.prog["sunSoft"].value = self._sun[1]
            self.prog["sunNb"].value = self._sun[2]; self.prog["sunSh"].value = self._sun[3]; self._sunfbo[0].use(6)
        else: self.prog["sunSh"].value = 0.0
        self.ms.use(); self.ms.clear(0, 0, 0, 1)
        ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.CULL_FACE); ctx.disable(moderngl.BLEND)
        e = self.env
        self.ms.depth_mask = False
        self.sky["iVP"].write(np.linalg.inv(cam.VP).T.astype("f4").tobytes()); self.sky["eye"].value = tuple(cam.eye)
        gl = e.get("glut"); gl = (0.0 if (e["stars"] > 0.02 or not LOOK) else float(np.clip((max(e["sunCol"]) - 0.50) * 1.6, 0.0, 1.0))) if gl is None else gl; self._glut = gl
        sdn = np.asarray(e["sunDir"], float); sdn = sdn / np.linalg.norm(sdn); self.sky["sunDir"].value = tuple(sdn); self.sky["sunCol"].value = tuple(e["sunCol"]); self.sky["glut"].value = gl
        tag = e["stars"] < 0.02 and max(e["zenith"]) > 0.25; gr = float(np.clip(1.0 - (max(e["sunCol"]) - 0.42) / 0.45, 0.0, 1.0))                # bedeckt, wenn die Sonne schwach ist (Regen, Dunst)
        self.sky["wolk"].value = (float(e.get("wolken", (0.42 + 0.50 * gr) if tag else 0.0))) if LOOK else 0.0; self.sky["wgrau"].value = float(e.get("wgrau", gr)); self.sky["wind"].value = tuple(e.get("wind", (0.0, 0.0)))
        self.sky["fogCol"].value = e["fogCol"]; self.sky["zenith"].value = e["zenith"]; self.sky["stars"].value = e["stars"]; self.sky["amount"].value = sky
        self.skyvao.render()
        self.ms.depth_mask = True
        p = self.prog
        p["VP"].write(VPm.T.astype("f4").tobytes()); p["eye"].value = tuple(eye)
        sd = np.asarray(e["sunDir"], float); sd /= np.linalg.norm(sd)
        p["sunDir"].value = tuple(sd); p["sunCol"].value = e["sunCol"]; p["skyCol"].value = e["skyCol"]; p["gndCol"].value = e["gndCol"]
        p["fogCol"].value = e["fogCol"]; p["fogD"].value = fog if fog is not None else 0.9 / max(cam.dist * 14, 600.0)
        p["zs"].value = zs; p["z0"].value = z0; p["glut"].value = self._glut; p["look"].value = 1.0 if LOOK else 0.0; p["urs"].value = (float(Tp[0, 3]), float(Tp[1, 3]))
        L = (self.lights + [((0, 0, 0), 1.0, (0, 0, 0))] * 4)[:4]
        p["pl"].write(np.array([[l[0][0] - Tp[0, 3], l[0][1] - Tp[1, 3], l[0][2] - Tp[2, 3], l[1]] for l in L], "f4").tobytes()); p["plc"].write(np.array([l[2] for l in L], "f4").tobytes())
        lp = self.lprog
        lp["VP"].write(cam.VP.T.astype("f4").tobytes()); lp["res"].value = (self.w, self.h); lp["fscale"].value = float(cam.P[1, 1]); lp["zs"].value = zs; lp["z0"].value = z0

    def draw(self, mesh, M=None, alpha=1.0, emis=1.0, lit=1.0, tint=(0, 0, 0, 0), zs=None, depth_write=True, glow=(0, 0, 0), count=None, depth_only=False, wasser=None):
        if self._rec is not None:
            self._rec.append(("d", mesh, None if M is None else np.array(M, float), dict(alpha=alpha, emis=emis, lit=lit, tint=tint, zs=zs, depth_write=depth_write, glow=glow, count=count, depth_only=depth_only, wasser=wasser),
                              (self.korn, getattr(self, "stein", 0.0), self.hide, list(getattr(self, "tiles", [])), self.zs))); return
        self._draw(mesh, M, alpha, emis, lit, tint, zs, depth_write, glow, count, depth_only, wasser)

    def _draw(self, mesh, M=None, alpha=1.0, emis=1.0, lit=1.0, tint=(0, 0, 0, 0), zs=None, depth_write=True, glow=(0, 0, 0), count=None, depth_only=False, wasser=None):
        vao, n = mesh; p = self.prog; ctx = self.ctx; Au = getattr(self, "_auto", None)
        if Au is not None: M = Au if M is None else Au @ np.asarray(M, float)
        p["M"].write((np.eye(4) if M is None else M).T.astype("f4").tobytes())
        p["alpha"].value = alpha; p["emis"].value = emis; p["lit"].value = lit; p["flat_tint"].value = tuple(tint); p["addc"].value = tuple(glow)
        p["weich"].value = 1.0 if id(vao) in self._weich else 0.0
        p["wass"].value = 0.0 if wasser is None else 1.0; p["wzeit"].value = 0.0 if wasser is None else float(wasser); p["wzen"].value = tuple(float(v) for v in self.env.get("zenith", (0.3, 0.5, 0.8)))
        p["korn"].value = self.korn if (id(vao) in self._korn and self.zs == 1.0) else 0.0
        p["stein"].value = getattr(self, "stein", 0.0); p["instanced"].value = n > 0; p["hideA"].value = tuple(self.cam.eye); p["hideB"].value = tuple(self.cam.target); p["hideR"].value = self.hide; p["zs"].value = self.zs if zs is None else zs
        if depth_only:                                                       # nur Tiefe schreiben (Farbe bleibt): Vorlauf fuer einschichtige Transparenz
            ctx.enable(moderngl.BLEND); ctx.blend_func = (moderngl.ZERO, moderngl.ONE, moderngl.ZERO, moderngl.ONE); self.ms.depth_mask = True
        elif alpha < 0.999:
            ctx.enable(moderngl.BLEND); ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA, moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA)
            self.ms.depth_mask = False
        else:
            ctx.disable(moderngl.BLEND); self.ms.depth_mask = depth_write
        M0 = np.eye(4) if M is None else M
        for Tm in [None] + list(getattr(self, "tiles", [])):                 # tiles: Wiederholungen (z. B. Grenze ohne Ende)
            if Tm is not None: p["M"].write(((Tm @ M0) if Au is None else (Au @ Tm @ np.linalg.inv(Au) @ M0)).T.astype("f4").tobytes())
            if n > 0: vao.render(instances=n)
            elif count is not None:
                if count > 0: vao.render(vertices=int(count))
            else: vao.render()
        self.ms.depth_mask = True

    def line(self, ln, col, width=2.0, alpha=1.0, emis=1.0, meters=False, to=1.0, frm=0.0, dash=0.0, lift=0.0, depth=True, add=False, vor=None):
        if self._rec is not None:
            self._rec.append(("l", ln, dict(col=col, width=width, alpha=alpha, emis=emis, meters=meters, to=to, frm=frm, dash=dash, lift=lift, depth=depth, add=add, vor=vor), list(getattr(self, "tiles", [])))); return
        self._line(ln, col, width, alpha, emis, meters, to, frm, dash, lift, depth, add, vor)

    def _line(self, ln, col, width=2.0, alpha=1.0, emis=1.0, meters=False, to=1.0, frm=0.0, dash=0.0, lift=0.0, depth=True, add=False, vor=None):
        vao, n, total = ln; lp = self.lprog; ctx = self.ctx
        if alpha <= 0.002 or to <= frm: return
        lp["col"].value = tuple(c / 255 for c in col) if max(col) > 1.5 else tuple(col)
        lp["width"].value = width * (1 if meters else QS); lp["meters"].value = meters; lp["alpha"].value = alpha; lp["emis"].value = emis
        lp["s_to"].value = total * to + 1e-3; lp["s_from"].value = total * frm - 1e-3; lp["dash"].value = dash; lp["lift"].value = lift
        ctx.enable(moderngl.BLEND)
        ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE, moderngl.ONE, moderngl.ONE) if add else (moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA, moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA)
        # depth="vorn": Tiefenpruefung an, aber die Linie liegt VORN Prozent ihrer Entfernung naeher an der Kamera. Der Boden, auf dem sie liegt,
        # verschluckt sie dann nicht (kein Flimmern), aber alles, was deutlich davor steht (Turm, Mast, Baum, Haus), verdeckt sie raeumlich richtig.
        # vor: Anteil; klein (1,2 %) in Nahszenen, gross (50 %) in Landschaften – dort verdecken nur Dinge nahe der Kamera, kein ferner Hoehenzug.
        vo = VORN if vor is None else vor; c = self.cam; lp["zvor"].value = (2 * c.far * c.near / (c.far - c.near)) * vo / (1 - vo) if depth == "vorn" else 0.0
        if depth: ctx.enable(moderngl.DEPTH_TEST)
        else: ctx.disable(moderngl.DEPTH_TEST)
        self.ms.depth_mask = False
        vao.render(instances=n)
        if getattr(self, "tiles", None) and to >= 1.0 and frm <= 0.0:
            for Tm in self.tiles: lp["VP"].write((self.cam.VP @ Tm).T.astype("f4").tobytes()); vao.render(instances=n)
            lp["VP"].write(self.cam.VP.T.astype("f4").tobytes())
        self.ms.depth_mask = True; ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND)

    def _nah_karte(self, rec, cam, env):
        """Runde 10: feine Sonnenschattenkarte um den Blickpunkt aus allen undurchsichtigen Zeichenbefehlen dieses Bilds (auch Exemplar-Mengen).
        Die grobe Karte (sonne) bleibt fuer die Ferne; im Shader wird am Rand der feinen Karte weich ueberblendet."""
        ctx = self.ctx; size = 4096
        if self._nahfbo is None:
            if not hasattr(self, "sprog"): self.sprog = ctx.program(vertex_shader=SH_VS, fragment_shader=SH_FS)
            self.siprog = ctx.program(vertex_shader=SHI_VS, fragment_shader=SH_FS)
            t = ctx.depth_texture((size, size)); t.compare_func = "<="; t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
            self._nahfbo = (t, ctx.framebuffer(depth_attachment=t))
        r = float(np.clip(cam.dist * 0.8, 7.0, 170.0)); r = 2.0 ** (math.ceil(math.log2(r) * 4.0) / 4.0)          # Groesse in Stufen (sonst wandert das Raster mit jeder Zoomaenderung)
        d = np.asarray(env["sunDir"], float); d = d / np.linalg.norm(d)
        if d[2] < 0.05: return None
        c = _einrasten(np.asarray(cam.target, float), d, 2.0 * r / size)
        V = lookat(c + d * r * 4, c, (0, 0, 1) if abs(d[2]) < 0.98 else (0, 1, 0)); P = np.eye(4); n_, f_ = r * 1.5, r * 6.5
        P[0, 0] = P[1, 1] = 1 / r; P[2, 2] = -2 / (f_ - n_); P[2, 3] = -(f_ + n_) / (f_ - n_); VP = P @ V
        t, fb = self._nahfbo; fb.use(); fb.clear(depth=1.0); ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND); ctx.disable(moderngl.CULL_FACE)
        sp, si = self.sprog, self.siprog; sp["VP"].write(VP.T.astype("f4").tobytes()); si["VP"].write(VP.T.astype("f4").tobytes())
        for op in rec:
            if op[0] == "i":
                if op[2] is not None: op[1].write(op[2])
                continue
            if op[0] != "d": continue
            _, mesh, M, kw, st = op
            if kw["alpha"] < 0.999 or kw["depth_only"] or not kw["depth_write"] or kw["lit"] < 0.5 or kw["wasser"] is not None or kw["count"] is not None or st[4] != 1.0: continue
            vao, n = mesh; key = id(vao)
            if key in self._weich: continue
            Mw = (np.eye(4) if M is None else M).T.astype("f4").tobytes()
            if n > 0:
                if key not in self._ivbo: continue
                iv = self._isvao.get(key)
                if iv is None or iv[0] is not self._ivbo[key] or iv[1] is not self._ib[key][0]:          # Objektnummer neu vergeben (Netz ersetzt) -> neu binden
                    if iv is not None: iv[2].release()
                    iv = self._isvao[key] = (self._ivbo[key], self._ib[key][0], ctx.vertex_array(si, [(self._ivbo[key], "3f 28x", "p"), (self._ib[key][0], "4f 12x/i", "inst")]))
                si["M"].write(Mw); iv[2].render(instances=n)
            else:
                if key not in self._vbo: continue
                if key not in self._svao: self._svao[key] = ctx.vertex_array(sp, [(self._vbo[key], "3f 28x", "p")])
                sp["M"].write(Mw); self._svao[key].render()
        soft = 0.035 + r * 0.0016
        return (VP, soft / (2 * r), max(0.015, 2.0 * 2 * r / size))

    def end(self, overlay=None, bloom=1.0, thr=0.75, vig=0.55, fade=1.0):
        ctx = self.ctx
        if self._rec is not None:
            rec, self._rec = self._rec, None; cam, zs, z0, fog, sky, innen, env, lights = self._recarg
            env0, lights0 = self.env, self.lights; self.env, self.lights = env, lights
            nk = self._nah_karte(rec, cam, env)
            self._begin(cam, zs, z0, fog, sky, innen)
            if nk is not None:
                Tp = np.eye(4)
                if self._auto is not None: Tp[:3, 3] = -self._auto[:3, 3]
                self.prog["nahVP"].write((nk[0] @ Tp).T.astype("f4").tobytes()); self.prog["nahSoft"].value = nk[1]; self.prog["nahNb"].value = nk[2]; self.prog["nahOn"].value = 1.0; self._nahfbo[0].use(7)
            k0 = (self.korn, getattr(self, "stein", 0.0), self.hide, getattr(self, "tiles", None))
            for op in rec:
                if op[0] == "i":
                    if op[2] is not None: op[1].write(op[2])
                elif op[0] == "d":
                    _, mesh, M, kw, st = op; self.korn, self.stein, self.hide, self.tiles, self.zs = st[0], st[1], st[2], st[3], st[4]; self._draw(mesh, M, **kw)
                else:
                    _, ln, kw, tl = op; self.tiles = tl; self._line(ln, **kw)
            self.korn, self.stein, self.hide = k0[0], k0[1], k0[2]; self.zs = zs
            if k0[3] is None:
                if hasattr(self, "tiles"): del self.tiles
            else: self.tiles = k0[3]
            self.prog["nahOn"].value = 0.0; self.env, self.lights = env0, lights0
        ctx.copy_framebuffer(self.hdr, self.ms)
        ctx.disable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND)
        if QUAL > 0.5 and DOF > 0.0 and getattr(self, "cam", None) is not None and getattr(self, "dof", 1.0) > 0.0:
            c = self.cam; fok = float(np.linalg.norm(np.asarray(c.eye, float) - np.asarray(c.target, float)))
            ap = DOF * float(getattr(self, "dof", 1.0)) * 4.0 * QS * float(np.clip(8.0 / max(fok, 1e-3), 0.0, 1.0))     # nah stark, Totalen (Ziel > 60 m) kaum
            if ap > 0.3:
                if not hasattr(self, "p_dof"):
                    self.p_dof = self.ctx.program(vertex_shader=POST_VS, fragment_shader=DOF_FS); self.v_dof = ctx.vertex_array(self.p_dof, [(self._quad, "2f", "q")])
                    self.dof_t = ctx.texture((self.w, self.h), 4, dtype="f2"); self.dof_t.filter = (moderngl.LINEAR, moderngl.LINEAR); self.dof_t.repeat_x = self.dof_t.repeat_y = False; self.dof_f = ctx.framebuffer(self.dof_t)
                pd = self.p_dof; self.dof_f.use(); self.hdr_t.use(0); self.dep_t.use(1); pd["tex"].value = 0; pd["dep"].value = 1
                pd["nf"].value = (c.near, c.far); pd["px"].value = (1.0 / self.w, 1.0 / self.h); pd["fok"].value = fok; pd["ap"].value = ap; pd["cmax"].value = 7.0 * QS
                self.v_dof.render(); ctx.copy_framebuffer(self.hdr_t, self.dof_f)                  # Ergebnis zurueck in den Bildpuffer (Tiefe bleibt fuer die Umgebungsverdeckung)
        (t0, f0), (t1, f1), (t2, f2), (t3, f3) = self.b
        aos = AO * float(getattr(self, "ao_k", 1.0)) if getattr(self, "cam", None) is not None else 0.0
        if aos > 0.0:
            if not hasattr(self, "v_ao"): self.v_ao = ctx.vertex_array(self.p_ao, [(self._quad, "2f", "q")])
            c = self.cam; pa = self.p_ao; self.ao_f[0].use(); self.dep_t.use(0); pa["dep"].value = 0; pa["nf"].value = (c.near, c.far); pa["pk"].value = (float(c.P[0, 0]), float(c.P[1, 1])); pa["px"].value = (1.0 / self.w, 1.0 / self.h); pa["rad"].value = float(getattr(self, "ao_rad", 0.9))      # Runde 7e: Szenen mit Grossaufnahmen koennen den Radius verkleinern (sonst dunkler Hof um Haende)
            self.v_ao.render(); self.p_blur["tex"].value = 0
            sk = AO_SSAA_SKAL                                                                                # Runde 17 (Nutzer: Uniformen/Haare flimmern von hinten, p 6:31–6:46): bei SSAA=2 war die Glaettung nur halb so breit (Bildpunkte
            self.ao_f[1].use(); self.ao_t[0].use(0); self.p_blur["dir"].value = (1.3 * sk / self.w, 0); self.v_blur.render()   # der INTERNEN Groesse) -> das feste Abtastmuster zeichnete Hoehenringe auf runde Ruecken/Aermel, die mit der Kamera wanderten.
            self.ao_f[0].use(); self.ao_t[1].use(0); self.p_blur["dir"].value = (0, 1.3 * sk / self.h); self.v_blur.render()   # Jetzt in AUSGABE-Bildpunkten (wie bei SSAA=1, wo es ruhig war); AO_SSAA_SKAL=1 = wie vorher.
            for k_ in range(int(getattr(self, "ao_weich", AO_WEICH))):                                   # Runde 9: Szenen mit Grossaufnahmen glatter Flaechen (Kopf im Kerzenlicht) glaetten das Abtastrauschen staerker – sonst Sprenkel, die mit der Kamera wandern (Flackern); Vorgabe 0 = unveraendert
                self.ao_f[1].use(); self.ao_t[0].use(0); self.p_blur["dir"].value = (2.6 * sk * (k_ + 1) / self.w, 0); self.v_blur.render()
                self.ao_f[0].use(); self.ao_t[1].use(0); self.p_blur["dir"].value = (0, 2.6 * sk * (k_ + 1) / self.h); self.v_blur.render()
        f0.use(); self.hdr_t.use(0); self.p_bright["tex"].value = 0; self.p_bright["thr"].value = thr; self.v_bright.render()
        def blur(src, tmp_f, tmp_t, dst_f, size, k=1.0):
            self.p_blur["tex"].value = 0
            tmp_f.use(); src.use(0); self.p_blur["dir"].value = (k / size[0], 0); self.v_blur.render()
            dst_f.use(); tmp_t.use(0); self.p_blur["dir"].value = (0, k / size[1]); self.v_blur.render()
        blur(t0, f1, t1, f0, t0.size); blur(t0, f1, t1, f0, t0.size, 2.0)
        f2.use(); t0.use(0); self.p_bright["thr"].value = 1e-6; self.v_bright.render()      # Verkleinern ebenfalls ueber den ganzen 4x4-Block (ohne Schwelle)
        blur(t2, f3, t3, f2, t2.size); blur(t2, f3, t3, f2, t2.size, 2.0)
        if overlay is None: self.over.write(bytes(self.w * self.h * 4))
        else:
            a = np.asarray(overlay, np.uint8)
            pm = a.astype(np.uint16); pm[..., :3] = pm[..., :3] * pm[..., 3:4] // 255
            self.over.write(pm.astype(np.uint8).tobytes())
        self.out.use(); self.hdr_t.use(0); t0.use(1); t2.use(2); self.over.use(3)
        pf = self.p_final; pf["tex"].value = 0; pf["b1"].value = 1; pf["b2"].value = 2; pf["over"].value = 3
        self.ao_t[0].use(4); pf["aot"].value = 4; pf["aos"].value = aos; pf["bloom"].value = bloom; pf["vig"].value = vig; pf["fade"].value = fade; pf["grade"].value = (1.0 if LOOK else 0.0) * getattr(self, "grade", 1.0)
        self.v_final.render()
        raw = self.out.read(components=3)
        return np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3)[::-1]

# ---------------------------------------------------------------------------------------------------------
# Schriftebene: logische Koordinaten 1920x1080
HINWEISE = False   # Hinweiszeilen unten links (Overlay.note); Wortlaut gesammelt in quellen/hinweise-videobeschreibung.md

class Overlay:
    def __init__(self, cam=None):
        self.im = Image.new("RGBA", (W * QS, H * QS), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im); self.cam = cam; self.used = False

    def _layer(self):
        return Image.new("RGBA", self.im.size, (0, 0, 0, 0))

    def text(self, xy, s, fnt="Inter-Bold.otf", size=30, fill=TEXT, alpha=1.0, anchor="l", spacing=0.0, shadow=True):
        if alpha <= 0.004 or not s: return (0, 0, 0, 0)
        f = font(fnt, size); x, y = xy[0] * QS, xy[1] * QS; sp = spacing * QS
        wd = sum(f.getlength(ch) for ch in s) + sp * (len(s) - 1) if sp else f.getlength(s)
        if anchor == "m": x -= wd / 2
        elif anchor == "r": x -= wd
        lay = self._layer(); d = ImageDraw.Draw(lay)
        def put(dx, dy, col):
            if sp:
                cx = x
                for ch in s:
                    d.text((cx + dx, y + dy), ch, font=f, fill=col); cx += f.getlength(ch) + sp
            else: d.text((x + dx, y + dy), s, font=f, fill=col)
        if shadow: put(0, 2 * QS, (4, 7, 14, int(200 * alpha)))
        put(0, 0, (*fill, int(255 * alpha)))
        self.im.alpha_composite(lay); self.used = True
        asc = f.getbbox("H")
        return (x / QS, (y + asc[1]) / QS, (x + wd) / QS, (y + asc[3]) / QS)

    def plate(self, box, alpha=1.0, fill=(10, 15, 25), border=(52, 66, 90), radius=6):
        if alpha <= 0.004: return
        lay = self._layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([v * QS for v in box], radius * QS, fill=(*fill, int(225 * alpha)), outline=(*border, int(255 * alpha)), width=max(1, QS))
        self.im.alpha_composite(lay); self.used = True

    def line(self, pts, fill=TEXT, width=2.0, alpha=1.0):
        if alpha <= 0.004: return
        lay = self._layer(); d = ImageDraw.Draw(lay)
        d.line([(x * QS, y * QS) for x, y in pts], fill=(*fill, int(255 * alpha)), width=max(1, int(round(width * QS))))
        self.im.alpha_composite(lay); self.used = True

    def dot(self, xy, r, fill=TEXT, alpha=1.0, outline=None):
        if alpha <= 0.004: return
        lay = self._layer(); d = ImageDraw.Draw(lay); x, y = xy[0] * QS, xy[1] * QS; r *= QS
        d.ellipse((x - r, y - r, x + r, y + r), fill=(*fill, int(255 * alpha)), outline=None if outline is None else (*outline, int(255 * alpha)), width=max(1, QS * 2))
        self.im.alpha_composite(lay); self.used = True

    def tag(self, p3, s, alpha=1.0, dx=70, dy=-60, size=26, fill=TEXT, sub=None, fnt="Inter-Bold.otf", spacing=1.5, dot=True):
        """Beschriftung an einem Weltpunkt: Punkt, Fuehrungslinie, Text (und kleine zweite Zeile)."""
        if alpha <= 0.004: return
        q = self.cam.px(p3)
        if q is None: return
        x, y = q[0], q[1]; tx, ty = x + dx, y + dy
        self.line([(x, y), (tx, ty), (tx + (14 if dx >= 0 else -14), ty)], fill, 1.6, alpha * 0.8)
        if dot: self.dot((x, y), 4.5, fill, alpha)
        anchor = "l" if dx >= 0 else "r"; ox = tx + (22 if dx >= 0 else -22)
        self.text((ox, ty - size * 0.62), s, fnt, size, fill, alpha, anchor, spacing)
        if sub: self.text((ox, ty + size * 0.55), sub, "Inter-Medium.otf", size * 0.66, TEXT_DIM, alpha, anchor, 0.5)

    _pics = {}
    def picture(self, name, t, t0, t1, where="r", width=700, y=170, caption=None, credit=None):
        """Bild aus bilder/ einblenden (gleitet herein, langsamer Zoom). where: 'r' rechts, 'l' links, 'c' Mitte."""
        a = pulse(t, t0, t1, 0.45, 0.45)
        if a <= 0: return
        if name not in Overlay._pics:
            Overlay._pics[name] = Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bilder", name + ".png")).convert("RGB")
        im = Overlay._pics[name]; w = width; h = int(round(w * im.size[1] / im.size[0]))
        sl = (1 - a) ** 2 * 60
        x0 = {"r": W - 96 - w + sl, "l": 96 - sl, "c": (W - w) / 2}[where]; y0 = y + (sl if where == "c" else 0)
        z = 1.0 - 0.07 * min(1.0, max(0.0, (t - t0) / max(t1 - t0, 0.1))); cw, ch = im.size[0] * z, im.size[1] * z
        cx, cy = (im.size[0] - cw) / 2, (im.size[1] - ch) / 2
        sm = im.resize((w * QS, h * QS), Image.LANCZOS, box=(cx, cy, cx + cw, cy + ch)).convert("RGBA")
        mask = Image.new("L", sm.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, sm.size[0] - 1, sm.size[1] - 1), 8 * QS, fill=int(255 * a))
        sm.putalpha(mask)
        lay = self._layer(); d = ImageDraw.Draw(lay); m = 6 * QS; X0, Y0 = int(x0 * QS), int(y0 * QS)
        d.rounded_rectangle((X0 - m - 6 * QS, Y0 - m + 10 * QS, X0 + sm.size[0] + m + 6 * QS, Y0 + sm.size[1] + m + 18 * QS), 14 * QS, fill=(2, 4, 9, int(120 * a)))
        d.rounded_rectangle((X0 - m, Y0 - m, X0 + sm.size[0] + m, Y0 + sm.size[1] + m), 12 * QS, fill=(8, 12, 22, int(245 * a)), outline=(120, 140, 175, int(255 * a)), width=max(1, QS * 2))
        lay.alpha_composite(sm, (X0, Y0)); self.im.alpha_composite(lay); self.used = True
        if caption: self.text((x0, y0 + h + 22), caption, "Inter-Bold.otf", 24, TEXT, a, "l", 2.5)
        if credit: self.text((x0 + w, y0 + h + (26 if not caption else 58)), credit, "Inter-Medium.otf", 14, TEXT_DIM, a * 0.9, "r", 0.5)

    def note(self, s, alpha=1.0):
        if not HINWEISE: return                                             # Rueckmeldung 7, Block 5: Hinweiszeilen unten links ueberall aus (stehen in der Videobeschreibung)
        """Kleine Quellen-/Modellzeile unten links."""
        self.text((40, H - 48), s, "Inter-Medium.otf", 20, TEXT, alpha * 0.55, "l", 0.3, shadow=True)

# ---------------------------------------------------------------------------------------------------------
def ausgabe(a):
    """Bild fuer die Ausgabe: bei SSAA > 1 mit Dreiecksfilter (ueber 2x2 hinaus) verkleinern – weniger Treppen und kein Kantenflimmern."""
    a = np.ascontiguousarray(a)
    if SSAA == 1: return a
    return np.asarray(Image.fromarray(a).resize((W * OS, H * OS), Image.BILINEAR))

TSUB = os.environ.get("TSUB", "1")               # Qualitaet: Zwischenbilder je Bild (Bewegungsunschaerfe); 1 = aus, "auto" = nur bei Bewegung
TSHUT = float(os.environ.get("TSHUT", "0.5"))     # Verschluss als Anteil der Bilddauer (0,5 = 180 Grad wie bei Filmkameras)
_vor = {}                                          # "auto": Kleinbild des vorigen Ausgabebilds (Zeit, Grauwerte 160x90)

def _klein(a):
    return np.asarray(Image.fromarray(a).convert("L").resize((160, 90), Image.BOX), np.float32)

def bild(scene, t):
    """Ein Ausgabebild zur Zeit t (Szenenzeit). TSUB = n > 1: Mittel aus n Zwischenbildern im Verschluss um t. TSUB = auto: Mitte immer,
    dazu zwei Zwischenbilder (-1/6, +1/6 Bild) nur, wenn sich das Bild gegenueber dem vorigen deutlich bewegt (mittlere Differenz
    160x90 > 2,5); ihr Anteil waechst stetig mit der Bewegung (kein Sprung). Schnelle Fahrten verwischen leicht statt zu ruckeln,
    duenne Dinge (Baeume, Pfaehle, Reihen) springen nicht mehr von Bild zu Bild. Ruhige Bilder kosten nichts extra."""
    clip = lambda x: max(0.0, min(x, scene.DUR - 1e-4))
    if TSUB == "auto":                                     # Gewicht aus der Bewegung der beiden vorigen Bilder (ein Bild Verzug, dafuer Aufrufe immer in Zeitfolge t-o, t, t+o)
        v = _vor.get(id(scene)); w = 0.0
        if v is not None and abs(v[0] + 1.0 / FPS - t) < 1e-6: w = v[2]
        o = TSHUT / 3.0 / FPS; sa = ausgabe(scene.frame(clip(t - o))).astype(np.float32) if w > 0.0 else None
        c = ausgabe(scene.frame(clip(t))); kc = _klein(c)
        wn = 0.0 if v is None or abs(v[0] + 1.0 / FPS - t) > 1e-6 else float(np.clip((np.abs(kc - v[1]).mean() - 2.5) / 4.0, 0.0, 1.0))
        _vor[id(scene)] = (t, kc, wn)
        if w <= 0.0: return c
        s_ = sa + ausgabe(scene.frame(clip(t + o))).astype(np.float32)
        return np.ascontiguousarray((c.astype(np.float32) * (1.0 - 2.0 * w / 3.0) + s_ * (w / 3.0) + 0.5).clip(0, 255).astype(np.uint8))
    n = int(TSUB)
    if n <= 1: return ausgabe(scene.frame(t))
    acc = None
    for k in range(n):
        a = ausgabe(scene.frame(clip(t + ((k + 0.5) / n - 0.5) * TSHUT / FPS))).astype(np.float32)
        acc = a if acc is None else acc + a
    return np.ascontiguousarray((acc / n + 0.5).clip(0, 255).astype(np.uint8))

def run(scene):
    """scene: Objekt mit name, DUR, out und frame(t) -> RGB-Feld. Aufruf: still OUT t | sheet OUT t1 t2 ... | video [t0 t1]"""
    mode = sys.argv[1] if len(sys.argv) > 1 else "video"
    if mode == "still":
        Image.fromarray(bild(scene, float(sys.argv[3]))).save(sys.argv[2], quality=93); return
    if mode == "sheet":
        ts = [float(x) for x in sys.argv[3:]]; cols = min(4, len(ts)); rows = -(-len(ts) // cols); tw = 1920 // cols if cols > 2 else 960; th = tw * 9 // 16
        sheet = Image.new("RGB", (tw * cols, th * rows))
        for i, t in enumerate(ts):
            im = Image.fromarray(bild(scene, t)).resize((tw, th), Image.LANCZOS)
            ImageDraw.Draw(im).text((8, 6), f"{t:.2f}", fill=(255, 255, 0))
            sheet.paste(im, (i % cols * tw, i // cols * th))
        sheet.save(sys.argv[2], quality=90); return
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else scene.DUR
    out = os.path.join(os.environ.get("OUTDIR", os.path.join(ROOT, "ausgabe")), scene.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * OS}x{H * OS}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-crf", os.environ.get("CRF", "16"), "-preset", os.environ.get("PRESET", "medium"), "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    i0, i1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    if TSUB == "auto" and i0 > 1: bild(scene, (i0 - 2) / FPS); bild(scene, (i0 - 1) / FPS)          # Vorlauf: Bewegungsgewicht am Stueckanfang wie im durchgehenden Lauf (keine Naht zwischen Stuecken)
    for i in range(i0, i1):
        p.stdin.write(bild(scene, i / FPS).tobytes())
        if (i - i0) % 150 == 0: print(f"  Bild {i - i0}/{i1 - i0}  {time.time() - st:.0f} s", flush=True)
    p.stdin.close()
    if p.wait() != 0: sys.exit("ffmpeg fehlgeschlagen")
    print(f"fertig {out}, {i1 - i0} Bilder, {time.time() - st:.0f} s")
