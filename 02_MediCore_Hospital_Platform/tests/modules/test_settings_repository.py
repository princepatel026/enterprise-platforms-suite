"""SQLite repository integration tests for Hospital Config."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.settings import HospitalSetting
from app.infrastructure.repositories.settings import SQLiteHospitalSettingRepository


def _make_repo(tmp_path) -> SQLiteHospitalSettingRepository:
    return SQLiteHospitalSettingRepository(DatabaseManager(tmp_path / "settings.db"))


def test_settings_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(HospitalSetting(**{'name': 'Hospital Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Hospital Config.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Hospital Config Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_settings_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([HospitalSetting(**{'name': 'Hospital Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Hospital Config.'}), HospitalSetting(**{'name': 'Hospital Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Hospital Config.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='hospi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
