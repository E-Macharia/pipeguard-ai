from fastapi import FastAPI

from backend.routes import (
    pipeline,
    shrinkage,
    metrics,
    ml
)



app = FastAPI(

    title="PipeGuard AI API",

    description=
    "AI powered pipeline monitoring system",

    version="1.0"

)



app.include_router(
    pipeline.router
)


app.include_router(
    shrinkage.router
)


app.include_router(
    metrics.router
)


app.include_router(
    ml.router
)



@app.get("/")
def home():

    return {

        "system":
        "PipeGuard AI",

        "status":
        "running"

    }