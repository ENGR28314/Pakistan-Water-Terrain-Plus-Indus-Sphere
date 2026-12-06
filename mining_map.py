"""
mining_map.py
Province-by-province "Exceptional mineral potential" map for the Mining sector: a schematic map of
Pakistan's provinces and territories with call-out boxes listing the primary mine output of each.

The map is a simplified schematic (hand-drawn province outlines, not survey-grade boundaries) and the
mineral lists are reference material supplied by the project owner (selected examples of current
mining activity, not a complete inventory). Verify against the Geological Survey of Pakistan,
provincial mines and minerals departments and official investment material before formal use.
"""

import pandas as pd
import streamlit as st

NOTE = ("Reference graphic content supplied by the project owner: selected examples of current mining "
        "activity by province. The map is a schematic with simplified province outlines (not survey-grade "
        "boundaries) and the lists are not a complete mineral inventory.")

INTRO = [
    "Pakistan sits where the Indian, Eurasian and Arabian tectonic plates meet. The Tethyan Metallogenic "
    "Belt is a mineral-rich region with potential to host world-class porphyry copper-gold deposits, and "
    "other regions are prospective for lithium, tantalum, rare earth minerals, chromite, nickel and cobalt.",
    "Much of the country remains underexplored. Today it has mature coal, construction-material, industrial "
    "and agricultural-mineral industries, and precious and semi-precious gemstone industries.",
]

# province -> primary mine output (selected examples)
OUTPUT = {
    "Khyber Pakhtunkhwa": ["Coal", "Marble", "Granite", "Limestone", "Gypsum"],
    "Balochistan": ["Coal", "Chromite", "Copper", "Lead", "Zinc"],
    "Sindh": ["Coal", "Granite", "Salt", "Alum", "Gypsum"],
    "Gilgit-Baltistan": ["Gemstones", "Gold", "Marble"],
    "Azad Jammu and Kashmir": ["Coal", "Gemstones"],
    "Punjab": ["Salt", "Coal", "Iron Ore", "Bauxite", "Gypsum"],
}

# Simplified province outlines as (longitude, latitude)
_SB = [(66.7, 24.9), (67.1, 26.0), (67.5, 27.0), (68.4, 27.9), (69.5, 28.2)]       # Sindh | Balochistan
_BP = [(69.5, 28.2), (69.9, 29.3), (70.2, 30.2), (70.3, 31.0)]                     # Balochistan | Punjab
_BK = [(70.3, 31.0), (69.8, 31.6), (69.3, 31.9)]                                    # Balochistan | KP
_PK = [(70.3, 31.0), (71.2, 31.6), (71.7, 32.3), (71.9, 33.0), (72.3, 33.5), (72.9, 33.9)]  # Punjab | KP

POLY = {
    "Balochistan": _SB + _BP[1:] + _BK[1:]
                   + [(68.0, 31.7), (67.2, 31.2), (66.3, 30.9), (65.5, 29.9), (64.0, 29.5), (62.5, 29.4),
                      (61.6, 29.8), (61.9, 28.3), (61.7, 27.2), (63.2, 26.6), (61.6, 25.1)],
    "Sindh": [(66.7, 24.9), (67.4, 24.0), (68.2, 23.7), (69.2, 23.9), (70.2, 24.6), (71.1, 24.5),
              (70.7, 25.7), (70.0, 26.6), (70.2, 27.7), (69.5, 28.2), (68.4, 27.9), (67.5, 27.0), (67.1, 26.0)],
    "Punjab": [(69.5, 28.2), (70.2, 27.7), (71.0, 28.3), (72.0, 29.2), (73.0, 29.9), (74.0, 30.9),
               (74.6, 31.9), (74.7, 32.5), (74.1, 32.9), (73.5, 33.5), (73.1, 33.8), (72.9, 33.9),
               (72.3, 33.5), (71.9, 33.0), (71.7, 32.3), (71.2, 31.6), (70.3, 31.0), (70.2, 30.2), (69.9, 29.3)],
    "Khyber Pakhtunkhwa": [(70.3, 31.0), (71.2, 31.6), (71.7, 32.3), (71.9, 33.0), (72.3, 33.5), (72.9, 33.9),
                           (73.0, 34.5), (73.3, 35.1), (73.0, 35.9), (72.8, 36.6), (72.0, 37.0), (71.5, 36.8),
                           (71.3, 35.8), (71.0, 35.3), (71.4, 34.8), (70.9, 34.2), (70.2, 33.9), (69.9, 33.0),
                           (69.3, 31.9), (69.8, 31.6)],
    "Gilgit-Baltistan": [(73.3, 35.1), (73.0, 35.9), (72.8, 36.6), (73.6, 36.9), (74.6, 37.0), (75.6, 36.9),
                         (76.6, 36.2), (77.8, 35.5), (77.0, 35.2), (76.2, 34.8), (75.2, 34.7), (74.5, 34.8),
                         (73.8, 34.9)],
    "Azad Jammu and Kashmir": [(73.8, 34.9), (74.5, 34.8), (74.1, 34.2), (74.0, 33.5), (74.1, 32.9),
                               (73.5, 33.5), (73.1, 33.8), (73.0, 34.5), (73.3, 35.1)],
}

# dot position inside the province, call-out side, title y
_CALL = {
    "Khyber Pakhtunkhwa": ((71.3, 33.6), "L", 37.4),
    "Balochistan": ((66.5, 28.6), "L", 31.4),
    "Sindh": ((68.4, 25.6), "L", 25.4),
    "Gilgit-Baltistan": ((75.4, 35.6), "R", 37.4),
    "Azad Jammu and Kashmir": ((73.7, 33.9), "R", 33.2),
    "Punjab": ((72.6, 30.6), "R", 28.6),
}
_INITIALS = {"Khyber Pakhtunkhwa": "KP", "Balochistan": "BA", "Sindh": "SI", "Gilgit-Baltistan": "GB",
             "Azad Jammu and Kashmir": "AJK", "Punjab": "PB"}


def all_minerals():
    return sorted({m for v in OUTPUT.values() for m in v})


def matrix() -> pd.DataFrame:
    rows = []
    for m in all_minerals():
        r = {"Mineral": m}
        for p, v in OUTPUT.items():
            r[p] = "✔" if m in v else ""
        r["Provinces / regions"] = sum(1 for v in OUTPUT.values() if m in v)
        rows.append(r)
    return pd.DataFrame(rows).sort_values(["Provinces / regions", "Mineral"], ascending=[False, True]).reset_index(drop=True)


def figure(mineral=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    base, hi, edge, red, blue = "#9aa6ff", "#3b4fd8", "#ffffff", "#ff4d5e", "#1f4fff"
    fig, ax = plt.subplots(figsize=(12, 7.7))
    for name, pts in POLY.items():
        on = mineral is not None and mineral in OUTPUT[name]
        ax.add_patch(Polygon(pts, closed=True, facecolor=hi if on else base, edgecolor=edge, linewidth=1.4, zorder=2))
    for name, ((x, y), side, ty) in _CALL.items():
        items = OUTPUT[name]
        bx = 52.2 if side == "L" else 79.6
        ex = 60.0 if side == "L" else 79.4
        ax.plot([ex, x, x], [ty, ty, y], color=red, lw=1.6, zorder=3, solid_capstyle="round")
        ax.scatter([x], [y], s=34, color=red, zorder=4)
        ax.text(bx, ty, name, color=blue, fontsize=11, fontweight="bold", va="center", ha="left", zorder=5)
        ax.text(bx, ty - 0.75, "Primary mine output:", fontsize=8.5, va="center", ha="left", color="#222222")
        for i, m in enumerate(items):
            hit = mineral is not None and m == mineral
            ax.text(bx + 0.4, ty - 1.45 - i * 0.62, "•  " + m, fontsize=9, va="center", ha="left",
                    color=blue if hit else "#222222", fontweight="bold" if hit else "normal", zorder=5)
    ax.set_xlim(51.5, 88.5)
    ax.set_ylim(18.8, 39.2)
    ax.set_aspect(1.15)
    ax.axis("off")
    fig.tight_layout(pad=0.4)
    return fig


def render():
    st.subheader("Exceptional mineral potential")
    st.caption(NOTE)
    for p in INTRO:
        st.write(p)
    st.markdown("**Selected examples of current mining activity in Pakistan**")
    choices = ["(none)"] + all_minerals()
    pick = st.selectbox("Highlight a mineral on the map", choices, key="mining_map_pick")
    st.pyplot(figure(None if pick == "(none)" else pick), clear_figure=True)
    st.caption("Darker provinces produce the selected mineral. Lines and dots show the province each list belongs to.")
    t1, t2 = st.tabs(["Province lists", "Mineral × province matrix"])
    with t1:
        st.dataframe(pd.DataFrame([{"Province / region": p, "Primary mine output": ", ".join(v)}
                                   for p, v in OUTPUT.items()]), use_container_width=True, hide_index=True)
    with t2:
        st.dataframe(matrix(), use_container_width=True, hide_index=True)
