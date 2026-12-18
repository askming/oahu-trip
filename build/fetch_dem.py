# Fetch AWS Terrarium elevation tiles for Oahu and resample to a regular grid.
import math, os, sys, json, base64, subprocess
import numpy as np
from PIL import Image
tiles_dir, out = sys.argv[1], sys.argv[2]
Z = 11
LON0, LON1, LAT0, LAT1 = -158.32, -157.60, 21.22, 21.76   # west, east, south, north
W, H = 300, 225
def tx(lon): return (lon + 180) / 360 * 2**Z
def ty(lat): r = math.radians(lat); return (1 - math.log(math.tan(r) + 1/math.cos(r)) / math.pi) / 2 * 2**Z
x0, x1 = int(tx(LON0)), int(tx(LON1)); y0, y1 = int(ty(LAT1)), int(ty(LAT0))
mosaic = np.zeros(((y1-y0+1)*256, (x1-x0+1)*256), dtype=np.float32)
for x in range(x0, x1+1):
    for y in range(y0, y1+1):
        p = os.path.join(tiles_dir, f"{Z}_{x}_{y}.png")
        if not os.path.exists(p):
            subprocess.run(["curl", "-sS", "-m", "30", "-o", p, f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png"], check=True)
        a = np.asarray(Image.open(p).convert("RGB"), dtype=np.float32)
        e = a[..., 0]*256 + a[..., 1] + a[..., 2]/256 - 32768
        mosaic[(y-y0)*256:(y-y0+1)*256, (x-x0)*256:(x-x0+1)*256] = e
grid = np.zeros((H, W), dtype=np.float32)
for j in range(H):
    lat = LAT1 - (LAT1-LAT0) * j/(H-1)
    py = (ty(lat) - y0) * 256
    for i in range(W):
        lon = LON0 + (LON1-LON0) * i/(W-1)
        px = (tx(lon) - x0) * 256
        ix, iy = int(px), int(py); fx, fy = px-ix, py-iy
        v = (mosaic[iy, ix]*(1-fx)*(1-fy) + mosaic[iy, ix+1]*fx*(1-fy) + mosaic[iy+1, ix]*(1-fx)*fy + mosaic[iy+1, ix+1]*fx*fy)
        grid[j, i] = v
g = np.clip(grid, -200, 1300).round().astype("<i2")
json.dump(dict(W=W, H=H, lon0=LON0, lon1=LON1, lat0=LAT0, lat1=LAT1, data=base64.b64encode(g.tobytes()).decode()), open(out, "w"))
print("tiles", (x1-x0+1)*(y1-y0+1), "grid", W, H, "max elev", grid.max().round(), "land cells", int((grid > 0).sum()))
