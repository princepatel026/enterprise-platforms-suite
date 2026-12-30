"""SQLite repository integration tests for Customs."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.customs import CustomsClearance
from app.infrastructure.repositories.customs import SQLiteCustomsClearanceRepository


def _make_repo(tmp_path) -> SQLiteCustomsClearanceRepository:
    return SQLiteCustomsClearanceRepository(DatabaseManager(tmp_path / "customs.db"))


def test_customs_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CustomsClearance(**{'name': 'Customs Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Customs.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Customs Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_customs_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CustomsClearance(**{'name': 'Customs Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Customs.'}), CustomsClearance(**{'name': 'Customs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Customs.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='custo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
