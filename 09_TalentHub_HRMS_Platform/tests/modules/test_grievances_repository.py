"""SQLite repository integration tests for HR Cases."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.grievances import HrCase
from app.infrastructure.repositories.grievances import SQLiteHrCaseRepository


def _make_repo(tmp_path) -> SQLiteHrCaseRepository:
    return SQLiteHrCaseRepository(DatabaseManager(tmp_path / "grievances.db"))


def test_grievances_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(HrCase(**{'name': 'HR Cases Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for HR Cases.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'HR Cases Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_grievances_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([HrCase(**{'name': 'HR Cases Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for HR Cases.'}), HrCase(**{'name': 'HR Cases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for HR Cases.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='hr ca')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
