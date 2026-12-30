"""SQLite repository integration tests for Safety Incidents."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.incidents import SafetyIncident
from app.infrastructure.repositories.incidents import SQLiteSafetyIncidentRepository


def _make_repo(tmp_path) -> SQLiteSafetyIncidentRepository:
    return SQLiteSafetyIncidentRepository(DatabaseManager(tmp_path / "incidents.db"))


def test_incidents_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SafetyIncident(**{'name': 'Safety Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Safety Incidents.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Safety Incidents Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_incidents_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SafetyIncident(**{'name': 'Safety Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Safety Incidents.'}), SafetyIncident(**{'name': 'Safety Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Safety Incidents.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='safet')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
