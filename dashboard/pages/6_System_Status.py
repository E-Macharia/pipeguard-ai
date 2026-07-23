import streamlit as st
import requests
import os
import subprocess
import time

st.set_page_config(page_title="Operational Controls", page_icon="⚙️", layout="wide")

st.title("⚙️ Operational Controls & Diagnostics")
st.markdown("Technical sync diagnostic indicators and manual execution buttons.")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔍 Live Network Diagnostics")
    
    # 1. API Status
    try:
        t0 = time.time()
        api_resp = requests.get(f"{backend_url}/", timeout=3)
        latency = (time.time() - t0) * 1000
        if api_resp.status_code == 200:
            st.success(f"FastAPI Web Service: ONLINE (Ping: {latency:.1f}ms)")
        else:
            st.warning(f"FastAPI Web Service: Degraded response (HTTP {api_resp.status_code})")
    except Exception:
        st.error("FastAPI Web Service: OFFLINE")
        
    # 2. Database Status
    try:
        db_resp = requests.get(f"{backend_url}/metrics/", timeout=3)
        if db_resp.status_code == 200:
            st.success("PostgreSQL Database: SYNCED & WRITING")
        else:
            st.warning("PostgreSQL Database: Read latency detected")
    except Exception:
        st.error("PostgreSQL Database: CONNECTION DOWN")

with col2:
    st.markdown("### ⚡ Manual Data Synchronization")
    st.markdown("Use these controls to refresh the dataset or trigger the ETL parsing engine.")
    
    # Trigger Data Generation
    if st.button("🔄 Generate Fresh Telemetry Logs", use_container_width=True):
        with st.spinner("Simulating pipeline telemetry..."):
            res = subprocess.run(
                ["python", "src/data_generation/generate_pipeline_data.py"],
                capture_output=True,
                text=True
            )
            if res.returncode == 0:
                st.success("✅ Telemetry logs successfully updated on storage disk!")
                with st.expander("Show detailed execution log"):
                    st.code(res.stdout)
            else:
                st.error("❌ Telemetry generation alert.")
                st.code(res.stderr)
                
    # Trigger ETL Pipeline
    if st.button("⚡ Run ETL Quality Parsing", use_container_width=True):
        with st.spinner("Ingesting, cleaning, and validating records..."):
            res = subprocess.run(
                ["python", "src/main.py"],
                capture_output=True,
                text=True
            )
            if res.returncode == 0:
                st.success("✅ Ingestion complete: Telemetry data validated and loaded into database successfully!")
                with st.expander("Show detailed execution log"):
                    st.code(res.stdout)
            else:
                st.error("❌ Ingestion pipeline execution failure.")
                st.code(res.stderr)
