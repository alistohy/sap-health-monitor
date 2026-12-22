import os
from datetime import datetime, timezone
from fastapi import FastAPI, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from app.metrics import collect_metrics

SYSTEM_ID = os.getenv("SAP_SYSTEM_ID", "ECP")

app = FastAPI(title="SAP-Style System Health Monitor")
state = {"spike": False}


@app.get("/")
def root():
    return {
        "service": "sap-health-monitor",
        "system_id": SYSTEM_ID,
        "spike_mode": state["spike"],
        "endpoints": ["/health", "/metrics", "/simulate/spike"],
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "system_id": SYSTEM_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/metrics")
def metrics():
    collect_metrics(SYSTEM_ID, spike=state["spike"])
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.post("/simulate/spike")
def simulate_spike(enabled: bool = True):
    state["spike"] = enabled
    return {"system_id": SYSTEM_ID, "spike_mode": state["spike"]}
