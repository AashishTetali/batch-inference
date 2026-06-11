import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_create_job():
    response = client.post("/jobs")

    assert response.status_code == 200

    data = response.json()

    assert "job_id" in data