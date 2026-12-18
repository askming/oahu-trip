import json, sys, time, subprocess
sys.path.insert(0, sys.argv[1])
from stops import DAYS, HOTEL, HNL
P = {"HOTEL": HOTEL, "HNL": HNL}
out = {}
for d in DAYS:
    pts = [P[d["start"]][1:]] + [(s[2], s[3]) for s in d["stops"]] + [P[d["end"]][1:]]
    # drop consecutive duplicates (e.g. hotel -> hotel)
    dedup = [pts[0]] + [p for i, p in enumerate(pts[1:], 1) if p != pts[i-1]]
    coords = ";".join(f"{lng},{lat}" for lat, lng in dedup)
    url = f"https://router.project-osrm.org/route/v1/driving/{coords}?overview=full&geometries=geojson&steps=true"
    r = json.loads(subprocess.run(["curl", "-sS", "-m", "30", "-A", "trip-map-builder", url],
                                  check=True, capture_output=True, text=True).stdout)
    rt = r["routes"][0]
    out[d["key"]] = dict(geometry=[[c[1], c[0]] for c in rt["geometry"]["coordinates"]],
                         legs=[round(l["duration"]/60) for l in rt["legs"]],
                         leg_geoms=[[[c[1], c[0]] for st in l["steps"] for c in st["geometry"]["coordinates"]] for l in rt["legs"]],
                         total_min=round(rt["duration"]/60), km=round(rt["distance"]/1000))
    print(d["label"], out[d["key"]]["total_min"], "min", out[d["key"]]["km"], "km", out[d["key"]]["legs"])
    time.sleep(1)
json.dump(out, open(sys.argv[2], "w"))
