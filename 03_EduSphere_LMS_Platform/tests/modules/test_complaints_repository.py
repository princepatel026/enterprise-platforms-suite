"""SQLite repository integration tests for Grievances."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.complaints import GrievanceCase
from app.infrastructure.repositories.complaints import SQLiteGrievanceCaseRepository


def _make_repo(tmp_path) -> SQLiteGrievanceCaseRepository:
    return SQLiteGrievanceCaseRepository(DatabaseManager(tmp_path / "complaints.db"))


def test_complaints_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(GrievanceCase(**{'name': 'Grievances Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Grievances.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Grievances Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_complaints_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([GrievanceCase(**{'name': 'Grievances Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Grievances.'}), GrievanceCase(**{'name': 'Grievances Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Grievances.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='griev')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
