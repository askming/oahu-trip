import json, sys, os
here = sys.argv[1]
sys.path.insert(0, here)
from stops import DAYS, HOTEL, HNL, DETAILS
routes = json.load(open(os.path.join(here, "routes.json")))
dem = json.load(open(os.path.join(here, "dem.json")))
days = [dict(key=d["key"], label=d["label"], area=d["area"], start=d["start"], end=d["end"], route=routes[d["key"]],
             stops=[dict(time=s[0], name=s[1], lat=s[2], lng=s[3], type=s[4], fixed=s[5], info=DETAILS.get(s[1], ('', [], []))[0], tips=DETAILS.get(s[1], ('', [], []))[1], nearby=DETAILS.get(s[1], ('', [], []))[2]) for s in d["stops"]]) for d in DAYS]
pois_path = os.path.join(here, "pois.json")
pois = json.load(open(pois_path)) if os.path.exists(pois_path) else []
data = dict(hotel=dict(name=HOTEL[0], lat=HOTEL[1], lng=HOTEL[2]), hnl=dict(name=HNL[0], lat=HNL[1], lng=HNL[2]), days=days, pois=[{k: p[k] for k in ('name', 'cat', 'area', 'lat', 'lng', 'review', 'tips')} for p in pois])
missing = [s[1] for d in DAYS for s in d['stops'] if s[4] != 'logistics' and s[1] not in DETAILS]
print('stops without details:', missing)
html = open(os.path.join(here, "template3d.html")).read()
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__DEM__", json.dumps(dem))
open(sys.argv[2], "w").write(html)
print("wrote", sys.argv[2], len(html), "bytes")
