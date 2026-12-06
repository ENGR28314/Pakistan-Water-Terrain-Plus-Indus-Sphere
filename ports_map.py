"""
ports_map.py
Interactive map of Pakistan's ports and port facilities (Leaflet.js; CartoDB Positron / OpenStreetMap tiles).
Category-coloured markers, toggleable legend with filter checkboxes, search (name / district / province),
clickable sidebar that flies to a marker and opens its popup. Coordinates are exactly as supplied by the
project owner; entries marked "(approx)" show the approximate facility / town location.
The map loads Leaflet and map tiles from the internet in the viewer's browser.
"""

import json

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

NOTE = ("Dataset supplied by the project owner. Coordinates are used exactly as supplied; where a note says "
        "'(approx)' the pin shows the approximate facility or town location. Verify with port authorities "
        "before operational or formal use.")

PORTS = json.loads(r'''[
{
"name": "Port of Karachi",
"cat": "Seaport",
"sub": "Karachi Port Trust",
"district": "Keamari",
"province": "Sindh",
"lat": 24.836,
"lon": 66.979,
"notes": "41 berths incl. Karachi Gateway Terminal (5), KGT Multipurpose (6), KICT, South Asia Pakistan Terminal (4). Located within Karachi Harbour."
},
{
"name": "Port Qasim",
"cat": "Seaport",
"sub": "Port Qasim Authority",
"district": "Malir",
"province": "Sindh",
"lat": 24.769,
"lon": 67.325,
"notes": "15 berths incl. Pakistan International Bulk Terminal, QICT, Engro Vopak Terminal, Fotco Oil Terminal."
},
{
"name": "Gwadar Port",
"cat": "Seaport",
"sub": "Gwadar Port Authority",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.111,
"lon": 62.342,
"notes": "3 multipurpose berths (150 planned)."
},
{
"name": "Lahore Dry Port",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Lahore",
"province": "Punjab",
"lat": 31.556,
"lon": 74.372,
"notes": "Opened 1973."
},
{
"name": "Karachi Dry Port",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Keamari",
"province": "Sindh",
"lat": 24.847,
"lon": 66.995,
"notes": "Opened 1974."
},
{
"name": "Quetta Dry Port (PR)",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Quetta",
"province": "Balochistan",
"lat": 30.186,
"lon": 66.998,
"notes": "Opened 1984 (now closed)."
},
{
"name": "Peshawar Dry Port",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Peshawar",
"province": "Khyber Pakhtunkhwa",
"lat": 34.004,
"lon": 71.38,
"notes": "Opened 1986."
},
{
"name": "Multan Dry Port (PR)",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Multan",
"province": "Punjab",
"lat": 30.09,
"lon": 71.353,
"notes": "Opened 1988."
},
{
"name": "Rawalpindi Dry Port",
"cat": "Dry Port",
"sub": "Pakistan Railways",
"district": "Rawalpindi",
"province": "Punjab",
"lat": 33.599,
"lon": 73.094,
"notes": "Opened 1990."
},
{
"name": "Sialkot Dry Port",
"cat": "Dry Port",
"sub": "Private",
"district": "Sialkot",
"province": "Punjab",
"lat": 32.495,
"lon": 74.41,
"notes": "Opened 1986 (approx)."
},
{
"name": "Faisalabad Dry Port",
"cat": "Dry Port",
"sub": "Private",
"district": "Faisalabad",
"province": "Punjab",
"lat": 31.483,
"lon": 73.116,
"notes": "Opened 1994 (approx)."
},
{
"name": "Pak-China Sust Dry Port",
"cat": "Dry Port",
"sub": "Private",
"district": "Hunza",
"province": "Gilgit-Baltistan",
"lat": 36.6914,
"lon": 74.8253,
"notes": "Converted from 36°41'29\"N 74°49'31\"E."
},
{
"name": "NLC Dry Port Lahore (Thokar Niaz Beg)",
"cat": "Dry Port",
"sub": "Private (NLC)",
"district": "Lahore",
"province": "Punjab",
"lat": 31.4647,
"lon": 74.2317,
"notes": "Southwest of Lahore. Converted from 31°27'53\"N 74°13'54\"E."
},
{
"name": "NLC Dry Port Quetta",
"cat": "Dry Port",
"sub": "Private (NLC)",
"district": "Quetta",
"province": "Balochistan",
"lat": 30.2308,
"lon": 67.0078,
"notes": "Converted from 30°13'51\"N 67°00'28\"E."
},
{
"name": "QICT Dry Port (Prem Nagar)",
"cat": "Dry Port",
"sub": "Private",
"district": "Kasur",
"province": "Punjab",
"lat": 31.265,
"lon": 74.12,
"notes": "At Prem Nagar railway station, southwest of Lahore; opened 2010 (approx)."
},
{
"name": "Sialkot International Container Terminal",
"cat": "Dry Port",
"sub": "Private",
"district": "Sialkot",
"province": "Punjab",
"lat": 32.4867,
"lon": 74.3753,
"notes": "Converted from 32°29'12\"N 74°22'31\"E."
},
{
"name": "Hyderabad NLC Dry Port",
"cat": "Dry Port",
"sub": "Other (NLC)",
"district": "Hyderabad",
"province": "Sindh",
"lat": 25.4117,
"lon": 68.3533,
"notes": "Converted from 25°24'42\"N 68°21'12\"E."
},
{
"name": "Islamabad Dry Port",
"cat": "Dry Port",
"sub": "Other",
"district": "Islamabad",
"province": "Islamabad Capital Territory",
"lat": 33.6644,
"lon": 73.05,
"notes": "Converted from 33°39'52\"N 73°03'00\"E."
},
{
"name": "Multan Dry Port (Other)",
"cat": "Dry Port",
"sub": "Other",
"district": "Multan",
"province": "Punjab",
"lat": 30.0908,
"lon": 71.3531,
"notes": "Converted from 30°05'27\"N 71°21'11\"E."
},
{
"name": "Kasur Dry Port",
"cat": "Dry Port",
"sub": "Other",
"district": "Kasur",
"province": "Punjab",
"lat": 31.116,
"lon": 74.45,
"notes": "Approx district location."
},
{
"name": "Damb Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Lasbela",
"province": "Balochistan",
"lat": 25.45,
"lon": 66.583,
"notes": "Near Sonmiani (approx)."
},
{
"name": "Gadani Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Hub",
"province": "Balochistan",
"lat": 25.118,
"lon": 66.728,
"notes": "Approx location."
},
{
"name": "Godi Boat Basin",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.1244,
"lon": 62.3114,
"notes": "Converted from 25°07'28\"N 62°18'41\"E."
},
{
"name": "Gwadar Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.115,
"lon": 62.336,
"notes": "Approx location."
},
{
"name": "Jiwani Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.05,
"lon": 61.745,
"notes": "Approx location."
},
{
"name": "Karachi Fish Harbour",
"cat": "Fish Harbour",
"sub": "Sindh Fisheries Dept",
"district": "Keamari",
"province": "Sindh",
"lat": 24.849,
"lon": 66.976,
"notes": "Located inside Karachi Harbour (approx)."
},
{
"name": "Korangi Fish Harbour",
"cat": "Fish Harbour",
"sub": "Sindh Fisheries Dept",
"district": "Korangi Creek Cantonment",
"province": "Sindh",
"lat": 24.792,
"lon": 67.145,
"notes": "Approx location."
},
{
"name": "Keti Bandar Fish Harbour",
"cat": "Fish Harbour",
"sub": "Sindh Fisheries Dept",
"district": "Thatta",
"province": "Sindh",
"lat": 24.144,
"lon": 67.45,
"notes": "Approx location."
},
{
"name": "Ormara Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.21,
"lon": 64.635,
"notes": "Approx location."
},
{
"name": "Pasni Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.263,
"lon": 63.475,
"notes": "Approx location."
},
{
"name": "Pishukan Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.115,
"lon": 62.1,
"notes": "Approx location."
},
{
"name": "Surbandar Fish Harbour",
"cat": "Fish Harbour",
"sub": "Balochistan Fisheries Dept",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.2281,
"lon": 62.4664,
"notes": "Converted from 25°13'41\"N 62°27'59\"E."
},
{
"name": "Hub Power Company Coal Jetty",
"cat": "Miscellaneous Facility",
"sub": "Hub Power Company",
"district": "Hub",
"province": "Balochistan",
"lat": 24.9153,
"lon": 66.6728,
"notes": "Coal import jetty adjacent to power plant. Converted from 24°54'55\"N 66°40'22\"E."
},
{
"name": "Karachi Nuclear Power Complex Harbour",
"cat": "Miscellaneous Facility",
"sub": "PAEC",
"district": "Keamari",
"province": "Sindh",
"lat": 24.8436,
"lon": 66.7814,
"notes": "Dedicated harbour for nuclear power cargo. Converted from 24°50'37\"N 66°46'53\"E."
},
{
"name": "Karachi Naval Dockyard",
"cat": "Naval Base",
"sub": "Pakistan Navy (Major)",
"district": "Keamari",
"province": "Sindh",
"lat": 24.832,
"lon": 66.972,
"notes": "Major military port inside Karachi Harbour (approx)."
},
{
"name": "Jinnah Naval Base",
"cat": "Naval Base",
"sub": "Pakistan Navy (Major)",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.195,
"lon": 64.665,
"notes": "Major military port at Ormara (approx)."
},
{
"name": "PNS Akram",
"cat": "Naval Base",
"sub": "Pakistan Navy (Minor)",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.125,
"lon": 62.325,
"notes": "Minor military port (approx)."
},
{
"name": "PNS Himalaya",
"cat": "Naval Base",
"sub": "Pakistan Navy (Minor)",
"district": "Manora Cantonment",
"province": "Sindh",
"lat": 24.796,
"lon": 66.975,
"notes": "Minor military port (approx)."
},
{
"name": "PNS Qasim",
"cat": "Naval Base",
"sub": "Pakistan Navy (Minor)",
"district": "Manora Cantonment",
"province": "Sindh",
"lat": 24.798,
"lon": 66.978,
"notes": "Minor military port (approx)."
},
{
"name": "Gadani Ship Breaking Yard",
"cat": "Shipyard",
"sub": "Commercial",
"district": "Hub",
"province": "Balochistan",
"lat": 25.075,
"lon": 66.712,
"notes": "Approx location."
},
{
"name": "Gwadar Shipyard",
"cat": "Shipyard",
"sub": "Proposed",
"district": "Gwadar",
"province": "Balochistan",
"lat": 25.13,
"lon": 62.36,
"notes": "Proposed shipyard (approx)."
},
{
"name": "Karachi Shipyard & Engineering Works",
"cat": "Shipyard",
"sub": "Ministry of Defence Production",
"district": "Keamari",
"province": "Sindh",
"lat": 24.835,
"lon": 66.97,
"notes": "Located inside Karachi Harbour (approx)."
},
{
"name": "Port of Gadani (Proposed)",
"cat": "Proposed Port",
"sub": "Federal Government",
"district": "Hub",
"province": "Balochistan",
"lat": 25.1,
"lon": 66.72,
"notes": "Currently comprises fish harbour & ship breaking yard; Aug 2019 feasibility study announced (approx)."
},
{
"name": "Port of Keti Bandar (Proposed)",
"cat": "Proposed Port",
"sub": "Sindh Government",
"district": "Thatta",
"province": "Sindh",
"lat": 24.14,
"lon": 67.445,
"notes": "Historic Indus Delta port; 2007 federal proposal stalled, revived by Sindh govt in April 2024 (approx)."
},
{
"name": "Port of Sonmiani / Aladdin Port (Proposed)",
"cat": "Proposed Port",
"sub": "Federal / Balochistan Govt",
"district": "Lasbela",
"province": "Balochistan",
"lat": 25.43,
"lon": 66.59,
"notes": "Currently has fish harbour at Damb & PMSA jetty; March 2007 \"Aladdin Port\" proposal never materialised (approx)."
}
]''')

COLORS = {
    "Seaport": "#1565c0",
    "Dry Port": "#ef6c00",
    "Fish Harbour": "#00897b",
    "Miscellaneous Facility": "#8e24aa",
    "Naval Base": "#2e7d32",
    "Shipyard": "#6d4c41",
    "Proposed Port": "#d81b60",
}

_HTML = r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
html,body{margin:0;height:100%;font:13px/1.4 -apple-system,Segoe UI,Roboto,sans-serif;color:#1b2a33}
#wrap{display:flex;height:100%}
#side{width:310px;min-width:240px;display:flex;flex-direction:column;border-right:1px solid #cfd8dc;background:#fff}
#side h3{margin:0;padding:10px 12px 4px;font-size:15px}
#q{margin:6px 12px;padding:7px 9px;border:1px solid #b0bec5;border-radius:5px;font:inherit}
#filters{padding:2px 12px 6px;border-bottom:1px solid #eceff1}
#filters label{display:flex;align-items:center;gap:6px;padding:1px 0;cursor:pointer}
.dot{width:11px;height:11px;border-radius:50%;display:inline-block;border:1px solid #fff;box-shadow:0 0 0 1px #90a4ae}
#cnt{padding:4px 12px;color:#607d8b;font-size:12px}
#list{overflow:auto;flex:1}
.item{padding:6px 12px;border-bottom:1px solid #f1f3f4;cursor:pointer}
.item:hover{background:#eef5fb}
.item small{color:#607d8b;display:block}
#map{flex:1;min-width:0}
.pop h4{margin:0 0 4px;font-size:14px}
.pop table{border-collapse:collapse}
.pop td{padding:1px 8px 1px 0;vertical-align:top}
.pop td:first-child{color:#607d8b;white-space:nowrap}
.apx{margin-top:5px;padding:4px 6px;background:#fff8e1;border-left:3px solid #ffb300;font-size:12px}
.legend{background:#fff;padding:8px 10px;border-radius:6px;box-shadow:0 1px 5px rgba(0,0,0,.3);font-size:12px}
.legend b{display:block;margin-bottom:3px}
@media(max-width:700px){#wrap{flex-direction:column}#side{width:auto;height:40%;border-right:0}}
</style></head><body><div id="wrap">
<div id="side"><h3>Pakistan Ports &amp; Port Facilities</h3>
<input id="q" type="search" placeholder="Search name, district or province">
<div id="filters"></div><div id="cnt"></div><div id="list"></div></div>
<div id="map"></div></div>
<script>
var DATA=__DATA__, COL=__COL__;
var map=L.map('map',{zoomControl:true}).setView([29.5,68.5],5);
var pos=L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png',{attribution:'&copy; OpenStreetMap contributors &copy; CARTO',maxZoom:19}).addTo(map);
var osm=L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{attribution:'&copy; OpenStreetMap contributors',maxZoom:19});
L.control.layers({'CartoDB Positron':pos,'OpenStreetMap':osm},null,{position:'topright'}).addTo(map);
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var on={}; Object.keys(COL).forEach(function(k){on[k]=true});
DATA.forEach(function(d,i){
  d.i=i; d.apx=/approx/i.test(d.notes);
  d.m=L.circleMarker([d.lat,d.lon],{radius:8,color:'#fff',weight:1.5,fillColor:COL[d.cat]||'#555',fillOpacity:.95});
  d.m.bindPopup('<div class="pop"><h4>'+esc(d.name)+'</h4><table>'+
   '<tr><td>Category</td><td>'+esc(d.cat)+'</td></tr>'+
   '<tr><td>Operator</td><td>'+esc(d.sub)+'</td></tr>'+
   '<tr><td>Location</td><td>'+esc(d.district)+', '+esc(d.province)+'</td></tr>'+
   '<tr><td>Coordinates</td><td>'+d.lat.toFixed(4)+', '+d.lon.toFixed(4)+'</td></tr>'+
   '<tr><td>Notes</td><td>'+esc(d.notes)+'</td></tr></table>'+
   (d.apx?'<div class="apx">The pin shows the approximate facility / town location.</div>':'')+'</div>',{maxWidth:320});
});
var fdiv=document.getElementById('filters');
Object.keys(COL).forEach(function(k){
  var n=DATA.filter(function(d){return d.cat===k}).length;
  var l=document.createElement('label');
  l.innerHTML='<input type="checkbox" checked data-c="'+esc(k)+'"><span class="dot" style="background:'+COL[k]+'"></span>'+esc(k)+' ('+n+')';
  fdiv.appendChild(l);
});
fdiv.addEventListener('change',function(e){on[e.target.getAttribute('data-c')]=e.target.checked;refresh()});
var lg=L.control({position:'bottomright'});
lg.onAdd=function(){var d=L.DomUtil.create('div','legend');d.id='lg';
 d.innerHTML='<b>Legend</b>'+Object.keys(COL).map(function(k){return '<div><span class="dot" style="background:'+COL[k]+'"></span> '+esc(k)+'</div>'}).join('');return d};
lg.addTo(map);
var LegendToggle=L.control({position:'topleft'});
LegendToggle.onAdd=function(){var b=L.DomUtil.create('button');b.textContent='Legend on/off';b.style.cssText='padding:5px 8px;cursor:pointer;background:#fff;border:1px solid #888;border-radius:4px';
 L.DomEvent.disableClickPropagation(b);b.onclick=function(){var g=document.getElementById('lg');g.style.display=g.style.display==='none'?'':'none'};return b};
LegendToggle.addTo(map);
function refresh(){
  var q=document.getElementById('q').value.trim().toLowerCase(), html='', n=0;
  DATA.forEach(function(d){
    var ok=on[d.cat]&&(!q||(d.name+' '+d.district+' '+d.province).toLowerCase().indexOf(q)>=0);
    if(ok){d.m.addTo(map);n++;
      html+='<div class="item" data-i="'+d.i+'"><span class="dot" style="background:'+COL[d.cat]+'"></span> <b>'+esc(d.name)+'</b><small>'+esc(d.cat)+' &middot; '+esc(d.district)+', '+esc(d.province)+'</small></div>';}
    else map.removeLayer(d.m);
  });
  document.getElementById('list').innerHTML=html;
  document.getElementById('cnt').textContent=n+' of '+DATA.length+' shown';
}
document.getElementById('q').addEventListener('input',refresh);
document.getElementById('list').addEventListener('click',function(e){
  var it=e.target.closest('.item'); if(!it)return; var d=DATA[+it.getAttribute('data-i')];
  map.flyTo([d.lat,d.lon],11,{duration:1.2}); setTimeout(function(){d.m.openPopup()},1250);
});
refresh();
map.fitBounds(DATA.map(function(d){return [d.lat,d.lon]}),{padding:[30,30]});
</script></body></html>'''


def build_html() -> str:
    return _HTML.replace("__DATA__", json.dumps(PORTS, ensure_ascii=False)).replace("__COL__", json.dumps(COLORS))


def dataframe() -> pd.DataFrame:
    df = pd.DataFrame(PORTS).rename(columns={"name": "Name", "cat": "Category", "sub": "Operator / Subcategory",
                                              "district": "District", "province": "Province", "lat": "Latitude",
                                              "lon": "Longitude", "notes": "Notes"})
    df["Pin"] = df["Notes"].str.contains("approx", case=False).map({True: "Approximate", False: "As supplied"})
    return df


def render():
    st.title("⚓ Pakistan Ports & Port Facilities")
    st.caption(NOTE)
    html = build_html()
    df = dataframe()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Facilities", len(df))
    c2.metric("Seaports", int((df["Category"] == "Seaport").sum()))
    c3.metric("Dry ports", int((df["Category"] == "Dry Port").sum()))
    c4.metric("Fish harbours", int((df["Category"] == "Fish Harbour").sum()))
    components.html(html, height=700, scrolling=False)
    st.caption("Click a marker or a name in the list for details. Switch the base map (CartoDB Positron / "
               "OpenStreetMap) with the layer control at the top right. Needs an internet connection for tiles.")
    st.download_button("Download this map as a standalone HTML file", html.encode("utf-8"),
                       file_name="pakistan_ports_map.html", mime="text/html", key="ports_dl")
    st.subheader("All facilities (table)")
    try:
        import interactive_kit as kit
        kit.explore(df, key="kit_ports")
    except Exception:
        st.dataframe(df, use_container_width=True, hide_index=True)
