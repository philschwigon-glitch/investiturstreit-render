"""Bewegungstest Lechfeld (12 s, kein Teil des Films): drei Einstellungen von oben mit je einer Lupen-Handlung –
0–4 s Quartier in Graben, 4–8 s Gewehrausgabe, 8–12 s Schaefer auf der Heide. Prueft Bewegung, Lupen, Licht, Flimmern."""
import math
import numpy as np
from PIL import Image
import drei, gemein as KG, lechfeld as LF
from drei import Cam, Overlay, ramp, ease

class Szene:
    name = "x_lechfeld_test"; A0 = 0.0; DUR = 12.0; out = "x_lechfeld_test.mp4"
    def __init__(self):
        self.R = drei.Renderer(); self.W = W = LF.Lechfeld(self.R); gx, gy = LF.AUSG
        h_ = min(W.hoefe, key=lambda q: abs(q[0] - W.hof_p[0]) + abs(q[1] - W.hof_p[1])); self.haz = math.degrees(math.atan2(h_[2] - h_[0], h_[3] - h_[1])) + 82
        self.gx, self.gy = gx, gy
    def lbild(self, p, az, el, dist, hoch, t):
        R, W = self.R, self.W; lc = KG.lupencam(p, az, el, dist, hoch, 24); W.schatten(False, center=(p[0], p[1], 0), radius=60.0); W.bild(lc, t, rauch=False, fog=0.0002)
        a = R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
    def frame(self, t):
        R, W = self.R, self.W; W.licht(0.0, "tag")
        if t < 4.0:
            u = t / 4.0; cam = Cam((-1985, 600 - 8 * u, 0), 190 - 14 * u, 330 + 5 * u, 27, 36); sc = ((-1985, 600, 0), 300); tw = 149.0 + t
            lu = (W.hof_p, self.haz, 8, 7.2, 1.15, (390, 330), "GRABEN", "QUARTERS", "r", tw); a = ramp(t, 0.5, 1.2) * (1 - ramp(t, 3.5, 3.9)); fade = KG.blende(t, 0.0, 4.0, 0.3)
        elif t < 8.0:
            u = (t - 4.0) / 4.0; cam = Cam((self.gx + 16, self.gy, 0), 80 - 6 * u, 318 - 5 * u, 33, 30); sc = ((self.gx, self.gy, 0), 250); tw = 9.0 + (t - 4.0)
            lu = ((self.gx + 7.6, self.gy, 0), 12, 11, 7.6, 1.2, (1500, 330), "WENZL", "GEWEHR 98", "l", tw); a = ramp(t, 4.5, 5.2) * (1 - ramp(t, 7.5, 7.9)); fade = KG.blende(t, 4.0, 8.0, 0.3)
        else:
            u = (t - 8.0) / 4.0; tw = 30.0 + (t - 8.0); hx, hy = W.leben.herde(tw); cam = Cam((hx, hy, 0), 120 - 8 * u, 205 + 5 * u, 24, 36); sc = ((hx, hy, 0), 300)
            sp = W.leben.schaefer_ort(tw); lu = ((sp[0], sp[1], 0), 262, 8, 6.2, 1.1, (1560, 320), "SHEPHERD", "LECHFELD HEATH", "l", tw); a = ramp(t, 8.5, 9.2) * (1 - ramp(t, 11.5, 11.9)); fade = KG.blende(t, 8.0, 12.0, 0.3)
        p, laz, lel, ld, lh, mi, ti, un, se, tw = lu; lb = self.lbild(p, laz, lel, ld, lh, tw) if a > 0 else None
        W.schatten(False, center=sc[0], radius=sc[1]); W.bild(cam, tw); o = Overlay(cam)
        if lb is not None: KG.lupe(o, lb, mi, 200, anker=cam.px(p), titel=ti, unter=un, seite=se, ein=ease(a))
        return R.end(o.im if o.used else None, bloom=0.4, thr=1.0, vig=0.3, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
