import streamlit as st
import requests
import pandas as pd
import os
import plotly.express as px

st.set_page_config(page_title="Impact & ROI", page_icon="💰", layout="wide")

st.title("💰 Financial Impact & ROI")
st.markdown("Quantifying the financial cost of product loss and the Return on Investment (ROI) of early automated detection.")

backend_url = os.getenv("BACKEND_URL", "http://backend:8000")

# Cost assumptions
st.sidebar.subheader("Valuation Parameters")
cost_per_liter = st.sidebar.slider("Fuel Market Price per Liter ($)", 0.50, 3.00, 1.20, step=0.05)
traditional_response_hours = st.sidebar.slider("Traditional Manual Detection Time (hrs)", 6, 72, 24, step=1)
ai_response_hours = st.sidebar.slider("AI Automated Response Time (hrs)", 0.25, 4.00, 0.50, step=0.25)

try:
    metrics_resp = requests.get(f"{backend_url}/metrics/", timeout=5)
    
    if metrics_resp.status_code == 200:
        metrics = metrics_resp.json()
        total_loss_liters = metrics.get("total_product_loss", 0.0)
        
        # Calculate financial metrics
        total_financial_loss = total_loss_liters * cost_per_liter
        
        # Savings calculation
        time_ratio = traditional_response_hours / ai_response_hours if ai_response_hours > 0 else 1
        potential_unmitigated_loss = total_loss_liters * time_ratio
        
        loss_saved_liters = potential_unmitigated_loss - total_loss_liters
        financial_saved = loss_saved_liters * cost_per_liter
        
        # Display cost comparison columns
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Actual Product Loss Cost (With AI)", f"${total_financial_loss:,.2f}", help="Cost of calculated product loss at current price settings")
        with col2:
            st.metric("Unmitigated Loss (Without AI)", f"${potential_unmitigated_loss:,.2f}", help="Estimated loss if leaks ran for traditional detection times")
        with col3:
            st.metric("Estimated Cost Savings (ROI)", f"${financial_saved:,.2f}", delta="Expenses Prevented", delta_color="normal")
            
        st.markdown("---")
        
        # Plot savings comparison
        labels = ["Actual Loss (With AI)", "Unmitigated Loss (Without AI)"]
        values = [total_financial_loss, potential_unmitigated_loss]
        df_savings = pd.DataFrame({"Scenario": labels, "Financial Cost ($)": values})
        
        fig = px.bar(
            df_savings,
            x="Scenario",
            y="Financial Cost ($)",
            color="Scenario",
            title="AI Leak Mitigation: Cost Comparison Matrix",
            color_discrete_sequence=["#EF4444", "#3B82F6"],
            template="plotly_dark"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.success(f"📈 **Value Realization**: By reducing leak response times from **{traditional_response_hours} hours** to **{ai_response_hours} hours**, PipeGuard AI has prevented up to **{loss_saved_liters:,.1f} liters** of fuel from leaking, saving **${financial_saved:,.2f}** in product value and environmental liability costs.")
    else:
        st.error("Error communicating with metrics API.")
except Exception as e:
    st.error("Unreachable backend server.")
    st.exception(e)
