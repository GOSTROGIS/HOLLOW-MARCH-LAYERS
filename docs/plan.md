# Layers plan

Non-utility, non-business layers for the 25 overworld regions, baked to
`data/<slug>.json` in the utilities shape (local metres from region origin).
OSM (ODbL) is the backbone everywhere; funnel-catalogue geometry is added
only where an unrestricted layer clearly intersects: BC GeoBC WFS
(Open Government Licence - British Columbia) for the BC regions, GeoYukon
ArcGIS (Open Government Licence - Yukon) for cairnmarket, and municipal
OGL ArcGIS services at washhouse-row and rushlight-fen. US catalogue
coverage for these themes is mostly licence-unverified or n/a, so US
regions are OSM-only; parcels/address points are licence-unclear in the
catalogue (55 in-region-jurisdiction sources, none verified-unrestricted)
and are reference-only in index.json, never published.

Per-region byte budget: 600 KB. Method: Douglas-Peucker simplification
(tolerance escalates 8m to 120m, boundary rings simplified harder and
clipped to the region bbox), then dense minor kinds drop in order
(steps/bridleways, then paths/tracks/pitches/playgrounds/bus stops,
then cycleways/grass/meadow/forest/gardens/transit platforms/farmland/
residential rings). Polygons publish as simplified closed rings.

## Inventory by theme

### transport — 44940 features

Kinds: trail:track 17217, trail:path 8042, bike:cycleway 4158, transit:platform 3224, pier 3026, rail:rail 2617, trail-catalogue 2450, transit:stop_position 1110, aeroway:taxiway 718, rail:abandoned 487, trail:steps 328, bike-catalogue 321, rail:disused 214, rail:light_rail 201, aeroway:helipad 140, transit:station 87, rail:subway 85, rail:tram 62, aeroway:runway 60, aeroway:apron 56, ferry-route 53, station 53, tram_stop 52, bus_stop 52, aeroway:aerodrome 43, subway_entrance 24, taxi 19, trail:bridleway 17, aeroway:terminal 12, halt 5, rail:preserved 3, ferry_terminal 2, bus_station 1, rail:funicular 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks.

### civic — 4082 features

Kinds: place_of_worship 846, school 597, dentist 325, clinic 235, government 225, social_facility 186, pharmacy 161, community_centre 157, post_office 153, fire_station 145, doctors 139, healthcare:alternative 131, library 116, theatre 97, kindergarten 83, police 65, healthcare:physiotherapist 63, townhall 53, hospital 39, healthcare:optometrist 28, arts_centre 27, college 25, university 24, healthcare:counselling 24, healthcare:psychotherapist 24, courthouse 19, healthcare:yes 17, healthcare:laboratory 13, healthcare:rehabilitation 11, healthcare:clinic 7, healthcare:audiologist 7, healthcare:blood_donation 5, healthcare:centre 5, healthcare:podiatrist 3, public_building 3, healthcare:speech_therapist 3, healthcare:occupational_therapist 3, healthcare:hospice 2, healthcare:dentist 2, healthcare:doctor 2, healthcare:midwife 2, healthcare:sample_collection 2, healthcare:massage_therapist 1, healthcare:birthing_centre 1, healthcare:pharmacy 1, healthcare:occupational_therapist; physiotherapist 1, healthcare:hospital 1, healthcare:electrologist 1, healthcare:nutritional_therapist 1, healthcare:nutrition_counseling 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 8765 features

Kinds: pitch 2059, swimming_pool 1990, park 1168, playground 852, viewpoint 439, park-catalogue 350, beach 320, camp_site 292, sports_centre 223, recreation-site 217, picnic_site 199, attraction 184, garden 148, track 140, marina 56, golf_course 47, playground-catalogue 33, ice_rink 20, stadium 17, dog_park 11

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables.

### hazards — 3092 features

Kinds: wildfire-perimeter 1271, flood-hazard 666, quarry 436, brownfield 216, fire-ignition 139, mineshaft 138, adit 117, fire-history 31, volcano 22, floodplain 16, hazard:school_zone 11, hazard:dangerous_junction 7, flood-catalogue 4, hazard:contamination 3, hazard:road_narrows 3, hazard:hiking 2, hazard:rattlesnakes 2, hazard:flooding 2, hazard:children 2, hazard:yes 1, hazard:landslide 1, mine 1, hazard:illegal_crossing 1

Repurposing: Floodplains/hazard zones become drowned ground with seasonal water; wildfire perimeters become burn scars with ash resources; quarries/mineshafts/adits become delve entrances; brownfields become blighted ground.

### landuse — 9512 features

Kinds: residential 3672, zoning 1028, retail 929, commercial 859, industrial 852, forest 540, grass 498, construction 379, religious 246, recreation_ground 184, meadow 161, landfill 87, military 45, railway 20, education 5, harbour 3, institutional 2, depot 2

Repurposing: Zoning/land-use rings become district character (residential rows, industrial yards, military ground) driving spawn tables, prices, and faction territory claims.

### agriculture — 1518 features

Kinds: farmland 1116, orchard 174, farmyard 132, greenhouse_horticulture 45, plant_nursery 44, vineyard 7

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over.

### cemetery — 139 features

Kinds: cemetery 139

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 1456 features

Kinds: ruins 262, memorial 233, building 152, museum 120, mine 116, monument 102, maritime 63, yes 59, gallery 50, mine_shaft 44, military 26, archaeological_site 24, road 22, boundary_stone 20, alley 13, fort 12, heritage 11, path 11, cannon 10, lighthouse 9, wreck 9, house 9, tomb 8, district 6, milestone 6, heritage-area 6, ship 5, railway_car 5, train_station 3, historic-trail 3, church 3, minecart 3, shelter 2, tower 2, school 2, naval 2, historic_district 1, city_gate 1, railway_station 1, aircraft 1, locomotive 1, logging_equipment 1, commercial 1, hotel 1, hospital 1, place_of_worship 1, chimney 1, civic 1, boundary_stone;yes 1, wayside_cross 1, wayside_shrine 1, object 1, anchor 1, aqueduct 1, Ranch 1, truck 1, crane 1, tractor 1, railway_and_ore_bin 1

Repurposing: Historic sites/trails/heritage areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 1086 features

Kinds: spring 814, waterfall 135, glacier 97, cave_entrance 26, hot_spring 13, geyser 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 2318 features

Kinds: nature_reserve 925, aboriginal_lands 338, administrative:8 285, protected_area 260, protected-area 121, administrative:10 113, administrative:9 85, political 83, administrative:6 51, school-district 32, administrative 15, administrative:4 5, aboriginal_lands:4 2, national_park 2, administrative:2 1

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 497225 | 3038 | 686 | 1160 | 32 | 1328 | 21 | 3 | 76 | 1 | 122 |
| blind-serai | 253455 | 958 | 20 | 135 | 34 | 15 | 4 | 1 | 7 | 222 | 17 |
| cairnmarket | 207068 | 257 | 19 | 32 | 844 | 81 | 0 | 10 | 23 | 0 | 106 |
| cinderward | 524906 | 1694 | 110 | 281 | 273 | 294 | 15 | 13 | 50 | 4 | 85 |
| court-common | 374562 | 551 | 28 | 135 | 364 | 106 | 18 | 1 | 6 | 1 | 58 |
| dunmire-ferry | 242396 | 1235 | 50 | 65 | 3 | 86 | 3 | 5 | 13 | 0 | 43 |
| ebb-strand | 96360 | 412 | 108 | 91 | 10 | 120 | 11 | 3 | 10 | 1 | 12 |
| far-mile | 328236 | 541 | 33 | 84 | 327 | 88 | 38 | 7 | 4 | 4 | 109 |
| gloamharbor | 283202 | 1499 | 115 | 210 | 4 | 275 | 5 | 4 | 102 | 0 | 264 |
| hollow-abbey | 152493 | 217 | 70 | 207 | 4 | 257 | 333 | 16 | 5 | 1 | 12 |
| howe-sound | 548455 | 3921 | 47 | 310 | 80 | 262 | 0 | 2 | 41 | 43 | 103 |
| innermost-village | 174702 | 804 | 50 | 80 | 5 | 68 | 4 | 4 | 15 | 1 | 111 |
| last-bed | 495124 | 2640 | 70 | 411 | 153 | 455 | 289 | 12 | 23 | 48 | 156 |
| mirror-salt | 116162 | 460 | 20 | 36 | 3 | 76 | 0 | 1 | 10 | 21 | 11 |
| ninth-mile | 296899 | 1030 | 24 | 60 | 133 | 55 | 4 | 7 | 72 | 26 | 110 |
| pale-measure | 563762 | 4592 | 869 | 883 | 67 | 748 | 19 | 14 | 187 | 12 | 136 |
| rime-lantern | 140118 | 649 | 113 | 133 | 5 | 127 | 1 | 2 | 14 | 6 | 74 |
| rushlight-fen | 564579 | 2992 | 394 | 1653 | 23 | 1205 | 577 | 2 | 91 | 0 | 178 |
| salt-watch | 254507 | 837 | 8 | 17 | 29 | 68 | 19 | 1 | 90 | 69 | 6 |
| sluice-chapel | 590404 | 4372 | 861 | 1106 | 73 | 1702 | 8 | 7 | 201 | 5 | 23 |
| smothered-kiln | 112033 | 8 | 0 | 47 | 33 | 0 | 0 | 0 | 0 | 86 | 42 |
| unclaimed-fields | 570791 | 2232 | 25 | 109 | 39 | 592 | 6 | 10 | 105 | 222 | 347 |
| washhouse-row | 512910 | 3521 | 297 | 1459 | 74 | 1291 | 0 | 2 | 70 | 3 | 147 |
| white-meridian | 563807 | 4695 | 46 | 30 | 284 | 96 | 132 | 9 | 162 | 219 | 30 |
| white-wells | 330310 | 1785 | 19 | 31 | 196 | 117 | 11 | 3 | 79 | 91 | 16 |

## Catalogue survey (funnel catalogue, region jurisdictions)

Counts are catalogue sources whose coverage jurisdictions intersect the
regions' provinces/states; most carry no bbox, so intersection with a
specific region was confirmed only for the services actually queried
above. Restricted/unclear-licence sources are listed as references in
index.json (catalogueSurvey) and their geometry is not published.

| theme | catalogue | unrestricted verified | restricted/unclear |
|---|---|---|---|
| transport | 139 | 115 | 24 |
| civic | 6 | 3 | 3 |
| recreation | 43 | 30 | 13 |
| hazards | 51 | 35 | 16 |
| landuse | 90 | 57 | 33 |
| parcels-addresses | 55 | 0 | 55 |
| hydro | 27 | 27 | 0 |
| boundary | 184 | 84 | 100 |
| agriculture | 34 | 20 | 14 |
| historic | 21 | 19 | 2 |
| environment | 261 | 213 | 48 |

## Honest gaps

- Zoning proper: only cairnmarket (GeoYukon community zoning) and any
  municipal zoning layers at washhouse-row/rushlight-fen; elsewhere
  landuse rings are the zoning proxy. US municipal zoning in the
  catalogue is licence n/a (Seattle, Juneau, Salt Lake City/County)
  and stays reference-only pending Gabriel's call.
- Parcels and address points: no verified-unrestricted catalogue source
  in the region jurisdictions; not published. Needs Gabriel's call on
  licence verification before any extraction.
- Flood/wildfire/contaminated: BC floodplains + historical fire
  perimeters and Yukon Dawson flood hazard + fire history are in;
  US FEMA/state hazard layers are not verified-unrestricted in the
  catalogue, so US hazards are OSM quarries/mines/brownfields only.
- Transit routes (as opposed to stops): OSM route relations were not
  baked (relation geometry is heavy and duplicative); stops, stations,
  rail lines, and ferry routes are in.
- Cemeteries/historic/hydro are only as complete as OSM tagging;
  rural regions (smothered-kiln, blind-serai, white-wells) are thin
  because the source is thin, not because extraction skipped them.
- Contaminated sites: no unrestricted catalogue layer found; OSM
  brownfield is the only proxy.

## Gap-fill published back to the funnel repos

- CONSULTING3 `data/ca/yt/dawson-city/`: GeoYukon flood hazard (sharded),
  trails, community zoning, fire history, fire ignition — each with its
  funnel entry (`-index.json`) in the same commit, OGL-Yukon.
- CONSULTING3 `data/ca/bc/<place>/<type>/`: GeoBC WFS floodplain,
  protected-area, recreation-site, heritage-area, historic-trail,
  wildfire-perimeter, and school-district extracts for Trail,
  100 Mile House, Cache Creek, Squamish, Harrison Hot Springs, Yale,
  Delta, Port Moody, and Anyox where features exist — each with its
  funnel entry in the same commit, OGL-BC. BC had no province tree in
  CONSULTING3 before this.
- CONSULTINGUSA1 `data/us/<state>/<city>/<theme>/`: OSM transport, civic,
  recreation, historic, cemetery, hazards, and hydro GeoJSON for Seattle,
  Tacoma, Salt Lake City, and Juneau — each with its funnel entry in the
  same commit, ODbL.
