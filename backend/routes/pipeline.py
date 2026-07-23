from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import PipelineReading



router = APIRouter(
    prefix="/pipeline",
    tags=["Pipeline"]
)



@router.get("/")
def get_pipeline_data(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    latest: bool = Query(False),
    db: Session = Depends(get_db)
):

    query = db.query(PipelineReading)
    
    if latest:
        query = query.order_by(PipelineReading.timestamp.desc())
        
    data = query.offset(offset).limit(limit).all()

    return data



@router.get("/{pipeline_id}")
def get_pipeline(
    pipeline_id:str,
    db:Session=Depends(get_db)
):

    result = (
        db.query(PipelineReading)
        .filter(
            PipelineReading.pipeline_id==pipeline_id
        )
        .all()
    )


    return result