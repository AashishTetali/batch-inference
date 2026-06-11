from fastapi.testclient import TestClient
from main import app
import time

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Batch Inference Engine"


def test_create_job():
    response = client.post("/jobs")

    assert response.status_code == 200

    data = response.json()

    assert "job_id" in data
    assert len(data["job_id"]) > 0


def test_job_status():
    create_response = client.post("/jobs")

    job_id = create_response.json()["job_id"]

    response = client.get(f"/jobs/{job_id}/status")

    assert response.status_code == 200

    data = response.json()

    assert "status" in data
    assert "completed" in data
    assert "total" in data


def test_invalid_job_status():
    response = client.get(
        "/jobs/invalid-job-id/status"
    )

    assert response.status_code == 404


def test_download_results():
    create_response = client.post("/jobs")

    job_id = create_response.json()["job_id"]

    # wait for background task
    time.sleep(3)

    response = client.get(
        f"/jobs/{job_id}/download"
    )

    assert response.status_code == 200

    data = response.json()

    assert "success" in data
    assert "failed" in data


def test_invalid_job_download():
    response = client.get(
        "/jobs/invalid-job-id/download"
    )

    assert response.status_code == 404
