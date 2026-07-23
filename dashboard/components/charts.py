import plotly.express as px
import pandas as pd

def plot_pressure_trends(df: pd.DataFrame):
    """
    Plots telemetry pressure trends over time.
    """
    fig = px.line(
        df,
        x="timestamp",
        y="pressure",
        color="pipeline_id",
        title="Pipeline Pressure Trends (PSI) over Time",
        labels={"pressure": "Pressure (PSI)", "timestamp": "Timestamp", "pipeline_id": "Pipeline ID"},
        template="plotly_dark"
    )
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    return fig

def plot_flow_comparison(df: pd.DataFrame):
    """
    Plots a comparison of Flow In vs Flow Out per pipeline.
    """
    df_grouped = df.groupby("pipeline_id")[["flow_in", "flow_out"]].mean().reset_index()
    df_melted = pd.melt(
        df_grouped,
        id_vars=["pipeline_id"],
        value_vars=["flow_in", "flow_out"],
        var_name="Flow Type",
        value_name="Flow Rate (m³/h)"
    )
    fig = px.bar(
        df_melted,
        x="pipeline_id",
        y="Flow Rate (m³/h)",
        color="Flow Type",
        barmode="group",
        title="Average Flow Rate In vs Out",
        template="plotly_dark"
    )
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    return fig

def plot_shrinkage_by_location(df: pd.DataFrame):
    """
    Plots total product loss by location.
    """
    df_grouped = df.groupby("location")["product_loss"].sum().reset_index()
    fig = px.pie(
        df_grouped,
        values="product_loss",
        names="location",
        title="Distribution of Product Loss by Location",
        hole=0.4,
        template="plotly_dark"
    )
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    return fig

def plot_temperature_profile(df: pd.DataFrame):
    """
    Plots temperature profile across pipelines.
    """
    fig = px.box(
        df,
        x="pipeline_id",
        y="temperature",
        color="pipeline_id",
        title="Temperature Variation by Pipeline",
        labels={"temperature": "Temperature (°C)", "pipeline_id": "Pipeline ID"},
        template="plotly_dark"
    )
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    return fig
