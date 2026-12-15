#!/usr/bin/env python3
"""Regenerate index.json + docs/plan.md from data/<slug>.json.

Provenance only: every published source is named in the region file and
below; licence/restricted flags do not gate publication (Gabriel,
2026-12-15). Unfetchable / non-intersecting catalogue examples are
listed plainly in catalogueSurvey and plan.md. Parcels untouched.
"""
import json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
WORK = Path.home() / "workspace/hm-layers-work"
survey = json.loads((WORK/"catalogue-survey.json").read_text())
results = []
if (WORK/"cache2/heldback-results.json").exists():
    results = json.loads((WORK/"cache2/heldback-results.json").read_text())
published_ids, empty_ids, failed_ids = set(), set(), {}
for r in results:
    published_ids.update(r.get("added", []))
    empty_ids.update(r.get("empty", []))
    for fid, err in r.get("failed", []): failed_ids[fid] = err
# derive queried-but-empty from the fetch cache (results file is per chunk)
for cache in (WORK/"cache2").glob("*--*.json"):
    sid = cache.name[:-5].rsplit("--", 1)[0]
    try:
        if json.loads(cache.read_text()) == []: empty_ids.add(sid)
    except Exception: pass
failed_ids.setdefault("us-ak-juneau-zoning", "HTTP 503, Juneau server down for maintenance")

UNFETCHABLE = {
 "yt-whitehorse-zoning": "no endpoint in catalogue; Whitehorse is outside every region bbox",
 "ca-bc-surrey-indexed-layer-237": "no endpoint in catalogue (Surrey zoning proper published where it intersects)",
 "ca-bc-surrey-indexed-layer-239": "no endpoint in catalogue (Surrey zoning proper published where it intersects)",
 "us-ak-juneau-zoning": "Juneau ArcGIS server down for maintenance (HTTP 503) at bake time",
 "bc-traffic-icbc-reported-crashes": "Tableau dashboard only, no geometry endpoint",
 "contacts-bc-school-contacts": "no endpoint; contact facts, not geometry",
 "contacts-bc-school-districts": "no endpoint; contact facts, not geometry",
 "statcan-odef": "zip download; schools already carried from OSM, not extracted",
 "ca-conserved-terrestrial2025-provinces": "province-level CSV, no region geometry",
 "ca-land-cover-2020": "WMS/raster only, no vector geometry endpoint",
 "nrcan-landcover-2020": "WMS/raster only, no vector geometry endpoint",
 "ca-nbac-fire-perimeters": "CWFIS GeoServer returned 502 at bake time (BC/Yukon perimeters already in from GeoBC/GeoYukon; FIRMS hotspots published)",
 "ca-nfdb-large-fires": "CWFIS GeoServer returned 502 at bake time",
 "ca-cwfis-hotspots-last24h-live": "CWFIS GeoServer returned 502 at bake time (NASA FIRMS hotspots published instead)",
 "work-engines-infra-engine-data-parks": "no endpoint in catalogue",
 "work-engines-infra-engine-data-indian-reserves": "no endpoint in catalogue",
 "bc-site-registry": "no endpoint in catalogue (BC site remediation WFS published instead)",
}
for fid in list(survey):
    pass
farm = [e["id"] for v in survey.values() for e in v["restricted_examples"]
        if e["id"].startswith("ca-farm-")]
for fid in farm:
    UNFETCHABLE[fid] = "census-division aggregate table; no hosted division geometry in catalogue, not extracted"

regions, theme_tot, kind_tot = [], collections.Counter(), collections.Counter()
for f in sorted((ROOT/"data").glob("*.json")):
    d = json.loads(f.read_text()); kinds = collections.Counter()
    for x in d["lines"]+d["points"]:
        kinds[x["t"]+"/"+x["k"]] += 1; theme_tot[x["t"]] += 1; kind_tot[x["t"]+"/"+x["k"]] += 1
    regions.append({"slug": d["slug"], "file": f"data/{f.name}", "bytes": f.stat().st_size,
                    "bbox": d["bbox"], "origin": d["origin"], "counts": d["counts"],
                    "kinds": dict(sorted(kinds.items())), "sources": d["sources"]})
    for s in d["sources"]:
        if s.get("id"): published_ids.add(s["id"])
        if "GY_LandPlanning/MapServer/1" in str(s.get("source","")):
            published_ids.add("yt-community-zoning-full")

for theme, v in survey.items():
    if theme == "parcels-addresses":
        v["status"] = "out of scope: parcels/address points not touched"
        continue
    pub, unf, noint = [], [], []
    for e in v["restricted_examples"]:
        if e["id"] in published_ids: pub.append(e["id"])
        elif e["id"] in UNFETCHABLE: unf.append({"id": e["id"], "reason": UNFETCHABLE[e["id"]]})
        elif e["id"] in failed_ids: unf.append({"id": e["id"], "reason": "fetch failed: "+failed_ids[e["id"]]})
        elif e["id"] in empty_ids: noint.append(e["id"])
        else: unf.append({"id": e["id"], "reason": "not fetched (no intersecting region attempted)"})
    v["published_examples"] = pub
    v["unfetchable_examples"] = unf
    v["no_intersect_examples"] = noint
    v["status"] = "published where geometry intersects a region bbox; remainder listed plainly"

index = {
 "title": "Hollow March layers — provenance manifest",
 "shape": "{slug,bbox,origin{lat,lon},counts,lines[{t:theme,k:kind,p:[[x,y]...]}],points[{t,k,p:[x,y]}],sources}; local metres from origin, x east, y north; polygons as simplified closed rings in lines; matches HOLLOW-MARCH-UTILITIES data shape",
 "byteBudgetPerRegion": 900000,
 "method": "OSM Overpass backbone (ODbL) all regions incl. transit route relations (member ways deduped per mode); funnel-catalogue layers where they intersect, including formerly manifest-reference-only restricted/licence-unclear examples; free federal services for US flood (FEMA NFHL via Esri Living Atlas mirror), wildfire (MTBS) and contaminated sites (EPA Cleanups/Superfund); Douglas-Peucker simplify, tolerance escalates and dense minor kinds thin/drop to meet budget (existing features never dropped by the held-back merge)",
 "provenance": "Every source is named per region in sources[] (catalogue id where one exists). Licence and distribution-restricted flags are recorded in the funnel catalogue and do not gate publication here. Sources that could not be fetched free, or do not intersect any region, are listed in catalogueSurvey. Parcels/address points are out of scope and were not touched.",
 "regions": regions,
 "catalogueSurvey": survey,
}
(ROOT/"index.json").write_text(json.dumps(index, indent=1))
print("regions", len(regions), "total bytes", sum(r["bytes"] for r in regions),
      "max", max(r["bytes"] for r in regions))
print("themes", dict(theme_tot))

themes = ["transport","civic","recreation","hazards","landuse","agriculture",
          "cemetery","historic","hydro","boundary","environment"]
repurpose = {
 "transport": "Rail beds and ferry routes become caravan/iron roads and crossing quests; transit routes become scheduled caravan/ferry lines factions can tax, guard or ambush, and stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks; catalogue roads become king's-road grades (maintained, local, unimproved) with toll and ambush quality.",
 "civic": "Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.",
 "recreation": "Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables; crown tenures and protected/conserved areas become granted commons and sanctuary ground with tenure disputes.",
 "hazards": "Flood zones become drowned ground with seasonal water and flood-quest timing; wildfire perimeters and burn severity become burn scars with ash resources and regrowth stages; fuel type/threat/WUI rings become fire-risk ground where camps and sieges can go wrong; quarries/mineshafts/adits become delve entrances; contaminated and remediation sites become blighted ground with sickness, salvage and cleansing quests; fire centres become watch-tower seats.",
 "landuse": "Zoning districts proper now drive district character (residential rows, industrial yards, commercial fronts, military ground) for spawn tables, prices, and faction territory claims; future-land-use and land-plan rings become contested development ground factions scheme over.",
 "agriculture": "Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over; the agricultural land reserve becomes protected tithe ground, and ALR applications become enclosure disputes.",
 "cemetery": "Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.",
 "historic": "Historic sites/trails/heritage and culture areas become ruins, relic hunts, and named lore locations with original inhabitants.",
 "hydro": "Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.",
 "boundary": "Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches; urban-growth, game-unit, cadastre and region lines become hunting rights, survey disputes and marcher lordships.",
 "environment": "Critical habitat becomes protected beast ground; cutblocks and forest tenures become logging camps and timber wars; pest infestation becomes blight spreading through the March; old-growth deferral areas become ancient groves no faction may fell without consequence.",
}
L = ["# Layers plan", "",
 "Non-utility, non-business layers for the 25 overworld regions, baked to",
 "`data/<slug>.json` in the utilities shape (local metres from region origin).",
 "OSM is the backbone everywhere, including transit route relations;",
 "funnel-catalogue geometry is added wherever it intersects a region,",
 "including the formerly manifest-reference-only restricted and",
 "licence-unclear examples (zoning proper, BC Access-Only WFS layers,",
 "state/municipal US layers). US flood, wildfire and contaminated ground",
 "comes from free federal services: FEMA NFHL flood hazard zones (Esri",
 "Living Atlas mirror; hazards.fema.gov was unreachable from the bake",
 "host), MTBS burned-area boundaries, and EPA Cleanups/Superfund sites.",
 "Canada contaminated ground comes from the Federal Contaminated Sites",
 "Inventory, GeoYukon contaminated sites and the BC site remediation WFS.",
 "Provenance is recorded per source in index.json and each region file;",
 "licence/restricted flags do not gate publication. Parcels and address",
 "points are out of scope and were not touched.",
 "",
 "Per-region byte budget: 900 KB (raised from 600 KB for the held-back",
 "merge; existing features are never dropped by that merge, new geometry",
 "simplifies/thins first: transit segments thin before zoning/flood).",
 "Method: Douglas-Peucker simplification with escalating tolerance,",
 "bbox clipping, per-source feature caps, then dense minor kinds drop.",
 "Polygons publish as simplified closed rings.",
 "", "## Inventory by theme", ""]
for t in themes:
    ks = {k.split("/",1)[1]: v for k, v in kind_tot.items() if k.startswith(t+"/")}
    L += [f"### {t} — {theme_tot.get(t,0)} features", "",
          "Kinds: " + (", ".join(f"{k} {v}" for k, v in sorted(ks.items(), key=lambda x:-x[1])) or "none"),
          "", "Repurposing: " + repurpose[t], ""]
L += ["## Inventory by region", "",
      "| region | bytes | " + " | ".join(themes) + " |",
      "|---|---|" + "---|"*len(themes)]
for r in regions:
    L.append(f"| {r['slug']} | {r['bytes']} | " +
             " | ".join(str(r["counts"].get(t,0)) for t in themes) + " |")
L += ["", "## Catalogue survey (funnel catalogue, region jurisdictions)", "",
      "Counts are catalogue sources whose coverage jurisdictions intersect the",
      "regions' provinces/states. The restricted/unclear examples are now",
      "published wherever their geometry intersects a region bbox; the rest",
      "are listed plainly below and in index.json (catalogueSurvey).", "",
      "| theme | catalogue | unrestricted verified | restricted/unclear | examples published |",
      "|---|---|---|---|---|"]
for t, v in survey.items():
    L.append(f"| {t} | {v['catalogue_in_jurisdictions']} | {v['unrestricted_verified']} | "
             f"{v['restricted_or_unclear']} | {len(v.get('published_examples',[]))} |")
L += ["", "## Unfetchable / non-intersecting, plainly", ""]
for t, v in survey.items():
    if t == "parcels-addresses":
        L.append("- parcels-addresses: out of scope, not touched."); continue
    for u in v.get("unfetchable_examples", []):
        L.append(f"- {u['id']}: {u['reason']}.")
    for nid in v.get("no_intersect_examples", []):
        L.append(f"- {nid}: queried, no geometry intersects any region bbox.")
L += ["- us-ak-juneau-zoning is also listed above if the Juneau server was still down.",
      "- Zoning caps: Seattle and Salt Lake City zoning are feature-capped and",
      "  simplified hard to hold the 900 KB budget; the full extracts are in",
      "  the funnel gap-fill where published.",
      "- Cemeteries/historic/hydro are only as complete as OSM tagging;",
      "  rural regions are thin because the source is thin.",
      "", "## Gap-fill published back to the funnel repos", "",
      "- CONSULTING3 `data/ca/yt/dawson-city/`: GeoYukon flood hazard (sharded),",
      "  trails, community zoning, fire history, fire ignition — each with its",
      "  funnel entry (`-index.json`) in the same commit, OGL-Yukon.",
      "- CONSULTING3 `data/ca/bc/<place>/<type>/`: GeoBC WFS floodplain,",
      "  protected-area, recreation-site, heritage-area, historic-trail,",
      "  wildfire-perimeter, and school-district extracts for Trail,",
      "  100 Mile House, Cache Creek, Squamish, Harrison Hot Springs, Yale,",
      "  Delta, Port Moody, and Anyox where features exist — each with its",
      "  funnel entry in the same commit, OGL-BC.",
      "- CONSULTINGUSA1 `data/us/<state>/<city>/<theme>/`: OSM transport, civic,",
      "  recreation, historic, cemetery, hazards, and hydro GeoJSON for Seattle,",
      "  Tacoma, Salt Lake City, and Juneau — each with its funnel entry in the",
      "  same commit, ODbL.",
      "- Held-back merge (2026-12-15): newly extracted zoning, flood, wildfire,",
      "  contaminated, transit-route and catalogue-example extracts are",
      "  gap-filled to CONSULTING3 / CONSULTINGUSA1 under",
      "  `data/<country>/<jurisdiction>/<region>/<theme>/` with a funnel entry",
      "  in the same commit where feasible; see those repos' commits.",
      ""]
(ROOT/"docs/plan.md").write_text("\n".join(L))
print("plan written")
