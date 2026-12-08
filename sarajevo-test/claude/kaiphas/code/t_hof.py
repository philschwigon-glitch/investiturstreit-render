import math, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import hof as H, tempel as T
class S:
    name, out, DUR = "t-hof", "t-hof.mp4", 10.0
    def __init__(s):
        t0 = time.time(); s.R = Renderer(); s.h = H.Hof(s.R); print("Aufbau", round(time.time() - t0, 1), "s, Menge", s.h.n_menge, flush=True)
    def frame(s, t):
        K = [(0, (0, -40, 0, 620, 330, 34)), (1, (0, -100, 2, 260, 20, 14)), (2, (T.KAIPHAS[0] + 2, T.KAIPHAS[1] + 0.5, 1.3, 8, 250, 6)), (3, (T.KAIPHAS[0] + 30, T.KAIPHAS[1] - 20, 10, 75, 235, -8)),
             (4, (-90, 262, 20, 230, 320, 22)), (5, (0, 0, 0, 3600, 300, 30))]
        v = K[int(t)][1]; cam = Cam(v[:3], v[3], v[4], v[5], 38)
        s.h.licht(cam); t0 = time.time(); s.R.begin(cam, fog=0.9 / max(cam.dist * 9, 2500.0)); s.h.draw(cam, t, blick=1.0 if t > 2 else 0.0, glut_posten=1.0 if t == 3 else 0.0)
        im = s.R.end(None, bloom=0.5); print("Bild", t, round(time.time() - t0, 2), "s", flush=True); return im
if __name__ == "__main__": run(S())
