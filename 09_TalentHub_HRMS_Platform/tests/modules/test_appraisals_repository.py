"""SQLite repository integration tests for Appraisals."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.appraisals import AppraisalCycle
from app.infrastructure.repositories.appraisals import SQLiteAppraisalCycleRepository


def _make_repo(tmp_path) -> SQLiteAppraisalCycleRepository:
    return SQLiteAppraisalCycleRepository(DatabaseManager(tmp_path / "appraisals.db"))


def test_appraisals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AppraisalCycle(**{'name': 'Appraisals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Appraisals.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Appraisals Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_appraisals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AppraisalCycle(**{'name': 'Appraisals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Appraisals.'}), AppraisalCycle(**{'name': 'Appraisals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Appraisals.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='appra')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
