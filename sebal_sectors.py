"""
sebal_sectors.py
SEBAL (Surface Energy Balance Algorithm for Land) panels for every sector of the dashboard
where satellite evapotranspiration (ET) is useful.

Each panel explains how SEBAL applies to that sector (inputs, outputs, typical uses) and offers a
small demonstration run of the project's own SEBAL engine on SYNTHETIC zones tuned to that sector.
The demo is illustrative only: SEBAL results are not validated until compared with field data
(see the validation tab in the SEBAL section).
"""

import pandas as pd
import streamlit as st

import sebal_engine as sebal

WHAT = ("SEBAL (Surface Energy Balance Algorithm for Land) estimates actual evapotranspiration from "
        "satellite data. It solves the energy balance Rn - G - H = LE for each pixel, calibrating "
        "sensible heat H between a cold (wet) and a hot (dry) anchor pixel, then scales the "
        "instantaneous latent heat flux LE to daily ET (mm/day) with the evaporative fraction.")

# key -> (sector label, how SEBAL applies, typical outputs, demo land-cover keywords)
P = {
    "overview": ("Overview", "National water-accounting view: SEBAL turns Landsat / MODIS / Sentinel-based "
                 "NDVI, albedo and surface temperature into basin-wide ET maps.",
                 ["Basin-wide actual ET (mm/day, mm/season)", "Consumptive use vs rainfall and canal supply"],
                 []),
    "provinces": ("Provinces", "Province-level ET totals support comparison of consumptive water use "
                  "across Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan.",
                  ["ET per province and per irrigated district", "Water productivity (kg crop per m3 ET)"],
                  ["cropland", "orchard", "desert"]),
    "rivers": ("Rivers", "Riparian and floodplain vegetation ET, and river-corridor water loss between "
               "barrages, are mapped from SEBAL.", ["Riparian ET along reaches", "Floodplain wetting and crop ET"],
               ["riparian", "cropland"]),
    "dams": ("Dams & Barrages", "Command-area ET shows how much diverted water crops actually consume, "
             "and reservoir surfaces give open-water evaporation estimates.",
             ["Command-area crop ET", "Reservoir evaporation losses", "Irrigation performance (ET / supply)"],
             ["cropland", "riparian"]),
    "potohar": ("Potohar Dams & Irrigation", "Barani (rain-fed) and small-dam command areas: SEBAL "
                "compares crop ET with rainfall and dam releases to size irrigation budgets.",
                ["Crop ET for wheat, groundnut, orchards", "Seasonal deficit vs rainfall"],
                ["cropland", "sparse", "orchard"]),
    "indus_plain": ("Indus Plain", "Doab-scale ET separates irrigated from fallow land, tracks Kharif and "
                    "Rabi crop water use and flags waterlogged or saline patches with low ET.",
                    ["ET by doab and crop season", "Evaporative fraction maps", "Low-ET stress zones"],
                    ["cropland", "fallow", "bare"]),
    "shortfall": ("Irrigation Water Shortfall", "ET is the measured demand side of the shortfall: "
                  "comparing SEBAL ET with canal deliveries shows where crops are short and where water is lost.",
                  ["Delivered vs consumed water", "Tail-end vs head-end ET gap", "Evaporative fraction as stress index"],
                  ["cropland", "fallow", "sparse"]),
    "link_canals": ("Link Canals", "Command-area ET before and after link-canal transfers shows the benefit "
                    "reaching crops in the receiving zone.", ["Command-area ET change", "Seepage and evaporation hotspots"],
                    ["cropland", "fallow"]),
    "telemetry": ("WAPDA Telemetry Network", "Gauge discharge records and SEBAL ET close the water balance: "
                  "inflow, diversion, consumptive use and return flow.",
                  ["ET term for basin water balance", "Check of gauge-based diversions"], ["cropland", "riparian"]),
    "climate": ("Climatic Regions", "Each climate zone has a different ET regime; SEBAL maps show how actual ET "
                "departs from reference ET in arid, semi-arid and humid zones.",
                ["Actual ET by climatic zone", "Evaporative fraction vs aridity"], ["cropland", "desert", "sparse"]),
    "lakes": ("Lakes", "Open-water and fringe-wetland evaporation from lakes and reservoirs is estimated from "
              "surface temperature and radiation.", ["Lake evaporation (mm/day)", "Wetland fringe ET"], ["riparian"]),
    "deserts": ("Deserts", "Thar, Cholistan and Thal show very low ET; SEBAL separates bare sand from "
                "irrigated patches and oases.", ["Desert-fringe ET", "Irrigated-patch expansion", "Evaporative fraction near zero"],
                ["desert", "bare", "sparse"]),
    "forests": ("Forests", "Forest and plantation ET supports water-yield studies and reveals drought "
                "stress in riverine and irrigated plantations.", ["Forest ET (mm/season)", "Stress from low evaporative fraction"],
                ["orchard", "riparian"]),
    "parks": ("National Parks", "Protected-area ET tracks wetland and woodland water use and the effect of "
              "drought on park vegetation.", ["Park ET trend", "Wetland water use"], ["riparian", "orchard"]),
    "delta": ("Indus Delta Soil Salinity", "Saline soils evaporate less and show low NDVI; SEBAL ET and "
              "surface temperature help screen salinity-affected land beside EMI survey data.",
              ["Low-ET salinity screening", "Surface temperature anomalies"], ["bare", "fallow", "riparian"]),
    "disaster": ("Disaster Risk Context", "Drought monitoring: falling evaporative fraction and ET anomalies give "
                 "early warning, and post-flood ET shows crop recovery.", ["ET anomaly (drought index)", "Post-flood recovery"],
                 ["cropland", "sparse", "bare"]),
    "socio": ("Socio-Economic & Agro-Economic", "ET links agriculture to economics: water productivity and "
              "crop water use by district.", ["Crop water productivity", "Water use per crop and district"],
              ["cropland", "orchard"]),
    "chenab": ("Chenab Projects & Indus Waters Treaty", "Independent ET and storage-change estimates support "
               "water accounting on western rivers and downstream use.", ["Downstream consumptive use", "Basin water-balance check"],
               ["cropland", "riparian"]),
    "dryfruit": ("Dry Fruit Sector", "Orchard ET (almond, walnut, apricot, pistachio) guides irrigation "
                 "scheduling and water footprint estimates.", ["Orchard ET (mm/season)", "Water footprint per kg"],
                 ["orchard", "sparse"]),
}


def _demo(key: str):
    kws = P[key][3]
    df = sebal.generate_sample_dataset(n=8, seed=7)
    res, calib = sebal.run_sebal(df)
    if kws:
        mask = res["Name"].str.lower().apply(lambda s: any(k in s for k in kws))
        if mask.any():
            res = res[mask]
    cols = ["Name", "NDVI", "Ts_C", "Evaporative_Fraction", "ET24_mm_day"]
    return res[cols].round(2).reset_index(drop=True), calib


def panel(key: str):
    """Compact SEBAL panel for one sector (rendered in an expander)."""
    if key not in P:
        return
    label, how, outs, _ = P[key]
    with st.expander(f"🛰️ SEBAL for this sector: {label}", expanded=False):
        st.markdown(f"**SEBAL (Surface Energy Balance Algorithm for Land).** {WHAT}")
        st.markdown(f"**How it applies here.** {how}")
        st.markdown("**Typical outputs**\n" + "\n".join(f"- {o}" for o in outs))
        st.caption("Inputs: NDVI, albedo, surface temperature, air temperature, solar radiation, wind speed "
                   "(plus crop height, latitude, elevation and day of year).")
        if st.button("Run a demonstration for this sector", key=f"sebal_sector_btn_{key}"):
            try:
                table, calib = _demo(key)
                st.session_state[f"sebal_sector_demo_{key}"] = (table, calib)
            except Exception as e:  # keep the sector page alive if the engine fails
                st.error(f"Demo could not run: {e}")
        demo = st.session_state.get(f"sebal_sector_demo_{key}")
        if demo:
            table, calib = demo
            st.warning("DEMO on synthetic zones, not real measurements.")
            st.dataframe(table, use_container_width=True, hide_index=True)
            st.caption(f"Cold anchor: {calib['cold_pixel_name']} · Hot anchor: {calib['hot_pixel_name']}")
        st.info("For your own data, open the 🛰️ SEBAL Evapotranspiration Engine section and upload a CSV. "
                "Results are not validated until compared with field data (see its Validation tab).")


def index():
    """Table of every sector that uses SEBAL (shown inside the SEBAL section)."""
    rows = [{"Sector": v[0], "How SEBAL applies": v[1], "Typical outputs": "; ".join(v[2])} for v in P.values()]
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
