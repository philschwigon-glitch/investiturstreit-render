"""Flimmermass je Bildkachel in 1080p mit Ausgleich der Kamerabewegung (Rueckmeldung 33, Regieplan Schritt 1).
Aufruf: python3 werkzeug/flimmer_kachel.py VIDEO AUSGABE-PRAEFIX [a-b ...]      (ohne Fenster: die ganze Datei als ein Fenster)
        Umgebung: KACHEL (64), SCHWELLE (6 Graustufen), GRENZE (Bestehen: schlimmste Kachel hoechstens so viel Prozent), CLIP=0 ohne Heatmap-Clip.
Verfahren: Je Bild t werden das Bild davor und das danach mit dichtem optischem Fluss (Farneback) auf t gezogen. Flimmern ist, was dann
uebrig bleibt und im naechsten Bild zurueckspringt (Ausgangspunkt: Umkehrmass im Kachel-Prototyp der Regie, quellen/rueckmeldung-33-messung): e = |B(t) - (V + N) / 2| - |V - N| / 2 (V, N = bewegungsausgeglichene Nachbarn). Eine
ruhige, nur verschobene Flaeche gibt 0, eine echte Bewegung (V != N) wird abgezogen, eine Kante, die von Bild zu Bild an- und ausgeht, bleibt.
Kachelwert = Anteil der Bildpunkt-Bilder der Kachel mit e > SCHWELLE in Prozent. Ausgabe je Fenster: schlimmste Kachel (Wert, Lage), Zahl der
Kacheln ueber GRENZE, Mittel; dazu PRAEFIX-a.jpg (Bild + Kachelkarte) und PRAEFIX-a.mp4 (Clip, Flimmern je Bildpunkt eingefaerbt)."""
import sys, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw
v, pre = sys.argv[1], sys.argv[2]; W, H = 1920, 1080; K = int(os.environ.get("KACHEL", 64)); S_ = float(os.environ.get("SCHWELLE", 6)); G = float(os.environ.get("GRENZE", 3.0)); TOL = float(os.environ.get("TOL", 0.15))
dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout or 0)
fen = [tuple(map(float, x.split("-"))) for x in sys.argv[3:]] or [(0.0, dauer)]
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
def zieh(q, ziel, zf):
    """q auf ziel ziehen (Fluss ziel -> q, in halber Aufloesung gerechnet). -> gezogenes Bild, Fluss"""
    f = cv2.calcOpticalFlowFarneback(cv2.resize(ziel, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.resize(q, (W // 2, H // 2), interpolation=cv2.INTER_AREA), None, 0.5, 4, 21, 3, 7, 1.5, 0)
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR) * 2.0
    return cv2.remap(zf, gx + f[..., 0], gy + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), f
for a, b in fen:
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", v, "-vf", f"scale={W}:{H}:flags=bicubic", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    F = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, H, W, 3); n = len(F)
    if n < 3: print("%.2f-%.2f: zu kurz" % (a, b)); continue
    g8 = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in F]; gf = [cv2.GaussianBlur(g.astype(np.float32), (0, 0), 0.8) for g in g8]      # leicht geglaettet: sonst zaehlt der Schaerfeverlust beim Verschieben als Flimmern
    ny, nx = H // K, W // K; cnt = np.zeros((ny, nx)); gez = np.zeros((ny, nx)); summe = np.zeros((H, W), np.float32); clip = None
    if os.environ.get("CLIP", "1") != "0":
        clip = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W // 2}x{H // 2}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "%s-%g.mp4" % (pre, a)], stdin=subprocess.PIPE)
    glatt = np.zeros((H, W), np.float32)
    for t in range(1, n - 1):
        (V, fv), (N, fn) = zieh(g8[t - 1], g8[t], gf[t - 1]), zieh(g8[t + 1], g8[t], gf[t + 1])
        e = np.abs(gf[t] - 0.5 * (V + N)) - 0.5 * np.abs(V - N)
        # Gegenprobe (gleichmaessig verschobenes Standbild muss 0 ergeben): was ein Registrierungsfehler von TOL Bildpunkten an einer Kante
        # erklaeren wuerde, zaehlt nicht - Flimmern muss groesser sein als TOL x Kantensteilheit.
        e -= TOL * np.hypot(cv2.Sobel(gf[t], cv2.CV_32F, 1, 0, ksize=3) / 8.0, cv2.Sobel(gf[t], cv2.CV_32F, 0, 1, ksize=3) / 8.0); e[:8] = 0; e[-8:] = 0; e[:, :8] = 0; e[:, -8:] = 0
        # Laufende Menschen sind kein Flimmern: wo sich etwas gegen seine Umgebung bewegt (Fluss weicht um mehr als 0,7 Bildpunkte je Bild vom
        # grossraeumigen Fluss ab), wird nicht gezaehlt (Maske um 6 Bildpunkte geweitet).
        ab = np.maximum(np.linalg.norm(fn - cv2.blur(fn, (97, 97)), axis=2), np.linalg.norm(fv - cv2.blur(fv, (97, 97)), axis=2))
        geht = cv2.dilate((ab > 0.7).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0; e[geht] = 0
        m = e > S_; summe += m; cnt += m[:ny * K, :nx * K].reshape(ny, K, nx, K).mean((1, 3)); gez += (~geht)[:ny * K, :nx * K].reshape(ny, K, nx, K).mean((1, 3))
        if clip:
            glatt = np.maximum(glatt * 0.8, np.clip(e, 0, None)); w = np.clip(glatt / (3 * S_), 0, 1)[::2, ::2, None]
            bild = F[t][::2, ::2].astype(np.float32) * 0.55 * (1 - w) + np.array([255, 30, 200], np.float32) * w; clip.stdin.write(bild.astype(np.uint8).tobytes())
    if clip: clip.stdin.close(); clip.wait()
    proz = np.where(gez > 0.25 * (n - 2), 100.0 * cnt / np.maximum(gez, 1e-6), 0.0);      # Kacheln, die fast ganz aus Gehenden bestehen, zaehlen nicht
    j, i = np.unravel_index(np.argmax(proz), proz.shape)
    print("%.2f-%.2f  schlimmste Kachel %.2f %% bei x %d, y %d | Kacheln ueber %g %%: %d von %d | Mittel %.3f %% | %s" % (a, b, proz[j, i], i * K, j * K, G, (proz > G).sum(), proz.size, proz.mean(), "BESTANDEN" if proz[j, i] <= G else "NICHT BESTANDEN"), flush=True)
    # Karte: mittleres Bild, daneben je Kachel der Wert (0 .. 3 x GRENZE), schlimmste Kacheln umrandet
    mitte = Image.fromarray(F[n // 2]); d = ImageDraw.Draw(mitte)
    hm = np.clip(proz / (3 * G), 0, 1); karte = np.zeros((H, W, 3), np.uint8); kk = np.kron(hm, np.ones((K, K)))
    karte[:ny * K, :nx * K, 0] = (255 * kk).astype(np.uint8); karte[:ny * K, :nx * K, 1] = (60 * kk).astype(np.uint8); karte[:ny * K, :nx * K, 2] = (200 * kk).astype(np.uint8)
    for jj, ii in zip(*np.where(proz > G)): d.rectangle((ii * K, jj * K, ii * K + K - 1, jj * K + K - 1), outline=(255, 30, 200), width=2)
    Image.fromarray(np.concatenate([np.asarray(mitte), karte], 1)).resize((1920, 540)).save("%s-%g.jpg" % (pre, a), quality=88)
