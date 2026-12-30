"""SQLite repository integration tests for System Alerts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.alerts import CityAlert
from app.infrastructure.repositories.alerts import SQLiteCityAlertRepository


def _make_repo(tmp_path) -> SQLiteCityAlertRepository:
    return SQLiteCityAlertRepository(DatabaseManager(tmp_path / "alerts.db"))


def test_alerts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CityAlert(**{'name': 'System Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for System Alerts.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'System Alerts Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_alerts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CityAlert(**{'name': 'System Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for System Alerts.'}), CityAlert(**{'name': 'System Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for System Alerts.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='syste')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
