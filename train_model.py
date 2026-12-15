"""Train a traffic classifier with chronological holdout evaluation."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

df = pd.read_csv("data/traffic.csv")
features = ["hour","rush_hour","pollution_aqi"]
cut = int(len(df)*0.8)
X_train, X_test = df[features].iloc[:cut],df[features].iloc[cut:]
y_train, y_test = df["congested"].iloc[:cut],df["congested"].iloc[cut:]
model = RandomForestClassifier(n_estimators=100,max_depth=6,random_state=42)
model.fit(X_train,y_train)
pred = model.predict(X_test)
metrics = {"accuracy":float(accuracy_score(y_test,pred)),"precision":float(precision_score(y_test,pred,zero_division=0)),"recall":float(recall_score(y_test,pred,zero_division=0)),"f1":float(f1_score(y_test,pred,zero_division=0)),"test_rows":len(y_test)}
Path("models").mkdir(exist_ok=True)
joblib.dump(model,"models/traffic_model.joblib")
Path("models/metrics.json").write_text(json.dumps(metrics,indent=2))
print(json.dumps(metrics,indent=2))
