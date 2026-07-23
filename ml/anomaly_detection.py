import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_pipeline_anomalies(df: pd.DataFrame, contamination: float = 0.05) -> pd.DataFrame:
    """
    Train an Isolation Forest to identify anomalous flow discrepancies,
    pressure anomalies, and temperature readings.
    """
    if df.empty:
        return df
        
    df_features = df[["flow_in", "flow_out", "pressure", "temperature"]].copy()
    df_features["flow_difference"] = df_features["flow_in"] - df_features["flow_out"]
    
    model = IsolationForest(
        contamination=contamination,
        random_state=42
    )
    df["ml_prediction"] = model.fit_predict(df_features)
    df["anomaly_status"] = np.where(df["ml_prediction"] == -1, "Anomaly Detected", "Normal")
    return df

def predict_single_anomaly(model, flow_in: float, flow_out: float, pressure: float, temperature: float):
    """
    Predict anomaly and return a risk score (0-100%) and status classification.
    Supports a rule-based fallback if no model is loaded.
    """
    # Physical safety boundaries check
    # If flow exit is higher than flow entry, or values are negative, it represents a critical sensor malfunction or impossible state.
    if flow_out > (flow_in * 1.01) or flow_in <= 0 or flow_out < 0 or pressure <= 0:
        return True, 100.0

    flow_difference = flow_in - flow_out
    features = pd.DataFrame([{
        "flow_in": flow_in,
        "flow_out": flow_out,
        "pressure": pressure,
        "temperature": temperature,
        "flow_difference": flow_difference
    }])
    
    if model is None:
        # Rule-based fallback estimator
        flow_loss_pct = (flow_difference / flow_in) * 100 if flow_in > 0 else 0
        
        risk = 0.0
        if flow_loss_pct > 0:
            risk += min(flow_loss_pct * 15, 60.0)  # Up to 60% weight for volume mismatch
        if pressure < 60:
            risk += min((60 - pressure) * 2.5, 40.0)  # Up to 40% weight for low pressure
            
        is_leak = risk > 50.0
        return is_leak, round(risk, 2)
        
    # Predict using IsolationForest
    pred = model.predict(features)[0]
    is_anomaly = (pred == -1)
    
    # Calculate anomaly score (lower is more anomalous, ranges roughly between -0.8 and -0.3)
    raw_score = model.score_samples(features)[0]
    
    # Normalize score into a 0-100% Risk Score
    # Map raw_score: -0.4 -> 0% risk, -0.6 -> 50% risk, -0.8 -> 100% risk
    risk_score = max(0.0, min(100.0, (-0.4 - raw_score) * 250.0))
    return is_anomaly, round(risk_score, 2)
