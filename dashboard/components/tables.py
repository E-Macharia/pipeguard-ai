import streamlit as st
import pandas as pd

def display_raw_telemetry(df: pd.DataFrame, limit: int = 15):
    """
    Displays a styled table of raw pipeline sensor data.
    """
    st.markdown(f"#### 📋 Recent Telemetry Data (Showing last {limit} readings)")
    
    # Format and present columns nicely
    df_display = df.head(limit).copy()
    if "timestamp" in df_display.columns:
        df_display["timestamp"] = pd.to_datetime(df_display["timestamp"]).dt.strftime("%Y-%m-%d %H:%M")
        
    st.dataframe(
        df_display,
        column_config={
            "pipeline_id": "Pipeline ID",
            "location": "Location",
            "product_type": "Product",
            "flow_in": st.column_config.NumberColumn("Flow In (m³/h)", format="%.2f"),
            "flow_out": st.column_config.NumberColumn("Flow Out (m³/h)", format="%.2f"),
            "pressure": st.column_config.NumberColumn("Pressure (PSI)", format="%.2f"),
            "temperature": st.column_config.NumberColumn("Temp (°C)", format="%.2f"),
            "product_loss": st.column_config.NumberColumn("Loss (m³)", format="%.2f"),
            "status": "Status"
        },
        use_container_width=True,
        hide_index=True
    )

def display_shrinkage_alerts(df: pd.DataFrame):
    """
    Displays a table containing warning alerts for pipelines with detected leaks.
    """
    leaks = df[df["status"] == "Leak"].copy()
    
    if leaks.empty:
        st.success("✅ No active pipeline leakage events detected!")
        return

    st.markdown(f"#### ⚠️ Active Leakage Alerts ({len(leaks)} events detected)")
    
    if "timestamp" in leaks.columns:
        leaks["timestamp"] = pd.to_datetime(leaks["timestamp"]).dt.strftime("%Y-%m-%d %H:%M")
        
    # Sort by timestamp descending if exists
    if "timestamp" in leaks.columns:
        leaks = leaks.sort_values("timestamp", ascending=False)
        
    st.dataframe(
        leaks,
        column_config={
            "timestamp": "Time Detected",
            "pipeline_id": "Pipeline",
            "location": "Location",
            "flow_in": st.column_config.NumberColumn("Flow In (m³/h)", format="%.2f"),
            "flow_out": st.column_config.NumberColumn("Flow Out (m³/h)", format="%.2f"),
            "pressure": st.column_config.NumberColumn("Pressure (PSI)", format="%.2f"),
            "product_loss": st.column_config.NumberColumn("Loss Volume (m³)", format="%.2f"),
            "status": "Alert Status"
        },
        use_container_width=True,
        hide_index=True
    )
