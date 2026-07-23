from sqlalchemy import Column, Integer, String, Float, DateTime
from backend.database import Base


class PipelineReading(Base):

    __tablename__ = "pipeline_readings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    timestamp = Column(
        DateTime
    )

    pipeline_id = Column(
        String
    )

    location = Column(
        String
    )

    product_type = Column(
        String
    )

    flow_in = Column(
        Float
    )

    flow_out = Column(
        Float
    )

    pressure = Column(
        Float
    )

    temperature = Column(
        Float
    )

    status = Column(
        String
    )

    product_loss = Column(
        Float
    )