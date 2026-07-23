from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import pandas as pd
from pydantic import BaseModel

from backend.database import get_db
from backend.models import PipelineReading
from ml.model import train_and_save_model, load_saved_model
from ml.anomaly_detection import predict_single_anomaly

router = APIRouter(
    prefix="/ml",
    tags=["Machine Learning"]
)

class PredictionRequest(BaseModel):
    flow_in: float
    flow_out: float
    pressure: float
    temperature: float

@router.post("/train")
def train_model(db: Session = Depends(get_db)):
    """
    Pulls data from PostgreSQL, trains a new Isolation Forest, and saves it.
    """
    readings = db.query(PipelineReading).all()
    if not readings:
        raise HTTPException(
            status_code=400, 
            detail="No pipeline telemetry data found in the database. Ingest data first."
        )
        
    data = []
    for r in readings:
        data.append({
            "flow_in": r.flow_in,
            "flow_out": r.flow_out,
            "pressure": r.pressure,
            "temperature": r.temperature
        })
    df = pd.DataFrame(data)
    
    try:
        train_and_save_model(df)
        return {
            "status": "success", 
            "message": f"Model successfully trained on {len(df)} operational logs."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/predict")
def predict_anomaly(request: PredictionRequest):
    """
    Evaluates pipeline telemetry in real-time to compute risk score and leakage status.
    """
    model = load_saved_model()
    is_anomaly, risk_score = predict_single_anomaly(
        model,
        request.flow_in,
        request.flow_out,
        request.pressure,
        request.temperature
    )
    
    return {
        "is_anomaly": bool(is_anomaly),
        "risk_score": risk_score,
        "model_status": "Active (Isolation Forest)" if model is not None else "Fallback (Rule-based)"
    }
