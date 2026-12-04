from fastapi.testclient import TestClient

from backend.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "milestone": "M1"}


def test_start_endpoint_persists_session(tmp_path, monkeypatch):
    database = tmp_path / "api-test.sqlite3"
    monkeypatch.setenv("SAMPRAPTIAI_DATABASE_PATH", str(database))
    payload = {"language": "en", "complaint": "Occasional discomfort", "region": "Pune"}
    with TestClient(app) as client:
        response = client.post("/consultation/start", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["session"]["language"] == "en"
    assert body["session"]["complaint"] == payload["complaint"]
    assert body["session"]["state"] == "INITIAL"
    assert (tmp_path / "api-test.sqlite3").exists()


def test_start_endpoint_rejects_invalid_language():
    with TestClient(app) as client:
        response = client.post(
            "/consultation/start",
            json={"language": "English", "complaint": "Concern", "region": "Pune"},
        )
    assert response.status_code == 422
