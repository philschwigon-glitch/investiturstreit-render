import sys, time; sys.path.insert(0, '.')
from PIL import Image
import drei, lechfeld as LF, gemein as KG, numpy as np
from drei import Cam, Overlay
t0=time.time(); R = drei.Renderer(); W = LF.Lechfeld(R); print('bau', round(time.time()-t0,1))
def regen(o, t, staerke=1.0, seed=3):
    r = np.random.default_rng(seed)
    for i in range(int(420 * staerke)):
        x = r.uniform(-100, 2020); y = (r.uniform(0, 1300) + t * r.uniform(1500, 2100)) % 1300 - 110; L = r.uniform(26, 60); o.line([(x, y), (x - 0.16 * L, y + L)], (205, 212, 225), 1.3, 0.16 * r.uniform(0.5, 1.0))
def lbild(p, az, el=8, dist=6.0, hoch=1.1, fov=24, t=12.0, messe=False, na=0.0, sti='tag'):
    lc = KG.lupencam(p, az, el, dist, hoch, fov); W.licht(na, sti); W.schatten(messe, center=(p[0], p[1], 0), radius=60.0); W.bild(lc, t, messe=messe, nacht=na, rauch=False, fog=0.0002); a = R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0); h, w = a.shape[:2]; return Image.fromarray(a[:, (w-h)//2:(w-h)//2+h])
MS = LF.MSTR; gx, gy = LF.AUSG
V = {  # Ziel, Abstand, az, el, fov, messe, nacht, t, Schattenmitte/-radius, Regen, Lupen [(Ort, az, el, dist, hoch, Mitte, r, Titel, Unter, Seite)]
 'a_totale': ((40, 60, 10), 520, 172, 16, 40, 0, 0, 12, ((60, -200, 0), 800), 0, []),
 'b_ankunft': ((MS, -440, 0), 120, 196, 27, 36, 0, 0, 96, ((MS, -470, 0), 300), 1, [(W.franz_p, 285, 9, 9.5, 1.2, (1560, 300), 170, "PRISONERS OF WAR", "FRENCH · LECHFELD", "l")]),
 'c_ausgabe': ((gx + 16, gy, 0), 80, 318, 33, 30, 0, 0, 12, ((gx, gy, 0), 250), 0, [((gx + 7.6, gy, 0), 12, 11, 7.6, 1.2, (1500, 320), 230, "WENZL", "GEWEHR 98", "l")]),
 'd_graben': ((-1985, 600, 0), 190, 330, 27, 36, 0, 0, 150, ((-1985, 600, 0), 300), 0, [(W.hof_p, None, 8, 7.2, 1.15, (380, 330), 170, "GRABEN", "QUARTERS", "r")]),
 'e_messe': ((32, 44, 4), 160, 178, 19, 36, 1, 0, 12, ((30, 30, 0), 330), 0, [(W.pfarrer, 187, 4, 6.5, 1.3, (1560, 330), 230, "DIVISIONAL CHAPLAIN", "FIELD SERVICE", "l")]),
 'f_stricke': ((18, 84, 0), 62, 338, 30, 34, 1, 0, 12, ((30, 60, 0), 200), 0, [(W.strick, 14, 7, 4.6, 1.1, (1540, 320), 230, "A NOOSE", "FOR EVERY THREE MEN", "l")]),
 'g_schiessen':((640, -672, 0), 260, 60, 22, 36, 0, 0, 12, ((650, -670, 0), 400), 0, []),
 'h_nacht': ((520, -140, 0), 190, 250, 15, 36, 0, 0.8, 200, ((500, -140, 0), 500), 0, []),
 'k_heide': ((880, 150, 0), 120, 205, 24, 36, 0, 0, 30, ((880, 150, 0), 300), 0, [((W.leben.herde(30)[0] - 34, W.leben.herde(30)[1] - 12, 0), 262, 8, 6.2, 1.1, (1560, 300), 170, "SHEPHERD", "LECHFELD HEATH", "l")]),
 'l_flur': ((-420, -215, 0), 110, 215, 26, 36, 0, 0, 30, ((-400, -200, 0), 400), 0, [((W.leben.pflug(30)[0] + 0.2 * W.leben.pflug(30)[2], W.leben.pflug(30)[1], 0), 20, 9, 14.5, 1.0, (380, 300), 170, "AUTUMN PLOUGHING", None, "r")]),
 'm_bahnhof': ((-185, 600, 0), 150, 300, 24, 36, 0, 0, 62, ((-150, 560, 0), 350), 0, []),
 'n_flieger': (W.leben.flieger(30)[:3], 150, 210, 28, 36, 0, 0, 30, ((900, -300, 0), 700), 0, []),
 'o_traenke': ((-8, -40, 0), 70, 20, 30, 34, 0, 0, 30, ((0, -40, 0), 200), 0, [(W.traenke_p, 35, 9, 12.0, 1.2, (1560, 300), 170, "WATERING THE HORSES", None, "l")]),
 'q_hof': ((W.hof_p[0] + 14, W.hof_p[1] + 4, 0), 75, 300, 26, 34, 0, 0, 150, ((W.hof_p[0], W.hof_p[1], 0), 150), 0, []),
 'r_baracke': ((MS - 20, -300, 0), 62, 140, 28, 34, 0, 0, 30, ((MS, -300, 0), 150), 0, []),
 's_massiv': ((0, 330, 0), 110, 200, 28, 34, 0, 0, 30, ((0, 330, 0), 250), 0, []),
 'u_nacht_graben': ((-1985, 600, 0), 190, 330, 27, 36, 0, 0.85, 150, ((-1985, 600, 0), 300), 0, []),
 'v_nacht_lager': ((MS, -440, 0), 150, 196, 27, 36, 0, 0.85, 96, ((MS, -470, 0), 300), 0, []),
 'i_kueche': ((300, -260, 0), 150, 200, 24, 36, 0, 0, 40, ((300, -330, 0), 400), 0, [(W.kueche_p, 60, 8, 8.0, 1.1, (1560, 300), 170, "FIELD KITCHEN", None, "l")]),
}
import math
for n in (sys.argv[2:] or V):
    tg, d, az, el, fv, ms, na, t, (sc, sr), rg, LU = V[n]; cam = Cam(tg, d, az, el, fv); L = []
    for (p, laz, lel, ld, lh, mi, rr, ti, un, se) in LU:
        if laz is None: h_ = min(W.hoefe, key=lambda q: abs(q[0] - p[0]) + abs(q[1] - p[1])); laz = math.degrees(math.atan2(h_[2] - h_[0], h_[3] - h_[1])) + 82
        L.append((lbild(p, laz, lel, ld, lh, t=t, messe=bool(ms), na=na, sti='regen' if rg else 'abend' if ms else 'tag'), p, mi, rr, ti, un, se))
    W.licht(na, 'regen' if rg else 'abend' if ms else 'tag'); W.schatten(bool(ms), center=sc, radius=sr); W.bild(cam, t, messe=bool(ms), nacht=na, dritte=1.0 if n == 'f_stricke' else 0.0); o = Overlay(cam)
    if rg: regen(o, t)
    for (lb, p, mi, rr, ti, un, se) in L:
        an = cam.px((p[0], p[1], p[2] + 1.2)); KG.lupe(o, lb, mi, rr, anker=(an[0], an[1]), titel=ti, unter=un, seite=se)
    Image.fromarray(R.end(o.im if o.used else None, bloom=0.4, thr=1.0, vig=0.3, fade=1.0)).resize((1280,720), Image.LANCZOS).save(f"{sys.argv[1]}/{n}.jpg", quality=90)
print('fertig', round(time.time()-t0,1))
