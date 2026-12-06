# IndusSphere → Pakistan Water Terrain merge

The IndusSphere Pakistan project (Streamlit_Final_2026-11-30) was compared with this project. Everything
IndusSphere had that this project lacked was ported into the self-contained package `isx/`, so none of the
existing modules were overwritten (several share names with different content: `data_loader`, `map_view`, etc.).

## New sidebar sections (dashboard now has 48 sections)
| Section | Source module(s) |
|---|---|
| 🗺️ Interactive Pakistan Water Map (layer toggles, movable legend, India/solar overlays) | `isx/interactive_pakistan_map.py`, `isx/pages.py` |
| 🌐 Geographic Intelligence Portal (188-feature catalogue, JSON/CSV export) | `isx/geographic_intelligence.py`, `isx/data/geography_catalog.json` |
| ☀️ Pakistan Solar Projects (inventory, map, capacity by region) | `isx/solar_projects.py`, `isx/data/pakistan_solar_projects.csv` |
| ⚖️ IWT Legal & Data Exchange Explorer (5 tabs) | `isx/iwt_*_engine.py`, `isx/engines/` |
| 📜 Indus Waters Treaty Reference (6 topics) | `isx/iwt_treaty_reference.py` |
| 🌦️ Simulated Weather & Hydraulic Hazard | `isx/weather_hydraulic.py` |
| 🛰️ SEBAL (GEE) & Agentic Assessment (upload analytics, Earth Engine SEBAL, agentic centre, field validation) | `isx/sebal_gee.py`, `sebal_agentic.py`, `sebal_upload_analytics.py`, `sebal_sector_integration.py` |
| ⚙️ Simulation Engines (reservoir, flood, crop water, climate, Monte Carlo, groundwater, drought, sediment, water quality, irrigation, socio-agro, network routing) | `isx/simulation_engine.py`, `simulation_registry.py`, `additional_simulation_engines.py`, `engines/` |
| 🚰 Dam Storage Capacity & CCA Planning | `isx/pages.py` |
| 🌍 ESG / ISO / SDG / MDG / Vision 2030 | `isx/esg_framework.py`, `development_framework.py`, `esg_engine.py` |
| 📊 Data Analytics & Graphs (clean → analyse → graph, Python script export) | `isx/data_analytics.py`, `water_quality_analytics.py` |
| 🧭 Regional Profiles | `isx/expanded_inventory.py` |
| 🛡️ Strategic Water Security, Army & SIFC | `isx/water_security_governance.py` |
| 🤖 Agentic AI Command Centre (CrewAI) | `isx/agentic_ai.py` |

## Extra tabs / additions in existing sections
* Indus Plain: new tab 7 "CrewAI Agentic Assessment".
* WAPDA Telemetry Network: new tab "Source documents" (HF-radio PDF, IWT map PDF, CSV downloads).
* Overview: "Explore a sector" quick-jump cards.
* Sidebar: "Global filters & scenario inputs" (province, search, exposure/vulnerability sliders) used by the ported pages.
* Sources: extra expander with the IndusSphere source list.

## Not ported (already in this project, usually in a fuller form)
Provinces, Rivers, Dams, Link Canals, Climate, Mountains, Lakes, Deserts, Forests/Parks, Disaster Risk,
Socio-Economic (input-driven projection), Geo-Political, China hydropower, India 17-project hydropower,
Chenab/IWT page, SEBAL engine/validation, Hydraulic models, Irrigation shortfall, Mining & Dry Fruit, Telemetry network.

## Dependencies
`requirements.txt` gained openpyxl, xlrd, pypdf. Heavy optional packages (Earth Engine, geemap, geopandas, CrewAI,
OCR) are in `requirements-isx-optional.txt`; the app runs without them. `packages.txt` adds tesseract for OCR.

## Tests
`tests_isx/` (ported IndusSphere tests, imports rewritten to `isx.*`); run with `pytest -q tests_isx`.
