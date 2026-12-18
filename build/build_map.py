import json, sys, os
here = sys.argv[1]
sys.path.insert(0, here)
from stops import DAYS, HOTEL, HNL
routes = json.load(open(os.path.join(here, "routes.json")))
days = [dict(key=d["key"], label=d["label"], area=d["area"], start=d["start"], end=d["end"],
             route=routes[d["key"]],
             stops=[dict(time=s[0], name=s[1], lat=s[2], lng=s[3], type=s[4], fixed=s[5]) for s in d["stops"]])
        for d in DAYS]
data = dict(hotel=dict(name=HOTEL[0], lat=HOTEL[1], lng=HOTEL[2]), hnl=dict(name=HNL[0], lat=HNL[1], lng=HNL[2]), days=days)
html = open(os.path.join(here, "template.html")).read().replace("__DATA__", json.dumps(data, ensure_ascii=False))
open(sys.argv[2], "w").write(html)
print("wrote", sys.argv[2], len(html), "bytes")
