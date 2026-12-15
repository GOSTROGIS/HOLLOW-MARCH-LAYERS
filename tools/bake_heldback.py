#!/usr/bin/env python3
"""Merge held-back layers into data/<slug>.json (existing features untouched).

Gabriel's ruling 2026-12-15: publish zoning, US flood/wildfire/contaminated,
transit routes and the catalogue's manifest-reference-only (restricted /
licence-unclear) examples regardless of licence/restricted flags.
Provenance is recorded per source in each region file's `sources` and in
index.json; there is no licence gating. Free fetch only; sources that
cannot be fetched are listed in docs/plan.md / index.json catalogueSurvey.
Parcels/address points are out of scope (not touched).

New kinds: landuse/zoning(+zoning-future, land-plan), hazards/flood,
hazards/wildfire, hazards/contaminated, transport/transit-route:<mode>,
plus catalogue kinds per restricted example. Budget <=900 KB/region:
new geometry is simplified/thinned aggressively; existing lines/points
are never dropped. Idempotent per source id (recorded in `sources`).
Raw fetched GeoJSON is cached in ~/workspace/hm-layers-work/cache2/
for the CONSULTING3 / CONSULTINGUSA1 gap-fill.
"""
import json, math, re, sys, time, zipfile
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bake_layers import dp, ENDPOINTS, UA

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path.home() / "workspace/hm-layers-work/cache2"
CACHE.mkdir(parents=True, exist_ok=True)
BUDGET = 900_000

BC = ["cinderward","court-common","far-mile","howe-sound","last-bed","ninth-mile",
      "rushlight-fen","smothered-kiln","washhouse-row"]
YT = ["cairnmarket"]
WA = ["anchor-field","sluice-chapel","dunmire-ferry","gloamharbor","innermost-village"]
OR = ["hollow-abbey"]; AK = ["ebb-strand","rime-lantern"]
NV = ["blind-serai","white-wells"]; UT = ["mirror-salt","pale-measure","salt-watch"]
ID = ["salt-watch"]; CAUS = ["unclaimed-fields","white-meridian"]
US = WA+OR+AK+NV+UT+ID+CAUS
CA = BC+YT
ALL = None  # resolved per region list below

# (id, label, theme, kind, url, regions, cap, tol_m, priority)
# priority 1 = headline themes, 2 = other catalogue, 3 = roads/buildings (drop first)
S = []
def add(id_, label, theme, kind, url, regions, cap=600, tol=40, pri=2):
    S.append(dict(id=id_, label=label, theme=theme, kind=kind, url=url,
                  regions=regions, cap=cap, tol=tol, pri=pri))

# --- zoning proper ---
add("us-wa-seattle-zoning-detail","City of Seattle Current Land Use Zoning Detail (ArcGIS)","landuse","zoning",
    "https://services.arcgis.com/ZOyb2t4B0UYuYNYH/arcgis/rest/services/Current_Land_Use_Zoning_Detail_2/FeatureServer/0",
    ["sluice-chapel","anchor-field"],3000,20,1)
add("us-wa-king-zoning-unincorporated","King County Zoning, unincorporated areas (ArcGIS)","landuse","zoning",
    "https://services.arcgis.com/Ej0PsM5Aw677QF1W/arcgis/rest/services/GMVCR_planning_designationsLANDUSE/FeatureServer/0",
    ["sluice-chapel","anchor-field"],800,25,1)
add("us-or-metro-rlis-zoning","Oregon Metro RLIS Zoning (ArcGIS)","landuse","zoning",
    "https://services2.arcgis.com/McQ0OlIABe29rJJy/arcgis/rest/services/Zoning/FeatureServer/1",OR,1500,20,1)
add("us-ut-slc-zoning","Salt Lake City Zoning (ArcGIS)","landuse","zoning",
    "https://maps.slc.gov/server/rest/services/Viewers/Zoning/MapServer/0",["pale-measure"],3000,20,1)
add("us-ut-slco-zoning","Salt Lake County Zoning (ArcGIS)","landuse","zoning",
    "https://gis.slco.org/arcgis/rest/services/Land/MapServer/7",["pale-measure","mirror-salt"],1000,25,2)
add("us-ut-slc-future-land-use","Salt Lake City Future Land Use (ArcGIS)","landuse","zoning-future",
    "https://services.arcgis.com/mMBpeYj0vPFotzbe/arcgis/rest/services/Future_Land_Use/FeatureServer/0",["pale-measure"],800,30,1)
add("us-ak-juneau-zoning","City and Borough of Juneau Zoning (ArcGIS)","landuse","zoning",
    "https://epv.ci.juneau.ak.us/arcgis/rest/services/prod/EPV_browser_cdd_zoning/MapServer/0",["rime-lantern"],1200,20,1)
add("bc-surrey-zoning-live","City of Surrey Zoning Boundaries (ArcGIS)","landuse","zoning",
    "https://services5.arcgis.com/YRpe0VKTJytZSSIB/ArcGIS/rest/services/Zoning%20%20Boundaries/FeatureServer/0",
    ["rushlight-fen","washhouse-row"],1200,20,1)
add("bc-vancouver-zoning","City of Vancouver Zoning Districts (OpenData export)","landuse","zoning",
    "https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/zoning-districts-and-labels/exports/geojson",
    ["washhouse-row","howe-sound"],1200,20,1)
add("bc-prince-george-zoning-live","City of Prince George OCP Land Use (ArcGIS)","landuse","zoning",
    "https://services2.arcgis.com/CnkB6jCzAsyli34z/arcgis/rest/services/OpenData_OCPLanduse/FeatureServer/31",BC,600,30,1)
add("us-ca-los-angeles-generalized-zoning","City of Los Angeles Generalized Zoning (ArcGIS)","landuse","zoning",
    "https://maps.lacity.org/lahub/rest/services/City_Planning_Department/MapServer/8",CAUS,600,30,1)
add("us-ca-los-angeles-general-plan-land-use","City of Los Angeles General Plan Land Use (ArcGIS)","landuse","zoning-future",
    "https://maps.lacity.org/lahub/rest/services/City_Planning_Department/MapServer/7",CAUS,600,30,1)
add("us-nv-reno-zoning","City of Reno Zoning Designations (ArcGIS)","landuse","zoning",
    "https://services5.arcgis.com/RjM4BJrv5ZkqP4XC/arcgis/rest/services/Zoning_Designations_Hub/FeatureServer/0",NV,800,25,1)
add("us-nv-washoe-county-planned-land-use","Washoe County Planned Land Use (ArcGIS)","landuse","zoning-future",
    "https://wcgisweb.washoecounty.us/arcgis/rest/services/OpenData/OpenData/FeatureServer/22",NV,800,30,1)
add("us-id-boise-zoning-residential","City of Boise Current Zoning (ArcGIS)","landuse","zoning",
    "https://services1.arcgis.com/WHM6qC35aMtyAAlN/ArcGIS/rest/services/Current_Zoning_Summer_2022/FeatureServer/0",ID,800,25,1)
for lid,kind in [(2,"zoning"),(7,"land-plan"),(8,"land-plan")]:
    add(f"yt-geoyukon-landplanning-{lid}",f"GeoYukon Land Planning layer {lid} (ArcGIS)","landuse",kind,
        f"https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_LandPlanning/MapServer/{lid}",YT,600,30,1)
# BC land-use planning (catalogue zoning, restricted examples)
for typename in ["WHSE_LAND_USE_PLANNING.RMP_LANDSCAPE_UNIT_SVW","WHSE_LAND_USE_PLANNING.RMP_PLAN_LEGAL_POLY_SVW",
                 "WHSE_LAND_USE_PLANNING.RMP_PLAN_NON_LEGAL_POLY_SVW","WHSE_LAND_USE_PLANNING.RMP_STRGC_LAND_RSRCE_PLAN_SVW"]:
    add("bc-"+typename.split(".")[1].lower(),f"BC GeoBC WFS {typename}","landuse","land-plan",
        f"https://openmaps.gov.bc.ca/geo/pub/{typename}/ows",BC,200,80,2)

# --- US hazards: flood / wildfire / contaminated (free federal services) ---
add("us-fema-nfhl-flood-zones","FEMA National Flood Hazard Layer, flood hazard zones (Esri Living Atlas mirror; hazards.fema.gov unreachable from bake host)",
    "hazards","flood",
    "https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_Flood_Hazard_Reduced_Set_gdb/FeatureServer/0",
    US,900,30,1)
add("us-mtbs-burned-boundaries","MTBS historical burned-area boundaries, USFS/USGS (ArcGIS)","hazards","wildfire",
    "https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_MTBS_01/MapServer/63",US,400,60,1)
add("us-epa-cleanups-sites","EPA Cleanups in My Community sites (ArcGIS)","hazards","contaminated",
    "https://services.arcgis.com/cJ9YHowT8TU7DUyn/arcgis/rest/services/Cleanups/FeatureServer/0",US,800,30,1)
add("us-epa-superfund-areas","EPA Superfund NPL site feature areas (ArcGIS)","hazards","contaminated",
    "https://services.arcgis.com/cJ9YHowT8TU7DUyn/arcgis/rest/services/FAC_Superfund_Site_Feature_Areas_EPA_Public/FeatureServer/0",
    US,300,30,1)
add("us-or-metro-fema-flood-plains","Oregon Metro FEMA Flood Plains (ArcGIS)","hazards","flood",
    "https://services2.arcgis.com/McQ0OlIABe29rJJy/arcgis/rest/services/Flood_Plains_FEMA/FeatureServer/0",OR,600,30,2)
add("us-ut-ugrc-floodplains-2017","Utah Floodplains 2017, UGRC (ArcGIS)","hazards","flood",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/Utah_Floodplains_2017/FeatureServer/0",UT,600,30,2)
add("us-nv-ndep-brownfields","Nevada NDEP Brownfields (ArcGIS)","hazards","contaminated",
    "https://arcgis.water.nv.gov/arcgis/rest/services/NDEP/BCA_Brownfields/FeatureServer/0",NV,400,30,1)
add("us-nv-fire-perimeters","BLM Nevada Wildland Fire Perimeters (ArcGIS)","hazards","wildfire",
    "https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/BLM_NV_Wildland_Fire_Perimeters/FeatureServer/0",NV,300,60,1)
add("us-nv-clark-flood-control-channels","Clark County Flood Control Channels (ArcGIS)","hazards","flood",
    "https://maps.clarkcountynv.gov/arcgis/rest/services/OpenData/PlanningandZoning/MapServer/0",NV,400,30,1)
add("us-nv-clark-flood-control-basins","Clark County Flood Control Basins (ArcGIS)","hazards","flood",
    "https://maps.clarkcountynv.gov/arcgis/rest/services/OpenData/PlanningandZoning/MapServer/1",NV,400,30,1)
# Canada hazards
for lid in [0,1,2,3,4,5,6,7,8,10,11,12]:
    add(f"yt-dawson-flood-{lid}",f"Dawson/Klondike draft flood hazard layer {lid} (ArcGIS)","hazards","flood",
        f"https://services.arcgis.com/bwohQix8s7zRvYC9/arcgis/rest/services/DawsonKlondikeDataV3_gdb/FeatureServer/{lid}",
        YT,500,40,1)
add("yt-contaminated-sites","GeoYukon Contaminated Sites (ArcGIS)","hazards","contaminated",
    "https://mapservices.gov.yk.ca/arcgis/rest/services/GeoYukon/GY_EnvironmentalMonitoring/MapServer/11",YT,400,30,1)
add("intl-nasa-firms-viirs-hotspots-live","NASA FIRMS VIIRS thermal hotspots, last 7 days (Esri Living Atlas)","hazards","fire-hotspot",
    "https://services9.arcgis.com/RHVPKKiFTONKtxq3/arcgis/rest/services/Satellite_VIIRS_Thermal_Hotspots_and_Fire_Activity/FeatureServer/0",
    CA,600,30,2)
add("ca-fcsi-status","Federal Contaminated Sites Inventory, Canada (TBS zip/XML)","hazards","contaminated",
    "https://map-carte.tbs-sct.gc.ca/fcsi-rscf/oddo/fcsi-rscf.zip",CA,800,30,1)

# --- BC catalogue restricted examples (GeoBC WFS) ---
BC_WFS = [
 ("bc-databc-adm-container-trucking-zns-sp","WHSE_HUMAN_CULTURAL_ECONOMIC.ADM_CONTAINER_TRUCKING_ZNS_SP","transport","trucking-zone",200,60,2),
 ("bc-databc-econ-customs-ports-of-entry-sp","WHSE_HUMAN_CULTURAL_ECONOMIC.ECON_CUSTOMS_PORTS_OF_ENTRY_SP","transport","port-of-entry",200,40,2),
 ("bc-databc-dra-dgtl-road-atlas-mpar-sp","WHSE_BASEMAPPING.DRA_DGTL_ROAD_ATLAS_MPAR_SP","transport","road-catalogue",250,40,3),
 ("bc-crown-tenures-live","WHSE_TANTALIS.TA_CROWN_TENURES_SVW","recreation","crown-tenure",200,80,2),
 ("bc-databc-clab-national-parks","WHSE_ADMIN_BOUNDARIES.CLAB_NATIONAL_PARKS","recreation","national-park",100,100,2),
 ("bc-databc-ften-rec-trails-svw","WHSE_FOREST_TENURE.FTEN_REC_TRAILS_SVW","recreation","trail-catalogue",400,30,2),
 ("bc-databc-veg-burn-severity-sp","WHSE_FOREST_VEGETATION.VEG_BURN_SEVERITY_SP","hazards","burn-severity",200,80,1),
 ("bc-databc-prot-bans-and-prohibitions-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_BANS_AND_PROHIBITIONS_SP","hazards","fire-ban",100,100,2),
 ("bc-databc-prot-fuel-treatments-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_FUEL_TREATMENTS_SP","hazards","fuel-treatment",200,60,2),
 ("bc-databc-drp-mof-fire-centres-sp","WHSE_LEGAL_ADMIN_BOUNDARIES.DRP_MOF_FIRE_CENTRES_SP","hazards","fire-centre",100,60,2),
 ("bc-databc-prot-fuel-type-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_FUEL_TYPE_SP","hazards","fuel-type",150,100,2),
 ("bc-databc-prot-psta-fire-threat-rtg-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_PSTA_FIRE_THREAT_RTG_SP","hazards","fire-threat",150,100,2),
 ("bc-databc-prot-wui-risk-class-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_WUI_RISK_CLASS_SP","hazards","wui-risk",150,100,2),
 ("bc-databc-prot-historical-incidents-sp","WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP","hazards","fire-ignition",600,30,2),
 ("bc-databc-fpw-flood-protection-wrk-line","WHSE_WATER_MANAGEMENT.FPW_FLOOD_PROTECTION_WRK_LINE","hazards","flood",300,30,1),
 ("bc-databc-site-env-rmdtn-sites-svw","WHSE_WASTE.SITE_ENV_RMDTN_SITES_SVW","hazards","contaminated",600,30,1),
 ("bc-databc-trim-ebm-buildings","WHSE_BASEMAPPING.TRIM_EBM_BUILDINGS","boundary","building-catalogue",200,40,3),
 ("bc-databc-oats-alr-applications-svw","WHSE_LEGAL_ADMIN_BOUNDARIES.OATS_ALR_APPLICATIONS_SVW","agriculture","alr-application",200,60,2),
 ("bc-databc-raad-culture-areas-sp","WHSE_ARCHAEOLOGY.RAAD_CULTURE_AREAS_SP","historic","culture-area",200,60,2),
 ("bc-databc-hist-historic-environmnt-pa-sv","WHSE_HUMAN_CULTURAL_ECONOMIC.HIST_HISTORIC_ENVIRONMNT_PA_SV","historic","historic-environment",200,60,2),
 ("bc-databc-bcts-blocks-cprp-sp","WHSE_FOREST_TENURE.BCTS_BLOCKS_CPRP_SP","environment","cutblock",200,80,2),
 ("bc-databc-bcts-operating-areas-sp","WHSE_FOREST_TENURE.BCTS_OPERATING_AREAS_SP","environment","forest-tenure",100,100,2),
 ("bc-databc-fadm-tfl-all-sp","WHSE_ADMIN_BOUNDARIES.FADM_TFL_ALL_SP","environment","forest-tenure",100,100,2),
 ("bc-databc-fom-cutblock-sp","WHSE_FOREST_TENURE.FOM_CUTBLOCK_SP","environment","cutblock",200,80,2),
 ("bc-databc-ften-road-section-lines-svw","WHSE_FOREST_TENURE.FTEN_ROAD_SECTION_LINES_SVW","environment","road-section",250,40,3),
 ("bc-databc-veg-consolidated-cut-blocks-sp","WHSE_FOREST_VEGETATION.VEG_CONSOLIDATED_CUT_BLOCKS_SP","environment","cutblock",200,80,2),
 ("bc-databc-ogsr-priority-def-area-cur-sp","WHSE_FOREST_VEGETATION.OGSR_PRIORITY_DEF_AREA_CUR_SP","environment","ogsr",150,100,2),
 ("bc-databc-pest-infest-current-poly","WHSE_FOREST_VEGETATION.PEST_INFEST_CURRENT_POLY","environment","pest-infestation",150,100,2),
]
for id_, tn, theme, kind, cap, tol, pri in BC_WFS:
    add(id_, f"BC GeoBC WFS {tn}", theme, kind,
        f"https://openmaps.gov.bc.ca/geo/pub/{tn}/ows", BC, cap, tol, pri)
add("bc-agricultural-land-reserve-live","BC Agricultural Land Reserve (ArcGIS)","agriculture","land-reserve",
    "https://delivery.maps.gov.bc.ca/arcgis/rest/services/mpcm/bcgwpub/MapServer/39",BC,300,60,2)
add("bc-dnv-parks-live","District of North Vancouver parks (ArcGIS)","recreation","park-catalogue",
    "https://geoweb.dnv.org/arcgis/rest/services/Basemap_ParksAppV2/MapServer/0",["howe-sound","washhouse-row"],300,40,2)
add("ca-protected-conserved-areas","Canadian Protected and Conserved Areas Database (ArcGIS)","recreation","protected-conserved",
    "https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CPCAD/MapServer/0",CA,200,100,2)
add("ca-critical-habitat-final-live","Canada Critical Habitat, final (ArcGIS)","environment","critical-habitat",
    "https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CriticalHabitat/MapServer/3",CA,200,100,2)
add("ca-critical-habitat-proposed-live","Canada Critical Habitat, proposed (ArcGIS)","environment","critical-habitat",
    "https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CriticalHabitat/MapServer/4",CA,200,100,2)

# --- US catalogue restricted examples ---
add("us-or-metro-streets","Oregon Metro RLIS Streets (ArcGIS)","transport","road-catalogue",
    "https://services2.arcgis.com/McQ0OlIABe29rJJy/arcgis/rest/services/Streets/FeatureServer/0",OR,250,30,3)
add("us-nv-ndot-nevada-routes","Nevada Routes, NDOT (ArcGIS)","transport","road-catalogue",
    "https://gis.dot.nv.gov/arcgis/rest/services/NevadaRoutes/MapServer/0",NV,250,40,3)
add("us-nv-ndot-state-maintained-routes","Nevada State Maintained Routes, NDOT (ArcGIS)","transport","road-catalogue",
    "https://gis.dot.nv.gov/arcgis/rest/services/Roads_StateMaintained/MapServer/0",NV,250,40,3)
for lid, id_ in [(0,"us-nv-ndot-roads-major"),(1,"us-nv-ndot-roads-local"),(2,"us-nv-ndot-roads-unimproved")]:
    add(id_,f"Nevada NDOT Roads layer {lid} (ArcGIS)","transport","road-catalogue",
        f"https://arcgis.water.nv.gov/arcgis/rest/services/BaseLayers/NDOT_Roads/FeatureServer/{lid}",NV,250,40,3)
add("us-nv-washoe-county-roads","Washoe County Roads (ArcGIS)","transport","road-catalogue",
    "https://wcgisweb.washoecounty.us/arcgis/rest/services/OpenData/OpenData/FeatureServer/2",NV,250,40,3)
add("us-ut-ugrc-roads","Utah Roads, UGRC SGID (ArcGIS)","transport","road-catalogue",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/UtahRoads/FeatureServer/0",UT,250,30,3)
add("us-nv-ndow-wildlife-management-areas","Nevada Wildlife Management Areas, NDOW (ArcGIS)","recreation","wildlife-area",
    "https://services.arcgis.com/RyxlXSfFi87rAosq/arcgis/rest/services/Wildlife_Management_Areas/FeatureServer/0",NV,100,100,2)
add("us-ut-ugrc-trails-pathways","Utah Trails and Pathways, UGRC (ArcGIS)","recreation","trail-catalogue",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/TrailsAndPathways/FeatureServer/0",UT,400,30,2)
add("us-ut-ugrc-golf-courses","Utah Golf Courses, UGRC (ArcGIS)","recreation","golf-catalogue",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/GolfCourses/FeatureServer/0",UT,100,40,2)
add("us-ut-ugrc-local-parks","Utah Local Parks, UGRC (ArcGIS)","recreation","park-catalogue",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/UtahParksLocal/FeatureServer/0",UT,300,40,2)
add("us-ut-ugrc-state-parks","Utah State Parks, UGRC (ArcGIS)","recreation","park-catalogue",
    "https://services1.arcgis.com/99lidPhWCzftIe9K/ArcGIS/rest/services/state_park_boundaries_dissolved/FeatureServer/0",UT,100,80,2)
add("us-id-idpr-recreation-routes","Idaho Recreation Trails, IDPR (ArcGIS)","recreation","trail-catalogue",
    "https://services1.arcgis.com/CNPdEkvnGl65jCX8/ArcGIS/rest/services/Idaho_Recreation_Trails/FeatureServer/128",ID,400,30,2)
add("us-id-idpr-parks-facilities","Idaho State Parks and Facilities, IDPR (ArcGIS)","recreation","park-catalogue",
    "https://services1.arcgis.com/CNPdEkvnGl65jCX8/ArcGIS/rest/services/IDPR_Parks_and_Facilities/FeatureServer/0",ID,200,40,2)
add("us-wa-watech-urban-growth-areas-2026","Washington Urban Growth Areas 2026, WaTech (ArcGIS)","boundary","urban-growth",
    "https://services.arcgis.com/jsIt88o09Q0r1j8h/arcgis/rest/services/Washington_State_City_Urban_Growth_Areas/FeatureServer/0",WA,100,80,2)
add("us-wa-wdfw-game-management-units","Washington Game Management Units, WDFW (ArcGIS)","boundary","game-unit",
    "https://geodataservices.wdfw.wa.gov/arcgis/rest/services/MapServices/HOReferenceService/MapServer/0",WA,100,100,2)
add("us-wa-wdfw-regions","Washington WDFW Regions (ArcGIS)","boundary","region-catalogue",
    "https://services.arcgis.com/rcya3vExsaVBGUDp/arcgis/rest/services/WDFW_Regions/FeatureServer/0",WA,50,100,2)
add("us-wa-dnr-cadastre-boundaries","Washington DNR Cadastre Boundaries (ArcGIS)","boundary","cadastre",
    "https://gis.dnr.wa.gov/site3/rest/services/Public_Boundaries/WADNR_PUBLIC_Cadastre_OpenData/MapServer/1",WA,200,80,2)

def esri_to_geojson(d):
    feats = []
    for f in d.get("features", []):
        g = f.get("geometry") or {}
        if "x" in g: geom = {"type":"Point","coordinates":[g["x"],g["y"]]}
        elif "paths" in g: geom = {"type":"MultiLineString","coordinates":g["paths"]}
        elif "rings" in g: geom = {"type":"Polygon","coordinates":g["rings"]}
        elif "points" in g: geom = {"type":"MultiPoint","coordinates":g["points"]}
        else: continue
        feats.append({"type":"Feature","properties":{},"geometry":geom})
    return feats

def fetch_arcgis(url, bbox, cap):
    S_,W,N,E = bbox; feats, offset = [], 0
    while len(feats) < cap:
        q = {"where":"1=1","geometry":f"{W},{S_},{E},{N}","geometryType":"esriGeometryEnvelope",
             "inSR":4326,"outSR":4326,"spatialRel":"esriSpatialRelIntersects","outFields":"",
             "returnGeometry":"true","resultRecordCount":min(1000,cap-len(feats)),
             "resultOffset":offset,"maxAllowableOffset":0.0003,"geometryPrecision":5,"f":"geojson"}
        r = requests.get(url+"/query", params=q, headers=UA, timeout=180)
        if r.status_code != 200: raise RuntimeError(f"HTTP {r.status_code}")
        d = r.json()
        if "error" in d:  # retry as esri json
            q["f"] = "json"
            r = requests.get(url+"/query", params=q, headers=UA, timeout=180); d = r.json()
            if "error" in d: raise RuntimeError(str(d["error"])[:160])
            batch = esri_to_geojson(d)
        else:
            batch = d.get("features", [])
        if not batch: break
        feats += batch; offset += len(batch)
        if len(batch) < q["resultRecordCount"]: break
    return feats[:cap]

def fetch_wfs(url, bbox, cap):
    S_,W,N,E = bbox
    tn = url.split("/geo/pub/")[1].split("/ows")[0]
    params = {"service":"WFS","version":"2.0.0","request":"GetFeature","typeName":f"pub:{tn}",
              "outputFormat":"application/json","srsName":"EPSG:4326",
              "bbox":f"{W},{S_},{E},{N},EPSG:4326","count":cap}
    r = requests.get(url, params=params, headers=UA, timeout=240)
    if r.status_code != 200: raise RuntimeError(f"HTTP {r.status_code}")
    return r.json().get("features", [])[:cap]

def fetch_vancouver(bbox, cap):
    cache = CACHE/"vancouver-zoning-all.json"
    if cache.exists(): feats = json.loads(cache.read_text())
    else:
        r = requests.get("https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/"
                         "zoning-districts-and-labels/exports/geojson", headers=UA, timeout=300)
        if r.status_code != 200: raise RuntimeError(f"HTTP {r.status_code}")
        feats = r.json().get("features", []); cache.write_text(json.dumps(feats))
    S_,W,N,E = bbox; out = []
    def walk(c):
        if isinstance(c,list) and c and isinstance(c[0],(int,float)):
            return W-0.05<=c[0]<=E+0.05 and S_-0.05<=c[1]<=N+0.05
        return any(walk(x) for x in c) if isinstance(c,list) else False
    for f in feats:
        if walk((f.get("geometry") or {}).get("coordinates") or []): out.append(f)
    return out[:cap]

def fetch_fcsi(bbox, cap):
    cache = CACHE/"fcsi-points.json"
    if cache.exists(): pts = json.loads(cache.read_text())
    else:
        zpath = CACHE/"fcsi.zip"
        if not zpath.exists():
            r = requests.get("https://map-carte.tbs-sct.gc.ca/fcsi-rscf/oddo/fcsi-rscf.zip",
                             headers=UA, timeout=300); r.raise_for_status(); zpath.write_bytes(r.content)
        pts = []
        with zipfile.ZipFile(zpath) as z:
            data = z.read(z.namelist()[0]).decode("utf-8","ignore")
        for m in re.finditer(r"<Latitude>([-\d.]+)</Latitude>\s*<Longitude>([-\d.]+)</Longitude>", data):
            pts.append([float(m.group(2)), float(m.group(1))])
        cache.write_text(json.dumps(pts))
    S_,W,N,E = bbox
    return [{"type":"Feature","properties":{},"geometry":{"type":"Point","coordinates":p}}
            for p in pts if W<=p[0]<=E and S_<=p[1]<=N][:cap]

def fetch(src, slug, bbox):
    cache = CACHE/f"{src['id']}--{slug}.json"
    if cache.exists() and cache.stat().st_size > 2:
        return json.loads(cache.read_text())
    url = src["url"]
    if src["id"] == "bc-vancouver-zoning": feats = fetch_vancouver(bbox, src["cap"])
    elif src["id"] == "ca-fcsi-status": feats = fetch_fcsi(bbox, src["cap"])
    elif "openmaps.gov.bc.ca" in url: feats = fetch_wfs(url, bbox, src["cap"])
    else: feats = fetch_arcgis(url, bbox, src["cap"])
    # strip properties for cache size, keep geometry only
    feats = [{"type":"Feature","properties":{},"geometry":f.get("geometry")} for f in feats if f.get("geometry")]
    cache.write_text(json.dumps(feats, separators=(",",":")))
    return feats

def fetch_transit(slug, bbox):
    cache = CACHE/f"osm-transit-routes--{slug}.json"
    if cache.exists() and cache.stat().st_size > 100:
        return json.loads(cache.read_text())
    S_,W,N,E = bbox
    q = (f'[out:json][timeout:180];relation["route"~"^(bus|tram|train|light_rail|subway|'
         f'ferry|trolleybus|monorail|funicular)$"]({S_},{W},{N},{E});out geom({S_},{W},{N},{E});')
    last = None
    for attempt in range(4):
        for ep in ENDPOINTS:
            try:
                r = requests.post(ep, data={"data":q}, headers=UA, timeout=300)
                if r.status_code == 200 and len(r.text) > 50:
                    cache.write_text(r.text); return r.json()
                last = f"{ep} {r.status_code}"; print(slug,"transit",last,flush=True)
            except Exception as e:
                last = str(e)[:120]; print(slug,"transit",last,flush=True)
        time.sleep(20*(attempt+1))
    raise RuntimeError(f"overpass transit failed: {last}")

def geom_to_runs(geom, bbox, proj):
    """GeoJSON geometry -> (line runs in projected metres, points). Clipped to bbox+5%."""
    S_,W,N,E = bbox; mx=(E-W)*0.05; my=(N-S_)*0.05
    lines, points = [], []
    def run(cs):
        cur = []
        for c in cs:
            if len(c)>=2 and W-mx<=c[0]<=E+mx and S_-my<=c[1]<=N+my:
                cur.append(proj(c[1],c[0]))
            else:
                if len(cur)>1: lines.append(cur)
                cur=[]
        if len(cur)>1: lines.append(cur)
    t, cs = geom.get("type"), geom.get("coordinates") or []
    if t=="Point" and len(cs)>=2:
        if W<=cs[0]<=E and S_<=cs[1]<=N: points.append(proj(cs[1],cs[0]))
    elif t=="MultiPoint":
        for c in cs:
            if W<=c[0]<=E and S_<=c[1]<=N: points.append(proj(c[1],c[0]))
    elif t=="LineString": run(cs)
    elif t in ("MultiLineString","Polygon"):
        for part in cs: run(part)
    elif t=="MultiPolygon":
        for poly in cs:
            for part in poly: run(part)
    return lines, points

def merge(slug):
    doc = json.loads((ROOT/f"data/{slug}.json").read_text())
    bbox, origin = doc["bbox"], doc["origin"]
    lat0, lon0 = origin["lat"], origin["lon"]
    kx = 111320.0*math.cos(math.radians(lat0)); ky = 110540.0
    proj = lambda lat, lon: [(lon-lon0)*kx,(lat-lat0)*ky]
    have = {s.get("id") for s in doc["sources"]}
    new_lines, new_points, added, failed, empty = [], [], [], [], []
    # transit routes first (headline)
    if "osm-transit-routes" not in have:
        try:
            raw = fetch_transit(slug, bbox)
            seen_ways = set(); nrel = 0
            S_,W,N,E = bbox; mx=(E-W)*0.05; my=(N-S_)*0.05
            for el in raw.get("elements",[]):
                mode = (el.get("tags") or {}).get("route","bus"); nrel += 1
                for m in el.get("members",[]):
                    if m.get("type")!="way" or not m.get("geometry"): continue
                    key = (mode, m.get("ref"))
                    if key in seen_ways: continue
                    seen_ways.add(key)
                    cur=[]
                    for g in m["geometry"]:
                        if g and W-mx<=g["lon"]<=E+mx and S_-my<=g["lat"]<=N+my:
                            cur.append(proj(g["lat"],g["lon"]))
                        else:
                            if len(cur)>1: new_lines.append(("transport",f"transit-route:{mode}",cur,25,1))
                            cur=[]
                    if len(cur)>1: new_lines.append(("transport",f"transit-route:{mode}",cur,25,1))
            added.append({"id":"osm-transit-routes","source":"OpenStreetMap route relations via Overpass (bus/tram/train/light_rail/subway/ferry/trolleybus/monorail/funicular; member ways deduped per mode)",
                          "licence":"ODbL 1.0, (c) OpenStreetMap contributors","features":nrel})
            print(slug,"transit relations",nrel,"segments",len(new_lines),flush=True)
        except Exception as e:
            failed.append(("osm-transit-routes",str(e)[:160])); print(slug,"FAIL transit",e,flush=True)
    for src in S:
        if slug not in src["regions"] or src["id"] in have: continue
        try:
            feats = fetch(src, slug, bbox)
        except Exception as e:
            failed.append((src["id"],str(e)[:160])); print(slug,"FAIL",src["id"],e,flush=True); continue
        if not feats:
            empty.append(src["id"]); continue
        nl = np_ = 0
        for f in feats:
            ls, ps = geom_to_runs(f["geometry"], bbox, proj)
            for run_ in ls: new_lines.append((src["theme"],src["kind"],run_,src["tol"],src["pri"])); nl+=1
            for p in ps: new_points.append((src["theme"],src["kind"],p,src["pri"])); np_+=1
        if nl or np_:
            added.append({"id":src["id"],"source":src["label"],"endpoint":src["url"],"features":len(feats)})
            print(slug,src["id"],"feats",len(feats),"lines",nl,"points",np_,flush=True)
        else:
            empty.append(src["id"])
    if not new_lines and not new_points:
        print(slug,"nothing new","empty",len(empty),"failed",failed,flush=True)
        return {"slug":slug,"added":[],"empty":empty,"failed":failed,"bytes":(ROOT/f"data/{slug}.json").stat().st_size}
    base_lines, base_points = doc["lines"], doc["points"]
    blob = None
    for tol_scale, max_pri, stride in [(1,3,1),(1.6,3,1),(2.2,2,1),(3,2,1),(4,1,1),(6,1,1),(6,1,2),(9,1,3),(12,1,-2),(16,1,-3)]:
        L = list(base_lines)
        pool = [x for x in new_lines if x[4]<=max_pri]
        if stride == 1: cand = pool
        elif stride > 1:  # thin transit-route segments only, keep zoning/flood whole
            cand = [x for x in pool if not x[1].startswith("transit-route")] + \
                   [x for x in pool if x[1].startswith("transit-route")][::stride]
        else: cand = pool[::abs(stride)]
        seen = {json.dumps(l,sort_keys=True) for l in base_lines}
        for theme,kind,pts,tol,pri in cand:
            t2 = tol*tol_scale; raw = dp(pts,t2)
            while len(raw)>160:
                t2*=2; raw=dp(pts,t2)
            p = [[round(x),round(y)] for x,y in raw]
            p = [q for i,q in enumerate(p) if i==0 or q!=p[i-1]]
            if len(p)<2: continue
            item = {"t":theme,"k":kind,"p":p}; key = json.dumps(item,sort_keys=True)
            if key in seen: continue
            seen.add(key); L.append(item)
        P = list(base_points)
        pseen = {json.dumps(p,sort_keys=True) for p in base_points}
        for theme,kind,p,pri in [x for x in new_points if x[3]<=max_pri]:
            item = {"t":theme,"k":kind,"p":[round(p[0]),round(p[1])]}
            key = json.dumps(item,sort_keys=True)
            if key in pseen: continue
            pseen.add(key); P.append(item)
        counts = {}
        for x in L+P: counts[x["t"]] = counts.get(x["t"],0)+1
        out = dict(doc); out["lines"]=L; out["points"]=P; out["counts"]=counts
        out["sources"] = doc["sources"]+added
        blob = json.dumps(out,separators=(",",":"))
        print(slug,"try tolx",tol_scale,"pri<=",max_pri,"stride",stride,"bytes",len(blob),flush=True)
        if len(blob)<=BUDGET: break
    (ROOT/f"data/{slug}.json").write_text(blob)
    print(slug,"WROTE",len(blob),"added sources",len(added),"empty",empty,"failed",failed,flush=True)
    return {"slug":slug,"added":[a["id"] for a in added],"empty":empty,"failed":failed,"bytes":len(blob)}

if __name__ == "__main__":
    idx = json.loads((ROOT/"index.json").read_text())
    slugs = sys.argv[1:] or [r["slug"] for r in idx["regions"]]
    results = []
    for slug in slugs:
        try: results.append(merge(slug))
        except Exception as e: print("SKIP",slug,e,flush=True); results.append({"slug":slug,"error":str(e)})
    (CACHE/"heldback-results.json").write_text(json.dumps(results,indent=1))
    print(json.dumps(results,indent=1))
