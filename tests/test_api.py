from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_read_home():
    """
    Tests that the root endpoint is responsive and returns system info.
    """
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["system"] == "PipeGuard AI"
    assert data["status"] == "running"

def test_read_metrics():
    """
    Tests that the metrics calculation route operates correctly.
    """
    response = client.get("/metrics/")
    assert response.status_code == 200
    data = response.json()
    assert "system" in data
    assert "total_records" in data
    assert "shrinkage_events" in data

def test_read_pipeline():
    """
    Tests that retrieving recent pipeline readings operates correctly.
    """
    response = client.get("/pipeline/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
