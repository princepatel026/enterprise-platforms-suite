"""Platform-wide API and portal dashboard integration tests."""
from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import create_app


def test_portal_health_overview_and_seed(tmp_path) -> None:
    client = TestClient(create_app(db_path=tmp_path / "platform.db"))
    r_home = client.get("/")
    assert r_home.status_code == 200
    assert "CloudPulse" in r_home.text

    r_health = client.get("/health")
    assert r_health.status_code == 200
    assert r_health.json()["modules_loaded"] == 40

    r_mods = client.get("/api/v1/platform/modules")
    assert r_mods.status_code == 200
    assert len(r_mods.json()) == 40

    r_seed = client.post("/api/v1/platform/seed")
    assert r_seed.status_code == 200
    assert r_seed.json()["inserted"] == 80

    r_over = client.get("/api/v1/platform/overview")
    assert r_over.status_code == 200
    assert r_over.json()["total_modules"] == 40
    assert r_over.json()["total_records"] == 80
