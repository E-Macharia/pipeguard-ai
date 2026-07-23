import streamlit as st

def render_metric(title, value, delta=None, delta_color="normal", icon="📈 📊"):
    """
    Renders a standard Streamlit metric with custom containers and emoji icons
    for a structured, modern layout.
    """
    with st.container(border=True):
        st.markdown(f"### {icon} {title}")
        st.metric(label="", value=value, delta=delta, delta_color=delta_color)
