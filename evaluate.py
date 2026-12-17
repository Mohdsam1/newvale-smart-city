"""Run after train_model.py using locally generated synthetic inputs."""
from pathlib import Path
import pandas as pd, numpy as np, json,math
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
frames=[pd.read_csv('data/'+name+'.csv',index_col='timestamp',parse_dates=True) for name in ['traffic','healthcare','energy','waste']]
for f in frames:
 assert f.index.is_unique and f.index.equals(pd.date_range('2026-01-01',periods=720,freq='h')) and not f.isna().any().any()
d=pd.concat(frames,axis=1)
assert d.traffic_density.between(0,100).all() and d.fill_pct.between(0,100).all() and d.oxygen_saturation_pct.between(0,100).all()
# The public dashboard gets daily aggregates only.
daily=d.resample('D').agg({'traffic_density':'mean','pollution_aqi':'mean','energy_kwh':'sum','fill_pct':lambda x:int((x>80).sum()),'patient_id':'count'}).rename(columns={'fill_pct':'high_fill_readings','patient_id':'monitor_samples'}).round(2)
daily.to_csv('models/daily.csv')
# Target hour is known in advance. Only past readings may be used.
for lag in (1,24):d['prior'+str(lag)]=d.traffic_density.shift(lag)
a,b=d.iloc[24:576],d.iloc[576:].copy()
features=['hour','rush_hour','prior1','prior24']
model=RandomForestRegressor(n_estimators=100,min_samples_leaf=8,random_state=42).fit(a[features],a.traffic_density)
b['forecast']=model.predict(b[features]).round(2)
b[['traffic_density','forecast','prior24']].to_csv('models/forecast.csv')
for col in ['forecast','prior24']:
 print(col,'MAE (percentage points)',round(mean_absolute_error(b.traffic_density,b[col]),2))
print('Rows',len(d),'training',len(a),'testing',len(b))
# Each one-minute window assumes immediate scale-out and balanced requests.
out=[]
for rate in [50,150,320,750,900,400,180,40]:
 n=min(10,max(1,math.ceil(rate/100)))
 loads=np.bincount(np.arange(rate)%n)
 assert sum(loads)==rate and max(loads)<=100
 out.append([rate,n,max(loads),max(0,rate-200)])
pd.DataFrame(out,columns=['events','workers','max_load','excess_over_two_workers']).to_csv('models/scaling.csv',index=False)
print('Worker minutes',sum(x[1] for x in out),'fixed 10 workers',80)
cache={};hits=0
for t in range(60):
 for _ in range(4):
  key=t//15
  if key in cache:hits+=1
  else:cache[key]=daily.iloc[-1].to_dict()
print('Cache hits',hits,'of 240 requests')
template=Path('dashboard.template').read_text()
Path('Newvale_Dashboard.html').write_text(template.replace('DAILY_DATA',daily.values.tolist().__repr__()).replace('PRED_DATA',b[['traffic_density','forecast']].values.tolist().__repr__()))
