"""Streamlit monitoring dashboard for synthetic Newvale data."""
from pathlib import Path
import json
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Newvale Smart City",layout="wide")
st.title("🏙️ Newvale Smart City Control Center")
st.caption("Educational simulation: all sensor records are synthetic, not live city telemetry.")
paths = {k:Path("data")/f"{k}.csv" for k in ("traffic","healthcare","energy","waste")}
if not all(p.exists() for p in paths.values()):
    st.error("Run python generate_data.py first.")
    st.stop()
data = {k:pd.read_csv(p,parse_dates=["timestamp"]) for k,p in paths.items()}
traffic,health,energy,waste = (data[k] for k in paths)
a,b,c,d = st.columns(4)
a.metric("Average traffic density",f"{traffic.traffic_density.mean():.1f}%")
b.metric("Average pollution AQI",f"{traffic.pollution_aqi.mean():.0f}")
c.metric("Total energy",f"{energy.energy_kwh.sum():,.0f} kWh")
d.metric("Waste bins above 80%",int((waste.fill_pct>80).sum()))
tab1,tab2,tab3,tab4 = st.tabs(["Traffic & air","Healthcare","Energy","Waste"])
with tab1:
    st.line_chart(traffic.set_index("timestamp")[["traffic_density","pollution_aqi"]])
    st.write("Congestion events:",int(traffic.congested.sum()))
with tab2:
    st.line_chart(health.set_index("timestamp")[["heart_rate_bpm","oxygen_saturation_pct"]])
with tab3:
    st.line_chart(energy.set_index("timestamp")["energy_kwh"])
with tab4:
    st.line_chart(waste.set_index("timestamp")["fill_pct"])
metrics = Path("models/metrics.json")
if metrics.exists():
    st.subheader("Traffic model: held-out test metrics")
    st.json(json.loads(metrics.read_text()))
else:
    st.info("Run python train_model.py to display model evaluation.")
st.warning("Demo only. Healthcare alerts and risk scores are not for clinical decisions.")
