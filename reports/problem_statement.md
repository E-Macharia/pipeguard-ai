# Hackathon Problem Statement - Domain A: Pipeline Integrity & Product Loss

## Problem Statement: Pipeline Shrinkage Detection

Petroleum pipeline operations are vulnerable to product loss (shrinkage) during transportation. Identifying and resolving these losses is critical for operational efficiency, safety, and environmental protection.

## Objectives
1. **Automate Telemetry Ingestion**: Build a pipeline to extract raw telemetry values.
2. **Determine Anomalous Flow**: Establish the difference between flow meter entry and exit readings to isolate leaks.
3. **Calculate Product Loss**: Quantify physical loss volume and identify corresponding sensor states.
4. **Interactive Dashboard**: Enable real-time operational views, trend analysis, and business impact estimation.

## Stage 1 Deliverables
* Reliable Python ETL scripts.
* PostgreSQL database for structured telemetry history.
* FastAPI backend routing queries to PostgreSQL.
* Streamlit visualization control dashboard.
