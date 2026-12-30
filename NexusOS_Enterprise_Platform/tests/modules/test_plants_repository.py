"""SQLite repository integration tests for Plant Care Schedule."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.plants import PlantCare
from app.infrastructure.repositories.plants import SQLitePlantCareRepository


def _make_repo(tmp_path) -> SQLitePlantCareRepository:
    return SQLitePlantCareRepository(DatabaseManager(tmp_path / "plants.db"))


def test_plants_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PlantCare(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Monstera Deliciosa'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_plants_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PlantCare(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}), PlantCare(**{'name': 'Snake Plant', 'category': 'succulent', 'status': 'needs_water', 'days_since_water': 14, 'health_score': 8, 'interval_days': 14, 'priority': 3, 'notes': 'Bedroom corner'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='healthy')
    assert len(filtered) >= 1
    searched = repo.list_items(search='monst')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
