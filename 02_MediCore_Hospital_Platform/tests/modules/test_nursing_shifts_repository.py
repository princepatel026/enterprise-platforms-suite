"""SQLite repository integration tests for Nursing Shifts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.nursing_shifts import NursingShift
from app.infrastructure.repositories.nursing_shifts import SQLiteNursingShiftRepository


def _make_repo(tmp_path) -> SQLiteNursingShiftRepository:
    return SQLiteNursingShiftRepository(DatabaseManager(tmp_path / "nursing_shifts.db"))


def test_nursing_shifts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(NursingShift(**{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Nursing Shifts Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_nursing_shifts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([NursingShift(**{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}), NursingShift(**{'name': 'Nursing Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Nursing Shifts.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='nursi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
