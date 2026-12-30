"""SQLite repository integration tests for Lab Results."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.lab_results import LabResult
from app.infrastructure.repositories.lab_results import SQLiteLabResultRepository


def _make_repo(tmp_path) -> SQLiteLabResultRepository:
    return SQLiteLabResultRepository(DatabaseManager(tmp_path / "lab_results.db"))


def test_lab_results_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LabResult(**{'name': 'Lab Results Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Lab Results.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Lab Results Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_lab_results_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LabResult(**{'name': 'Lab Results Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Lab Results.'}), LabResult(**{'name': 'Lab Results Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Lab Results.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='lab r')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
