import streamlit as st
import requests
import os

st.set_page_config(page_title="AI Anomaly Detection", page_icon="🤖", layout="wide")

st.title("🤖 AI Anomaly Detection Sandbox")
st.markdown("### Real-Time Pipeline Leakage Diagnostics using Machine Learning")

st.markdown("""
This module uses an **Isolation Forest** machine learning model. Unlike simple threshold limits, the model looks at the multi-dimensional relationships between **Flow In**, **Flow Out**, **Pressure**, and **Temperature** to identify structural anomalies (physical leaks) and sensor failures.
""")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

st.markdown("---")

col1, col2 = st.columns([1, 1])

# Model Training
with col1:
    st.subheader("⚙️ Model Lifecycle & Training")
    st.markdown("""
    The model trains on historical operational records stored in PostgreSQL. It learns what "normal operation" looks like (incorporating normal variations, drift, and seasonal temps).
    """)
    
    if st.button("🧠 Train/Retrain AI Model", use_container_width=True):
        with st.spinner("Retraining Isolation Forest model on historical telemetry..."):
            try:
                train_resp = requests.post(f"{backend_url}/ml/train", timeout=20)
                if train_resp.status_code == 200:
                    res = train_resp.json()
                    st.success(f"✅ {res.get('message', 'Model trained successfully!')}")
                else:
                    err_msg = train_resp.json().get('detail', 'Unknown error')
                    st.error(f"❌ Training Alert: {err_msg}")
            except Exception as e:
                st.error("❌ Could not connect to API to start model training.")
                st.exception(e)

# Simulation Sandbox
with col2:
    st.subheader("🧪 Live Simulation Sandbox")
    st.markdown("Adjust the sliders below to simulate different pipeline telemetry conditions and query the live AI model.")
    
    # Input sliders
    flow_in = st.slider("Flow Meter Entry (m³/h)", 5000, 20000, 12000, step=100)
    flow_out = st.slider("Flow Meter Exit (m³/h)", 5000, 20000, 11950, step=100)
    pressure = st.slider("Line Operating Pressure (PSI)", 10, 150, 85, step=1)
    temperature = st.slider("Operating Temperature (°C)", 15, 55, 30, step=1)
    
    # Run prediction
    payload = {
        "flow_in": float(flow_in),
        "flow_out": float(flow_out),
        "pressure": float(pressure),
        "temperature": float(temperature)
    }
    
    try:
        pred_resp = requests.post(f"{backend_url}/ml/predict", json=payload, timeout=5)
        if pred_resp.status_code == 200:
            res = pred_resp.json()
            is_anomaly = res.get("is_anomaly", False)
            risk_score = res.get("risk_score", 0.0)
            model_status = res.get("model_status", "Active")
            
            st.markdown("#### **AI Diagnostic Report**")
            
            # Gauge risk score
            if risk_score < 30.0:
                st.success(f"🟢 **LOW RISK** (Risk Score: {risk_score}%)")
                st.markdown("✅ Telemetry aligns with normal pipeline operating parameters.")
            elif risk_score < 75.0:
                st.warning(f"🟡 **ELEVATED RISK** (Risk Score: {risk_score}%)")
                st.markdown("⚠️ Mild flow imbalance or pressure drop detected. Suggesting close observation.")
            else:
                st.error(f"🔴 **HIGH RISK ALERT** (Risk Score: {risk_score}%)")
                st.markdown("🚨 **Action Required**: Critical volume loss discrepancy or pressure drop. Model flags a high probability of structural leak.")
                
            st.caption(f"Engine Mode: {model_status}")
        else:
            st.error("Error communicating with prediction service.")
    except Exception as e:
        st.error("Model prediction service is offline.")
        st.exception(e)
