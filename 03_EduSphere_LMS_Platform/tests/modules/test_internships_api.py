"""FastAPI endpoint integration tests for Internships."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "internships_api.db"))


def test_internships_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/internships", json={'name': 'Internships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Internships.'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/internships")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/internships/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/internships/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/internships/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/internships/{item_id}/status", json={"status": 'completed'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'completed'

    r_sum = client.get("/api/v1/internships/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/internships/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/internships/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/internships/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/internships/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/internships/{item_id}").status_code == 404
