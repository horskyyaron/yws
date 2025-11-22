from fastapi import FastAPI
from services.ysqs.internal.queues import create_queue as create_queue_internal

# Create the FastAPI app
app = FastAPI(
    title="ysqs",
    version="0.1.0",
    description="YWS Simple Queue Service (ysqs) – minimal skeleton",
)

@app.get("/checkhealth")
async def checkhealth():
    """
    Basic healthcheck endpoint.

    Later this can also verify:
    - DB connectivity
    - Queue backend status
    - Config sanity
    """
    return {"status": "ok", "service": "ysqs"}


@app.post("/queues/{name}")
async def create_queue(name: str):
    q = create_queue_internal(name)
    return {"queue": name, "status": "created"}
