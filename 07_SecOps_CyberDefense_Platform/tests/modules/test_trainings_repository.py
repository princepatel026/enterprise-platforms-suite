"""SQLite repository integration tests for Sec Training."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.trainings import SecTraining
from app.infrastructure.repositories.trainings import SQLiteSecTrainingRepository


def _make_repo(tmp_path) -> SQLiteSecTrainingRepository:
    return SQLiteSecTrainingRepository(DatabaseManager(tmp_path / "trainings.db"))


def test_trainings_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SecTraining(**{'name': 'Sec Training Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Sec Training.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Sec Training Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_trainings_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SecTraining(**{'name': 'Sec Training Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Sec Training.'}), SecTraining(**{'name': 'Sec Training Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Sec Training.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='sec t')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
