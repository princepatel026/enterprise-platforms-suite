"""SQLite repository integration tests for Radiology."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.radiology import RadiologyScan
from app.infrastructure.repositories.radiology import SQLiteRadiologyScanRepository


def _make_repo(tmp_path) -> SQLiteRadiologyScanRepository:
    return SQLiteRadiologyScanRepository(DatabaseManager(tmp_path / "radiology.db"))


def test_radiology_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RadiologyScan(**{'name': 'Radiology Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Radiology.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Radiology Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_radiology_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RadiologyScan(**{'name': 'Radiology Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Radiology.'}), RadiologyScan(**{'name': 'Radiology Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Radiology.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='radio')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
