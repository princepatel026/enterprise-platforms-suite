"""SQLite repository integration tests for SOC Alerts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.alerts import SecurityAlert
from app.infrastructure.repositories.alerts import SQLiteSecurityAlertRepository


def _make_repo(tmp_path) -> SQLiteSecurityAlertRepository:
    return SQLiteSecurityAlertRepository(DatabaseManager(tmp_path / "alerts.db"))


def test_alerts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SecurityAlert(**{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'SOC Alerts Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_alerts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SecurityAlert(**{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}), SecurityAlert(**{'name': 'SOC Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for SOC Alerts.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='soc a')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
