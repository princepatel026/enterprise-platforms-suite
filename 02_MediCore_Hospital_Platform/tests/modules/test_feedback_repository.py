"""SQLite repository integration tests for Patient Feedback."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.feedback import PatientFeedback
from app.infrastructure.repositories.feedback import SQLitePatientFeedbackRepository


def _make_repo(tmp_path) -> SQLitePatientFeedbackRepository:
    return SQLitePatientFeedbackRepository(DatabaseManager(tmp_path / "feedback.db"))


def test_feedback_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PatientFeedback(**{'name': 'Patient Feedback Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Patient Feedback.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Patient Feedback Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_feedback_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PatientFeedback(**{'name': 'Patient Feedback Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Patient Feedback.'}), PatientFeedback(**{'name': 'Patient Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Patient Feedback.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='patie')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
