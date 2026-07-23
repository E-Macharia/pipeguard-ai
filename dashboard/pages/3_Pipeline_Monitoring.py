import streamlit as st
import requests
import pandas as pd
import os
from components.charts import plot_pressure_trends, plot_temperature_profile
from components.tables import display_raw_telemetry

st.set_page_config(page_title="Pipeline Monitoring", page_icon="📈", layout="wide")

st.title("📈 Pipeline Health Monitoring")
st.markdown("Real-time pressure and temperature diagnostics to monitor pipeline structural integrity.")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

try:
    # Fetch data
    pipeline_resp = requests.get(f"{backend_url}/pipeline/", timeout=5)
    if pipeline_resp.status_code == 200:
        readings = pipeline_resp.json()
        df = pd.DataFrame(readings)
        
        if not df.empty:
            # Filters
            pipeline_ids = sorted(df["pipeline_id"].unique())
            selected_pipeline = st.sidebar.selectbox("Filter by Pipeline ID", ["All Network"] + pipeline_ids)
            
            filtered_df = df
            if selected_pipeline != "All Network":
                filtered_df = df[df["pipeline_id"] == selected_pipeline]
                
            # Render pressure trend chart
            st.plotly_chart(plot_pressure_trends(filtered_df), use_container_width=True)
            
            st.markdown("---")
            
            col1, col2 = st.columns([1, 1])
            with col1:
                st.plotly_chart(plot_temperature_profile(filtered_df), use_container_width=True)
                st.info("💡 **Operator Guide**: Extreme temperature variance can alter fuel density. Our algorithm automatically factors this in to prevent false leak alarms.")
            with col2:
                st.markdown("### 📋 Telemetry Records Log")
                st.markdown("Underlying raw logs are filtered and validated by the ETL pipeline.")
                with st.expander("Click to view raw logs data table"):
                    display_raw_telemetry(filtered_df, limit=10)
        else:
            st.warning("No pipeline sensor readings found. Ensure telemetry is populated.")
    else:
        st.error(f"Error fetching data: HTTP {pipeline_resp.status_code}")
except Exception as e:
    st.error("Unreachable backend server.")
    st.exception(e)
