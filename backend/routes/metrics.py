from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database import get_db
from backend.models import PipelineReading


router = APIRouter(
    prefix="/metrics",
    tags=["Metrics"]
)


@router.get("/")
def metrics(
    db: Session = Depends(get_db)
):

    total_records = (
        db.query(PipelineReading)
        .count()
    )


    average_pressure = (
        db.query(
            func.avg(
                PipelineReading.pressure
            )
        )
        .scalar()
    )


    average_temperature = (
        db.query(
            func.avg(
                PipelineReading.temperature
            )
        )
        .scalar()
    )


    shrinkage_events = (
        db.query(PipelineReading)
        .filter(
            PipelineReading.product_loss > 0
        )
        .count()
    )


    total_product_loss = (
        db.query(
            func.sum(
                PipelineReading.product_loss
            )
        )
        .scalar()
    )


    return {

        "system": "PipeGuard AI",

        "total_records": total_records,

        "shrinkage_events": shrinkage_events,

        "average_pressure":
            round(average_pressure or 0,2),

        "average_temperature":
            round(average_temperature or 0,2),

        "total_product_loss":
            round(total_product_loss or 0,2)

    }