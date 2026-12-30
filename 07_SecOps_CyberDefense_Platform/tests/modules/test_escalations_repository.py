"""SQLite repository integration tests for On-Call Shifts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.escalations import OnCallRotation
from app.infrastructure.repositories.escalations import SQLiteOnCallRotationRepository


def _make_repo(tmp_path) -> SQLiteOnCallRotationRepository:
    return SQLiteOnCallRotationRepository(DatabaseManager(tmp_path / "escalations.db"))


def test_escalations_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(OnCallRotation(**{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'On-Call Shifts Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_escalations_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([OnCallRotation(**{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}), OnCallRotation(**{'name': 'On-Call Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for On-Call Shifts.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='on-ca')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
