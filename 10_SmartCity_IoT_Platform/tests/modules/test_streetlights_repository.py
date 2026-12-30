"""SQLite repository integration tests for Streetlights."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.streetlights import SmartLight
from app.infrastructure.repositories.streetlights import SQLiteSmartLightRepository


def _make_repo(tmp_path) -> SQLiteSmartLightRepository:
    return SQLiteSmartLightRepository(DatabaseManager(tmp_path / "streetlights.db"))


def test_streetlights_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SmartLight(**{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Streetlights Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_streetlights_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SmartLight(**{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}), SmartLight(**{'name': 'Streetlights Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Streetlights.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='stree')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
