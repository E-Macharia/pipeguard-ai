from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import PipelineReading



router = APIRouter(
    prefix="/shrinkage",
    tags=["Shrinkage"]
)



@router.get("/")
def detect_shrinkage(
    db:Session=Depends(get_db)
):

    events = (
        db.query(PipelineReading)
        .filter(
            PipelineReading.flow_in >
            PipelineReading.flow_out
        )
        .all()
    )


    return {
        "total_events":len(events),
        "events":events
    }