# Cloud architecture blueprint

```mermaid
flowchart TD
  A[Traffic, health, energy, waste IoT devices] --> B[HTTPS / MQTT gateway]
  B --> C[Pub/Sub ingestion]
  C --> D[Cloud Run validation / processing]
  D --> E[Cloud Storage raw archive]
  D --> F[BigQuery analytics]
  F --> G[Vertex AI / Python ML]
  F --> H[Dashboard API on Cloud Run]
  G --> H
  H --> I[City council dashboard]
  J[IAM + KMS + Audit Logs + Monitoring] -. governs .-> C
  J -. governs .-> D
  J -. governs .-> F
  K[HTTPS load balancer + Cloud Armor] --> H
```

## Rationale
GCP public-cloud design uses managed ingestion, elastic stateless compute, object storage, analytical warehousing and optional managed ML. Local simulation uses CSV, pandas, scikit-learn and Streamlit. A production hybrid model may keep identifiable healthcare records in a regulated private environment while sending only approved aggregates to cloud analytics.

## Data lifecycle
Device -> authenticated ingestion -> schema validation -> quarantine invalid events -> raw object archive -> curated analytics -> model inference -> authorized dashboards. Retention and deletion policies apply at every stage.

## Nonfunctional targets (proposed, not tested)
99.9% dashboard availability, p95 ingestion under 5 seconds, encrypted transit/storage, and regional disaster recovery with documented RPO/RTO. Validate targets by load and recovery testing before production.
