import sys, time, math; sys.path.insert(0, '.')
from PIL import Image
import drei, lechfeld as LF, gemein as KG, numpy as np
AZ = float(sys.argv[2]) if len(sys.argv) > 2 else 318; HZ = float(sys.argv[3]) if len(sys.argv) > 3 else 195
R = drei.Renderer(); W = LF.Lechfeld(R)
def lb(p, az, t, el=9, dist=6.6, hoch=1.2, fov=24):
    lc = KG.lupencam(p, az, el, dist, hoch, fov); W.licht(0); W.schatten(False, center=(p[0], p[1], 0), radius=60.0); W.bild(lc, t, rauch=False, fog=0.0002); a = R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; return Image.fromarray(a[:, (w-h)//2:(w-h)//2+h]).resize((400, 400))
gx, gy = LF.AUSG; h_ = min(W.hoefe, key=lambda q: abs(q[0] - W.hof_p[0]) + abs(q[1] - W.hof_p[1])); haz = HZ - math.degrees(W.hof_wk)
T = [0, 1.5, 3, 4.5, 6, 7.5, 9]
im = Image.new('RGB', (400 * len(T), 1200))
t0 = time.time()
for i, t in enumerate(T):
    im.paste(lb((gx + 7.5, gy, 0), AZ, t * 1.4 + 0.4, 9, 5.2, 1.12), (i * 400, 0))
    im.paste(lb(W.hof_p, haz, t * 0.8 - 1.0 + 0.5, 8, 7.2, 1.15), (i * 400, 400))
    sp = W.leben.schaefer_ort(t + 0.5); im.paste(lb(sp, 262, t + 0.5, 8, 6.2, 1.1), (i * 400, 800))
print('je Bild', (time.time() - t0) / 21); im.save(sys.argv[1], quality=88)
