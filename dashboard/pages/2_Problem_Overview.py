import streamlit as st

st.set_page_config(page_title="Problem Overview", page_icon="❓", layout="wide")

st.title("❓ Operational Context & Problem Definition")
st.markdown("### Minimizing Product Loss & Protecting Pipeline Assets")

st.markdown("""
Pipelines are the most efficient method for transporting petroleum products (like Petrol, Diesel, and Jet Fuel) from storage terminals to distribution hubs. However, operators face continuous challenges with **product shrinkage** (loss of product along the route).

---

### The Business Challenge: Unmitigated Product Loss
Every liter of product lost along the pipeline represents:
* **Direct Revenue Loss**: Millions of shillings/dollars lost due to unaccounted product.
* **Environmental Liability**: Leaks contaminate soil and water sources, leading to cleanup costs and legal fines.
* **Security Threats**: Organized illegal tapping and siphoning pose severe security and fire risks.

Traditional detection methods rely on **monthly manual inventory reconciliations**, meaning a leak could run undetected for several weeks before being identified.

---

### The Technical Challenge: Noisy Instrumentation
Why is detecting leaks hard?
* **Sensor Fluctuations**: Flow meters expand and contract with hot and cold weather, leading to small volume discrepancies even when there is no physical leak.
* **Network Dropouts**: Telemetry signals sometimes drop out, creating missing records.
""")

with st.container(border=True):
    st.markdown("#### 🛡️ How PipeGuard AI Protects Operations")
    st.markdown("""
    PipeGuard AI acts as an **automated, real-time quality filter**:
    
    1. **Data Cleaning & Completion**: Automatically flags duplication and handles signal dropouts to maintain a continuous data feed.
    2. **Smart Anomaly Filtering**: Separates normal environmental fluctuations from sudden, physical leakage events.
    3. **Immediate Notification**: Reduces detection latency from **days to minutes**, allowing operators to isolate damaged sections and close automated emergency valves instantly.
    """)
