import streamlit as st
import requests
import pandas as pd
import os
import plotly.express as px
from components.tables import display_shrinkage_alerts

st.set_page_config(page_title="Shrinkage Detection", page_icon="🚨", layout="wide")

st.title("🚨 Active Leakage Alerts")
st.markdown("Automated comparison between entry and exit flow meters to isolate active loss incidents.")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

try:
    shrinkage_resp = requests.get(f"{backend_url}/shrinkage/", timeout=5)
    
    if shrinkage_resp.status_code == 200:
        data = shrinkage_resp.json()
        events = data.get("events", [])
        df = pd.DataFrame(events)
        
        if not df.empty:
            leaks = df[df["status"] == "Leak"].copy()
            
            # Show summary count
            st.metric("Confirmed Active Leaks", len(leaks), delta="Requires immediate inspection", delta_color="inverse")
            st.markdown("---")
            
            if not leaks.empty:
                col_chart, col_alert = st.columns([3, 2])
                
                with col_chart:
                    leaks["flow_difference"] = leaks["flow_in"] - leaks["flow_out"]
                    
                    fig = px.scatter(
                        leaks,
                        x="flow_in",
                        y="flow_difference",
                        color="pipeline_id",
                        size="product_loss",
                        hover_data=["location", "pressure"],
                        title="Leak Discrepancy Scale: Flow In vs Loss Volume",
                        labels={"flow_in": "Flow Entry (m³/h)", "flow_difference": "Unaccounted Loss (m³/h)", "pipeline_id": "Pipeline ID"},
                        template="plotly_dark"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    st.info("💡 **Chart Guide**: Larger circles represent larger leak volumes. A high 'unaccounted loss' value combined with low line pressure is a strong indicator of a structural rupture.")
                
                with col_alert:
                    st.markdown("### ⚠️ Active Alert Incident List")
                    display_shrinkage_alerts(df)
            else:
                st.success("✅ Clean Bill of Health: No leakage events detected across the network.")
        else:
            st.info("No telemetry logs found. Start the system data generation first.")
    else:
        st.error("Error communicating with backend APIs.")
except Exception as e:
    st.error("Unreachable backend server.")
    st.exception(e)
