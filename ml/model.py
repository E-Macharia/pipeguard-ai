import os
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "pipeline_anomaly_model.joblib")

def train_and_save_model(df: pd.DataFrame):
    """
    Fits and saves the anomaly detection model using features.
    """
    if df.empty:
        raise ValueError("Cannot train model on empty dataset.")
        
    features = df[["flow_in", "flow_out", "pressure", "temperature"]].copy()
    features["flow_difference"] = features["flow_in"] - features["flow_out"]
    
    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )
    model.fit(features)
    
    # Save model
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved successfully to {MODEL_PATH}")
    return model

def load_saved_model():
    """
    Loads model from path or returns None.
    """
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None
