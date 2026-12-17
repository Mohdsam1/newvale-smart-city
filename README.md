# Newvale Smart City Cloud Infrastructure

Assignment 8 | IHC Cloud Development

Educational smart-city simulation integrating synthetic traffic, healthcare, energy and waste data, a random-forest traffic congestion classifier, and a Streamlit dashboard.

## Run locally

```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
python evaluate.py
streamlit run dashboard.py
```

## Project files
- `generate_data.py`: reproducible CSV datasets for four sectors
- `train_model.py`: chronological 80/20 split, ML model and metrics
- `dashboard.py`: interactive visual monitoring
- `architecture.md`: Mermaid cloud blueprint
- `security-cost.md`: IAM, encryption, optimization and illustrative budget
- `report.md`: requirements, implementation, limitations and deployment plan

**Scope:** GCP is an architecture proposal, not a live deployment. All data is synthetic; the results below come from a local replay. No real clinical decisions should rely on the simulation.

## Reproduced results
Download Newvale_Dashboard.html and open it in a browser for a self-contained replay. Use the slider to select a day. The lower plot covers the full holdout. See blueprint.dot for the editable cloud diagram.

The classifier correctly identified 13 of 17 congested hours, with 9 false alarms. The separate one-hour forecast averaged 8.87 percentage points of absolute error against 10.94 for the day-earlier baseline. Both use the final six days of January 2026. The workload simulation used 31 worker-minutes against 80 with ten always-on workers. All data is synthetic.
