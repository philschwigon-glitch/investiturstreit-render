"""Baut data/gelaende.npz aus Hoehenkacheln (AWS/Mapzen Terrarium, Zoom 14, heutige Oberflaeche).
Aufruf: python3 code/prep.py ROHORDNER   (Kacheln dem_14_X_Y.png)
Projektion: Meter um den Felsendom (LAT0, LON0), x Ost, y Nord. Raster 10 m, Ausschnitt +-3,2 km."""
import glob, math, os, re, sys
import numpy as np
from PIL import Image
LAT0, LON0 = 31.7780, 35.2354
MX, MY = 111320.0 * math.cos(math.radians(LAT0)), 110900.0
def xy(lat, lon): return (lon - LON0) * MX, (lat - LAT0) * MY
def main(roh):
    T = {}
    for f in glob.glob(os.path.join(roh, "dem_14_*.png")):
        x, y = map(int, re.findall(r"_(\d+)_(\d+)\.png", f)[0]); a = np.asarray(Image.open(f).convert("RGB"), float)
        T[(x, y)] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    xs = sorted({k[0] for k in T}); ys = sorted({k[1] for k in T})
    big = np.concatenate([np.concatenate([T[(x, y)] for x in xs], 1) for y in ys], 0); n = 2 ** 14
    def px(lat, lon):
        return ((lon + 180) / 360 * n - xs[0]) * 256, ((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - ys[0]) * 256
    R, D = 3200.0, 10.0; g = np.arange(-R, R + 1, D); X, Y = np.meshgrid(g, g)
    lat = LAT0 + Y / MY; lon = LON0 + X / MX
    u = (lon + 180) / 360 * n * 256 - xs[0] * 256; v = (1 - np.arcsinh(np.tan(np.radians(lat))) / math.pi) / 2 * n * 256 - ys[0] * 256
    u0 = np.floor(u).astype(int); v0 = np.floor(v).astype(int); fu = u - u0; fv = v - v0
    Z = big[v0, u0] * (1 - fu) * (1 - fv) + big[v0, u0 + 1] * fu * (1 - fv) + big[v0 + 1, u0] * (1 - fu) * fv + big[v0 + 1, u0 + 1] * fu * fv
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "gelaende.npz")
    np.savez_compressed(out, z=Z.astype(np.float32), r=R, d=D); print(out, Z.shape, Z.min(), Z.max())
if __name__ == "__main__": main(sys.argv[1])
