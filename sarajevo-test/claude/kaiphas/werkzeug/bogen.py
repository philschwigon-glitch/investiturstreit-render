"""Kontaktbogen der Ankerwoerter und Bildstreifen an den Kartenblenden aus einer fertigen Pruefversion (Rueckmeldung 30).
Die Ankerzeiten stehen im Kopf von code/c00_hof.py ("wort 12.34 | ..."). Aufruf: python3 werkzeug/bogen.py VIDEO AUSGABEORDNER KUERZEL"""
import sys, os, re, subprocess
from PIL import Image, ImageDraw
v, out, kz = sys.argv[1], sys.argv[2], sys.argv[3]; W = os.path.dirname(os.path.abspath(__file__))
def bild(t, w=480):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-vf", f"scale={w}:-2", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    import io; return Image.open(io.BytesIO(r)).convert("RGB")
kopf = "".join(l for l in open(os.path.join(W, "..", "code", "c00_hof.py")).read().splitlines(True)[:12] if l.startswith("# "))
anker = [(float(z), w.strip()) for w, z in re.findall(r"([A-Za-z0-9,' ]+?) (\d+\.\d+)(?: \||\n|$)", kopf)]
def blatt(liste, name, sp=6, w=480):
    ims = [bild(t + 0.04, w) for t, _ in liste]; h = ims[0].size[1]; z = -(-len(ims) // sp); o = Image.new("RGB", (w * sp, (h + 22) * z), (16, 16, 16)); d = ImageDraw.Draw(o)
    for i, (im, (t, s)) in enumerate(zip(ims, liste)): x, y = i % sp * w, i // sp * (h + 22); o.paste(im, (x, y + 22)); d.text((x + 6, y + 5), f"{t:.2f}  {s}", fill=(255, 220, 90))
    o.save(os.path.join(out, name), quality=88); print(name, len(ims), "Bilder")
blatt(anker, f"kontaktbogen-anker-{kz}.jpg")
streifen = [("Karte ein", 54.6, 55.6), ("Karte aus / Schnitt", 60.9, 61.3), ("Boegen ein", 9.0, 12.6), ("Aegypten-Bogen", 73.2, 74.8), ("Fenster / Einflug", 39.3, 40.5)]
blatt([(a + (b - a) * k / 5, s) for s, a, b in streifen for k in range(6)], f"streifen-blenden-{kz}.jpg")
