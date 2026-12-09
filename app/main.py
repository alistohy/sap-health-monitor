import os
from datetime import datetime, timezone
from fastapi import FastAPI

SYSTEM_ID =os.getenv("SAP_SYSTEM_ID", "ECP")

app = FastAPI(title="SAP-Style system Health Monitor")

@app.get("/")
def root():
    return{
    "service":"sap-health-monitor",
     "system_id": SYSTEM_ID,
    "endpoints": ["/health", "/metrics"],
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "system_id": SYSTEM_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
