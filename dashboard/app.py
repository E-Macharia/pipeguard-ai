import streamlit as st
import requests
import os

st.set_page_config(
    page_title="PipeGuard AI - Operational Command",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ PipeGuard AI Control Center")
st.markdown("### Intelligent Loss Mitigation & Pipeline Integrity Monitoring")

st.markdown("""
Welcome to the **PipeGuard AI** operational overview portal. 

This platform serves as a real-time monitor designed to assist control room operators and executive management in detecting, quantifying, and mitigating product loss (shrinkage) across the pipeline network.

#### How It Works:
1. **Telemetry Capture**: Sensors along our pipelines continuously capture pressure, temperature, and product flow rates.
2. **AI Quality Filter**: Automated cleaning algorithms isolate physical leakage from measurement instrument inaccuracies.
3. **Loss Quantifying**: Instantly flags volume discrepancies and calculates the financial impact of active leaks.
4. **Actionable Command**: Alerts operational teams to dispatch emergency repair response crews immediately.
""")

st.markdown("---")
st.subheader("🖥️ Current System Connection Status")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

col1, col2 = st.columns(2)

with col1:
    try:
        response = requests.get(f"{backend_url}/", timeout=3)
        if response.status_code == 200:
            st.success("✅ Operational API Service: ONLINE & RESPONSIVE")
        else:
            st.error("❌ Operational API Service: Connection Alert (Invalid response)")
    except Exception:
        st.error("❌ Operational API Service: OFFLINE (Please verify docker services)")

with col2:
    try:
        response = requests.get(f"{backend_url}/metrics/", timeout=3)
        if response.status_code == 200:
            st.success("✅ Operational Database Sync: STABLE & SYNCED")
        else:
            st.error("❌ Operational Database Sync: Sync Delay detected")
    except Exception:
        st.error("❌ Operational Database Sync: OFFLINE")

st.info("💡 Navigation: Use the sidebar on the left to navigate through executive summaries, monitoring logs, and ROI analyses.")
