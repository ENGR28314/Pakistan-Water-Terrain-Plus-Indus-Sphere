"""
mining_deposits.py
Deposit / zone coordinate table for the Mining sector (tab on the Mining page): primary minerals,
district / region and latitude / longitude, with a plotted map.

Reference data supplied by the project owner. Coordinates are as supplied (zone-level / approximate
points, not surveyed licence boundaries). Jijal was supplied without a location, so it appears in the
table but not on the map. Verify with the Geological Survey of Pakistan and provincial mines departments.
"""
import pandas as pd
import streamlit as st

NAME = "Deposit Coordinates"
NOTE = ("Reference table supplied by the project owner. Coordinates are approximate zone-level points, "
        "not surveyed licence boundaries. Jijal was supplied without coordinates (not mapped).")

CR = "Chromite, Nickel, Cobalt"
# (deposit, minerals, district/region, province, [(lat, lon, label), ...])
ROWS = [
    ("Saindak", "Copper, Gold, Silver, Molybdenum", "Chagai, Balochistan", "Balochistan", [(29.2494, 61.6119, "")]),
    ("Sor Baroot", "Copper, Gold", "Chagai, Balochistan", "Balochistan", [(29.1311, 61.9231, "")]),
    ("Reko Diq (H14-H15)", "Copper, Gold", "Chagai, Balochistan", "Balochistan", [(28.9720, 62.4324, "")]),
    ("Tanjeel (H4)", "Copper (Supergene)", "Chagai, Balochistan", "Balochistan", [(29.1381, 62.0845, "")]),
    ("Koh-i-Dalil", "Copper, Gold", "Chagai, Balochistan", "Balochistan", [(29.1222, 62.1939, "")]),
    ("Siahdik", "Copper, Gold", "Chagai, Balochistan", "Balochistan", [(29.0331, 62.5167, "")]),
    ("Durban Chah", "Copper, Gold", "Chagai, Balochistan", "Balochistan", [(29.0583, 62.5953, "")]),
    ("Dasht-e-Kain", "Copper, Molybdenum", "Chagai, Balochistan", "Balochistan", [(29.4833, 64.4833, "")]),
    ("Chagai / Gilgit-Baltistan", "Lithium", "Balochistan / GB", "Balochistan / GB",
     [(29.2977, 64.7067, " (Chagai)"), (35.8026, 74.9832, " (Gilgit-Baltistan)")]),
    ("Krinj", "Antimony", "Chitral, KP", "Khyber Pakhtunkhwa", [(35.9992, 71.8001, "")]),
    ("Skardu", "Beryllium", "Skardu, GB", "Gilgit-Baltistan", [(35.2979, 75.6337, "")]),
    ("Sindh & Makran Coasts", "Zircon (Heavy Sands)", "Sindh / Balochistan", "Sindh / Balochistan",
     [(24.8607, 67.0011, " (Sindh)"), (25.1264, 62.3225, " (Makran)")]),
    ("Muslim Bagh", CR, "Killa Saifullah, Balochistan", "Balochistan", [(30.8243, 67.7340, "")]),
    ("Zhob", CR, "Zhob, Balochistan", "Balochistan", [(31.3417, 69.4486, "")]),
    ("Bela", CR, "Lasbela, Balochistan", "Balochistan", [(26.2271, 66.3111, "")]),
    ("Boya (Waziristan)", CR, "North Waziristan, KP", "Khyber Pakhtunkhwa", [(32.9565, 69.9231, "")]),
    ("Dargai", CR, "Malakand, KP", "Khyber Pakhtunkhwa", [(34.5133, 71.9036, "")]),
    ("Jijal", CR, "", "", []),
]


def table():
    out = []
    for n, m, d, _, pts in ROWS:
        if pts:
            lat = " / ".join("%.4f° N" % p[0] for p in pts)
            lon = " / ".join("%.4f° E" % p[1] for p in pts)
        else:
            lat = lon = "not supplied"
        out.append({"Deposit / Zone": n, "Primary minerals": m, "District / Region": d or "not supplied",
                    "Latitude": lat, "Longitude": lon})
    return pd.DataFrame(out)


def points():
    out = []
    for n, m, d, prov, pts in ROWS:
        for lat, lon, lab in pts:
            kind = m.split(",")[0].split("(")[0].strip()
            out.append({"Deposit": n + lab, "Minerals": m, "District / Region": d, "Lat": lat, "Lon": lon,
                        "Group": "Chromite, Nickel, Cobalt" if m == CR else kind})
    return pd.DataFrame(out)


def render():
    import plotly.express as px
    import interactive_kit as kit
    st.subheader("Deposit / zone coordinates")
    st.caption(NOTE)
    pts = points()
    c1, c2, c3 = st.columns(3)
    c1.metric("Deposits / zones listed", len(ROWS))
    c2.metric("Mapped points", len(pts))
    c3.metric("Mineral groups", pts["Group"].nunique())
    fig = px.scatter_geo(pts, lat="Lat", lon="Lon", color="Group", hover_name="Deposit",
                         hover_data={"Minerals": True, "District / Region": True, "Lat": ":.4f", "Lon": ":.4f", "Group": False},
                         scope="asia")
    fig.update_geos(lataxis_range=[23, 38], lonaxis_range=[60, 78], showcountries=True, countrycolor="#888",
                    showland=True, landcolor="#f4f1ea", resolution=50)
    fig.update_traces(marker=dict(size=10, line=dict(width=1, color="white")))
    fig.update_layout(height=560, margin=dict(l=0, r=0, t=10, b=0), legend_title_text="Mineral group")
    st.plotly_chart(fig, use_container_width=True, key="mining_deposits_map")
    kit.explore(table(), key="kit_mining_deposits", chart=False)
