from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="PulseOps API")

request_counter = Counter(
    "pulseops_requests_total",
    "Total number of requests",
    ["endpoint"], 
)

@app.get("/")
def home():
    request_counter.labels(endpoint="/").inc()

    return {
        "message": "PulseOps application is running"
    }
    
@app.get("/health")
def health():
    request_counter.labels(endpoint="/health").inc()

    return {
        "status": "healthy"
    }
    
@app.get("/simulate-error")
def simulate_error():
    request_counter.labels(endpoint="/simulate-error").inc()

    raise HTTPException(
        status_code=500,
        detail="This is a simulated error",
    )


@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )