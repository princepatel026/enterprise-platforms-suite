"""SQLite repository integration tests for Rehab Therapy."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.rehab import RehabSession
from app.infrastructure.repositories.rehab import SQLiteRehabSessionRepository


def _make_repo(tmp_path) -> SQLiteRehabSessionRepository:
    return SQLiteRehabSessionRepository(DatabaseManager(tmp_path / "rehab.db"))


def test_rehab_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RehabSession(**{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Rehab Therapy Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_rehab_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RehabSession(**{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}), RehabSession(**{'name': 'Rehab Therapy Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Rehab Therapy.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='rehab')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
