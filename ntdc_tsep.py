"""
ntdc_tsep.py
Tab "NTDC's Transmission System Expansion Plan (TSEP) 2023-2034" for the WAPDA Telemetry Network page.

Content supplied by the project owner from a summary of NTDC's TSEP 2024-34 (prepared with USAID's
Power Sector Improvement Activity for submission to NEPRA). The summary states that the plan PDF has no
coordinates: the Part 5 coordinates are approximate, compiled from geographic/infrastructure records.
Verify figures against the published TSEP before formal use.
"""
import pandas as pd
import streamlit as st

NAME = "⚡ NTDC's Transmission System Expansion Plan (TSEP) 2023-2034"
INTRO = ("NTDC Transmission System Expansion Plan (TSEP 2024-34) combining the executive overview, financial "
         "estimates, technical solutions, DISCO demand forecasts, renewable integration plans, short-circuit "
         "mitigation strategies and site coordinates.")

METHOD = [
    ("Regulatory mandate", "NTDC prepared this ten-year plan with support from USAID's Power Sector Improvement "
     "Activity (PSIA) for submission to NEPRA under Grid Code obligations. It covers Pakistan's bulk power "
     "transmission network at 220 kV and above."),
    ("Planning basis", "The study aligns with the Indicative Generation Capacity Expansion Plan (IGCEP 2023-34) and "
     "substation-level demand forecasts across all Distribution Companies (DISCOs)."),
    ("Simulation scope", "Engineers used Siemens-PTI's PSS/E software to simulate at least 25 steady-state, "
     "short-circuit and transient stability scenarios across three spot years: 2026-27, 2028-29 and 2033-34."),
    ("Cross-border & regional ties", "The network incorporates a 1,000 MW HVDC import link from Tajikistan (CASA-1000) "
     "expected by August 2027, alongside 132 kV and 220 kV import links from Iran serving the Gwadar region."),
]

INVEST_NOTE = ("Total capital investment required for the expansion plan is 8,788.16 MUSD, calculated at an exchange "
               "rate of 1 US$ = 278.70 PKR. Ongoing/Planned Grid Stations combine 765 kV at 185.10 MUSD, "
               "500/220 kV at 397.83 MUSD and 220/132 kV at 780.93 MUSD.")
INVEST = [  # category, ongoing/planned, newly proposed, total (MUSD)
    ("Power Dispersal & Import/Export", 741.46, 2551.13, 3292.59),
    ("765 kV, 500 kV & 220 kV Grid Stations & Lines", 1363.86, 1086.68, 2450.54),
    ("Transmission Lines for System Reinforcement", 654.24, 1217.90, 1872.14),
    ("Voltage Control & Reliability Improvement", 390.01, 665.45, 1055.46),
    ("Transformer Extensions & Augmentations", 62.49, 54.94, 117.43),
]
INVEST_TOTAL = (3212.06, 5576.10, 8788.16)

BOTTLENECKS = [
    ("Eliminating out-of-merit generation", "Installing 2x48 MVAR switched shunt capacitors at 18 key 220/132 kV "
     "substations (including Ravi, Wapda Town, Vehari and KAPCO) and fast-tracking the Vehari 500 kV and Nagshah "
     "220/132 kV substations will reduce reliance on expensive thermal plants."),
    ("Dynamic reactive power support", "Installing +/-400 MVAR STATCOMs at Dadu, Guddu, Rahim Yar Khan, Muzaffargarh "
     "and Lahore-SKP, alongside 150 MVAR at Quetta Industrial and 100 MVAR at Khuzdar, will stabilize grid voltages "
     "without depending on intermediate thermal generators."),
    ("Northern grid reinforcement", "Fast-tracking the 500/132 kV Chakwal and 765/500/220/132 kV Islamabad West "
     "substations, along with a new 2x500 kV circuit from Ghazi Brotha/Islamabad West to Faisalabad West, is critical "
     "to evacuate northern hydropower."),
]

DEMAND_NOTE = ("NTDC uses a low-demand forecast scenario that factors in energy-conservation drives led by NEECA to "
               "reduce air-conditioning loads. Total system peak demand, including a 2,050 MW export commitment to "
               "K-Electric from 2025-26 onward, rises from 25,522 MW in 2023-24 to 35,161 MW by 2033-34.")
YEARS = ["2023-24", "2026-27 (Spot Year 1)", "2028-29 (Spot Year 2)", "2033-34 (Horizon Year)"]
DEMAND = [  # entity, 2023-24, 2026-27, 2028-29, 2033-34, 10-year growth (as supplied)
    ("LESCO", 5243, 5701, 6007, 6635, 1392), ("MEPCO", 4308, 4870, 5221, 5943, 1635),
    ("FESCO", 2818, 3296, 3670, 4613, 1795), ("IESCO", 2650, 2923, 3143, 3615, 965),
    ("GEPCO", 2324, 2704, 2955, 3557, 1233), ("PESCO", 2559, 2899, 3025, 3286, 727),
    ("QESCO", 1055, 1172, 1235, 1338, 283), ("HESCO", 1167, 1232, 1261, 1287, 120),
    ("SEPCO", 957, 1034, 1072, 1109, 152), ("TESCO", 508, 549, 569, 594, 86),
    ("Gwadar", 122, 162, 203, 303, 181),
    ("NTDC Subtotal", 24422, 27316, 29165, 33111, 8689),
    ("Export to K-Electric", 1100, 2050, 2050, 2050, 950),
    ("Total NTDC System", 25522, 29366, 31215, 35161, 9639),
]

HYDRO_NOTE = ("Out of 19,765 MW in total planned generation additions through 2034, hydropower accounts for 11,805 MW, "
              "nuclear (Chashma-5) for 1,200 MW, and solar/wind/bagasse/thermal for the remainder. Pakistan's estimated "
              "hydropower potential exceeds 60,000 MW across four river corridors.")
CORRIDORS = [
    ("Indus Corridor", "32,632 MW identified / 6,695 MW in IGCEP-24",
     "Hosts mega-projects including Diamir-Bhasha (4,500 MW, 2027-29), evacuated via 765 kV double-circuit (D/C) lines "
     "to Dasu and Mansehra plus 500 kV D/C lines with 50% series compensation to Suki Kinari and Maira; Dasu (2,160 MW, "
     "2025-26) via 765 kV D/C lines to Mansehra and Islamabad West; and Tarbela 5th Extension (1,530 MW, 2024-25) via "
     "500 kV lines to Tarbela and Islamabad West."),
    ("Kunhar & Neelum-Jhelum Corridor", "8,800 MW identified / 1,245 MW in IGCEP-24",
     "Includes Suki Kinari (884 MW) connected via a 500 kV D/C line to Maira and Islamabad West by 2026-27, and Balakot "
     "(300 MW, 2027-28) looped into the Suki Kinari-Maira 500 kV circuit."),
    ("Swat Corridor", "1,144 MW identified / 84 MW in IGCEP-24",
     "Includes Mohmand Dam (816 MW, 2026-27) evacuated via 220 kV D/C lines to Nowshera Industrial and Jamrud "
     "substations, plus Matiltan, which requires new transmission circuits to Madyan."),
    ("Chitral Corridor", "4,374 MW identified / 192 MW in IGCEP-24",
     "Only Tortonas Uzghur is optimized in IGCEP-24. Because building dedicated high-voltage infrastructure for one "
     "plant is cost-prohibitive, it faces potential delays or congestion-based curtailment."),
]
WIND = [
    ("Revised wind modelling", "Statistical analysis of hourly data from the Jhimpir corridor showed a 45% annual "
     "capacity factor, peaking at 65% in July and dropping to roughly 30% in winter. Because summer wind generation "
     "exceeds 50% capacity nearly 85% of the time in July, NTDC raised its summer wind availability modelling "
     "assumption from 51% to 70% (and 50% in winter) to cover 95% of operating conditions (P95)."),
    ("South-to-north reinforcement", "The existing corridor cannot evacuate full southern generation, including "
     "1,845 MW of existing wind farms. NTDC prioritized constructing the 500 kV D/C Matiari-Moro-Rahim Yar Khan "
     "overhead line to prevent wind curtailment."),
    ("Future wind zones", "Alongside Jhimpir, NTDC identified Chaghi/Panjgur and Rojhan as primary sites for "
     "long-term wind development."),
]

SC_NOTE = ("To keep fault currents within switchgear ratings (40 kA for 132 kV, 50 kA for 220 kV and 500 kV with 63 kA "
           "where unavoidable, and 50-63 kA for 765 kV), NTDC proposed targeted network reconfigurations:")
SC = [
    ("Lahore / LESCO area", "Split the 220 kV busbar at Lahore 500/220 kV substation and split the 132 kV busbars at "
     "Wapda Town and Shalamar. Establish a direct 220 kV link between Lahore North and Bund Road by opening four "
     "circuit breakers (D5Q1, D5Q2, D6Q1, D6Q2) at Kala Shah Kaku (KSK) to isolate fault in-feed from Mangla and Gatti. "
     "Segregate the 132 kV Lahore ring into isolated groups via eight normally open points (such as Saidpur-Ravi and "
     "Saggian-Bund Road)."),
    ("Islamabad / Rawat / Burhan area", "Split the 220 kV busbar at Rawat New 500/220/132 kV substation to create a "
     "dedicated 220 kV link between Mangla and ISPR/Bahria Town. At the 132 kV level, open two 220/132 kV transformers "
     "at ISPR and one at Rawat (or maintain normally open 132 kV links)."),
    ("Faisalabad area", "Split the 220 kV busbar at Gatti 500/220 kV substation so Nishatabad 220/132 kV is fed "
     "exclusively through two dedicated 500/220 kV transformers."),
]

COORD_NOTE = ("The TSEP 2024-34 PDF does not contain coordinates; the approximate coordinates below were compiled "
              "from geographic and infrastructure records for the key sites analysed above.")
SITES = [  # category, site, region, lat, lon
    ("Hydropower", "Diamer-Bhasha HPP", "Gilgit-Baltistan / KP", 35.5223, 73.7430),
    ("Hydropower", "Dasu HPP", "Upper Kohistan, KP", 35.3185, 73.1948),
    ("Hydropower", "Tarbela Dam (5th Ext.)", "Haripur, KP", 34.0894, 72.6875),
    ("Hydropower", "Suki Kinari HPP", "Mansehra, KP", 34.8466, 73.5546),
    ("Hydropower", "Mohmand Dam", "Mohmand, KP", 34.3411, 71.5394),
    ("Hydropower", "Balakot HPP", "Mansehra, KP", 34.5397, 73.3502),
    ("Hydropower", "Matiltan (Swat Corridor)", "Swat, KP", 35.5418, 72.6595),
    ("Hydropower", "Chitral Corridor (Chitral Town)", "Chitral, KP", 35.8394, 71.7800),
    ("Wind & Transfer", "Jhimpir Wind Corridor", "Thatta, Sindh", 25.0167, 68.0167),
    ("Wind & Transfer", "Chaghi Wind Zone", "Chaghi, Balochistan", 29.2977, 64.7067),
    ("Wind & Transfer", "Panjgur Wind Zone", "Panjgur, Balochistan", 26.9719, 64.0946),
    ("Wind & Transfer", "Rojhan Wind Zone", "Rajanpur, Punjab", 28.6873, 69.9460),
    ("Wind & Transfer", "Matiari Converter / Grid", "Matiari, Sindh", 25.5958, 68.4436),
    ("Wind & Transfer", "Moro Grid Hub", "Naushahro Feroze, Sindh", 26.6646, 68.0016),
    ("Wind & Transfer", "Rahim Yar Khan Grid Hub", "Rahim Yar Khan, Punjab", 28.4199, 70.3035),
    ("Grid / Short-Circuit", "Kala Shah Kaku (KSK)", "Sheikhupura / Lahore, Punjab", 31.7338, 74.2553),
    ("Grid / Short-Circuit", "Rawat Substation Area", "Rawalpindi / Islamabad", 33.4944, 73.1950),
    ("Grid / Short-Circuit", "Mangla Grid / Dam", "Mirpur, AJK", 33.1422, 73.6450),
    ("Grid / Short-Circuit", "Burhan Substation Area", "Attock, Punjab", 33.8167, 72.5936),
    ("Grid / Short-Circuit", "Gatti / Nishatabad Area", "Faisalabad, Punjab", 31.4155, 73.0897),
]
SOURCE = ("NTDC Transmission System Expansion Plan (TSEP) 2024-34, prepared with USAID's Power Sector Improvement "
          "Activity (PSIA) for submission to NEPRA - summary text supplied by the project owner.")


def invest_df():
    df = pd.DataFrame(INVEST, columns=["Project category", "Ongoing / Planned (MUSD)", "Newly proposed (MUSD)", "Total cost (MUSD)"])
    df.loc[len(df)] = ["Total", *INVEST_TOTAL]
    return df


def demand_df():
    return pd.DataFrame(DEMAND, columns=["DISCO / Entity", *[y + " (MW)" if "(" not in y else y.replace(")", ", MW)") for y in YEARS], "10-year growth (MW)"])


def sites_df():
    return pd.DataFrame(SITES, columns=["Category", "Site / Project", "Region / Province", "Latitude", "Longitude"])


def _pairs(items):
    for t, body in items:
        st.markdown(f"- **{t}:** {body}")


def render():
    import plotly.express as px
    import interactive_kit as kit
    st.subheader("NTDC's Transmission System Expansion Plan (TSEP) 2023-2034")
    st.caption(INTRO)
    st.caption("Reference summary supplied by the project owner - verify figures against the published TSEP before formal use.")

    p1, p2, p3, p4, p5 = st.tabs(["1. Overview & investment", "2. DISCO demand forecasts",
                                  "3. Hydropower & wind", "4. Short-circuit mitigation", "5. Site coordinates"])
    with p1:
        st.markdown("#### Core purpose & methodology")
        _pairs(METHOD)
        st.markdown("#### 10-year capital investment estimates")
        c1, c2, c3 = st.columns(3)
        c1.metric("Ongoing / planned", f"{INVEST_TOTAL[0]:,.2f} MUSD")
        c2.metric("Newly proposed", f"{INVEST_TOTAL[1]:,.2f} MUSD")
        c3.metric("Total", f"{INVEST_TOTAL[2]:,.2f} MUSD")
        st.caption(INVEST_NOTE)
        idf = invest_df()
        kit.explore(idf, key="kit_tsep_invest", chart=False)
        long = pd.DataFrame(INVEST, columns=["Project category", "Ongoing / planned", "Newly proposed", "Total"]).melt(
            id_vars="Project category", value_vars=["Ongoing / planned", "Newly proposed"], var_name="Status", value_name="MUSD")
        fig = px.bar(long, y="Project category", x="MUSD", color="Status", orientation="h", barmode="stack")
        fig.update_layout(height=360, margin=dict(l=0, r=0, t=10, b=0), yaxis=dict(autorange="reversed", title=""))
        st.plotly_chart(fig, use_container_width=True, key="tsep_invest_chart")
        st.markdown("#### Key grid bottlenecks & proposed solutions")
        _pairs(BOTTLENECKS)
    with p2:
        st.caption(DEMAND_NOTE)
        st.caption("Note: the eleven DISCO rows add up to 711-831 MW less than the NTDC subtotal in each year "
                   "(for example 23,711 MW vs 24,422 MW in 2023-24). The figures are shown exactly as supplied; "
                   "the gap is likely due to the subtotal covering other loads or non-coincident peaks - check the TSEP.")
        ddf = demand_df()
        kit.explore(ddf, key="kit_tsep_demand", chart=False)
        ent = [r for r in DEMAND if r[0] not in ("NTDC Subtotal", "Export to K-Electric", "Total NTDC System")]
        long = pd.DataFrame([{"DISCO": r[0], "Year": y, "MW": v} for r in ent for y, v in zip(YEARS, r[1:5])])
        fig = px.bar(long, x="DISCO", y="MW", color="Year", barmode="group")
        fig.update_layout(height=420, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="tsep_demand_chart")
    with p3:
        st.caption(HYDRO_NOTE)
        st.markdown("#### Hydropower corridors & major evacuation schemes")
        for n, cap, txt in CORRIDORS:
            st.markdown(f"- **{n}** ({cap}): {txt}")
        st.markdown("#### Wind power integration & south-to-north interface")
        _pairs(WIND)
    with p4:
        st.caption(SC_NOTE)
        _pairs(SC)
    with p5:
        st.caption(COORD_NOTE)
        sdf = sites_df()
        fig = px.scatter_geo(sdf, lat="Latitude", lon="Longitude", color="Category", hover_name="Site / Project",
                             hover_data={"Region / Province": True, "Latitude": ":.4f", "Longitude": ":.4f", "Category": False},
                             scope="asia")
        fig.update_geos(lataxis_range=[23, 37.5], lonaxis_range=[60, 78], showcountries=True, countrycolor="#888",
                        showland=True, landcolor="#f4f1ea", resolution=50)
        fig.update_traces(marker=dict(size=10, line=dict(width=1, color="white")))
        fig.update_layout(height=540, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="tsep_sites_map")
        kit.explore(sdf, key="kit_tsep_sites", chart=False)
    st.caption("Source: " + SOURCE)
