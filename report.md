# Newvale Smart City: Deployment and Simulation Report

## 1. Problem and stakeholders
Newvale needs unified traffic, pollution, healthcare, energy and waste telemetry. Stakeholders: city council, transport agency, healthcare agencies, energy utility, sanitation department, security and operations teams, residents.

## 2. Functional requirements
Ingest events; validate and store time-series records; detect congestion; display trends and alerts; expose role-restricted dashboards; export reports.

## 3. Nonfunctional requirements
Scalability, availability, latency, confidentiality, integrity, auditability, retention, recovery and budget controls.

## 4. Solution
See architecture.md. Public GCP managed services support elasticity, on-demand provisioning, measured usage and resource pooling consistent with the NIST cloud model. Hybrid handling is recommended where sensitive healthcare records require separate governance.

## 5. Simulation methodology
Generate 720 hourly records per source using a fixed random seed. Datasets are entirely synthetic, including pseudonymous healthcare IDs. Train a random forest on the first 80% of traffic records and test on the last 20%, preventing random mixing of earlier and later observations. Inputs: hour, rush-hour flag, pollution AQI. Target: density >= 60%. Note that the target is generated from the same simulated period and pollution is correlated with traffic; this is a demonstration, not validated operational forecasting.

## 6. Run instructions
```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
streamlit run dashboard.py
```
Capture dashboard screenshots and the generated metrics.json for submission. Metrics must be reported from actual execution, not invented.

## 7. Deployment plan
Provision project and budgets; configure IAM/service accounts and secrets; create Pub/Sub topic and subscription; create regional storage bucket and BigQuery datasets; containerize validation API and dashboard; deploy to Cloud Run; set up Cloud Armor/load balancing, logging and alerts; verify access controls, load and failure scenarios.

## 8. Limitations
No real IoT devices, live patient records, production GCP deployment, clinical decision support, or verified availability/cost measurements. Security and cloud infrastructure are documented designs; local code is a simulation.

## 9. Innovation
Cross-domain view can correlate rush-hour congestion, air quality and energy demand to guide resource allocation. Future work: anomaly detection, predictive maintenance, routing optimization and privacy-preserving federated learning.

## 10. Deliverables mapping
Architecture: architecture.md; implementation: generate_data.py, train_model.py, dashboard.py; security/cost: security-cost.md; ML output: generated models/metrics.json; visualization: running dashboard.
