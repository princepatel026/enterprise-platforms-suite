"""SQLite repository integration tests for Emergencies."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.emergencies import CityEmergency
from app.infrastructure.repositories.emergencies import SQLiteCityEmergencyRepository


def _make_repo(tmp_path) -> SQLiteCityEmergencyRepository:
    return SQLiteCityEmergencyRepository(DatabaseManager(tmp_path / "emergencies.db"))


def test_emergencies_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CityEmergency(**{'name': 'Emergencies Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Emergencies.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Emergencies Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_emergencies_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CityEmergency(**{'name': 'Emergencies Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Emergencies.'}), CityEmergency(**{'name': 'Emergencies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Emergencies.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='emerg')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
