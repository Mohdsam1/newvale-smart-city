# Security, optimization and illustrative costing

## Security
- IAM: separate service accounts for ingestion, analytics and dashboard; least privilege, no long-lived embedded credentials.
- Encrypt data in transit with TLS and at rest using cloud-managed keys or Cloud KMS.
- Protect endpoints with authentication, rate limiting, Cloud Armor and input validation.
- Use pseudonymous IDs for healthcare demo; real patient information requires privacy impact assessment, lawful basis, access logging and applicable local compliance review.
- Centralized audit logs, monitoring alerts, vulnerability scanning, secret management and incident response playbooks.
- Private network paths where supported, restricted egress, backups and recovery drills.

## Optimization
- Cloud Run autoscaling and concurrency limits, bounded max instances and budget alerts.
- Cache aggregated dashboard queries with short TTL; partition and cluster BigQuery tables by timestamp/device.
- Lifecycle rules to move cold sensor archives to lower-cost storage.
- Load balancing, retry with backoff, dead-letter queues and idempotent processing.

## Example monthly estimate (USD, illustrative assumptions, NOT a provider quote)
| Component | Assumed monthly amount |
|---|---:|
| Cloud Run compute | $25 |
| Pub/Sub ingestion | $10 |
| Cloud Storage | $8 |
| BigQuery storage and queries | $20 |
| Logging and monitoring | $12 |
| Load balancing / network | $25 |
| ML batch jobs | $20 |
| **Illustrative total** | **$120** |

These are planning placeholders, not calculated GCP prices. Actual cost depends on region, request counts, bytes, network egress, retention, ML usage and free-tier eligibility. Recalculate with the official GCP pricing calculator before deployment.
