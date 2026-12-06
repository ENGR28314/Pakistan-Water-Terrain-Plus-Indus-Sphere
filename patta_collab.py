"""
patta_collab.py
Joint collaboration of the Ministry of National Food Security & Research (MNFS&R) and USAID:
the Pakistan Agricultural Technology Transfer Activity (PATTA), plus federal and Punjab agri-tech
programmes active in 2025-2026.

The text and figures were supplied by the project owner as reference material and are indicative only.
Verify against MNFS&R, USAID / CNFA reports and the Punjab Agriculture Department before formal use.
"""

import pandas as pd
import streamlit as st

NOTE = ("Reference material supplied by the project owner. Figures are indicative and as stated in the "
        "supplied text; verify against MNFS&R, USAID / CNFA reports and the Punjab Agriculture Department "
        "before formal use.")

INTRO = ("The Ministry of National Food Security and Research and USAID jointly launched the four-year "
         "Pakistan Agricultural Technology Transfer project in Islamabad on 26 June 2018.")

LAUNCH = [
    ("Duration & cost", "A four-year initiative budgeted at $8.2 million."),
    ("Reach & partnerships", "Partnered with roughly 30 private agri-technology businesses to reach an "
                             "estimated 122,500 farmers (including around 24,500 women)."),
    ("Focus areas", "Commercializing modern tools, improved seed varieties, irrigation systems, mechanized "
                    "equipment, integrated pest management, controlled production and post-harvest handling."),
    ("Key figures at launch", "Then-Pakistan Agricultural Research Council Chairman Dr. Yusaf Zafar and "
                              "USAID Mission Director Jerry Bisson spoke at the event."),
]

PATTA = [
    ("What it was", "Implemented by Cultivating New Frontiers in Agriculture (CNFA) and funded by USAID, "
                    "PATTA ran from 2018 to 2022 to move Pakistani smallholder farmers from subsistence "
                    "farming to commercial production."),
    ("Core model", "Rather than giving free handouts, PATTA co-invested with private agri-technology "
                   "businesses to commercialize affordable, right-sized tools and expand dealer networks across "
                   "Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan and Gilgit-Baltistan."),
    ("Private-sector partnerships", "The programme ultimately partnered with 37 agribusinesses (surpassing its "
                                    "initial target of 30) to promote and commercialize over 90 modern "
                                    "technologies, including U.S.-based innovations."),
    ("Key technologies", "Improved seed varieties, drip and solar irrigation systems, mechanized harvesting and "
                         "planting tools, integrated pest management, livestock / dairy equipment and "
                         "post-harvest storage solutions."),
    ("Farmer outreach & digital advisory", "Hands-on field plot demonstrations, expos and training sessions "
                                           "targeting smallholder farmers and rural women. During the COVID-19 "
                                           "pandemic PATTA launched 'tele-farming' services via SMS, robocalls "
                                           "and FM radio, reaching over 103,000 farmers directly through mobile "
                                           "alerts and millions via radio."),
]

FEDERAL = [
    ("Agriculture Innovation and Growth Plan (2026-27)",
     "Prioritizes artificial intelligence and digital tools, including an AI-based mobile application for pest "
     "and plant identification, satellite crop assessment with SUPARCO and electronic warehouse receipt financing."),
    ("Green Pakistan Initiative (GPI)",
     "Focuses on corporate and modern farming, water conservation and export-oriented agri-tech adoption across "
     "major agricultural zones."),
    ("Transforming the Indus Basin (GCF project)",
     "A Green Climate Fund-backed programme introducing climate-resilient seeds, water-saving practices and market "
     "linkages to smallholder farmers, particularly in South Punjab."),
    ("Prime Minister's Initiative for Agriculture Training",
     "Hands-on technical training for agricultural researchers and extension staff in drones, IoT, AI in "
     "agriculture, speed breeding and modern food processing."),
]

PUNJAB = [
    ("CM Punjab Hi-Tech Farm Mechanization Finance Program",
     "Interest-free loans up to PKR 30 million to farmers, service providers and entrepreneurs to import and adopt "
     "advanced machinery: combine harvesters, rice transplanters, maize cob harvesters, silage harvesters, balers, "
     "orchard sprayers and center-pivot irrigation systems."),
    ("Punjab Green Tractor Program (Phase II & III)",
     "Subsidies on locally manufactured tractors: PKR 500,000 per unit for 50-65 HP tractors (farmers owning 5+ "
     "acres) and PKR 1,000,000 per unit for 75-125 HP tractors (farmers owning 7+ acres)."),
    ("Agricultural Farm Mechanization Project (2025-2028)",
     "Multi-purpose agricultural implements on a 60% government subsidy (up to PKR 0.5 million to PKR 1.0 million "
     "depending on equipment tier) to reduce manual labour and boost efficiency."),
    ("Punjab Clean Air Program (World Bank funded)",
     "5,000 Super Seeders at a 60% subsidy to help farmers manage rice crop residue without burning stubble, "
     "reducing smog while preparing fields for wheat."),
    ("Punjab Climate Resilient & Low Carbon Agriculture Mechanization (P-CLAMP)",
     "A 30% matching grant (up to PKR 5 million per machine) with 50% bank financing for rice transplanters, "
     "nursery-raising machines, combine harvesters and balers."),
    ("Revamping of Agricultural Research in Punjab",
     "A PKR 5 billion initiative at the Ayub Agricultural Research Institute (AARI), Faisalabad, to establish a "
     "Plant Genome Lab, a Speed Breeding Facility and AI / drone-based precision agriculture systems."),
]


def _tbl(rows, c1, c2):
    st.dataframe(pd.DataFrame(rows, columns=[c1, c2]), use_container_width=True, hide_index=True)


def render():
    st.subheader("Joint Collaboration of the Ministry of National Food Security & Research (MNFS&R) and USAID")
    st.caption(NOTE)
    st.info(INTRO)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Launched", "26 Jun 2018")
    m2.metric("Launch budget", "$8.2 million")
    m3.metric("Target farmers", "122,500")
    m4.metric("Agribusiness partners", "37 (target 30)")
    st.markdown("#### 1. Key details of the 2018 launch")
    _tbl(LAUNCH, "Item", "Detail")
    st.markdown("#### 2. Pakistan Agricultural Technology Transfer Activity (PATTA), 2018-2022")
    _tbl(PATTA, "Item", "Detail")
    st.markdown("#### 3. Major active federal agri-tech initiatives (2025-2026)")
    st.write("At national level, MNFS&R and federal bodies are driving digitalization, research and climate resilience.")
    _tbl(FEDERAL, "Initiative", "Focus")
    st.markdown("#### 4. Active provincial agri-tech and mechanization programmes in Punjab")
    st.write("The Punjab Agriculture Department has rolled out several large-scale subsidy and interest-free loan "
             "schemes for the 2025-2026 cycle.")
    _tbl(PUNJAB, "Programme", "Support")
