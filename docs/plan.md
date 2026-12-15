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

### transport — 11314 features

Kinds: trail:path 3605, trail:track 2475, transit:platform 2354, rail:rail 966, bike:cycleway 641, trail:steps 584, pier 215, trail-catalogue 164, rail:disused 66, transit:station 59, rail:abandoned 49, aeroway:taxiway 34, rail:tram 29, tram_stop 22, transit:stop_position 13, aeroway:runway 10, station 9, aeroway:helipad 7, ferry-route 3, aeroway:aerodrome 3, bus_stop 2, halt 2, taxi 1, bus_station 1

Repurposing: Rail beds and ferry routes become caravan/iron roads and crossing quests; transit stops become wayshrines and fast-travel posts; trails/bike paths become hunter paths and smuggler cuts; aerodromes become rookery flats / balloon yards; piers and marinas become faction docks.

### civic — 333 features

Kinds: place_of_worship 51, clinic 48, dentist 30, doctors 24, government 24, school 23, post_office 21, pharmacy 16, community_centre 13, theatre 11, healthcare:alternative 8, library 8, social_facility 6, healthcare:physiotherapist 6, kindergarten 4, police 4, townhall 4, healthcare:optometrist 4, college 4, university 3, arts_centre 3, fire_station 3, healthcare:counselling 2, courthouse 2, healthcare:psychotherapist 2, healthcare:yes 2, hospital 2, healthcare:laboratory 1, healthcare:hospice 1, healthcare:blood_donation 1, healthcare:massage_therapist 1, healthcare:dentist 1

Repurposing: Schools become scriptoria and faction academies; hospitals/clinics become hospices (healing, plague quests); fire/police become watch houses; libraries become lore vaults; places of worship become shrines with rite mechanics; townhalls/courthouses become court seats for faction law.

### recreation — 387 features

Kinds: viewpoint 134, camp_site 63, attraction 50, picnic_site 30, park 25, track 19, pitch 18, playground 12, recreation-site 12, beach 7, sports_centre 6, marina 4, garden 3, golf_course 2, stadium 1, ice_rink 1

Repurposing: Parks/pitches/playgrounds become commons, muster fields, and festival grounds; beaches become landing/stranding sites; viewpoints become lookout towers; campsites become rest camps with ambush tables.

### hazards — 276 features

Kinds: fire-ignition 139, wildfire-perimeter 47, quarry 36, fire-history 15, adit 13, mineshaft 8, hazard:dangerous_junction 7, floodplain 6, flood-hazard 3, volcano 1, hazard:yes 1

Repurposing: Floodplains/hazard zones become drowned ground with seasonal water; wildfire perimeters become burn scars with ash resources; quarries/mineshafts/adits become delve entrances; brownfields become blighted ground.

### landuse — 66 features

Kinds: residential 37, commercial 12, grass 9, retail 6, industrial 2

Repurposing: Zoning/land-use rings become district character (residential rows, industrial yards, military ground) driving spawn tables, prices, and faction territory claims.

### agriculture — 5 features

Kinds: farmland 5

Repurposing: Farmland/orchards/vineyards become tithe fields, harvest events, and food-supply nodes factions fight over.

### cemetery — 0 features

Kinds: none

Repurposing: Graveyards become burial grounds: undead spawns, grave-goods loot, mourner NPCs, consecration quests.

### historic — 120 features

Kinds: memorial 48, museum 14, boundary_stone 13, yes 9, monument 8, gallery 6, archaeological_site 6, mine 4, building 2, historic-trail 2, shelter 2, ruins 2, wreck 2, railway_car 1, locomotive 1

Repurposing: Historic sites/trails/heritage areas become ruins, relic hunts, and named lore locations with original inhabitants.

### hydro — 276 features

Kinds: spring 217, waterfall 38, glacier 15, hot_spring 4, geyser 1, cave_entrance 1

Repurposing: Springs/hot springs become healing wells; waterfalls become power/ritual sites; glaciers become rime hazards and meltwater sources.

### boundary — 415 features

Kinds: administrative:8 202, nature_reserve 81, aboriginal_lands 41, administrative:6 36, protected_area 18, school-district 16, administrative:2 8, administrative:4 8, protected-area 5

Repurposing: Admin/protected/school-district lines become faction borders, toll crossings, sanctuary ground, and contested marches.

## Inventory by region

| region | bytes | transport | civic | recreation | hazards | landuse | agriculture | cemetery | historic | hydro | boundary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| anchor-field | 337915 | 4408 | 244 | 122 | 7 | 39 | 0 | 0 | 46 | 1 | 139 |
| blind-serai | 234981 | 951 | 13 | 49 | 29 | 1 | 0 | 0 | 5 | 221 | 17 |
| cairnmarket | 82201 | 255 | 8 | 14 | 157 | 0 | 0 | 0 | 11 | 0 | 33 |
| cinderward | 352021 | 1741 | 43 | 43 | 47 | 8 | 5 | 0 | 35 | 4 | 125 |
| howe-sound | 479893 | 3951 | 25 | 158 | 27 | 18 | 0 | 0 | 23 | 44 | 62 |
| smothered-kiln | 29893 | 8 | 0 | 1 | 9 | 0 | 0 | 0 | 0 | 6 | 39 |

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
