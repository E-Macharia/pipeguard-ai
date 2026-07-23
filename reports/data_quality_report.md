# PipeGuard AI - Data Quality Framework Report

This report outlines the data quality requirements and validations enforced during Stage 1 of the ETL ingestion.

## Data Quality Checks & Enforcements

| Check Category | Description | Enforcement Rule | Remediation |
|---|---|---|---|
| **Integrity** | Duplicated sensor readings | Primary keys must be unique | Drop duplicates |
| **Completeness** | Missing fields (NaNs / Nulls) | Timestamps, IDs and Flow rates must exist | Forward-fill (`ffill`) missing values |
| **Business Logic** | Negative flow values | `flow_in` and `flow_out` must be positive | Filter out records with flow <= 0 |
| **Sensor Safety** | Pressure bounds | Pressure should stay between `0` and `150` PSI | Flag anomaly and report boundary violation |

## Pandera Validation Schema

We use **Pandera** to define validation constraints programmatically:
* `timestamp`: Date/Time matching telemetry timestamps.
* `flow_in`: Float > 0.
* `flow_out`: Float >= 0.
* `pressure`: Float (0 to 120 PSI).
* `temperature`: Float (20 to 50 °C).
* `status`: String matching `["Normal", "Leak"]`.
