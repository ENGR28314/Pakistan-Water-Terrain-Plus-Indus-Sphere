"""
mining_nexus.py
Content for the "Mining-Water-Disaster Nexus" tab of the Mining Sectors page: mechanisms, river-basin overlaps,
legal / EIA gaps, province-wise hotspots with mitigation checklists, cross-cutting reforms and a master matrix.

Reference text supplied by the project owner (policy-brief style). Legal citations, coordinates and figures are as
supplied and have not been independently verified - check statutes and site coordinates against official sources
before formal use. Note: coordinates for Saindak and Reko Diq here differ from those in the "Deposit Coordinates" tab
(zone-level vs site-level points).
"""
import pandas as pd
import streamlit as st

NAME = "Mining-Water-Disaster Nexus"
NOTE = ("Policy brief / mitigation checklist supplied by the project owner, tailored to provinces and river basins. "
        "Verify laws, figures and coordinates against official sources before formal use.")

MECH = [
    ("Groundwater and streamflow depletion", "Continuous mine dewatering and heavy industrial pumping draw down stressed aquifers and dry up local springs. This depletion worsens drought vulnerability in hyper-arid districts and threatens rural drinking water."),
    ("Chemical and heavy-metal contamination", "Acid mine drainage, hexavalent chromium leaching, saline discharges and alkaline marble slurry pollute rivers and shallow wells. Toxic runoff degrades soil fertility and harms downstream farming communities."),
    ("Flood and tailings mobilization", "Intense monsoon rains, hill torrents and glacial lake outburst floods breach unlined containment structures. Floodwaters wash heavy-metal tailings and coal spoil directly into irrigation networks."),
    ("Geomorphic and slope destabilization", "Uncontrolled blasting, vegetation clearing and mechanized riverbed dredging weaken mountain slopes and riverbanks. Altered terrain accelerates landslides and bank erosion during extreme weather events."),
]
BASINS = [
    ("Indus River Basin", "Covering roughly 65% of Pakistan, the Indus basin receives glacial sediment from gemstone mining in Gilgit-Baltistan and acidic runoff from Punjab's Salt Range. Hill torrents in eastern Balochistan and southern Punjab carry coal waste onto Indus Plain farmlands, while Thar dewatering threatens freshwater lenses near the Lower Indus."),
    ("Kabul River Basin", "Supplying 17 to 17.5 MAF annually and supporting 80% of Khyber Pakhtunkhwa's agriculture, this transboundary basin faces severe tributary degradation. Swat riverbed dredging lowers adjacent water tables, Buner quarries choke the Barandu River with marble slurry, and Mohmand chromite mines leach chromium toward the Kabul River."),
    ("Hub and Windar Coastal Basins", "Relying entirely on erratic monsoon rainfall and seasonal flash floods, these southern Balochistan watersheds supply drinking water to Karachi and Lasbela. The Duddar lead-zinc mine sits upstream in Kanraj Valley, creating acute heavy-metal runoff risks during flash floods."),
]
LEGAL_INTRO = ("Under post-18th Amendment devolution, each province enforces separate mining and environmental statutes with "
               "statutory Environmental Impact Assessment (EIA) review timelines of 90 days in Balochistan and 4 months in "
               "KP, Punjab, Sindh and Gilgit-Baltistan.")
GAPS = [
    ("Artisanal and small-scale bypass", "Mega-projects undergo formal international-standard EIAs, but thousands of small coal, marble and gemstone leases operate with minimal screening or zero clearance."),
    ("Weak post-approval monitoring", "Provincial Environmental Protection Agencies lack field inspectors, water-testing laboratories and remote-sensing capacity to audit tailings and water quality after approval."),
    ("Fragmented departmental mandates", "Mines and Minerals Departments grant extraction leases without clearance from Irrigation Departments or Disaster Management Authorities, placing mines inside active floodways."),
    ("Isolated vs. cumulative assessments", "Regulators evaluate individual mines in isolation rather than measuring combined basin-wide pollution from dense quarry and coal clusters."),
    ("Unenforced mine closure", "Abandoned open pits and unstabilized spoil heaps remain widespread because financial rehabilitation bonds are rarely collected or enforced."),
]
LAWS = {
    "Balochistan": "Balochistan Mines and Minerals Act 2025 and Balochistan Environmental Protection Act 2012.",
    "Khyber Pakhtunkhwa (KP)": "KP Mines and Minerals Amendment Act 2025 and KP Environmental Protection Act 2014.",
    "Punjab": "Punjab Mines and Minerals Act 2025 and Punjab Environmental Protection Act 2012.",
    "Sindh": "Sindh Mines and Minerals Governance Act 2021 and Sindh Environmental Protection Act 2014.",
    "Gilgit-Baltistan & AJK": "GB Mining Concession Rules 2016 (amended 2024) and GB Environmental Protection Act 2014.",
}
# jurisdiction, site, lat, lon, minerals, basin/aquifer, hazard (matrix), action (matrix), narrative
H = [
    ("Balochistan", "Saindak Copper-Gold Mine", 29.2511, 61.6117, "Copper, Gold", "Chagai Endorheic", "Aquifer depletion, tailings seepage", "≥85% closed-loop water recycling",
     "Heavy pumping depletes the Chagai desert aquifer while tailings seepage threatens scarce groundwater. Operators must enforce at least 85% closed-loop water recycling and lined tailings storage."),
    ("Balochistan", "Reko Diq Copper-Gold Project", 29.1228, 62.0789, "Copper, Gold", "Chagai Endorheic", "Extreme drawdown, saline waste", "Zero-discharge lined tailings",
     "Large-scale extraction in western Chagai risks severe groundwater drawdown and high-salinity waste accumulation. Regulators must mandate zero-discharge tailings facilities and continuous aquifer telemetry."),
    ("Balochistan", "Duddar Lead-Zinc Mine", 26.0889, 66.8361, "Lead, Zinc", "Windar / Hub Basin", "Acid drainage, flash-flood metals", "Sulfide encapsulation & flood berms",
     "Sulfide waste rock in Kanraj Valley poses acid mine drainage and flash-flood metal hazards for the Windar and Hub basins. The site requires pyritic waste encapsulation and 100-year flood diversion berms."),
    ("Balochistan", "Chamalang Coalfield", 30.1732, 69.4444, "Coal", "Sulaiman / Indus", "Sulfate runoff, spoil mobilization", "500 m floodway setback & gabions",
     "Monsoon cloudbursts mobilize loose coal spoil heaps into downstream Indus tributaries in Duki District. Authorities must enforce 500-meter setbacks from seasonal torrent beds and install gabion walls."),
    ("Balochistan", "Mach-Bolan Coalfield", 29.8637, 67.3302, "Coal", "Bolan / Kachhi-Indus", "Gorge flash floods carrying coal waste", "Ban waste dumping in active nullahs",
     "Gorge flash floods wash coal waste directly into the Kachhi Plain irrigation network. Local rules must ban spoil dumping inside active Bolan floodways."),
    ("Khyber Pakhtunkhwa (KP)", "Cherat Coalfield", 33.8623, 71.8906, "Coal, Limestone", "Kabul-Indus Confluence", "Spring depletion, acidic runoff", "Spring-shed no-mining buffer zones",
     "Underground mining in Nowshera drains fractured limestone aquifers and contaminates village springs near the Kabul-Indus confluence. Authorities must establish no-mining spring-shed protection zones."),
    ("Khyber Pakhtunkhwa (KP)", "Mohmand Chromite and Marble Belt", 34.3722, 71.4572, "Chromite, Marble", "Lower Kabul Basin", "Hexavalent chromium toxicity", "HDPE waste pads & reduction ponds",
     "Open waste dumping leaches carcinogenic hexavalent chromium and nickel toward the Lower Kabul River. Mines must use HDPE-lined containment pads and chemical reduction ponds."),
    ("Khyber Pakhtunkhwa (KP)", "Buner Marble Quarries", 34.5114, 72.4839, "Marble, Granite", "Barandu / Indus", "Alkaline slurry choking canals", "Filter-press & communal settling tanks",
     "Hundreds of processing units discharge alkaline calcium-carbonate slurry into the Barandu River and irrigation canals. Operators must install filter-press dewatering units and communal settling tanks."),
    ("Khyber Pakhtunkhwa (KP)", "Swat Riverbed Sand and Gravel Extraction", 34.7717, 72.3600, "Sand, Gravel", "Swat / Kabul Basin", "Riverbed incision, bank erosion", "1 km dredging ban near infrastructure",
     "Mechanized dredging deepens the river channel, drops alluvial water tables and accelerates flood bank erosion. Regulators must enforce a 1-kilometer dredging ban near bridges, embankments and intake wells."),
    ("Punjab", "Salt Range Coal, Salt and Gypsum Belt", 32.6479, 73.0084, "Coal, Salt, Gypsum", "Jhelum / Middle Indus", "Saline & acidic agricultural runoff", "Anoxic limestone drains & reed beds",
     "Mining around Khewra and Khushab generates acidic and hyper-saline runoff that degrades Jhelum River farmlands. Sites require anoxic limestone drains and constructed reed-bed filtration wetlands."),
    ("Punjab", "Koh-e-Suleman Mining and Hill Torrent Zone", 30.0459, 70.6403, "Coal, Aggregate", "Rod-Kohi / Indus", "Hill torrents burying farmland", "Pre-monsoon spoil removal (May 31)",
     "Quarrying west of Dera Ghazi Khan loosens steep slopes where seasonal hill torrents carry mining spoil onto cropland. Operators must complete pre-monsoon spoil clearance by May 31 each year."),
    ("Sindh", "Thar Coalfield Block-II", 24.8000, 70.3000, "Lignite Coal", "Thar / Lower Indus", "Deep dewatering, saline pond seepage", "Reservoir lining & deep reinjection",
     "Open-pit lignite mining requires continuous deep saline aquifer dewatering, risking salt seepage from surface ponds into shallow freshwater lenses. Operators must line disposal reservoirs, expand deep reinjection and maintain perimeter observation wells."),
    ("Gilgit-Baltistan & AJK", "Hunza Ruby and Gemstone Belt", 36.3167, 74.6500, "Ruby, Spinel", "Hunza / Upper Indus", "Slope destabilization, GLOF debris", "Micro-blasting controls & slope anchors",
     "High-altitude blasting destabilizes steep scree slopes above glacial meltwater streams, compounding landslide and glacial flood sediment loads. Mines must switch to controlled micro-blasting and slope anchoring."),
    ("Gilgit-Baltistan & AJK", "Shigar Valley Gemstone Pegmatites", 35.4250, 75.7333, "Aquamarine, Topaz", "Shigar / Upper Indus", "Erosion & tailings siltation", "Terraced dry-stone retaining walls",
     "Artisanal pegmatite mining accelerates slope erosion and washes loose tailings into Upper Indus tributaries. Operators must build terraced dry-stone retaining walls above glacial streams."),
]
REFORMS = [
    ("Mandatory hydrological and disaster veto", "Require formal sign-off from provincial Irrigation Departments and Disaster Management Authorities before granting any mineral lease inside floodways or aquifer recharge zones."),
    ("Watershed cumulative impact assessments", "Replace isolated single-mine EIAs with basin-wide cumulative assessments in high-density clusters like Buner, Chamalang, Swat and the Salt Range."),
    ("Escrow-backed mine closure bonds", "Collect ring-fenced financial guarantees upfront to fund slope stabilization, acid drainage neutralization and pit rehabilitation after extraction ends."),
    ("Real-time telemetry and public dashboards", "Mandate automated groundwater and water-quality sensors at major tailings and dewatering outlets linked directly to provincial EPA monitoring portals."),
]
PROVS = list(LAWS.keys())


SHORT = ["Saindak", "Reko Diq", "Duddar", "Chamalang", "Mach-Bolan", "Cherat", "Mohmand", "Buner", "Swat",
         "Salt Range", "Koh-e-Suleman", "Thar Block-II", "Hunza", "Shigar"]


def matrix():
    return pd.DataFrame([{"Jurisdiction": j.replace("Khyber Pakhtunkhwa (KP)", "KP").replace("Gilgit-Baltistan & AJK", "GB"),
                          "Hotspot (Lat, Long)": f"{sh} ({la:.4f}, {lo:.4f})",
                          "Primary minerals": m, "River basin / aquifer": b, "Dominant hazard": hz, "Priority mitigation action": ac}
                         for (j, n, la, lo, m, b, hz, ac, _), sh in zip(H, SHORT)])


def hotspots_df(prov=None):
    return pd.DataFrame([{"Jurisdiction": j, "Hotspot": n, "Latitude": la, "Longitude": lo, "Primary minerals": m,
                          "River basin / aquifer": b, "Dominant hazard": hz, "Priority mitigation action": ac}
                         for j, n, la, lo, m, b, hz, ac, _ in H if prov in (None, j)])


def _pairs(items):
    for t, b in items:
        st.markdown(f"- **{t}.** {b}")


def render():
    import plotly.express as px
    import interactive_kit as kit
    st.subheader("Mining-Water-Disaster Nexus: policy brief & mitigation checklist")
    st.caption(NOTE)
    t1, t2, t3, t4, t5, t6 = st.tabs(["1. Core mechanisms", "2. River basin overlaps", "3. Legal & EIA gaps",
                                      "4. Provincial hotspots & checklists", "5. Policy reforms", "6. Master matrix"])
    with t1:
        _pairs(MECH)
    with t2:
        _pairs(BASINS)
    with t3:
        st.caption(LEGAL_INTRO)
        _pairs(GAPS)
    with t4:
        pick = st.selectbox("Choose a province / region (policy brief)", ["All provinces"] + PROVS, key="nexus_prov")
        sel = PROVS if pick == "All provinces" else [pick]
        df = hotspots_df(None if pick == "All provinces" else pick)
        fig = px.scatter_geo(df, lat="Latitude", lon="Longitude", color="Jurisdiction", hover_name="Hotspot",
                             hover_data={"Dominant hazard": True, "Priority mitigation action": True, "Latitude": ":.4f", "Longitude": ":.4f", "Jurisdiction": False},
                             scope="asia")
        fig.update_geos(lataxis_range=[23, 37.5], lonaxis_range=[60, 78], showcountries=True, countrycolor="#888",
                        showland=True, landcolor="#f4f1ea", resolution=50)
        fig.update_traces(marker=dict(size=11, line=dict(width=1, color="white")))
        fig.update_layout(height=480, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="nexus_map")
        for p in sel:
            st.markdown(f"#### {p}")
            st.markdown(f"**Governing laws:** {LAWS[p]}")
            for j, n, la, lo, _m, _b, _hz, _ac, txt in H:
                if j == p:
                    st.markdown(f"- **{n} ({la:.4f}° N, {lo:.4f}° E).** {txt}")
    with t5:
        _pairs(REFORMS)
    with t6:
        kit.explore(matrix(), key="kit_nexus_matrix", chart=False)
    st.caption("Reference policy-brief text supplied by the project owner; not an official government document.")
