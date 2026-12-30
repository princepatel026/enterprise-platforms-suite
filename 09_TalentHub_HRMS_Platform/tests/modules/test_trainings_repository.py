"""SQLite repository integration tests for L&D Courses."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.trainings import TrainingCourse
from app.infrastructure.repositories.trainings import SQLiteTrainingCourseRepository


def _make_repo(tmp_path) -> SQLiteTrainingCourseRepository:
    return SQLiteTrainingCourseRepository(DatabaseManager(tmp_path / "trainings.db"))


def test_trainings_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TrainingCourse(**{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'L&D Courses Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_trainings_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TrainingCourse(**{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'}), TrainingCourse(**{'name': 'L&D Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for L&D Courses.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='l&d c')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
