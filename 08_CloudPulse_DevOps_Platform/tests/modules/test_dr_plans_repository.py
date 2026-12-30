"""SQLite repository integration tests for DR Plans."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.dr_plans import DrPlaybook
from app.infrastructure.repositories.dr_plans import SQLiteDrPlaybookRepository


def _make_repo(tmp_path) -> SQLiteDrPlaybookRepository:
    return SQLiteDrPlaybookRepository(DatabaseManager(tmp_path / "dr_plans.db"))


def test_dr_plans_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DrPlaybook(**{'name': 'DR Plans Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for DR Plans.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'DR Plans Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_dr_plans_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DrPlaybook(**{'name': 'DR Plans Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for DR Plans.'}), DrPlaybook(**{'name': 'DR Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for DR Plans.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='dr pl')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
