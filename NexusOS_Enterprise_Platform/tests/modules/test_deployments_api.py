"""FastAPI endpoint integration tests for Deployment Tracker."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "deployments_api.db"))


def test_deployments_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/deployments", json={'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/deployments")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/deployments/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/deployments/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/deployments/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/deployments/{item_id}/status", json={"status": 'rolled_back'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'rolled_back'

    r_sum = client.get("/api/v1/deployments/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/deployments/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/deployments/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/deployments/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/deployments/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/deployments/{item_id}").status_code == 404
