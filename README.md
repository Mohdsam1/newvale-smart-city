# Newvale Smart City Cloud Infrastructure

Assignment 8 | IHC Cloud Development

Educational smart-city simulation integrating synthetic traffic, healthcare, energy and waste data, a random-forest traffic congestion classifier, and a Streamlit dashboard.

## Run locally

```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
streamlit run dashboard.py
```

## Project files
- `generate_data.py`: reproducible CSV datasets for four sectors
- `train_model.py`: chronological 80/20 split, ML model and metrics
- `dashboard.py`: interactive visual monitoring
- `architecture.md`: Mermaid cloud blueprint
- `security-cost.md`: IAM, encryption, optimization and illustrative budget
- `report.md`: requirements, implementation, limitations and deployment plan

**Scope:** GCP is an architecture proposal, not a live deployment. All data is synthetic; metrics are produced only when the scripts are executed. No real clinical decisions should rely on the simulation.
