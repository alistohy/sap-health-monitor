from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "system_id" in data


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "sap-health-monitor"


def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    body = response.text
    assert "sap_cpu_usage_percent" in body
    assert "sap_memory_usage_percent" in body
    assert "sap_work_processes_active" in body
    assert "sap_failed_jobs_total" in body
    assert "sap_dialog_response_time_ms" in body


def test_spike_toggle():
    on_resp = client.post("/simulate/spike?enabled=true")
    assert on_resp.status_code == 200
    assert on_resp.json()["spike_mode"] is True

    off_resp = client.post("/simulate/spike?enabled=false")
    assert off_resp.status_code == 200
    assert off_resp.json()["spike_mode"] is False
