"""FastAPI endpoint integration tests for Sleep Logger."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "sleep_api.db"))


def test_sleep_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/sleep", json={'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/sleep")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/sleep/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/sleep/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/sleep/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/sleep/{item_id}/status", json={"status": 'recovery'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'recovery'

    r_sum = client.get("/api/v1/sleep/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/sleep/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/sleep/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/sleep/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/sleep/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/sleep/{item_id}").status_code == 404
