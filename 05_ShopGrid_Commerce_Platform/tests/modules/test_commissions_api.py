"""FastAPI endpoint integration tests for Commissions."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "commissions_api.db"))


def test_commissions_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/commissions", json={'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/commissions")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/commissions/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/commissions/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/commissions/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/commissions/{item_id}/status", json={"status": 'completed'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'completed'

    r_sum = client.get("/api/v1/commissions/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/commissions/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/commissions/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/commissions/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/commissions/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/commissions/{item_id}").status_code == 404
