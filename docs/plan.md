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

### transport — 34881 features

Kinds: trail:track 14289, trail:path 6169, transit:platform 3529, bike:cycleway 3528, rail:rail 1883, pier 1552, transit:stop_position 1086, trail:steps 705, aeroway:taxiway 692, rail:abandoned 382, rail:light_rail 201, rail:disused 182, trail-catalogue 164, transit:station 87, rail:tram 62, tram_stop 52, bus_stop 52, aeroway:runway 51, aeroway:helipad 49, station 46, ferry-route 38, aeroway:aerodrome 25, aeroway:apron 17, taxi 14, subway_entrance 14, aeroway:terminal 6, halt 2, ferry_terminal 2, bus_station 1, rail:funicular 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks.

### civic — 2415 features

Kinds: place_of_worship 500, school 306, dentist 206, clinic 162, government 134, social_facility 118, healthcare:alternative 100, doctors 95, post_office 88, pharmacy 88, community_centre 74, theatre 73, library 71, kindergarten 60, fire_station 57, healthcare:physiotherapist 42, police 29, healthcare:psychotherapist 22, healthcare:counselling 21, hospital 19, healthcare:optometrist 17, arts_centre 17, townhall 16, college 15, university 13, courthouse 12, healthcare:yes 10, healthcare:rehabilitation 9, healthcare:laboratory 7, healthcare:clinic 6, healthcare:blood_donation 4, healthcare:audiologist 3, healthcare:centre 3, healthcare:hospice 2, healthcare:speech_therapist 2, healthcare:dentist 2, healthcare:doctor 2, healthcare:occupational_therapist 2, healthcare:massage_therapist 1, healthcare:podiatrist 1, healthcare:pharmacy 1, healthcare:occupational_therapist; physiotherapist 1, healthcare:hospital 1, healthcare:electrologist 1, healthcare:nutritional_therapist 1, healthcare:nutrition_counseling 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 3036 features

Kinds: swimming_pool 666, pitch 587, park 483, viewpoint 277, playground 259, attraction 144, picnic_site 143, camp_site 118, garden 92, beach 67, sports_centre 67, track 47, marina 38, golf_course 18, stadium 12, recreation-site 12, dog_park 4, ice_rink 2

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables.

### hazards — 953 features

Kinds: quarry 329, mineshaft 140, fire-ignition 139, brownfield 113, adit 109, wildfire-perimeter 47, volcano 22, fire-history 15, hazard:school_zone 11, hazard:dangerous_junction 7, floodplain 6, flood-hazard 3, hazard:road_narrows 3, hazard:hiking 2, hazard:rattlesnakes 2, hazard:flooding 2, hazard:yes 1, hazard:illegal_crossing 1, hazard:contamination 1

Repurposing: Floodplains/hazard zones become drowned ground with seasonal water; wildfire perimeters become burn scars with ash resources; quarries/mineshafts/adits become delve entrances; brownfields become blighted ground.

### landuse — 3795 features

Kinds: residential 1474, retail 513, commercial 437, forest 412, industrial 239, construction 199, grass 170, religious 130, meadow 91, recreation_ground 76, military 26, railway 16, landfill 5, education 4, depot 2, institutional 1

Repurposing: Zoning/land-use rings become district character (residential rows, industrial yards, military ground) driving spawn tables, prices, and faction territory claims.

### agriculture — 395 features

Kinds: orchard 163, farmland 148, plant_nursery 38, farmyard 28, greenhouse_horticulture 12, vineyard 6

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over.

### cemetery — 55 features

Kinds: cemetery 55

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 898 features

Kinds: memorial 197, mine 112, monument 84, museum 69, maritime 61, yes 51, ruins 49, mine_shaft 43, building 42, gallery 37, military 26, boundary_stone 13, alley 13, fort 11, heritage 11, cannon 10, tomb 8, archaeological_site 7, wreck 5, district 5, house 5, milestone 5, lighthouse 4, ship 3, church 3, historic-trail 2, shelter 2, school 2, naval 2, minecart 2, railway_car 1, aircraft 1, locomotive 1, commercial 1, hotel 1, hospital 1, place_of_worship 1, chimney 1, anchor 1, aqueduct 1, Ranch 1, truck 1, crane 1, tractor 1

Repurposing: Historic sites/trails/heritage areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 922 features

Kinds: spring 812, waterfall 57, cave_entrance 23, glacier 17, hot_spring 12, geyser 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 1431 features

Kinds: nature_reserve 637, administrative:8 278, protected_area 220, administrative:10 97, administrative:6 77, aboriginal_lands 54, political 27, school-district 16, administrative:4 12, administrative:2 8, protected-area 5

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 337915 | 4408 | 244 | 122 | 7 | 39 | 0 | 0 | 46 | 1 | 139 |
| blind-serai | 234981 | 951 | 13 | 49 | 29 | 1 | 0 | 0 | 5 | 221 | 17 |
| cairnmarket | 82201 | 255 | 8 | 14 | 157 | 0 | 0 | 0 | 11 | 0 | 33 |
| cinderward | 352021 | 1741 | 43 | 43 | 47 | 8 | 5 | 0 | 35 | 4 | 125 |
| dunmire-ferry | 201389 | 1196 | 18 | 3 | 2 | 2 | 0 | 0 | 9 | 0 | 17 |
| ebb-strand | 55244 | 371 | 37 | 21 | 0 | 2 | 0 | 0 | 6 | 1 | 9 |
| gloamharbor | 283202 | 1499 | 115 | 210 | 4 | 275 | 5 | 4 | 102 | 0 | 264 |
| hollow-abbey | 152493 | 217 | 70 | 207 | 4 | 257 | 333 | 16 | 5 | 1 | 12 |
| howe-sound | 479893 | 3951 | 25 | 158 | 27 | 18 | 0 | 0 | 23 | 44 | 62 |
| innermost-village | 148268 | 795 | 10 | 19 | 3 | 0 | 0 | 1 | 11 | 1 | 98 |
| mirror-salt | 116162 | 460 | 20 | 36 | 3 | 76 | 0 | 1 | 10 | 21 | 11 |
| pale-measure | 563762 | 4592 | 869 | 883 | 67 | 748 | 19 | 14 | 187 | 12 | 136 |
| rime-lantern | 85363 | 542 | 29 | 24 | 2 | 5 | 0 | 0 | 11 | 5 | 49 |
| salt-watch | 254507 | 837 | 8 | 17 | 29 | 68 | 19 | 1 | 90 | 69 | 6 |
| sluice-chapel | 590404 | 4372 | 861 | 1106 | 73 | 1702 | 8 | 7 | 201 | 5 | 23 |
| smothered-kiln | 29893 | 8 | 0 | 1 | 9 | 0 | 0 | 0 | 0 | 6 | 39 |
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
