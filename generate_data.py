"""Generate reproducible synthetic smart-city sensor datasets."""
from pathlib import Path
import numpy as np
import pandas as pd

OUT = Path("data")
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(42)
times = pd.date_range("2026-01-01", periods=24*30, freq="h")
n = len(times)
hour = times.hour.to_numpy()
rush = np.isin(hour, [7,8,9,17,18,19]).astype(int)
traffic = np.clip(25 + 35*rush + rng.normal(0,10,n),0,100)
pollution = np.clip(35 + 0.6*traffic + rng.normal(0,8,n),0,200)
pd.DataFrame({"timestamp":times,"hour":hour,"rush_hour":rush,"traffic_density":traffic.round(2),"pollution_aqi":pollution.round(2),"congested":(traffic>=60).astype(int)}).to_csv(OUT/"traffic.csv",index=False)
pd.DataFrame({"timestamp":times,"patient_id":[f"anon-{i%80:03d}" for i in range(n)],"heart_rate_bpm":rng.integers(55,115,n),"oxygen_saturation_pct":rng.integers(92,100,n)}).to_csv(OUT/"healthcare.csv",index=False)
pd.DataFrame({"timestamp":times,"energy_kwh":np.clip(180+60*np.isin(hour,[18,19,20])+rng.normal(0,20,n),0,None).round(2)}).to_csv(OUT/"energy.csv",index=False)
pd.DataFrame({"timestamp":times,"bin_id":[f"bin-{i%30:02d}" for i in range(n)],"fill_pct":rng.integers(5,101,n)}).to_csv(OUT/"waste.csv",index=False)
print("Created four synthetic CSV datasets in data/")
