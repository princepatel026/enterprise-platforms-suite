"""FastAPI endpoint integration tests for Goal & Milestone Planner."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "goals_api.db"))


def test_goals_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/goals", json={'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/goals")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/goals/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/goals/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/goals/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/goals/{item_id}/status", json={"status": 'paused'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'paused'

    r_sum = client.get("/api/v1/goals/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/goals/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/goals/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/goals/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/goals/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/goals/{item_id}").status_code == 404
