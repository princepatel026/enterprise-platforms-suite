"""SQLite repository integration tests for SLA Metrics."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.sla_metrics import MttrMetric
from app.infrastructure.repositories.sla_metrics import SQLiteMttrMetricRepository


def _make_repo(tmp_path) -> SQLiteMttrMetricRepository:
    return SQLiteMttrMetricRepository(DatabaseManager(tmp_path / "sla_metrics.db"))


def test_sla_metrics_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(MttrMetric(**{'name': 'SLA Metrics Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for SLA Metrics.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'SLA Metrics Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_sla_metrics_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([MttrMetric(**{'name': 'SLA Metrics Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for SLA Metrics.'}), MttrMetric(**{'name': 'SLA Metrics Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for SLA Metrics.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='sla m')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
