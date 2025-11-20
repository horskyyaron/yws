from fastapi import FastAPI

# Create the FastAPI app
app = FastAPI(
    title="ysqs",
    version="0.1.0",
    description="YWS Simple Queue Service (ysqs) – minimal skeleton",
)

@app.get("/health")
async def health():
    """
    Basic healthcheck endpoint.

    Later this can also verify:
    - DB connectivity
    - Queue backend status
    - Config sanity
    """
    return {"status": "ok", "service": "ysqs"}
