"""SQLite repository integration tests for Diet Plans."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.diet_plans import DietOrder
from app.infrastructure.repositories.diet_plans import SQLiteDietOrderRepository


def _make_repo(tmp_path) -> SQLiteDietOrderRepository:
    return SQLiteDietOrderRepository(DatabaseManager(tmp_path / "diet_plans.db"))


def test_diet_plans_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DietOrder(**{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Diet Plans Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_diet_plans_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DietOrder(**{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}), DietOrder(**{'name': 'Diet Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Diet Plans.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='diet ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
