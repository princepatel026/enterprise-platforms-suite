"""SQLite repository integration tests for Inspections."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.inspections import SiteInspection
from app.infrastructure.repositories.inspections import SQLiteSiteInspectionRepository


def _make_repo(tmp_path) -> SQLiteSiteInspectionRepository:
    return SQLiteSiteInspectionRepository(DatabaseManager(tmp_path / "inspections.db"))


def test_inspections_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SiteInspection(**{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Inspections Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_inspections_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SiteInspection(**{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}), SiteInspection(**{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='inspe')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
