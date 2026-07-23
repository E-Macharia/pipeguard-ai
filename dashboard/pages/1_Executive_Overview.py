import streamlit as st
import requests
import pandas as pd
import os
from components.cards import render_metric
from components.charts import plot_shrinkage_by_location, plot_flow_comparison

st.set_page_config(page_title="Executive Overview", page_icon="📊", layout="wide")

st.title("📊 Executive Overview")
st.markdown("High-level performance and financial summary of the pipeline transport network.")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

# Fetch overall metrics
try:
    metrics_resp = requests.get(f"{backend_url}/metrics/", timeout=5)
    pipeline_resp = requests.get(f"{backend_url}/pipeline/", timeout=5)
    
    if metrics_resp.status_code == 200 and pipeline_resp.status_code == 200:
        metrics = metrics_resp.json()
        readings = pipeline_resp.json()
        df = pd.DataFrame(readings)
        
        # Financial assumption
        cost_per_liter = 1.20  # USD per Liter
        total_loss_liters = metrics.get('total_product_loss', 0.0)
        total_financial_loss = total_loss_liters * cost_per_liter
        
        # Display KPI cards
        col1, col2, col3 = st.columns(3)
        with col1:
            render_metric("Operational Logs Checked", f"{metrics.get('total_records', 0):,}", icon="📥")
        with col2:
            render_metric("Average System Pressure", f"{metrics.get('average_pressure', 0.0):.1f} PSI", icon="💨")
        with col3:
            render_metric(
                "Estimated Loss Value", 
                f"${total_financial_loss:,.2f}", 
                delta=f"{metrics.get('shrinkage_events', 0)} leakage occurrences", 
                delta_color="inverse", 
                icon="💸"
            )
            
        if not df.empty:
            st.markdown("---")
            st.subheader("📍 Geospatial & Flow Imbalance Analysis")
            
            col_chart1, col_chart2 = st.columns(2)
            with col_chart1:
                st.plotly_chart(plot_shrinkage_by_location(df), use_container_width=True)
                st.info("💡 **Takeaway**: This chart highlights which geographical locations are experiencing the highest volume of product loss. Use this to prioritize deployment of security and maintenance crews.")
            with col_chart2:
                st.plotly_chart(plot_flow_comparison(df), use_container_width=True)
                st.info("💡 **Takeaway**: Significant gaps between 'flow_in' and 'flow_out' indicate physical leaks. Balanced bars suggest normal operation with minimal loss.")
        else:
            st.info("No pipeline records available to display charts. Initialize data first.")
    else:
        st.error("Error communicating with backend APIs.")
except Exception as e:
    st.error("Backend server is unreachable.")
    st.exception(e)
