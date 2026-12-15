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

### transport — 26563 features

Kinds: trail:track 9443, trail:path 4997, transit:platform 4109, bike:cycleway 2751, rail:rail 1548, trail:steps 1469, aeroway:taxiway 617, pier 368, transit:stop_position 296, rail:light_rail 177, rail:abandoned 175, trail-catalogue 164, rail:disused 117, transit:station 76, rail:tram 41, station 41, aeroway:runway 38, tram_stop 35, ferry-route 33, bus_stop 22, aeroway:aerodrome 16, aeroway:helipad 13, taxi 13, halt 2, bus_station 1, rail:funicular 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks.

### civic — 779 features

Kinds: place_of_worship 99, clinic 83, dentist 81, government 66, school 61, pharmacy 55, post_office 41, social_facility 34, doctors 33, community_centre 30, theatre 22, healthcare:alternative 21, kindergarten 19, healthcare:counselling 17, police 15, library 15, healthcare:physiotherapist 10, fire_station 10, healthcare:psychotherapist 8, townhall 7, university 7, healthcare:yes 7, healthcare:optometrist 6, healthcare:rehabilitation 5, arts_centre 4, college 4, courthouse 3, hospital 3, healthcare:hospice 2, healthcare:audiologist 2, healthcare:centre 2, healthcare:laboratory 1, healthcare:blood_donation 1, healthcare:massage_therapist 1, healthcare:speech_therapist 1, healthcare:clinic 1, healthcare:dentist 1, healthcare:doctor 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 611 features

Kinds: viewpoint 193, attraction 85, picnic_site 75, camp_site 70, pitch 38, park 36, playground 29, track 27, sports_centre 17, recreation-site 12, beach 7, garden 6, marina 5, swimming_pool 5, golf_course 2, dog_park 2, stadium 1, ice_rink 1

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables.

### hazards — 771 features

Kinds: quarry 300, fire-ignition 139, mineshaft 138, adit 103, wildfire-perimeter 47, fire-history 15, hazard:dangerous_junction 7, volcano 7, floodplain 6, flood-hazard 3, hazard:road_narrows 3, hazard:rattlesnakes 2, hazard:yes 1

Repurposing: Floodplains/hazard zones become drowned ground with seasonal water; wildfire perimeters become burn scars with ash resources; quarries/mineshafts/adits become delve entrances; brownfields become blighted ground.

### landuse — 96 features

Kinds: residential 56, commercial 12, grass 10, military 9, retail 6, industrial 3

Repurposing: Zoning/land-use rings become district character (residential rows, industrial yards, military ground) driving spawn tables, prices, and faction territory claims.

### agriculture — 5 features

Kinds: farmland 5

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over.

### cemetery — 2 features

Kinds: cemetery 2

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 395 features

Kinds: memorial 105, mine 86, monument 59, mine_shaft 29, museum 28, gallery 25, yes 17, boundary_stone 13, archaeological_site 7, ruins 7, building 2, historic-trail 2, shelter 2, wreck 2, heritage 2, tomb 2, minecart 2, railway_car 1, locomotive 1, school 1, chimney 1, milestone 1

Repurposing: Historic sites/trails/heritage areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 613 features

Kinds: spring 537, waterfall 43, glacier 15, hot_spring 9, cave_entrance 8, geyser 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 657 features

Kinds: administrative:8 232, nature_reserve 158, administrative:10 95, administrative:6 45, aboriginal_lands 41, political 27, protected_area 22, school-district 16, administrative:2 8, administrative:4 8, protected-area 5

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 337915 | 4408 | 244 | 122 | 7 | 39 | 0 | 0 | 46 | 1 | 139 |
| blind-serai | 234981 | 951 | 13 | 49 | 29 | 1 | 0 | 0 | 5 | 221 | 17 |
| cairnmarket | 82201 | 255 | 8 | 14 | 157 | 0 | 0 | 0 | 11 | 0 | 33 |
| cinderward | 352021 | 1741 | 43 | 43 | 47 | 8 | 5 | 0 | 35 | 4 | 125 |
| ebb-strand | 55244 | 371 | 37 | 21 | 0 | 2 | 0 | 0 | 6 | 1 | 9 |
| howe-sound | 479893 | 3951 | 25 | 158 | 27 | 18 | 0 | 0 | 23 | 44 | 62 |
| mirror-salt | 69598 | 262 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 6 | 8 |
| pale-measure | 572834 | 7326 | 358 | 164 | 14 | 21 | 0 | 1 | 123 | 12 | 130 |
| rime-lantern | 85363 | 542 | 29 | 24 | 2 | 5 | 0 | 0 | 11 | 5 | 49 |
| salt-watch | 110720 | 294 | 0 | 0 | 27 | 0 | 0 | 0 | 90 | 4 | 2 |
| smothered-kiln | 29893 | 8 | 0 | 1 | 9 | 0 | 0 | 0 | 0 | 6 | 39 |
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
