#!/usr/bin/env python3
"""Bake non-utility, non-business layers per Hollow March region.

Shape matches HOLLOW-MARCH-UTILITIES data/<slug>.json:
{slug,bbox,origin{lat,lon},counts,lines[{t,k,p}],points[{t,k,p}],sources}
Coords: local metres from region origin, x east, y north,
kx=111320*cos(lat0), ky=110540 (same as utilities bake). Polygons are
published as simplified closed rings in `lines`.

Sources (free/open only; restricted/unclear licence = reference in
index.json, never geometry):
- OpenStreetMap via Overpass (ODbL 1.0) — backbone, all 25 regions.
- Funnel catalogue (slipcurve-samples catalog-map.json.gz) unrestricted
  layers: BC GeoBC WFS (OGL-BC) for BC regions, GeoYukon ArcGIS
  (OGL-Yukon) for cairnmarket, municipal OGL ArcGIS services already
  used by the utilities bake (washhouse-row, rushlight-fen).
Budget <=600 KB/region: Douglas-Peucker tolerance escalates, then
dense minor kinds drop (trail/footway variants, pitches, bus stops).
"""
import json, math, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
OVERWORLD = Path.home() / "workspace/game-overworld"
CACHE = Path.home() / "workspace/hm-layers-work/cache"
CACHE.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "HOLLOW-MARCH-LAYERS bake (github.com/GOSTROGIS/HOLLOW-MARCH-LAYERS)"}
ENDPOINTS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter",
             "https://overpass-api.de/api/interpreter",
             "https://overpass.kumi.systems/api/interpreter",
             "https://overpass.private.coffee/api/interpreter"]
BUDGET = 600_000
BC_SLUGS = {"cinderward","court-common","far-mile","last-bed","ninth-mile",
            "rushlight-fen","smothered-kiln","washhouse-row","howe-sound"}
# (typename, theme, kind)
BC_WFS = [
 ("WHSE_BASEMAPPING.CWB_FLOODPLAINS_BC_AREA_SVW","hazards","floodplain"),
 ("WHSE_TANTALIS.TA_PARK_ECORES_PA_SVW","boundary","protected-area"),
 ("WHSE_FOREST_TENURE.FTEN_RECREATION_POLY_SVW","recreation","recreation-site"),
 ("WHSE_HUMAN_CULTURAL_ECONOMIC.HIST_HERITAGE_CNSRV_AREAS_SV","historic","heritage-area"),
 ("WHSE_HUMAN_CULTURAL_ECONOMIC.HIST_HIST_TRAILS_SVW","historic","historic-trail"),
 ("WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_FIRE_POLYS_SP","hazards","wildfire-perimeter"),
 ("WHSE_TANTALIS.TA_SCHOOL_DISTRICTS_SVW","boundary","school-district"),
]
# (layer url, theme, kind)
YUKON = [
 ("https://services.arcgis.com/bwohQix8s7zRvYC9/arcgis/rest/services/DawsonKlondikeDataV3_gdb/FeatureServer/9","hazards","flood-hazard"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_Transportation/MapServer/46","transport","trail-catalogue"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_LandPlanning/MapServer/1","landuse","zoning"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_ParksProtectedAreas/MapServer/0","recreation","campground-catalogue"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_ParksProtectedAreas/MapServer/1","boundary","protected-area"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_EmergencyManagement/MapServer/14","hazards","fire-history"),
 ("https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_EmergencyManagement/MapServer/8","hazards","fire-ignition"),
]
MUNICIPAL = {
 "washhouse-row": [
  ("https://geodata.coquitlam.ca/arcgis/rest/services","Open Government Licence - City of Coquitlam"),
  ("https://services9.arcgis.com/nz97KciUs5nOw64q/arcgis/rest/services","Open Government Licence - City of Port Coquitlam"),
  ("https://services3.arcgis.com/A7O8YnTNtzRPIn7T/arcgis/rest/services","Open Government Licence - City of New Westminster")],
 "rushlight-fen": [
  ("https://maps.whiterockcity.ca/server/rest/services","White Rock Open Government License")],
}
# layer-name keyword -> (theme, kind); utility/business keywords excluded
MUNI_KW = [("trail",("transport","trail-catalogue")),("bike",("transport","bike-catalogue")),
 ("cycling",("transport","bike-catalogue")),("transit",("transport","transit-catalogue")),
 ("park",("recreation","park-catalogue")),("playground",("recreation","playground-catalogue")),
 ("recreation",("recreation","recreation-catalogue")),("school",("civic","school-catalogue")),
 ("fire station",("civic","fire-station-catalogue")),("library",("civic","library-catalogue")),
 ("cemeter",("cemetery","cemetery-catalogue")),("zoning",("landuse","zoning")),
 ("flood",("hazards","flood-catalogue")),("heritage",("historic","heritage-catalogue")),
 ("beach",("recreation","beach-catalogue"))]
MUNI_SKIP = ("water","sewer","sanitary","storm","electric","gas","fibre","fiber",
             "telecom","streetlight","parcel","address","business","utility","hydrant","valve")

def overpass(name, query):
    cache = CACHE / f"osm-{name}.json"
    if cache.exists() and cache.stat().st_size > 100:
        return json.loads(cache.read_text())
    for attempt in range(6):
        for ep in ENDPOINTS:
            try:
                r = requests.post(ep, data={"data": query}, headers=UA, timeout=300)
                if r.status_code == 200 and len(r.text) > 100:
                    data = r.json(); cache.write_text(r.text); return data
                print(name, ep, r.status_code, flush=True)
            except Exception as e:
                print(name, ep, e, flush=True)
        time.sleep(30 * (attempt + 1))
    raise SystemExit(f"Overpass failed {name}")

def dp(pts, tol):
    if len(pts) < 3: return pts
    if pts[0] == pts[-1] and len(pts) > 3:
        # closed ring: simplify two halves split at farthest vertex
        ax, ay = pts[0]
        far = max(range(1, len(pts)-1),
                  key=lambda i: (pts[i][0]-ax)**2 + (pts[i][1]-ay)**2)
        return dp(pts[:far+1], tol)[:-1] + dp(pts[far:], tol)
    keep = [False]*len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts)-1)]
    while stack:
        a, b = stack.pop(); ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx-ax, by-ay; L = math.hypot(dx, dy) or 1e-9
        worst, wi = tol, -1
        for i in range(a+1, b):
            d = abs((pts[i][0]-ax)*dy - (pts[i][1]-ay)*dx) / L
            if d > worst: worst, wi = d, i
        if wi > 0:
            keep[wi] = True; stack += [(a, wi), (wi, b)]
    return [p for p, k in zip(pts, keep) if k]

def regions():
    out = []
    proof = json.loads((OVERWORLD/"data/proof-howe-sound.json").read_text())
    out.append(("howe-sound", proof["bbox"], (proof["origin"]["lat"], proof["origin"]["lon"])))
    for f in sorted((OVERWORLD/"tools/regions").glob("*.json")):
        cfg = json.loads(f.read_text())
        out.append((f.stem, cfg["bbox"], tuple(cfg["origin"])))
    return out

CIVIC = {"school","university","college","kindergarten","hospital","clinic",
 "fire_station","police","library","townhall","courthouse","place_of_worship",
 "community_centre","post_office","social_facility","doctors","dentist","pharmacy",
 "public_building","government","museum","theatre","arts_centre"}
REC = {"playground","pitch","sports_centre","park","stadium","golf_course",
 "nature_reserve","dog_park","garden","track","swimming_pool","ice_rink","marina"}
AGRI = {"farmland","orchard","vineyard","farmyard","greenhouse_horticulture","plant_nursery"}
LANDUSE = {"residential","industrial","commercial","retail","forest","meadow","grass",
 "brownfield","construction","military","railway","recreation_ground","village_green",
 "institutional","education","religious","landfill","depot","port","harbour"}

def classify(t):
    """tags -> (theme, kind) or None. No utilities, no businesses."""
    if t.get("railway") in ("rail","light_rail","subway","tram","narrow_gauge",
                            "abandoned","disused","preserved","funicular","monorail"):
        return ("transport","rail:"+t["railway"])
    if t.get("railway") in ("station","halt","tram_stop","subway_entrance"):
        return ("transport",t["railway"])
    if t.get("public_transport") in ("station","stop_position","platform","stop_area"):
        return ("transport","transit:"+t["public_transport"])
    if t.get("highway") == "bus_stop": return ("transport","bus_stop")
    if t.get("amenity") in ("bus_station","ferry_terminal","taxi"): return ("transport",t["amenity"])
    if t.get("route") == "ferry": return ("transport","ferry-route")
    if t.get("aeroway") in ("aerodrome","runway","taxiway","helipad","apron","terminal"):
        return ("transport","aeroway:"+t["aeroway"])
    if t.get("man_made") == "pier": return ("transport","pier")
    if t.get("highway") in ("path","track","bridleway","steps"): return ("transport","trail:"+t["highway"])
    if t.get("highway") == "cycleway": return ("transport","bike:cycleway")
    if t.get("amenity") in CIVIC: return ("civic",t["amenity"])
    if t.get("healthcare"): return ("civic","healthcare:"+t["healthcare"])
    if t.get("office") == "government": return ("civic","government")
    if t.get("leisure") in REC:
        return ("boundary","nature_reserve") if t["leisure"]=="nature_reserve" else ("recreation",t["leisure"])
    if t.get("natural") == "beach": return ("recreation","beach")
    if t.get("tourism") in ("viewpoint","camp_site","picnic_site","museum","gallery","attraction"):
        return ("historic",t["tourism"]) if t["tourism"] in ("museum","gallery") else ("recreation",t["tourism"])
    if t.get("amenity") == "grave_yard" or t.get("landuse") == "cemetery":
        return ("cemetery","cemetery")
    if t.get("historic"): return ("historic",t["historic"])
    if t.get("natural") in ("spring","hot_spring","waterfall","glacier","cave_entrance","volcano","geyser"):
        return ("hydro" if t["natural"]!="volcano" else "hazards", t["natural"])
    if t.get("waterway") == "waterfall": return ("hydro","waterfall")
    if t.get("landuse") == "quarry": return ("hazards","quarry")
    if t.get("man_made") in ("mineshaft","adit"): return ("hazards",t["man_made"])
    if t.get("industrial") == "mine": return ("hazards","mine")
    if t.get("hazard"): return ("hazards","hazard:"+t["hazard"])
    if t.get("boundary") in ("administrative","protected_area","national_park","aboriginal_lands","political"):
        k = t["boundary"] + (":"+t["admin_level"] if t.get("admin_level") else "")
        return ("boundary",k)
    if t.get("landuse") in AGRI: return ("agriculture",t["landuse"])
    if t.get("landuse") in LANDUSE:
        return ("hazards","brownfield") if t["landuse"]=="brownfield" else ("landuse",t["landuse"])
    return None

SELECTORS = [
 'way["railway"~"^(rail|light_rail|subway|tram|narrow_gauge|abandoned|disused|preserved|funicular|monorail)$"]',
 'nwr["railway"~"^(station|halt|tram_stop|subway_entrance)$"]',
 'nwr["public_transport"~"^(station|stop_position|platform)$"]',
 'node["highway"="bus_stop"]',
 'nwr["amenity"~"^(bus_station|ferry_terminal)$"]',
 'way["route"="ferry"]',
 'nwr["aeroway"~"^(aerodrome|runway|taxiway|helipad|apron|terminal)$"]',
 'way["man_made"="pier"]',
 'way["highway"~"^(path|track|bridleway|steps|cycleway)$"]',
 'nwr["amenity"~"^(school|university|college|kindergarten|hospital|clinic|fire_station|police|library|townhall|courthouse|place_of_worship|community_centre|post_office|social_facility|museum|theatre|arts_centre|grave_yard)$"]',
 'nwr["healthcare"]',
 'nwr["office"="government"]',
 'nwr["leisure"~"^(playground|pitch|sports_centre|park|stadium|golf_course|nature_reserve|dog_park|garden|track|swimming_pool|ice_rink|marina)$"]',
 'nwr["natural"="beach"]',
 'nwr["tourism"~"^(viewpoint|camp_site|picnic_site|museum|gallery|attraction)$"]',
 'nwr["landuse"="cemetery"]',
 'nwr["historic"]',
 'nwr["natural"~"^(spring|hot_spring|waterfall|glacier|cave_entrance|volcano|geyser)$"]',
 'nwr["waterway"="waterfall"]',
 'nwr["landuse"="quarry"]',
 'nwr["man_made"~"^(mineshaft|adit)$"]',
 'nwr["industrial"="mine"]',
 'nwr["hazard"]',
 'relation["boundary"~"^(administrative|protected_area|national_park|aboriginal_lands)$"]',
 'way["boundary"~"^(protected_area|national_park|aboriginal_lands)$"]',
 'nwr["landuse"~"^(farmland|orchard|vineyard|farmyard|greenhouse_horticulture|plant_nursery|residential|industrial|commercial|retail|forest|meadow|grass|brownfield|construction|military|recreation_ground|village_green|institutional|education|religious|landfill|port|harbour)$"]',
]

def osm_layers(slug, bbox, proj):
    S,W,N,E = bbox; bb = f"({S},{W},{N},{E})"
    if (CACHE/f"osm-{slug}.json").exists():
        raw = overpass(slug, "")
    else:
        raw = {"elements": []}
        for i in range(0, len(SELECTORS), 3):
            q = "[out:json][timeout:120];(" + "".join(s+bb+";" for s in SELECTORS[i:i+3]) + ");out geom;"
            raw["elements"] += overpass(f"{slug}-{i//3}", q).get("elements", [])
    lines, points = [], []
    for el in raw.get("elements", []):
        c = classify(el.get("tags", {}))
        if not c: continue
        theme, kind = c
        if el["type"] == "node":
            points.append({"t":theme,"k":kind,"p":list(proj(el["lat"], el["lon"]))})
        elif el["type"] == "way" and el.get("geometry"):
            pts = [proj(g["lat"], g["lon"]) for g in el["geometry"]]
            if len(pts) > 1: lines.append({"t":theme,"k":kind,"p":pts})
        elif el["type"] == "relation":
            S,W,N,E = bbox; mx=(E-W)*0.05; my=(N-S)*0.05
            for m in el.get("members", []):
                if m.get("role") not in ("outer","",None): continue
                if not m.get("geometry"): continue
                run=[]
                for g in m["geometry"]:
                    if W-mx <= g["lon"] <= E+mx and S-my <= g["lat"] <= N+my:
                        run.append(proj(g["lat"], g["lon"]))
                    else:
                        if len(run)>1: lines.append({"t":theme,"k":kind,"p":run})
                        run=[]
                if len(run)>1: lines.append({"t":theme,"k":kind,"p":run})
    return lines, points

def geojson_features(feats, theme, kind, proj, lines, points, cap=400, bbox=None):
    n = 0
    for f in feats[:cap]:
        g = f.get("geometry") or {}
        typ, coords = g.get("type"), g.get("coordinates") or []
        def ring(cs):
            if bbox:
                S,W,N,E = bbox; mx=(E-W)*0.05; my=(N-S)*0.05; run=[]
                for c in cs:
                    if len(c)>=2 and W-mx<=c[0]<=E+mx and S-my<=c[1]<=N+my:
                        run.append(proj(c[1],c[0]))
                    else:
                        if len(run)>1: lines.append({"t":theme,"k":kind,"p":run})
                        run=[]
                if len(run)>1: lines.append({"t":theme,"k":kind,"p":run})
            else:
                pts = [proj(c[1], c[0]) for c in cs if len(c) >= 2]
                if len(pts) > 1: lines.append({"t":theme,"k":kind,"p":pts})
        if typ == "Point" and len(coords) >= 2:
            points.append({"t":theme,"k":kind,"p":list(proj(coords[1], coords[0]))}); n += 1
        elif typ == "MultiPoint":
            for c in coords: points.append({"t":theme,"k":kind,"p":list(proj(c[1],c[0]))}); n += 1
        elif typ == "LineString": ring(coords); n += 1
        elif typ in ("MultiLineString","Polygon"):
            for part in coords: ring(part)
            n += 1
        elif typ == "MultiPolygon":
            for poly in coords:
                for part in poly: ring(part)
            n += 1
    return n

def catalogue_layers(slug, bbox, proj):
    S,W,N,E = bbox
    lines, points, used = [], [], []
    def cached(name, fetch):
        cache = CACHE / f"cat-{name}.json"
        if cache.exists() and cache.stat().st_size > 50:
            return json.loads(cache.read_text())
        got = fetch()
        cache.write_text(json.dumps(got)); return got
    if slug in BC_SLUGS:
        for typename, theme, kind in BC_WFS:
            def fetch(typename=typename):
                url = f"https://openmaps.gov.bc.ca/geo/pub/{typename}/ows"
                params = {"service":"WFS","version":"2.0.0","request":"GetFeature",
                          "typeName":f"pub:{typename}","outputFormat":"application/json",
                          "srsName":"EPSG:4326","bbox":f"{W},{S},{E},{N},EPSG:4326","count":400}
                try:
                    r = requests.get(url, params=params, headers=UA, timeout=180)
                    return r.json().get("features", []) if r.status_code == 200 else []
                except Exception as e:
                    print(slug, typename, e); return []
            feats = cached(f"{slug}-bc-{kind}", fetch)
            n = geojson_features(feats, theme, kind, proj, lines, points, bbox=bbox)
            if n: used.append({"source":f"BC GeoBC WFS {typename}",
                               "licence":"Open Government Licence - British Columbia","features":n})
    if slug == "cairnmarket":
        for url, theme, kind in YUKON:
            def fetch(url=url):
                q = {"where":"1=1","geometry":f"{W},{S},{E},{N}",
                     "geometryType":"esriGeometryEnvelope","inSR":4326,
                     "spatialRel":"esriSpatialRelIntersects","outFields":"",
                     "returnGeometry":"true","resultRecordCount":400,"f":"geojson"}
                try:
                    r = requests.get(url+"/query", params=q, headers=UA, timeout=180)
                    return r.json().get("features", []) if r.status_code == 200 else []
                except Exception as e:
                    print(slug, url, e); return []
            feats = cached(f"{slug}-yk-{kind}", fetch)
            n = geojson_features(feats, theme, kind, proj, lines, points, bbox=bbox)
            if n: used.append({"source":f"GeoYukon ArcGIS {url}",
                               "licence":"Open Government Licence - Yukon","features":n})
    for base, licence in MUNICIPAL.get(slug, []):
        def fetch(base=base):
            got = {"lines":[],"points":[],"layers":[]}
            try:
                root = requests.get(base, params={"f":"json"}, headers=UA, timeout=60).json()
            except Exception:
                return got
            services = [(s["name"], s["type"]) for s in root.get("services", [])]
            for folder in root.get("folders", []):
                try:
                    sub = requests.get(f"{base}/{folder}", params={"f":"json"}, headers=UA, timeout=60).json()
                    services += [(s["name"], s["type"]) for s in sub.get("services", [])]
                except Exception:
                    continue
            deadline = time.time() + 240
            for name, typ in services:
                if time.time() > deadline: break
                if typ not in ("MapServer","FeatureServer"): continue
                url = f"{base}/{name}/{typ}"
                try:
                    meta = requests.get(url, params={"f":"json"}, headers=UA, timeout=60).json()
                except Exception:
                    continue
                for layer in meta.get("layers", []):
                    lname = layer.get("name",""); low = lname.lower()
                    if any(s in low for s in MUNI_SKIP): continue
                    hit = next((v for k,v in MUNI_KW if k in low), None)
                    if not hit: continue
                    q = {"where":"1=1","geometry":f"{W},{S},{E},{N}",
                         "geometryType":"esriGeometryEnvelope","inSR":4326,
                         "spatialRel":"esriSpatialRelIntersects","outFields":"",
                         "returnGeometry":"true","resultRecordCount":1000,"f":"geojson"}
                    try:
                        r = requests.get(f"{url}/{layer['id']}/query", params=q, headers=UA, timeout=120)
                        feats = r.json().get("features", [])
                    except Exception:
                        continue
                    if not feats: continue
                    got["layers"].append(f"{name}/{lname} ({len(feats)})")
                    tmp_l, tmp_p = [], []
                    geojson_features(feats, hit[0], hit[1], proj, tmp_l, tmp_p, cap=1000, bbox=bbox)
                    got["lines"] += tmp_l; got["points"] += tmp_p
            return got
        got = cached(f"{slug}-muni-{abs(hash(base))%99999}", fetch)
        lines += got["lines"]; points += got["points"]
        if got["layers"]:
            used.append({"source":base,"licence":licence,"layers":got["layers"]})
    return lines, points, used

DROP_STAGES = [
    set(),
    {"trail:steps","trail:bridleway","grass","meadow","garden","dog_park"},
    {"trail:steps","trail:bridleway","grass","meadow","garden","dog_park",
     "residential","forest","pitch","playground","transit:stop_position","transit:platform"},
    {"trail:steps","trail:bridleway","grass","meadow","garden","dog_park",
     "residential","forest","pitch","playground","transit:stop_position","transit:platform",
     "trail:path","trail:track","bus_stop","bike:cycleway","farmland"},
]

def bake(slug, bbox, origin):
    lat0, lon0 = origin
    kx = 111320.0 * math.cos(math.radians(lat0)); ky = 110540.0
    proj = lambda lat, lon: [(lon-lon0)*kx, (lat-lat0)*ky]
    lines, points = osm_layers(slug, bbox, proj)
    cl, cp, used = catalogue_layers(slug, bbox, proj)
    lines += cl; points += cp
    blob = None
    for tol, drop in ((8,DROP_STAGES[0]),(15,DROP_STAGES[0]),(25,DROP_STAGES[1]),
                      (40,DROP_STAGES[2]),(70,DROP_STAGES[3]),(120,DROP_STAGES[3])):
        L = []
        for l in lines:
            if l["k"] in drop: continue
            t2 = tol*4 if l["t"] in ("boundary","landuse","agriculture") else tol
            raw = dp(l["p"], t2)
            while len(raw) > 350:
                t2 *= 2; raw = dp(l["p"], t2)
            pts = [[round(x),round(y)] for x,y in raw]
            # dedupe consecutive
            pts = [p for i,p in enumerate(pts) if i==0 or p!=pts[i-1]]
            if len(pts) > 1: L.append({"t":l["t"],"k":l["k"],"p":pts})
        seen=set(); L=[l for l in L if not (str(l) in seen or seen.add(str(l)))]
        P = [{"t":p["t"],"k":p["k"],"p":[round(p["p"][0]),round(p["p"][1])]}
             for p in points if p["k"] not in drop]
        counts, kinds = {}, {}
        for x in L+P:
            counts[x["t"]] = counts.get(x["t"],0)+1
            kinds[x["t"]+"/"+x["k"]] = kinds.get(x["t"]+"/"+x["k"],0)+1
        doc = {"slug":slug,"bbox":bbox,"origin":{"lat":lat0,"lon":lon0},
               "counts":counts,"lines":L,"points":P,
               "sources":[{"source":"OpenStreetMap via Overpass",
                           "licence":"ODbL 1.0, (c) OpenStreetMap contributors"}]+used}
        blob = json.dumps(doc, separators=(",",":"))
        if len(blob) <= BUDGET: break
    (ROOT/f"data/{slug}.json").write_text(blob)
    print(slug, len(blob), "bytes", counts, "lines", len(L), "points", len(P),
          "catalogue", len(used), flush=True)
    return {"slug":slug,"file":f"data/{slug}.json","bytes":len(blob),"counts":counts,
            "kinds":kinds,"lines":len(L),"points":len(P),
            "sources":doc["sources"]}

if __name__ == "__main__":
    want = sys.argv[1:] or None
    summary = []
    for s,b,o in regions():
        if want and s not in want: continue
        try: summary.append(bake(s,b,o))
        except Exception as e: print("SKIP",s,e,flush=True)
    (CACHE/"summary.json").write_text(json.dumps(summary,indent=1))
    print("total bytes", sum(s["bytes"] for s in summary), "regions", len(summary))
