"""FastAPI endpoint integration tests for Purchase Orders."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def _client(tmp_path) -> TestClient:
    return TestClient(create_app(db_path=tmp_path / "purchase_orders_api.db"))


def test_purchase_orders_api_full_flow(tmp_path) -> None:
    client = _client(tmp_path)
    r_create = client.post("/api/v1/purchase_orders", json={'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'})
    assert r_create.status_code == 201
    item_id = r_create.json()["id"]

    r_list = client.get("/api/v1/purchase_orders")
    assert r_list.status_code == 200
    assert r_list.json()["total_items"] == 1

    r_get = client.get(f"/api/v1/purchase_orders/{item_id}")
    assert r_get.status_code == 200

    r_upd = client.put(f"/api/v1/purchase_orders/{item_id}", json={"notes": "api updated"})
    assert r_upd.status_code == 200
    assert r_upd.json()["notes"] == "api updated"

    r_adv = client.post(f"/api/v1/purchase_orders/{item_id}/advance", json={"delta": 2})
    assert r_adv.status_code == 200

    r_st = client.post(f"/api/v1/purchase_orders/{item_id}/status", json={"status": 'completed'})
    assert r_st.status_code == 200
    assert r_st.json()["status"] == 'completed'

    r_sum = client.get("/api/v1/purchase_orders/analytics/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_items"] == 1

    r_top = client.get("/api/v1/purchase_orders/analytics/top")
    assert r_top.status_code == 200

    r_dist = client.get("/api/v1/purchase_orders/analytics/distribution")
    assert r_dist.status_code == 200

    r_csv = client.get("/api/v1/purchase_orders/export?fmt=csv")
    assert r_csv.status_code == 200

    r_del = client.delete(f"/api/v1/purchase_orders/{item_id}")
    assert r_del.status_code == 204
    assert client.get(f"/api/v1/purchase_orders/{item_id}").status_code == 404
