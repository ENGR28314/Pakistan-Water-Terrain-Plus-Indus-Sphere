"""
infra_security.py
"Role of Armed Forces of Pakistan Securing Infrastructure" tab of the Pakistan Ports & Port Facilities section.

Content supplied by the project owner (CPEC & maritime infrastructure network summary, including a
UNESCAP presentation breakdown). Figures are as supplied - verify against official sources before formal use.
The 47-point master geospatial CSV (Part 4 of the source text) was not included in the pasted text, so only
the coordinates quoted in the text (PDWCP and the ten priority SEZs) are mapped here.
"""
import pandas as pd
import streamlit as st

NAME = "🛡️ Role of Armed Forces of Pakistan Securing Infrastructure"
TITLE = "Role of Armed Forces of Pakistan Securing Infrastructure"
INTRO = ("Complete CPEC & maritime infrastructure network: every maritime port, highway waypoint, railway hub and "
         "Special Economic Zone across the corridor from the Arabian Sea to Xinjiang, China.")
LEGEND = [("Blue", "Maritime Ports & Hubs"), ("Yellow", "Western Highway Alignment"),
          ("Green", "Eastern Highway & ML-1 Rail Spine"), ("Aqua", "Northern KKH & Khunjerab Railway to Kashgar"),
          ("Purple", "Special Economic Zones & Free Zones")]

PRES = ("Delivered by Rear Admiral Asif Hameed (GM Ops, Karachi Port Trust) and Capt. Fiaz Hussain (Deputy Chief "
        "Maritime, Maritime Affairs Wing), the presentation establishes three strategic pillars leading to regional "
        "cooperation recommendations.")

CPEC = [
    ("Strategic objective", "Merges Pakistan's \"Developmental Vision 2025\" with China's \"One Belt-One Road\" vision. "
     "Reduces the 12,900 km maritime oil/trade route (Persian Gulf via Strait of Malacca to Beijing) to a 2,000 km "
     "overland corridor from Gwadar Port to Kashgar."),
    ("Core advantages", "16 m port depth with no tidal limitations (accommodating Suezmax vessels of 440 m length and "
     "50 m beam), FBR tax exemptions for transshipment, low land/labour costs, and industrial focus on shipyards, steel "
     "mills, petrochemicals, food/fish processing and minerals."),
]
INVEST_NOTE = "Investment portfolio: $46 billion headline / $45,040M itemized."
INVEST = [("Energy", 34413), ("Road Network", 6100), ("Railway Network", 3690), ("Gwadar Port", 793), ("Others", 44)]

PDWCP = [
    ("Location", "Karachi (24.8356° N, 66.9814° E), to serve Panamax vessels"),
    ("Berths", "10 berths (4 in Phase 1)"),
    ("Draft / depth", "18 m draft (16 m initial depth)"),
    ("Quay wall", "5 km (1.5 km in Phase 1)"),
    ("Backup area", "850,000 sq. m"),
    ("Consultants", "Royal Haskoning & Scott Wilson"),
    ("Cost", "USD 1.2 billion total (initial Phase 1 investment of USD 457 million)"),
]

SOFT = [
    ("JMICC (Joint Maritime Information Coordination Center)", "Inter-agency hub linking national/international "
     "stakeholders against maritime terrorism, piracy, smuggling (narco, arms, human), illegal EEZ exploitation, marine "
     "pollution, and search & rescue."),
    ("NCMPR (National Centre for Maritime Policy Research)", "Conducts maritime policy/legal research and offers "
     "MBAs/Diplomas in Logistics and Port Management."),
]
KINETIC = [
    ("Task Force 88 & PMSA", "Secures Gwadar Port and SLOCs using fast attack craft, UAVs, maritime patrol aircraft, "
     "coastal radar, and VHR/SAR satellites."),
    ("Combined Task Forces (CTF 150 & 151)", "Pakistan Navy is the 2nd largest contributor after the USN (committing 30% "
     "of its surface fleet, 100,000 sea hours, 8,500 helicopter hours, 1,100+ ships investigated, 2,000 kg hashish + "
     "2 tons cannabis confiscated, and 17 command tenures)."),
]
RECS = "Expand JMICC white-shipping paper exercises, utilize NCMPR for joint maritime research/seminars, and drive international participation in CPEC ports and PDWCP."

HIGHWAYS = [
    ("Western Alignment (~1,153 km inside PK)", "Direct route via M-8, N-85, N-25, N-50 and M-14 through Balochistan and "
     "KP (Gwadar > Turbat > Hoshab > Panjgur > Surab > Quetta > Zhob > D.I. Khan > Hakla)."),
    ("Eastern Alignment", "Industrial spine via N-10, M-9, M-5, M-3, M-2 and M-1 connecting Karachi, Hyderabad, Sukkur, "
     "Multan, Lahore and Islamabad."),
    ("Northern Karakoram Highway (KKH)", "Merges at Hasan Abdal/Havelian and follows E-35 / N-35 across Khunjerab Pass "
     "(world's highest paved border crossing at 4,693 m) to G314 in Xinjiang, China."),
]
RAIL = [
    ("Main Line-1 (ML-1)", "Dualization and upgrade of ~1,726 km from Karachi to Peshawar and Havelian Dry Port for "
     "160 km/h passenger and 80 km/h freight operations, raising capacity from 34 to 120+ daily train pairs "
     "(21-30 million tonnes/year)."),
    ("Khunjerab Railway (proposed ML-5)", "Long-term 682 km high-altitude rail link from Havelian through "
     "Gilgit-Baltistan and Khunjerab Pass to Kashgar."),
    ("Planned ML-4", "Future southern rail link connecting Gwadar Port via Khuzdar to Jacobabad Junction."),
]
MODAL = [
    ("Southern Ports to Havelian", "2.5 - 4 days", "~14 - 18 hours"),
    ("Havelian to Kashgar", "3 - 5 days (via N-35 trucks)", "3 - 5 days via truck (~10-12 hrs if ML-5 is built)"),
    ("Total door-to-door transit", "6 - 9 days", "4 - 6 days (or ~24-30 hrs all-rail vision)"),
    ("Single-unit payload", "20 - 40 metric tons (1-2 TEUs)", "2,000 - 3,000+ metric tons (75-100 trucks)"),
]

SEZ_NOTE = ("Positioned along the road and ML-1 rail corridors with 10-year income tax holidays and customs duty "
            "exemptions on capital machinery.")
SEZ = [  # name, location, area, corridor, lat, lon, focus
    ("Rashakai SEZ", "Nowshera, KP", "1,000 acres", "M-1 / ML-1", 34.0933, 71.9950, "Textiles, appliances, pharma, auto parts"),
    ("Allama Iqbal Industrial City", "Faisalabad, Punjab", "3,000+ acres", "M-3", 31.6214, 73.1753, "Textiles, steel, pharma, chemicals, engineering"),
    ("Dhabeji SEZ", "Thatta, Sindh", "1,530 acres", "N-5 / M-9 / ML-1", 24.8122, 67.5086, "Logistics, steel, petrochemicals, heavy engineering"),
    ("Bostan SEZ", "Pishin, Balochistan", "1,000 acres", "N-50 Western Alignment", 30.4333, 67.0167, "Fruit/food processing, cold chain, chromite/minerals"),
    ("Gwadar Free Zone", "Balochistan", "~2,260 acres", "Adjacent to Gwadar Port", 25.1350, 62.3250, "Duty-free transshipment, warehousing, light manufacturing"),
    ("ICT Model Industrial Zone", "Islamabad", "200-500 acres", "Eastern/Western junction", 33.6300, 72.9200, "IT, pharma, food processing"),
    ("Industrial Park on Pakistan Steel Mills Land", "Port Qasim, Sindh", "1,500 acres", "Port Qasim", 24.8250, 67.3500, "Steel, auto, chemicals, warehousing"),
    ("Mirpur Industrial Zone", "AJK", "1,078 acres", "East of M-2 / GT Road", 33.1480, 73.7518, "Mixed manufacturing and light engineering"),
    ("Mohmand Marble City", "KP", "353 acres", "West of M-1", 34.3300, 71.4000, "Marble and granite processing"),
    ("Moqpondass SEZ", "Gilgit-Baltistan", "250 acres", "N-35 KKH", 35.8833, 74.5500, "Marble, iron ore, fruit, leather"),
]
SOURCE = ("CPEC & maritime infrastructure network summary incl. UNESCAP presentation by Rear Admiral Asif Hameed and "
          "Capt. Fiaz Hussain - text supplied by the project owner.")


def sez_df():
    return pd.DataFrame(SEZ, columns=["SEZ / Zone", "Location", "Area", "Corridor", "Latitude", "Longitude", "Focus industries"])


def _pairs(items):
    for t, b in items:
        st.markdown(f"- **{t}:** {b}")


def render():
    import plotly.express as px
    import interactive_kit as kit
    st.subheader(TITLE)
    st.caption(INTRO)
    st.caption("Reference text supplied by the project owner - verify figures against official sources before formal use.")
    st.markdown(" &nbsp;·&nbsp; ".join(f"**{c}** = {n}" for c, n in LEGEND))

    a, b, c, d = st.tabs(["1. UNESCAP presentation", "2. Highway & railway corridors", "3. Special Economic Zones", "4. Geospatial dataset"])
    with a:
        st.caption(PRES)
        st.markdown("#### 1. China Pakistan Economic Corridor (CPEC)")
        _pairs(CPEC)
        st.caption(INVEST_NOTE)
        idf = pd.DataFrame(INVEST, columns=["Component", "USD million"])
        c1, c2 = st.columns([1, 1])
        with c1:
            kit.explore(idf, key="kit_infra_invest", chart=False)
        with c2:
            fig = px.pie(idf, names="Component", values="USD million", hole=0.45)
            fig.update_layout(height=300, margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fig, use_container_width=True, key="infra_invest_pie")
        st.markdown("#### 2. Pakistan Deep Water Container Port (PDWCP)")
        _pairs(PDWCP)
        st.markdown("#### 3. Maritime Safety & Security Initiatives (MSI)")
        st.markdown("**Soft measures**")
        _pairs(SOFT)
        st.markdown("**Kinetic measures**")
        _pairs(KINETIC)
        st.markdown(f"**Recommendations:** {RECS}")
    with b:
        st.markdown("#### Highway alignments (Gwadar / Karachi to Kashgar)")
        _pairs(HIGHWAYS)
        st.markdown("#### Railway alignments")
        _pairs(RAIL)
        st.markdown("#### Modal comparison")
        kit.explore(pd.DataFrame(MODAL, columns=["Corridor metric", "All-road trucking (Motorways + KKH)",
                                                 "Intermodal rail-road (Upgraded ML-1 + Havelian + KKH)"]),
                    key="kit_infra_modal", chart=False)
    with c:
        st.caption(SEZ_NOTE)
        sdf = sez_df()
        fig = px.scatter_geo(sdf, lat="Latitude", lon="Longitude", hover_name="SEZ / Zone",
                             hover_data={"Location": True, "Area": True, "Corridor": True, "Latitude": ":.4f", "Longitude": ":.4f"},
                             scope="asia")
        fig.update_geos(lataxis_range=[23, 37.5], lonaxis_range=[60, 78], showcountries=True, countrycolor="#888",
                        showland=True, landcolor="#f4f1ea", resolution=50)
        fig.update_traces(marker=dict(size=11, color="#7b3fa0", line=dict(width=1, color="white")))
        fig.update_layout(height=520, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="infra_sez_map")
        kit.explore(sdf, key="kit_infra_sez", chart=False)
    with d:
        st.info("Part 4 of the source text (the master consolidated 47-point geospatial CSV, "
                "cpec_master_geospatial_database.csv) was not included in the pasted text. Send the CSV and it will be "
                "added here as a searchable table and map.")
    st.caption("Source: " + SOURCE)
