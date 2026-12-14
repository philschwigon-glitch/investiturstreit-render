"""Flimmern an einem fertigen Video messen: python3 flimmer.py VIDEO START DAUER [VERGLEICHSVIDEO]
Mass: zweite Differenz in der Zeit (Bild t gegen das Mittel seiner Nachbarn) bei 960x540 grau, je Sekunde gemittelt, dazu der Anteil der
Bildpunkte ueber 12 Graustufen. Eine ruhige Fahrt gibt kleine Werte, Flimmern (Punkt wechselt hell-dunkel-hell) grosse. Mit Vergleichsvideo
(gleiche Kamera, gleiche Zeiten) steht das Verhaeltnis daneben. Grenze der Messung: schnelle Bewegung zaehlt mit - nur gleiche Stellen vergleichen."""
import sys, subprocess, numpy as np

def lies(v, a, d):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", v, "-vf", "scale=960:540,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 540, 960).astype(np.float32)

def mass(B):
    z = np.abs(B[1:-1] - 0.5 * (B[:-2] + B[2:])); return z.mean((1, 2)), (z > 12).mean((1, 2)) * 100

if __name__ == "__main__":
    v, a, d = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); m, p = mass(lies(v, a, d)); m2 = p2 = None
    if len(sys.argv) > 4: m2, p2 = mass(lies(sys.argv[4], a, d))
    for s in range(0, len(m), 30):
        z = f"{a + s / 30:7.1f} s  Mass {m[s:s + 30].mean():5.2f}  Punkte>12: {p[s:s + 30].mean():5.2f} %"
        if m2 is not None and s < len(m2): z += f"   Vergleich {m2[s:s + 30].mean():5.2f} / {p2[s:s + 30].mean():5.2f} %"
        print(z)
