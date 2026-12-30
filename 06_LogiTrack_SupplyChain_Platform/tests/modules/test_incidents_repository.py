"""SQLite repository integration tests for Incidents."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.incidents import TransitIncident
from app.infrastructure.repositories.incidents import SQLiteTransitIncidentRepository


def _make_repo(tmp_path) -> SQLiteTransitIncidentRepository:
    return SQLiteTransitIncidentRepository(DatabaseManager(tmp_path / "incidents.db"))


def test_incidents_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TransitIncident(**{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Incidents Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_incidents_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TransitIncident(**{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}), TransitIncident(**{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Incidents.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='incid')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
