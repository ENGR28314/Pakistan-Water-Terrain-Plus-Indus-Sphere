"""Small add-ons ported from IndusSphere: WAPDA telecom source documents tab, creator footer and quick-jump cards."""
from pathlib import Path
import pandas as pd
import streamlit as st

_HERE = Path(__file__).resolve().parent
PEC_LOGO_URL = "https://upload.wikimedia.org/wikipedia/commons/e/ea/Peclogo.jpg"
ISPR_LOGO_URL = "https://upload.wikimedia.org/wikipedia/commons/2/2d/Ispr_new_logo.jpg"
PORTRAIT = _HERE / "assets" / "engineer_portrait.jpg"
SOURCE_DOCS = [
    ("HF Radio maintained by WAPDA.pdf", "HF radio network diagram set (Western Rivers) supplied with the IndusSphere project"),
    ("Indus_Water_Treaty_Map_English.pdf", "Indus Waters Treaty map (English) supplied with the IndusSphere project"),
]


def telecom_source_documents(western=None, eastern=None):
    """Tab content: supplied WAPDA source documents (downloadable) plus inventory CSV downloads."""
    st.subheader("Supplied WAPDA / IWT source documents")
    for fname, note in SOURCE_DOCS:
        p = _HERE / "source_documents" / fname
        st.write(f"• **{fname}** - {note}")
        if p.is_file():
            st.download_button(f"⬇️ Download {fname}", p.read_bytes(), fname, "application/pdf", key=f"isx_doc_{fname}")
    st.caption("Original PDFs are preserved in the project under isx/source_documents/.")
    if western:
        st.download_button("⬇️ Download Western Rivers HF-radio inventory (CSV)", pd.DataFrame(western).to_csv(index=False).encode("utf-8-sig"),
                           "wapda_western_rivers_hf_radio.csv", "text/csv", key="isx_dl_west")
    if eastern:
        st.download_button("⬇️ Download Eastern Rivers wireless inventory (CSV)", pd.DataFrame(eastern).to_csv(index=False).encode("utf-8-sig"),
                           "wapda_eastern_rivers_wireless.csv", "text/csv", key="isx_dl_east")


def quick_jump(cards):
    """cards: list of (label, target_section). Renders 'Explore sector' buttons that switch the sidebar section."""
    def _go(target):
        st.session_state["nav_find"] = ""
        st.session_state["section_choice"] = target
    cols = st.columns(3)
    for i, (label, target) in enumerate(cards):
        with cols[i % 3]:
            with st.container(border=True):
                st.markdown(f"### {label}")
                st.caption("Open interactive sector tools and data")
                st.button("Explore sector →", key=f"isx_jump_{i}", use_container_width=True, on_click=_go, args=(target,))


def creator_footer():
    """Creator credit card with portrait and PEC / ISPR monograms."""
    st.markdown("---")
    c1, c2 = st.columns([1, 3])
    with c1:
        if PORTRAIT.is_file():
            st.image(str(PORTRAIT), use_container_width=True, caption="Project creator")
    with c2:
        st.markdown(f"""
<div style="background:linear-gradient(110deg,#06243b,#07515b 60%,#063b32);color:white;padding:1.1rem 1.3rem;border-radius:14px;border:1px solid #28b6aa;">
  <div style="padding:.2rem 0 .8rem 0;border-bottom:1px solid #4d8889;"><span style="color:#9fe5d5;">Created by</span><br><strong>Engr. Syed Hassan Iqbal Shah</strong></div>
  <div style="display:flex;align-items:center;gap:14px;padding:.8rem 0;border-bottom:1px solid #4d8889;">
    <img src="{PEC_LOGO_URL}" alt="PEC" style="height:56px;width:56px;object-fit:contain;background:white;border-radius:50%;padding:3px;">
    <div><span style="color:#9fe5d5;">Pakistan Engineering Council</span><br><strong>PEC: ELECT/28314</strong></div></div>
  <div style="display:flex;align-items:center;gap:14px;padding:.8rem 0 .1rem 0;">
    <img src="{ISPR_LOGO_URL}" alt="ISPR" style="height:56px;width:56px;object-fit:contain;background:white;border-radius:50%;padding:3px;">
    <div><span style="color:#9fe5d5;">ISPR Pakistan</span><br><strong>Dedicated to ISPR</strong></div></div>
</div>""", unsafe_allow_html=True)
