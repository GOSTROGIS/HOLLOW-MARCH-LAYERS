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

### transport — 42558 features

Kinds: trail:track 17203, trail:path 8034, transit:platform 4255, bike:cycleway 4153, rail:rail 2388, pier 2241, transit:stop_position 1110, trail:steps 748, aeroway:taxiway 718, rail:abandoned 470, rail:light_rail 201, rail:disused 198, trail-catalogue 164, aeroway:helipad 119, transit:station 96, rail:tram 62, aeroway:runway 60, ferry-route 53, tram_stop 52, bus_stop 52, station 50, aeroway:aerodrome 34, aeroway:apron 30, trail:bridleway 17, taxi 15, subway_entrance 15, aeroway:terminal 9, halt 5, ferry_terminal 2, bus_station 1, rail:funicular 1, rail:preserved 1, rail:subway 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks.

### civic — 3053 features

Kinds: place_of_worship 593, school 416, dentist 253, clinic 189, government 164, social_facility 146, pharmacy 126, post_office 120, healthcare:alternative 117, community_centre 115, doctors 103, fire_station 96, library 87, theatre 82, kindergarten 68, healthcare:physiotherapist 54, police 46, townhall 36, hospital 27, healthcare:optometrist 25, healthcare:psychotherapist 24, healthcare:counselling 22, arts_centre 19, college 16, healthcare:yes 15, courthouse 13, university 13, healthcare:laboratory 11, healthcare:rehabilitation 10, healthcare:audiologist 7, healthcare:clinic 6, healthcare:blood_donation 4, healthcare:centre 4, healthcare:speech_therapist 3, healthcare:occupational_therapist 3, healthcare:hospice 2, public_building 2, healthcare:dentist 2, healthcare:doctor 2, healthcare:podiatrist 2, healthcare:midwife 2, healthcare:massage_therapist 1, healthcare:sample_collection 1, healthcare:pharmacy 1, healthcare:occupational_therapist; physiotherapist 1, healthcare:hospital 1, healthcare:electrologist 1, healthcare:nutritional_therapist 1, healthcare:nutrition_counseling 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 5815 features

Kinds: pitch 1408, swimming_pool 1253, park 755, playground 589, viewpoint 384, beach 216, recreation-site 214, camp_site 200, picnic_site 185, attraction 141, sports_centre 139, garden 123, track 86, marina 48, golf_course 36, ice_rink 16, stadium 13, dog_park 9

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables.

### hazards — 2256 features

Kinds: wildfire-perimeter 1249, quarry 380, brownfield 146, fire-ignition 139, mineshaft 137, adit 117, volcano 22, fire-history 15, floodplain 14, hazard:school_zone 11, hazard:dangerous_junction 7, flood-hazard 3, hazard:contamination 3, hazard:road_narrows 3, hazard:hiking 2, hazard:rattlesnakes 2, hazard:flooding 2, hazard:yes 1, hazard:landslide 1, mine 1, hazard:illegal_crossing 1

Repurposing: Floodplains/hazard zones become drowned ground with seasonal water; wildfire perimeters become burn scars with ash resources; quarries/mineshafts/adits become delve entrances; brownfields become blighted ground.

### landuse — 6234 features

Kinds: residential 2887, retail 678, commercial 542, forest 520, industrial 451, grass 410, construction 260, religious 177, recreation_ground 126, meadow 112, military 27, landfill 18, railway 17, education 4, institutional 2, depot 2, harbour 1

Repurposing: Zoning/land-use rings become district character (residential rows, industrial yards, military ground) driving spawn tables, prices, and faction territory claims.

### agriculture — 1331 features

Kinds: farmland 980, orchard 169, farmyard 93, plant_nursery 41, greenhouse_horticulture 41, vineyard 7

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over.

### cemetery — 99 features

Kinds: cemetery 99

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 1127 features

Kinds: memorial 211, mine 116, building 107, monument 96, museum 92, ruins 61, maritime 61, yes 56, gallery 48, mine_shaft 44, military 26, archaeological_site 24, road 22, boundary_stone 20, alley 13, fort 11, heritage 11, path 11, cannon 10, tomb 8, house 7, wreck 6, milestone 6, district 5, railway_car 4, ship 4, heritage-area 4, lighthouse 4, train_station 3, historic-trail 3, church 3, shelter 2, tower 2, school 2, naval 2, minecart 2, railway_station 1, aircraft 1, locomotive 1, logging_equipment 1, commercial 1, hotel 1, hospital 1, place_of_worship 1, chimney 1, civic 1, boundary_stone;yes 1, wayside_cross 1, wayside_shrine 1, object 1, anchor 1, aqueduct 1, Ranch 1, truck 1, crane 1, tractor 1

Repurposing: Historic sites/trails/heritage areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 1080 features

Kinds: spring 812, waterfall 132, glacier 96, cave_entrance 26, hot_spring 13, geyser 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 2046 features

Kinds: nature_reserve 774, administrative:8 282, aboriginal_lands 277, protected_area 248, protected-area 108, administrative:10 97, administrative:9 82, political 76, administrative:6 58, school-district 28, administrative 8, administrative:4 5, national_park 2, administrative:2 1

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 337915 | 4408 | 244 | 122 | 7 | 39 | 0 | 0 | 46 | 1 | 139 |
| blind-serai | 234981 | 951 | 13 | 49 | 29 | 1 | 0 | 0 | 5 | 221 | 17 |
| cairnmarket | 82201 | 255 | 8 | 14 | 157 | 0 | 0 | 0 | 11 | 0 | 33 |
| cinderward | 524906 | 1694 | 110 | 281 | 273 | 294 | 15 | 13 | 50 | 4 | 85 |
| court-common | 374562 | 551 | 28 | 135 | 364 | 106 | 18 | 1 | 6 | 1 | 58 |
| dunmire-ferry | 201389 | 1196 | 18 | 3 | 2 | 2 | 0 | 0 | 9 | 0 | 17 |
| ebb-strand | 55244 | 371 | 37 | 21 | 0 | 2 | 0 | 0 | 6 | 1 | 9 |
| far-mile | 328236 | 541 | 33 | 84 | 327 | 88 | 38 | 7 | 4 | 4 | 109 |
| gloamharbor | 283202 | 1499 | 115 | 210 | 4 | 275 | 5 | 4 | 102 | 0 | 264 |
| hollow-abbey | 152493 | 217 | 70 | 207 | 4 | 257 | 333 | 16 | 5 | 1 | 12 |
| howe-sound | 548455 | 3921 | 47 | 310 | 80 | 262 | 0 | 2 | 41 | 43 | 103 |
| innermost-village | 148268 | 795 | 10 | 19 | 3 | 0 | 0 | 1 | 11 | 1 | 98 |
| last-bed | 495124 | 2640 | 70 | 411 | 153 | 455 | 289 | 12 | 23 | 48 | 156 |
| mirror-salt | 116162 | 460 | 20 | 36 | 3 | 76 | 0 | 1 | 10 | 21 | 11 |
| ninth-mile | 296899 | 1030 | 24 | 60 | 133 | 55 | 4 | 7 | 72 | 26 | 110 |
| pale-measure | 563762 | 4592 | 869 | 883 | 67 | 748 | 19 | 14 | 187 | 12 | 136 |
| rime-lantern | 85363 | 542 | 29 | 24 | 2 | 5 | 0 | 0 | 11 | 5 | 49 |
| rushlight-fen | 564579 | 2992 | 394 | 1653 | 23 | 1205 | 577 | 2 | 91 | 0 | 178 |
| salt-watch | 254507 | 837 | 8 | 17 | 29 | 68 | 19 | 1 | 90 | 69 | 6 |
| sluice-chapel | 590404 | 4372 | 861 | 1106 | 73 | 1702 | 8 | 7 | 201 | 5 | 23 |
| smothered-kiln | 112033 | 8 | 0 | 47 | 33 | 0 | 0 | 0 | 0 | 86 | 42 |
| unclaimed-fields | 570791 | 2232 | 25 | 109 | 39 | 592 | 6 | 10 | 105 | 222 | 347 |
| white-meridian | 595612 | 4677 | 14 | 8 | 267 | 0 | 0 | 1 | 16 | 218 | 28 |
| white-wells | 301351 | 1777 | 6 | 6 | 184 | 2 | 0 | 0 | 25 | 91 | 16 |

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
