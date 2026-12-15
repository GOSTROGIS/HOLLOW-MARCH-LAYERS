# Layers plan

Non-utility, non-business layers for the 25 overworld regions, baked to
`data/<slug>.json` in the utilities shape (local metres from region origin).
OSM is the backbone everywhere, including transit route relations;
funnel-catalogue geometry is added wherever it intersects a region,
including the formerly manifest-reference-only restricted and
licence-unclear examples (zoning proper, BC Access-Only WFS layers,
state/municipal US layers). US flood, wildfire and contaminated ground
comes from free federal services: FEMA NFHL flood hazard zones (Esri
Living Atlas mirror; hazards.fema.gov was unreachable from the bake
host), MTBS burned-area boundaries, and EPA Cleanups/Superfund sites.
Canada contaminated ground comes from the Federal Contaminated Sites
Inventory, GeoYukon contaminated sites and the BC site remediation WFS.
Provenance is recorded per source in index.json and each region file;
licence/restricted flags do not gate publication. Parcels and address
points are out of scope and were not touched.

Per-region byte budget: 900 KB (raised from 600 KB for the held-back
merge; existing features are never dropped by that merge, new geometry
simplifies/thins first: transit segments thin before zoning/flood).
Method: Douglas-Peucker simplification with escalating tolerance,
bbox clipping, per-source feature caps, then dense minor kinds drop.
Polygons publish as simplified closed rings.

## Inventory by theme

### transport — 56557 features

Kinds: trail:track 17217, transit-route:bus 8633, trail:path 8042, bike:cycleway 4158, transit:platform 3224, pier 3026, rail:rail 2617, trail-catalogue 2450, road-catalogue 2168, transit:stop_position 1110, aeroway:taxiway 718, rail:abandoned 487, transit-route:train 354, trail:steps 328, bike-catalogue 321, transit-route:trolleybus 230, rail:disused 214, rail:light_rail 201, aeroway:helipad 140, transit:station 87, rail:subway 85, transit-route:light_rail 76, rail:tram 62, aeroway:runway 60, transit-route:subway 59, aeroway:apron 56, ferry-route 53, station 53, tram_stop 52, bus_stop 52, aeroway:aerodrome 43, transit-route:tram 39, trucking-zone 36, subway_entrance 24, taxi 19, transit-route:ferry 17, trail:bridleway 17, aeroway:terminal 12, port-of-entry 5, halt 5, rail:preserved 3, ferry_terminal 2, bus_station 1, rail:funicular 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit routes become scheduled caravan/ferry lines factions can tax, guard or ambush, and stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks; catalogue roads become king's-road grades (maintained, local, unimproved) with toll and ambush quality.

### civic — 4082 features

Kinds: place_of_worship 846, school 597, dentist 325, clinic 235, government 225, social_facility 186, pharmacy 161, community_centre 157, post_office 153, fire_station 145, doctors 139, healthcare:alternative 131, library 116, theatre 97, kindergarten 83, police 65, healthcare:physiotherapist 63, townhall 53, hospital 39, healthcare:optometrist 28, arts_centre 27, college 25, university 24, healthcare:counselling 24, healthcare:psychotherapist 24, courthouse 19, healthcare:yes 17, healthcare:laboratory 13, healthcare:rehabilitation 11, healthcare:clinic 7, healthcare:audiologist 7, healthcare:blood_donation 5, healthcare:centre 5, healthcare:podiatrist 3, public_building 3, healthcare:speech_therapist 3, healthcare:occupational_therapist 3, healthcare:hospice 2, healthcare:dentist 2, healthcare:doctor 2, healthcare:midwife 2, healthcare:sample_collection 2, healthcare:massage_therapist 1, healthcare:birthing_centre 1, healthcare:pharmacy 1, healthcare:occupational_therapist; physiotherapist 1, healthcare:hospital 1, healthcare:electrologist 1, healthcare:nutritional_therapist 1, healthcare:nutrition_counseling 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 13056 features

Kinds: crown-tenure 2097, pitch 2059, swimming_pool 1990, protected-conserved 1585, park 1168, playground 852, trail-catalogue 554, viewpoint 439, park-catalogue 405, beach 320, camp_site 292, sports_centre 223, recreation-site 217, picnic_site 199, attraction 184, garden 148, track 140, marina 56, golf_course 47, playground-catalogue 33, ice_rink 20, stadium 17, dog_park 11

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables; crown tenures and protected/conserved areas become granted commons and sanctuary ground with tenure disputes.

### hazards — 22225 features

Kinds: flood 11123, contaminated 2226, fire-ignition 1709, fire-threat 1577, wildfire-perimeter 1271, fuel-type 1140, burn-severity 1109, flood-hazard 666, quarry 436, brownfield 216, wildfire 195, fuel-treatment 147, mineshaft 138, adit 117, wui-risk 35, fire-history 31, volcano 22, floodplain 16, hazard:school_zone 11, hazard:dangerous_junction 7, fire-centre 7, fire-hotspot 4, flood-catalogue 4, hazard:contamination 3, hazard:road_narrows 3, hazard:hiking 2, hazard:rattlesnakes 2, hazard:flooding 2, hazard:children 2, hazard:yes 1, hazard:landslide 1, mine 1, hazard:illegal_crossing 1

Repurposing: Flood zones become drowned ground with seasonal water and flood-quest timing; wildfire perimeters and burn severity become burn scars with ash resources and regrowth stages; fuel type/threat/WUI rings become fire-risk ground where camps and sieges can go wrong; quarries/mineshafts/adits become delve entrances; contaminated and remediation sites become blighted ground with sickness, salvage and cleansing quests; fire centres become watch-tower seats.

### landuse — 20711 features

Kinds: zoning 8991, residential 3672, land-plan 1642, zoning-future 964, retail 929, commercial 859, industrial 852, zoning-regional 630, forest 540, grass 498, construction 379, religious 246, recreation_ground 184, meadow 161, landfill 87, military 45, railway 20, education 5, harbour 3, institutional 2, depot 2

Repurposing: Zoning districts proper now drive district character (residential rows, industrial yards, commercial fronts, military ground) for spawn tables, prices, and faction territory claims; future-land-use and land-plan rings become contested development ground factions scheme over.

### agriculture — 2504 features

Kinds: farmland 1116, alr-application 794, orchard 174, land-reserve 145, farmyard 132, williamson-act 47, greenhouse_horticulture 45, plant_nursery 44, vineyard 7

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over; the agricultural land reserve becomes protected tithe ground, and ALR applications become enclosure disputes.

### cemetery — 139 features

Kinds: cemetery 139

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 1748 features

Kinds: historic-environment 287, ruins 262, memorial 233, building 152, museum 120, mine 116, monument 102, maritime 63, yes 59, gallery 50, mine_shaft 44, military 26, archaeological_site 24, road 22, boundary_stone 20, alley 13, fort 12, heritage 11, path 11, cannon 10, lighthouse 9, wreck 9, house 9, tomb 8, district 6, milestone 6, heritage-area 6, ship 5, railway_car 5, culture-area 5, train_station 3, historic-trail 3, church 3, minecart 3, shelter 2, tower 2, school 2, naval 2, historic_district 1, city_gate 1, railway_station 1, aircraft 1, locomotive 1, logging_equipment 1, commercial 1, hotel 1, hospital 1, place_of_worship 1, chimney 1, civic 1, boundary_stone;yes 1, wayside_cross 1, wayside_shrine 1, object 1, anchor 1, aqueduct 1, Ranch 1, truck 1, crane 1, tractor 1, railway_and_ore_bin 1

Repurposing: Historic sites/trails/heritage and culture areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 14735 features

Kinds: waterway:stream 12625, spring 814, natural:water 621, waterway:river 339, waterfall 135, glacier 97, natural:bay 57, cave_entrance 26, hot_spring 13, waterway:canal 6, geyser 1, waterway:dam 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 3986 features

Kinds: nature_reserve 925, building-catalogue 800, cadastre 773, aboriginal_lands 338, administrative:8 285, protected_area 260, protected-area 121, administrative:10 113, administrative:9 85, political 83, urban-growth 59, administrative:6 51, school-district 32, game-unit 31, administrative 15, region-catalogue 5, administrative:4 5, aboriginal_lands:4 2, national_park 2, administrative:2 1

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches; urban-growth, game-unit, cadastre and region lines become hunting rights, survey disputes and marcher lordships.

### environment — 5563 features

Kinds: critical-habitat 2637, cutblock 1542, ogsr 779, pest-infestation 319, road-section 237, forest-tenure 49

Repurposing: Critical habitat becomes protected beast ground; cutblocks and forest tenures become logging camps and timber wars; pest infestation becomes blight spreading through the March; old-growth deferral areas become ancient groves no faction may fell without consequence.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary | environment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 796449 | 4398 | 686 | 1160 | 340 | 2734 | 21 | 3 | 76 | 1 | 334 | 0 |
| blind-serai | 420933 | 1382 | 20 | 135 | 141 | 579 | 4 | 1 | 7 | 222 | 17 | 0 |
| cairnmarket | 895593 | 257 | 19 | 32 | 8269 | 138 | 0 | 10 | 23 | 295 | 106 | 2 |
| cinderward | 882542 | 2274 | 110 | 662 | 1656 | 624 | 301 | 13 | 111 | 4 | 85 | 601 |
| court-common | 414281 | 659 | 28 | 135 | 659 | 106 | 18 | 1 | 6 | 1 | 58 | 0 |
| dunmire-ferry | 891629 | 1358 | 50 | 65 | 126 | 86 | 3 | 5 | 13 | 8357 | 269 | 0 |
| ebb-strand | 111376 | 412 | 108 | 91 | 70 | 120 | 11 | 3 | 10 | 1 | 12 | 0 |
| far-mile | 883159 | 625 | 33 | 888 | 1585 | 729 | 353 | 7 | 14 | 4 | 109 | 1298 |
| gloamharbor | 851704 | 1936 | 115 | 210 | 327 | 918 | 5 | 4 | 102 | 4643 | 473 | 0 |
| hollow-abbey | 200410 | 437 | 70 | 207 | 97 | 267 | 333 | 16 | 5 | 1 | 12 | 0 |
| howe-sound | 872213 | 4128 | 47 | 1344 | 977 | 694 | 53 | 2 | 55 | 43 | 103 | 859 |
| innermost-village | 320772 | 878 | 50 | 80 | 1006 | 68 | 4 | 4 | 15 | 1 | 332 | 0 |
| last-bed | 547241 | 2846 | 70 | 411 | 572 | 455 | 289 | 12 | 23 | 48 | 156 | 0 |
| mirror-salt | 167086 | 717 | 20 | 38 | 197 | 76 | 0 | 1 | 10 | 21 | 11 | 0 |
| ninth-mile | 841514 | 1377 | 24 | 1227 | 1147 | 79 | 40 | 7 | 84 | 26 | 310 | 2077 |
| pale-measure | 881939 | 6438 | 869 | 883 | 646 | 2649 | 19 | 14 | 187 | 12 | 136 | 0 |
| rime-lantern | 243437 | 911 | 113 | 133 | 839 | 127 | 1 | 2 | 14 | 6 | 74 | 0 |
| rushlight-fen | 885106 | 4016 | 394 | 1921 | 874 | 1836 | 800 | 2 | 203 | 354 | 378 | 30 |
| salt-watch | 329339 | 837 | 8 | 410 | 80 | 68 | 19 | 1 | 90 | 69 | 6 | 0 |
| sluice-chapel | 844661 | 5711 | 861 | 1106 | 346 | 3411 | 8 | 7 | 201 | 5 | 23 | 0 |
| smothered-kiln | 429018 | 164 | 0 | 95 | 603 | 420 | 0 | 0 | 2 | 86 | 242 | 530 |
| unclaimed-fields | 700545 | 2371 | 25 | 109 | 83 | 1144 | 53 | 10 | 105 | 222 | 347 | 0 |
| washhouse-row | 803386 | 5442 | 297 | 1653 | 931 | 1299 | 26 | 2 | 151 | 3 | 347 | 166 |
| white-meridian | 644238 | 4695 | 46 | 30 | 382 | 788 | 132 | 9 | 162 | 219 | 30 | 0 |
| white-wells | 546251 | 2288 | 19 | 31 | 272 | 1296 | 11 | 3 | 79 | 91 | 16 | 0 |

## Catalogue survey (funnel catalogue, region jurisdictions)

Counts are catalogue sources whose coverage jurisdictions intersect the
regions' provinces/states. The restricted/unclear examples are now
published wherever their geometry intersects a region bbox; the rest
are listed plainly below and in index.json (catalogueSurvey).

| theme | catalogue | unrestricted verified | restricted/unclear | examples published |
|---|---|---|---|---|
| transport | 139 | 115 | 24 | 10 |
| civic | 6 | 3 | 3 | 0 |
| recreation | 43 | 30 | 13 | 9 |
| hazards | 51 | 35 | 16 | 8 |
| landuse | 90 | 57 | 33 | 3 |
| parcels-addresses | 55 | 0 | 55 | 0 |
| hydro | 27 | 27 | 0 | 0 |
| boundary | 184 | 84 | 100 | 7 |
| agriculture | 34 | 20 | 14 | 2 |
| historic | 21 | 19 | 2 | 2 |
| environment | 261 | 213 | 48 | 10 |

## Unfetchable / non-intersecting, plainly

- bc-traffic-icbc-reported-crashes: Tableau dashboard only, no geometry endpoint.
- us-nv-ndot-state-maintained-routes: queried, no geometry intersects any region bbox.
- contacts-bc-school-contacts: no endpoint; contact facts, not geometry.
- statcan-odef: zip download; schools already carried from OSM, not extracted.
- contacts-bc-school-districts: no endpoint; contact facts, not geometry.
- bc-databc-clab-national-parks: queried, no geometry intersects any region bbox.
- us-nv-ndow-wildlife-management-areas: queried, no geometry intersects any region bbox.
- us-id-idpr-parks-facilities: queried, no geometry intersects any region bbox.
- ca-nfdb-large-fires: CWFIS GeoServer returned 502 at bake time.
- ca-nbac-fire-perimeters: CWFIS GeoServer returned 502 at bake time (BC/Yukon perimeters already in from GeoBC/GeoYukon; FIRMS hotspots published).
- ca-cwfis-hotspots-last24h-live: CWFIS GeoServer returned 502 at bake time (NASA FIRMS hotspots published instead).
- bc-databc-prot-bans-and-prohibitions-sp: queried, no geometry intersects any region bbox.
- ca-bc-surrey-indexed-layer-237: no endpoint in catalogue (Surrey zoning proper published where it intersects).
- ca-bc-surrey-indexed-layer-239: no endpoint in catalogue (Surrey zoning proper published where it intersects).
- yt-whitehorse-zoning: no endpoint in catalogue; Whitehorse is outside every region bbox.
- bc-vancouver-zoning: queried, no geometry intersects any region bbox.
- bc-prince-george-zoning-live: queried, no geometry intersects any region bbox.
- bc-surrey-zoning-live: queried, no geometry intersects any region bbox.
- us-wa-king-zoning-unincorporated: queried, no geometry intersects any region bbox.
- us-ca-los-angeles-generalized-zoning: queried, no geometry intersects any region bbox.
- us-ca-los-angeles-general-plan-land-use: queried, no geometry intersects any region bbox.
- parcels-addresses: out of scope, not touched.
- work-engines-infra-engine-data-parks: no endpoint in catalogue.
- work-engines-infra-engine-data-indian-reserves: no endpoint in catalogue.
- bc-site-registry: no endpoint in catalogue (BC site remediation WFS published instead).
- ca-land-cover-2020: WMS/raster only, no vector geometry endpoint.
- nrcan-landcover-2020: WMS/raster only, no vector geometry endpoint.
- ca-farm-cattle2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-capital2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-land-use2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-expenses2020-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-revenues2020-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-farm-size2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-land-inputs2020-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-other-livestock2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-pigs2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-farm-sheep2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- ca-conserved-terrestrial2025-provinces: province-level CSV, no region geometry.
- ca-farm-poultry2021-divisions: census-division aggregate table; no hosted division geometry in catalogue, not extracted.
- us-ak-juneau-zoning is also listed above if the Juneau server was still down.
- Zoning caps: Seattle and Salt Lake City zoning are feature-capped and
  simplified hard to hold the 900 KB budget; the full extracts are in
  the funnel gap-fill where published.
- Cemeteries/historic/hydro are only as complete as OSM tagging;
  rural regions are thin because the source is thin.

## Gap-fill published back to the funnel repos

- CONSULTING3 `data/ca/yt/dawson-city/`: GeoYukon flood hazard (sharded),
  trails, community zoning, fire history, fire ignition — each with its
  funnel entry (`-index.json`) in the same commit, OGL-Yukon.
- CONSULTING3 `data/ca/bc/<place>/<type>/`: GeoBC WFS floodplain,
  protected-area, recreation-site, heritage-area, historic-trail,
  wildfire-perimeter, and school-district extracts for Trail,
  100 Mile House, Cache Creek, Squamish, Harrison Hot Springs, Yale,
  Delta, Port Moody, and Anyox where features exist — each with its
  funnel entry in the same commit, OGL-BC.
- CONSULTINGUSA1 `data/us/<state>/<city>/<theme>/`: OSM transport, civic,
  recreation, historic, cemetery, hazards, and hydro GeoJSON for Seattle,
  Tacoma, Salt Lake City, and Juneau — each with its funnel entry in the
  same commit, ODbL.
- Held-back merge (2026-12-15): newly extracted zoning, flood, wildfire,
  contaminated, transit-route and catalogue-example extracts are
  gap-filled to CONSULTING3 / CONSULTINGUSA1 under
  `data/<country>/<jurisdiction>/<region>/<theme>/` with a funnel entry
  in the same commit where feasible; see those repos' commits.
