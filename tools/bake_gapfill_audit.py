#!/usr/bin/env python3
"""Completeness-audit gap-fill (2026-12-15): zoning sources the held-back
pass did not reach + OSM hydro for hydro-zero regions. Merges into
data/<slug>.json, existing features untouched, idempotent per source id,
budget <=900 KB/region. Provenance in each file's sources.
Raw GeoJSON cached in /tmp/hm-audit/cache for source-repo gap-fill.
"""
import json, math, sys, time
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bake_layers import dp, ENDPOINTS, UA
from bake_heldback import fetch_arcgis, geom_to_runs

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path("/tmp/hm-audit/cache"); CACHE.mkdir(parents=True, exist_ok=True)
BUDGET = 900_000

# id, label, theme, kind, url, regions, fetch_cap, keep_cap, tol
S = [
 ("us-wa-tacoma-zoning-districts","City of Tacoma Zoning Districts (ArcGIS)","landuse","zoning",
  "https://services3.arcgis.com/SCwJH1pD8WSn5T5y/arcgis/rest/services/Zoning_Districts/FeatureServer/0",["anchor-field"],8000,1400,25),
 ("us-or-framework-zoning","Oregon Framework Zoning, OR_FRAMEWORK (ArcGIS)","landuse","zoning",
  "https://services8.arcgis.com/8PAo5HGmvRMlF2eU/arcgis/rest/services/Zoning/FeatureServer/0",["gloamharbor"],1200,1200,30),
 ("bc-squamish-zoning","District of Squamish Zoning (ArcGIS)","landuse","zoning",
  "https://services.arcgis.com/YCM10gnCAvCoAhpj/arcgis/rest/services/Zoning/FeatureServer/31",["howe-sound"],800,500,30),
 ("bc-metro-vancouver-rlud","Metro Vancouver Regional Land Use Designation (ArcGIS, parcel-level, grid-thinned)","landuse","zoning-regional",
  "https://services6.arcgis.com/56eqCzQ5SZhBaDST/arcgis/rest/services/Regional_Land_Use_Designation__RLUD/FeatureServer/0",["rushlight-fen"],6000,900,30),
 ("us-nv-nye-zoning","Nye County Zoning (ArcGIS)","landuse","zoning",
  "https://services.arcgis.com/4YineAQdtmx0tv46/arcgis/rest/services/NyeNVZoning/FeatureServer/0",["white-wells","white-meridian"],4000,1200,40),
 ("us-ca-mono-zoning-blocks","Mono County Landuse Designations (LUD) Blocks, OpenData Planning (ArcGIS; Zoning Blocks layer 4 empty in bbox)","landuse","zoning",
  "https://gis.mono.ca.gov/webgis/rest/services/OpenData/Planning/MapServer/8",["unclaimed-fields"],2000,1200,40),
 ("us-ca-mono-williamson-act","Mono County Williamson Act Contracts, OpenData Planning (ArcGIS)","agriculture","williamson-act",
  "https://gis.mono.ca.gov/webgis/rest/services/OpenData/Planning/MapServer/20",["unclaimed-fields"],1000,600,40),
]
HYDRO = ["cairnmarket","dunmire-ferry","gloamharbor","rushlight-fen"]

def centroid(feat):
    pts=[]
    def walk(c):
        if isinstance(c,list) and c and isinstance(c[0],(int,float)): pts.append(c)
        elif isinstance(c,list):
            for x in c: walk(x)
    walk((feat.get("geometry") or {}).get("coordinates") or [])
    if not pts: return (0,0)
    return (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))

def thin(feats, keep):
    if len(feats) <= keep: return feats
    feats = sorted(feats, key=lambda f: (round(centroid(f)[1],3), round(centroid(f)[0],3)))
    step = len(feats)/keep
    return [feats[int(i*step)] for i in range(keep)]

def fetch_hydro(slug, bbox):
    cache = CACHE/f"osm-hydro--{slug}.json"
    if cache.exists() and cache.stat().st_size > 100:
        return json.loads(cache.read_text())
    S_,W,N,E = bbox
    q = (f'[out:json][timeout:180];(way["waterway"~"^(river|stream|canal|dam)$"]({S_},{W},{N},{E});'
         f'way["natural"~"^(water|bay|strait)$"]({S_},{W},{N},{E});'
         f'relation["natural"~"^(water|bay)$"]({S_},{W},{N},{E}););out geom({S_},{W},{N},{E});')
    last=None
    for attempt in range(3):
        for ep in ENDPOINTS:
            try:
                r = requests.post(ep, data={"data":q}, headers=UA, timeout=300)
                if r.status_code==200 and len(r.text)>50:
                    cache.write_text(r.text); return r.json()
                last=f"{ep} {r.status_code}"; print(slug,"hydro",last,flush=True)
            except Exception as e:
                last=str(e)[:120]; print(slug,"hydro",last,flush=True)
        time.sleep(15*(attempt+1))
    raise RuntimeError(f"overpass hydro failed: {last}")

def merge(slug):
    doc = json.loads((ROOT/f"data/{slug}.json").read_text())
    bbox, origin = doc["bbox"], doc["origin"]
    lat0, lon0 = origin["lat"], origin["lon"]
    kx = 111320.0*math.cos(math.radians(lat0)); ky = 110540.0
    proj = lambda lat, lon: [(lon-lon0)*kx,(lat-lat0)*ky]
    have = {s.get("id") for s in doc["sources"]}
    new_lines, added, failed, empty = [], [], [], []
    if slug in HYDRO and "osm-hydro-waterways" not in have:
        try:
            raw = fetch_hydro(slug, bbox); n=0
            S_,W,N,E=bbox; mx=(E-W)*0.05; my=(N-S_)*0.05
            ways=[]
            for el in raw.get("elements",[]):
                tags=el.get("tags") or {}
                kind = "waterway:"+tags["waterway"] if tags.get("waterway") else "natural:"+tags.get("natural","water")
                if el.get("type")=="way" and el.get("geometry"):
                    ways.append((kind, el["geometry"]))
                elif el.get("type")=="relation":
                    for m in el.get("members",[]):
                        if m.get("type")=="way" and m.get("geometry"):
                            ways.append((kind, m["geometry"]))
            seen=set()
            for kind, geom in ways:
                key=(kind, json.dumps(geom))
                if key in seen: continue
                seen.add(key); cur=[]
                for g in geom:
                    if g and W-mx<=g["lon"]<=E+mx and S_-my<=g["lat"]<=N+my:
                        cur.append(proj(g["lat"],g["lon"]))
                    else:
                        if len(cur)>1: new_lines.append(("hydro",kind,cur,20)); n+=1
                        cur=[]
                if len(cur)>1: new_lines.append(("hydro",kind,cur,20)); n+=1
            if n:
                added.append({"id":"osm-hydro-waterways","source":"OpenStreetMap waterways and water bodies via Overpass (waterway river/stream/canal/dam, natural water/bay/strait)",
                              "licence":"ODbL 1.0, (c) OpenStreetMap contributors","features":n})
                print(slug,"hydro segments",n,flush=True)
            else: empty.append("osm-hydro-waterways")
        except Exception as e:
            failed.append(("osm-hydro-waterways",str(e)[:160])); print(slug,"FAIL hydro",e,flush=True)
    for sid,label,theme,kind,url,regions,fcap,keep,tol in S:
        if slug not in regions or sid in have: continue
        cache = CACHE/f"{sid}--{slug}.json"
        try:
            if cache.exists() and cache.stat().st_size>2:
                feats=json.loads(cache.read_text())
            else:
                feats=fetch_arcgis(url,bbox,fcap)
                feats=[{"type":"Feature","properties":{},"geometry":f.get("geometry")} for f in feats if f.get("geometry")]
                cache.write_text(json.dumps(feats,separators=(", ",":")) if False else json.dumps(feats,separators=(",",":")))
        except Exception as e:
            failed.append((sid,str(e)[:160])); print(slug,"FAIL",sid,e,flush=True); continue
        total=len(feats); feats=thin(feats,keep); nl=0
        for f in feats:
            ls,ps = geom_to_runs(f["geometry"],bbox,proj)
            for run_ in ls: new_lines.append((theme,kind,run_,tol)); nl+=1
        if nl:
            added.append({"id":sid,"source":label,"endpoint":url,"features":total,"kept":len(feats)})
            print(slug,sid,"feats",total,"kept",len(feats),"lines",nl,flush=True)
        else: empty.append(sid)
    if not new_lines:
        print(slug,"nothing new",empty,failed,flush=True)
        return {"slug":slug,"added":[],"empty":empty,"failed":failed}
    base=doc["lines"]; blob=None
    for tol_scale,stride in [(1,1),(1.8,1),(2.6,1),(3.5,2),(5,3),(7,4)]:
        L=list(base); seen={json.dumps(l,sort_keys=True) for l in base}
        cand=new_lines[::stride] if stride>1 else new_lines
        for theme,kind,pts,tol in cand:
            t2=tol*tol_scale; raw=dp(pts,t2)
            while len(raw)>160:
                t2*=2; raw=dp(pts,t2)
            p=[[round(x),round(y)] for x,y in raw]
            p=[q for i,q in enumerate(p) if i==0 or q!=p[i-1]]
            if len(p)<2: continue
            item={"t":theme,"k":kind,"p":p}; key=json.dumps(item,sort_keys=True)
            if key in seen: continue
            seen.add(key); L.append(item)
        counts={}
        for x in L+doc["points"]: counts[x["t"]]=counts.get(x["t"],0)+1
        out=dict(doc); out["lines"]=L; out["counts"]=counts; out["sources"]=doc["sources"]+added
        blob=json.dumps(out,separators=(",",":"))
        print(slug,"try tolx",tol_scale,"stride",stride,"bytes",len(blob),flush=True)
        if len(blob)<=BUDGET: break
    (ROOT/f"data/{slug}.json").write_text(blob)
    print(slug,"WROTE",len(blob),[a["id"] for a in added],flush=True)
    return {"slug":slug,"added":[a["id"] for a in added],"empty":empty,"failed":failed,"bytes":len(blob)}

if __name__=="__main__":
    slugs=sys.argv[1:]
    res=[]
    for slug in slugs:
        try: res.append(merge(slug))
        except Exception as e: print("SKIP",slug,e,flush=True); res.append({"slug":slug,"error":str(e)})
    print(json.dumps(res,indent=1))
