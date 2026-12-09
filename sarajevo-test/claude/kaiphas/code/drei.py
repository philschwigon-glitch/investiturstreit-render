"""3D-Baustein fuer "Ballonflucht 1979": echtes OpenGL (Mesa llvmpipe, ohne Grafikkarte) ueber moderngl.

Einheiten: Meter. x Ost, y Nord, z oben. Ursprung: Startplatz vom September (siehe prep.py).
Ein Bild entsteht in drei Schritten: Szene in einen Gleitkomma-Puffer (4x MSAA), Leuchten (Bloom) und
Tonwert im Grafikspeicher, darueber eine Pillow-Ebene fuer Schrift (Inter), die an 3D-Punkten haengen kann.
"""
import statistics
import math, os, subprocess, sys, time
import numpy as np
import moderngl
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
QS = int(os.environ.get("SCALE", "1"))            # 2 = 3840x2160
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

    def tiefe(self, near, far):
        """Feste Nah- und Ferngrenze setzen (nicht vom Abstand zum Ziel abhaengig – sonst wandert das Tiefenflimmern mit der Fahrt)."""
        self.near, self.far = near, far; self.P = perspective(self.fov, W / H, near, far); self.VP = self.P @ self.V; return self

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
class Geo:
    def __init__(self):
        self.p, self.n, self.c, self.e = [], [], [], []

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
        if c.ndim == 2: c = np.concatenate([c, c], 0)
        e = np.asarray(emi, np.float32)
        if e.ndim == 1: e = np.concatenate([e, e], 0)
        return self.tris(T, c, e)

    def box(self, c0, c1, col, emi=0.0):
        x0, y0, z0 = c0; x1, y1, z1 = c1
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
# Gemeinsame Atmosphaere (Himmel ohne Wolken; dieselbe Funktion faerbt den Dunst, damit Ferne und Himmel ineinander uebergehen)
ATMO = """
uniform vec3 sunDir; uniform vec3 sunCol; uniform vec3 zenith; uniform vec3 fogCol; uniform vec3 hazeCol; uniform float hazeAmt;
vec3 atmo(vec3 d){
  float h = clamp(d.z, 0.0, 1.0);
  vec3 c = mix(fogCol, zenith, 1.0 - exp(-h * 4.2));
  float s = max(dot(d, sunDir), 0.0);
  c += hazeCol * hazeAmt * (0.16 * pow(s, 3.0) + 0.40 * pow(s, 14.0) + 0.9 * pow(s, 90.0)) * (1.0 - 0.6 * h);
  return c;
}
"""
FIGUR = """
// Bewegung der Figuren (Blick +x, Fuesse z = 0, Masse fuer 1,72 m). g = (Gangphase, Schrittweite/4 in m, Exemplar-Kennung > 0).
// Reine Funktion von Zeit und Kennung; derselbe Code im Bild- und im Schattenpass.
vec2 fig_h(float id){ uint h = uint(id); h = h * 747796405u + 2891336453u; h = ((h >> ((h >> 28u) + 4u)) ^ h) * 277803737u; h ^= h >> 22u;
  return vec2(float(h & 0xffffu), float((h >> 16u) & 0xffffu)) / 65535.0; }
void fig_rot(inout vec3 p, inout vec3 n, float a){ float c = cos(a), s = sin(a); p.xy = vec2(c * p.x - s * p.y, s * p.x + c * p.y); n.xy = vec2(c * n.x - s * n.y, s * n.x + c * n.y); }
vec3 figur(vec3 p, inout vec3 n, vec3 g, float gr, float time){
  vec2 r = fig_h(g.z); float ph = r.x * 6.2832; float w1 = 0.5 + 0.5 * r.y, w2 = 0.6 + 0.5 * fract(r.x * 7.0);
  float A = g.y / max(gr, 0.2); float geht = clamp(A * 8.0, 0.0, 1.0); float ruhe = 1.0 - 0.75 * geht;
  float halt = smoothstep(0.25, 0.75, 0.5 + 0.5 * sin(time * 0.23 * w2 + ph * 3.0));                        // der Kopf dreht sich, haelt, dreht zurueck
  fig_rot(p, n, ruhe * 0.70 * sin(time * 0.55 * w1 + ph) * halt * smoothstep(1.43, 1.52, p.z));
  fig_rot(p, n, (1.0 - geht) * 0.38 * sin(time * 0.31 * w2 + ph * 2.0) * smoothstep(0.05, 0.95, p.z));       // Rumpf dreht ueber den Fuessen
  float hz = smoothstep(0.0, 1.0, p.z);
  p.y += (1.0 - geht) * 0.050 * sin(time * 0.8 * w2 + ph * 2.0) * hz; p.x += (1.0 - geht) * 0.028 * sin(time * 0.55 * w2 + ph * 4.0) * hz;   // Gewicht verlagern
  if (A > 0.0) {
    float u = fract(g.x / 6.2832); float tri = u < 0.5 ? 4.0 * u - 1.0 : 3.0 - 4.0 * u;                      // linkes Bein: schwingt vor (u < 0,5), steht dann (Fuss bleibt am Boden)
    float sd = clamp(p.y / 0.06, -1.0, 1.0); float bein = 1.0 - smoothstep(0.0, 0.92, p.z);
    p.x += A * tri * sd * bein;
    p.z += 0.50 * A * max(0.0, sin(u * 6.2832) * sd) * (1.0 - smoothstep(0.0, 0.55, p.z));                  // Schwungfuss hebt sich
    float arm = smoothstep(0.17, 0.22, abs(p.y)) * smoothstep(0.70, 0.80, p.z) * (1.0 - smoothstep(1.40, 1.46, p.z));
    p.x -= 1.15 * A * tri * sd * arm * (1.42 - p.z) / 0.6;                                                    // Arme gegengleich
    fig_rot(p, n, -0.55 * A * tri * smoothstep(0.85, 1.30, p.z) * (1.0 - 0.6 * smoothstep(1.43, 1.52, p.z)));                 // Schultern drehen gegen die Beine (Rueckmeldung 26)
    float ob = smoothstep(0.0, 0.6, p.z); p.z += 0.36 * A * (0.5 - 0.5 * cos(u * 12.5664)) * ob; p.x += 0.14 * A * p.z * ob;                                      // Wippen, leichte Vorlage
    float sw = sin(u * 6.2832 + 0.6);                                                                                                  // Gewicht auf das Standbein (Rueckmeldung 31, P5): Becken zur Seite, Schultern neigen sich dagegen, der Kopf bleibt ruhiger
    p.y += A * sw * (0.30 * ob - 0.42 * (p.z - 0.95) * smoothstep(0.80, 1.05, p.z) * (1.0 - 0.7 * smoothstep(1.40, 1.50, p.z)));
  }
  return p;
}
"""
VS = """#version 330
uniform mat4 VP; uniform mat4 M; uniform float zs; uniform float z0; uniform float time; uniform float sway; uniform float singen;
""" + FIGUR + """
in vec3 p; in vec3 n; in vec3 c; in float e;
in vec4 inst;          // je Exemplar: Ort xyz, Groesse (0 = kein Exemplar)
in vec3 tint; in float irot;   // Toenung, Drehung um die Hochachse
in vec3 gang;                  // Gangphase, Schrittweite/4 (m), Exemplar-Kennung (0 = keine Figur)
uniform bool instanced;
out vec3 vp; out vec3 vn; out vec3 vc; out float ve;
const vec3 PAL[10] = vec3[10](vec3(0.86,0.80,0.68), vec3(0.80,0.72,0.58), vec3(0.72,0.62,0.48), vec3(0.93,0.90,0.84), vec3(0.64,0.54,0.43), vec3(0.42,0.34,0.27),
                              vec3(0.82,0.60,0.30), vec3(0.25,0.27,0.41), vec3(0.44,0.48,0.30), vec3(0.62,0.25,0.22));
void main(){
  vec3 q = p; vec3 col = c; vec3 nn = n;
  if (instanced) {
    vec3 pp = p;
    if (gang.z > 0.5) pp = figur(pp, nn, gang, inst.w, time);
    else if (sway > 0.0) {                                    // Leben in der Menge: Kopf dreht sich langsam, Koerper verlagert das Gewicht
      float ph = fract(sin(dot(inst.xy, vec2(12.9898, 78.233))) * 43758.5453) * 6.2832;
      float w1 = 0.35 + 0.30 * fract(ph * 3.7), w2 = 0.55 + 0.35 * fract(ph * 5.1);
      float a = sway * 0.42 * sin(time * w1 + ph) * smoothstep(1.43, 1.52, pp.z);
      float ca = cos(a), sa = sin(a); pp.xy = vec2(ca * pp.x - sa * pp.y, sa * pp.x + ca * pp.y); nn.xy = vec2(ca * nn.x - sa * nn.y, sa * nn.x + ca * nn.y);
      float hz = max(pp.z - 0.05, 0.0);
      pp.y += sway * 0.016 * sin(time * w2 + ph * 2.0) * hz; pp.x += sway * 0.010 * sin(time * w2 * 0.7 + ph * 4.0) * hz;
      if (singen > 0.0) {                                     // Singen (Rueckmeldung 29 S2): jede Gruppe (7-m-Zelle) wiegt im gleichen Takt, 0,5 Hz
        float gph = fract(sin(dot(floor(inst.xy / 7.0), vec2(41.3, 17.7))) * 9731.1) * 6.2832;
        pp.y += sway * singen * 0.032 * sin(time * 3.14159 + gph) * hz;
      }
    }
    float cr = cos(irot), sr = sin(irot);
    pp.xy = vec2(cr * pp.x - sr * pp.y, sr * pp.x + cr * pp.y); nn.xy = vec2(cr * nn.x - sr * nn.y, sr * nn.x + cr * nn.y);
    q = pp * inst.w + inst.xyz;                           // nie skalieren, um Sicht freizumachen
    if (c.r >= 3.5) {                                    // Marke: Mantel -> Farbe aus der Palette (je Exemplar fest)
      float h = gang.z > 0.5 ? fig_h(gang.z + 7919.0).x * 0.9999 : fract(sin(dot(inst.xy, vec2(39.3468, 11.135))) * 24634.6345); int j = int(h * 10.0);
      col = (c - 4.0) * PAL[j];
    } else if (c.r >= 1.5) col = c - 2.0;                // Marke: feste Farbe (Haut, Haar)
    else col = c * tint;
  }
  vec4 w = M * vec4(q, 1.0);
  w.z = z0 + (w.z - z0) * zs;
  vp = w.xyz; vn = mat3(M) * nn; vc = col; ve = e;
  gl_Position = VP * w;
}"""
FS = """#version 330
uniform vec3 eye; uniform vec3 skyCol; uniform vec3 gndCol;
uniform float fogD; uniform float fogH; uniform float fogZ; uniform float alpha; uniform float emis; uniform float lit;
uniform vec4 pl[4]; uniform vec3 plc[4];       // Punktlichter: Ort + Reichweite, Farbe
uniform vec3 addc;                             // Aufleuchten (wird addiert, mit Randbetonung)
uniform vec4 flat_tint;                        // rgb + Anteil: Flaeche auf eine Farbe ziehen (Hervorhebung)
uniform float inn;                             // 0 = Aussenszenen; > 0 = Innenlicht: Schatten von Licht 0, weicher Abfall, Randlicht
uniform float korn;                            // feine Unruhe der Oberflaeche (Stein, Stoff), 0 = aus
uniform float pxs;                             // Bildpunkte je Ausgabepunkt (Ueberabtastung)
uniform float stoff;                           // Durchlicht an Stoffkanten im Gegenlicht
uniform float weich;                           // > 0: Rauch/Dunstballen – zum Rand hin durchsichtig, ohne Flaechenschatten
uniform mat4 shVP; uniform sampler2DShadow shTex; uniform float shOn; uniform float shSoft;
uniform mat4 sunVP; uniform sampler2DShadow sunTex; uniform float sunOn; uniform float sunSoft; uniform float sunOff;    // Sonnenschatten weit
uniform mat4 sunVP2; uniform sampler2DShadow sunTex2; uniform float sunOn2; uniform float sunSoft2; uniform float sunOff2; // Sonnenschatten nah (fein)
""" + ATMO + """
const vec2 PD[16] = vec2[16](vec2(-0.326,-0.406), vec2(-0.840,-0.074), vec2(-0.696,0.457), vec2(-0.203,0.621), vec2(0.962,-0.195), vec2(0.473,-0.480),
                             vec2(0.519,0.767), vec2(0.185,-0.893), vec2(0.507,0.064), vec2(0.896,0.412), vec2(-0.322,-0.933), vec2(-0.792,-0.598),
                             vec2(0.05,0.28), vec2(-0.45,0.05), vec2(0.21,-0.33), vec2(-0.08,-0.62));
in vec3 vp; in vec3 vn; in vec3 vc; in float ve;
out vec4 f;
float h13(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float vnoise(vec3 x){ vec3 i = floor(x), w = fract(x); w = w * w * (3.0 - 2.0 * w);
  return mix(mix(mix(h13(i), h13(i + vec3(1,0,0)), w.x), mix(h13(i + vec3(0,1,0)), h13(i + vec3(1,1,0)), w.x), w.y),
             mix(mix(h13(i + vec3(0,0,1)), h13(i + vec3(1,0,1)), w.x), mix(h13(i + vec3(0,1,1)), h13(i + vec3(1,1,1)), w.x), w.y), w.z); }
float pcf(sampler2DShadow tex, vec3 u, float rad, mat2 rot){ float acc = 0.0; for (int k = 0; k < 16; k++) acc += texture(tex, vec3(u.xy + rot * PD[k] * rad, u.z)); return acc / 16.0; }
void main(){
  vec3 N = normalize(vn); if (!gl_FrontFacing) N = -N;
  float ve_ = ve;
  vec3 V = normalize(eye - vp); vec3 vc_ = vc;
  if (ve > 9.5) { ve_ = 0.0; float fw_ = length(fwidth(vp)) * pxs;      // Marken im Leuchtkanal: Bauteile aus feinen Reihen, die in der Ferne unter wenigen Bildpunkten liegen und flimmern (Rueckmeldung 31, 32)
    if (ve < 19.5) N = normalize(mix(N, vec3(0.0, 0.0, 1.0), smoothstep(0.02, 0.07, fw_)));                                        // Stufen: Tritt und Setzstufe dort wie EINE Flaeche beleuchten
    else if (ve < 29.5) { float k = ve - 20.0; float cl = floor(k / 2.0 + 0.001); float tn = k - 2.0 * cl;                         // Pflaster: Ton der Platte (und warm/kuehl) liegt in der Marke; ab etwa 3 Bildpunkten je Platte auf den Mittelton
      vec3 ti = cl > 1.5 ? vec3(0.96, 0.98, 1.01) : (cl > 0.5 ? vec3(1.03, 0.97, 0.90) : vec3(1.0));
      vc_ = vc * mix(tn * ti, 0.96 * vec3(1.0002, 0.9938, 0.987), smoothstep(0.25, 0.7, fw_)); }
    else N = normalize(mix(N, normalize(vec3(V.xy, 0.25)), smoothstep(0.12, 0.40, fw_)));                                          // Saeulen: unter etwa 5 Bildpunkten Breite ein Ton je Saeule statt Licht- und Schattenseite
  }
  float sunSh = 1.0; float nl0 = dot(N, sunDir);
  if (sunOn + sunOn2 > 0.0) {
    float ra = 6.2832 * fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715)))); mat2 rot = mat2(cos(ra), -sin(ra), sin(ra), cos(ra));
    float sl = 1.0 - clamp(nl0, 0.0, 1.0); bool done = false;
    if (sunOn2 > 0.0) {
      vec4 s = sunVP2 * vec4(vp + N * sunOff2 * (0.4 + 1.6 * sl), 1.0); vec3 u = s.xyz * 0.5 + 0.5;
      if (u.x > 0.02 && u.x < 0.98 && u.y > 0.02 && u.y < 0.98 && u.z < 1.0 && u.z > 0.0) { sunSh = pcf(sunTex2, vec3(u.xy, u.z - 0.00015), sunSoft2, rot); done = true; }
    }
    if (!done && sunOn > 0.0) {
      vec4 s = sunVP * vec4(vp + N * sunOff * (0.4 + 1.6 * sl), 1.0); vec3 u = s.xyz * 0.5 + 0.5;
      if (u.x > 0.001 && u.x < 0.999 && u.y > 0.001 && u.y < 0.999 && u.z < 1.0) sunSh = pcf(sunTex, vec3(u.xy, u.z - 0.0005), sunSoft, rot);
    }
  }
  float wrapS = clamp((nl0 + 0.22) / 1.22, 0.0, 1.0);                                  // umgreifendes Sonnenlicht: weiche Schattengrenze
  vec3 amb = mix(gndCol, skyCol, N.z * 0.5 + 0.5);
  amb += gndCol * 0.55 * sunSh * max(-N.z * 0.4 + 0.25, 0.0);                          // warmes Rueckstrahlen vom besonnten Boden
  vec3 L = amb + sunCol * wrapS * wrapS * sunSh;
  if (weich > 0.0) L = amb * 1.4 + sunCol * (0.30 + 0.5 * pow(max(dot(-V, sunDir), 0.0), 3.0));
  float rimF = 1.0 - abs(dot(N, V)); float rim3 = rimF * rimF * rimF;
  vec3 durch = sunCol * stoff * rim3 * (0.25 + 0.75 * sunSh) * pow(max(dot(-V, sunDir), 0.0), 2.0) * 1.3 * exp(-length(eye - vp) / 55.0);      // Stoff leuchtet an der Kante im Gegenlicht
  float sh0 = 1.0; float rimI = rim3;
  if (inn > 0.0) {
    L *= mix(1.0, 0.80 + 0.20 * N.z, inn);
    if (shOn > 0.0) {                                      // Schattenkarte des Lichts 0
      vec3 ld0 = normalize(pl[0].xyz - vp);
      vec4 s = shVP * vec4(vp + N * 0.022 + ld0 * 0.012, 1.0);
      vec3 u = s.xyz / max(s.w, 1e-4) * 0.5 + 0.5; vec3 ux = dFdx(u), uy = dFdy(u);
      if (s.w > 0.05 && u.x > 0.002 && u.x < 0.998 && u.y > 0.002 && u.y < 0.998 && u.z < 1.0) {
        float det = ux.x * uy.y - ux.y * uy.x; vec2 dz = vec2(0.0);
        if (abs(det) > 1e-12) dz = vec2(uy.y * ux.z - ux.y * uy.z, ux.x * uy.z - uy.x * ux.z) / det;
        float rad = shSoft / s.w; float acc = 0.0;
        for (int k = 0; k < 16; k++) { vec2 o = PD[k] * rad; acc += texture(shTex, vec3(u.xy + o, u.z + clamp(dot(o, dz), -0.02, 0.02))); }
        sh0 = mix(1.0, acc / 16.0, shOn);
      }
    }
  }
  for (int i = 0; i < 4; i++) {
    vec3 d = pl[i].xyz - vp; float r = length(d);
    float a = clamp(1.0 - r / pl[i].w, 0.0, 1.0); float nl = dot(N, d / max(r, 1e-4));
    float k = a * a * (0.35 + 0.65 * max(nl, 0.0));
    if (inn > 0.0) {
      float sh = (i == 0) ? sh0 : 1.0; float wrap = clamp((nl + 0.25) / 1.25, 0.0, 1.0);
      float kn = a * (0.28 + 0.72 * a) * (0.10 + (0.20 + 0.10 * rimI) * (0.4 + 0.6 * sh) + 0.74 * wrap * sh);
      k = mix(k, kn, inn);
    }
    L += plc[i] * k;
  }
  vec3 base = pow(max(mix(vc_, flat_tint.rgb, flat_tint.a), 0.0), vec3(2.2));           // Farben sind sRGB notiert, gerechnet wird linear
  if (korn > 0.0) { float fw = length(fwidth(vp));                                        // in der Ferne liegt das Korn unter Pixelgroesse und funkelt: dort auf den Mittelwert blenden (Rueckmeldung 29)
    float g = mix(vnoise(vp * 1.7), 0.5, smoothstep(0.3, 1.0, fw * 1.7)) * 0.6 + mix(vnoise(vp * 9.0), 0.5, smoothstep(0.3, 1.0, fw * 9.0)) * 0.4; base *= 1.0 + korn * (g - 0.5); }
  float met = clamp(-ve_, 0.0, 1.0); float em = max(ve_, 0.0);
  vec3 col = base * mix(vec3(1.0), L, lit) + base * em * emis + (mix(base, vec3(dot(base, vec3(0.333))), 0.7) + 0.015) * durch * lit;
  if (met > 0.0) {                                       // Metall (Gold, Silber, Bronze): Glanzlicht der Sonne, Spiegelung des Himmels
    vec3 Rr = reflect(-V, N); vec3 Hh = normalize(V + sunDir); float nh = max(dot(N, Hh), 0.0);
    float sp = (pow(nh, 14.0) * 0.30 + pow(nh, 220.0) * 2.4) * step(0.0, nl0) * sunSh;
    vec3 himmel = atmo(normalize(vec3(Rr.xy, abs(Rr.z) * 0.7 + 0.04)));
    float fr = 0.45 + 0.55 * pow(1.0 - max(dot(N, V), 0.0), 3.0);
    vec3 mcol = base * (L * 0.34 + himmel * 0.75 * fr) + mix(base, vec3(1.0, 0.93, 0.80), 0.35) * sunCol * sp;
    col = mix(col, mcol, met * lit);
  }
  col += pow(addc, vec3(2.2)) * (0.55 + 0.9 * rimF * rimF) * 2.0;
  vec3 v = vp - eye; float dist = length(v); vec3 vd = v / max(dist, 1e-4);            // Hoehendunst: dicht in den Taelern, duenn oben
  float bz = fogH * v.z; float od = fogD * exp(clamp(-fogH * (eye.z - fogZ), -8.0, 8.0)) * dist * (abs(bz) > 1e-3 ? (1.0 - exp(-bz)) / bz : 1.0);
  float fg = 1.0 - exp(-od);
  vec3 fc = atmo(normalize(vec3(vd.xy, max(vd.z, 0.0) * 0.35 + 0.03)));
  col = mix(col, fc, fg * lit);
  float al = alpha; if (weich > 0.0) al *= pow(abs(dot(N, V)), weich);
  f = vec4(col, al);
}"""
# Linien als Bildschirm-Rechtecke: je Abschnitt ein Exemplar (a, b), Breite in Pixeln oder Metern
LVS = """#version 330
uniform mat4 VP; uniform vec2 res; uniform float width; uniform bool meters; uniform float fscale; uniform float zs; uniform float z0; uniform float lift;
in vec2 q; in vec3 a; in vec3 b; in float s0; in float s1;
out float vs; out float vside;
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
  vec2 off = (nrm * q.y * wpx * 0.5 + d * (q.x * 2.0 - 1.0) * wpx * 0.5) / (res * 0.5);
  gl_Position = vec4(pc.xy + off * pc.w, pc.z, pc.w);
  vs = mix(s0, s1, q.x); vside = q.y;
}"""
LFS = """#version 330
uniform vec3 col; uniform float alpha; uniform float emis; uniform float s_to; uniform float dash; uniform float s_from;
in float vs; in float vside;
out vec4 f;
void main(){
  if (vs > s_to || vs < s_from) discard;
  if (dash > 0.0 && mod(vs, dash * 2.0) > dash) discard;
  float edge = 1.0 - smoothstep(0.55, 1.0, abs(vside));
  f = vec4(pow(col, vec3(2.2)) * emis * 1.6, alpha * edge);
}"""
SH_VS = "#version 330\nuniform mat4 VP; uniform mat4 M; in vec3 p; void main(){ gl_Position = VP * (M * vec4(p, 1.0)); }"
SHI_VS = """#version 330
uniform mat4 VP; uniform mat4 M; uniform float time; in vec3 p; in vec4 inst; in float irot; in vec3 gang;
""" + FIGUR + """
void main(){ vec3 pp = p; vec3 nn = vec3(0.0); if (gang.z > 0.5) pp = figur(pp, nn, gang, inst.w, time);
  float c = cos(irot), s = sin(irot); vec3 q = vec3(c * pp.x - s * pp.y, s * pp.x + c * pp.y, pp.z); gl_Position = VP * (M * vec4(q * inst.w + inst.xyz, 1.0)); }"""
SH_FS = "#version 330\nvoid main(){}"
SKY_VS = "#version 330\nin vec2 q; out vec2 uv; void main(){ uv = q; gl_Position = vec4(q, 0.9999, 1.0); }"
SKY_FS = """#version 330
uniform mat4 iVP; uniform vec3 eye; uniform float stars; uniform float amount; uniform float wolken; uniform float time; uniform vec3 wolkeCol;
""" + ATMO + """
in vec2 uv; out vec4 f;
float hash(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float n2(vec2 x){ vec2 i = floor(x), w = fract(x); w = w * w * (3.0 - 2.0 * w); return mix(mix(h2(i), h2(i + vec2(1, 0)), w.x), mix(h2(i + vec2(0, 1)), h2(i + vec2(1, 1)), w.x), w.y); }
float fbm(vec2 x){ float a = 0.5, s = 0.0; for (int i = 0; i < 5; i++) { s += a * n2(x); x = x * 2.03 + vec2(17.3, 9.1); a *= 0.5; } return s; }
void main(){
  vec4 w = iVP * vec4(uv, 1.0, 1.0); vec3 d = normalize(w.xyz / w.w - eye);
  vec3 col = atmo(d);
  float sd = max(dot(d, sunDir), 0.0);
  col += sunCol * (smoothstep(0.99975, 0.99990, sd) * 8.0 + pow(sd, 2500.0) * 1.2) * hazeAmt;                 // Sonnenscheibe und Hof
  if (wolken > 0.0 && d.z > 0.0) {                                                                         // gemalte Wolken: weiche Baender, zur Sonne hin warm, Unterseiten lavendel
    vec2 q = d.xy / (d.z + 0.22) * 0.9 + vec2(time * 0.003, 0.0);
    vec2 qq = q + 0.8 * vec2(fbm(q * 0.7 + 3.1), fbm(q * 0.7 - 7.7));
    float c1 = fbm(qq * vec2(0.50, 1.10));
    float dens = smoothstep(0.46, 0.66, c1) * wolken * smoothstep(0.02, 0.14, d.z);
    float c2 = fbm(qq * vec2(0.50, 1.10) + normalize(sunDir.xy) * 0.16);
    float licht = clamp(0.5 + 3.0 * (c1 - c2), 0.0, 1.0);
    vec3 hell = wolkeCol * (0.80 + 0.9 * pow(sd, 3.0)) + sunCol * 0.10 * pow(sd, 2.0);
    vec3 schatt = mix(zenith, fogCol, 0.50) * vec3(0.92, 0.84, 1.02);
    col = mix(col, mix(schatt, hell, licht), dens * 0.90);
  }
  vec3 g = floor(d * 260.0); float s = hash(g);
  vec3 c = (g + 0.5) / 260.0; float tw = smoothstep(0.004, 0.0, length(d - normalize(c)) - 0.0005);
  col += vec3(0.75, 0.82, 1.0) * step(0.9975, s) * tw * stars * smoothstep(0.03, 0.25, d.z) * (0.4 + 0.6 * hash(g + 3.0));
  f = vec4(col * amount, 1.0);
}"""
POST_VS = "#version 330\nin vec2 q; out vec2 uv; void main(){ uv = q * 0.5 + 0.5; gl_Position = vec4(q, 0.0, 1.0); }"
BRIGHT_FS = """#version 330
uniform sampler2D tex; uniform float thr; in vec2 uv; out vec4 f;
void main(){ vec3 c = texture(tex, uv).rgb; float l = max(c.r, max(c.g, c.b)); f = vec4(c * smoothstep(thr, thr * 2.0, l), 1.0); }"""
BLUR_FS = """#version 330
uniform sampler2D tex; uniform vec2 dir; in vec2 uv; out vec4 f;
void main(){
  vec4 c = texture(tex, uv) * 0.227027;
  c += (texture(tex, uv + dir * 1.3846) + texture(tex, uv - dir * 1.3846)) * 0.316216;
  c += (texture(tex, uv + dir * 3.2308) + texture(tex, uv - dir * 3.2308)) * 0.070270;
  f = c;
}"""
# Umgebungsverdeckung aus dem Tiefenbild (halbe Aufloesung): Fuesse, Saeume, Hausfuesse bekommen Bodenkontakt
AO_FS = """#version 330
uniform sampler2D dep; uniform mat4 P; uniform mat4 iP; uniform float rad0; uniform vec2 res;
in vec2 uv; out vec4 f;
vec3 vpos(vec2 u){ float d = texture(dep, u).r; vec4 q = iP * vec4(u * 2.0 - 1.0, d * 2.0 - 1.0, 1.0); return q.xyz / q.w; }
const vec3 K[12] = vec3[12](vec3(0.31,0.12,0.22), vec3(-0.28,0.33,0.18), vec3(0.10,-0.42,0.30), vec3(-0.44,-0.20,0.36), vec3(0.55,0.30,0.48), vec3(-0.12,0.62,0.42),
                            vec3(0.20,-0.15,0.72), vec3(-0.66,0.14,0.55), vec3(0.42,-0.60,0.52), vec3(-0.30,-0.58,0.70), vec3(0.74,-0.08,0.60), vec3(0.05,0.36,0.90));
void main(){
  float d0 = texture(dep, uv).r; if (d0 >= 0.99999) { f = vec4(1.0); return; }
  vec3 p = vpos(uv); vec2 px = 1.0 / res;
  vec3 dx1 = vpos(uv + vec2(px.x, 0)) - p, dx2 = p - vpos(uv - vec2(px.x, 0)); vec3 dy1 = vpos(uv + vec2(0, px.y)) - p, dy2 = p - vpos(uv - vec2(0, px.y));
  vec3 dx = abs(dx1.z) < abs(dx2.z) ? dx1 : dx2; vec3 dy = abs(dy1.z) < abs(dy2.z) ? dy1 : dy2;
  vec3 n = normalize(cross(dx, dy)); if (dot(n, p) > 0.0) n = -n;
  float rad = max(rad0, 0.022 * -p.z);
  float ra = 6.2832 * fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  vec3 rv = vec3(cos(ra), sin(ra), 0.0); vec3 t = normalize(rv - n * dot(rv, n)); vec3 b = cross(n, t);
  float occ = 0.0;
  for (int i = 0; i < 12; i++) {
    vec3 s = p + (t * K[i].x + b * K[i].y + n * K[i].z) * rad;
    vec4 q = P * vec4(s, 1.0); vec2 u2 = q.xy / q.w * 0.5 + 0.5;
    float sz = vpos(u2).z;
    occ += step(s.z + rad * 0.04, sz) * smoothstep(0.0, 1.0, rad / max(abs(p.z - sz), 1e-4));
  }
  f = vec4(vec3(1.0 - occ / 12.0), 1.0);
}"""
AOB_FS = """#version 330
uniform sampler2D tex; uniform sampler2D dep; uniform vec2 dir; in vec2 uv; out vec4 f;
void main(){
  float d0 = texture(dep, uv).r; float acc = 0.0, wsum = 0.0;
  float z0 = 1.0 / max(1.0 - d0, 1e-7);
  for (int i = -3; i <= 3; i++) { vec2 u = uv + dir * float(i); float z = 1.0 / max(1.0 - texture(dep, u).r, 1e-7); float w = exp(-abs(z - z0) / (0.04 * z0)); acc += texture(tex, u).r * w; wsum += w; }
  f = vec4(vec3(acc / wsum), 1.0);
}"""
# Lichtstrahlen im Dunst: je Bildpunkt (Viertelaufloesung) entlang des Sehstrahls durch die Sonnenschattenkarte gehen
VOL_FS = """#version 330
uniform sampler2D dep; uniform mat4 iVP; uniform vec3 eye; uniform vec3 sunDir;
uniform mat4 sunVP; uniform sampler2DShadow sunTex; uniform float sunOn; uniform mat4 sunVP2; uniform sampler2DShadow sunTex2; uniform float sunOn2;
uniform float fogD; uniform float fogH; uniform float fogZ; uniform float weit;
in vec2 uv; out vec4 f;
void main(){
  float d = texture(dep, uv).r; vec4 w = iVP * vec4(uv * 2.0 - 1.0, d * 2.0 - 1.0, 1.0); vec3 p = w.xyz / w.w;
  vec3 v = p - eye; float L = min(length(v), weit); vec3 vd = normalize(v);
  float jit = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  const int NS = 28; float acc = 0.0; float trans = 1.0; float ds = L / float(NS);
  for (int i = 0; i < NS; i++) {
    vec3 q = eye + vd * ds * (float(i) + jit);
    float sh = 1.0; bool done = false;
    if (sunOn2 > 0.0) { vec4 s = sunVP2 * vec4(q, 1.0); vec3 u = s.xyz * 0.5 + 0.5; if (u.x > 0.02 && u.x < 0.98 && u.y > 0.02 && u.y < 0.98 && u.z < 1.0 && u.z > 0.0) { sh = texture(sunTex2, u); done = true; } }
    if (!done && sunOn > 0.0) { vec4 s = sunVP * vec4(q, 1.0); vec3 u = s.xyz * 0.5 + 0.5; if (u.x > 0.001 && u.x < 0.999 && u.y > 0.001 && u.y < 0.999 && u.z < 1.0) sh = texture(sunTex, u); }
    float dens = fogD * exp(clamp(-fogH * (q.z - fogZ), -8.0, 8.0));
    acc += sh * dens * ds * trans; trans *= exp(-dens * ds);
  }
  float cs = dot(vd, sunDir); float g = 0.60; float mie = (1.0 - g * g) / pow(1.0 + g * g - 2.0 * g * cs, 1.5) * 0.25;     // vorwaerts streuend: Strahlen im Gegenlicht
  f = vec4(vec3(acc * (0.05 + mie)), 1.0);
}"""
COMP_FS = """#version 330
uniform sampler2D tex; uniform sampler2D ao; uniform sampler2D vol; uniform sampler2D dep; uniform float aoS; uniform float volS; uniform vec3 volCol;
uniform float dofF; uniform float dofK; uniform vec2 px; uniform float nearP; uniform float farP;
in vec2 uv; out vec4 f;
float lin(float d){ return 2.0 * nearP * farP / (farP + nearP - (d * 2.0 - 1.0) * (farP - nearP)); }
void main(){
  vec3 c = texture(tex, uv).rgb; float d = texture(dep, uv).r;
  float a = texture(ao, uv).r; float z = lin(d);
  float k = aoS * (d >= 0.99999 ? 0.0 : 1.0);
  c *= mix(1.0, a * a * (3.0 - 2.0 * a) , k);
  c += texture(vol, uv).rgb * volCol * volS;
  f = vec4(c, clamp(abs(1.0 / max(z, 1e-3) - 1.0 / dofF) * dofK, 0.0, 1.0));      // Alpha = Unschaerfe (Abstand zur Schaerfeebene)
}"""
# Bewegungsunschaerfe der Kamera (Rueckmeldung 31): je Bildpunkt den Weltpunkt aus der Tiefe holen, mit der Kamera am Anfang und am Ende der
# Belichtung abbilden und das Bild entlang dieser Strecke mitteln - eine durchgehende Spur statt weniger Mehrfachbilder.
MB_FS = """#version 330
uniform sampler2D tex; uniform sampler2D dep; uniform mat4 iVP; uniform mat4 VPa; uniform mat4 VPb; uniform vec2 res; uniform float maxpx;
in vec2 uv; out vec4 f;
void main(){
  vec4 c0 = texture(tex, uv); float d = texture(dep, uv).r;
  vec4 w = iVP * vec4(uv * 2.0 - 1.0, d * 2.0 - 1.0, 1.0); w /= w.w;
  vec4 a = VPa * w, b = VPb * w;
  if (a.w <= 1e-4 || b.w <= 1e-4) { f = c0; return; }
  vec2 dv = (b.xy / b.w - a.xy / a.w) * 0.5; float l = length(dv * res);
  if (l < 0.8) { f = c0; return; }
  if (l > maxpx) { dv *= maxpx / l; l = maxpx; }
  int n = int(clamp(l / 1.25, 3.0, 64.0)); float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  vec4 acc = vec4(0.0);
  for (int i = 0; i < n; i++) acc += texture(tex, uv + dv * ((float(i) + j) / float(n) - 0.5));
  f = acc / float(n);
}"""
DOF_FS = """#version 330
uniform sampler2D tex; uniform vec2 px; uniform float maxR; in vec2 uv; out vec4 f;
const vec2 PD[16] = vec2[16](vec2(-0.326,-0.406), vec2(-0.840,-0.074), vec2(-0.696,0.457), vec2(-0.203,0.621), vec2(0.962,-0.195), vec2(0.473,-0.480),
                             vec2(0.519,0.767), vec2(0.185,-0.893), vec2(0.507,0.064), vec2(0.896,0.412), vec2(-0.322,-0.933), vec2(-0.792,-0.598),
                             vec2(0.05,0.28), vec2(-0.45,0.05), vec2(0.21,-0.33), vec2(-0.08,-0.62));
void main(){
  vec4 c0 = texture(tex, uv); float r = c0.a * maxR; if (r < 0.6) { f = c0; return; }
  vec3 acc = c0.rgb; float ws = 1.0;
  for (int i = 0; i < 16; i++) { vec4 s = texture(tex, uv + PD[i] * r * px); float w = clamp(s.a * maxR / max(r * length(PD[i]), 0.5), 0.0, 1.0) + 0.05; acc += s.rgb * w; ws += w; }
  f = vec4(acc / ws, c0.a);
}"""
FINAL_FS = """#version 330
uniform sampler2D tex; uniform sampler2D b1; uniform sampler2D b2; uniform sampler2D over;
uniform float bloom; uniform float vig; uniform float fade; uniform float belichtung; uniform float kornS; uniform float seed; uniform vec3 lift; uniform float saett; uniform float kuehl;
in vec2 uv; out vec4 f;
vec3 aces(vec3 x){ return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0); }
void main(){
  vec3 c = texture(tex, uv).rgb + (texture(b1, uv).rgb * 0.6 + texture(b2, uv).rgb * 0.9) * bloom;
  vec2 d = uv - 0.5; c *= 1.0 - vig * dot(d, d) * 1.6;
  c = aces(c * belichtung);
  c = pow(c, vec3(1.0 / 2.2));
  c = c * (1.0 - lift) + lift;                                 // Tiefen leicht angehoben und gefaerbt (pastellig statt hart)
  c = mix(vec3(dot(c, vec3(0.299, 0.587, 0.114))), c, saett) * mix(vec3(1.0), vec3(0.90, 0.97, 1.10), kuehl);   // Grading: Saettigung, Blaustich
  c += (fract(sin(dot(gl_FragCoord.xy + seed, vec2(12.9898, 78.233))) * 43758.5453) - 0.5) * kornS;
  c *= fade;
  vec4 o = texture(over, vec2(uv.x, 1.0 - uv.y));           // Schriftebene, vormultipliziert
  c = c * (1.0 - o.a) + o.rgb * fade;
  f = vec4(clamp(c, 0.0, 1.0), 1.0);
}"""

class Renderer:
    def __init__(self):
        self.ctx = ctx = moderngl.create_standalone_context(backend="egl")
        self.w, self.h = W * QS, H * QS
        self.prog = ctx.program(vertex_shader=VS, fragment_shader=FS)
        self.lprog = ctx.program(vertex_shader=LVS, fragment_shader=LFS)
        self.sky = ctx.program(vertex_shader=SKY_VS, fragment_shader=SKY_FS)
        quad = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, -1, 1, 1, -1, 1], "f4").tobytes())
        self.skyvao = ctx.vertex_array(self.sky, [(quad, "2f", "q")])
        self.ms = ctx.framebuffer(ctx.renderbuffer((self.w, self.h), 4, samples=4, dtype="f2"), ctx.depth_renderbuffer((self.w, self.h), samples=4))
        self.hdr_t = ctx.texture((self.w, self.h), 4, dtype="f2"); self.dep_t = ctx.depth_texture((self.w, self.h)); self.dep_t.compare_func = ""
        self.dep_t.filter = (moderngl.NEAREST, moderngl.NEAREST); self.dep_t.repeat_x = self.dep_t.repeat_y = False
        self.hdr = ctx.framebuffer(self.hdr_t, self.dep_t)
        self.hdr_t.filter = (moderngl.LINEAR, moderngl.LINEAR); self.hdr_t.repeat_x = self.hdr_t.repeat_y = False
        def target(div, comp=4, dtype="f2"):
            t = ctx.texture((self.w // div, self.h // div), comp, dtype=dtype); t.filter = (moderngl.LINEAR, moderngl.LINEAR)
            t.repeat_x = t.repeat_y = False
            return t, ctx.framebuffer(t)
        self.b = [target(4), target(4), target(16), target(16)]
        self.aoT = [target(2, 1, "f1"), target(2, 1, "f1")]; self.volT = [target(4, 1), target(4, 1)]; self.cmp = [target(1), target(1)]
        mk = lambda fs: ctx.program(vertex_shader=POST_VS, fragment_shader=fs)
        va = lambda pr: ctx.vertex_array(pr, [(quad, "2f", "q")])
        self.p_bright, self.p_blur, self.p_final = mk(BRIGHT_FS), mk(BLUR_FS), mk(FINAL_FS)
        self.p_ao, self.p_aob, self.p_vol, self.p_comp, self.p_dof = mk(AO_FS), mk(AOB_FS), mk(VOL_FS), mk(COMP_FS), mk(DOF_FS); self.p_mb = mk(MB_FS); self.v_mb = va(self.p_mb); self.mb = None
        self.v_bright, self.v_blur, self.v_final = va(self.p_bright), va(self.p_blur), va(self.p_final)
        self.v_ao, self.v_aob, self.v_vol, self.v_comp, self.v_dof = va(self.p_ao), va(self.p_aob), va(self.p_vol), va(self.p_comp), va(self.p_dof)
        self.out_t = ctx.texture((self.w, self.h), 4); self.out = ctx.framebuffer(self.out_t)
        self.over = ctx.texture((self.w, self.h), 4); self.over.filter = (moderngl.LINEAR, moderngl.LINEAR)
        self.lquad = ctx.buffer(np.array([0, -1, 1, -1, 0, 1, 1, -1, 1, 1, 0, 1], "f4").tobytes())
        # Licht linear (Farben der Netze sind sRGB notiert und werden im Shader linearisiert). fogCol = Horizontfarbe, hazeCol = Dunst zur Sonne hin.
        self.env = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.10, 0.16, 0.34), skyCol=(0.012, 0.020, 0.05), gndCol=(0.002, 0.003, 0.006),
                        fogCol=(0.002, 0.004, 0.012), zenith=(0.0004, 0.0008, 0.004), hazeCol=(0.0, 0.0, 0.0), hazeAmt=0.0, wolken=0.0, wolkeCol=(1.0, 1.0, 1.0), stars=1.0)
        # Look: belichtung, Umgebungsverdeckung (ao, ao_r in m), Lichtstrahlen (vol, vol_weit in m), Dunst (fogH = Abnahme je m, fogZ = Bezugshoehe),
        # korn = Unruhe der Oberflaechen, stoff = Durchlicht an Kanten, film = Filmkorn, lift = angehobene Tiefen, dof = (Schaerfeabstand m, Staerke, groesster Radius px) oder None
        self.look = dict(belichtung=1.0, ao=0.85, ao_r=0.45, vol=0.5, vol_weit=600.0, fogH=1.0 / 80.0, fogZ=0.0, korn=0.10, stoff=1.0, film=0.022, lift=(0.012, 0.010, 0.016), dof=None, saett=1.0, kuehl=0.0)
        self.lights = []; self.hide = 0.0; self._ib = {}; self.auto_ursprung = True; self.time = 0.0; self.bild = 0
        self._vbo = {}; self._svao = {}; self._sh = None; self._shfbo = None        # Schattenkarte (nur Innenlicht, siehe shadow())
        self.prog["pxs"].value = float(QS); self.prog["shTex"].value = 5; self.prog["inn"].value = 0.0; self.prog["shOn"].value = 0.0
        self.prog["sunTex"].value = 6; self.prog["sunTex2"].value = 7; self._sun = [None, None]; self._sunfbo = [None, None]

    def sonne(self, meshes, mitte=(0, 0, 0), radius=420.0, size=8192, soft=0.5, tiefe=None, stufe=0):
        """Sonnenschatten fuer Aussenszenen: orthografische Schattenkarte entlang env['sunDir'] ueber einen Kreis (mitte, radius).
        meshes = Liste von Netzen oder (Netz, M); auch Exemplar-Netze werfen Schatten. stufe 0 = weite Karte (einmal aufrufen, solange
        Sonne und Netze stehen), stufe 1 = nahe, feine Karte um das Geschehen (je Einstellung oder je Bild fuer Bewegtes); wo die nahe
        Karte reicht, gilt sie. soft = Halbschattenbreite in Metern. sonne(None, stufe=k) schaltet ab."""
        if meshes is None: self._sun[stufe] = None; return
        ctx = self.ctx
        if not hasattr(self, "sprog"): self.sprog = ctx.program(vertex_shader=SH_VS, fragment_shader=SH_FS)
        if not hasattr(self, "siprog"): self.siprog = ctx.program(vertex_shader=SHI_VS, fragment_shader=SH_FS); self._sivao = {}
        if self._sunfbo[stufe] is None or self._sunfbo[stufe][2] != size:
            t = ctx.depth_texture((size, size)); t.compare_func = "<="; t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
            self._sunfbo[stufe] = (t, ctx.framebuffer(depth_attachment=t), size)
        t, fb, _ = self._sunfbo[stufe]; sd = np.asarray(self.env["sunDir"], float); sd = sd / np.linalg.norm(sd); c = np.asarray(mitte, float); tiefe = tiefe or max(radius * 4.0, 400.0)
        V = lookat(c + sd * tiefe / 2, c, (0, 0, 1)); tx = 2.0 * radius / size                    # Mitte auf das Texelraster der Lichtansicht einrasten: Schatten kriechen nicht
        for ax in (V[0, :3], V[1, :3]): c = c - ax * math.fmod(float(c @ ax), tx)
        V = lookat(c + sd * tiefe / 2, c, (0, 0, 1)); P = np.eye(4); P[0, 0] = P[1, 1] = 1.0 / radius; P[2, 2] = -2.0 / tiefe; P[2, 3] = -1.0; VP = P @ V
        fb.use(); fb.clear(depth=1.0); ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND); ctx.disable(moderngl.CULL_FACE)
        for m in meshes:
            mesh, M = m if (isinstance(m, tuple) and len(m) == 2 and isinstance(m[1], np.ndarray)) else (m, None)
            key = id(mesh[0]); Mb = (np.eye(4) if M is None else M).T.astype("f4").tobytes()
            if key not in self._vbo: continue
            if mesh[1] > 0:
                if key not in self._sivao: self._sivao[key] = ctx.vertex_array(self.siprog, [(self._vbo[key], "3f 28x", "p"), (self._ib[key][0], "4f 12x 1f 3f/i", "inst", "irot", "gang")])
                self.siprog["VP"].write(VP.T.astype("f4").tobytes()); self.siprog["M"].write(Mb); self.siprog["time"].value = self.time; self._sivao[key].render(instances=mesh[1])
            elif key in self._ib: continue                                                  # Exemplar-Netz ohne Exemplare
            else:
                if key not in self._svao: self._svao[key] = ctx.vertex_array(self.sprog, [(self._vbo[key], "3f 28x", "p")])
                self.sprog["VP"].write(VP.T.astype("f4").tobytes()); self.sprog["M"].write(Mb); self._svao[key].render()
        self._sun[stufe] = (VP, soft / (2.0 * radius), 2.0 * radius / size * 1.6)

    @staticmethod
    def _inst8(inst):
        """Exemplare auf 11 Werte bringen: x, y, z, Groesse, r, g, b, Drehung, Gangphase, Schrittweite/4, Kennung."""
        inst = np.asarray(inst, np.float32)
        return inst if inst.shape[1] == 11 else np.concatenate([inst, np.zeros((len(inst), 11 - inst.shape[1]), np.float32)], 1)

    def mesh(self, geo, instances=None, platz=None):
        """instances: je Exemplar x, y, z, Groesse, r, g, b[, Drehung um die Hochachse]. platz = Raum fuer spaeter mehr Exemplare (instances())."""
        d = geo.data() if isinstance(geo, Geo) else np.asarray(geo, np.float32)
        vbo = self.ctx.buffer(d.tobytes())
        spec = [(vbo, "3f 3f 3f 1f", "p", "n", "c", "e")]
        n = 0
        if instances is not None or platz:
            inst = self._inst8(instances) if instances is not None and len(instances) else np.zeros((0, 11), np.float32); n = len(inst); cap = max(n, platz or 0, 1)
            ib = self.ctx.buffer(reserve=cap * 44); ib.write(inst.tobytes()) if n else None; spec.append((ib, "4f 3f 1f 3f/i", "inst", "tint", "irot", "gang"))
            vao = self.ctx.vertex_array(self.prog, spec); self._ib[id(vao)] = (ib, cap); self._vbo[id(vao)] = vbo
            return (vao, n)
        vao = self.ctx.vertex_array(self.prog, spec); self._vbo[id(vao)] = vbo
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
        """Exemplare eines Netzes neu setzen (hoechstens so viele wie beim Anlegen/platz)."""
        ib, cap = self._ib[id(mesh[0])]; inst = np.asarray(inst, np.float32)
        if len(inst) == 0: return (mesh[0], 0)
        inst = self._inst8(inst)[:cap]; ib.write(inst.tobytes())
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
        """innen: False/0 = Aussenlicht. True oder 0..1 = Innenlicht (weicher Abfall, Randlicht, Schatten des Lichts
        R.lights[0], wenn vorher shadow() aufgerufen wurde); Zwischenwerte blenden ueber. fog = Dunstdichte je m auf Hoehe look['fogZ']."""
        ctx = self.ctx; self.cam, self.zs, self.z0 = cam, zs, z0
        self._auto = None; VPm = cam.VP; eye = np.asarray(cam.eye, float); Tp = np.eye(4); tg = np.asarray(cam.target, float)
        if self.auto_ursprung and cam.dist < 3000.0 and (math.hypot(tg[0], tg[1]) > 1500.0 or (zs == 1.0 and abs(tg[2]) > 500.0)):
            off = np.round(np.array([tg[0], tg[1], tg[2] if zs == 1.0 else 0.0])); Tp[:3, 3] = off
            self._auto = np.eye(4); self._auto[:3, 3] = -off; VPm = cam.VP @ Tp; eye = eye - off
        self._Tp = Tp; inn = float(innen); self.prog["inn"].value = inn; p = self.prog; lk = self.look
        if inn > 0 and self._sh is not None:
            p["shVP"].write((self._sh[0] @ Tp).T.astype("f4").tobytes()); p["shSoft"].value = self._sh[1]; p["shOn"].value = 1.0; self._shfbo[0].use(5)
        else: p["shOn"].value = 0.0
        for k, sfx in ((0, ""), (1, "2")):
            if self._sun[k] is not None:
                p["sunVP" + sfx].write((self._sun[k][0] @ Tp).T.astype("f4").tobytes()); p["sunSoft" + sfx].value = self._sun[k][1]; p["sunOff" + sfx].value = self._sun[k][2]; p["sunOn" + sfx].value = 1.0; self._sunfbo[k][0].use(6 + k)
            else: p["sunOn" + sfx].value = 0.0
        self.ms.use(); self.ms.clear(0, 0, 0, 1)
        ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.CULL_FACE); ctx.disable(moderngl.BLEND)
        e = self.env; sd = np.asarray(e["sunDir"], float); sd /= np.linalg.norm(sd); self._sd = tuple(sd)
        self.fogD = fog if fog is not None else 0.9 / max(cam.dist * 14, 600.0)
        self.ms.depth_mask = False
        sk = self.sky
        sk["iVP"].write(np.linalg.inv(cam.VP).T.astype("f4").tobytes()); sk["eye"].value = tuple(cam.eye)
        for pr in (sk, p):
            pr["sunDir"].value = tuple(sd); pr["sunCol"].value = e["sunCol"]; pr["fogCol"].value = e["fogCol"]; pr["zenith"].value = e["zenith"]
            pr["hazeCol"].value = e.get("hazeCol", (0, 0, 0)); pr["hazeAmt"].value = e.get("hazeAmt", 0.0)
        sk["stars"].value = e["stars"]; sk["amount"].value = sky; sk["wolken"].value = e.get("wolken", 0.0); sk["time"].value = self.time; sk["wolkeCol"].value = e.get("wolkeCol", (1, 1, 1))
        self.skyvao.render()
        self.ms.depth_mask = True
        p["VP"].write(VPm.T.astype("f4").tobytes()); p["eye"].value = tuple(eye)
        p["skyCol"].value = e["skyCol"]; p["gndCol"].value = e["gndCol"]
        p["fogD"].value = self.fogD; p["fogH"].value = lk["fogH"]; p["fogZ"].value = lk["fogZ"] - (Tp[2, 3]); p["time"].value = self.time
        p["zs"].value = zs; p["z0"].value = z0
        L = (self.lights + [((0, 0, 0), 1.0, (0, 0, 0))] * 4)[:4]
        p["pl"].write(np.array([[l[0][0] - Tp[0, 3], l[0][1] - Tp[1, 3], l[0][2] - Tp[2, 3], l[1]] for l in L], "f4").tobytes()); p["plc"].write(np.array([l[2] for l in L], "f4").tobytes())
        lp = self.lprog
        lp["VP"].write(cam.VP.T.astype("f4").tobytes()); lp["res"].value = (self.w, self.h); lp["fscale"].value = float(cam.P[1, 1]); lp["zs"].value = zs; lp["z0"].value = z0

    def draw(self, mesh, M=None, alpha=1.0, emis=1.0, lit=1.0, tint=(0, 0, 0, 0), zs=None, depth_write=True, glow=(0, 0, 0), count=None, sway=0.0, korn=None, stoff=None, weich=0.0):
        if mesh[1] == 0 and id(mesh[0]) in self._ib: return
        vao, n = mesh; p = self.prog; ctx = self.ctx; Au = getattr(self, "_auto", None)
        if Au is not None: M = Au if M is None else Au @ np.asarray(M, float)
        p["M"].write((np.eye(4) if M is None else M).T.astype("f4").tobytes())
        p["sway"].value = sway; p["singen"].value = getattr(self, "singen", 0.0); p["weich"].value = weich; p["korn"].value = self.look["korn"] if korn is None else korn; p["stoff"].value = self.look["stoff"] if stoff is None else stoff
        p["alpha"].value = alpha; p["emis"].value = emis; p["lit"].value = lit; p["flat_tint"].value = tuple(tint); p["addc"].value = tuple(glow)
        p["instanced"].value = n > 0; p["zs"].value = self.zs if zs is None else zs
        if alpha < 0.999:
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

    def line(self, ln, col, width=2.0, alpha=1.0, emis=1.0, meters=False, to=1.0, frm=0.0, dash=0.0, lift=0.0, depth=True, add=False):
        vao, n, total = ln; lp = self.lprog; ctx = self.ctx
        if alpha <= 0.002 or to <= frm: return
        lp["col"].value = tuple(c / 255 for c in col) if max(col) > 1.5 else tuple(col)
        lp["width"].value = width * (1 if meters else QS); lp["meters"].value = meters; lp["alpha"].value = alpha; lp["emis"].value = emis
        lp["s_to"].value = total * to + 1e-3; lp["s_from"].value = total * frm - 1e-3; lp["dash"].value = dash; lp["lift"].value = lift
        ctx.enable(moderngl.BLEND)
        ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE, moderngl.ONE, moderngl.ONE) if add else (moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA, moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA)
        if depth: ctx.enable(moderngl.DEPTH_TEST)
        else: ctx.disable(moderngl.DEPTH_TEST)
        self.ms.depth_mask = False
        vao.render(instances=n)
        if getattr(self, "tiles", None) and to >= 1.0 and frm <= 0.0:
            for Tm in self.tiles: lp["VP"].write((self.cam.VP @ Tm).T.astype("f4").tobytes()); vao.render(instances=n)
            lp["VP"].write(self.cam.VP.T.astype("f4").tobytes())
        self.ms.depth_mask = True; ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND)

    def min_tiefe(self):
        """Kleinster Abstand (m, entlang der Blickachse) im Tiefenbild des zuletzt gerechneten Bildes."""
        d = float(np.frombuffer(self.dep_t.read(), np.float32).min()); n, f = self.cam.near, self.cam.far
        return 2.0 * n * f / (f + n - (d * 2.0 - 1.0) * (f - n))

    def end(self, overlay=None, bloom=1.0, thr=0.75, vig=0.55, fade=1.0):
        ctx = self.ctx; lk = self.look; cam = self.cam
        ctx.copy_framebuffer(self.hdr, self.ms)
        ctx.disable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND)
        (t0, f0), (t1, f1), (t2, f2), (t3, f3) = self.b
        self.dep_t.use(4); P = cam.P; iP = np.linalg.inv(P); src = self.hdr_t
        aoS = lk["ao"]; volS = lk["vol"] if (self._sun[0] is not None or self._sun[1] is not None) else 0.0
        (a0, fa0), (a1, fa1) = self.aoT; (v0, fv0), (v1, fv1) = self.volT; (c0, fc0), (c1, fc1) = self.cmp
        if aoS > 0:
            pa = self.p_ao; fa0.use(); pa["dep"].value = 4; pa["P"].write(P.T.astype("f4").tobytes()); pa["iP"].write(iP.T.astype("f4").tobytes()); pa["rad0"].value = lk["ao_r"]; pa["res"].value = a0.size; self.v_ao.render()
            pb = self.p_aob; pb["tex"].value = 0; pb["dep"].value = 4
            fa1.use(); a0.use(0); pb["dir"].value = (1.0 / a0.size[0], 0); self.v_aob.render()
            fa0.use(); a1.use(0); pb["dir"].value = (0, 1.0 / a0.size[1]); self.v_aob.render()
        if volS > 0:
            pv = self.p_vol; fv0.use(); pv["dep"].value = 4; pv["iVP"].write(np.linalg.inv(cam.VP).T.astype("f4").tobytes()); pv["eye"].value = tuple(cam.eye); pv["sunDir"].value = self._sd
            for k, sfx in ((0, ""), (1, "2")):
                if self._sun[k] is not None: pv["sunVP" + sfx].write(self._sun[k][0].T.astype("f4").tobytes()); pv["sunOn" + sfx].value = 1.0; self._sunfbo[k][0].use(6 + k)
                else: pv["sunOn" + sfx].value = 0.0
            pv["sunTex"].value = 6; pv["sunTex2"].value = 7; pv["fogD"].value = self.fogD; pv["fogH"].value = lk["fogH"]; pv["fogZ"].value = lk["fogZ"]; pv["weit"].value = lk["vol_weit"]; self.v_vol.render()
            self.p_blur["tex"].value = 0
            fv1.use(); v0.use(0); self.p_blur["dir"].value = (1.0 / v0.size[0], 0); self.v_blur.render()
            fv0.use(); v1.use(0); self.p_blur["dir"].value = (0, 1.0 / v0.size[1]); self.v_blur.render()
        dof = lk.get("dof")
        if aoS > 0 or volS > 0 or dof:
            pc = self.p_comp; fc0.use(); self.hdr_t.use(0); a0.use(1); v0.use(2); pc["tex"].value = 0; pc["ao"].value = 1; pc["vol"].value = 2; pc["dep"].value = 4
            pc["aoS"].value = aoS; pc["volS"].value = volS; pc["volCol"].value = tuple(self.env.get("volCol", self.env["sunCol"])); pc["nearP"].value = cam.near; pc["farP"].value = cam.far
            pc["dofF"].value = dof[0] if dof else 1.0; pc["dofK"].value = dof[1] if dof else 0.0; self.v_comp.render(); src = c0
            if dof:
                pd = self.p_dof; pd["tex"].value = 0; pd["px"].value = (1.0 / self.w, 1.0 / self.h)
                fc1.use(); c0.use(0); pd["maxR"].value = dof[2] * QS; self.v_dof.render(); fc0.use(); c1.use(0); pd["maxR"].value = dof[2] * QS * 0.5; self.v_dof.render()
        if self.mb is not None:                               # (VP am Anfang, VP am Ende der Belichtung) - von der Szene je Bild gesetzt
            pm = self.p_mb; (fc1 if src is c0 else fc0).use(); src.use(0); pm["tex"].value = 0; pm["dep"].value = 4; pm["res"].value = (float(self.w), float(self.h)); pm["maxpx"].value = 150.0 * QS
            pm["iVP"].write(np.linalg.inv(cam.VP).T.astype("f4").tobytes()); pm["VPa"].write(np.asarray(self.mb[0]).T.astype("f4").tobytes()); pm["VPb"].write(np.asarray(self.mb[1]).T.astype("f4").tobytes())
            self.v_mb.render(); src = c1 if src is c0 else c0
        f0.use(); src.use(0); self.p_bright["tex"].value = 0; self.p_bright["thr"].value = thr; self.v_bright.render()
        def blur(src_, tmp_f, tmp_t, dst_f, size, k=1.0):
            self.p_blur["tex"].value = 0
            tmp_f.use(); src_.use(0); self.p_blur["dir"].value = (k / size[0], 0); self.v_blur.render()
            dst_f.use(); tmp_t.use(0); self.p_blur["dir"].value = (0, k / size[1]); self.v_blur.render()
        blur(t0, f1, t1, f0, t0.size); blur(t0, f1, t1, f0, t0.size, 2.0)
        f2.use(); t0.use(0); self.p_blur["dir"].value = (0, 0); self.v_blur.render()
        blur(t2, f3, t3, f2, t2.size); blur(t2, f3, t3, f2, t2.size, 2.0)
        if overlay is None: self.over.write(bytes(self.w * self.h * 4))
        else:
            a = np.asarray(overlay, np.uint8)
            pm = a.astype(np.uint16); pm[..., :3] = pm[..., :3] * pm[..., 3:4] // 255
            self.over.write(pm.astype(np.uint8).tobytes())
        self.out.use(); src.use(0); t0.use(1); t2.use(2); self.over.use(3)
        pf = self.p_final; pf["tex"].value = 0; pf["b1"].value = 1; pf["b2"].value = 2; pf["over"].value = 3
        pf["bloom"].value = bloom; pf["vig"].value = vig; pf["fade"].value = fade; pf["belichtung"].value = lk["belichtung"]; pf["kornS"].value = lk["film"]; pf["lift"].value = tuple(lk["lift"]); pf["saett"].value = lk.get("saett", 1.0); pf["kuehl"].value = lk.get("kuehl", 0.0)
        self.bild += 1; pf["seed"].value = float((int(round(self.time * 30)) * 37) % 1000)      # Filmkorn aus der Zeit, nicht aus dem Bildzaehler (reine Funktion von t)
        self.v_final.render()
        raw = self.out.read(components=3)
        return np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3)[::-1]

# ---------------------------------------------------------------------------------------------------------
# Schriftebene: logische Koordinaten 1920x1080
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
        """Kleine Quellen-/Modellzeile unten links."""
        self.text((40, H - 48), s, "Inter-Medium.otf", 20, TEXT, alpha * 0.55, "l", 0.3, shadow=True)

# ---------------------------------------------------------------------------------------------------------
def bild(scene, t):
    """Ein Bild; in einer Ueberblendung (scene.blende(t) -> Anteil der neuen Einstellung) werden beide Einstellungen gerechnet und gemischt."""
    w = scene.blende(t) if hasattr(scene, "blende") else None
    if w is None: return _bild1(scene, t)
    scene._zweig = 0; a = _bild1(scene, t).astype(np.float32); scene._zweig = 1; b = _bild1(scene, t).astype(np.float32); scene._zweig = None
    return (a * (1.0 - w) + b * w + 0.5).astype(np.uint8)


def _bild1(scene, t):
    """Ein Bild mit Bewegungsunschaerfe (Rueckmeldung 28): scene.teilbilder(t) Teilbilder ueber die halbe Bilddauer (Verschluss 180 Grad)
    gemittelt. Ohne schnelle Kamerabewegung ein einziges Bild. Reine Funktion von t. MB=0 schaltet ab."""
    n = int(scene.teilbilder(t)) if hasattr(scene, "teilbilder") and os.environ.get("MB", "1") != "0" else 1
    nah = None
    if hasattr(scene, "nahgrenze") and os.environ.get("NAH", "1") != "0":
        # Tiefenflimmern (Rueckmeldung 28): das Bild einmal mit der festen Nahgrenze rechnen, den kleinsten Abstand im Tiefenbild lesen und,
        # wenn nichts nah vor der Kamera liegt, mit weit hinausgeschobener Nahgrenze neu rechnen. Reine Funktion von t.
        im = scene.frame(t); nah = scene.nahgrenze(t)
        if nah is None and n <= 1: return im
    jit = int(os.environ.get("JIT", "16")) if getattr(scene, "JITTER", False) else 1
    # Globale Vorfilterung (Rueckmeldung 33, Regieplan 2): JIT Abtastungen je Bild auf einem REGELMAESSIGEN Unterpixel-Gitter (g x g Versaetze
    # innerhalb eines Renderpunkts; bei SCALE 2 und JIT 16 also 8 x 8 gleichmaessig verteilte Abtastungen je Ausgabepunkt), danach Lanczos-
    # Verkleinerung. Zufallsartige Versaetze (Halton, Glockenkurve) rauschen an feinen Reihen von Bild zu Bild - gemessen gegen eine Referenz
    # mit 48 Abtastungen kaum besser als 4; das Gitter trifft jede Saeule, jedes Fenster, jede Zinne in jedem Bild gleich oft.
    # FILTER > 0 (Ausgabepunkte) nimmt stattdessen die Glockenkurve. Bewegte Bilder: dieselben Versaetze ueber die Belichtung verteilt.
    sig = float(os.environ.get("FILTER", "0")); nd = statistics.NormalDist(); g_ = max(1, int(round(math.sqrt(jit))))
    def vs(k):
        if sig <= 0:
            k = (k * 7) % (g_ * g_) if g_ % 7 else k % (g_ * g_); return (((k % g_) + 0.5) / g_ - 0.5) / QS, (((k // g_) + 0.5) / g_ - 0.5) / QS      # Reihenfolge gemischt, damit die Zeit-Teilbilder nicht zeilenweise wandern
        hx = sum(((k + 1) >> i & 1) / 2.0 ** (i + 1) for i in range(10)); hy = 0.0; f_ = 1.0 / 3.0; i_ = k + 1
        while i_ > 0: hy += f_ * (i_ % 3); i_ //= 3; f_ /= 3.0
        return tuple(max(-2.0, min(2.0, nd.inv_cdf(min(0.999, max(0.001, h))))) * sig for h in (hx, hy))
    if jit > 1: jit = g_ * g_
    if n <= 1 and jit <= 1: return scene.frame(t, nah)
    m = max(n, jit) if jit > 1 else n; acc = None
    for k in range(m):
        scene.versatz = vs(k) if jit > 1 else (0.0, 0.0)
        if n > 1: scene._tb = t; tk = max(0.0, t + ((k + 0.5) / m - 0.5) * getattr(scene, "VERSCHLUSS", 0.5) / FPS)
        else: tk = t
        im = scene.frame(tk, nah).astype(np.float32); acc = im if acc is None else acc + im
    scene.versatz = (0.0, 0.0); scene._tb = None
    return (acc / m + 0.5).astype(np.uint8)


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
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * QS}x{H * QS}", "-r", str(FPS), "-i", "-",
           *((["-vf", f"scale={W}:{H}:flags=lanczos"]) if QS > 1 and os.environ.get("KLEIN") else []), "-an", "-c:v", "libx264", "-crf", os.environ.get("CRF", "16"), "-preset", os.environ.get("PRESET", "medium"), "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    i0, i1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    for i in range(i0, i1):
        p.stdin.write(np.ascontiguousarray(bild(scene, i / FPS)).tobytes())
        if (i - i0) % 150 == 0: print(f"  Bild {i - i0}/{i1 - i0}  {time.time() - st:.0f} s", flush=True)
    p.stdin.close()
    if p.wait() != 0: sys.exit("ffmpeg fehlgeschlagen")
    print(f"fertig {out}, {i1 - i0} Bilder, {time.time() - st:.0f} s")
